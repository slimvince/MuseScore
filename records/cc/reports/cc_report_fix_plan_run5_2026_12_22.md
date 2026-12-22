# Report: run 5 of the fix plan — the outgoing reference snapshotted; M, W, T and L committed; the protocol's checks held; the robust-stop reference re-baselined at the When in Rome alignment repair as ratified at 13:18

> Claude Code (Opus, `claude-opus-5-5`), 2026-12-22, 14:16 to about 14:45. Instruction:
> `records/cc/instructions/cc_instruction_fix_plan_run5_2026_12_22.md` (blob `b4bbc88a76be8337349601c72c52ac5e47d9f220`).
> Phase 5 of 5 (the fix plan); group 1 of 5 (measurement: the alignment repair); run 5; paste 1 of 1.
> **Every piece committed, nothing held, nothing reverted.** The snapshot, M, W, T, L and the re-baseline landed in
> the instruction's order, each pushed with `HEAD` = `origin/master`. Each of the six a8 outputs the run compared with
> run 4's (or with T's state, for L) was byte-identical, after CRLF→LF. Every judged check of the protocol held on P → W
> with T. The table equals run 4's `checks_R3`, and the root test lists only bwv364 (32 of 38). The new reference reads
> **root 86.5909 %, RN 72.5282 %, key home 56.4364 %, key local 82.5743 %, class-(b) duration 1,009,320, scored
> 8,078,400, 316 covered** on every preset, and `robust_stop_diff.py` against it, without the flag, gives `OVERALL:
> PASS`, +0/−0. No golden refreshed; no fitted table, weight, calibration map or fold assignment regenerated; no
> open-items status, `STATUS.md` entry or decisions entry written. Every figure below is quoted from the file that
> produced it (#17f); the files are in `records/cc/reports/run5/`.

## 1. First checks and the start state

| Check | Result |
|---|---|
| 0 | `date -Iseconds` 2026-12-22T14:16:49+01:00, exit 0; `python --version` Python 3.14.3, exit 0 |
| 1 | the banner records the fresh reader's check; the only `PENDING` in the file is check 1's own text (line 125); `## 4. The pieces' briefs` is line 306 |
| 2 | `HEAD` = `origin/master` = `e812a20dc0a2b851e71e234b57dd1c2340a818f8`, subject `report: run 4 of the fix plan` — **the start commit** |
| 3 | `size_cap_check.py` exit 0 (`SIZE CAPS: PASS`); `upstream_push_disabled_check.py` exit 0 (`DISABLED: …`) |
| 4 | `git hash-object -w` on the instruction: `b4bbc88a76be8337349601c72c52ac5e47d9f220` |
| 5 | the three blobs of the table equal on disk, each by its own `git hash-object` call (`cceaed74…`, `f018bd11…`, `142a21f0…`) |
| 6 | `git ls-files -m`: exactly `records/cowork/progress.md`, `records/cowork/rulings/cowork_rulings_log.md` and `tools/audit/claude_md_finer_archive.json`; untracked under the named roots: the instruction, the surface, and the two run-1 strays. `register_lint.py` exit 0 (`407 row IDs`, PASS); `index_status_lint.py --check` exit 0; `open_items_split_check.py` exit 0, last line `OVERALL PASS …`, `register_check.json` `aa291c1b…` before and after; `gen_nongating_apparatus_rows.py --check` exit 0 |
| 7 | the suite green — the start lines below |
| 8 | 17,644 `.ours.json` and 352 scores hashed: **equal to run 4's** `ours_hashes_start.json` and `scores_start.json` (key for key); a8 exit 0; `robust_stop_diff.py` exit 0, `OVERALL: PASS …` (`run5/diff_start.txt`); **every file of `run4_wir/a8_P/` (10) byte-identical to `G0/a8_start`'s** |

**The start lines** (each equal to the instruction's expectation): `tools/tests` `Ran 198 tests`, `OK`;
`test_dcml_parser.py` `Ran 4 tests`, `OK`; the writers test 16 `PASS` lines, `batch_analyze reference writers: PASS`,
exit 0.

**Byte-identity** throughout this report means equal after replacing CRLF with LF on both sides (rule 3).

## 2. The commits

| Act / piece | Commit | Subject |
|---|---|---|
| start | `e812a20dc0a2b851e71e234b57dd1c2340a818f8` | report: run 4 of the fix plan |
| act 1, the landing | `38ffc3b57799fa996ba97183bae2bbb2de1a96aa` | record: the re-baseline ruling (2026-12-22 13:18), the run 4 surface, and run 5's instruction |
| act 4.1, the snapshot | `edf394d79713c31899c2aa990a97627bc1fdd240` | reference (run 5): snapshot of the outgoing robust-stop reference before the When in Rome alignment re-baseline |
| act 4.2, M | `2e3337550d4a19add6eaefb9047cccbaa64632d4` | tools (run 5, M): the re-stamp records the offsets file and the leave-out list by line-ending-independent hashes, and the scores and music21 version graded |
| act 4.3, W | `b47dee4afd1217f4347d3c332809168282ea5856` | tools (run 5, W): the When in Rome alignment repair (OI-390): labels placed from the score's bar starts, six written-out repeats unfolded, ten chorales left out (OI-405) |
| act 4.4, T | `02c03eda2151e6ddc5a9b113fdd5b9dfd5f8e854` | tools (run 5, T): bwv226.2 is the 13th transposed edition (OI-142 offsets), with its figures on the new placement |
| act 4.6, L | `9a45483365357dd7b9877b127b12b387438103aa` | tools (run 5, L): the layer 3 key report says when it skips a chorale; tests reach the side reports' corrected calls; gen_fold_assignment counts a left-out chorale as left out |
| act 4.7, the re-baseline | `80662992f9c34d61c757990c9c72f14d43dfcd09` | reference (run 5): re-baseline at the When in Rome alignment repair (OI-390), ratified 2026-12-22 13:18 |
| this report | the next commit | report: run 5 of the fix plan |

The landing staged exactly the table's three paths and the instruction (`git diff --cached --stat`: 4 files, 640
insertions, 3 deletions). Every commit was staged path by path, pushed at once, and `git rev-parse HEAD` equalled
`git rev-parse origin/master` after each. **W's parent (P) is M's commit.** Before and after every step, the sorted
listing of `tools/corpus/` and `tools/reports/` (50,372 files, sizes and modification times, `os.walk`) was equal.
`changed_paths.py`, against the stray baseline taken after the snapshot commit, named for each piece only the files of
its patch, with no `U`.

## 3. The pieces

Each piece wrote its prediction before changing anything (rule 6); each is quoted below and is whole in `run5/`.

### Snapshot (act 4 step 1): **committed** (`edf394d797`)

All 14 files directly in `tools/robust_stop/` were copied by `shutil` into
`tools/robust_stop/snapshot_2026-12-22_pre_oi390_wir_alignment/`, and `SNAPSHOT_NOTE.md` was written with §5's text.
Each copy has the same sha256 as its source, and its `git hash-object` equals `git rev-parse HEAD:tools/robust_stop/<name>` (14 of 14). The folder
holds exactly the copies and the note (15 files). Suite `Ran 198 … OK`, `Ran 4 … OK`.

### M — the re-stamp's line-ending-independent hashes: **committed** (`2e3337550d`)

- **The patch (2 files):** `tools/robust_stop_restamp.py` (+73 −8), new `tools/tests/test_robust_stop_restamp_hashes.py`
  (7 tests). It reuses `canonicalize_lf` from `tools/joint_estimator/gen_embedded_tables.py` (OI-195) for the CRLF→LF
  step.
- **Its prediction, as written before** (excerpt): "`generated_by.offsets_file_sha256` is derived on every run … At the
  landing … the derived value equals the carried value `f1bc3e37…` **if** that value was taken over the LF (git-stored)
  content. I put this at about 60 % … If it differs, the working-tree file being CRLF … is the expected cause" …
  "`generated_by.self_validation` … `326x3` on the start-state a8 output, `316x3` after W" … "`--dry-run` on
  `G0/a8_start` prints the `presets` JSON byte-identical to the pre-change script's dry-run output".
- **Against the prediction:** the less likely branch held. The carried `f1bc3e37…` was the sha256 of the CRLF working
  bytes, and the LF hash of the same content is `ff4db551…` (= the git blob's content). Everything else held:
  `316x3` after W, no new coverage key at the start state.
- **Proof (main tree):** apply `--3way` exit 0, exactly the 2 files; M's tests `Ran 7 tests … OK`; `tools/tests`
  `Ran 205 tests … OK` (198 + 7); `test_dcml_parser.py` `Ran 4 … OK`; the dry-run of act 4 step 2 exit 0, and its
  printed presets **equal `manifest.json`'s `presets`, field for field** (`fields equal`), and byte-identical to M's
  dry-run before the change (`run5/M_dry.txt`). M's mutation (raw-byte hashing) failed 4 of its 7 tests in its
  worktree.
- **M's notes:** the music21 version recorded is `9.9.1`; `leave_out_list*` is dropped, not carried, if the file is
  absent; the script runs from `C:\s\MS` (relative paths), as before; M flagged that W might duplicate the CRLF→LF
  step (§5, the #6 finding).

### W — the alignment repair with the Part B fixes: **committed** (`b47dee4afd`)

- **The patch (47 files):** run 4's `W.patch` (45 files) plus two new test files,
  `tools/tests/test_wir_placement_check_verdict.py` (4 tests) and `tools/tests/test_wir_placement_check_input_hashes.py`
  (3 tests). Its changes beyond `W.patch` are all in `tools/wir_placement_check.py`. Check 3's verdict moved into
  `decide_check3`, still `h3 = not outside`. The summary line now reads "judged on music21's whole-file placement alone;
  the root test only lists the chorales under 85 %, it does not judge". The offsets file and the leave-out list are
  recorded as `{path, sha256, sha256_of}`, hashed over CRLF→LF bytes (`sha256_file_lf`).
- **Its prediction, as written before** (excerpt): "**a8 path unchanged:** the sections of my patch for
  `tools/a8_rebaseline_measure.py`, `tools/dcml_parser.py`, `tools/compare_analyses.py` and `tools/robust_stop_diff.py`
  are byte-identical to `W.patch`'s. So every a8 figure equals run 4's `a8_W/` … no figure moves" … "every judged
  check's verdict and every figure of its table are unchanged against run 4's `checks_R3`" … "the new files add about
  4–6 tests".
- **Against the prediction:** every figure held. The tests are 7, not 4–6. W also left check 3's section heading as it
  was, which it had predicted it would change (the brief names only the summary line).
- **The fresh "before" (protocol check 5):** `wt-P` made at M's commit; a8 at P into `S_P/a8`, **10 of 10 identical to
  `run4_wir/a8_P/`**; `.ours.json` hashes equal `G0`'s.
- **Proof (main tree):** apply `--3way --check` exit 0, apply exit 0, no conflict, no `U`. The apply gave the same
  whitespace warnings as run 4 ("15 lines add whitespace errors"). Exactly the 47 files. W's tests (`test_wir_placement*.py`)
  `Ran 36 tests … OK`; `tools/tests` `Ran 241 tests … OK` (205 + 36); `test_dcml_parser.py` `Ran 4 … OK`. a8 exit 0;
  **every file of `run4_wir/a8_W/` (10) byte-identical to `S_W/a8`'s**; `.ours.json` hashes equal `G0`'s.
  `robust_stop_diff.py --grader-change` exit 1, `OVERALL: FAIL (grader-change mode: …)`, failing only on `WiR
  COVERAGE: reference=326 candidate=316 -> COVERAGE SHRUNK` and printing `!! WiR SOURCE DRIFT` on each preset (both
  accepted at 13:18); runs 4547 → 3178 (+429 / −1798), class-(b) 1,817,280 → 1,049,640 "NOT JUDGED", scored
  8,300,640 → 8,078,400 (`run5/S_W_diff.txt`).
- **The new tests are real checks** (W's mutation runs, `run5/W_mutation.txt`):

  | Change | Result |
  |---|---|
  | verdict made to depend on the root test inside `decide_check3` | 2 tests fail |
  | the same change inside `main` | 1 test fails |
  | raw-byte hashes | 3 tests fail |
  | the old summary wording | 1 test fails |
  | run 4's script | all 7 error |

  Reviewer 1 reproduced the first two.
- **W's notes:** its worktree errors on `test_metric_scripts…test_main_validates_manifest_then_runs` (a fixture checked
  out with CRLF) and on `test_dcml_parser.py` (no ignored data); both pass in the main tree.

### T — bwv226.2 as the 13th transposed edition: **committed** (`02c03eda21`)

- **The patch (6 files, made on W):** the offsets file (+43 −2), `tools/dcml_parser.py` (3 comment/docstring lines),
  `tools/robust_stop/README.md` (line 42), `tools/robust_stop/manifest.json` (`generated_by.offsets_file_sha256` only),
  `tools/tests/test_wir_transposed_pc.py` (line 6), and run 3's new `tools/tests/test_wir_transposition_bwv226_2.py`.
  The new field `verification_on_new_placement_2026_12_22` holds, for `Baroque`, `Jazz` and `Default`, `modal_offset`
  3, `coverage_frac` 0.923 and `n_aligned_regions` 78. Its `source` names `run4_wir/T_coverage.json`, and it sits
  beside the unchanged `verification_by_preset` (0.792 on 77). The `independent_reverification` text gains "13
  verified in all."; the 2026-07 sentence stays.
- **Its prediction, as written before** (excerpt): "**Effect on grading: none.** `dcml_parser._load_transposition_offsets`
  reads only `offsets[stem]["offset"]` … a8 at T's state equals run 4's `a8_WT/`" … "`f1bc3e37…` → the sha256 of the
  new offsets file with CRLF→LF … Not equal to run 4's `9056ea…`" … "six files, nothing else".
- **Against the prediction:** every point held.
- **Proof (main tree):** apply exit 0, no conflict, exactly the 6 files. T's test `Ran 3 … OK`; W's tests `Ran 36 …
  OK`; `test_wir_transposed_pc.py` `Ran 10 … OK`; `tools/tests` `Ran 244 … OK` (241 + 3); `test_dcml_parser.py` `Ran 4
  … OK`. a8 exit 0; **every file of `run4_wir/a8_WT/` (10) byte-identical to `S_WT/a8`'s**; `.ours.json` hashes equal
  `G0`'s. The diff with `--grader-change` exit 1, with the same expected ending as W's: runs 4547 → 3103 (+427 / −1871),
  class-(b) 1,817,280 → 1,009,320, key home 56.4364 %, local 82.5743 % (`run5/S_WT_diff.txt`). The manifest's new
  hash is `f2284e92de994749bf78054e1dabc19b6f957ad0f438df18430a68f723f2f652`, the LF sha256 of the committed offsets
  file (T's `lf_sha256.py` in the main tree). `robust_stop_diff.py` without the flag on `run4_wir/a8_P/` against T's
  manifest exits 0 with `OVERALL: PASS`.
- **T's notes:** between T and the re-baseline the manifest held an LF hash without a note on how it was taken (M's
  re-stamp then added `hash_note`). "12 transposed" still stands in `tools/c1_reliability.py:172` and
  `tools/oracle_root_metric.py:185`, both describing the old raw-parse behavior, and in the historical README lines 13
  and 58; all are outside the brief (#12).

### The commit's checks (act 4 step 5): **every judged check held**

- **The dumps:** at P (`--tools-dir <scratchpad>/wt-P/tools`): `326 stems, 18418 labels (baroque); the three presets
  give the same ticks: yes`, exit 0. At W with T: `316 stems, 17988 labels (baroque); … yes`, with 10 left out (bwv140.7,
  bwv190.7, bwv244.40, bwv245.40, bwv279, bwv324, bwv348, bwv374, bwv48.3, bwv62.6) and 6 unfolded (bwv110.7,
  bwv112.5, bwv20.7, bwv227.1, bwv277, bwv366), exit 0.
- **The check script** (`--role placement`, before P, after W with T, `--run2-ticks-after
  records/cc/reports/run2_g3/ticks_after.json`), exit 0. Its summary, verbatim:
  - check 1 (our analysis did not change): **held**
  - check 2 (every moved label accounted for): **held**
  - check 3 (judged on music21's whole-file placement alone; the root test only lists the chorales under 85 %, it does not judge): **held**
  - check 4 (every moved run explained): **held**
  - check replica: **held**
  - every judged check held: **yes**
- **Against run 4's `checks_R3`** (`run5/checks_C_vs_run4_R3.txt`): `table` **EQUAL** on baroque, jazz and default (43
  rows each, exact as stored); `figures_moving` and `left_out_durations` EQUAL; `check3.outside_expected` `[]` on both;
  `held` identical. The root test's `under_threshold` is **`["bwv364"]`**, at **32 / 38** (84.2 %). Check 1 shows 17,644
  files, none differing; check 2 shows 1,955 moved labels, no problem; the music21 version is 9.9.1.
- **What differs from `checks_R3`, as W predicted:** the recorded fingerprints of the offsets file and the leave-out
  list are now LF hashes. The leave-out list is `dac4f092…` on both sides, where run 4 had the CRLF `d7f75057…`.

### L — the side tools: **committed** (`9a45483365`)

- **The patch (4 files, made on W):** `tools/cc_layer3_keymode_baseline.py` (+20 −5),
  `tools/joint_estimator/gen_fold_assignment.py` (+22 −5), new `tools/tests/test_layer3_layer4_wir_calls.py` (9 tests),
  new `tools/tests/test_gen_fold_assignment_left_out.py` (3 tests). `fold_assignment.json` not regenerated.
- **Its prediction, as written before** (excerpt): "**stdout: byte-identical** … apart from the `[wrote] <path>` line …
  the JSON files are identical. **stderr: after = before + exactly one line**, the end-of-run count, reading **0** …
  **No per-stem skip line**" … "covered **316**, left out **10**, sum 326 → no STOP" … "the W-state count + 9 new
  tests".
- **Against the prediction:** every output figure held. The tests are 12, not 9: the calls file has a fixture check and
  untransposed controls besides the call tests.
- **Proof (main tree):** the before run of the layer 3 report (`python tools/cc_layer3_keymode_baseline.py --json …`) at
  T's commit, exit 0. L applied with `--3way`, exit 0, no conflict, exactly the 4 files. L's tests `Ran 12 tests … OK`;
  `tools/tests` `Ran 256 … OK` (244 + 12); `test_dcml_parser.py` `Ran 4 … OK`. The after run exited 0, and L's compare
  script read (`run5/L_layer3_before_after.txt`): "stdout identical (apart from the [wrote] path): True / json identical:
  True / … stderr lines added by the after run (1): cc_layer3_keymode_baseline: chorales skipped because load_analysis or
  load_wir_regions raised: 0 … / per-chorale skip lines in the after run: 0". a8 at L: **16 of 16 files byte-identical
  to `S_WT/a8`'s**.
- **The new tests are real checks** (L's worktree, `L/mutant_*.txt`, not copied):

  | Change | Result |
  |---|---|
  | layer 3 `load_wir_regions` call put back to `parse_rntxt_file(wir_path)` | fails (concurrence 0) |
  | layer 3 music21 call put back to the pre-D form | errors (`TypeError`) |
  | layer 3 music21 call reading the file untransposed | fails |
  | layer 4 call put back to the pre-D form | errors (`TypeError`) |
  | layer 4 call reading the file untransposed | fails (root match 0) |
  | the report or `gen_fold_assignment` at its W state | the item tests fail |

  Reviewer 2 reproduced the call reversions.
- **L's notes:** the skip count gives distinct chorales and the number of skips; on the real corpus, `enumerate_coverage`
  stops at W (`covered 316 != expected 326`, the ten counted as parse failures) and does not stop with L (316 covered,
  10 left out, 0 parse failures); `gen_fold_assignment.py`'s docstring "326 stems -> 324 files" is left as the
  fit-time record.

## 4. The re-baseline (act 4 step 7): **committed** (`80662992f9`)

- **The re-stamp**, with act 4 step 7's arguments and §5's texts, `--candidate <scratchpad>/S_WT/a8`, `--head
  9a45483365`, exit 0:
  `baroque root 86.5909 rn 72.5282 key(home) 56.4364 key(local) 82.5743 class-(b) dur 1009320 runs 3103`; jazz and
  default the same.
- **Proof:** `robust_stop_diff.py --candidate <scratchpad>/S_WT/a8` (no flag) **exit 0, `OVERALL: PASS (hard stop =
  class-(b) duration non-increase + WiR coverage non-shrink, all presets)`**, runs `reference=3103 candidate=3103 (+0 /
  -0)`, `WiR COVERAGE: reference=316 candidate=316 -> OK`, class-(b) `delta=+0 -> PASS` on every preset
  (`run5/RB_diff.txt`). The manifest, checked by script (`run5/RB_proof.txt`, `PROOF FIGURES: hold`):
  `reproduce_status` root 86.5909, rn 72.5282, key_home 56.4364, key_local 82.5743 on every preset; every preset's
  `class_b_root_disagree_dur` 1,009,320, `scored_dur` 8,078,400, `coverage.wir_covered` 316. The re-stamp also
  recorded:
  - per preset: `unscored_dur` 40,320; `variant_b_root_fail_runs` 3103; `coverage.wir_left_out` 10 (with the ten stems);
    `coverage.wir_score_sha256` `4fb8782b88f5…`;
  - in `generated_by`: `offsets_file_sha256` `f2284e92…`, the value T recorded, derived again; `leave_out_list_sha256`
    `dac4f092…`; `hash_note`; `music21_version` 9.9.1; `self_validation` "(316x3)";
  - `reproduce_status.superseded_oi178_adoption`: the outgoing columns 77.0341 / 64.1184 / 56.1427 / 78.4161,
    class-(b) 1,817,280, runs 4547.
- **The refreshed key/quality split** (00:22 Part B), `summary.json`'s `agg.bucket_dur`, identical on every preset:

  | bucket | outgoing (OI-178, 326 pieces) | new (316 pieces) |
  |---|---|---|
  | exact | 3,845,400 | **4,272,720** |
  | partial | 1,476,840 | **1,586,400** |
  | key_disagree | 979,680 | **1,045,320** |
  | quality_disagree | 92,400 | **90,720** |
  | root_err | 1,906,320 | **1,083,240** |
  | sum (= scored duration) | 8,300,640 | 8,078,400 |

- **The texts:** `tools/robust_stop/README.md` gained the 2026-12-22 paragraph before the 2026-07-12 one, plus one
  Files-table line for the snapshot folder. `docs/rules/gate_and_preset_policy.md` was edited as §5 gives:
  - the new paragraph is in block (A) and as its own paragraph in the A-8 dual-track paragraph;
  - each old paragraph's opening now reads "Superseded 2026-12-22 — the baselines RE-BASELINED AT THE OI-178";
  - "**3103 runs on every preset** since the When in Rome alignment re-baseline 2026-12-22 (4547 under the OI-178
    adoption reference of 2026-07-26)";
  - "on every covered piece (316×3 since 2026-12-22)".

  A script read the manifest and both files: `gate paragraphs found: 2`, `TEXT FIGURES: equal`
  (`run5/RB_text_figures.txt`). The old texts keep their figures.
- Suite after the texts: `tools/tests` `Ran 256 … OK`, `test_dcml_parser.py` `Ran 4 … OK`. Exactly 13 paths staged: the
  nine per-preset files, `summary.json`, `manifest.json`, the README and the gate policy.

## 5. Act 5 — the reviewers

Neither reviewer found a point that changes what a commit decides. No commit was changed because of them. Their
reviews are whole in `run5/review_V1_W_T.md` and `run5/review_V2_S_M_L_RB.md`.

**Reviewer 1 (W and T, against run 4's `W.patch` and run 3's `T.patch`):** W against `W.patch` applied on W's parent: 44
of 47 files identical, including a8, `dcml_parser.py`, `compare_analyses.py` and `robust_stop_diff.py`; the three that
differ are `wir_placement_check.py` and the two new tests. T's test file byte-identical to run 3's; exactly the six
files.
- **W-1** (`wir_placement_check.py:890–914`, `:1206`): the check-3 code moved unchanged into `decide_check3`. The
  verdict tests are real (mutations fail them; run 4's script errors all 7).
- **W-2** (`:1281–1282`): the summary wording is as asked. Minor: the label hard-codes "85 %" rather than reading
  `ROOT_TEST_THRESHOLD`.
- **W-3** (`:543–558`, `:1239–1240`): LF hashes with `sha256_of` beside them; the leave-out list's `dac4f092…` equals
  the re-baseline manifest's.
- **W-4** (`:1504–1506`): a Markdown "Inputs" sentence on the LF hashing goes beyond the brief (JSON only); read by no
  code.
- **W-5** (`:550`, **#6**): `sha256_file_lf` is a second CRLF→LF replacement beside `gen_embedded_tables.py:104`
  `canonicalize_lf`, and beside M's `robust_stop_restamp.py` `sha256_lf`, which already existed at W's parent. It also
  makes untrue M's comment calling `canonicalize_lf` "the one" canonicalization. It changes no hash or figure. The fix
  is out of W's scope and needs a register row (§7, proposed).
- **T-1** (offsets file `:186–202`): 3 / 0.923 / 78 per preset, equal to `T_coverage.json`.
- **T-3** (`manifest.json:15`): `f2284e92…` is the LF hash; the old `f1bc3e…` was a CRLF hash. The re-baseline derives
  the same value, and only the re-stamp reads the field.
- **T-4:** between T and the re-baseline the manifest's `instrument_note` still said the offsets file was unchanged.
  The brief forbade other manifest edits in T, so this is not a T defect, and the re-baseline replaced it.
- **T-5:** T's test fails 3 of 3 at W. No test covers the new field or the manifest hash, and none was asked for.

**Reviewer 2 (the snapshot, M, L, the re-baseline):**
- **Snapshot:** no point. All 14 landing files are there with identical blobs, and the note is §5's text exactly.
- **M:** 6 of 7 tests fail on the old re-stamp; the seventh ("dry-run writes nothing") is meant to pass before too.
  - **M1** (`:84`): it also rewrites the `offsets_file` path field (same value).
  - **M2** (`:64–69, 92`): `music21_version` is the re-stamp interpreter's music21. `summary.json` records none, so it
    is the grading version only if the same interpreter ran a8, which it did in this run.
  - **M3** (`:52–53`): only the count in `self_validation` is derived; the claim that the check ran rests on no summary
    field. This predates M.
- **L:** 7 of 12 tests fail with L's code files set back to T's; reverting each corrected call fails its call test.
  - **L1** (`:542`): the skip line also names the folder.
  - **L2** (`gen_fold_assignment.py:147` with the `--out` default), **for the user:** before L the coverage stop was the
    only thing that would halt a regeneration on the new placement (316 ≠ 326). Now 316 + 10 = 326, so a plain run would
    overwrite the committed `fold_assignment.json` with a 316-chorale assignment, and only the #23 comment and rule 1 stand
    against that. Should a guard tied to the #23 break, such as refusing to write the default output until group 3,
    take that protection over? (§8)
  - **L3** (`:18`): the docstring "326 stems -> 324 files" stays true of the committed file.
- **Re-baseline:** exactly the 13 allowed files.
  - (a) The `--dry-run` presets equal the committed manifest's in all 138 fields.
  - (b) `generated_by` and `reproduce_status`, recomputed from the committed summary, the two files (LF) and step 7's
    arguments, match in full. The ten `S_WT/a8` files equal the committed ones.
  - (c) Every figure in the texts equals the manifest's; undoing the four edits gives back the parent's gate policy
    exactly; the README only gains 12 lines.
  - **RB1:** gate policy line 23 (the reviewer said 22) is now about 150 characters long. This is cosmetic and is
    DISCARDED under #10: it bears on neither (a) nor (b).
  - **RB2:** the README paragraph puts §5's text into plain sentences, as asked, with no added figure.

## 6. The self-check (`docs/rules/self_check.md`)

The diff of every touched file was re-read through the patches the pieces returned and the reviews. The session read
M's, T's and the re-baseline's sections itself. One violation:

- **#6, the duplicated CRLF→LF normalization in W** (`tools/wir_placement_check.py` `sha256_file_lf`, beside
  `canonicalize_lf` in `tools/joint_estimator/gen_embedded_tables.py`). The session saw it before applying W and
  applied W unchanged. Rule 1 limits each piece to its patch as the session applies it, and rule 5 does not list this
  as a STOP. The fix is one line: `sha256_file_lf` hashes `canonicalize_lf(...)`. The two give the same hash, so no
  recorded value would move. It cannot be fixed in this run's scope, and this run writes nothing under `OPEN_ITEMS.md`
  (rule 1), so the row is **proposed** in §8 for Cowork to write.

## 7. Slips and departures

- **Departure (timing):** L's "before" run of the layer 3 report was started while step 5's check script was still
  running. It ran at the same HEAD (T's commit) step 6 names, and it only reads data. L was applied only after step 5 had
  held, as the instruction says.
- **Slip:** two shell reads were refused by the repository hook (D-253): a `tail` of scratchpad files during first
  check 6, and a `git diff` of M's applied file. Both were redone with the Read and Grep tools; nothing was read wrongly.
- **Slip:** the outgoing and new `bucket_dur` were read with an inline `python -c` on the two `summary.json` files,
  where rule 3 asks for a scratchpad script. It only read; the figures are the files' own.
- **Note:** L's compare script compares the two JSON outputs after CRLF→LF, not byte for byte (both were written on
  this machine by the same interpreter).
- **Note:** for the snapshot step, the session also ran the two Python suite runs, which act 4 asks for pieces only.

## 8. For the user

**What is now committed.** The When in Rome alignment repair is in the code:
- W: labels are placed from each score's own bar starts, six written-out repeats are unfolded, and ten chorales are
  left out (OI-405).
- T: bwv226.2 is graded as the 13th transposed edition, and its figures on the new placement are recorded in the
  offsets file.
- M: the re-stamp records its input files by line-ending-independent hashes, with the music21 version and the scores
  graded.
- L: the layer 3 key report says when it skips a chorale, tests now reach the three side-report calls D corrected, and
  `gen_fold_assignment` counts a left-out chorale as left out.

The outgoing reference is kept whole in `tools/robust_stop/snapshot_2026-12-22_pre_oi390_wir_alignment/`.

**The gate's new reference** (every preset, as you ratified at 13:18):

| | value |
|---|---|
| root agreement | 86.59 % |
| Roman-numeral agreement | 72.53 % |
| key agreement, home | 56.44 % |
| key agreement, local | 82.57 % |
| hard-stop duration | 1,009,320 |
| scored duration | 8,078,400 |
| chorales graded | 316 (3103 root-failing runs) |

The hard stop has resumed unchanged: the reference reproduces itself with `OVERALL: PASS`, +0/−0.

**Held:** nothing. **Reverted:** nothing.

**For you to rule:**
1. **The offsets hash in `tools/joint_estimator/wir_alignment_probe.json`.** It keeps the offsets hash of the file its
   own run read (#16: a measurement's stamp is not rewritten without re-running it). This narrows the ruled Part B
   item 3, which asked for the stale hashes T makes to be corrected. The manifest's hash *was* corrected (in T, and
   derived again at the re-baseline). Accept the narrowing, or ask for the probe to be re-run.
2. **Protection of the committed fold assignment (reviewer 2, L2).** With L, a plain run of
   `tools/joint_estimator/gen_fold_assignment.py` no longer stops on the new placement (316 covered + 10 left out =
   326). It would overwrite the committed `fold_assignment.json`, the fit-time record that rule 1 and #23 keep until
   group 3, with a 316-chorale assignment. Should a guard, such as refusing to write the default output until group 3,
   be added in a later run?

**Open-items rows whose status this run would change** (proposed, not written; Cowork writes the register lines named
in the instruction's banner):
- **OI-390** (the alignment repair): committed (W `b47dee4afd`, T `02c03eda21`) and re-baselined (`80662992f9`),
  ratified 13:18. It can close.
- **OI-405** (the left-out chorales): the ten are committed in `tools/wir_placement_exclusions.json` (W) and recorded in
  the manifest (`wir_left_out_stems`). Its status can record the commit; whether the row then closes is Cowork's reading
  of the row.
- **The line for the 06:29 Q3 correction** of the three music21 side readers: D (`9f4f6d5dac`, run 4), now reached by
  tests (L `9a45483365`).
- **Proposed new row (#6):** the second CRLF→LF normalization in `tools/wir_placement_check.py` (`sha256_file_lf`) to be
  folded onto `canonicalize_lf` (one line, no recorded value moves). M's `sha256_lf` in `tools/robust_stop_restamp.py`
  already does it through `canonicalize_lf`, so W's helper could call M's or the shared one directly.
- **Proposed new row, or a note on OI-390:** the fold-assignment protection above (L2), if you want the guard.
