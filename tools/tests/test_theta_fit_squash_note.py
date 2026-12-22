#!/usr/bin/env python3
"""
test_theta_fit_squash_note.py — theta_fit's F-B report says what its bar was computed on (fix plan
run 7, piece X2; F-7.18-8).

fit_fb compares the dumped S as it is with baseBar + confidenceScale * clamp(C, 0, 1), C the dumped
l4Composite: no value is squashed and the L4 map is never read. The report's squash_note used to
read "map_L4 applied to C" and declare the squash beside the fitted bar, so the report described a
computation the code does not do (M-S19: a fit is declared as it was run).

Every input is made up; no dump, map or registry is read.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_theta_fit_squash_note -v
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import theta_fit as tf   # noqa: E402

FIT = [{"stem": "a", "split": "fitting", "C": 0.0, "S": 2.5, "outcome": "correction"},
       {"stem": "b", "split": "fitting", "C": 0.0, "S": 1.2, "outcome": "harm"}]


def _never_called(_c):
    raise AssertionError("fit_fb applied the L4 map")


class TheNoteSaysWhatWasComputed(unittest.TestCase):

    def test_the_map_is_not_read_and_the_note_does_not_claim_it(self):
        best = tf.fit_fb(list(FIT), _never_called)["best"]
        note = best["squash_note"]
        self.assertNotIn("map_L4 applied", note)
        self.assertIn("not applied", note)
        self.assertIn("raw S", note)

    def test_the_counts_are_those_of_the_raw_values(self):
        # The same choice with the map passed and with None: the map plays no part.
        with_map = tf.fit_fb(list(FIT), _never_called)["best"]
        without = tf.fit_fb(list(FIT), None)["best"]
        self.assertEqual((with_map["bb"], with_map["cs"], with_map["fit"]),
                         (without["bb"], without["cs"], without["fit"]))


if __name__ == "__main__":
    unittest.main()
