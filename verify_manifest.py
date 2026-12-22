#!/usr/bin/env python3
"""Validate certificate identity, coverage and arithmetic bounds before verification.

This checks the *inputs* to verify_json_exact.cpp. It does not check the Brent
equations; run reproduce_world_records.py for that independent computation.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import gzip
import hashlib
import json
from math import lcm, prod
from pathlib import Path
import time

BASELINE_SHA256 = "d02947a0312886b82ccd552539a70c2f0354cbe1c6fc5c0e39c38fa6df64e92e"
INT64_MAX = (1 << 63) - 1
INT128_MAX = (1 << 127) - 1


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def load_manifest(base: Path) -> list[dict]:
    """Return the 482 normalized targets after validating catalog, ring purity, and inventory."""
    baseline_bytes = (base / "fmm_sota.json").read_bytes()
    digest = hashlib.sha256(baseline_bytes).hexdigest()
    require(digest == BASELINE_SHA256, f"Baseline SHA-256 mismatch: {digest}")
    baseline_doc = json.loads(baseline_bytes)
    baseline = {tuple(sorted(e["format"])): e["rank"] for e in baseline_doc["entries"]}
    require(len(baseline) == len(baseline_doc["entries"]) == 5456,
            "Expected 5,456 unique baseline formats")
    rows = json.loads((base / "all_438_certified_manifest.json").read_bytes())
    require(len(rows) == 424, f"Expected 424 irreducible primary records, found {len(rows)}")
    formats: set[tuple] = set()
    targets = []
    for row in rows:
        dims = tuple(row["oriented_dims"])
        key = tuple(sorted(row["format"]))
        require(len(dims) == 3 and all(type(d) is int and d > 0 for d in dims),
                f"Invalid dimensions: {dims}")
        require(tuple(sorted(dims)) == key and key not in formats,
                f"Duplicate or inconsistent format: {key}")
        formats.add(key)
        require(key in baseline and row["sota_rank"] == baseline[key],
                f"Baseline rank mismatch for {key}")
        require(type(row["new_rank"]) is int and 0 < row["new_rank"] < baseline[key],
                f"No strict baseline improvement for {key}")
        require(row["ring"] in ("Z", "ZT"),
                f"Expected pure-integer ring Z or ZT (no Q denominators) for {key}, got {row['ring']!r}")
        require(row["delta"] == row["new_rank"] - baseline[key],
                f"Rank delta mismatch for {key}")
        equations = prod(dims) ** 2
        require(row["brent_equations_checked"] == equations,
                f"Equation count mismatch for {key}")
        require(row["exact_residual"] == 0, f"Nonzero recorded residual for {key}")
        targets.append(dict(
            file=row["file"], json_sha256=row["json_sha256"],
            gzip_bytes=row["gzip_bytes"], oriented_dims=list(dims), format=list(key),
            rank=row["new_rank"], ring=row["ring"],
            brent_equations_checked=equations, dense_bytes=16 * equations,
            sota_rank=baseline[key], variant=False,
        ))
        if "pure_zt_variant" in row:
            variant = row["pure_zt_variant"]
            rank = variant["rank_zt"]
            require(type(rank) is int and row["new_rank"] <= rank < baseline[key],
                    f"Invalid ternary variant rank for {key}")
            require(variant["delta_zt"] == rank - baseline[key],
                    f"Ternary rank delta mismatch for {key}")
            targets.append(dict(
                file=variant["file_zt"], json_sha256=variant["json_sha256_zt"],
                gzip_bytes=variant["gzip_bytes_zt"], oriented_dims=list(dims),
                format=list(key), rank=rank, ring="ZT",
                brent_equations_checked=equations, dense_bytes=16 * equations,
                sota_rank=baseline[key], variant=True,
            ))
    require(len(targets) == 482, f"Expected 482 certificates, found {len(targets)}")
    expected = {target["file"] for target in targets}
    require(len(expected) == len(targets), "Duplicate certificate filenames")
    actual = {p.relative_to(base).as_posix()
              for p in (base / "schemes_all_438").glob("*.json.gz")}
    require(actual == expected,
            f"Certificate inventory mismatch: missing={sorted(expected - actual)}, "
            f"extra={sorted(actual - expected)}")
    return targets


def validate_certificate(base: Path, target: dict) -> dict:
    """Check bytes/schema and prove the C++ arithmetic fits its integer types.

    For row r, compute its denominator-cleared maximum absolute U, V and W
    coefficients. Their product times the common-denominator multiplier bounds
    every contribution to every tensor coordinate. Summing these bounds over all
    rows, then adding the target coefficient, bounds every partial accumulator.
    Python integers are unbounded, so this bound cannot itself silently overflow.
    """
    path = base / target["file"]
    require(path.stat().st_size == target["gzip_bytes"], f"Size mismatch: {path.name}")
    with gzip.open(path, "rb") as source:
        raw = source.read()
    digest = hashlib.sha256(raw).hexdigest()
    require(digest == target["json_sha256"], f"JSON SHA-256 mismatch: {path.name}")
    data = json.loads(raw)
    del raw
    dims = data["n"]
    dims = [dims] * 3 if type(dims) is int else dims
    require(dims == target["oriented_dims"], f"Dimension mismatch: {path.name}")
    m, n, p = dims
    rank = target["rank"]
    matrices = [data[letter] for letter in ("u", "v", "w")]
    widths = [m * n, n * p, p * m]
    require(all(len(mat) == rank for mat in matrices), f"Rank mismatch: {path.name}")
    values: dict[int | str, Fraction] = {}
    all_integral = True
    all_ternary = True
    row_bounds = []
    common_denominator = 1
    for r in range(rank):
        scales = []
        maxima = []
        for mat, width in zip(matrices, widths):
            row = mat[r]
            require(len(row) == width, f"Row width mismatch: {path.name}, row {r}")
            coefficients = []
            for x in set(row):
                require(type(x) in (int, str), f"Non-exact coefficient: {x!r}")
                if x not in values:
                    # The C++ reader accepts signed integers or a/b strings.
                    # Restrict strings to that grammar rather than silently
                    # accepting decimals or scientific notation as Fraction does.
                    if isinstance(x, str):
                        parts = x.split("/")
                        require(len(parts) <= 2 and bool(parts[0]) and
                                parts[0].lstrip("+-").isdigit() and
                                (len(parts) == 1 or (parts[1].isdigit() and int(parts[1]) > 0)),
                                f"Unsupported coefficient syntax: {x!r}")
                        require(abs(int(parts[0])) <= INT64_MAX and
                                (len(parts) == 1 or int(parts[1]) <= INT64_MAX),
                                f"Coefficient exceeds C++ input range: {x!r}")
                    else:
                        require(abs(x) <= INT64_MAX, f"Coefficient exceeds int64: {x}")
                    values[x] = Fraction(x)
                coefficient = values[x]
                coefficients.append(coefficient)
                all_integral &= coefficient.denominator == 1
                all_ternary &= coefficient.denominator == 1 and abs(coefficient.numerator) <= 1
            scale = lcm(*(f.denominator for f in coefficients))
            maximum = max((abs(f.numerator) * (scale // f.denominator)
                           for f in coefficients), default=0)
            require(scale <= INT128_MAX and maximum <= INT128_MAX,
                    f"Scaled coefficient exceeds int128: {path.name}, row {r}")
            scales.append(scale)
            maxima.append(maximum)
        row_scale = prod(scales)
        require(row_scale <= INT128_MAX,
                f"Row denominator exceeds int128: {path.name}, row {r}")
        common_denominator = lcm(common_denominator, row_scale)
        require(common_denominator <= INT128_MAX,
                f"Global denominator exceeds int128: {path.name}")
        row_bounds.append((row_scale, maxima))
    # Bound all multiplication intermediates, including ones preceding a zero
    # coefficient. The C++ sparse loops skip zeros but this remains conservative.
    accumulator_bound = common_denominator
    for row_scale, maxima in row_bounds:
        term_bound = common_denominator // row_scale
        for maximum in maxima:
            term_bound *= maximum
            require(term_bound <= INT128_MAX,
                    f"Tensor product intermediate exceeds int128: {path.name}")
        accumulator_bound += term_bound
    require(accumulator_bound <= INT128_MAX,
            f"Accumulator bound exceeds int128: {path.name}")
    ring = "ZT" if all_ternary else ("Z" if all_integral else "Q")
    require(ring == target["ring"],
            f"Coefficient ring mismatch: {path.name}: observed {ring}, expected {target['ring']}")
    return {**target, "common_denominator": common_denominator,
            "max_accumulator_bound": accumulator_bound}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory-only", action="store_true",
                        help="check baseline, manifest and filenames without parsing certificates")
    args = parser.parse_args()
    base = Path(__file__).resolve().parent
    start = time.monotonic()
    targets = load_manifest(base)
    best = [target for target in targets if not target["variant"]]
    ternary_formats = {tuple(target["format"]) for target in targets if target["ring"] == "ZT"}
    print(f"PASS baseline SHA-256: {BASELINE_SHA256}", flush=True)
    print(f"PASS inventory: {len(best)} primary formats + {len(targets) - len(best)} variants = {len(targets)} files", flush=True)
    print(f"PASS catalog arithmetic: {sum(t['sota_rank'] - t['rank'] for t in best):,} rank reductions; "
          f"{len(ternary_formats)} ternary formats; primary rings {dict(Counter(t['ring'] for t in best))}", flush=True)
    if not args.inventory_only:
        maximum = 0
        for i, target in enumerate(targets, 1):
            checked = validate_certificate(base, target)
            maximum = max(maximum, checked["max_accumulator_bound"])
            if i % 50 == 0 or i == len(targets):
                print(f"PASS file preflight: {i}/{len(targets)}", flush=True)
        print(f"PASS all decompressed hashes, dimensions, ranks, rings and int128 bounds; "
              f"maximum conservative accumulator bound={maximum}", flush=True)
    print(f"Input validation complete in {time.monotonic() - start:.2f}s. Brent equations were not evaluated.")


if __name__ == "__main__":
    main()
