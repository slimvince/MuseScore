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
- **Pass 2, run 1** (Opus, the catalogue sweep): landing `4ed6fa6a6e` (the ten records), freeze `39ec07dbef`,
  report `de211aee5a`; check re-run on the clone: `catalogue 27 of 27, rows 2643 of 2643, hits 44 (new 24),
  patterns 30, remainder 1727, disagreements 4, problems 0`. Types: 7 mechanical, 10 review, 10 not applicable. The 4
  disagreements: four joint-decoder result fields UNCLEAR to TRAPPED. For pass 2's adjudication: H-1-1's text claims a
  test that does not exist; eight hits carry `live` by the arm rule's file-scope clause where the code is
  legacy-only; a new type proposed (one fact in two fields written from different sources). The check script gains
  batch-run rules (every REVIEW type, every row of the batch; a hit may carry a mechanical type), landed with run 2.
- **Pass 2, run 2, first try:** stopped at first check 3 (this file over its 10,000-byte cap after the Cowork side's
  edit); report `d6c3813b67`, nothing else committed. This file was shortened and run 2 re-issued.
- **Pass 2, run 2** (batch 1): landing `adec410158`, freeze `5b84076814`, report `a06b4d7fd0`; check re-run on the
  clone: `rows 381 of 381, hits 61 (new 17), disagreements 0, problems 0`. One tag disagreement (H-2-23, 165 rows:
  the `bounds()` maps to measurement). For pass 2's adjudication: settle-table gaps (H-2-6's arm), H-2-43's search
  unnamed, two new types proposed.
- **Pass 2, run 3** (batch 2): landing `be8c7b9421`, freeze `b5548a68ab`, report `1bc731a199`; check re-run on the
  clone: `rows 376 of 376, hits 40 (new 18), disagreements 2, problems 0`. For pass 2's adjudication: its two routes to
  measurement (identity weights, the disk loader) rest on reading C, where the adjudication's §1 counts the joint
  diagnostics as production; the inventory generator drops fields of classes whose brace is on the next line (H-3-40,
  likely every portion); the settle table's name-collision chains.
- **Pass 2, run 4** (batch 3, with the owed rows): landing `27a3275d3b`, freeze `82f802671f`, report `821fe51217`;
  check re-run: `rows 355 of 355, hits 63 (new 30), disagreements 11, problems 0` (the 8 owed zero-weight constants:
  7 ESTABLISHED, 1 UNFIT; K=6 and ALPHA to UNFIT; one premise to FACT). For pass 2's adjudication: nine mixed record
  rows the adjudication's §3 sent to L3 read `CONFIRMED` under its own mixed-row clarification (a ruling owed).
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

1. **Now:** the user hands pass 2's run 5 (Opus, high; batch 4, the key folder) to Claude Code. Pass 2 is nine runs
   (ruled 22:52); runs 1 to 4 done.
