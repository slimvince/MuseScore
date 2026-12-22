# Run 6 of the fix plan: reviewer V2's review (K4, K6 and K7 commits; every held patch)

Read: the instruction's banner, §1, act 4 steps 5 to 7, act 5 and the briefs of K4, K6 and K7; block (A)'s bullet
"A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS CHECKS"; the worklist rows' texts (adjudication tables and pass-2 hit
tables); each commit's diff (`git show`); each piece's `prediction.md`, `lines.csv` and before/after test outputs;
`records/cc/reports/run6/figures/` (K4-4, K4-7, K6-1, K6-1_landing_vs_head_before); `records/cc/reports/run6/held/`
(every `.md`, `.patch`, a8 folder and checks folder); `records/cc/reports/run6/worklist_verdicts.csv`.

Checks run by me (scripts and outputs in this folder; nothing written in `C:\s\MS`):
- `cmp_a8.py`: every held a8 folder against `G0/a8_start` (CRLF→LF), file by file and `summary.json` key by key
  (`cmp_a8.txt`).
- `cmp_verdicts.py`: each piece's `lines.csv` against `worklist_verdicts.csv`.
- `phr_labels.py`: the distinct `phraseend` labels over the 16 dev beds' TSVs (for K4-7).
- K4-5's and K4-7's new tests run against `git show <parent>:<file>` copies (`k45/`, `k47/`; outputs
  `k45_before.txt`, `k47_before.txt`).

---

## First-kind points

### 1. K7's `lines.csv` says "fixed" for the seven rows of the held patch K7-5 (a wrong verdict; not a commit point)

- **Where:** `<S>\K7\lines.csv`, copied as `records/cc/reports/run6/K7_lines.csv`: H-7.14-15, H-7.14-18, H-7.14-21,
  H-7.14-23, H-7.14-24, H-7.17-12, H-7.17-13 read `fixed` with note "K7-5: ...".
- **Evidence:** K7-5 is held (`held/K7-5.md`: the import cycle with the committed K3-2 `5d4b8b9c29`; the patch
  restored). None of the seven fixes is on master. `worklist_verdicts.csv` already reads `held, K7-5 (held)` for all
  seven (lines 221, 222, 225, 227, 228, 249, 250), so the session's own table is right.
- **What follows:** no revert (no commit holds these rows). The evidence copy `K7_lines.csv` carries a verdict that
  is false at HEAD. Either correct those seven rows to `held` (citing K7-5.md) in the copy, or say in the report (§5)
  that `worklist_verdicts.csv` supersedes `K7_lines.csv` for them.

### 2. H-7.16-6 is left `waits` on K1's F-7.11-8, which K1-1 fixed in this same run (a verdict false at HEAD; not a commit point)

- **Where:** `K7_lines.csv` and `worklist_verdicts.csv` line 247: H-7.16-6 `waits`, "On K1's F-7.11-8 (dcml_parser's
  mn_onset unit): the fixture follows the unit the parser settles on."
- **Evidence:** `worklist_verdicts.csv` line 69: F-7.11-8 `fixed, 4a127a93eb`. That commit (K1-1) settles the unit:
  `_row_beat` is "1 + the row's `mn_onset`, a fraction of a WHOLE note (not quarter beats; F-7.11-8)", and the
  docstrings say so (`git show 4a127a93eb -- tools/dcml_parser.py`). The hit's text: the fixture in
  `tools/tests/test_dcml_parser_figbass_pedal.py` writes `mn_onset` in quarter notes. So the fixture now disagrees
  with the parser's settled unit as well as with the DLC tables. K7 worked from the landing and could not see K1-1;
  the session carried the verdict over unchanged.
- **What follows:** no revert. The row no longer waits on anything; it is open and lies in a file K7's heading names
  (the test files its rows name). It should read open (the wait met by `4a127a93eb`), to be done in a later run: the
  fixture's `mn_onset` written as a whole-note fraction.

