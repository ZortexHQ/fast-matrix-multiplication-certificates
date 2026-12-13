#!/usr/bin/env python3
"""Export an explicit matrix multiplication certificate to PLinOpt SMS format.

PLinOpt (https://github.com/jgdumas/plinopt) represents an m x n by n x p
bilinear matrix multiplication algorithm of rank R as three sparse HM matrices
in 1-based SMS format (`rows cols R`, `i j value`, `0 0 0`):

  - L.sms (R x (m*n)): linear forms over row-major entries of A (m x n)
  - R.sms (R x (n*p)): linear forms over row-major entries of B (n x p)
  - P.sms ((m*p) x R): output reconstruction for row-major entries of C = A * B

In this repository's JSON/JSON.GZ certificates, `u` and `v` are already stored
as R rows of row-major length m*n and n*p, while `w` is stored in cyclic trace
convention `sum(A[i,k] * B[k,j] * C^T[j,i])` where column `j * m + i` of `w`
corresponds to entry `(i, j)` of `C = A * B` (row-major output row `i * p + j`
in `P.sms`, i.e., `1 + (i * p + j)` in 1-based indexing).

Usage:
    python3 tools/export_plinopt.py schemes_all_438/RECORD_4x12x26_m840_ZT.json.gz --out-dir /tmp/plinopt_out
    # Then in PLinOpt:
    ./bin/MMchecker /tmp/plinopt_out/4x12x26_840_{L,R,P}.sms
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import gzip
import hashlib
import json
from pathlib import Path
import random


def parse_coeff(val: int | str) -> Fraction:
    if isinstance(val, int):
        return Fraction(val, 1)
    if isinstance(val, str):
        parts = val.split("/")
        if len(parts) <= 2 and parts[0].lstrip("+-").isdigit() and (
            len(parts) == 1 or (parts[1].isdigit() and int(parts[1]) > 0)
        ):
            return Fraction(val)
    raise ValueError(f"Unsupported exact coefficient: {val!r}")


def format_coeff(val: Fraction) -> str:
    return str(val.numerator) if val.denominator == 1 else f"{val.numerator}/{val.denominator}"


def load_certificate(path: Path) -> tuple[tuple[int, int, int], int, list[list[Fraction]], list[list[Fraction]], list[list[Fraction]], str]:
    raw = gzip.decompress(path.read_bytes()) if path.suffix == ".gz" else path.read_bytes()
    sha256 = hashlib.sha256(raw).hexdigest()
    data = json.loads(raw)
    n_raw = data["n"]
    m, n, p = (n_raw, n_raw, n_raw) if isinstance(n_raw, int) else tuple(int(x) for x in n_raw)
    u_raw, v_raw, w_raw = data["u"], data["v"], data["w"]
    rank = len(u_raw)
    if data.get("m", rank) != rank or len(v_raw) != rank or len(w_raw) != rank:
        raise ValueError(f"Rank mismatch in {path}")
    u = [[parse_coeff(x) for x in row] for row in u_raw]
    v = [[parse_coeff(x) for x in row] for row in v_raw]
    w = [[parse_coeff(x) for x in row] for row in w_raw]
    if any(len(r) != m * n for r in u) or any(len(r) != n * p for r in v) or any(len(r) != p * m for r in w):
        raise ValueError(f"Factor width mismatch in {path}")
    return (m, n, p), rank, u, v, w, sha256


def build_hm_triplets(
    dims: tuple[int, int, int],
    rank: int,
    u: list[list[Fraction]],
    v: list[list[Fraction]],
    w: list[list[Fraction]],
) -> tuple[list[tuple[int, int, Fraction]], list[tuple[int, int, Fraction]], list[tuple[int, int, Fraction]]]:
    """Return 1-based sparse triplets (row, col, value) for L, R, and P."""
    m, n, p = dims
    l_entries: list[tuple[int, int, Fraction]] = []
    r_entries: list[tuple[int, int, Fraction]] = []
    p_buckets: list[list[tuple[int, Fraction]]] = [[] for _ in range(m * p)]

    for term_idx in range(rank):
        row_1 = term_idx + 1
        for col_0, val in enumerate(u[term_idx]):
            if val != 0:
                l_entries.append((row_1, col_0 + 1, val))
        for col_0, val in enumerate(v[term_idx]):
            if val != 0:
                r_entries.append((row_1, col_0 + 1, val))
        for w_col_0, val in enumerate(w[term_idx]):
            if val != 0:
                # w is indexed by j * m + i (0 <= j < p, 0 <= i < m) for C[i, j].
                # PLinOpt MMchecker vectorizes C (m x p) row-major as i * p + j.
                j, i = divmod(w_col_0, m)
                c_row_0 = i * p + j
                p_buckets[c_row_0].append((row_1, val))

    p_entries: list[tuple[int, int, Fraction]] = []
    for c_row_0, items in enumerate(p_buckets):
        c_row_1 = c_row_0 + 1
        for term_col_1, val in items:
            p_entries.append((c_row_1, term_col_1, val))

    return l_entries, r_entries, p_entries


def write_sms(path: Path, header_comment: str, rows: int, cols: int, entries: list[tuple[int, int, Fraction]]) -> None:
    lines = [f"# {header_comment}", f"{rows} {cols} R"]
    for i, j, val in entries:
        lines.append(f"{i} {j} {format_coeff(val)}")
    lines.append("0 0 0")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def parse_sms(path: Path) -> tuple[int, int, list[tuple[int, int, Fraction]]]:
    rows = cols = -1
    entries: list[tuple[int, int, Fraction]] = []
    saw_end = False
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        if rows < 0:
            if len(parts) != 3 or parts[2] != "R":
                raise ValueError(f"Invalid SMS header in {path}: {raw_line!r}")
            rows, cols = int(parts[0]), int(parts[1])
        else:
            i, j = int(parts[0]), int(parts[1])
            if i == 0 and j == 0 and parts[2] == "0":
                saw_end = True
                break
            val = parse_coeff(parts[2])
            if not (1 <= i <= rows and 1 <= j <= cols) or val == 0:
                raise ValueError(f"Invalid SMS entry in {path}: {raw_line!r}")
            entries.append((i, j, val))
    if rows < 0 or not saw_end:
        raise ValueError(f"Incomplete SMS file: {path}")
    return rows, cols, entries


def check_sms_mm(l_path: Path, r_path: Path, p_path: Path, trials: int = 3, seed: int = 20261212) -> tuple[int, int, int, int]:
    """Replicate PLinOpt's LRP2MM + MMchecker exact rational evaluation on written SMS files."""
    l_rows, l_cols, l_entries = parse_sms(l_path)
    r_rows, r_cols, r_entries = parse_sms(r_path)
    p_rows, p_cols, p_entries = parse_sms(p_path)

    if l_rows != r_rows or l_rows != p_cols:
        raise ValueError(f"Inner rank mismatch: {l_rows}, {r_rows}, {p_cols}")

    # Match PLinOpt::LRP2MM(L, R, P):
    # n_outer = sqrt(R.coldim() * P.rowdim() / L.coldim()) => p
    # m = P.rowdim() / p, k = R.coldim() / p
    num = r_cols * p_rows
    if num % l_cols != 0:
        raise ValueError("LRP2MM ratio is not integral")
    p_sq = num // l_cols
    p_dim = int(round(p_sq ** 0.5))
    if p_dim * p_dim != p_sq or p_rows % p_dim != 0 or r_cols % p_dim != 0:
        raise ValueError("LRP2MM failed to recover integer dimensions")
    m_dim = p_rows // p_dim
    k_dim = r_cols // p_dim
    if l_cols != m_dim * k_dim or r_cols != k_dim * p_dim or p_rows != m_dim * p_dim:
        raise ValueError("Outer dimension mismatch in SMS files")

    rng = random.Random(seed)
    for _ in range(trials):
        ua = [Fraction(rng.randint(-1000, 1000), 1) for _ in range(l_cols)]
        ub = [Fraction(rng.randint(-1000, 1000), 1) for _ in range(r_cols)]

        va = [Fraction(0, 1)] * l_rows
        for i, j, val in l_entries:
            va[i - 1] += val * ua[j - 1]

        vb = [Fraction(0, 1)] * r_rows
        for i, j, val in r_entries:
            vb[i - 1] += val * ub[j - 1]

        vc = [a * b for a, b in zip(va, vb)]
        wc = [Fraction(0, 1)] * p_rows
        for i, j, val in p_entries:
            wc[i - 1] += val * vc[j - 1]

        # Direct row-major matrix product C = A * B
        for row in range(m_dim):
            for col in range(p_dim):
                acc = Fraction(0, 1)
                for kk in range(k_dim):
                    acc += ua[row * k_dim + kk] * ub[kk * p_dim + col]
                if wc[row * p_dim + col] != acc:
                    raise ValueError(f"MMchecker mismatch at ({row}, {col})")

    nnz_total = len(l_entries) + len(r_entries) + len(p_entries)
    return m_dim, k_dim, p_dim, nnz_total


