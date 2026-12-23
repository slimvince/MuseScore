# Reviewer V1, run 7 of the fix plan (act 9): the Python commits and act 5

Reviewed: lines 1–31 and 33–36 of `commits.txt` (C, S-1, the snapshot, K8-6, K1-3, K1-4, S-2, the re-baseline, R ×2,
X1 ×7, X2 ×10, X3 ×4, L ×4), with each commit's diff (`git show`), its piece's `prediction.md` and `lines.csv`, the
figures files, the session's per-patch proof (`A/…`), act 5's evidence (`RB/…`), the worklist rows and their texts
(the two adjudication CSVs, and `hits.csv` through `git grep`), and `records/cc/reports/run6/held/stacked.md`.

Independent checks run by V1 (scripts and outputs under `V1/`):
- K8-6, K1-3, K1-4 commits against run 6's held patches (git blobs at the landing), and S-1 and S-2 against
  `S/S-1.patch` and `S/S-2.patch`: every +/- line equal (`V1/patch_eq.py`).
- The snapshot commit `c37aaf7dad`: every blob in `snapshot_2026-12-22_pre_run7_label_reading/` has the same hash as
  the file of the same name in `tools/robust_stop/` at `4c8a808d6f`; the only extra file is `SNAPSHOT_NOTE.md`, whose
  text is §5's.
- The re-baseline `af4de8edd9`: the nine mapping, run-list and summary files equal `RB/a8_after` (CRLF→LF)
  (`V1/cmp_ref.py`); the outgoing ones at `c5bb8b6cbe` equal `RB/a8_before`. `summary.json`'s `agg.bucket_dur` on every
  preset is exact 4,318,800, partial 1,541,760, key_disagree 1,045,800, quality_disagree 90,480, root_err 1,081,560:
  the stacked table's after column.
- Act 5's a8 folders: `G0/a8_start` = `RB/a8_before`; `RB/a8_K8-6` differs from `a8_before` only in line 1 of the three
  variant-(a) cells files; `RB/a8_K1-4` → `RB/a8_after` differs only in `summary.json` (6 lines, the exact/partial
  buckets) (`V1/cmp2.py`).
- Act 5's check: the check-5 table of `RB/checks/wir_placement_checks.json` is equal, every preset, to run 6's committed
  `records/cc/reports/run6/held/stacked/wir_placement_checks.json` (floats and intervals exactly), `figures_moving` and
  the left-out durations equal; checks 1–4 and the replica held; check 2: 8 labels "label newly read", 3 roots "root
  changed at an unchanged place", no UNEXPLAINED; check 4's added/removed runs (+3 / −6, every preset) are exactly the
  ones `K1-3.md` and `K1-4.md` name (`V1/rb_check4.txt`, `V1/cmp_tables_mine.txt`).
