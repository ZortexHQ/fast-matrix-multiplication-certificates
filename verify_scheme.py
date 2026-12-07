#!/usr/bin/env python3
"""Exact matrix multiplication certificate verification using the Python standard library.

JSON and JSON.GZ inputs are checked over fractions.Fraction with unbounded integers.
The checker compares every nonzero coefficient of the reconstructed tensor against
matrix multiplication; omitted coefficients are zero. Text/bitmask inputs retain
the separate exact F_2 checker. A nonzero residual exits with status 1.
"""

from __future__ import annotations
from fractions import Fraction
import gzip
import json
import re
import sys
import time
from pathlib import Path

TERM_RE = re.compile(r"([abc])(\d+)_?(\d+)")


def verify_json_exact_z_q(path: Path) -> tuple[tuple[int, int, int], int, int, str]:
    data = json.loads(gzip.decompress(path.read_bytes()) if path.suffix == ".gz" else path.read_bytes())
    n_raw = data["n"]
    m, n, p = (n_raw, n_raw, n_raw) if isinstance(n_raw, int) else tuple(n_raw)
    u, v, w = data["u"], data["v"], data["w"]
    rk = len(u)
    if data.get("m", rk) != rk:
        raise ValueError("Declared multiplication count differs from coefficient rows")
    assert len(v) == rk and len(w) == rk
    assert all(len(row) == m * n for row in u)
    assert all(len(row) == n * p for row in v)
    assert all(len(row) == p * m for row in w)

    def to_f(x):
        return Fraction(str(x)) if not isinstance(x, int) else Fraction(x, 1)

    uf = [[to_f(x) for x in row] for row in u]
    vf = [[to_f(x) for x in row] for row in v]
    wf = [[to_f(x) for x in row] for row in w]

    coeff_set = {x for mat in (uf, vf, wf) for row in mat for x in row}
    if coeff_set.issubset({Fraction(-1), Fraction(0), Fraction(1)}):
        ring = "ZT={-1,0,+1}"
    elif all(x.denominator == 1 for x in coeff_set):
        ring = "Z"
    else:
        ring = "Q"

    got: dict[tuple[int, int, int], Fraction] = {}
    for r in range(rk):
        nu = [(i, x) for i, x in enumerate(uf[r]) if x != 0]
        nv = [(j, x) for j, x in enumerate(vf[r]) if x != 0]
        nw = [(k, x) for k, x in enumerate(wf[r]) if x != 0]
        for i, xu in nu:
            for j, xv in nv:
                uv = xu * xv
                for k, xw in nw:
                    key = (i, j, k)
                    got[key] = got.get(key, Fraction(0, 1)) + uv * xw

    want: dict[tuple[int, int, int], Fraction] = {}
    for i1 in range(m):
        for k in range(n):
            ui = i1 * n + k
            for j2 in range(p):
                want[(ui, k * p + j2, j2 * m + i1)] = Fraction(1, 1)

    errs = sum(1 for key in (set(got.keys()) | set(want.keys())) if got.get(key, Fraction(0, 1)) != want.get(key, Fraction(0, 1)))
    return (m, n, p), rk, errs, ring


def parse_scheme_file(path: Path, force_n: int | None = None):
    lines = [ln.strip() for ln in path.read_text().splitlines() if ln.strip() and not ln.strip().startswith("#")]
    if not lines:
        raise ValueError(f"Empty scheme file: {path}")

    # Format 2: header "dims m n p" + integer bitmask triples
    if lines[0].startswith("DIMS "):
        _, ms, ns, ps = lines[0].split()
        m, n, p = int(ms), int(ns), int(ps)
        triples = []
        for ln in lines[1:]:
            parts = ln.replace(",", " ").split()
            if len(parts) != 3:
                raise ValueError(f"Invalid bitmask line: {ln}")
            a = int(parts[0], 0)
            b = int(parts[1], 0)
            c = int(parts[2], 0)
            if a and b and c:
                triples.append((a, b, c))
        return m, n, p, triples

    # Format 1: algebraic lines "(a13+...)*(b12+...)*(c13+...)"
    max_i = max_j = max_k = 0
    parsed_factors = []
    for ln in lines:
        f_entries = {"a": [], "b": [], "c": []}
        for match in TERM_RE.finditer(ln):
            var, r_s, c_s = match.group(1), int(match.group(2)), int(match.group(3))
            f_entries[var].append((r_s - 1, c_s - 1))
            if var == "a":
                max_i = max(max_i, r_s)
                max_k = max(max_k, c_s)
            elif var == "b":
                max_k = max(max_k, r_s)
                max_j = max(max_j, c_s)
            elif var == "c":
                max_j = max(max_j, r_s)
                max_i = max(max_i, c_s)
        if not (f_entries["a"] and f_entries["b"] and f_entries["c"]):
            raise ValueError(f"Expected a, b, c factors in line, got: {ln}")
        parsed_factors.append(f_entries)

    if force_n is not None:
        m = n = p = force_n
    else:
        m, k_dim, p_dim = max_i, max_k, max_j
        m, n, p = m, k_dim, p_dim

    triples = []
    for f_entries in parsed_factors:
        a_mask = 0
        for r, c in f_entries["a"]:
            a_mask ^= 1 << (r * n + c)
        b_mask = 0
        for r, c in f_entries["b"]:
            b_mask ^= 1 << (r * p + c)
        c_mask = 0
        for r, c in f_entries["c"]:
            c_mask ^= 1 << (r * m + c)
        if a_mask and b_mask and c_mask:
            triples.append((a_mask, b_mask, c_mask))

    return m, n, p, triples


