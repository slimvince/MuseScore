#!/usr/bin/env python3
"""
test_theta_fit_admissibility.py — which θ candidates theta_fit may choose (fix plan run 6, piece
K4; F-7.18-11, H-7.18-20).

A candidate is admissible only if its bar is at or above the current bar (baseBar 1.0,
confidenceScale 1.0) at every C in [0, 1], i.e. baseBar >= 1 and baseBar + confidenceScale >= 2.
The code before checked only the C values of the sites that fired, so (a) a candidate whose bar
falls below the current one at a C no fired site shows was admitted, and (b) the held-out pieces'
C values decided which candidates could be chosen.

Every input is made up; no dump, map or registry is read.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_theta_fit_admissibility -v
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import theta_fit as tf   # noqa: E402

# Two fitting fires at C = 0: a correction at S = 2.5 and a harm at S = 1.2. Keeping the
# correction and dropping the harm needs a bar in [1.2, 2.5) at C = 0.
FIT = [{"stem": "a", "split": "fitting", "C": 0.0, "S": 2.5, "outcome": "correction"},
       {"stem": "b", "split": "fitting", "C": 0.0, "S": 1.2, "outcome": "harm"}]
HELD_AT_C1 = {"stem": "c", "split": "held_out", "C": 1.0, "S": 9.0, "outcome": "neutral"}


class Admissibility(unittest.TestCase):

    def test_exact_condition_over_all_c(self):
        self.assertTrue(tf.dominates_current(1.0, 1.0))
        self.assertTrue(tf.dominates_current(1.25, 0.75))
        self.assertFalse(tf.dominates_current(1.5, 0.25))   # below the current bar near C = 1
        self.assertFalse(tf.dominates_current(0.75, 4.0))   # below the current bar at C = 0

    def test_chosen_bar_is_never_below_the_current_bar(self):
        best = tf.fit_fb(list(FIT), None)["best"]
        self.assertGreaterEqual(best["bb"] + best["cs"], 2.0)
        self.assertEqual(best["fit"], (1, 1, 0))

    def test_held_out_pieces_do_not_decide_the_choice(self):
        without = tf.fit_fb(list(FIT), None)["best"]
        with_held = tf.fit_fb(list(FIT) + [HELD_AT_C1], None)["best"]
        self.assertEqual((without["bb"], without["cs"]), (with_held["bb"], with_held["cs"]))


if __name__ == "__main__":
    unittest.main()
