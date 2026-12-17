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
- **Done since:** the row-list run (`0bef5abf8d`, row list `4c54cc8ad9`, report `65147615b9`), verified at the
  objects; the split ruled A (the rulings log, 2026-12-17, 07:45). **Run 1** (Opus, batch 1, the shared types):
  freeze `9594e9e48c`, report `cbc28200f4`; check re-run on the clone, `rows 381 of 381, findings 37, problems 0`
  (DEAD 249, UNFIT 1, PUBLISHED 114, UNCLEAR 10, five rows to other layers). Its two OUTSIDE-UNIT findings
  (`appendCappedAlternatives`, `PitchContext`) are units the settling step exempted (reading C), not row-list errors.
  Its DEAD verdicts on the legacy scorers rest on the legacy arm being off by default; under the scope ruling (09:05,
  question 1) such rows sort as legacy-only at adjudication. Its self-check's slips (a misnamed struct, British
  spellings, three contradicted comments left out) are for adjudication; run 2's dispatch adds rules against them.
- **Run 2** (Opus, batch 2, the joint estimator's primitives): freeze `1164da958a`, report `fe0d48b5c3`, landing
  `f052af463a`; check re-run on the clone, `rows 376 of 376, findings 24, problems 0` (33 rows to L3). Open for
  adjudication: five DEAD verdicts on identity weights rest on the batch tool, which the pass could not read.
- **Runs 3 to 5** (Opus): run 3 freeze `2a07bf7dbb` (355 rows, 28 findings), run 4 `0bc1a154d9` (421, 12), run 5
  `5a4473a751` (367, 21); each re-checked on the clone, 0 problems; last landing `07090f9b7e`. For adjudication:
  run 3's 11 mixed rows written `WRONG:L2` and 8 zero-weight constants written DEAD (rules clarified from run 4);
  UNCLEAR fields and legacy-only verdicts that rest on the batch tool's source, which the passes may not read; run 5's
  six rows naming F-5-12 only in their reason. Run 4's feared memory leak (D-575) traced to the L2 specification's
  line 802. Run 5's note of fewer rows than the tag table for two function files: the settling step's exemptions,
  checked (the row list is right). Claude Code's own auto-memory index loads at each run's start (not visible to
  Cowork); the user is advised to turn it off.
- **Run 6** (Opus, batch 6, `chord/` and `decode/`): freeze `c75da1569e` (273 rows, 23 findings), report
  `2c4c0d7ed8`, landing `d8d670fa1e`; check re-run on the clone, 0 problems. Its note that `collectionMask` is missing
  from the row list: all 17 rows exempt at the settling step (legacy key decision only); the row list is right. For
  adjudication: its self-check's four missed "production" comments and British spellings.
- **Run 7** (Opus, batch 7, the engraving bridge, harmony, score-harvest and outside units): freeze `8cdc52a32c`
  (213 rows, 13 findings), report `c5fc690a28`, landing `f7a0ac5150`; check re-run on the clone, 0 problems. Its
  Grep over the L3 specification's headings is within its reads. For adjudication: the name "RegionAnalyzer" in 66
  cells (the function is `analyzeRegions`), and the missed findings its self-check lists.
- **Run 8** (Opus, batch 8, the region and section folders): freeze `f0a80c8c82` (257 rows, 14 findings), report
  `02b50fdffb`, landing `4bbf2113b5`; check re-run on the clone, 0 problems. All eight batches are written (2,643
  rows). For adjudication: about 58 DEAD verdicts rest on the batch tool's joint path not reaching the key and
  cadence code; rows answering to both L2 and L3 in a non-mixed unit were written `CONFIRMED` (no tag value for it).
- **Run 9** (Opus, the 49 statements): freeze `7d01ed776e`, report `2e88f27ca7`, landing `0fc996936a`; check re-run
  on the clone: `statements 49 of 49, searches 46, remainder 175, findings 40, problems 0` (24 LOCATED, 17 PARTIAL,
  8 ABSENT). **The blind pass over the second portion is written.** Run 9's own withholding settlement waits in the
  project's files for the next Claude Code run.
- **P6 seed, recorded before the draw (2026-12-17, 22:45):** `27182818`; the draw is
  `random.Random(27182818).sample(sorted(addresses), 120)` over the 2,643 row addresses of `portion2_rows.csv`
  (`<file>:<line>:<kind>:<n>`), each checked at its code against the definitions of its run's dispatch.
- **P6 done: 1 in 120 disagree (found at the adjudication; 3 on a reading), Wilson upper bound 4.6%: the verdicts stand.** Record in
  the project's files `ms_portion2_2026_12_17/p6/` (to land with the next Claude Code run, beside run 9's settlement).
- **Adjudication written (2026-12-17):** `ms_portion2_2026_12_17/adjudication/` (record and per-finding table). The
  batch tool read: its joint path reaches only the joint module; run 2's identity weights corrected to ESTABLISHED.
  Sort: A 70 and B 24 (class 1, fix plan), C 68 (dormant: 39 legacy, 29 unwired), D 33 apparatus, E 13 comments,
  F 4 (class 4). **RULED 22:49 "As recommended"** (sort and routes; class 4 to phase 3; augmented sixth after the
  audit); entry appended to the rulings log's copy in the project's files, to land with pass 2's first run.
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

1. **Now:** the user hands pass 2's run 1 (Opus, high) to Claude Code. Pass 2 is nine runs (ruled 22:52): run 1 the
   catalogue sweep over all rows; runs 2 to 9 review batches 1 to 8.
