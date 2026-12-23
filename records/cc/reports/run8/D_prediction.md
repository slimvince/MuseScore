# D — prediction (written 2026-12-23 11:22, before any change or measurement; not edited afterwards)

Piece D of run 8: a grader of the joint analysis against the DCML human analyses. Worktree `C:/w8/D` at
`bc23390e63`. Everything below was read with the file tools and `git grep`/`git log` only; nothing was
changed or measured before this file.

## What I will change

- If no committed tool grades a list of (piece, tick range, reading): a new `tools/dcml_joint_grade.py` and
  `tools/tests/test_dcml_joint_grade.py` (D-1.patch). Whole mode: per piece, the committed functions only
  (`compare_rn.score_regions`, `compare_rn.union_of_boundaries_cells` + `classify_pair`,
  `compare_analyses.compare_ours_vs_dcml_direct` / `compare_dcml_anchored` and their summaries), with a
  self-check that its grid buckets equal `compare_rn.grid_score_regions`. Range mode: the same cells, clipped to
  [lo, hi). No other file.

## What I will measure (Python graders only; no analysis process, rule 6/10)

- M-a: `compare_rn.py --cross-corpus --granularity-robust` run from a `git archive` of `tools/` at `4a127a93eb`
  and at `82924c12e4`, on the on-disk legacy folder `C:/s/MS/tools/reports/live_head_verify`, against run 6's
  recorded before/after aggregate lines (`records/cc/reports/run6/figures/K1-2.md`).
- M-b: the same folder graded by HEAD's compare_rn and rerun_dcml_comparison, and by the new tool's whole mode.
- M-c: the new tool's range mode, applied over a partition of each piece of that folder, summed, against its
  whole mode.

## Premises

1. **The committed graders are arm-agnostic readers of `.ours.json`.** VERIFIED: `compare_analyses._load_region`
   (`tools/compare_analyses.py:84-113`) reads `measureNumber, beat, startTick, endTick, duration,
   rootPitchClass, quality, chordSymbol, romanNumeral, key, keyConfidence, …, bassIsRoot, pitchClassSet`;
   `compare_rn.score_corpus` / `grid_score_corpus_tsv` and `rerun_dcml_comparison._aggregate_corpus` take any
   folder; the matcher is `compare_analyses.align_dcml_regions` mode `time-overlap` (`DEFAULT_DCML_MATCH_MODE`,
   :622), lenient-OR 50 %, DCML spans from `_dcml_time_spans` (abs_tick from `quarterbeats_all_endings`).
2. **The joint writer writes every field the graders read.** VERIFIED: `tools/batch_analyze.cpp:5258-5278`
   (`writeJointInferenceJson`), ticks on DIVISION = 480 (`static_assert` :5184).
3. **Run 1's DCML-table figures are of the LEGACY arm, not the joint.** VERIFIED: run 1's `M0/figures.py:161-162`
   makes each cross output with `batch_analyze <mscx> <out>` (no `--joint-inference`); its manifest's command
   line says "run_*_validation.py's invocation"; at `dce4ea8f40` `tools/batch_analyze.cpp:4926-4932` says the
   flag is default OFF and "a flag-less batch_analyze still runs the legacy pipeline" (unchanged at HEAD,
   :5613-5623); `run_mozart_validation.py` passes no `--joint-inference` (then and now). **This contradicts the
   brief's step 2**, which asks joint outputs to reproduce run 1's figures: joint outputs cannot reproduce a
   legacy-arm figure. A STOP for that measurement as written (rule 5); the establishment can still be made on
   run 1's own inputs (below).
4. **No committed whole-score joint outputs of the DCML corpora exist.** VERIFIED: `tools/corpus/` holds only the
   chorale preset folders (51 `corpus_manifest.json`, none DCML); the DCML outputs on disk under
   `tools/reports/` are legacy, the newest `live_head_verify` (stamped 2026-06-13). Act 2 made no DCML pass.
5. **Run 1's inputs can be remade exactly.** PARTLY VERIFIED: run 1's `M0/analysis/manifest.json` survives with
   586 cross runs, each with its sha256 (cpe_bach 66 of them); the outputs themselves are gone; the binary copy
   `…/579797358681/scratchpad/bin/batch_analyze.exe` exists (its sha256 against the manifest's `074598f2…`:
   UNVERIFIED until hashed). Whether today's `tools/dcml/*/MS3` scores are run 1's: UNVERIFIED (the per-file
   sha256 check settles it).
6. **Run 1's 520 movements = 586 − cpe_bach's 66.** UNVERIFIED (inference: cpe_bach has no row in run 1's
   table; the legacy arm's 0-region C.P.E. Bach outputs are skipped by `if not ours_regions … continue`).
7. **The grader modules at a commit reproduce that commit's recorded figures on the same inputs.** UNVERIFIED
   (M-a tests it on run 6's record).
8. **Range mode by clipping the union-of-boundaries cells is exactly additive** over a partition of the grid's
   span, for the bucket and scored durations. By construction; UNVERIFIED until M-c. Caveats known now: (i) a
   DCML row without `abs_tick` is placed from the reading's own measure anchors, so a partial reading can move it;
   (ii) the last DCML label ends at the reading's last tick (`_dcml_time_spans` piece_end); (iii) the unscored
   duration is additive only where the readings given cover the same ticks.

## What I expect

- **Item 1:** a committed tool serves the whole score (compare_rn `--cross-corpus`, rerun_dcml_comparison), on
  any folder of `<label>_*` subfolders, for the 10 `CROSS_CORPORA`; **none** grades a tick range or a reading
  given as a list — so D-1.patch is written.
- **M-a:** exact equality with run 6's recorded aggregate lines at both commits (before: rn 22733/62129, root
  40329/62129, exact 15901, partial 6832, key_disagree 13300, quality_disagree 4296, root_err 21800, grid scored
  66296199; after: 22793, 40522, 15902, 6891, 13412, 4317, 21607). Probability about 0.9.
- **M-b (HEAD vs `82924c12e4`, same folder):** matched 62129 and root_agree 40522 unchanged (no later commit
  touches the TSV root or the matcher's result); exact + partial unchanged at 22793 while exact rises by tens to
  a few hundred (run 7 S-2, notation equivalence); the key_disagree / quality_disagree split moves by under 300
  (run 6 K2-3); compare_rn's printed rn_agree falls to exact/matched (run 7 S, the counting change). The new
  tool's whole mode equals HEAD's compare_rn and rerun_dcml_comparison numbers exactly.
- **M-c:** exact additivity on every piece of the folder for scored and bucket durations (0 differences), with
  the number of DCML rows without abs_tick reported (expected 0 or near 0 on these corpora).
- **The establishment run the session must make** (act 6): (E1) run 1's binary copy, flag-less, over run 1's 586
  cross jobs, each output's sha256 equal to run 1's manifest (expected 586/586); then the grader at `2730e35f29`
  (run 1's after commit) reproduces run 1's "after" DCML-table figures exactly (expected), and the grader at HEAD
  differs only by named commits; (E2) HEAD's build with `--joint-inference` over the same movements gives D's
  whole-score joint figures. For E2 I expect some long movements (Beethoven quartets) to need more than run 1's
  120 s; a joint weighted time-overlap root agreement somewhere in 55–75 % (no basis for a sharper figure: the
  joint arm has never been graded on these corpora).
