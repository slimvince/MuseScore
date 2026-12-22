# K6 — prediction (written before any change; not edited afterwards)

Landing: f2a87b67e19bff8a4795b5654c365bb6e9a02bae. Piece files: `tools/compare_l6_oracle.py`, new
`tools/key_change_matcher.py`, new test file under `tools/tests/`.

## What I will change (one patch, K6-1)

1. New module `tools/key_change_matcher.py`: the one matcher of M-S28 (b) (also the procedure M-S47 (c) and M-S48 name).
   Each change of either side is matched to at most one change of the other, within a tolerance given per ground-truth
   change in ticks; of all such matchings the one taken has (1) the most matched pairs, then (2) the most hits (a pair
   whose two arrival keys are equal; callers that grade a place only give no key, so every pair is a hit), then (3) the
   smallest sum of distances, then (4) a tie order pinned in the module: the matching that holds the candidate pair
   first in the order (distance, analysis position, ground-truth position), then the next, and so on. Exact, by
   Kuhn–Munkres (the Hungarian method) on integer weights, per connected group of candidate pairs. A ground-truth change
   may carry two positions (a pivot's two edges, M-S28 (f)): its distance is the smaller. Published per call: pairs,
   hits, right place wrong key, false (unmatched analysis), missed (unmatched ground truth), signed offsets of the
   hits, precision = hits / analysis changes, recall = hits / ground-truth changes.
2. `tools/compare_l6_oracle.py` routed to it: `match_points` becomes a thin adapter over the new matcher (same
   signature, same `MatchResult` fields, plus `hits` and `right_place_wrong_key`), so its two in-file callers and its
   reader `c1_reliability.py` (K4's file, not edited) get the one matcher; `score_l6`'s key-area grading gives each
   change its arrival key (tonic pitch class, mode) on both sides, so a key-area change that arrives at another key is
   counted as right place, wrong key, not as a hit; precision and recall of every value are formed from hits.
   Docstring and the tolerance comment corrected: 480 ticks is one quarter note, not M-S28 (d)'s notated beat.
   No tolerance is changed (the beat and bar tolerances need the metre at each DCML position, which
   `dcml_parser.py`, K1's file, does not carry).
3. A new test file `tools/tests/test_key_change_matcher.py` (fails on the landing: the module does not exist; and the
   greedy `match_points` matches fewer pairs on a chain case; passes after).

## Per worklist row

| Row | What I will do | Figure expected to move |
|---|---|---|
| F-7.S-50 | matcher (pairs, hits, distance) and key-area hits in compare_l6_oracle (K6-1). Beat and bar tolerances and L2's tonality edges remain: held. | compare_l6_oracle key-area P/R (see below); boundary and cadence P/R (see below) |
| F-7.S-51 | compare_l6_oracle's half routed to the one matcher (K6-1); the second matcher `_match_points` stays in `compare_progressions_oracle.py`, outside the run's files: held | none beyond the above |
| F-7.6-6 | c1_reliability's cadence row reads `l6.match_points`, so it gets the M-S28 (b) matcher through the adapter; its one tolerance stays (K4's file; metre in K1's): held | c1_reliability cadence row (matched cadences, the binned correctness) |
| F-7.18-3 | theta_fit.py (K4's file): held | none |
| F-7.4-4, F-7.S-52, F-7.S-54 | grade L3's cadence or phrase readings, not built: waits (L3's builds) | none |
| F-7.S-61, F-7.S-64 | need L2's principal value mass (F-7.S-60): waits; files are K4's | none |
| F-7.S-62 | `l15_split.py`, outside the run's files: held | none |
| F-7.S-66 | needs L3's masses at M-S47's tolerances (M-S58); c1_reliability is K4's: waits | none |

## Quantitative predictions (on the cached dev-bed dumps under the main tree's ignored `tools/corpus_l6_oracle/`)

Measured with a scratchpad script, before (the landing's `compare_l6_oracle.py`) and after, same data, no
`batch_analyze` run.

- **a8: does not move** (a8 imports compare_analyses, compare_rn, characterise_bir_false, dcml_parser; none imports
  compare_l6_oracle). No ignored data folder changes; no reference file changes.
- **Boundary P/R (fullspine and --l6 paths) and cadence P/R** (`compare_l6_oracle.py`, printed and in its `--out`
  JSON; the recorded L6_BOUNDARY_BASELINE 0.348 / 0.224 from `cc_tsv_oracle_report.md` §3.1): the matched count can
  only rise or stay (the new matcher maximizes pairs; greedy nearest-first is one admissible matching). Predict a rise
  of 0 to 1 % of the matched count per aggregate (direction: up or flat, never down), so P and R move by at most
  +0.5 percentage points.
- **Key-area P/R** (`--l6` path): hits are a subset of today's matched pairs (plus at most the rise above).
  Predict the key-area precision and recall fall, hits being 30 % to 70 % of today's matched pairs; the
  right-place-wrong-key count, newly published, is the remainder.
- **Tonic/mode per-area share, cadence alignment counts, GT cadence-at-phrase-end rate**: the per-area share and the
  alignment counts do not move; the cadence-at-phrase-end rate's matched count rises or stays (same matcher argument).
- **c1_reliability's cadence row** (`c1_reliability.py`, K4's, via `l6.match_points`): the set of matched analysis
  cadences changes on at most 1 % of cadences; the count of correct cadences rises or stays; per-bin empirical
  correctness moves by at most 1 percentage point. Its L1.5 row (no matcher) does not move.
- **l15_split.py** reads only `DEV_BEDS`, `_corpus_pieces`, `TOLERANCE_TICKS`: does not move.
