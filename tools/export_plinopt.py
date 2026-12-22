#!/usr/bin/env python3
"""Export an explicit matrix multiplication certificate to PLinOpt SMS and/or SLP format.

PLinOpt (https://github.com/jgdumas/plinopt) represents an m x n by n x p
bilinear matrix multiplication algorithm of rank R as three linear maps:

  - L (R x (m*n)): linear forms over row-major entries of A (m x n)
  - R (R x (n*p)): linear forms over row-major entries of B (n x p)
  - P ((m*p) x R): output reconstruction for row-major entries of C = A * B

Supported output formats:
  - SMS (`{L,R,P}.sms`): 1-based sparse HM matrices (`rows cols R`, `i j value`, `0 0 0`)
    for `./bin/MMchecker`.
  - SLP (`{L,R,P}.slp`): straight-line programs (`i0..i{cols-1}`, `t1:=...;`, `o0:=...;`)
    with variable-first scalar notation (`i0*2`, `i0/3`, `i0*2/3`) and greedy 2-term
    common-subexpression elimination (CSE), compatible with `./bin/SLPchecker`.

In this repository's JSON/JSON.GZ certificates, `u` and `v` are already stored
as R rows of row-major length m*n and n*p, while `w` is stored in cyclic trace
convention `sum(A[i,k] * B[k,j] * C^T[j,i])` where column `j * m + i` of `w`
corresponds to entry `(i, j)` of `C = A * B` (row-major output row `i * p + j`
in `P`, i.e., `1 + (i * p + j)` in 1-based SMS and `o{i * p + j}` in 0-based SLP).

Usage:
    python3 tools/export_plinopt.py schemes_all_438/RECORD_4x12x26_m840_ZT.json.gz --out-dir /tmp/plinopt_out
    python3 tools/export_plinopt.py schemes_all_438/RECORD_4x12x26_m840_ZT.json.gz --out-dir /tmp/plinopt_out --slp
    python3 tools/export_plinopt.py schemes_all_438/RECORD_4x12x26_m840_ZT.json.gz --out-dir /tmp/plinopt_out --format both
    # Then in PLinOpt:
    ./bin/SLPchecker -M /tmp/plinopt_out/4x12x26_840_L.sms /tmp/plinopt_out/4x12x26_840_L.slp
    ./bin/MMchecker /tmp/plinopt_out/4x12x26_840_{L,R,P}.sms
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import gzip
import hashlib
import json
from pathlib import Path
import random
import re


def parse_coeff(val: int | str) -> Fraction:
    if isinstance(val, int) and not isinstance(val, bool):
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


def _format_slp_term(var: str, coeff: Fraction, is_first: bool) -> str:
    """Format a single signed term in PLinOpt's variable-first SLP syntax (`i0*2`, `i0/3`, `i0*2/3`)."""
    assert coeff != 0
    neg = coeff < 0
    mag = -coeff if neg else coeff
    sign = "-" if neg else ("" if is_first else "+")
    if mag == 1:
        body = var
    elif mag.denominator == 1:
        body = f"{var}*{mag.numerator}"
    elif mag.numerator == 1:
        body = f"{var}/{mag.denominator}"
    else:
        body = f"{var}*{mag.numerator}/{mag.denominator}"
    return f"{sign}{body}"


def _format_slp_rhs(terms: list[tuple[str, Fraction]]) -> str:
    if not terms:
        return "0"
    # Prefer a positive leading term so no unnecessary leading unary negation is emitted.
    ordered = list(terms)
    pos_idx = next((idx for idx, (_, c) in enumerate(ordered) if c > 0), 0)
    if pos_idx != 0:
        ordered[0], ordered[pos_idx] = ordered[pos_idx], ordered[0]
    return "".join(_format_slp_term(var, coeff, idx == 0) for idx, (var, coeff) in enumerate(ordered))


