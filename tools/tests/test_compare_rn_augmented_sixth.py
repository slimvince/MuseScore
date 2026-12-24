#!/usr/bin/env python3
"""Run 10 of the fix plan, piece G (OI-438): compare_rn.classify_pair compares two augmented sixths by
kind, figure and applied target, the joint writer's `It` and `It/ii` being the `It6` and `It6/ii` of the
DCML tables and of RomanText.

On the code before, neither label could be read, so a pair with equal roots was always `partial`
(TheItalianSixthIsCompared fails there).

Run (from the repository root):
    python -m unittest discover -s tools/tests -p "test_compare_rn_augmented_sixth.py" -v
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import compare_rn as crn        # noqa: E402
import dcml_parser as dcml      # noqa: E402


def _category(ours, theirs, ours_root=0, dcml_root=0):
    o = SimpleNamespace(measure_number=1, beat=1.0, roman_numeral=ours, root_pc=ours_root, key="Cmaj")
    d = SimpleNamespace(chord_symbol=theirs, root_pc=dcml_root)
    return crn.classify_pair(o, d).category


class TheItalianSixthIsCompared(unittest.TestCase):

    def test_the_joint_writers_spellings(self):
        self.assertEqual(_category("It", "It6"), "exact")
        self.assertEqual(_category("It", "It6(2)"), "exact")
        self.assertEqual(_category("It/ii", "It6/ii"), "exact")

    def test_one_spelling_per_kind(self):
        for a, b in (("Ger6", "Ger65"), ("Ger", "Ger6/5"), ("Fr6", "Fr43"), ("Fr", "Fr4/3")):
            with self.subTest(a=a, b=b):
                self.assertEqual(_category(a, b), "exact")


class WhatStays(unittest.TestCase):

    def test_another_kind_figure_or_target_is_partial(self):
        for theirs in ("Ger6", "Fr6", "It64", "It6/ii", "I", "V7"):
            with self.subTest(theirs=theirs):
                self.assertEqual(_category("It", theirs), "partial")

    def test_the_root_test_comes_first(self):
        # In C major: DCML's It6 is vii of V (F sharp); the joint writer roots its It on C.
        key = dcml._resolve_effective_dcml_key("I", "C", "V", convention=dcml.CONVENTION_DCML)
        dcml_root = dcml._compute_root_pc("vii", key, convention=dcml.CONVENTION_DCML)
        self.assertEqual(dcml_root, 6)
        self.assertEqual(_category("It", "It6", ours_root=0, dcml_root=dcml_root), "root_err")

    def test_split_rn_still_gives_none(self):
        # tools/joint_estimator/normalize.py routes the tokens on this None.
        for rn in ("It", "It6", "It/ii", "Ger6", "Fr43"):
            with self.subTest(rn=rn):
                self.assertIsNone(crn.split_rn(rn))

    def test_other_labels_are_not_augmented_sixths(self):
        for rn in ("I", "I6", "iv", "Italian", "", "bII6"):
            with self.subTest(rn=rn):
                self.assertIsNone(crn._augmented_sixth(rn))


if __name__ == "__main__":
    unittest.main()
