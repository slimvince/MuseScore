#!/usr/bin/env python3
"""
test_compare_analyses_key_reading.py — run 6 of the fix plan, piece K2, patch K2-2.

compare_analyses reads each key string into its tonic under the format its producer writes
(findings F-7.9-6 and H-7.9-15): ours 'Gmaj' / 'Amin' (batch_analyze), music21's 'G major' /
'b minor' / 'E- major' (music21_batch, str(Key)).  Before the patch the first whitespace token
was compared as text, so ours 'gmaj' never matched music21's 'g' and chord_agree_rn_differs
could not occur between the two producers.  The cross-format tests fail on the code before.

Run (from the repository root):
    python -m unittest discover -s tools/tests -p "test_compare_analyses_key_reading.py" -v
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import compare_analyses as cmp        # noqa: E402


def _r(root_pc, rn, key):
    return cmp.Region(
        measure_number=1, beat=1.0, start_tick=0, end_tick=480, duration=1.0,
        root_pc=root_pc, quality="Major", chord_symbol="x", roman_numeral=rn, key=key,
        key_confidence=0.9, diatonic_to_key=True, alternatives=[],
    )


class OursAgainstMusic21Format(unittest.TestCase):

    def test_same_tonic_across_formats_is_rn_differs(self):
        # Root C major in both; ours 'IV' in G major, music21 'I' in G major (written 'G major').
        c = cmp.classify(_r(0, "IV", "Gmaj"), _r(0, "I", "G major"))
        self.assertEqual(c.category, "chord_agree_rn_differs")

    def test_flat_tonic_across_formats(self):
        c = cmp.classify(_r(3, "IV", "Bbmaj"), _r(3, "I", "B- major"))
        self.assertEqual(c.category, "chord_agree_rn_differs")

    def test_minor_tonic_across_formats(self):
        c = cmp.classify(_r(4, "IV", "Bmin"), _r(4, "V", "b minor"))
        self.assertEqual(c.category, "chord_agree_rn_differs")

    def test_different_tonic_is_key_differs(self):
        c = cmp.classify(_r(0, "IV", "Gmaj"), _r(0, "I", "C major"))
        self.assertEqual(c.category, "chord_agree_key_differs")

    def test_same_format_still_reads(self):
        c = cmp.classify(_r(0, "IV", "C major"), _r(0, "I", "C major"))
        self.assertEqual(c.category, "chord_agree_rn_differs")


class TheReaders(unittest.TestCase):

    def test_key_tonic_pc(self):
        cases = {"G major": 7, "b minor": 11, "E- major": 3, "C# minor": 1, "Gmaj": 7,
                 "Bbmaj": 10, "F♯maj": 6, "DDor": 2, "": None, "unknown": None}
        for k, want in cases.items():
            with self.subTest(key=k):
                self.assertEqual(cmp._key_tonic_pc(k), want)

    def test_extract_mode(self):
        cases = {"Gmaj": "maj", "Bbmin": "min", "ADor": "Dor", "F#Mixolyd": "Mixolyd",
                 "AMix♭6": "Mixb6"}
        for k, want in cases.items():
            with self.subTest(key=k):
                self.assertEqual(cmp._extract_mode(k), want)


if __name__ == "__main__":
    unittest.main()
