#!/usr/bin/env python3
"""Standalone negative-control and validation tests for verify_json_exact.cpp."""
from __future__ import annotations

import gzip
import json
import pathlib
import shutil
import subprocess
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


def _compile_verifier(tmp_dir: pathlib.Path) -> pathlib.Path:
    compiler = next((shutil.which(c) for c in ("c++", "g++", "clang++") if shutil.which(c)), None)
    if not compiler:
        raise RuntimeError("No C++17 compiler found")
    binary = tmp_dir / "verify_json_exact"
    subprocess.run(
        [compiler, "-std=c++17", "-O2", str(REPO_ROOT / "verify_json_exact.cpp"), "-lz", "-o", str(binary)],
        check=True,
    )
    return binary


def _strassen_2x2() -> dict:
    # Exact 2x2x2 rank-7 Strassen decomposition in cyclic trace convention.
    u = [
        [1, 0, 0, 1],
        [0, 0, 1, 1],
        [1, 0, 0, 0],
        [0, 0, 0, 1],
        [1, 1, 0, 0],
        [-1, 0, 1, 0],
        [0, 1, 0, -1],
    ]
    v = [
        [1, 0, 0, 1],
        [1, 0, 0, 0],
        [0, 1, 0, -1],
        [-1, 0, 1, 0],
        [0, 0, 0, 1],
        [1, 1, 0, 0],
        [0, 0, 1, 1],
    ]
    w = [
        [1, 0, 0, 1],
        [0, 1, 0, -1],
        [0, 0, 1, 1],
        [1, 1, 0, 0],
        [-1, 0, 1, 0],
        [0, 0, 0, 1],
        [1, 0, 0, 0],
    ]
    return {"n": [2, 2, 2], "m": 7, "u": u, "v": v, "w": w}


class VerifyJsonExactStandaloneTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls._tmp = tempfile.TemporaryDirectory()
        cls.tmp = pathlib.Path(cls._tmp.name)
        cls.binary = _compile_verifier(cls.tmp)

    @classmethod
    def tearDownClass(cls) -> None:
        cls._tmp.cleanup()

    def _run_payload(self, text: str, gz: bool = False) -> subprocess.CompletedProcess:
        path = self.tmp / ("case.json.gz" if gz else "case.json")
        raw = text.encode("utf-8")
        path.write_bytes(gzip.compress(raw) if gz else raw)
        return subprocess.run([str(self.binary), str(path)], capture_output=True, text=True)

    def test_valid_plain_and_gz_pass(self) -> None:
        payload = json.dumps(_strassen_2x2())
        for gz in (False, True):
            res = self._run_payload(payload, gz=gz)
            self.assertEqual(res.returncode, 0, msg=res.stderr)
            self.assertIn("[PASS]", res.stdout)
            self.assertIn("exact_residual=0", res.stdout)

    def test_perturbed_entry_fails_brent_equations(self) -> None:
        doc = _strassen_2x2()
        doc["u"][0][0] = 0
        res = self._run_payload(json.dumps(doc))
        self.assertEqual(res.returncode, 1)
        self.assertIn("[FAIL]", res.stdout)

    def test_zero_denominator_rejected(self) -> None:
        doc = _strassen_2x2()
        doc["u"][0][0] = "1/0"
        res = self._run_payload(json.dumps(doc))
        self.assertEqual(res.returncode, 2)

    def test_decimal_coefficient_rejected(self) -> None:
        raw = json.dumps(_strassen_2x2()).replace("[1, 0, 0, 1]", "[1.0, 0, 0, 1]", 1)
        res = self._run_payload(raw)
        self.assertEqual(res.returncode, 2)

    def test_short_row_rejected_without_oob(self) -> None:
        doc = _strassen_2x2()
        doc["u"][0] = [1, 0, 0]
        res = self._run_payload(json.dumps(doc))
        self.assertEqual(res.returncode, 2)

    def test_declared_rank_mismatch_rejected(self) -> None:
        doc = _strassen_2x2()
        doc["m"] = 6
        res = self._run_payload(json.dumps(doc))
        self.assertEqual(res.returncode, 2)

    def test_malformed_json_and_missing_colon_rejected(self) -> None:
        for bad in (
            '{"n": [2, 2, 2], "u": [[1, 0, 0, 1]}',
            '{"n" [2, 2, 2]}',
            '{"n": [0, 2, 2], "u": [], "v": [], "w": []}',
            '{"n": [2, 2, 2], "u": [["1/2x", 0, 0, 1]], "v": [[1,0,0,1]], "w": [[1,0,0,1]]}',
        ):
            res = self._run_payload(bad)
            self.assertEqual(res.returncode, 2, msg=f"Should reject {bad!r}, got rc={res.returncode}")

    def test_int128_overflow_rejected(self) -> None:
        doc = _strassen_2x2()
        # Three huge int64 numerators whose triple product exceeds INT128_MAX
        big = 10**18
        doc["u"][0][0] = big
        doc["v"][0][0] = big
        doc["w"][0][0] = big
        res = self._run_payload(json.dumps(doc))
        self.assertEqual(res.returncode, 2)


if __name__ == "__main__":
    unittest.main()