def build_slp_lines(
    rows: int,
    cols: int,
    entries: list[tuple[int, int, Fraction]],
    *,
    cse: bool = True,
    max_cse_vars: int = 512,
    tmp_prefix: str = "t",
) -> tuple[list[str], dict[str, int]]:
    """Build PLinOpt SLPchecker-compatible straight-line program lines from 1-based sparse entries.

    Uses greedy 2-term common-subexpression elimination over unit-magnitude pairs `(v1 +/- v2)`
    so shared sums/differences are computed once as `t1:=...;` before output lines `o0:=...;`.
    """
    row_terms: list[dict[str, Fraction]] = [{} for _ in range(rows)]
    for i1, j1, val in entries:
        if val != 0:
            row_terms[i1 - 1][f"i{j1 - 1}"] = row_terms[i1 - 1].get(f"i{j1 - 1}", Fraction(0, 1)) + val
    for rt in row_terms:
        for k in [k for k, v in rt.items() if v == 0]:
            del rt[k]

    slp_lines: list[str] = []
    tmp_count = 0

    if cse:
        # Fast multi-round disjoint-pair CSE: each round scans rows once to count
        # unit-magnitude pairs `(a +/- b)`, then extracts a batch of high-frequency
        # variable-disjoint pairs simultaneously (`freq >= 3`, or `>= 2` for small matrices).
        min_freq = 3 if rows > 500 else 2
        max_rounds = 6 if rows > 1000 else 16
        for _ in range(max_rounds):
            if tmp_count >= max_cse_vars:
                break
            pair_counts: Counter[tuple[str, str, int]] = Counter()
            for rt in row_terms:
                unit_vars = sorted((v, 1 if c > 0 else -1) for v, c in rt.items() if abs(c) == 1)
                if len(unit_vars) < 2 or len(unit_vars) > 32:
                    continue
                for a_idx in range(len(unit_vars)):
                    va, sa = unit_vars[a_idx]
                    for b_idx in range(a_idx + 1, len(unit_vars)):
                        vb, sb = unit_vars[b_idx]
                        pair_counts[(va, vb, 1 if sa == sb else -1)] += 1
            if not pair_counts:
                break
            chosen: list[tuple[str, str, int, str]] = []
            used_vars: set[str] = set()
            for (va, vb, rel), freq in pair_counts.most_common():
                if freq < min_freq or tmp_count >= max_cse_vars:
                    break
                if va in used_vars or vb in used_vars:
                    continue
                used_vars.add(va)
                used_vars.add(vb)
                tmp_count += 1
                tname = f"{tmp_prefix}{tmp_count}"
                rhs = f"{va}+{vb}" if rel == 1 else f"{va}-{vb}"
                slp_lines.append(f"{tname}:={rhs};")
                chosen.append((va, vb, rel, tname))
            if not chosen:
                break
            for rt in row_terms:
                if len(rt) < 2:
                    continue
                for va, vb, rel, tname in chosen:
                    ca = rt.get(va)
                    cb = rt.get(vb)
                    if ca is None or cb is None or abs(ca) != 1 or abs(cb) != 1:
                        continue
                    if (1 if ca == cb else -1) == rel:
                        del rt[va]
                        del rt[vb]
                        rt[tname] = rt.get(tname, Fraction(0, 1)) + ca
                        if rt[tname] == 0:
                            del rt[tname]

    for r_idx, rt in enumerate(row_terms):
        items = sorted(rt.items(), key=lambda kv: (0 if kv[0].startswith("i") else 1, int(kv[0][1:])))
        slp_lines.append(f"o{r_idx}:={_format_slp_rhs(items)};")

    # Count operations identically to PLinOpt's progOperations (add/sub excluding unary leading '-', mul/div).
    adds = 0
    scales = 0
    for ln in slp_lines:
        rhs = ln.split(":=", 1)[1].rstrip(";")
        for idx, ch in enumerate(rhs):
            if ch in "+-" and idx > 0:
                adds += 1
            elif ch in "*/":
                # In `var*a/b`, PLinOpt parses `a/b` as a single rational constant token, so only `*` is counted.
                if ch == "/" and idx > 0 and rhs[idx - 1].isdigit() and "*" in rhs[:idx]:
                    # Check whether there is a `*` immediately preceding the numerator digits
                    j = idx - 1
                    while j >= 0 and rhs[j].isdigit():
                        j -= 1
                    if j >= 0 and rhs[j] == "*":
                        continue
                scales += 1
    return slp_lines, {"rows": rows, "cols": cols, "temps": tmp_count, "adds": adds, "scales": scales}


def write_slp(
    path: Path,
    header_comment: str,
    rows: int,
    cols: int,
    entries: list[tuple[int, int, Fraction]],
    *,
    cse: bool = True,
    tmp_prefix: str = "t",
) -> dict[str, int]:
    slp_lines, stats = build_slp_lines(rows, cols, entries, cse=cse, tmp_prefix=tmp_prefix)
    body = [f"# {header_comment}", f"# rows={rows} cols={cols} adds={stats['adds']} scales={stats['scales']}"] + slp_lines
    path.write_text("\n".join(body) + "\n", encoding="utf-8")
    return stats


_SLP_TERM_RE = re.compile(
    r"([+-]?)([A-Za-z][A-Za-z0-9_]*)(?:(\*)(\d+(?:/\d+)?)|(\/)(\d+))?"
)


