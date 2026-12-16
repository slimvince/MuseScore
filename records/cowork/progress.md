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

## State (session of 2026-12-16 from 15:05, `claude-opus-5-5`)

- **The first portion's verdicts are now the Opus rewrite's, and they pass P6.** The first (Sonnet) pass,
  `28d720d9f3`/`e5d5878502`, failed its sample: 5 verdict disagreements in 120 (seed 1321685318), upper bound 9.4%
  (`records/cowork/audit_pass1/p6_sample_check_portion1_2026_12_16.md`). The user ruled the premise word **RULED**
  (2026-12-16, 15:13, card, option A: a condition a ratified statement or a ruling in the reads fixes; definitions
  are FACT; THEORY is cited research). The rewrite's dispatch (`records/cc/instructions/cc_instruction_audit_rewrite1_portion1_2026_12_16.md`,
  `7a0d7a1a10…`) ran on Opus: freeze `4b77b537b6`, report `2a207b8acc` = `HEAD` = `origin/master`; check `rows 293 of
  293, statements 54 of 54, searches 25, remainder 205, findings 79, problems 0`, re-run on the clone. **Its sample
  (seed 41592653, recorded before it ran): 0 disagreements in 120, upper bound 3.1%**
  (`records/cowork/audit_rewrite1/p6_sample_check_rewrite1_portion1_2026_12_16.md`, `d220cbbaef…`).
- **In git since the landing run** (`afad1c8ad7`, report `59a4dca768`, verified at the objects 16:35): both passes'
  withholding settlements and P6 records, the withholding requirements, the rulings-log entry of 15:13, the standing
  file's §4 item 4 and the landing dispatch.
- **The adjudication of the rewrite's 79 findings** (Cowork, Opus, 2026-12-16 16:50), on the device, not in git:
  `records/cowork/audit_rewrite1/adjudication_rewrite1_portion1_2026_12_16.md` and its `.csv`. Sorted: 37 live code
  against the ratified specification (fix plan), 23 L1 items never built (fix plan, one item), 8 legacy-only (retire,
  no fix), 7 apparatus rows, 3 for other homes (F-1 and F-14 decisions never taken; F-33 to L3's portion). Corrections:
  F-23, F-39 narrower (the slicer and `collectNoteChangeTicks` are legacy-only); F-28/F-29 not live; `NoteModel::extend`
  is legacy-only, no placement owed. Its decision surface was posted in the chat (three questions).
- **Ruled 16:35, as recommended** (the rulings log's entry of that time, on the device, not in git): the sort and
  routes adopted; F-1 and F-14 to the phase-3 inventory; F-2 kept in the fix plan's order.
- **The first pass's tables** (`tools/audit/specaudit/pass1_portion1/`) are superseded whole by the rewrite's,
  the write-back CHARTER finding included; kept in git as history.
- **Carried, unchanged:** `tools/audit/claude_md_finer_archive.json` modified, not touched; eleven files under
  `scratch_artifacts/` the user may delete; 141 `tmp_obj_*` files under `.git/objects`, none a lock file.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,752.
- Their modification times: 1795856653, 1797373985, 1797374192 [unchanged at 16:00, `stat`].

- **The second pass (P8, item 2) ran** (Opus): landing `9d2396a962`, freeze `6d7a7a7c29`, report `b518af54bb`;
  check `catalogue 26 of 26, rows 293 of 293, hits 87 (new 16), patterns 17, remainder 854, disagreements 4,
  problems 0`, re-run on the clone. Checked by Cowork (2026-12-16, about 20:50):
  `records/cowork/audit_pass2/pass2_judgment_portion1_2026_12_16.md`, on the device, not in git. Two questions put to
  the user in the chat: the four UNCLEAR constants (proposed: ESTABLISHED stands, the copies are DT-3 findings, 0
  verdict errors), and a new catalogue type DT-27, a comment that states the wrong arm (proposed: add).
- **Ruled 20:39, as recommended** (the rulings log's entry of that time): the four constants stay ESTABLISHED, H-9 to
  H-12 are DT-3 findings, 0 verdict errors from the second pass; DT-27 (a wrong-arm comment) is added to
  `DEFECT_TYPES.md` (written by Cowork, on the device, not in git).

## Next

1. **P4's fire counts** over the portion's 94 branches, Claude Code on Sonnet:
   `records/cc/instructions/cc_instruction_audit_p4_portion1_2026_12_16.md`, with its check script
   `records/cowork/audit_p4/p4_check.py`. Its act 1 lands the second pass's check record, the 20:39 rulings, DT-27,
   this file, the check script and the dispatch; its act 6 removes the counter, leaving `src/` as it was.
2. **Then a Cowork session (Opus)** verifies it at the objects, reads the dead and one-sided branches, and puts the
   first portion's certification to the user.

## Who does what

1. **Now: the user** starts Claude Code on Sonnet (`claude-sonnet-5-5`), effort high, in `C:\s\MS`, and pastes:
   "Read and execute `records/cc/instructions/cc_instruction_audit_p4_portion1_2026_12_16.md`. Your first tool call
   must be one read of that file and nothing else. Then follow the order it gives." It builds and runs tests, so it
   takes a while.
2. **Wait** for Claude Code's closing message. Edit no file under `C:\s\MS` while it runs.
3. **Then:** a Cowork session on Opus does item 2 of "Next".
