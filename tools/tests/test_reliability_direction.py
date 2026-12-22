#!/usr/bin/env python3
"""
test_reliability_direction.py — the direction of M-S55 (d) in c1_reliability and calibration_fit
(fix plan run 6, piece K4; F-7.6-5).

M-S55 (d) (ratified 2026-12-13): the direction is the mean confidence over the graded weight less
the agreement share over it; above zero the confidences run higher than the agreement. The code
before published agreement less confidence, and labeled a value of exactly zero over-confident.

Every input is made up; no corpus, dump or map is read or written.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_reliability_direction -v
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path
from unittest import mock

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import c1_reliability as c1      # noqa: E402
import calibration_fit as cf     # noqa: E402


class Direction(unittest.TestCase):

    def _diag(self, pairs):
        rows, tw = c1.bin_curve(pairs)
        return c1.curve_diagnostics(rows, tw), rows, tw

    def test_confidence_above_agreement_is_positive_and_over_confident(self):
        # every cell at confidence 0.85, three in four correct: 0.85 - 0.75 = +0.10
        pairs = [(0.85, 1.0, 1.0), (0.85, 1.0, 1.0), (0.85, 1.0, 1.0), (0.85, 0.0, 1.0)]
        diag, rows, tw = self._diag(pairs)
        self.assertAlmostEqual(diag["direction"], 0.10)
        self.assertIn("(over-confident)", c1.fmt_curve("t", rows, diag, tw, "w"))

    def test_confidence_below_agreement_is_negative_and_under_confident(self):
        pairs = [(0.25, 1.0, 1.0), (0.25, 0.0, 1.0)]     # 0.25 - 0.50 = -0.25
        diag, rows, tw = self._diag(pairs)
        self.assertAlmostEqual(diag["direction"], -0.25)
        self.assertIn("(under-confident)", c1.fmt_curve("t", rows, diag, tw, "w"))

    def test_zero_is_neither(self):
        pairs = [(0.5, 1.0, 1.0), (0.5, 0.0, 1.0)]       # 0.5 - 0.5 = 0
        diag, rows, tw = self._diag(pairs)
        self.assertEqual(diag["direction"], 0.0)
        self.assertIn("(neither over- nor under-confident)", c1.fmt_curve("t", rows, diag, tw, "w"))

    def test_map_publishes_the_direction(self):
        cells = []
        for i in range(60):
            cells.append((0.9, float(i % 2), 1.0, "fitting", f"f{i % 6}"))   # 0.9 - 0.5 = +0.4
        for i in range(25):
            cells.append((0.9, 1.0, 1.0, "held_out", f"h{i % 5}"))           # 0.9 - 1.0 = -0.1
        with mock.patch.object(cf, "_corpus_git_hash", return_value="d615152c51"):
            art, _ = cf.fit_row("L4 chord composite", "L4", "chord-of-slice", "composite",
                                "baroque", cells, "no squash", provenance={})
        self.assertNotIn("signed_gap_pre", art)
        self.assertAlmostEqual(art["direction_pre"]["fitting"], 0.4)
        self.assertAlmostEqual(art["direction_pre"]["held_out"], -0.1)


if __name__ == "__main__":
    unittest.main()
