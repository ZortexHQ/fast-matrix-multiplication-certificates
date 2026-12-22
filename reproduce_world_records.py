#!/usr/bin/env python3
"""Verify committed FMM certificates and the pinned baseline comparison.

Default: three featured certificates. --all: exactly the 482 manifest targets (424 irreducible pure-Z/ZT primary + 58 extra ternary variants).
No search or materialization runs implicitly. See docs/VERIFY.md for prerequisites.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import time

import verify_catalog as bpr
import verify_manifest as vm
import verify_scheme as vs

FEATURED = {(4, 12, 26), (16, 18, 19), (15, 28, 31)}


def compile_verifier(base: Path) -> Path:
    compiler = shlex.split(os.environ["CXX"]) if os.environ.get("CXX") else []
    if not compiler:
        found = next((shutil.which(c) for c in ("c++", "g++", "clang++") if shutil.which(c)), None)
        if not found:
            raise RuntimeError("Install a C++17 compiler and zlib headers, or use verify_scheme.py for a Python-only check.")
        compiler = [found]
    binary = base / "verify_json_exact"
    subprocess.run(compiler + ["-std=c++17", "-O3", str(base / "verify_json_exact.cpp"), "-lz", "-o", str(binary)], check=True)
    return binary


def verify_one(base: Path, binary: Path, target: dict) -> str:
    # Check file identity, shape and arithmetic bounds before the native checker.
    vm.validate_certificate(base, target)
    result = subprocess.run([str(binary), str(base / target["file"])], capture_output=True, text=True, check=True)
    lines = [line for line in result.stdout.splitlines() if line]
    if len(lines) != 1:
        raise RuntimeError(f"Expected one result for {target['file']}: {result.stdout}")
    line = lines[0]
    match = re.search(r"\[PASS\].*: <(\d+),(\d+),(\d+)> rank=(\d+) ring=(\S+) exact_residual=0 \((\d+) Brent eqs checked\)$", line)
    if not match:
        raise RuntimeError(line)
    dims = [int(match[i]) for i in (1, 2, 3)]
    if dims != list(target["oriented_dims"]) or int(match[4]) != target["rank"] or int(match[6]) != target["brent_equations_checked"]:
        raise RuntimeError(f"Verifier result disagrees with manifest: {line}")
    return line.replace(str(base) + "/", "")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--all", action="store_true", help="verify all 482 manifest certificates")
    selection.add_argument("--format", metavar="MxNxP", help="verify one format and its optional ternary variant")
    parser.add_argument("--jobs", type=int, default=1, help="concurrent native checks (default: 1)")
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs must be at least 1")

    start = time.perf_counter()
    base = Path(__file__).resolve().parent
    targets = vm.load_manifest(base)
    if args.format:
        try:
            wanted = tuple(sorted(int(n) for n in args.format.lower().split("x")))
        except ValueError:
            parser.error("--format must have three integer dimensions, e.g. 4x12x26")
        if len(wanted) != 3:
            parser.error("--format must have three dimensions")
        targets = [t for t in targets if tuple(t["format"]) == wanted]
        if not targets:
            parser.error("format is absent from the explicit certificate manifest")
    elif not args.all:
        targets = [t for t in targets if tuple(t["format"]) in FEATURED and not t["variant"]]

    print("[1/4] Pinned baseline SHA-256 and complete 482-file pure-Z/ZT inventory match.", flush=True)
    binary = compile_verifier(base)
    print(f"[2/4] Checking hashes, coefficient bounds and all Brent equations for {len(targets)} certificates; jobs={args.jobs}.", flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        for line in pool.map(lambda target: verify_one(base, binary, target), targets):
            print(line, flush=True)

    dual = [t for t in targets if tuple(t["format"]) == (4, 12, 26)]
    if dual:
        print("[3/4] Independent Python Fraction check of the 840-product example.", flush=True)
        dims, rank, residual, ring = vs.verify_json_exact_z_q(base / dual[0]["file"])
        if residual != 0 or rank != 840 or tuple(dims) != (4, 12, 26):
            raise RuntimeError("Python Fraction check failed")
        print(f"[PASS] Fraction: <4,12,26> rank=840 ring={ring} exact_residual=0", flush=True)
    else:
        print("[3/4] Python dual-check not selected (it covers the 4x12x26 example).", flush=True)

    old_doc = json.loads((base / "fmm_sota.json").read_text())
    new_doc = json.loads((base / "catalog/improved_ranks.json").read_text())
    improvements = bpr.verify_schema_and_closure(new_doc, old_doc)
    manifest = json.loads((base / "all_438_certified_manifest.json").read_text())
    expected = bpr.close_rank_grid(old_doc, {tuple(r["format"]): r["new_rank"] for r in manifest})
    if any(e["rank"] != expected[tuple(e["format"])] for e in new_doc["entries"]):
        raise RuntimeError("Catalog update differs from closure of the explicit ranks")
    if improvements != 517:
        raise RuntimeError(f"Expected 517 catalog improvements; got {improvements}")
    print(f"[4/4] Catalog reproduced: 517 improved entries = {len(manifest)} irreducible explicit (100% Z/ZT) + {517 - len(manifest)} consequences; zero closure violations.", flush=True)
    equations = sum(t["brent_equations_checked"] for t in targets)
    formats = len({tuple(t["format"]) for t in targets})
    print(f"\nPASS: {len(targets)}/{len(targets)} selected certificates, {formats} formats, {equations:,} scalar equations; {time.perf_counter()-start:.2f}s.", flush=True)
    if not args.all:
        print("The full 482-certificate equation check requires --all. Inventory and catalog checks do not imply unselected identities were checked.")


if __name__ == "__main__":
    main()