def eval_slp_to_rows(path: Path, expected_rows: int, expected_cols: int) -> list[dict[int, Fraction]]:
    """Parse and evaluate a PLinOpt SLP file identically to PLinOpt's SLPbuilder/matrixBuilder."""
    env: dict[str, dict[int, Fraction]] = {}
    outputs: dict[int, dict[int, Fraction]] = {}
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line:
            continue
        if ":=" not in line or not line.endswith(";"):
            raise ValueError(f"Invalid SLP statement in {path}: {raw_line!r}")
        lhs, rhs = line[:-1].split(":=", 1)
        lhs = lhs.strip()
        rhs = rhs.strip().replace(" ", "")
        acc: dict[int, Fraction] = {}
        if rhs != "0":
            pos = 0
            while pos < len(rhs):
                m = _SLP_TERM_RE.match(rhs, pos)
                if not m or (pos > 0 and not m.group(1)):
                    raise ValueError(f"Invalid SLP term at offset {pos} in {path}: {raw_line!r}")
                sign_s, var, mul_op, mul_val, div_op, div_val = m.groups()
                coeff = Fraction(-1, 1) if sign_s == "-" else Fraction(1, 1)
                if mul_op:
                    coeff *= parse_coeff(mul_val)
                elif div_op:
                    d_int = int(div_val)
                    if d_int <= 0:
                        raise ValueError(f"Non-positive divisor in {path}: {raw_line!r}")
                    coeff /= Fraction(d_int, 1)
                if var in env:
                    src = env[var]
                elif var.startswith("i") and var[1:].isdigit():
                    col = int(var[1:])
                    if not (0 <= col < expected_cols):
                        raise ValueError(f"Input index out of bounds in {path}: {var}")
                    src = {col: Fraction(1, 1)}
                else:
                    raise ValueError(f"Undefined SLP variable {var!r} in {path}")
                for col, sv in src.items():
                    nv = acc.get(col, Fraction(0, 1)) + coeff * sv
                    if nv == 0:
                        acc.pop(col, None)
                    else:
                        acc[col] = nv
                pos = m.end()
        env[lhs] = acc
        if lhs.startswith("o") and lhs[1:].isdigit():
            outputs[int(lhs[1:])] = acc

    if len(outputs) != expected_rows or set(outputs.keys()) != set(range(expected_rows)):
        raise ValueError(f"SLP output count mismatch in {path}: got {len(outputs)}, expected {expected_rows}")
    return [outputs[r] for r in range(expected_rows)]


def check_slp_mm(
    l_path: Path,
    r_path: Path,
    p_path: Path,
    dims: tuple[int, int, int],
    rank: int,
    trials: int = 3,
    seed: int = 20261212,
) -> tuple[int, int, int]:
    """Verify L.slp, R.slp, and P.slp directly against exact rational matrix multiplication C = A * B."""
    m_dim, k_dim, p_dim = dims
    l_rows = eval_slp_to_rows(l_path, rank, m_dim * k_dim)
    r_rows = eval_slp_to_rows(r_path, rank, k_dim * p_dim)
    p_rows = eval_slp_to_rows(p_path, m_dim * p_dim, rank)

    rng = random.Random(seed)
    for _ in range(trials):
        ua = [Fraction(rng.randint(-1000, 1000), 1) for _ in range(m_dim * k_dim)]
        ub = [Fraction(rng.randint(-1000, 1000), 1) for _ in range(k_dim * p_dim)]
        va = [sum(val * ua[col] for col, val in row.items()) for row in l_rows]
        vb = [sum(val * ub[col] for col, val in row.items()) for row in r_rows]
        vc = [a * b for a, b in zip(va, vb)]
        wc = [sum(val * vc[col] for col, val in row.items()) for row in p_rows]
        for row in range(m_dim):
            for col in range(p_dim):
                acc = Fraction(0, 1)
                for kk in range(k_dim):
                    acc += ua[row * k_dim + kk] * ub[kk * p_dim + col]
                if wc[row * p_dim + col] != acc:
                    raise ValueError(f"SLP MMchecker mismatch at ({row}, {col})")
    return m_dim, k_dim, p_dim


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


