"""The DCML grader's adapter for the span study's tables (run 9, act 6 item 2).

A thin adapter with the signature span_study_tables.py expects for --dcml-grader:
    grade(piece, regions, a, b) -> dict of a8 tally names
piece   = the populations.json entry (corpus, stem, score, tsv)
regions = the .ours.json region dicts of a reading
[a, b)  = the selection's tick range

It holds no metric of its own: every duration is tools/dcml_joint_grade.py's grid_over_range, over the region
objects compare_analyses._load_region makes from the dicts (the reading path dcml_joint_grade itself uses,
_load_reading), against the table dcml_parser.parse_abc_harmonies_file reads (as run_whole and run_range read it).

The mapping (act 6 item 2 of run 9's instruction):
    b_root_agree      = root_agree_dur
    b_root_dis        = scored_dur - root_agree_dur
    b_rn_agree        = bucket_dur["exact"]
    b_rn_dis          = scored_dur - bucket_dur["exact"]      (a8's whole-label counting, 2026-12-22 17:28)
    b_key_agree_local = key_local_dur["agree"]
    b_key_dis_local   = key_local_dur["disagree"]             (NOT ESTABLISHED: run 8's V1, FK-2)
"""
import os
import sys

sys.path.insert(0, os.environ.get("M_GRADER_TOOLS", "C:/w11/M/tools"))   # run 11: M's worktree

import compare_analyses as cmp        # noqa: E402
import dcml_joint_grade as djg        # noqa: E402
import dcml_parser as dcml            # noqa: E402

_TABLES = {}


def table(tsv):
    if tsv not in _TABLES:
        _TABLES[tsv] = dcml.parse_abc_harmonies_file(str(tsv))
    return _TABLES[tsv]


def tallies(grid):
    scored = grid["scored_dur"]
    exact = grid["bucket_dur"]["exact"]
    return {"b_root_agree": grid["root_agree_dur"], "b_root_dis": scored - grid["root_agree_dur"],
            "b_rn_agree": exact, "b_rn_dis": scored - exact,
            "b_key_agree_local": grid["key_local_dur"]["agree"],
            "b_key_dis_local": grid["key_local_dur"]["disagree"]}


def grade(piece, regions, a, b):
    ours = [cmp._load_region(d) for d in regions]
    return tallies(djg.grid_over_range(ours, table(piece["tsv"]), a, b))


def grade_whole(piece, regions):
    """The same mapping on dcml_joint_grade's whole-piece grid (lo = hi = None), for the establishment."""
    ours = [cmp._load_region(d) for d in regions]
    return tallies(djg.grid_over_range(ours, table(piece["tsv"])))