def verify_f2_tensor(m: int, n: int, p: int, triples: list[tuple[int, int, int]]) -> tuple[int, int]:
    """
    Exact bit-parallel F_2 tensor verification.
    For each basis entry (u in [0..m*n), v in [0..n*p)), accumulates the XOR of c_mask
    over all triples having bit u set in a_mask and bit v set in b_mask, then compares
    against the exact target matrix multiplication tensor M_{m,n,p}.
    Complexity: O(R * m*n + m*n * n*p) bitwise XORs (< 1 ms for n <= 8).
    """
    mn = m * n
    np_ = n * p
    pm = p * m

    # Group (b_mask, c_mask) or accumulate per u: for each u in 0..mn, and each v in 0..np_,
    # slice_c[u][v] is a pm-bit integer of C entries.
    # Even faster: for each triple (a, b, c), iterate set bits u of a and v of b!
    slices = [[0] * np_ for _ in range(mn)]
    for a, b, c in triples:
        ua = a
        while ua:
            lsb_u = ua & -ua
            u = lsb_u.bit_length() - 1
            ua ^= lsb_u
            vb = b
            while vb:
                lsb_v = vb & -vb
                v = lsb_v.bit_length() - 1
                vb ^= lsb_v
                slices[u][v] ^= c

    # Target M_{m,n,p}: a_{i,k} * b_{k',j} * c_{j',i'} has coefficient 1 iff k == k',
    # with j' = j and i' = i -> c index w = j * m + i.
    residual_errors = 0
    for i in range(m):
        for k in range(n):
            u = i * n + k
            row_u = slices[u]
            for k2 in range(n):
                for j in range(p):
                    v = k2 * p + j
                    expected_c = (1 << (j * m + i)) if (k == k2) else 0
                    diff = row_u[v] ^ expected_c
                    if diff:
                        residual_errors += bin(diff).count("1")

    return len(triples), residual_errors


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 verify_scheme.py <scheme_file> [scheme_file2 ...]", file=sys.stderr)
        sys.exit(2)

    all_ok = True
    for arg in sys.argv[1:]:
        t0 = time.perf_counter()
        path = Path(arg)
        if path.name.lower().endswith((".json", ".json.gz")):
            (m, n, p), rank, errs, ring = verify_json_exact_z_q(path)
            dt_ms = (time.perf_counter() - t0) * 1000.0
            status = f"PASS (EXACT {ring} MM SCHEME)" if errs == 0 else f"FAIL (exact_residual={errs})"
            print(f"[{status}] {path.name}: <{m},{n},{p}> rank={rank} exact_residual={errs} ({dt_ms:.2f} ms)")
            if errs != 0:
                all_ok = False
            continue
        m, n, p, triples = parse_scheme_file(path)
        rank, errs = verify_f2_tensor(m, n, p, triples)
        dt_ms = (time.perf_counter() - t0) * 1000.0
        status = "PASS (EXACT F2 MM SCHEME)" if errs == 0 else f"FAIL (residual_hamming={errs})"
        print(f"[{status}] {path.name}: <{m},{n},{p}> rank={rank} residual={errs} ({dt_ms:.2f} ms)")
        if errs != 0:
            all_ok = False

    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