def export_certificate(
    cert_path: Path,
    out_dir: Path,
    prefix: str | None = None,
    check: bool = True,
    *,
    fmt: str = "sms",
    cse: bool = True,
) -> dict:
    if fmt not in ("sms", "slp", "both"):
        raise ValueError(f"Unsupported export format {fmt!r}; expected 'sms', 'slp', or 'both'")
    dims, rank, u, v, w, sha256 = load_certificate(cert_path)
    m, n, p = dims
    stem = prefix or f"{m}x{n}x{p}_{rank}"
    out_dir.mkdir(parents=True, exist_ok=True)

    l_entries, r_entries, p_entries = build_hm_triplets(dims, rank, u, v, w)
    nnz_total = len(l_entries) + len(r_entries) + len(p_entries)
    sms_files: list[str] = []
    slp_files: list[str] = []
    slp_stats: dict[str, dict[str, int]] = {}

    if fmt in ("sms", "both"):
        l_path = out_dir / f"{stem}_L.sms"
        r_path = out_dir / f"{stem}_R.sms"
        p_path = out_dir / f"{stem}_P.sms"
        write_sms(l_path, f"Zortex <{m},{n},{p}> rank={rank} left HM matrix (sha256={sha256[:16]})", rank, m * n, l_entries)
        write_sms(r_path, f"Zortex <{m},{n},{p}> rank={rank} right HM matrix (sha256={sha256[:16]})", rank, n * p, r_entries)
        write_sms(p_path, f"Zortex <{m},{n},{p}> rank={rank} product HM matrix (sha256={sha256[:16]})", m * p, rank, p_entries)
        if check:
            cm, ck, cp, nnz_checked = check_sms_mm(l_path, r_path, p_path)
            if (cm, ck, cp) != (m, n, p) or nnz_checked != nnz_total:
                raise ValueError(f"LRP2MM recovered {(cm, ck, cp)} != {(m, n, p)}")
        sms_files = [str(l_path), str(r_path), str(p_path)]

    if fmt in ("slp", "both"):
        l_slp = out_dir / f"{stem}_L.slp"
        r_slp = out_dir / f"{stem}_R.slp"
        p_slp = out_dir / f"{stem}_P.slp"
        slp_stats["L"] = write_slp(l_slp, f"Zortex <{m},{n},{p}> rank={rank} left SLP (sha256={sha256[:16]})", rank, m * n, l_entries, cse=cse, tmp_prefix="x")
        slp_stats["R"] = write_slp(r_slp, f"Zortex <{m},{n},{p}> rank={rank} right SLP (sha256={sha256[:16]})", rank, n * p, r_entries, cse=cse, tmp_prefix="y")
        slp_stats["P"] = write_slp(p_slp, f"Zortex <{m},{n},{p}> rank={rank} product SLP (sha256={sha256[:16]})", m * p, rank, p_entries, cse=cse, tmp_prefix="z")
        if check:
            check_slp_mm(l_slp, r_slp, p_slp, dims, rank)
        slp_files = [str(l_slp), str(r_slp), str(p_slp)]

    return {
        "certificate": str(cert_path),
        "dims": [m, n, p],
        "rank": rank,
        "format": fmt,
        "nnz": [len(l_entries), len(r_entries), len(p_entries)],
        "nnz_total": nnz_total,
        "files": sms_files if fmt == "sms" else (slp_files if fmt == "slp" else sms_files + slp_files),
        "sms_files": sms_files,
        "slp_files": slp_files,
        "slp_stats": slp_stats,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path, help="Path to a .json or .json.gz certificate")
    parser.add_argument("--out-dir", type=Path, required=True, help="Directory for <prefix>_{L,R,P}.{sms,slp}")
    parser.add_argument("--prefix", default=None, help="Filename prefix (default: <m>x<n>x<p>_<rank>)")
    parser.add_argument("--format", dest="fmt", choices=("sms", "slp", "both"), default="sms",
                        help="Output format: 'sms' (default), 'slp' (PLinOpt straight-line program), or 'both'")
    parser.add_argument("--slp", action="store_true", help="Shorthand for --format slp")
    parser.add_argument("--no-cse", action="store_true", help="Disable greedy 2-term CSE when emitting .slp")
    parser.add_argument("--no-check", action="store_true", help="Skip exact rational self-check of written files")
    args = parser.parse_args()

    fmt = "slp" if args.slp and args.fmt == "sms" else args.fmt
    info = export_certificate(
        args.certificate,
        args.out_dir,
        prefix=args.prefix,
        check=not args.no_check,
        fmt=fmt,
        cse=not args.no_cse,
    )
    m, n, p = info["dims"]
    stem = args.prefix or f"{m}x{n}x{p}_{info['rank']}"
    if info["sms_files"]:
        print(f"[PASS] Exported SMS <{m},{n},{p}> rank={info['rank']} ({info['nnz_total']} nonzeros) -> {args.out_dir}/{stem}_{{L,R,P}}.sms")
        print(f"       PLinOpt MMchecker : ./bin/MMchecker {args.out_dir}/{stem}_{{L,R,P}}.sms")
    if info["slp_files"]:
        s = info["slp_stats"]
        adds_tot = s["L"]["adds"] + s["R"]["adds"] + s["P"]["adds"]
        scales_tot = s["L"]["scales"] + s["R"]["scales"] + s["P"]["scales"]
        print(f"[PASS] Exported SLP <{m},{n},{p}> rank={info['rank']} (adds={adds_tot}, scales={scales_tot}) -> {args.out_dir}/{stem}_{{L,R,P}}.slp")
        print(f"       PLinOpt SLPchecker: ./bin/SLPchecker {args.out_dir}/{stem}_L.slp")


if __name__ == "__main__":
    main()
