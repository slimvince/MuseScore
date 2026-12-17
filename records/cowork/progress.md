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
- **The second portion (L2) is opened** (`records/cowork/audit_portion2/`, on the device, not yet in git):
  `scripts/portion2_rows.py` cuts it as the first was cut, plus the 3 rows the first portion's tag check sent to L2:
  **2,643 rows** (A-L2 2,500; mixed units whose earliest charter is L2, 104; 7 outside caller units, 36; from the
  first portion, 3), 72 files, 164 units, in 8 batches by folder (381, 376, 355, 421, 367, 273, 213, 257). Expected
  output `expected_portion2_rows_stdout_2026_12_17.txt`, row list blob `1a8b205142…` [checked on the clone at
  `15693d1622`]. Reading: a mixed unit goes whole to the portion of its earliest charter (ruling (2) of 11:17 applied).
- **The blind pass is written by Opus in 9 runs** (8 batches, then run 9 locates L2-S1 to L2-S49), on the user's
  choice, put in the chat 2026-12-17 about 07:40 (recommended: one portion, one P6 sample of 120 after run 9).
  `p2_batch_check.py` checks each run's tables (tested on made-up tables: every planted error found).
- **Two dispatches wait on the device, in this order:** (1) the row-list run, Sonnet, medium
  (`records/cc/instructions/cc_instruction_audit_portion2_rowlist_run_2026_12_17.md`): lands the P4 check record, the
  rulings log's entry of 07:13, this file, the scripts and run 1's dispatch, then writes and commits the row list;
  (2) run 1, Opus, high (`records/cc/instructions/cc_instruction_audit_portion2_batch1_2026_12_17.md`, batch 1, the
  shared types). Both checked by a fresh reader (their banners).
- **Kept in the project's files until run 1's freeze commit** (they name withheld content): the amended withholding
  requirements and run 1's withholding settlement, `ms_portion2_2026_12_17/withholding/`. The next landing after
  run 1's freeze lands them at `records/cowork/audit_withholding/withholding_requirements.tsv` and
  `records/cowork/audit_portion2/withholding_settlement_batch1_2026_12_17.md`.
- **A slip of this session, recorded:** its first read of this file was by `cat` in the device shell, against the
  rule above (read only; nothing changed).
- **Carried, unchanged:** `tools/audit/claude_md_finer_archive.json` modified, not touched; eleven files under
  `scratch_artifacts/` the user may delete; 141 `tmp_obj_*` files under `.git/objects`, none a lock file.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,752.
- Their modification times: 1795856653, 1797373985, 1797374192 [unchanged 2026-12-17 07:55, `stat`].

## Next

1. **Claude Code runs the two dispatches above, in order** (the user pastes each). Then the Cowork side checks run
   1's tables at the objects and writes run 2's dispatch (batch 2, the joint estimator's primitives) from run 1's,
   with its unit order (seed) and its withholding check; and so on to run 9. After run 9: one P6 sample of 120 over
   the portion (seed recorded first), then the adjudication, the second pass and P4, as in the first portion.
2. **After the audit:** the fix plan, which carries every routed finding of the first portion.

## Who does what

1. **Now:** the user hands the row-list run (Sonnet) to Claude Code, then run 1 (Opus); nothing else waits on the user.
