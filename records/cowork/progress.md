# Progress — the one current-state file (overwritten each time)

The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git. The full text before the consolidation of 2026-12-11
is `records/cowork/progress_full_before_consolidation_2026_12_11.md`.

**A new session's first act is `device_stage_files` on this file, then the Read tool; no device shell before it.**
**Working-tree files on the computer are read as staged copies, never with `cat`, `sed`, `grep`, `wc`, `awk`, `head`,
`tail` or `diff` in the device shell** (`docs/rules/conventions.md` lines 375 to 416). Container files (staged copies,
the session's own scratch) and git object output may be read with shell text utilities (R-6 of the retrospective,
ratified 2026-12-15, 18:52). The device shell is for git object queries (`git hash-object`, `git rev-parse`,
`git cat-file`, `git ls-tree`, `git show <hash>:<path>`, `git grep` on `HEAD`, `git diff <blob> <blob>`),
`git ls-files -m` and `-o`, `stat` for the session-start comparison, and running scripts. **No `git status` in any
form and no `git diff` of the whole tree there.** The device has no scratch folder and `/tmp` there is not writable.
**A line range or a count put into a reader's brief is read at its object first.** Edit on a container copy, land
with `device_commit_files` guarded by the device file's modification time, prove by `git hash-object` on both sides.
Do not list the repository's root folder or `records/cowork/handoff/`. **A landing call waits for the edit it lands.**
A clone of the central repository in the container (`git clone --filter=blob:none`, sparse checkout,
`core.autocrlf true`) gives the device's blobs; a dispatch's tools are built and tested there.

## State (session of 2026-12-17 from 07:14, `claude-opus-5-5`)

- **The first portion (L0/L1, 293 rows) is certified as audited** (the rulings log, 2026-12-17, 07:13): the Opus
  rewrite (`4b77b537b6`, `2a207b8acc`; P6 0 in 120), its adjudication (ruled 2026-12-16, 16:35), the second pass
  (`6d7a7a7c29`; ruled 20:39, DT-27 added) and P4 (`926d45ec23`; ruled 07:13, the chorale fermata finding to the fix
  plan, class 1). Its findings are carried by the fix plan. History of the portion: git, and this file's blob at
  `15693d1622`.
- **The second portion (L2) is certified as audited** (the rulings log, 2026-12-18, 22:34). It was opened (`records/cowork/audit_portion2/`):
  `scripts/portion2_rows.py` cuts it as the first was cut, plus the 3 rows the first portion's tag check sent to L2:
  **2,643 rows** (A-L2 2,500; mixed units whose earliest charter is L2, 104; 7 outside caller units, 36; from the
  first portion, 3), 72 files, 164 units, in 8 batches by folder (381, 376, 355, 421, 367, 273, 213, 257). Expected
  output `expected_portion2_rows_stdout_2026_12_17.txt`, row list blob `1a8b205142…` [checked on the clone at
  `15693d1622`]. Reading: a mixed unit goes whole to the portion of its earliest charter (ruling (2) of 11:17 applied).
