# K8 — prediction (written before any change; #17b)

Landing: f2a87b67e19bff8a4795b5654c365bb6e9a02bae. Files: tools/a8_rebaseline_measure.py,
tools/robust_stop_diff.py, tools/robust_stop_restamp.py, and new tests under tools/tests/.

Standing expectation for every patch except K8-6: **a8's output files are byte-identical** (no
figure, no title, no enumeration line moves), and **robust_stop_diff.py on the start a8 prints
exactly G0/diff_start.txt** (exit 0, OVERALL: PASS, (+0 / -0) on every preset), because every change
below either changes no executed arithmetic, or changes only what is printed on a path the start
a8 and the committed reference never take (a missing summary field, a missing count, a changed
covered-stem set, a refused re-stamp). No other grader's recorded figure moves: the restamp is not
run in this run, and no committed record is regenerated.

Planned patches (stacked, in this order):

1. **K8-1 (H-7.14-10, DT-3).** One preset list: `robust_stop_diff.PRESETS` and
   `robust_stop_restamp.PRESETS` become a8's `PRESETS` (the producer's list), imported, not typed
   again. a8: unchanged bytes. Diff output: unchanged. Restamp: unchanged (same three presets, same
   order). No test (a #6 refactor; proof = the unchanged suite and a8).
2. **K8-2 (H-7.14-2 DT-6, H-7.14-5 DT-23).** One derivation of "share of the scored duration, in
   percent" (`pct_of_scored` in robust_stop_diff), called by the diff's key-agree home/local and
   key-abstain figures and by the restamp's `pct` (which keeps its 4-dp rounding and still raises
   on a missing field). A summary missing `b_key_fail` or `scored_dur` makes the abstain figure
   `n/a` (and the abstain-rise flag is then not evaluated, as stated) instead of a silent 0.0 %.
   Fire-rate on the start a8: 0 (every agg carries both fields) → diff output unchanged; restamp
   arithmetic identical (same float expression, same rounding). Edge cases changed (stated): a
   missing `b_key_agree`/`scored_dur` prints `n/a` instead of a KeyError; a local column with
   scored_dur 0 prints 0.0000% like the home column instead of n/a. Behavior test: new file, fails
   before (abstain printed 0.0000% for a summary missing b_key_fail), passes after.
3. **K8-3 (H-7.14-4, DT-10).** The coverage-reconcile comment states its false-negative paths (a
   candidate that loses some covered pieces and gains as many others; a count missing on either
   side). When a count is missing, the tag reads that the coverage was not reconciled, not `OK`
   (the pass/fail is unchanged: a missing count never failed and still does not). When both sides
   record the per-stem score map (its keys are the covered stems), the stems covered by the
   reference and not by the candidate, and the reverse, are named (informational, like SCORE
   CHANGED; no verdict changes). Fire-rate on the start a8: 0 (both counts 316, the same 316 stems
   on every preset) → output unchanged. Behavior test: new file, fails before (equal-count swap
   names no stem), passes after.
4. **K8-4 (H-7.14-12 DT-24, H-7.14-13 DT-4, H-7.14-11 DT-2).** robust_stop_restamp.py:
   (a) refuses a `--snapshot` that is the reference folder itself; (b) refuses to write when the
   outgoing manifest carries preset columns and no `--supersedes-key` is given, when the key does
   not begin `superseded_` (the carry-forward loop carries only such keys, so the next re-stamp
   would drop it), or when the key is already in the outgoing `reproduce_status`; (c) the
   docstring says which provenance entries are declared by the operator (head, corpus hash,
   snapshot, ratification, adoption commit) and which are derived; `corpus_complete` is derived
   from the summary's own load-failure counts (true only when every preset found the same number
   of `.ours.json` files, none failed to load and none was empty; null when the summary predates
   those counts), with its basis recorded beside it; `corpus_scores`, `wir_coverage` and
   `wir_excluded_no_annotation` are taken over all presets (one number when they agree, else each
   preset's). Expected: the two existing restamp tests stay green (their outgoing manifest has no
   preset columns, their snapshot is a separate folder); the dry run's printed presets block is
   unchanged. No figure moves: restamp is not run on the reference in this run. Rows -12 and -11
   are only partly closable (see lines.csv): checking that the snapshot is the *outgoing*
   reference needs the existing test's fixture (snapshot manifest `{}`) changed, outside the run's
   files; deriving head and corpus identity needs a8 to record them in summary.json, which changes
   a8's output. Behavior tests: new file, each guard fails before (the re-stamp proceeds) and
   passes after.
5. **K8-5 (H-7.2-10 DT-23; F-7.2-7 comments).** a8: an OSError reading the When in Rome file for
   its fingerprint ends the run naming the stem and the file, instead of fingerprinting empty
   bytes. Fire-rate on the start corpus: 0 (every covered file was just read by the loader) → a8
   byte-identical. The comments that call the music21-filtered variant-(a) count "genuine" say
   instead that it is a lower bound on disagreement with the human annotation (M-S1); the cell key
   `m21_genuine` is kept (tools/wir_placement_check.py:153, K7's file, reads it). Behavior test:
   new file, fails before (the run completes with the empty-bytes fingerprint), passes after.
6. **K8-6 (F-7.2-7, the published label).** The title line a8 writes into each
   `<preset>_variant_a_root_fail_cells.txt` drops "(genuine)" for "(a lower bound on disagreement
   with the human annotation)". **Expected to move a8's bytes**: line 1 of the three
   `*_variant_a_root_fail_cells.txt` files, and nothing else (no figure, no summary.json byte, no
   runs file, no mapping file; robust_stop_diff's output unchanged, as it reads no cells file).
   By act 4 step 2 the session holds it (class (ii), no figure moved). No test (wording).

Rows held without a patch: **H-7.2-1** (the one home of the union-of-boundaries cell loop is
compare_rn.grid_score_regions, K2's file: a cell iterator must be published there before a8 can
call it); **H-7.2-2** (the one home of the per-region BIR=false gate is characterise_bir_false.run's
loop, K3's file, also typed again in analyze_inversion_errors.py, K3's; a8 cannot call a function
that does not exist, and characterise_bir_false cannot import a8 without a cycle).
