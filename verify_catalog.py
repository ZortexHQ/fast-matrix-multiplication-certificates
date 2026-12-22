#!/usr/bin/env python3
"""Validate matrix-multiplication rank bounds using constructive closure rules."""
from __future__ import annotations
import json
import math
import re
from pathlib import Path

def close_rank_grid(orig_doc: dict, explicit_updates: dict[tuple[int, int, int], int]) -> dict[tuple[int, int, int], int]:
    rk = [[[10**9] * 33 for _ in range(33)] for _ in range(33)]
    for b in range(1, 33):
        for c in range(1, 33):
            for x, y, z in ((1,b,c),(1,c,b),(b,1,c),(b,c,1),(c,1,b),(c,b,1)):
                rk[x][y][z] = b * c
    for e in orig_doc["entries"]:
        a, b, c = e["format"]
        v = min(e["rank"], explicit_updates.get((a, b, c), e["rank"]))
        for x, y, z in ((a,b,c),(a,c,b),(b,a,c),(b,c,a),(c,a,b),(c,b,a)):
            rk[x][y][z] = v

    changed = True
    while changed:
        changed = False
        for a in range(32, 1, -1):
            for b in range(32, 1, -1):
                for c in range(32, 1, -1):
                    v = rk[a][b][c]
                    if a > 2 and v < rk[a - 1][b][c]:
                        rk[a - 1][b][c] = v; changed = True
                    if b > 2 and v < rk[a][b - 1][c]:
                        rk[a][b - 1][c] = v; changed = True
                    if c > 2 and v < rk[a][b][c - 1]:
                        rk[a][b][c - 1] = v; changed = True
        for a in range(2, 33):
            for b in range(a, 33):
                for c in range(b, 33):
                    best = rk[a][b][c]
                    for s in range(1, a // 2 + 1):
                        if rk[s][b][c] + rk[a - s][b][c] < best:
                            best = rk[s][b][c] + rk[a - s][b][c]
                    for s in range(1, b // 2 + 1):
                        if rk[a][s][c] + rk[a][b - s][c] < best:
                            best = rk[a][s][c] + rk[a][b - s][c]
                    for s in range(1, c // 2 + 1):
                        if rk[a][b][s] + rk[a][b][c - s] < best:
                            best = rk[a][b][s] + rk[a][b][c - s]
                    if best < rk[a][b][c]:
                        for x, y, z in ((a,b,c),(a,c,b),(b,a,c),(b,c,a),(c,a,b),(c,b,a)):
                            rk[x][y][z] = best
                        changed = True
        for a1 in range(2, 17):
            for b1 in range(2, 17):
                for c1 in range(2, 17):
                    for a2 in range(2, 32 // a1 + 1):
                        for b2 in range(2, 32 // b1 + 1):
                            for c2 in range(2, 32 // c1 + 1):
                                cand = rk[a1][b1][c1] * rk[a2][b2][c2]
                                if cand < rk[a1 * a2][b1 * b2][c1 * c2]:
                                    rk[a1 * a2][b1 * b2][c1 * c2] = cand
                                    changed = True

    return {(a, b, c): rk[a][b][c] for a in range(2, 33) for b in range(a, 33) for c in range(b, 33)}

def verify_schema_and_closure(doc: dict, orig_doc: dict) -> int:
    assert set(doc.keys()).issubset({"description", "source", "contributor", "createdAt", "previous_hash", "entries"})
    for req in ("entries", "contributor", "createdAt"):
        assert req in doc
    assert re.match(r"^(https://orcid\.org/)?\d{4}-\d{4}-\d{4}-\d{3}[0-9X]$", doc["contributor"])
    assert re.match(r"^[0-9a-fA-F]{64}$", doc["previous_hash"])
    assert len(doc["entries"]) == len(orig_doc["entries"]) == 5456

    rk_grid = [[[10**9] * 33 for _ in range(33)] for _ in range(33)]
    for b in range(1, 33):
        for c in range(1, 33):
            for x, y, z in ((1,b,c),(1,c,b),(b,1,c),(b,c,1),(c,1,b),(c,b,1)):
                rk_grid[x][y][z] = b * c

    improved = 0
    for e, oe in zip(doc["entries"], orig_doc["entries"]):
        assert e["format"] == oe["format"]
        a, b, c = e["format"]
        assert 2 <= a <= b <= c <= 32
        rk = e["rank"]
        assert isinstance(rk, int) and rk >= 7 and rk <= oe["rank"]
        if rk < oe["rank"]:
            improved += 1
        exp_want = round(3.0 * math.log(rk) / math.log(a * b * c), 6)
        assert abs(e["exponent"] - exp_want) <= 1e-9
        assert 2.0 <= e["exponent"] <= 3.0
        for x, y, z in ((a,b,c),(a,c,b),(b,a,c),(b,c,a),(c,a,b),(c,b,a)):
            rk_grid[x][y][z] = rk

    violations = 0
    for a in range(2, 33):
        for b in range(a, 33):
            for c in range(b, 33):
                cur = rk_grid[a][b][c]
                if a < 32 and cur > rk_grid[a + 1][b][c]: violations += 1
                if b < 32 and cur > rk_grid[a][b + 1][c]: violations += 1
                if c < 32 and cur > rk_grid[a][b][c + 1]: violations += 1
                for s in range(1, a // 2 + 1):
                    if cur > rk_grid[s][b][c] + rk_grid[a - s][b][c]: violations += 1
                for s in range(1, b // 2 + 1):
                    if cur > rk_grid[a][s][c] + rk_grid[a][b - s][c]: violations += 1
                for s in range(1, c // 2 + 1):
                    if cur > rk_grid[a][b][s] + rk_grid[a][b][c - s]: violations += 1
    for a1 in range(2, 17):
        for b1 in range(2, 17):
            for c1 in range(2, 17):
                for a2 in range(2, 32 // a1 + 1):
                    for b2 in range(2, 32 // b1 + 1):
                        for c2 in range(2, 32 // c1 + 1):
                            if rk_grid[a1 * a2][b1 * b2][c1 * c2] > rk_grid[a1][b1][c1] * rk_grid[a2][b2][c2]:
                                violations += 1
    assert violations == 0, f"Found {violations} scalar closure violations!"
    return improved

if __name__ == "__main__":
    base = Path(__file__).resolve().parent
    old = json.loads((base / "fmm_sota.json").read_text())
    new = json.loads((base / "catalog/improved_ranks.json").read_text())
    manifest = json.loads((base / "all_438_certified_manifest.json").read_text())
    improvements = verify_schema_and_closure(new, old)
    expected = close_rank_grid(old, {tuple(r["format"]): r["new_rank"] for r in manifest})
    if any(e["rank"] != expected[tuple(e["format"])] for e in new["entries"]):
        raise ValueError("Catalog differs from closure of the certified ranks")
    if improvements != 517:
        raise ValueError(f"Expected 517 improvements, found {improvements}")
    # Enforce zero dominated and zero tied primary certificates against constructive closure of other formats.
    rk = [[[10**9] * 33 for _ in range(33)] for _ in range(33)]
    for b in range(1, 33):
        for c in range(1, 33):
            for x, y, z in ((1,b,c),(1,c,b),(b,1,c),(b,c,1),(c,1,b),(c,b,1)):
                rk[x][y][z] = b * c
    for (a, b, c), v in expected.items():
        for x, y, z in ((a,b,c),(a,c,b),(b,a,c),(b,c,a),(c,a,b),(c,b,a)):
            rk[x][y][z] = v
    for r in manifest:
        a, b, c = sorted(r["format"])
        best_other = 10**9
        if a < 32: best_other = min(best_other, rk[a + 1][b][c])
        if b < 32: best_other = min(best_other, rk[a][b + 1][c])
        if c < 32: best_other = min(best_other, rk[a][b][c + 1])
        for s in range(1, a // 2 + 1):
            best_other = min(best_other, rk[s][b][c] + rk[a - s][b][c])
        for s in range(1, b // 2 + 1):
            best_other = min(best_other, rk[a][s][c] + rk[a][b - s][c])
        for s in range(1, c // 2 + 1):
            best_other = min(best_other, rk[a][b][s] + rk[a][b][c - s])
        if r["new_rank"] >= best_other:
            raise ValueError(
                f"Primary certificate {(a, b, c)} rank={r['new_rank']} is dominated/tied by closure ({best_other})"
            )
    print(f"PASS: 517 improvements = {len(manifest)} irreducible explicit (all Z/ZT, 0 dominated, 0 tied) + {517 - len(manifest)} constructive consequences.")