**Nothing else of the first kind was found.** None of the 17 commits moves an a8 figure, an analysis output, a
committed record, a golden or an expected value pinned in an existing test. Each moved side figure was declared and
measured before and after, except K4-6's printed label (other points, K4-6). Every new behavior test fails on the
code before its fix. Every held patch's class, figures and intervals are read correctly from its checks files, and
every stated cause is right. The other points below hold the defects of record and the inconsistencies.

---

## Other points, per commit

### K4-1 `c6fcd61437` (stage5_fit_driver; H-7.15-3, -6, -8, destructive default)

- Diff matches its rows. The refusal comes before any work for `split`, `fit`, `audit` and `screen`, and covers only
  tracked outputs (`git ls-files --error-unmatch`). The determinism check compares `stable_row(row)`, not the ledger
  line, so replacing the constant `"unstamped"` with the UTC time breaks nothing (`ledger_append` / mode
  `determinism`).
- Tests fail before for real behavior (the old code reached `unlink` / `evaluate`; the rule list differs from
  `ruleNameTable()`) (`K4-1_test_before.txt`).
- Side effect, not a figure: `stage5_2_2b_evidence.py:46` reads `POST_SCORING_RULES`. Its default list drops from 13
  names to 9. The four removed names made the loader throw, so the old list could not run to its end.
