# X1 — prediction (written before any change; #17b)

Base: the landing `002bda6af7` with S's two patches applied and committed in the worktree
(`126c294056` = S-1, `13671d77fe` = S-2). Every X1 patch is made on `13671d77fe` (stacked, each on the
previous X1 commit), keeps clear of `_comparable_notation` and of the `format_report` / `format_grid_report` hunks.

Rows (11): F-7.7-10, F-7.10-13, F-7.17-2, F-7.S-1, F-7.S-79, H-7.12-33, H-7.14-29, H-7.2-1, H-7.2-2, H-7.7-30,
H-7.8-26.

## Planned patches and their expected effect

**X1-1 — the word "genuine" in the music21-filtered total** (`tools/characterise_bir_false.py`,
`tools/tests/test_metric_scripts.py`, new `tools/tests/test_x1_lower_bound_wording.py`). Rows F-7.7-10, F-7.17-2.
The line `TOTAL genuine BIR=false: <n>` becomes a total named as a music21-filtered lower bound on disagreement
(M-S1); the comment saying the word stays until its pin changes goes. The two pinned strings in
`test_metric_scripts.py` (`TestCharacteriseBirFalse.test_total_bir_false_is_one`, `.test_main_validates_manifest_then_runs`)
and the section comment change with it (rule 1's exception, M-S1). The count n is unchanged.
- a8: no file moves (a8 imports `validate_corpus_dir` and does not read this line). No analysis output, no golden.
- Another tool's figure: none; no tool parses the line (git grep: only the two tests). characterise_bir_false's
  printed count on baroque unchanged; only the wording of one line changes.
- Test: the new test fails before (the line still says "genuine") and passes after.

**X1-2 — S1/S2 named by what they compute** (`tools/compare_rn.py`). Row F-7.10-13 (rename only).
The `--key-breakdown` lines, its `--help`, `format_key_breakdown`'s and `key_disagree_subtag`'s docstrings and the
block comment stop naming S1 "tonicization label-gap" and S2 "genuine key error"; they say our key equals / differs
from the annotation's global key. No count moves. The `key_disagree` bucket name is NOT renamed: it is the identifier
a8 writes into its `bucket_dur` (RN_CATEGORIES) and the committed robust_stop summaries carry; renaming it moves a8's
output, so that part is held.
- a8: no file moves. compare_rn `--key-breakdown`: two label texts change, every number byte-identical.
- No test pins the S1/S2 texts (the report-modes test pins only the heading "KEY-CONTEXT BREAKDOWN", kept).

**X1-3 — the cross-corpus duration-weighted unit beside its per-corpus values** (`tools/compare_rn.py`, new test).
Row F-7.S-79. `--cross-corpus --granularity-robust` prints each corpus's duration-weighted block before the
aggregate (M-S12, convention 5). Aggregate block unchanged.
- a8: no file moves (a8 does not call main). compare_rn `--cross-corpus --granularity-robust`: gains one block per
  corpus; the aggregate's numbers unchanged.
- Test: fails before (no per-corpus duration block), passes after.

**X1-4 — the M-S27 (b) and (d) values' one home in compare_rn** (`tools/compare_rn.py`, new test). Rows H-7.12-33,
H-7.8-26 (callers stay held). New functions: the tonic-alone and mode-alone verdicts of our key against an annotation
key (on the graded identity the key columns use today: the committed reduction `_our_key_ident` and
`_dcml_key_tonic`, tonics as pitch classes; abstain buckets as a8's); and the constant-key reference value of one piece
(the annotation's local key that covers the most graded duration, and the duration it would agree on if held over the
piece). Read against the local key; reading them against the home key is held (17:28 Q3). The spelled tonic-alone
value is held (it needs a spelled key reading, which is how a key is graded: the second re-baseline, rule 7).
- a8, outputs, goldens: none move (new functions, no caller changed). Test: fails before (functions absent).

**X1-5 — the union-of-boundaries cell loop published once** (`tools/compare_rn.py`, new test). Row H-7.2-1 (home).
A function yielding the grid's cells (t0, t1, our index, annotation index); `grid_score_regions` calls it. Behavior
unchanged. a8's `build_piece_grid` (X3's file, H-7.10-41), `mode_grading_adjudication_probe.build_cells` and
`tools/joint_estimator/gen_wir_alignment_probe.py` (never changed) are not mine: held / wait.
- a8: byte-identical (its oracle `grid_score_regions` gives the same buckets). compare_rn `--granularity-robust`
  byte-identical on baroque.

**X1-6 — the per-region BIR=false gate published once** (`tools/characterise_bir_false.py`, new test). Row H-7.2-2
(home). A function returning the regions kept by the gate; `run` calls it. Behavior unchanged.
a8's `batch_gate_cases` (X3's H-7.7-36) and `analyze_inversion_errors.main` (no piece's file) wait / held.
- a8: byte-identical (a8 does not call the new function yet). characterise_bir_false baroque output byte-identical
  apart from X1-1's line.

**X1-7 — the tick resolver's branch published once** (`tools/compare_analyses.py`, new test). Row H-7.7-30 (home).
A function naming which branch `_dcml_tick_for` takes (none / anchor / interpolate / extrapolate) with the two
neighboring anchors; `_dcml_tick_for` dispatches on it. Behavior unchanged. The probe
(`tools/cc_oi125_extrapolation_probe.py`) is not mine: held with where.
- a8: byte-identical (a8's DCML spans read `_dcml_tick_for` only for labels without abs_tick; same ticks).

## Rows with no patch
- **F-7.S-1:** waits: its parts in X2's files (F-7.13-2 `oracle_root_metric.py`, F-7.14-8 `run_validation.py`) and
  its a8 part (K8-6, act 5); compare_analyses' part already fixed (224413b796); X1-1 is its characterise part.
  Its self-check addition (three_way_classify's `no_dcml` for our missing root, F-7.17-8) changes how a missing root is
  counted: second re-baseline.
- **H-7.14-29:** held for the second re-baseline (near_agree in `compare_analyses.agreement_rate` is what counts as
  agreement, rule 7).

## Overall
No a8 figure, no analysis output, no golden, no committed side figure is expected to move under any X1 patch. Only
printed text moves: characterise_bir_false's total line (X1-1), compare_rn's S1/S2 labels (X1-2) and compare_rn's
cross-corpus duration report gaining per-corpus blocks (X1-3).
