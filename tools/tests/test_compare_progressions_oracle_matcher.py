#!/usr/bin/env python3
"""
test_compare_progressions_oracle_matcher.py — compare_progressions_oracle matches our cadence
places to the annotation's with key_change_matcher.match_changes, the one matching procedure of
M-S28 (b) (fix plan run 7, piece X2; F-7.S-51, #6).

Its own matcher was greedy in the order of our ticks: each of our cadences took its nearest unused
annotated cadence, so an earlier cadence could take the only partner of a later one. The M-S28 (b)
matching takes the largest number of pairs. No corpus or executable is read.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_compare_progressions_oracle_matcher -v
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import compare_progressions_oracle as cpo   # noqa: E402


class TheOneMatcher(unittest.TestCase):
    def test_the_largest_number_of_pairs_is_taken(self):
        # tolerance 480: our 450 can reach 0 (d 450) and 500 (d 50); our 900 can reach only 500
        # (d 400). Greedy: 450 takes its nearest, 500, and 900 is left unmatched (1 pair).
        # M-S28 (b): 450-0 and 900-500 (2 pairs).
        self.assertEqual(cpo.TOLERANCE_TICKS, 480)
        self.assertEqual(cpo._match_points([450, 900], [0, 500]), 2)

    def test_tolerance_and_one_to_one(self):
        self.assertEqual(cpo._match_points([0], [480]), 1)       # at the tolerance
        self.assertEqual(cpo._match_points([0], [481]), 0)       # beyond it
        self.assertEqual(cpo._match_points([0, 10], [5]), 1)     # one annotated cadence, one pair
        self.assertEqual(cpo._match_points([], [5]), 0)
        self.assertEqual(cpo._match_points([100, 100], [100, 100]), 2)   # repeated ticks kept


if __name__ == "__main__":
    unittest.main()
