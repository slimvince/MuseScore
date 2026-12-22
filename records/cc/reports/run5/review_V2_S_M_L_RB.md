# Reviewer 2 of fix plan run 5: the snapshot, M, L and the re-baseline

Reviewed commits (on `master`; landing `38ffc3b57799fa996ba97183bae2bbb2de1a96aa`):
snapshot `edf394d797`, M `2e3337550d`, L `9a45483365` (parent T `02c03eda21`), re-baseline `80662992f9`.
Briefs: `records/cc/instructions/cc_instruction_fix_plan_run5_2026_12_22.md` §1 rule 3, act 4 steps 1 and 7, §4 `### L —`
and `### M —`, §5; the ruling `records/cowork/rulings/cowork_rulings_log.md` line 4606 (2026-12-22, 13:18).

**Verdict: each commit does what its brief says, and only that. Every new test is a real check: each fails on the
code before, or, for the side-report calls, fails when the corrected call is reverted. No point below changes what a
commit decides.** The points are notes, ordered by weight.

Every check below was run by a script in this folder, which takes its paths as arguments. git was given explicit
hashes, and tests ran only in a worktree of my own (`V2/wt`, now removed). Files were compared after replacing CRLF
with LF on both sides wherever a8 output is involved.

## 1. The snapshot (`edf394d797`)

- Holds. `snap_check.py` (its output was printed to the console, not saved): the landing has 14 files directly in `tools/robust_stop/`
  (its four snapshot subfolders excluded). All 14 are in `snapshot_2026-12-22_pre_oi390_wir_alignment/`, each with the
  **same git blob id** as the landing's `tools/robust_stop/<name>`. Nothing is missing and nothing extra is there
  besides `SNAPSHOT_NOTE.md`. The commit only adds files, all inside that folder (parent = the landing).
- `SNAPSHOT_NOTE.md` equals §5's text exactly (the `> ` markers stripped, LF, one closing newline).
- No point.

## 2. M (`2e3337550d`, `tools/robust_stop_restamp.py`, new `tools/tests/test_robust_stop_restamp_hashes.py`)

Does what the brief says:
- `offsets_file_sha256` is derived (`derived_generated_by`, lines 81–94 of the M blob). `leave_out_list` and
  `leave_out_list_sha256` are written only when `tools/wir_placement_exclusions.json` exists; a stale pair is popped
  first. Both hashes use `canonicalize_lf` (CRLF→LF only, from `joint_estimator/gen_embedded_tables.py:104`, so the
  tools keep one canonicalization, #6). `hash_note` is added, and `music21_version` comes from
  `importlib.metadata`.
- `self_validation`'s count is derived from `summary[p].coverage.wir_covered`. In each preset's `coverage`, the
  three keys `wir_score_sha256`, `wir_left_out` and `wir_left_out_stems` are added only when the summary has them
  (lines 139–143).
- "`--dry-run` prints the presets as before": confirmed independently. On the start-state candidate
  (`scratchpad/G0/a8_start`), pre-M (`edf394d797`) and M print **byte-identical** presets (`dry_G0_preM.txt` and
  `dry_G0_M.txt`, `cmp` exit 0). On `S_WT/a8` the only difference is the three coverage keys, and every other field
  is equal.

Test realness: in the worktree, M's test run against the pre-M `robust_stop_restamp.py` gives 6 of 7 tests failing
(`wt_M_preM.txt`: four `AttributeError`s, and two `FAIL`s where the carried-forward hash or "999x3" survives). The
7th, `test_dry_run_writes_nothing`, passes before too. That is expected: the brief asks that dry-run "still" writes
nothing.

Notes (none changes what M decides):
- **M1, `robust_stop_restamp.py:84`** `gb["offsets_file"] = OFFSETS_FILE.as_posix()`. The brief does not name a
  rewrite of the path field. The value equals the outgoing one (`tools/robust_stop/corpus_transposition_offsets.json`),
  so the manifest is unchanged by it. It makes the recorded path agree with the hashed file by construction.
- **M2, `robust_stop_restamp.py:64–69, 92`**: `music21_version` is the version installed in the **re-stamp's**
  interpreter, not one recorded by a8. `summary.json` carries no music21 version (checked: no key names music21). So
  the recorded value equals the version that graded the scores only if the same interpreter ran a8 and the re-stamp.
  The brief's own words are "the installed music21's version", so M complies. To make the value derived rather than
  declared, a8 would have to write the version into `summary.json`. That is outside run 5; flagged for the register's
  judgment.
- **M3, `robust_stop_restamp.py:52–53`**: the `self_validation` sentence is now a constant in the code; before, it was
  carried text. Only its count is derived. The claim that the decomposition was "asserted byte-identical … at
  generation" is still not backed by any summary field (this predates M). The wording equals the outgoing text apart
  from the count (`326x3` → `316x3`).

## 3. L (`9a45483365`)

Item 1, `tools/cc_layer3_keymode_baseline.py`:
- At lines 541–546, the `except Exception as exc` writes one stderr line: stem, folder, exception type and message.
  Lines 689–691 add one end-of-run stderr line with the count (distinct stems, plus the number of skip events). The
  only callers of `b_score_corpus` are the two in `increment_b_main` (`git grep` at `9a45483365`), so every skip reaches
  the end count. The session's before/after run (`scratchpad/L/session_compare.txt`) shows identical stdout and JSON,
  and the only added stderr line is the count line, reading 0.
- **L1, line 542 (note)**: the skip line also names the folder (`({ours_dir.name})`), which the brief does not ask
  for. It adds information and removes none; the change is harmless.

Item 3, `tools/joint_estimator/gen_fold_assignment.py`:
- A listed stem is taken out before `load_wir_regions` (lines 124–126), in the same order as
  `a8_rebaseline_measure.py:401`. It has its own named count (`diag.wir_left_out`, `wir_left_out_stems`). The stop
  compares `covered + left_out` with `EXPECTED_COVERAGE` (line 147). `fold_assignment.json` is not touched by the
  commit.
- **L2, `gen_fold_assignment.py:147` with `main()`'s `--out` default (line 197, "the committed artifact") (note, does
  not change what L decides).** Before L, the coverage stop was the one mechanical barrier against regenerating the
  fold assignment on the new placement: at W's state, 316 ≠ 326 meant STOP. After L, 316 + 10 = 326, so a plain
  `python tools/joint_estimator/gen_fold_assignment.py` runs to completion and **overwrites the committed fit-time
  record with a 316-stem fold assignment**. Two things now stand against that:
  - the #23 comment at line 127 (06:29 Q4 (b));
  - rule 1.

  Both the brief and the 13:18 ruling ask for exactly this comparison, so this is ruled behavior. Its consequence for
  the #23 declared break is not named anywhere I read, though: the stop's message, "Not proceeding on a different
  population", no longer guards the population the committed table was fitted on. A guard keyed to the #23 break
  would close this, for example a refusal to write the default `--out` until group 3. That is a decision for the
  user, not a defect of L.