- Behavior tests on the code before: C's new test file run against the tools at `002bda6af7` (exported by
  `git archive` into `V1/p_c/`): 10 of 11 fail (9 errors, 1 failure; the one pass is the offset guard); X3-2's
  `test_x3_merge_runs.py` against the tools at `f002af0e7c` (`V1/p_x3/`): 3 of 3 fail. The pieces' own before-runs
  (`R/new_before.txt`, `X1/t1…t7_before.txt`, `X2/new_tests_before.txt`, `X2/fixture_before.txt`,
  `L/new_tests_before_rv_cp.txt`, `L/pedal_test_before.txt`, `S/S1_test_before.txt`, `S/S2_test_before.txt`,
  `C/tests_before_constants.txt`) show every behavior test failing before; the tests that pass both ways are declared
  guards (S-2 `StillPartial`, R `TheManifestNamesHaveOneHome` and the C++ preset-list comparison, C's offset case).

## First-kind points

**None.** No verdict found wrong on its row's own text; no a8 figure, analysis output, golden or committed record moved
by any reviewed commit except act 5's ratified re-baseline (whose figures equal the ratified ones); every side figure
that moved was declared by its piece before the change and is recorded in its figures file (listed below); every
behavior test fails on the code before.

## Act 5: the checks and the re-baseline (holds)

- Step 1: S-1 + S-2 code hunks equal K2-5's apart from S-1's printed label (`RB/hunk_equality.txt`; confirmed by V1's
  patch comparison).
- Steps 2–4: `a8_before` = start a8; K8-6 moves only the three titles; K1-3 with `--grader-change` exit 0
  (`RB/diff_K1-3.txt`); `diff_after.txt`: every preset runs 3103 → 3100 `(+3 / -6)`, class (b) 1,009,320 → 1,007,640,
  key local 82.5743 → 82.5594, home unchanged, OVERALL PASS.
- Step 5: every judged check held, every moved label and run under one of C's two classes, the table equal to the
  ratified stacked table on every preset to full stored precision.
- Step 6: `diff_restamped.txt` `(+0 / -0)` on every preset; the manifest reads root 86.6117, rn 72.546, key_home
  56.4364, key_local 82.5594, class (b) 1,007,640, scored 8,078,400, runs 3100 (superseded 3103 and 4547 kept); the
  inserted texts in `tools/robust_stop/README.md` and both places in `docs/rules/gate_and_preset_policy.md` match §5
  and their figures equal the manifest's at the rounding shown (`RB/check_texts.txt`, read against the diff); nothing
  else in either file changed.
- The manifest gains two derived/declared notes (`corpus_complete_basis`, `declared_note`) and reorders the
  leave-out-list keys: written by `robust_stop_restamp.py`, not by hand.

## Side figures that moved (all declared; none a first-kind point)

| commit | what moved | declared where |
|---|---|---|
| `4c8a808d6f` S-1 | `compare_rn --wir-bach` rn_agree 74.5 → 60.4 % (regions), 72.5 → 52.9 % (duration), labeled | `S/prediction.md`, `figures/S-1.md` |
| `f2ea68bed3` R-1 | `bach_<preset>_*.json` gains four keys, written after the manifest | `R/prediction.md`, `figures/R-1.md` |
| `a6bc0e2f12` X1-1 | `characterise_bir_false` total line wording (count 641 unchanged) | `figures/X1-1.md` |
| `5061d08e9c` X1-2 | two `--key-breakdown` labels | `figures/X1-2.md` |
| `9474faf934` X1-3 | per-corpus duration blocks added; aggregate unchanged | `figures/X1-3.md` |
| `7253ad7f3a` X2-1 | four `oracle_root_metric` label lines | `figures/X2-1.md` |
| `b9fa605e6e` X2-3 | one printed line in `run_bach_preset` | `figures/X2-3.md` |
| `dfa8f0c155` X2-5 | `rerun_dcml_comparison` prints its dash in UTF-8 on a cp1252 console | `X2/prediction.md` |
| `f72a0ab2c6` X2-6 | `analyze_bir_true_iter19` on the legacy corpus: alt qualities, clean-alt counts 68 → 9, CAT1-CLN list | `X2/prediction.md`, `figures/X2-6.md` |
| `85c7182b25` X2-8 | `theta_fit` `squash_note` text; committed ledger not rewritten | `figures/X2-8.md` |
| `f5eec7993e` X3-3 | `classify_key_disagreement` report gains two stamps per preset | `X3/prediction.md`, `figures/X3-3.md` |
| `bb9bb1dae7` L-4 | `measure_joint_probe` pedal owed-P1: Baroque 1/5 → 3/5, Jazz 1/2 → 2/2, Default 1/5 → 3/5 | `L/prediction.md`, `figures/L-4.md` |

**The committed record `tools/reports/joint_probe_measure.json` (tracked, last `7d648d9fa5`) is now stale** in its
`pedal_owed_p1` block (not rewritten, rule 1); it belongs in the report's list of stale records.

## Second-kind points (for the report; none calls for a revert)

1. **R-1 `f2ea68bed3`, OI-409: the brief's wider condition is not met, and the new comment says it is.** The brief asks
   that "no module imports characterise_bir_false for" the manifest's names. At HEAD five tool modules and two tests
   still read them through it: `a8_rebaseline_measure.py:90, 708` (`cbf.ARM_JOINT`, `cbf.ARM_LEGACY`),
   `c1_reliability.py:484`, `calibration_fit.py:396`, `cc_eg2_probe.py:436-437`,
   `mode_grading_adjudication_probe.py:207, 368` (`cbf.MANIFEST_NAME`, `cbf.ARM_*`), and
   `tests/test_calibration_family_reads.py:145, 158`, `test_eg2_oi125_probe_inputs.py:52`,
   `test_mode_grading_probe_inputs.py:49` (`git grep` at `38e4a290b0`). R's `lines.csv` marks OI-409 `fixed` and
   names "six other modules … outside R's files" in its note. OI-409's own text (two modules naming each other) is
   resolved, so the verdict is not wrong on the OI. But (a) by rule 7 the remainder should be recorded `held` with
   where it lies (those files, no piece's), and (b) the comment R-1 writes in `characterise_bir_false.py` ("a module
   that needs them imports them from run_bach_preset, not through this module") is contradicted by those modules
   (#10: the text no longer matches the code). Proposed: the report records the remainder as held, and an open-items
   line for routing those readers and correcting the comment.
2. **R-2 `6dd0055d59`:** `BUILD_AND_TEST.md` now gives the legacy measuring lines `--expect-arm legacy`, and still says
   "CLAUDE.md gate block (C) carries the same two pairs". `docs/rules/gate_and_preset_policy.md:480, 482` carry them
   without the flag. The effect is the same (legacy is the default), but the two texts now differ. `docs/` was outside
   R's files: for the report.
3. **Worklist verdicts left at `waits` that later pieces settled (act 10's `worklist_verdicts.csv`):**
   - H-7.2-1 (X1: "waits on X3 to route a8.build_piece_grid"): X3 held that half for the second re-baseline (H-7.10-41,
     the N place of F-7.2-5). It should read `held` (a8 half: second re-baseline; mode-probe half done by `0ac3c03fae`;
     `gen_wir_alignment_probe.py` never changed).
   - H-7.2-2 (X1: "waits on X3 to route a8.batch_gate_cases"): done by `f002af0e7c`. The remainder,
     `analyze_inversion_errors.main`'s copy, is in no piece's files, so it should read `held` there.
   - F-7.S-1 (X1: "waits"): its three parts are now committed (`516a0a9a96` K8-6, `7253ad7f3a` F-7.13-2, `9a04c97db1`
     F-7.14-8, with `a6bc0e2f12` and `224413b796`). Only the self-check's `no_dcml` addition is left, and it is held for
     the second re-baseline.
4. **C `fa180ebc32`, reproducibility (#16):** check 2's loop sorts labels by (measure, beat, pass) without the label
   (`key=lambda k: (k[0], k[1], k[3])`, a line from before C). So two labels at one place come out in string-hash
   order. C's new classes produce such places (bwv418 `IV`/`N`, bwv276 `VI6`/`N6`), and the session saw the order of
   bwv418's pair differ between two runs (`figures/C-1.md`). The checks JSON is therefore not byte-reproducible; no
   verdict depends on the order.
5. **C `fa180ebc32`, what an explanation proves:** check 4 explains a run by the classes found anywhere in its chorale
   (`causes_in_stem`, a design from before C). For example, `bwv174.5@6000` is explained as "label newly read" because
   the chorale has one, not because that label was traced to the run. "Root changed at an unchanged place" names what
   was seen (same label, same tick, other root, same offset), not why it happened. Both are as the brief and the
   protocol ask; noted so that no reader takes them as causal proof.
6. **X3-3 `f5eec7993e`:** the session found that `classify_key_disagreement`'s `examples_per_local_cause` depends on
   the order workers finish (`as_completed`), so two runs of the same code differ (`figures/X3-3.md`). This is older
   than run 7 and a #16 defect for the report.
7. **X3-4 `0ac3c03fae`:** it removes the freeze line 179 of the mode probe, which the N row H-7.12-28 cites as
   evidence. That row's own place (line 181) is kept word for word. The session read "a line marked N" as the row's
   own place (`figures/X3-4.md`); the reading should be confirmed with the user.
8. **X2-7 `1233182b20`:** X2 predicted a small rise in `cad_matched`; the 718 dev-bed pieces gave exactly the same
   result (1024). This is within "rise or stay", and it means the greedy matcher's failure case never occurs on this
   corpus. The new matcher is correct by its test.
9. **Pinned expected values changed:** only X1-1's two strings in `test_metric_scripts.py` (rule 1's exception, M-S1).
   They are for the report's §9. X2-10 changes fixture inputs (`mn_onset`), not expected values.

## Per commit: verdicts checked

- **C** `fa180ebc32`: no rows. The classes match the brief. The run-5 inputs give the same verdicts
  (`C/cmp_run5.txt`, every item EQUAL). Run 6's K1-3, K1-4 and stacked states now give checks 2 and 4 held.
- **S-1** `4c8a808d6f`: F-7.10-8 (compare_rn part) and H-7.10-36. Correct; a8 unchanged.
- **Snapshot** `c37aaf7dad`, **K8-6** `516a0a9a96` (F-7.2-7), **K1-3** `cabdb83b74`, **K1-4** `300530f6c5`, **S-2**
  `c5bb8b6cbe`, **re-baseline** `af4de8edd9`: as above. F-7.2-7: no music21-filtered count in a8 or
  `analyze_inversion_errors` is called "genuine" any longer; what is left is the cell key `m21_genuine`, named as kept
  for history at `a8_rebaseline_measure.py:210`.
- **R** `f2ea68bed3`, `6dd0055d59`: OI-419 fixed (comment only). OI-409: see point 1. H-7.14-15/-18/-21/-23/-24 and
  H-7.17-12/-13 as predicted. `batch_analyze.cpp` reads `--fullspine-no-override` only under `--dump-fullspine`
  (`fullSpineNoOverride` is used only at lines 6317-6318), so the new usage error refuses only a flag that did
  nothing, and no caller passes it alone (`git grep`).
- **X1** (7 commits): F-7.7-10, F-7.17-2 and F-7.S-79 fixed. F-7.10-13 held (S1/S2 renamed; the `key_disagree`
  identifier is in a8's output). H-7.12-33 and H-7.8-26 held (homes published, callers and home-key reading held).
  H-7.14-29 held (second re-baseline). H-7.7-30 held (the probe's copy is in no piece's file). H-7.2-1, H-7.2-2 and
  F-7.S-1: see point 3. The refactors (X1-5, X1-6, X1-7) keep behavior: same cells, the same gate in the same order,
  the same ticks; a8 byte-identical.
- **X2** (10 commits): F-7.13-2, F-7.14-6, F-7.14-8, F-7.18-8, H-7.10-12, H-7.10-38, H-7.2-11 and H-7.16-6 fixed.
  `compare_rn`'s `CROSS_CORPORA`, `_find_tsv` and `_pct` are the same as the removed copies. The fixture unit agrees
  with `_row_beat` (1 + whole-note fraction). F-7.11-10, F-7.17-3, F-7.18-3, F-7.S-51 (in part), H-7.12-4 (in part)
  and H-7.9-22 held, each with where.
- **X3** (4 commits): H-7.7-36, H-7.7-21 and H-7.8-11 fixed. H-7.10-41 held (a8 half on an N place; mode-probe half
  done). a8 byte-identical on each (`A/X3-*_run.txt`). Every stem `classify_key_disagreement` stamps as OK has
  When in Rome regions (its `_collect_one` returns `NO_WIR` otherwise), so the fingerprint reads no missing file.
- **L** (4 commits): H-7.14-19, H-7.14-25, H-7.14-26, H-7.8-18 and H-7.12-15 fixed. Routing goes ahead only after
  byte-identity was established (352/352 for `run_validation`; 240/240 for `check_parity`'s three modes;
  `figures/L-2.md`, `L-3.md`). The timeout default of 120 is unchanged for the other callers. The `check_parity` launch
  no longer runs with its working folder at the repository root. This matters only for a relative score path, which
  the tool already checks against Python's own working folder, so the new behavior is the consistent one.
