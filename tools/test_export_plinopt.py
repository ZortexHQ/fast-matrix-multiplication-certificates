#!/usr/bin/env python3
"""Unit and integration tests for tools/export_plinopt.py."""
from __future__ import annotations

from fractions import Fraction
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

    def test_exported_zt_z_q_certificates_pass_mmchecker(self) -> None:
        repo_root = TOOLS_DIR.parent
        schemes_dir = repo_root / "schemes_all_438"
        if not schemes_dir.exists():
            schemes_dir = pathlib.Path("/Users/kaynewest/.gemini/antigravity/scratch/fmm-tensor-rank-world-records/schemes_all_438")
        samples = [
            ("RECORD_4x12x26_m840_ZT.json.gz", [4, 12, 26], 840),
            ("RECORD_10x19x30_m3416_Z.json.gz", [10, 19, 30], 3416),
            ("RECORD_11x18x28_m3276_Q.json.gz", [11, 18, 28], 3276),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            td = pathlib.Path(tmp)
            for fname, expected_dims, expected_rank in samples:
                info = ep.export_certificate(schemes_dir / fname, td)
                self.assertEqual(info["dims"], expected_dims)
                self.assertEqual(info["rank"], expected_rank)

    def test_corrupted_sms_entry_is_rejected(self) -> None:
        repo_root = TOOLS_DIR.parent
        schemes_dir = repo_root / "schemes_all_438"
        if not schemes_dir.exists():
            schemes_dir = pathlib.Path("/Users/kaynewest/.gemini/antigravity/scratch/fmm-tensor-rank-world-records/schemes_all_438")
        with tempfile.TemporaryDirectory() as tmp:
            td = pathlib.Path(tmp)
            info = ep.export_certificate(schemes_dir / "RECORD_4x12x26_m840_ZT.json.gz", td)
            p_path = pathlib.Path(info["files"][2])
            lines = p_path.read_text().splitlines()
            # Flip sign on the first nonzero entry
            idx = next(i for i, ln in enumerate(lines) if not ln.startswith("#") and not ln.endswith(" R"))
            r_s, c_s, v_s = lines[idx].split()
            flipped = str(-Fraction(v_s))
            lines[idx] = f"{r_s} {c_s} {flipped}"
            p_path.write_text("\n".join(lines) + "\n")
            with self.assertRaises(ValueError):
                ep.check_sms_mm(*(pathlib.Path(f) for f in info["files"]))


if __name__ == "__main__":
    unittest.main()