- **L3, `gen_fold_assignment.py:18` (note)**: the docstring still reads "326 stems -> 324 files". It describes the
  committed artifact, which is not regenerated, so it remains true of that file. No fix is needed under #10 while the
  #23 break stands.

Test realness (all in my worktree at `9a45483365`; outputs in this folder):
- All 19 new tests (L's 12 and M's 7) pass at L (`wt_L_base.txt`).
- With L's two code files set back to T's (`02c03eda21`), 7 of the 12 L tests fail (`wt_L_preL.txt`): all five
  skip-line and count tests, and all three left-out tests. The 5 call tests pass there, as they should, because they
  pin D's calls, which predate L.
- Each corrected call, reverted alone, fails its call test:
  - L3 first source, line 540: `load_wir_regions` → `parse_rntxt_file(wir_path)`. Result in `mut1_l3_load.txt`:
    2 FAIL.
  - L3 second source: the offset is removed inside `m21_local_index`, giving 1 FAIL (`mut2_l3_m21.txt`). The call at
    line 549 given an empty stem also gives 1 FAIL (`mut2b_l3_call.txt`).
  - L4, line 239 call: the offset removed inside `m21_chordtone_index` gives 1 FAIL (`mut3_l4_m21.txt`), and the call
    given an empty stem gives 1 FAIL (`mut3b_l4_call.txt`).

  The tests are real checks of the three calls that reviewer 1's B3 named.

## 4. The re-baseline (`80662992f9`)

Files: exactly the 13 that rule 1 allows: the nine per-preset files, `summary.json`, `manifest.json`, `README.md` and
`docs/rules/gate_and_preset_policy.md`.

(a) **presets**: `rb_check.py` → `rb_check.txt`. The dry-run (`dry.txt`, exit 0, run from `C:\s\MS` at HEAD
`80662992f9`) printed presets equal to the committed manifest's `presets` **field for field**: 138 leaf fields, with
the same keys at every level and the same list lengths.

(b) **generated_by and reproduce_status, recomputed** (`rb_check.txt`, "ALL OK"):
- **`reproduce_status`, all three presets**: root 86.5909, rn 72.5282, key_home 56.4364, key_local 82.5743. Each equals
  `round(100·agg/scored_dur, 4)` from the committed `summary.json` and the brief's figures.
