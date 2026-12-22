#!/usr/bin/env python3
"""Run 7 of the fix plan, piece X1, patch X1-7: the branch order of the annotation tick resolver is
stated in one place, compare_analyses._dcml_tick_branch, on which _dcml_tick_for dispatches (finding
H-7.7-30).

A refactor: _dcml_tick_for's ticks are unchanged (pinned below by hand on each branch).  The branch
tests fail on the code before X1-7 (the function does not exist).

Run (from the repository root):
    python -m unittest discover -s tools/tests -p "test_x1_dcml_tick_branch.py" -v
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

_THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_THIS_DIR.parent))

import compare_analyses as cmp        # noqa: E402

# Measures 1, 2 and 4 anchored, 1920 ticks a measure (4/4 at 480 ticks a beat).
_ANCHORS = {1: 0, 2: 1920, 4: 5760}
_TPB = 480.0


class TickBranch(unittest.TestCase):

    def test_each_branch(self):
        self.assertEqual(cmp._dcml_tick_branch(1, _ANCHORS), ("anchor", None, None))
        self.assertEqual(cmp._dcml_tick_branch(3, _ANCHORS), ("interpolate", 2, 4))
        self.assertEqual(cmp._dcml_tick_branch(0, _ANCHORS), ("extrapolate", None, 1))
        self.assertEqual(cmp._dcml_tick_branch(5, _ANCHORS), ("extrapolate", 4, None))
        self.assertEqual(cmp._dcml_tick_branch(3, {}), ("unresolved", None, None))

    def test_branches_are_the_published_vocabulary(self):
        for m in (0, 1, 3, 5):
            self.assertIn(cmp._dcml_tick_branch(m, _ANCHORS)[0], cmp.DCML_TICK_BRANCHES)


class TicksUnchanged(unittest.TestCase):

    def test_ticks_on_each_branch(self):
        # anchor: measure 2 beat 2 -> 1920 + 480.
        self.assertEqual(cmp._dcml_tick_for(2, 2.0, _ANCHORS, _TPB), 2400)
        # interpolate: measure 3 -> 1920 + (5760 - 1920) / 2.
        self.assertEqual(cmp._dcml_tick_for(3, 1.0, _ANCHORS, _TPB), 3840)
        # extrapolate before: the derived measure length is the median of 1920 and 1920 -> 0 - 1920.
        self.assertEqual(cmp._dcml_tick_for(0, 1.0, _ANCHORS, _TPB), -1920)
        # extrapolate after: 5760 + 1920 + one beat.
        self.assertEqual(cmp._dcml_tick_for(5, 2.0, _ANCHORS, _TPB), 8160)
        # unresolved.
        self.assertIsNone(cmp._dcml_tick_for(3, 1.0, {}, _TPB))


if __name__ == "__main__":
    unittest.main()
