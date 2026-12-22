#!/usr/bin/env python3
"""
test_wir_transposition_bwv226_2.py — bwv226.2 is the 13th transposed edition of the
OI-142 corpus-transposition offsets (tools/robust_stop/corpus_transposition_offsets.json),
added on the user's ruling of 2026-12-22, 06:29 (Part B item 1 of
records/cowork/fix_plan/surface_run2_rulings_2026_12_22.md; fix plan run 3, piece T).

The When in Rome analysis of bwv226.2 is in G major; our score is in B-flat major (two
flats), a minor third higher. The shared reader (dcml_parser.load_wir_regions) therefore
raises every When in Rome root and key of the piece by 3 semitones.

* dcml_parser.wir_transposition_offset gives 3 for bwv226.2, read from the committed file.
* dcml_parser._transpose_region at that offset moves a G-major region's root (G, 7) to
  B-flat (10) and its global and local keys from 'G' to 'Bb'; the Roman numeral and chord
  symbol stay as written (they are key-relative).

No data files beyond the committed offsets file.

Run (from the repository root):
    python -m unittest discover -s tools/tests -p "test_wir_transposition_bwv226_2.py" -v
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import dcml_parser as dp  # noqa: E402

STEM = "bwv226.2"


class Bwv226_2TranspositionTest(unittest.TestCase):

    def test_offset_is_three(self):
        self.assertEqual(dp.wir_transposition_offset(STEM), 3)

    def test_g_major_region_moves_to_b_flat(self):
        region = dp.DcmlRegion(
            measure_number=1, beat=1.0, global_key="G", local_key="G",
            chord_symbol="I", roman_numeral="I", root_pc=7)
        moved = dp._transpose_region(region, dp.wir_transposition_offset(STEM))
        self.assertEqual(moved.root_pc, 10)
        self.assertEqual(moved.global_key, "Bb")
        self.assertEqual(moved.local_key, "Bb")
        self.assertEqual(dp._key_to_tonic_pc(moved.global_key), 10)
        self.assertEqual(moved.chord_symbol, "I")
        self.assertEqual(moved.roman_numeral, "I")

    def test_g_major_dominant_moves_to_f(self):
        # A V in G major (root D, 2) under the shifted key B-flat roots at F (5).
        region = dp.DcmlRegion(
            measure_number=1, beat=3.0, global_key="G", local_key="G",
            chord_symbol="V7", roman_numeral="V", root_pc=2)
        moved = dp._transpose_region(region, dp.wir_transposition_offset(STEM))
        self.assertEqual(moved.root_pc, 5)
        self.assertEqual(moved.local_key, "Bb")
        self.assertEqual(moved.chord_symbol, "V7")


if __name__ == "__main__":
    unittest.main()
