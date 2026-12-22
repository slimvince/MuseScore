#!/usr/bin/env python3
"""Run 7 of the fix plan, piece X1, patch X1-5: the union-of-boundaries grid is constructed in one
place, compare_rn.union_of_boundaries_cells, which grid_score_regions reads (finding H-7.2-1).

A refactor: grid_score_regions' results are unchanged (the existing tests of it, in
test_metric_primitives_l0l1.py, pin them).  This test pins the new function's cells by hand; it fails
on the code before X1-5 (the function does not exist).

Run (from the repository root):
    python -m unittest discover -s tools/tests -p "test_x1_compare_rn_grid_cells.py" -v
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

_THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_THIS_DIR.parent))

import compare_analyses as cmp        # noqa: E402
import compare_rn as crn              # noqa: E402
import dcml_parser as dcml            # noqa: E402

_RN = _THIS_DIR / "fixtures" / "rn"


def _ours(start, end):
    # One quarter-note beat = 480 ticks; every region in measure 1 (the anchors are not read: each
    # annotation label below carries abs_tick).
    return SimpleNamespace(start_tick=start, end_tick=end, measure_number=1, beat=1.0,
                           duration=(end - start) / 480.0)


def _label(abs_tick):
    return SimpleNamespace(abs_tick=abs_tick, measure_number=1, beat=1.0)


class UnionOfBoundariesCells(unittest.TestCase):

    def test_cells_and_their_indices(self):
        # ours [0,480) [480,1440); annotation from 0 and from 960, to the piece's end 1440.
        # Boundaries {0, 480, 960, 1440}.
        cells = crn.union_of_boundaries_cells([_ours(0, 480), _ours(480, 1440)],
                                              [_label(0), _label(960)])
        self.assertEqual(cells, [(0, 480, 0, 0), (480, 960, 1, 0), (960, 1440, 1, 1)])

    def test_a_gap_on_our_side(self):
        # ours [0,480) [960,1440); one annotation label from 0 to 1440.
        cells = crn.union_of_boundaries_cells([_ours(0, 480), _ours(960, 1440)], [_label(0)])
        self.assertEqual(cells, [(0, 480, 0, 0), (480, 960, None, 0), (960, 1440, 1, 0)])

    def test_empty_sides_give_no_cells(self):
        self.assertEqual(crn.union_of_boundaries_cells([], [_label(0)]), [])
        self.assertEqual(crn.union_of_boundaries_cells([_ours(0, 480)], []), [])

    def test_the_cells_cover_what_grid_score_regions_grades(self):
        # On the rn fixture: the cells' widths sum to grid_score_regions' scored + unscored duration.
        _, ours = cmp.load_analysis(_RN / "probe_rn.ours.json")
        theirs = dcml.parse_abc_harmonies_file(str(_RN / "probe_rn.harmonies.tsv"))
        cells = crn.union_of_boundaries_cells(ours, theirs)
        gs = crn.grid_score_regions(ours, theirs)
        self.assertTrue(cells)
        self.assertEqual(sum(t1 - t0 for t0, t1, _, _ in cells), gs.scored_dur + gs.unscored_dur)
        self.assertTrue(all(t1 > t0 for t0, t1, _, _ in cells))


if __name__ == "__main__":
    unittest.main()
