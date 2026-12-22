#!/usr/bin/env python3
"""
test_compare_rn_whole_label_agree.py — run 7 of the fix plan, piece S, patch S-1 (the exact-only part
of run 6's K2-5).

compare_rn's own rn_agree counts the whole label only: exact, not exact + partial (M-S24 (b), (d);
findings F-7.10-8, H-7.10-36), and each printed rn_agree line is labeled "whole label (exact)".  The
partial share is still printed on its own line.  Both rn_agree tests fail on the code before the patch
(it printed 70.0 %, exact + partial, and no label).

Run (from the repository root):
    python -m unittest discover -s tools/tests -p "test_compare_rn_whole_label_agree.py" -v
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

_THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_THIS_DIR.parent))

import compare_rn as crn              # noqa: E402


class RegionReportCountsTheWholeLabel(unittest.TestCase):

    def setUp(self):
        st = crn.PieceStats(movements=1, matched=10, exact=4, partial=3,
                            key_disagree=1, quality_disagree=1, root_err=1)
        self.text = crn.format_report("probe", st)

    def test_rn_agree_is_exact_only_and_labeled(self):
        self.assertIn("  rn_agree:         40.0%  (4/10)   whole label (exact)\n", self.text)

    def test_partial_share_still_printed_apart(self):
        self.assertIn("    partial_match:  30.0%  (3/10)", self.text)


class DurationReportCountsTheWholeLabel(unittest.TestCase):

    def setUp(self):
        gs = crn.GridStats(pieces=1, scored_dur=1000)
        gs.bucket_dur.update({"exact": 400, "partial": 300, "root_err": 300})
        self.text = crn.format_grid_report("probe", gs)

    def test_rn_agree_is_exact_only_and_labeled(self):
        self.assertIn("  rn_agree:           40.0%  (400/1000 ticks)   whole label (exact)\n",
                      self.text)

    def test_partial_share_still_printed_apart(self):
        self.assertIn("    partial         :  30.0%  (300/1000)", self.text)


if __name__ == "__main__":
    unittest.main()
