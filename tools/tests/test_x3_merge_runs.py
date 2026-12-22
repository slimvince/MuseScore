#!/usr/bin/env python3
"""Run 7 of the fix plan, piece X3, patch X3-2: the run merge has one home,
a8_rebaseline_measure.merge_runs, which measure_preset and cc_eg2_probe call (finding H-7.7-21).

A refactor: a8's files and cc_eg2_probe's runs are unchanged (a8 is proved byte-identical).  This
test pins the merge on hand-made cells and that cc_eg2_probe keeps no copy of its own.  It fails on
the code before X3-2 (a8's merge_runs was nested inside measure_preset, so the module has no such
attribute, and cc_eg2_probe defined its own).

Run (from the repository root):
    python -m unittest discover -s tools/tests -p "test_x3_merge_runs.py" -v
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import a8_rebaseline_measure as a8   # noqa: E402
import cc_eg2_probe as eg2           # noqa: E402


def _cell(t0, t1, our_root, dcml_root):
    return {"t0": t0, "t1": t1, "w": t1 - t0, "our_root": our_root, "dcml_root": dcml_root,
            "our_sym": f"r{our_root}", "cls": "b"}


class MergeRuns(unittest.TestCase):

    def test_touching_cells_of_one_identity_merge(self):
        # s1: [0,480) and [480,960) touch with the same roots -> one run; [960,1440) has another
        # annotation root -> a second run.  s2: [0,480) and [960,1440) do not touch -> two runs.
        # Given out of order: the merge sorts by (stem, t0).
        cells = [("s2", _cell(960, 1440, 2, 7)), ("s1", _cell(480, 960, 0, 5)),
                 ("s1", _cell(0, 480, 0, 5)), ("s1", _cell(960, 1440, 0, 4)),
                 ("s2", _cell(0, 480, 2, 7))]
        runs = a8.merge_runs(cells)
        self.assertEqual([(r["stem"], r["start"], r["end"], r["dur"]) for r in runs],
                         [("s1", 0, 960, 960), ("s1", 960, 1440, 480),
                          ("s2", 0, 480, 480), ("s2", 960, 1440, 480)])
        self.assertEqual(runs[0]["key"], ("s1", 0, 5))
        self.assertEqual((runs[0]["our_sym"], runs[0]["cls"]), ("r0", "b"))

    def test_no_cells_no_runs(self):
        self.assertEqual(a8.merge_runs([]), [])

    def test_cc_eg2_probe_keeps_no_copy(self):
        self.assertFalse(hasattr(eg2, "merge_runs"))


if __name__ == "__main__":
    unittest.main()
