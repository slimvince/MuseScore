#!/usr/bin/env python3
"""span_study_grade.py — S's restriction of a8's grading to a tick range (fix plan run 8, piece S).

ORCHESTRATION ONLY over a8's pinned pieces, imported from the main tree's tools/ (never copied):
  - compare_rn.union_of_boundaries_cells   THE one construction of the grid (finding H-7.2-1)
  - a8_rebaseline_measure.PieceGrid.add_cell THE one per-cell verdict a8 records (classify_pair, the
                                             root/RN/key respects, the music21 leg)
  - compare_rn._active_index_at            point membership (the music21 root at a cell's start, as a8)
  - compare_analyses._load_region          a region dict -> Region (as a8 loads a .ours.json)
  - dcml_parser.load_wir_regions           the When in Rome regions, loaded as a8 loads them (score_root)

THE RESTRICTION. a8 grades the cells of union_of_boundaries_cells(ours, wir); a cell's verdict is fixed by
the regions active at its start and is constant inside it. grade_range takes those cells, cuts each to
[a, b) and keeps the part inside, with the verdict of the cell it came from (the music21 root is looked up
at the cell's own start, as a8 does). Over a partition of the ticks into ranges the parts add up to the
whole cells, so the restricted figures summed over the ranges equal a8's per-piece figures exactly
(validation (d), span_study_check.py d). The When in Rome labels carry abs_tick (OI-390), so their spans
depend on our regions only through the piece end (the last label's end), never through the anchors.

THE TALLIES (tally): a8 keeps its per-cell tallies inside measure_preset, with no per-piece function to
call; tally() re-types those additions for one PieceGrid (the same keys a8's "agg" uses for variant (b),
and a_root_dis_dur for variant (a)). Declared, not hidden: a8_rebaseline_measure.py is not a file this
piece may change.
"""
from __future__ import annotations

import os
import sys
from collections import Counter
from pathlib import Path

MAIN_TOOLS = Path("C:/s/MS/tools")
GRADER_TOOLS = Path(os.environ.get("M_GRADER_TOOLS", "C:/w11/M/tools"))   # run 10, item 0: modules from S's worktree; the data roots stay at MAIN_TOOLS
if str(GRADER_TOOLS) not in sys.path:
    sys.path.insert(0, str(GRADER_TOOLS))

import a8_rebaseline_measure as a8   # noqa: E402
import compare_analyses as cmp       # noqa: E402
import compare_rn as crn             # noqa: E402
import dcml_parser as dcml           # noqa: E402

WIR_DIR = MAIN_TOOLS / "dcml" / "when_in_rome"
CORPUS_ROOT = MAIN_TOOLS / "corpus"   # a8's default corpus root: where load_wir_regions finds the scores


def regions_from_document(doc: dict) -> list:
    """A .ours.json document's regions as compare_analyses loads them."""
    return [cmp._load_region(d) for d in doc.get("regions", [])]


def load_wir(stem: str) -> list:
    """The When in Rome regions of a chorale, loaded exactly as a8 loads them (its default corpus root)."""
    return dcml.load_wir_regions(str(WIR_DIR), stem, score_root=str(CORPUS_ROOT))


def load_m21(stem: str, preset_dir: Path = CORPUS_ROOT / "baroque") -> list:
    """The music21 regions a8's variant (a) reads (the committed corpus's .music21.json), or []."""
    path = preset_dir / f"{stem}.music21.json"
    if not path.exists():
        return []
    _, regions = cmp.load_analysis(path)
    return regions


def grade_range(stem: str, ours_regions: list, wir_regions: list, m21_regions: list, a: float, b: float):
    """a8's per-cell grading restricted to the ticks [a, b): returns an a8 PieceGrid."""
    pg = a8.PieceGrid(stem)
    if not ours_regions or not wir_regions:
        return pg
    m21_spans = [(r.start_tick, r.end_tick) for r in m21_regions] if m21_regions else []
    for t0, t1, oi, di in crn.union_of_boundaries_cells(ours_regions, wir_regions):
        lo, hi = max(t0, a), min(t1, b)
        if hi <= lo:
            continue
        if oi is None or di is None:
            pg.unscored_dur += hi - lo
            continue
        mi = crn._active_index_at(m21_spans, t0) if m21_spans else None
        m21_root = m21_regions[mi].root_pc if mi is not None else None
        pg.add_cell(lo, hi, ours_regions[oi], wir_regions[di], m21_root)
    return pg


def tally(pg) -> dict:
    """One PieceGrid's duration tallies under a8's names (variant (b), and variant (a)'s root failures)."""
    t = Counter()
    t["scored_dur"] = pg.scored_dur
    t["unscored_dur"] = pg.unscored_dur
    for bucket, w in pg.bucket_dur.items():
        t[f"bucket:{bucket}"] += w
    for c in pg.cells:
        w = c["w"]
        t["b_root_agree" if c["root_agree"] else "b_root_dis"] += w
        t["b_rn_agree" if c["rn_agree"] else "b_rn_dis"] += w
        t[{"agree": "b_key_agree", "disagree": "b_key_dis", "keyfail": "b_key_fail"}
          .get(c["key_verdict"], "b_dcml_keyfail")] += w
        t[{"agree": "b_key_agree_local", "disagree": "b_key_dis_local", "keyfail": "b_key_fail_local"}
          .get(c["key_verdict_local"], "b_dcml_keyfail_local")] += w
        if c["m21_genuine"]:
            t["a_root_dis_dur"] += w
    return dict(t)


def grade_document_range(stem: str, doc: dict, wir_regions: list, m21_regions: list, a: float, b: float) -> dict:
    """The tallies of a flag output's oursDocument restricted to [a, b)."""
    return tally(grade_range(stem, regions_from_document(doc), wir_regions, m21_regions, a, b))
