#!/usr/bin/env python3
"""
test_compare_rn_quality_reading.py — run 6 of the fix plan, piece K2, patch K2-3.

compare_rn.extract_quality, finding F-7.10-18's remaining part and the brief's quality list:
  * RomanText's bracketed notes change no quality (M-S41 (c)): the 'o' of '[no3]' was read as
    the diminished sign, '[b9]' as a figure;
  * a ninth (M-S41 (d)), and an eleventh or thirteenth, is read as the seventh chord it contains
    ('V9' was read as a major triad);
  * 'M' / 'maj' before any seventh-chord figure is the major seventh ('IVmaj6/5' read as a
    dominant seventh, while 'IVmaj7' read as a major seventh);
  * '+' with the major-seventh sign is AugMaj7, apart from '+7' (Aug7).
The "changed" cases fail on the code before the patch; the "kept" cases pass on both.

Run (from the repository root):
    python -m unittest discover -s tools/tests -p "test_compare_rn_quality_reading.py" -v
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import compare_analyses as cmp        # noqa: E402
import compare_rn as crn              # noqa: E402
import dcml_parser as dcml            # noqa: E402


def _q(rn: str) -> str:
    return crn.extract_quality(crn.normalise_rn(rn))


class ChangedReadings(unittest.TestCase):

    def test_bracketed_notes(self):
        cases = {"I[no3]": "Maj", "V[add4][no3]": "Maj", "vi[no5]": "Min",
                 "V9[b9]": "Dom7", "V[no3]/V": "Maj"}
        for rn, want in cases.items():
            with self.subTest(rn=rn):
                self.assertEqual(_q(rn), want)

    def test_ninth_eleventh_thirteenth(self):
        cases = {"V9": "Dom7", "V9/V": "Dom7", "ii9": "Min7", "V11": "Dom7", "V13": "Dom7"}
        for rn, want in cases.items():
            with self.subTest(rn=rn):
                self.assertEqual(_q(rn), want)

    def test_major_seventh_sign_with_any_figure(self):
        cases = {"IVmaj6/5": "Maj7", "IVmaj4/3": "Maj7", "IVmaj2": "Maj7", "IM65": "Maj7",
                 "IM43": "Maj7", "ivmaj6/5": "MinMaj7"}
        for rn, want in cases.items():
            with self.subTest(rn=rn):
                self.assertEqual(_q(rn), want)

    def test_augmented_major_seventh(self):
        for rn in ("III+maj7", "I+M7"):
            with self.subTest(rn=rn):
                self.assertEqual(_q(rn), "AugMaj7")


class KeptReadings(unittest.TestCase):

    def test_kept(self):
        cases = {"III+7": "Aug7", "III+": "Aug", "IVmaj7": "Maj7", "IVM7": "Maj7",
                 "ivM7": "MinMaj7", "V7": "Dom7", "viio7": "Dim7", "vii°": "Dim",
                 "#ivo6": "Dim", "ii/o6/5": "HalfDim7", "V6/5[b9]": "Dom7", "I6/4": "Maj",
                 "Imaj9": "Maj7", "Ger65": "?"}
        for rn, want in cases.items():
            with self.subTest(rn=rn):
                self.assertEqual(_q(rn), want)


def _R(root_pc, rn):
    return cmp.Region(
        measure_number=1, beat=1.0, start_tick=0, end_tick=480, duration=1.0,
        root_pc=root_pc, quality="Major", chord_symbol="x", roman_numeral=rn,
        key="Cmaj", key_confidence=0.9, diatonic_to_key=True, alternatives=[],
    )


def _D(root_pc, chord):
    return dcml.DcmlRegion(measure_number=1, beat=1.0, global_key="C", local_key="C",
                           chord_symbol=chord, roman_numeral=chord, root_pc=root_pc)


class TheSplitMoves(unittest.TestCase):
    """classify_pair reads extract_quality only where the roots agree and the degree case
    differs; these two pairs change bucket."""

    def test_no3_is_not_diminished(self):
        # Ours 'viio' (Dim) against 'VII[no3]' (a major triad, its third removed): before,
        # '[no3]' read Dim on both sides -> key_disagree; now Dim vs Maj -> quality_disagree.
        self.assertEqual(crn.classify_pair(_R(11, "viio"), _D(11, "VII[no3]")).category,
                         "quality_disagree")

    def test_augmented_major_seventh_against_augmented_seventh(self):
        # Before, both read Aug7 -> key_disagree; now AugMaj7 vs Aug7 -> quality_disagree.
        self.assertEqual(crn.classify_pair(_R(0, "I+M7"), _D(0, "i+7")).category,
                         "quality_disagree")


if __name__ == "__main__":
    unittest.main()
