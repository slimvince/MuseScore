#!/usr/bin/env python3
"""Run 10 of the fix plan, piece G (OI-438): compare_rn.classify_pair reads the Neapolitan `N`, which
the joint writer and RomanText write, as the lowered second degree the DCML tables write `bII` / `bII6`
(M-S24 (a) 4), the bare `N` being RomanText's shorthand of `N6`.

On the code before, `N` had no degree the comparison could read: a pair with equal roots was always
`partial`, so `N` against `bII6` was never `exact`, and `N` against a minor numeral was never a quality
disagreement (TheNeapolitanIsCompared fails there).

Run (from the repository root):
    python -m unittest discover -s tools/tests -p "test_compare_rn_neapolitan.py" -v
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import compare_rn as crn        # noqa: E402
import dcml_parser as dcml      # noqa: E402


def _pair(ours, theirs, ours_root=1, dcml_root=1):
    o = SimpleNamespace(measure_number=1, beat=1.0, roman_numeral=ours, root_pc=ours_root, key="Cmaj")
    d = SimpleNamespace(chord_symbol=theirs, root_pc=dcml_root)
    return crn.classify_pair(o, d)


class TheNeapolitanIsCompared(unittest.TestCase):

    def test_the_bare_n_is_the_dcml_first_inversion(self):
        self.assertEqual(_pair("N", "bII6").category, "exact")
        self.assertEqual(_pair("N", "bII6(2)").category, "exact")
        self.assertEqual(_pair("N/V", "bII6/V").category, "exact")
        self.assertEqual(_pair("bII6", "N6").category, "exact")
        self.assertEqual(_pair("N", "N6").category, "exact")

    def test_another_quality_on_the_same_root(self):
        pair = _pair("N", "i")
        self.assertEqual(pair.category, "quality_disagree")
        self.assertEqual((crn.extract_quality(pair.ours_rn), crn.extract_quality(pair.dcml_rn)),
                         ("Maj", "Min"))

    def test_the_written_label_is_kept(self):
        pair = _pair("N", "bII6")
        self.assertEqual((pair.ours_rn_raw, pair.ours_rn), ("N", "bII6"))


class WhatStays(unittest.TestCase):

    def test_another_inversion_or_target_is_partial(self):
        for theirs in ("bII", "bII64", "bIIM7", "bII6/V"):
            with self.subTest(theirs=theirs):
                self.assertEqual(_pair("N", theirs).category, "partial")

    def test_another_root_is_a_root_error(self):
        self.assertEqual(_pair("N", "bII6", ours_root=1, dcml_root=2).category, "root_err")

    def test_split_rn_still_gives_none(self):
        # tools/joint_estimator/normalize.py routes the token on this None.
        self.assertIsNone(crn.split_rn("N"))
        self.assertIsNone(crn.split_rn("N6"))

    def test_the_bare_n_is_n6_in_music21(self):
        try:
            from music21 import roman
        except ImportError:
            self.skipTest("music21 not importable")
        for key in ("C", "c"):
            notes = [[p.name for p in roman.RomanNumeral(f, key).pitches] for f in ("N", "N6", "bII6")]
            self.assertEqual(notes[0], notes[1])
            self.assertEqual(notes[0], notes[2])
            self.assertEqual(roman.RomanNumeral("N", key).root().pitchClass,
                             dcml._compute_root_pc("bII", key, convention=dcml.CONVENTION_DCML))


if __name__ == "__main__":
    unittest.main()