- **The blind pass is written** (history: git, and this file's blob at `0fc996936a`): the row-list run
  (`0bef5abf8d`..`65147615b9`), the split ruled A (07:45), Opus runs 1 to 8 over batches 1 to 8 and run 9 over L2-S1 to
  L2-S49 (last landing `0fc996936a`), each re-checked on the clone with 0 problems: 2,643 rows, 212 findings. The
  runs' self-check points are sorted in the adjudication's §4. Claude Code's own auto-memory index loads at each run's
  start (not visible to Cowork); the user is advised to turn it off.
- **P6:** seed `27182818`, recorded 22:45 before the draw (120 of the 2,643 row addresses).
- **P6 done: 1 in 120 disagree (found at the adjudication; 3 on a reading), Wilson upper bound 4.6%: the verdicts stand.** Record:
  `records/cowork/audit_portion2/p6_sample_check_portion2_2026_12_17.md`.
- **Adjudication (2026-12-17):** `records/cowork/audit_portion2/adjudication_portion2_2026_12_17.md` and `.csv`. The
  batch tool read: its joint path reaches only the joint module; run 2's identity weights corrected to ESTABLISHED.
  Sort: A 70 and B 24 (class 1, fix plan), C 68 (dormant: 39 legacy, 29 unwired), D 33 apparatus, E 13 comments,
  F 4 (class 4). **RULED 22:49 "As recommended"** (sort and routes; class 4 to phase 3; augmented sixth after the
  audit). Pass 2 is nine runs (ruled 22:52).
- **Pass 2** (nine runs, ruled 22:52) done: `4ed6fa6a6e`..`af59513131`, each re-checked on the clone with 0
  problems; 412 hits (206 new), 19 verdict disagreements. **Adjudicated** in
  `records/cowork/audit_portion2/pass2_adjudication_portion2_2026_12_18.md` and `.csv` (error 15 in 2,643, Wilson
  0.9%; the new hits routed; DT-28 to DT-31 and three widenings added to `DEFECT_TYPES.md`). **RULED 2026-12-18 12:31
  "as recommended"** (the rulings log). Points left for routing: the record's §7.
- **The inventory gap** (ruling of 12:31, question 4): `tools/audit/gen_inventory.py`'s field and declaration scan
  fixed and reconciled against a compiler (the record's §5); `records/cowork/audit_portion2/scripts/gap_rows.py` lists
  the rows the first version missed: 21 of the first portion, 65 of the second, 273 of later portions. The gap run
  audits the 86; its check is `records/cowork/audit_portion2/gap_check.py`. The inventory's outputs and the caller
  scan are regenerated at portion 3's opening. **Gap run done** (`439ef920fa`..`80119c39dd`, re-checked, 0 problems;
  55 findings: 46 restate earlier ones, 5 new, 4 tags), adjudicated under the ruled routes in
  `records/cowork/audit_portion2/gap_adjudication_2026_12_18.md`.
- **P4 done** (`dfbad2a6b7`..`541120a17d`, re-checked on the clone, 0 problems, `src/` unchanged): 246 of 560
  branches dead on both sets, none one-sided; the key-signature prior is flat on every call (F-3-2 confirmed). Record:
  `records/cowork/audit_p4/p4_judgment_portion2_2026_12_18.md`. Parallel-work rule ruled 22:28 (rules §1 item 28).
- **Harvest step ruled** (the rulings log, 2026-12-18, 12:04): after each portion's adjudication. Portions 1 and 2
  were harvested by the thread "Find useful code missing from specs" (2026-12-18, 11:48); the second portion's
  sign-off carries its list. Run 8 noted the preferences page's mode priors reach only the legacy path.
- **A slip of this session, recorded:** its first read of this file was by `cat` in the device shell, against the
  rule above (read only; nothing changed).
- **Carried, unchanged:** `tools/audit/claude_md_finer_archive.json` modified, not touched; eleven files under
  `scratch_artifacts/` the user may delete; 141 `tmp_obj_*` files under `.git/objects`, none a lock file.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,752.
- Their modification times: 1795856653, 1797373985, 1797374192 [unchanged 2026-12-17 07:55, `stat`].

- **The third portion's blind pass is done** (`f1e0d8f821`..`74106d3ebf`; one Claude Code run, seven Opus subagents at
  once): 1,179 rows and 42 statements, 162 findings; all seven form checks re-run on the clone, 0 problems. **P6 seed
  `16180339`, recorded 2026-12-19 before the draw** (120 of the 1,179 row addresses, `random.Random(16180339).sample`
  over the row list's addresses in its order).

- **Portions 4 to 7, blind pass done** (`70e9a54d54`..`f3aeb75130`, frozen at `0e3ad0b416`; 30 form checks re-run,
  0 problems; 370 findings). P6: 0, 0, 1 and 1 of 120 (the records `records/cowork/audit_bundle47/p6_sample_check_portion<N>_2026_12_20.md`).
  Adjudication and harvest: `records/cowork/audit_bundle47/adjudication_bundle47_2026_12_20.md`, `harvest_bundle47_2026_12_20.md`.
  P6 seeds, recorded before the draw (2026-12-20, 09:05): portion 4, 14142135; 5, 17320508; 6, 22360679; 7, 26457513.
  Ruled 2026-12-20, 09:05 (the rulings log): all four choices as recommended.

- **Paste 2 done** (`8d97f3cb5c`..`10f6d91245`; 43 table checks and the P4 check re-run on the clone, 0 problems;
  `src/` unchanged). Adjudicated 2026-12-21: `records/cowork/audit_bundle47/pass2_adjudication_bundle47_2026_12_21.md`
  and `.csv` (errors 1/501, 12/907, 7/1,351, 48/4,966: all under 5%); P4: `records/cowork/audit_p4/p4_judgment_bundle47_2026_12_21.md`.
  Concert-pitch bug confirmed at `note_model.cpp:54, :97` (`tpc()` follows the display; use `tpc1()`).

## Next

1. **The audit (phase 4 of 5) is closed** (`records/cowork/audit_close_2026_12_21.md`).
2. **The fix plan (phase 5 of 5):** runs 1 and 2 done (reports `records/cc/reports/cc_report_fix_plan_run1_2026_12_21.md`,
   `..._run2_2026_12_22.md`). The gate protocol for the When in Rome alignment repair is in block (A) of
   `docs/rules/gate_and_preset_policy.md`; its seven run-2 rulings: the rulings log, 2026-12-22 06:29. Run 3:
   `records/cc/instructions/cc_instruction_fix_plan_run3_2026_12_22.md` (done, report `..._run3_2026_12_22.md`: the
   repair stopped on three chorales). Its rulings: the rulings log, 2026-12-22 11:33 (surface
   `records/cowork/fix_plan/surface_run3_rulings_2026_12_22.md`); bwv190.7 reported upstream (When in Rome issue #106).
   Run 4 done (report `..._run4_2026_12_22.md`); the re-baseline ruled 2026-12-22 13:18 (W and T, 316 chorales;
   surface `records/cowork/fix_plan/surface_run4_rebaseline_2026_12_22.md`). Run 5, the commit run:
   `records/cc/instructions/cc_instruction_fix_plan_run5_2026_12_22.md`; report
   `records/cc/reports/cc_report_fix_plan_run5_2026_12_22.md`. Then Cowork writes the register lines (OI-390, OI-405,
   the 06:29 Q3 correction).

## Who does what

1. **Now:** the user pastes run 3 to Claude Code (Opus). Then Cowork checks its report
   (`records/cc/reports/cc_report_fix_plan_run3_2026_12_22.md`) and puts the re-baseline to the user to ratify;
   run 4 commits the two patches, snapshots the outgoing reference and re-baselines.
