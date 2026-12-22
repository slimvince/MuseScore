#!/usr/bin/env python3
"""
test_analyze_bir_true_iter19_quality.py — analyze_bir_true_iter19 reads a chord symbol's quality
with analyze_inversion_errors._infer_quality, its one home, not with a copy (fix plan run 7, piece
X2; pass 2's H-7.2-11, #6).

The copy was left behind when K3-3 (fix plan run 6) corrected the original, so the two tools read
the same symbol differently: the copy reads a suspended chord, an augmented triad and a ninth chord
as Major. No corpus is read.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_analyze_bir_true_iter19_quality -v
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import analyze_bir_true_iter19 as it19      # noqa: E402
import analyze_inversion_errors as aie      # noqa: E402


class OneReadingOfQuality(unittest.TestCase):
    def test_the_function_is_the_home_s(self):
        self.assertIs(it19._infer_quality, aie._infer_quality)

    def test_symbols_the_copy_misread(self):
        for sym, quality in (("Csus4", "Suspended4"), ("C+", "Augmented"), ("C9", "Dominant7"),
                             ("CmMaj7", "MinorMajor7")):
            with self.subTest(sym=sym):
                self.assertEqual(it19._infer_quality(sym), quality)

    def test_the_categorizer_uses_it(self):
        # _categorize_cases reads the alternative's quality through the same function.
        class R:  # the fields _categorize_cases reads
            root_pc, bass_pc, quality, chord_score, chord_score_margin = 0, 4, "Major", 2.0, 0.5
            chord_symbol, key, measure_number, beat = "C/E", "Cmaj", 1, 1.0
            alternatives = [{"chordSymbol": "Esus4", "score": 1.5}]
        (case,) = it19._categorize_cases([("s", R())])
        self.assertEqual(case.alt_quality, "Suspended4")
        self.assertFalse(case.alt_is_clean)


if __name__ == "__main__":
    unittest.main()