def export_certificate(cert_path: Path, out_dir: Path, prefix: str | None = None, check: bool = True) -> dict:
    dims, rank, u, v, w, sha256 = load_certificate(cert_path)
    m, n, p = dims
    stem = prefix or f"{m}x{n}x{p}_{rank}"
    out_dir.mkdir(parents=True, exist_ok=True)

    l_entries, r_entries, p_entries = build_hm_triplets(dims, rank, u, v, w)
    l_path = out_dir / f"{stem}_L.sms"
    r_path = out_dir / f"{stem}_R.sms"
    p_path = out_dir / f"{stem}_P.sms"

    write_sms(l_path, f"Zortex <{m},{n},{p}> rank={rank} left HM matrix (sha256={sha256[:16]})", rank, m * n, l_entries)
    write_sms(r_path, f"Zortex <{m},{n},{p}> rank={rank} right HM matrix (sha256={sha256[:16]})", rank, n * p, r_entries)
    write_sms(p_path, f"Zortex <{m},{n},{p}> rank={rank} product HM matrix (sha256={sha256[:16]})", m * p, rank, p_entries)

    if check:
        cm, ck, cp, nnz = check_sms_mm(l_path, r_path, p_path)
        if (cm, ck, cp) != (m, n, p):
            raise ValueError(f"LRP2MM recovered {(cm, ck, cp)} != {(m, n, p)}")
    else:
        nnz = len(l_entries) + len(r_entries) + len(p_entries)

    return {
        "certificate": str(cert_path),
        "dims": [m, n, p],
        "rank": rank,
        "nnz": [len(l_entries), len(r_entries), len(p_entries)],
        "nnz_total": nnz,
        "files": [str(l_path), str(r_path), str(p_path)],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path, help="Path to a .json or .json.gz certificate")
    parser.add_argument("--out-dir", type=Path, required=True, help="Directory for <prefix>_{L,R,P}.sms")
    parser.add_argument("--prefix", default=None, help="Filename prefix (default: <m>x<n>x<p>_<rank>)")
    parser.add_argument("--no-check", action="store_true", help="Skip exact rational self-check of written SMS files")
    args = parser.parse_args()

    info = export_certificate(args.certificate, args.out_dir, prefix=args.prefix, check=not args.no_check)
    m, n, p = info["dims"]
    stem = args.prefix or f"{m}x{n}x{p}_{info['rank']}"
    print(f"[PASS] Exported <{m},{n},{p}> rank={info['rank']} ({info['nnz_total']} nonzeros) -> {args.out_dir}/{stem}_{{L,R,P}}.sms")
    print(f"       PLinOpt check: ./bin/MMchecker {args.out_dir}/{stem}_{{L,R,P}}.sms")


if __name__ == "__main__":
    main()
