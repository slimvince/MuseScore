#!/usr/bin/env python3
"""dcml_joint_grade.py — grade analysis outputs against the DCML harmony tables, per piece over the
whole piece, or over tick ranges of a piece (run 8 of the fix plan, piece D).

What it grades
--------------
Any ``.ours.json`` in the schema ``compare_analyses._load_region`` reads — the joint arm's output
(``batch_analyze --joint-inference``, ``writeJointInferenceJson``) and the legacy arm's alike — against
the DCML ``harmonies.tsv`` of the ten corpora ``compare_rn.CROSS_CORPORA`` names. It holds no metric of
its own: every figure is a committed function's, read per piece instead of per corpus (#6):

  * the region-count buckets and root counts: ``compare_rn.score_regions`` (``--cross-corpus``'s);
  * the per-our-region root and numeral counts in both match modes, and the per-annotation (anchored)
    counts: ``compare_analyses.compare_ours_vs_dcml_direct`` / ``dcml_direct_summarize`` and
    ``compare_dcml_anchored`` / ``dcml_anchored_summarize`` (``rerun_dcml_comparison``'s; its
    beat-snap mode is the legacy matcher, kept so the recorded tables can be reproduced: it compares a
    DCML beat, a whole-note fraction, with our quarter-note beat — dcml_parser.DcmlRegion.beat);
  * the duration-weighted grid: the cells of ``compare_rn.union_of_boundaries_cells`` (THE one
    construction of the grid), each judged by ``compare_rn.classify_pair``; the root by
    ``compare_analyses.roots_agree``; the key against the annotation's LOCAL key, read as
    ``compare_l6_oracle.gt_local_key_track`` reads it (``dcml_parser._resolve_dcml_key`` under the DCML
    convention), by the verdicts of ``a8_rebaseline_measure.PieceGrid.add_cell`` (identity) and
    ``compare_rn.key_tonic_verdict`` / ``key_mode_verdict`` (M-S27 (b)).

The whole-piece grid is checked against ``compare_rn.grid_score_regions`` on every piece (a divergence
raises), as a8's ``build_piece_grid`` checks its own.

The range mode
--------------
A list of (corpus, piece, lo, hi, reading): the grid's cells clipped to the half-open tick range
[lo, hi). ``reading`` is a path to an ``.ours.json`` or a list of region objects in that schema (at
least ``startTick``, ``endTick``, ``rootPitchClass``, ``romanNumeral``; ``key`` for the key columns).
The cells are built from the reading's regions that overlap the range and the annotation labels whose
span (``compare_analyses._dcml_time_spans`` over the whole reading) overlaps it; inside the range they
are the whole-piece grid's cells, so the scored and bucket durations of a partition of a piece into
ranges sum to the piece's (tested). The unscored duration of a range is the part of the range inside
the whole grid's span [first boundary, last boundary) that is not scored, so it sums to the piece's
over ranges that cover that span (the annotation's spans can run past our last tick, so a partition
that stops at our last tick leaves the rest out). Two limits, reported per item, not hidden:
  * ``anchor_placed_rows``: annotation rows with no ``quarterbeats`` (no ``abs_tick``) are placed from
    the reading's own measure anchors (``_dcml_tick_for``), so a different reading can place them
    differently; where the count is 0 the range figures depend on the reading only inside the range;
  * the annotation's last label ends at the reading's last tick (``_dcml_time_spans``' piece end).

Usage
-----
    python tools/dcml_joint_grade.py whole --root DIR --out FILE.json
        DIR holds one folder per corpus, named as compare_rn --cross-corpus finds them
        ('<label>_*', 'beethoven'); every *.ours.json with a table is graded.
    python tools/dcml_joint_grade.py range --items FILE.json --out FILE.json
        FILE.json: {"items": [{"id": ..., "corpus": "mozart", "piece": "K279-1", "lo": 0,
        "hi": 7680, "reading": "<path>.ours.json" or [region, ...]}, ...]}; "tsv" may name the
        table instead of corpus + piece; a relative path is read from FILE.json's folder.
    --repo-root R   where tools/dcml/ lives (default: this repository).

Writes only --out. Exit 0 on success, 1 when nothing could be graded, 2 on a usage error.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compare_analyses as cmp      # noqa: E402
import compare_rn as crn            # noqa: E402  (sets stdout/stderr to UTF-8)
import dcml_parser as dcml          # noqa: E402
from rerun_dcml_comparison import _git_head_short   # noqa: E402  (the stamp, not copied)

KEY_VERDICTS = ("agree", "disagree", "keyfail", "dcml_keyfail")
DIRECT_MODES = cmp.DCML_MATCH_MODES          # ("time-overlap", "beat-snap")
_DIRECT_KEYS = ("total", "aligned", "agree", "disagree", "bass_is_root_in_disagree", "rn_scoreable",
                "rn_agree", "rn_disagree", "rn_agree_in_root_disagree", "rn_disagree_in_root_agree")
_ANCHORED_KEYS = ("total_dcml", "scoreable", "agree", "disagree", "no_ours_coverage",
                  "bass_is_root_in_disagree", "rn_scoreable", "rn_agree", "rn_disagree",
                  "rn_agree_in_root_disagree", "rn_disagree_in_root_agree")
_COUNT_KEYS = ("matched", "exact", "partial", "key_disagree", "quality_disagree", "root_err",
               "root_aligned", "root_agree", "kd_eq_global", "kd_ne_global", "kd_keyfail",
               "keyparse_fail")


# ── the annotation's local key, as the L6 oracle reads it ─────────────────────────────────────────

def annotation_local_key(dcml_region) -> str:
    """The annotation row's local key as an absolute key string ('C', 'g', 'f#'): the localkey column
    resolved against the globalkey under the DCML convention — compare_l6_oracle.gt_local_key_track's
    reading (the relative root is not applied: it names the applied chord's key, not the local key)."""
    return dcml._resolve_dcml_key(dcml_region.local_key, dcml_region.global_key,
                                  convention=dcml.CONVENTION_DCML)


def _key_identity_verdict(our_key: Optional[str], annotation_key: str) -> str:
    """The verdict on the whole key identity (tonic and mode), composed from compare_rn's two component
    verdicts rather than written a third time: it is a8's local-key verdict
    (a8_rebaseline_measure.PieceGrid.add_cell, respect 3b), since both components abstain together
    (one _our_key_ident, one _dcml_key_tonic) and the identity agrees only where both components do."""
    tonic = crn.key_tonic_verdict(our_key, annotation_key)
    if tonic in ("keyfail", "dcml_keyfail"):
        return tonic
    mode = crn.key_mode_verdict(our_key, annotation_key)
    return "agree" if tonic == "agree" and mode == "agree" else "disagree"


# ── the grid over a tick range ─────────────────────────────────────────────────────────────────────

def _empty_grid() -> dict:
    return {"scored_dur": 0, "unscored_dur": 0,
            "bucket_dur": {k: 0 for k in crn.RN_CATEGORIES},
            "root_agree_dur": 0,
            "key_local_dur": {k: 0 for k in KEY_VERDICTS},
            "key_tonic_local_dur": {k: 0 for k in KEY_VERDICTS},
            "key_mode_local_dur": {k: 0 for k in KEY_VERDICTS},
            "anchor_placed_rows": 0}


def grid_over_range(ours_regions: list, dcml_regions: list,
                    lo: Optional[int] = None, hi: Optional[int] = None) -> dict:
    """The duration-weighted grid of one (reading, annotation) pair over [lo, hi) (None = open).

    See the module docstring for what is exact and what is reported. With lo = hi = None it is the
    whole piece's grid, whose buckets and scored duration equal compare_rn.grid_score_regions'."""
    g = _empty_grid()
    if not ours_regions or not dcml_regions:
        return g
    spans = cmp._dcml_time_spans(ours_regions, dcml_regions)
    valid = [(s, e) for (s, e) in spans if s >= 0 and e > s]
    ours_valid = [(r.start_tick, r.end_tick) for r in ours_regions if r.end_tick > r.start_tick]
    bounds = [t for se in ours_valid + valid for t in se]
    if len(set(bounds)) < 2:
        return g
    g0, g1 = min(bounds), max(bounds)              # the whole grid's span
    lo_c = g0 if lo is None else max(lo, g0)
    hi_c = g1 if hi is None else min(hi, g1)
    if hi_c <= lo_c:
        return g

    def overlaps(s, e):
        return e > s and s < hi_c and e > lo_c

    ours_sub = [r for r in ours_regions if overlaps(r.start_tick, r.end_tick)]
    # The annotation labels from the first to the last whose span overlaps the range, in their own
    # order and with every label between them, so each keeps the end the whole list gives it (an end
    # is the next later label's start; _dcml_time_spans). A span starting before tick 0 counts, as
    # compare_rn._active_index_at counts it.
    hit = [i for i, (s, e) in enumerate(spans) if overlaps(s, e)]
    dcml_sub = dcml_regions[hit[0]:hit[-1] + 1] if hit else []
    g["anchor_placed_rows"] = sum(1 for d in dcml_sub if getattr(d, "abs_tick", None) is None)

    for t0, t1, oi, di in crn.union_of_boundaries_cells(ours_sub, dcml_sub):
        c0, c1 = max(t0, lo_c), min(t1, hi_c)
        if c1 <= c0 or oi is None or di is None:
            continue
        our_r, dcml_r = ours_sub[oi], dcml_sub[di]
        pair = crn.classify_pair(our_r, dcml_r)
        if pair is None:
            continue
        w = c1 - c0
        g["scored_dur"] += w
        g["bucket_dur"][pair.category] += w
        if cmp.roots_agree(our_r.root_pc, dcml_r.root_pc):
            g["root_agree_dur"] += w
        local = annotation_local_key(dcml_r)
        our_key = getattr(our_r, "key", None)
        g["key_local_dur"][_key_identity_verdict(our_key, local)] += w
        g["key_tonic_local_dur"][crn.key_tonic_verdict(our_key, local)] += w
        g["key_mode_local_dur"][crn.key_mode_verdict(our_key, local)] += w
    g["unscored_dur"] = (hi_c - lo_c) - g["scored_dur"]
    return g


# ── one whole piece ────────────────────────────────────────────────────────────────────────────────

def grade_piece(ours_regions: list, dcml_regions: list) -> dict:
    """Every figure of one piece (see the module docstring). Raises AssertionError if the grid
    diverges from compare_rn.grid_score_regions."""
    st = crn.score_regions(ours_regions, dcml_regions)
    out = {"n_ours_regions": len(ours_regions), "n_dcml_regions": len(dcml_regions),
           "region_count": {k: getattr(st, k) for k in _COUNT_KEYS},
           "quality_pairs": sorted([o, d, n] for (o, d), n in st.qe_quality_pairs.items())}
    for mode in DIRECT_MODES:
        s = cmp.dcml_direct_summarize(cmp.compare_ours_vs_dcml_direct(ours_regions, dcml_regions,
                                                                      mode=mode))
        out[f"direct_{mode}"] = {k: s[k] for k in _DIRECT_KEYS}
    a = cmp.dcml_anchored_summarize(cmp.compare_dcml_anchored(ours_regions, dcml_regions))
    out["anchored"] = {k: a[k] for k in _ANCHORED_KEYS}
    grid = grid_over_range(ours_regions, dcml_regions)
    oracle = crn.grid_score_regions(ours_regions, dcml_regions)
    oracle_buckets = {k: oracle.bucket_dur.get(k, 0) for k in crn.RN_CATEGORIES}
    if (grid["bucket_dur"] != oracle_buckets or grid["scored_dur"] != oracle.scored_dur
            or grid["unscored_dur"] != oracle.unscored_dur):
        raise AssertionError(f"grid diverges from compare_rn.grid_score_regions: mine "
                             f"{grid['bucket_dur']} {grid['scored_dur']}/{grid['unscored_dur']}, "
                             f"oracle {oracle_buckets} {oracle.scored_dur}/{oracle.unscored_dur}")
    out["grid"] = grid
    return out


def _add(acc: dict, piece: dict) -> None:
    """Sum one piece's figures into acc (nested dicts of counts; lists of quality pairs merged)."""
    for k, v in piece.items():
        if isinstance(v, dict):
            _add(acc.setdefault(k, {}), v)
        elif k == "quality_pairs":
            c = Counter({(o, d): n for o, d, n in acc.get(k, [])})
            c.update({(o, d): n for o, d, n in v})
            acc[k] = sorted([o, d, n] for (o, d), n in c.items())
        elif isinstance(v, int) and not isinstance(v, bool):
            acc[k] = acc.get(k, 0) + v


def _load_reading(reading, base: Path) -> list:
    if isinstance(reading, list):
        return [cmp._load_region(d) for d in reading]
    p = Path(reading)
    _, regions = cmp.load_analysis(p if p.is_absolute() else base / p)
    return regions


def run_whole(root: Path, repo_root: Path) -> dict:
    pieces, skipped, corpora = [], [], {}
    for label, ours_dir in crn.discover_corpora(root).items():
        tsv_dir = repo_root / crn.CROSS_CORPORA[label]["tsv_dir"]
        acc: dict = {"pieces": 0}
        for p in sorted(ours_dir.glob("*.ours.json")):
            stem = p.name.replace(".ours.json", "")
            tsv = crn._find_tsv(tsv_dir, stem)
            if tsv is None:
                skipped.append({"corpus": label, "piece": stem, "reason": "no table"})
                continue
            try:
                _, ours = cmp.load_analysis(p)
                theirs = dcml.parse_abc_harmonies_file(str(tsv))
            except (OSError, ValueError, KeyError, TypeError) as exc:
                # compare_rn.score_piece's narrow catch (OI-123), the drop named and counted here.
                skipped.append({"corpus": label, "piece": stem,
                                "reason": f"load failed: {type(exc).__name__}: {exc}"})
                continue
            if not ours or not theirs:
                # compare_rn.score_piece and rerun_dcml_comparison leave such a piece out too.
                skipped.append({"corpus": label, "piece": stem,
                                "reason": "no regions" if not ours else "no annotation"})
                continue
            fig = grade_piece(ours, theirs)
            pieces.append({"corpus": label, "piece": stem, "ours": str(p), "tsv": str(tsv), **fig})
            acc["pieces"] += 1
            _add(acc, fig)
        corpora[label] = acc
    aggregate: dict = {"pieces": 0}
    for acc in corpora.values():
        _add(aggregate, acc)
    return {"pieces": pieces, "skipped": skipped, "corpora": corpora, "aggregate": aggregate}


def run_range(items_path: Path, repo_root: Path) -> dict:
    spec = json.loads(items_path.read_text(encoding="utf-8"))
    tables: dict = {}
    readings: dict = {}
    out = []
    for n, it in enumerate(spec["items"]):
        if it.get("tsv"):
            tsv = Path(it["tsv"])
        else:
            tsv = crn._find_tsv(repo_root / crn.CROSS_CORPORA[it["corpus"]]["tsv_dir"], it["piece"])
            if tsv is None:
                raise ValueError(f"item {n}: no table for {it['corpus']}/{it['piece']}")
        if str(tsv) not in tables:
            tables[str(tsv)] = dcml.parse_abc_harmonies_file(str(tsv))
        rd = it["reading"]
        if isinstance(rd, str):
            if rd not in readings:
                readings[rd] = _load_reading(rd, items_path.parent)
            ours = readings[rd]
        else:
            ours = _load_reading(rd, items_path.parent)
        lo, hi = int(it["lo"]), int(it["hi"])
        out.append({"id": it.get("id", n), "corpus": it.get("corpus"), "piece": it.get("piece"),
                    "tsv": str(tsv), "lo": lo, "hi": hi, "n_reading_regions": len(ours),
                    "grid": grid_over_range(ours, tables[str(tsv)], lo, hi)})
    return {"items": out}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("mode", choices=("whole", "range"))
    ap.add_argument("--root", help="whole: the folder of per-corpus output folders")
    ap.add_argument("--items", help="range: the JSON list of items")
    ap.add_argument("--out", required=True, help="the JSON written")
    ap.add_argument("--repo-root", default=str(crn.REPO_ROOT),
                    help="the repository whose tools/dcml/ holds the tables")
    args = ap.parse_args(argv)
    repo_root = Path(args.repo_root)
    if args.mode == "whole":
        if not args.root:
            ap.error("whole needs --root")
        result = run_whole(Path(args.root), repo_root)
        graded = result["aggregate"]["pieces"]
    else:
        if not args.items:
            ap.error("range needs --items")
        result = run_range(Path(args.items), repo_root)
        graded = len(result["items"])
    result = {"tool": "tools/dcml_joint_grade.py", "mode": args.mode, "grader_head": _git_head_short(),
              "input": args.root or args.items, "repo_root": str(repo_root), **result}
    Path(args.out).write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"dcml_joint_grade {args.mode}: graded {graded}; wrote {args.out}")
    return 0 if graded else 1


if __name__ == "__main__":
    sys.exit(main())