- **Each preset**: `class_b_root_disagree_dur` 1,009,320, `scored_dur` 8,078,400, `wir_covered` 316.
- **`superseded_oi178_adoption`**: its six columns equal the parent manifest's presets. The four older `superseded_*`
  records are carried over verbatim. The note equals §5's.
- **Hashes**: `offsets_file_sha256` = sha256 of the LF blob at `80662992f9`; the offsets file is unchanged by this
  commit, and the hash was already T's. `leave_out_list` = `tools/wir_placement_exclusions.json`, and
  `leave_out_list_sha256` (`dac4f092…`) = sha256 of its LF blob.
- **Other `generated_by` fields**: `self_validation` reads "(316x3)". `music21_version` 9.9.1 = the installed version.
  `instrument`, `key_parsers` and `invocation` are carried over unchanged.
- **Act 4 step 7's arguments**: `artifact`, `instrument_note`, `reproduce_status.note`, the supersedes note, `dispatch`,
  `date`, head `9a45483365`, `corpus_git_hash` text, snapshot, ratified and `adoption_commit` all equal them.
- **`provenance` counts**: derived from the summary (352, 316, 26).
- **The candidate**: all ten files in `scratchpad/S_WT/a8` (summary and the nine per-preset files) equal the committed
  files after CRLF→LF. The raw bytes differ, because the candidate is CRLF.
- No point.

(c) **The texts**: `text_check.py` → `text_check.txt`.
- **Figures**: every figure in the inserted text equals the manifest's at the rounding shown: 86.59, 72.53, 56.44,
  82.57, 1,009,320, 8,078,400, 3103 (= `variant_b_root_fail_runs`), 316 and 352.
- **Policy file**: §5's paragraph appears twice, word for word (whitespace-normalized). Both old anchors now read
  `Superseded 2026-12-22 — the baselines RE-BASELINED AT THE OI-178`. The 4547 phrase and the 326×3 phrase are
  replaced as §5 gives them. **Undoing those four edits reproduces the parent `9a45483365`'s file exactly**
  (whitespace-normalized), so nothing else changed. The old paragraphs keep their figures.
- **README**: 12 lines added and 0 removed (`git diff 9a45483365 80662992f9`): the paragraph above `**★ RE-BASELINED
  2026-07-12` and one row in the Files table.
- **RB1, `docs/rules/gate_and_preset_policy.md:22–23` (note, discard-level under #10)**: the replacement leaves line 22
  at about 150 characters and moves the wrap ("…under the OI-178" / "adoption reference…"). The text is as §5 gives it,
  so this is cosmetic. It bears on neither (a) nor (b) of #10: DISCARDED.
- **RB2, README line 72 onward (note)**: the README paragraph puts §5's artifact text "in plain sentences", as asked:
  - "(OI-390, user-ratified 2026-12-22 13:18)" moves to the bold heading;
  - "+" becomes "and";
  - "PRESET-INDEPENDENT" becomes "Inference is preset-independent, so one value per column";
  - it adds "preserved byte for byte … (O-12)".

  No figure or claim is added beyond §5 and the manifest.

The suite at the re-baseline (my worktree, `python -m unittest discover -s tools/tests -p "test_*.py"`): 256 tests,
2 skipped, 1 error. The error is the known worktree-only `test_metric_scripts…test_main_validates_manifest_then_runs`
(`suite_rb.txt`).

## 5. Behavior that no brief or ruling names

None found beyond the notes M1 (the path rewritten to the same value) and L1 (the folder added to the skip line). L2
is a consequence of ruled behavior, put to the user. Its question: should a guard tied to the #23 break replace the
coverage stop's lost protection of `fold_assignment.json`?

## Files (all in `C:\Users\vince\AppData\Local\Temp\claude\s\135666554490\scratchpad\V2\`)

- Scripts: `snap_check.py`, `mf_diff.py`, `rb_check.py`, `text_check.py`, `mutate.py`.
- Outputs:
  - `dry.txt`, `dry_G0_M.txt`, `dry_G0_preM.txt`, `dry_SWT_preM.txt`
  - `rb_check.txt`, `mf_diff.txt`, `text_check.txt`
  - `wt_L_base.txt`, `wt_L_preL.txt`, `wt_M_preM.txt`
  - `mut1_l3_load.txt`, `mut2_l3_m21.txt`, `mut2b_l3_call.txt`, `mut3_l4_m21.txt`, `mut3b_l4_call.txt`
  - `suite_rb.txt`
