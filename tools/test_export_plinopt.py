#!/usr/bin/env python3
"""Unit and integration tests for tools/export_plinopt.py (SMS and SLP exporters)."""
from __future__ import annotations

from fractions import Fraction
import json
import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import export_plinopt as ep


class ExportPlinoptTests(unittest.TestCase):
    def test_winograd_2x2x2_reference_sms(self) -> None:
        # Upstream PLinOpt reference: data/2x2x2_7_Winograd_{L,R,P}.sms
        with tempfile.TemporaryDirectory() as tmp:
            td = pathlib.Path(tmp)
            (td / "L.sms").write_text(
                "# Winograd's left HM matrix (4 add)\n7 4 R\n"
                "1 1 -1\n1 3 1\n2 1 -1\n2 3 1\n2 4 1\n3 1 1\n4 4 1\n"
                "5 1 -1\n5 2 -1\n5 3 1\n5 4 1\n6 3 1\n6 4 1\n7 2 1\n0 0 0\n"
            )
            (td / "R.sms").write_text(
                "# Winograd's right HM matrix (4 add)\n7 4 R\n"
                "1 2 1\n1 4 -1\n2 1 -1\n2 2 1\n2 4 -1\n3 1 1\n4 1 -1\n"
                "4 2 1\n4 3 1\n4 4 -1\n5 4 1\n6 1 -1\n6 2 1\n7 3 1\n0 0 0\n"
            )
            (td / "P.sms").write_text(
                "# Winograd's product HM matrix (7 add)\n4 7 R\n"
                "1 3 1\n1 7 1\n2 3 1\n2 2 -1\n2 5 -1\n2 6 1\n3 3 1\n"
                "3 1 1\n3 2 -1\n3 4 1\n4 3 1\n4 1 1\n4 2 -1\n4 6 1\n0 0 0\n"
            )
            m, k, p, nnz = ep.check_sms_mm(td / "L.sms", td / "R.sms", td / "P.sms", trials=5)
            self.assertEqual((m, k, p), (2, 2, 2))
            self.assertEqual(nnz, 42)

    def test_exported_zt_z_and_rational_certificates_pass_sms_and_slp(self) -> None:
        repo_root = TOOLS_DIR.parent
        schemes_dir = repo_root / "schemes_all_438"
        samples = [
            ("RECORD_4x12x26_m840_ZT.json.gz", [4, 12, 26], 840),
            ("RECORD_10x19x30_m3416_Z.json.gz", [10, 19, 30], 3416),
            ("RECORD_11x18x28_m3276_Z.json.gz", [11, 18, 28], 3276),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            td = pathlib.Path(tmp)
            for fname, expected_dims, expected_rank in samples:
                info = ep.export_certificate(schemes_dir / fname, td, fmt="both")
                self.assertEqual(info["dims"], expected_dims)
                self.assertEqual(info["rank"], expected_rank)
                self.assertEqual(len(info["sms_files"]), 3)
                self.assertEqual(len(info["slp_files"]), 3)
                # Ensure CSE strictly saves operations on 4x12x26
                if fname == "RECORD_4x12x26_m840_ZT.json.gz":
                    self.assertGreater(info["slp_stats"]["L"]["temps"], 0)

    def test_slp_variable_first_rational_syntax_matches_plinopt(self) -> None:
        # Synthetic exact 2x2x2 Strassen with rescaled rational rows (2/3 and 3/2)
        # verifying PLinOpt variable-first `i0*2/3`, `i0/2`, `i0*3` grammar.
        u = [
            ["2/3", 0, 0, "2/3"],
            [0, 0, 1, 1],
            [1, 0, 0, 0],
            [0, 0, 0, 1],
            [1, 1, 0, 0],
            [-1, 0, 1, 0],
            [0, 1, 0, -1],
        ]
        v = [
            ["3/2", 0, 0, "3/2"],
            [1, 0, 0, 0],
            [0, "1/2", 0, "-1/2"],
            [-1, 0, 1, 0],
            [0, 0, 0, 1],
            [1, 1, 0, 0],
            [0, 0, 1, 1],
        ]
        w = [
            [1, 0, 0, 1],
            [0, 1, 0, -1],
            [0, 0, 2, 2],
            [1, 1, 0, 0],
            [-1, 0, 1, 0],
            [0, 0, 0, 1],
            [1, 0, 0, 0],
        ]
        with tempfile.TemporaryDirectory() as tmp:
            td = pathlib.Path(tmp)
            cert = td / "scaled_2x2.json"
            cert.write_text(json.dumps({"n": [2, 2, 2], "m": 7, "u": u, "v": v, "w": w}))
            info = ep.export_certificate(cert, td / "out", fmt="both")
            l_text = pathlib.Path(info["slp_files"][0]).read_text()
            r_text = pathlib.Path(info["slp_files"][1]).read_text()
            p_text = pathlib.Path(info["slp_files"][2]).read_text()
            self.assertIn("i0*2/3", l_text)
            self.assertIn("i1/2", r_text)
            self.assertIn("i2*2", p_text)

    def test_corrupted_sms_and_slp_entries_are_rejected(self) -> None:
        repo_root = TOOLS_DIR.parent
        schemes_dir = repo_root / "schemes_all_438"
        with tempfile.TemporaryDirectory() as tmp:
            td = pathlib.Path(tmp)
            info = ep.export_certificate(schemes_dir / "RECORD_4x12x26_m840_ZT.json.gz", td, fmt="both")
            p_sms = pathlib.Path(info["sms_files"][2])
            lines = p_sms.read_text().splitlines()
            idx = next(i for i, ln in enumerate(lines) if not ln.startswith("#") and not ln.endswith(" R"))
            r_s, c_s, v_s = lines[idx].split()
            lines[idx] = f"{r_s} {c_s} {-Fraction(v_s)}"
            p_sms.write_text("\n".join(lines) + "\n")
            with self.assertRaises(ValueError):
                ep.check_sms_mm(*(pathlib.Path(f) for f in info["sms_files"]))

            p_slp = pathlib.Path(info["slp_files"][2])
            slp_lines = p_slp.read_text().splitlines()
            o0_idx = next(i for i, ln in enumerate(slp_lines) if ln.startswith("o0:="))
            slp_lines[o0_idx] = "o0:=0;"
            p_slp.write_text("\n".join(slp_lines) + "\n")
            with self.assertRaises(ValueError):
                ep.check_slp_mm(*(pathlib.Path(f) for f in info["slp_files"]), (4, 12, 26), 840)


if __name__ == "__main__":
    unittest.main()