- Cross-piece inconsistency: `_gne()` imports `gen_note_events` lazily for the tree-clean stamp.
  `gen_note_events` imports `gen_label_tables`, which calls `sys.stdout.reconfigure` at import. So the first
  `run_stamp()` under a `contextlib.redirect_stdout(StringIO)` raises AttributeError. K7 held H-7.14-22 for exactly
  this hazard ("a lazy import breaks under a redirected stdout"). K4 accepted it, through `run_stamp()`, in
  `stage5_fit_driver`, `calibration_fit`, `conformal_check` and `measure_fanout`. It is not a defect on today's
  command lines, where stdout is a real stream. But the two pieces ruled differently on one question. The light
  shared home both pieces name (outside the run's files) would settle it.

### K4-2 `59ffe0252e` (c1_reliability, calibration_fit, conformal_check)

- Diff matches its rows. Equivalence on the current substrate checked by reading:
  - `cells_with_region_conf` ignores its `conf_by_start` argument, so passing `None` from `iter_fs_pieces` changes
    nothing.
  - The old `splits.get(stem) is None` skip is the new `stem not in stems` filter.
  - The load and skip order is the same.
- The figure-neutral claim for the maps and c1's tables rests on K4's own run, and the lines.csv says so.
- H-7.7-16 `fixed` is slightly generous. The other-arm half is fixed (`expect_arm=ARM_JOINT`). The hit's second half
  is not: an ARM-UNKNOWN corpus only warns, because `characterise_bir_false.ARM_UNKNOWN_IS_FATAL = False` (K3's
  file, a declared migration state). Name that half as still open.
- 10 of the 12 new tests fail before only for a missing name: AttributeError on `DumpError`, `iter_l3_pieces`,
  `isotonic_map_fn` and `ProvenanceError`, and a TypeError on `fit_row(provenance=)` (`K4-2_test_before.txt`).
  They meet the rule ("it must fail"), but they do not show the old behavior wrong. An example is the 0.0 fill of
  `test_absent_composite_is_an_error_not_a_zero`.

### K4-3 `265ac75ee1` (theta_fit; H-7.11-4, H-7.18-5, H-7.6-35, H-7.18-13, -28, -31, -32, -33)

- Diff matches its rows. Unifying the loader changes the F-A population by rule. F-A now also needs a non-empty
  analysis and a successful `align_dcml_regions`. K4's run reports the same 316 pieces (253 fit, 63 held out) and an
  identical report.
- All 4 new tests fail before by API absence only: `load_pieces` missing, and `fit_fb` taking 2 arguments
  (`K4-3_test_before.txt`).

### K4-4 `ea523c90f3` (F-7.6-5, direction)

- Verified: `direction = Σw(mean_conf − emp)/tot_w`, labeled zero → neither. `figures/K4-4.md` shows every one of the
  14 table values and 8 map values negated exactly, and labels unchanged. The committed holders of the old sign are
  listed: the four `tools/calibration_maps/*.json` (`signed_gap_pre`) and `cc_c1_reliability_report.md`.
  `git grep signed_gap` at HEAD finds no code reader left.
- Minor: the generated table inside `figures/K4-4.md` says "before = the landing's code". The file's own header says
  the before is at `265ac75ee1`. The header is right; the wording comes from `direction_check.py`.

### K4-5 `dd9b001761` (F-7.18-11, H-7.18-20)

- `dominates_current(bb, cs)` is exact over C ∈ [0, 1] (both bars are linear in C). The cascade path is enumerated in
  the docstring (#17 (e)). I reran the new test against the parent's `theta_fit.py`: 1 error and 2 real failures
  ("1.25 not greater than or equal to 2.0"; "(1.25, 0.0) != (1.25, 0.75)") (`k45_before.txt`).

### K4-6 `01814ab7cc` (measure_fanout; H-7.12-2, -3, -5, -6): the declared figure-neutrality

- **The question put to me.** K4 declared K4-6 figure-neutral, although it changes which share the console calls
  the cap's. The printed "truncation" share was `frac_gt_2` and is now `frac_gt_cap` (= `frac_gt_3`).
- **My finding: no computed value moves, and no record moves.**
  - Every share computed before is still computed and written (`frac_gt_2`, `frac_gt_3`, `frac_gt_5`,
    `frac_gt_10` unchanged; `cap`, `frac_gt_cap`, `count_gt_cap` added).
  - The number under the word "truncation" changes, for the committed run's data from about 98 % to about 79.5 %.
    But the committed record already states the cap's bite as the >3 share:
    `records/cc/reports/cc_engage_fanout_measure_report.md` lines 23 to 24 ("The cap-of-3 bites on ~80 % of slices:
    `>3` ... 79.5 % / 75.4 % / 79.3 %"), and its data file `cc_engage_fanout_measure_data.json` holds `frac_gt_3`
    0.7954 / 0.7535 / 0.7934.
  - So the tool now agrees with its record, and nothing has to be re-measured. The declaration holds on values; the
    commit message names the label change.
- **What does differ from the committed data JSON:** keys only. The tool no longer writes `git_hash` and
  `corpus_git_hash`, and it writes new stamps. The commit names no committed record for this, and the report's list
  of committed records the code no longer reproduces should include `cc_engage_fanout_measure_data.json`, for its
  keys.
- The tests fail before by API absence (`K4-6_test_before.txt`). The cap test reads the C++ literal and can fail on
  a real drift.

### K4-7 `dba5c82ecd` (H-7.6-53, phrase ends only)

- The target set `{"}", "}{", "\\\\"}` matches the labels the dev beds actually write. Over the 16 beds' TSVs the
  distinct `phraseend` values are `}` 5,568, `{` 5,491, `}{` 1,765 and `\\` (two backslashes) 1,278
  (`phr_labels.py`). So the constant is right and `{` alone is dropped.
- I reran the new test against the parent's `c1_reliability.py`: `[1.0, 1.0, 1.0, 1.0] != [0.0, 1.0, 1.0, 1.0]`,
  a real failure (`k47_before.txt`).
- **The side-figure list:** K4 declared c1's L1.5 table moving, direction "can only fall", and "not measurable now".
  The session measured it (`figures/K4-7.md`): overall correct 0.1420 → 0.0994, ECE 0.1394 → 0.1026, direction
  −0.1209 → −0.0783. The direction holds as predicted. The "not measurable" claim was true only of K4's worktree,
  which held no dev-bed dumps; the main tree has them. The lines.csv note for H-7.6-53 ("not measurable now: no
  dev-bed fullspine dumps exist") is false of the repository. Correct it in the evidence copy, or point to
  `figures/K4-7.md`. The verdict `fixed` is right.

### K4 held rows: one questionable reason

- **H-7.15-5** (the PARAMS registry's ~60 literal copies of production values) is held, "a by-reference fix needs
  the production values from the C++ registration". Yet K4 itself pinned other C++ copies by a test that parses the
  C++ source: H-7.15-6 against `ruleNameTable()`, and H-7.12-3 against `harmonicfunctionlayer.cpp`. That is also
  the repository's established pattern (`test_cross_language_constants.py`, `producer_key_modes.py`). The same
  remedy, held equal by a check rather than by reference, was open here within K4's files plus a new test.
- Not wrong enough to call the hold false: the remedy is larger (about 60 sites in six C++ files). But the stated
  reason does not exclude it. Carry the row with that remedy named.

### K6-1 `852ce41ef7` (key_change_matcher; F-7.S-50, F-7.S-51, F-7.6-6 all held, partly fixed)

- The matcher is right by construction. Each candidate's weight is `p_unit + h_unit·hit − d_unit·d + 2^(k−1−rank)`,
  with `p_unit = h_unit(m+1)`, `h_unit = d_unit(m·max_d+2)`, `d_unit = 2^k`. Each criterion outweighs the sum of
  every later one, and the rank terms are distinct powers of two (unique optimum). The exhaustive test (400 seeded
  cases) checks it against the lexicographic definition.
- The precision and recall from hits equal the old ones wherever no keys are given (hits = matched).
- Side figures: declared and measured (`figures/K6-1.md`). Boundary hits went 3155 → 3166 (within the predicted
  0 to 1 %), and key-area hits 4 → 2 with 2 right place, wrong key. c1 is byte-identical.
- The figures file explains every difference from K6's landing-time numbers (K1-2's key chains). K6's lines.csv note
  for F-7.S-50 still says "key-area hits 4 -> 3, one right place, wrong key" (landing data). HEAD gives 4 → 2 and 2.
  The committed figures file is right; the note is stale.
- `L6_BOUNDARY_BASELINE` (0.348 / 0.224) was measured with the greedy matcher and is now compared with the new
  matcher's figures. It is descriptive only (`boundary_vs_baseline`, no stop), and the dP of +0.12 pp is inside the
  3 pp band.
- `test_pair_tuple_indexes_the_sorted_unique_truth` passes on the old code. It pins a contract kept across the
  change; it is not a behavior test, which is fine.

### K7-1 `684a26ee21` (gen_fold_assignment refuses without --update-reference)

- Diff matches the settled item, through the one guard (`gen_note_events.refuse_overwrite`).
- K7 ran only 2 of the 4 new tests on the old code (`K7-1_before.txt`). That was right. On the old code
  `test_written_when_the_default_output_is_absent` would have written fake data into
  `tools/joint_estimator/fold_assignment.json`, because the old default `--out` is the real path and `ART_PATH`
  does not exist there. The two not run are preservation tests. The two run fail for real behavior.
- Warning for whoever reruns the suite against old code: do not run this test file at a commit before
  `684a26ee21` in a tree whose `fold_assignment.json` matters.

### K7-2 `847a7641df` (sha256_file_lf calls canonicalize_lf)

- The hashes check out. The offsets file gives `f2284e92…f652` and the leave-out list `dac4f092…a3e7`, with the old
  and the new function (`<S>\K7\K7-2_hash_old.json`, `K7-2_hash_new.json`), and both values appear in
  `records/cc/reports/run5/checks_C/wir_placement_checks.json`.
- Note (#17 (e)): a scratch copy of `wir_placement_check.py` now needs the repository's `tools/` on PYTHONPATH
  (`<S>\K7\wpc_copy_noenv.txt`: ModuleNotFoundError). With that path set, a grader module missing from one side's
  `tools/` could resolve to the main tree's copy instead of failing. The docstring states the PYTHONPATH need but
  not this false-negative path. The tool's replica check (each side reproduces its own a8 summary) would catch a
  cross-resolved grader. It held in every checks file of this run, so no figure here is affected.

### K7-3 `35f0a5ee35` (open_items_split_check --split-baseline refuses)

- Correct. The guard is a declared #6 duplication of `refuse_overwrite`, "the light shared home it needs is outside
  this file". #23 asks a temporary violation of an end-state principle to be declared, bounded and given a
  retirement map. The declaration is in the docstring; no bound or retirement is recorded. This is an open-items
  line for the report, not a defect of the commit.

### K7-4 `02289f5314` (run_validation)

- The pooled headline is unchanged in value. `r["total"]` is `sum(counts.values())` (`run_validation.py:572`), and
  `cmp.agreement_rate` and `cmp.chord_identity_agreement` are the old inline formulas.
- The mode table's diatonic set is read from `producer_key_modes`. Tests fail before for real behavior.

### K7-6 `6762145795` (mode probe)

- Correct. The F-7.12-9 fix corrects the claim, as the brief directs ("corrected in the file that holds the claim");
  the bucketing stays, as D2 (C3) requires. That `reduce_rule_b` returns `(None, None)` where it used to return
  `(None, False)` for a tonic-less `alt` changes no verdict: `otc is None` → keyfail on both
  (`<S>\K7\K7-6_equiv.json`).

### K7-7 `5448e1c550` (EG-2 and OI-125 probes)

- Correct. A default `cc_eg2_probe` run now stops, because the default "legacy" root `tools/corpus` holds the joint
  arm. This is declared in the docstring and the lines.csv.

### K7-8 `c511e5804e` (joint probe, classify_key_disagreement, check_parity)

- Equivalence checked:
  - `run_bach_preset._find_batch_analyze` has the same hint plus the same four candidates, and the result is still
    resolved.
  - `a8.PRESETS` capitalized gives `["Baroque", "Jazz", "Default"]`, the old list in order.
  - `share()` is `cshare(d, failing_mass)`.
- The new count `n_top_decided_by_keyconf` qualifies the proxy H-7.12-14 names. The verdict `fixed` is fair for a
  DT-9 proxy whose reach is now published.

### K7-9 `185444bf4f` (oracle_root_metric), with the test changes the session judged to pin nothing new

- No pinned expected value changed in `tools/tests/test_oracle_root_metric.py`. The charged/floor test now calls
  `orm.is_charged` / `orm.is_floor` with the same assertions. The region fixture drops the unread `root_pc`
  arguments (`OURS` defaults `root_pc=0`), and the assertions read `.key` only.
- In the tool, `is_floor(m21_pc, dcml_pc)` equals the old `scoreable and m21_pc != dcml_pc`, because `scoreable` is
  `m21_pc is not None and dcml_pc is not None` (parent, line 298).

### K7-10 `cdfa9702df` (three existing test files)

- No pinned expected value changed. In `test_metric_primitives_l0l1.py` the fixture's input beat changes from 1.5 to
  2.0 (tick 480 at 480 ticks per beat), and the asserted 1920 and 1440 are unchanged. `test_cross_language_constants.py`
  changes only its docstring. `test_snapshot_sources.py` gains one new test and keeps the pinned count of 11.
- The new kCorpus test is a guard that passes at the landing. As a test of agreement it needs no failing before.

---

## Held patches

### K7-5 (STOP, not figure-moving)

- **Cause stated right.** `characterise_bir_false.py:46` (at HEAD, from K3-2) imports `MANIFEST_NAME` and `ARM_*`
  from `run_bach_preset`. K7-5 makes `run_bach_preset` import them from `characterise_bir_false`, which is a cycle
  (`held/K7-5_a8_log.txt`).
- **A second reason the patch could not be taken as is**, which `K7-5.md` does not state. K7-5 sets
  `MANIFEST_SCHEMA = cbf.MANIFEST_SCHEMA_WITH_ARM`. K3-2's committed comment (`characterise_bir_false.py`, after line
  49) says that constant is "the FIRST manifest schema that carries `inference_arm` ... It is NOT
  run_bach_preset.MANIFEST_SCHEMA ... and must not follow it". Tying the writer's schema to the historical constant
  contradicts the derivation K3 recorded. A rework should keep `MANIFEST_SCHEMA` the writer's own.
- At HEAD, `run_bach_preset.py:39` still says "Kept in sync with characterise_bir_false.MANIFEST_NAME". That is stale
  since K3-2 (K3 named it); it is a wording line for a later run.
- **Its test changes to `tools/tests/test_metric_scripts.py`:** a docstring, `import re`, a comment, and one new test
  `test_python_list_equals_the_names_the_cpp_accepts`. No pinned value changed: confirmed by reading the patch. The
  new test passes before (`<S>\K7\K7-5_before.txt`) because the lists agree; it is a guard, not a behavior test.

### K8-6, class (ii): right

- A title-line wording change in the three variant-(a) cells files. My comparison confirms exactly 3 of the 16 files
  differ, each on line 1 only (`cmp_a8.txt`). The plain diff gives PASS with (+0 / −0).
- Minor: `K8-6.md` says "Each file has 1,769 lines". It has 1,768 (1,768 LF and splitlines both).

### K1-3, class (i) on the strict reading: the session's class endorsed

- The protocol's "Which changes" reads "a human label lands at another tick". Each newly read `N` / `N6` is a human
  label landing where none landed, and the label before it now ends there: the `bucket partial` change of +2,160
  shows new cell boundaries. The scored duration does not move. K1's class (ii) reading is defensible for the two
  pivot ticks, where only the reading at a place changes, but not for the six new labels.
- **Figures and intervals:** every value in `K1-3.md`'s table equals check 5 of `K1-3_checks/wir_placement_checks.md`
  (baroque; jazz and default identical). My key-by-key comparison of `K1-3_a8/summary.json` with the start a8 gives
  the same deltas.
- **The run lists match `diff_grader_change.txt`** (+2 / −4; class (b) net −1,200 = 720 added − 1,920 removed).
- **The cause is right, including the pivots.** K1-1 (`4a127a93eb`) keeps the LAST numeral at a beat as the label
  and carries the first as `pivot_first` (`dcml_parser.py` HEAD lines 94 to 102, 710 to 750). So `VI6 a: N6` and
  `IV e: N` now grade `N6` / `N` at that tick, as `K1-3.md` says.

### K1-4, class (ii): right

- Roots (and the RN, which now reads the base chord) change at unchanged places; 0 labels moved. Figures equal check
  5 of `K1-4_checks/wir_placement_checks.md`.
- The run set-diff equals `K1-4_checks/diff_plain.txt`: +1 / −2, class (b) −480, PASS. My comparison gives the same
  deltas.

### K2-5, class (ii): right

- What is read at a place changes; no label or run moves. Figures equal check 5: exact +47,040 [+36,000, +58,080],
  partial −47,040 [−58,320, −36,240].
- The compare_rn side figure equals `K2-5_checks/compare_rn_wirbach_diff.md`: rn_agree 74.5 % → 61.2 % by region
  count, 72.5 % → 53.5 % by duration (4,319,760 / 8,078,400 = 53.47 %). a8's own RN column stays 72.5282, because
  exact plus partial is unchanged.
- **Packaging defect.** The patch bundles two separable figure changes: the notation equivalence in `classify_pair`,
  which moves a8's exact/partial split, and the `rn_agree = exact only` definition, which moves compare_rn's own
  figure and not a8. K2's brief asks that figure-moving fixes be their own patches, so the user can take one without
  the other. Splitting it before the decision surface would help.
- The new test file's docstring calls it "patch K2-4"; it is K2-5.

### stacked.md: figures right

- The stacked deltas are the sums of the parts on every `summary.json` key (`cmp_a8.txt`):
  - class (b): −1,200 − 480 = −1,680;
  - runs: +2 / −4 and +1 / −2 give +3 / −6, 3103 → 3100;
  - exact: −960 + 47,040 = +46,080;
  - partial: +2,160 + 240 − 47,040 = −44,640.
- Every table value equals check 5 of `stacked/wir_placement_checks.md`.
- **For the user:** the stacked Roman-numeral agreement change, +0.0178 [+0.0029, +0.0382], is the one moved
  agreement figure, in any held patch or the stack, whose paired interval excludes zero. The surface should say so
  (#24).
- All three presets give identical values in every held a8, as the joint arm's preset independence predicts
  (block (A)).
