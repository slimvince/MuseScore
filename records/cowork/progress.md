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
- **The second portion (L2) is opened** (`records/cowork/audit_portion2/`):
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
- **Pass 2** (nine runs, ruled 22:52), each re-checked on the clone with 0 problems (history: git): run 1, the
  sweep (`4ed6fa6a6e`..`de211aee5a`; 44 hits, 4 disagreements); run 2 stopped on this file's size cap (`d6c3813b67`),
  re-issued; runs 2 to 8 over batches 1 to 7 (last report `951c49d63a`): hits 61, 40, 63, 21, 53, 48, 39; verdict
  disagreements 0, 2, 11 (the 8 owed zero-weight constants among them), 0, 0, 0, 0. **For pass 2's adjudication** (from the
  runs' reports): run 1's H-1-1 text and eight hits' arms; settle-table gaps and name-collision chains; run 3's two
  routes to measurement on reading C, against the adjudication's §1; the inventory generator dropping fields of
  classes whose brace is on the next line (H-3-40) and multi-line declarations; nine mixed record rows sent to L3 that
  read `CONFIRMED` under the mixed-row clarification (a ruling owed); run 5's arm of the mode-prior presets' name;
  units reached only by the diagnostic `--dump-l5` given an arm (run 6); the implode emitter testing minor keys on the natural-minor scale (`notationimplodebridge.cpp`, outside the
  portion); `keycollectionprobe.h:52`'s "production" comment (run 7, outside the portion); the new types proposed; problems the runs noted but did not file.
- **Harvest step ruled** (the rulings log, 2026-12-18, 12:04): after each portion's adjudication. Portions 1 and 2
  were harvested by the thread "Find useful code missing from specs" (2026-12-18, 11:48); the second portion's
  sign-off carries its list. Run 8 noted the preferences page's mode priors reach only the legacy path.
- **A slip of this session, recorded:** its first read of this file was by `cat` in the device shell, against the
  rule above (read only; nothing changed).
- **Carried, unchanged:** `tools/audit/claude_md_finer_archive.json` modified, not touched; eleven files under
  `scratch_artifacts/` the user may delete; 141 `tmp_obj_*` files under `.git/objects`, none a lock file.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,752.
- Their modification times: 1795856653, 1797373985, 1797374192 [unchanged 2026-12-17 07:55, `stat`].

## Next

1. **P8's second pass over the portion** (the catalogue, the adjudication's corrections, the two placements), then the adjudication, the second pass and P4, as in the first portion.
2. **After the audit:** the fix plan, which carries every routed finding of the first portion.

## Who does what

1. **Now:** the user hands pass 2's run 9 (Opus, high; batch 8, the last) to Claude Code; runs 1 to 8 done. Then the
   pass's adjudication (its disagreement count, the points listed above), P4's run, and the sign-off.
