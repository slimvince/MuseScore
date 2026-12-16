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
- **Landed on the device, not in git:** under `records/cowork/audit_pass1/`, the first pass's withholding settlement
  (`a4a103af20…`) and its P6 record, table and addresses (`72ac497739…`, `8b1b2a2227…`, `91437d9e8c…`); under
  `records/cowork/audit_rewrite1/`, the rewrite's withholding settlement (`2db0160e63…`) and its P6 record, table and
  addresses (`d220cbbaef…`, `1a25e5ad1e…`, `d7425f63e1…`); `records/cowork/audit_withholding/withholding_requirements.tsv`
  (`bf668fd463…`); this file. All wait for the landing run of "Next" item 1, with the rulings log (`614de036a7…`) and the standing file
  (`e6d1224908…`).
- **The first pass's tables** (`tools/audit/specaudit/pass1_portion1/`) are superseded whole by the rewrite's,
  the write-back CHARTER finding included; kept in git as history.
- **Carried, unchanged:** `tools/audit/claude_md_finer_archive.json` modified, not touched; eleven files under
  `scratch_artifacts/` the user may delete; 141 `tmp_obj_*` files under `.git/objects`, none a lock file.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,752.
- Their modification times: 1795856653, 1797373985, 1797374192 [unchanged at 16:00, `stat`].

## Next

1. **The landing run** (Claude Code, Sonnet), written and checked:
   `records/cc/instructions/cc_instruction_audit_portion1_records_landing_2026_12_16.md`. It commits the records above,
   the rulings-log entry of 15:13 and the standing file's §4 item 4 brought up to date, with guard runs at the start
   and the end.
2. **A Cowork session (Opus)** adjudicates the rewrite's 79 findings and its self-check's points: S-32, S-40 to S-42,
   S-52 and S-54 to be searched again by the code's own names (one such search found `collectMarkerTicks`);
   `NoteModel::extend` missing from the row list (rule 3: place it); copied constants and one back-edge noted in
   reasons but not filed. A decision surface for the user follows (short form, recommendations).
3. **Then, before the portion is certified:** the second pass with the catalogue (P8) and P4's fire counts.

## Who does what

1. **Now: the user** starts Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium, in `C:\s\MS`, and pastes:
   "Read and execute `records/cc/instructions/cc_instruction_audit_portion1_records_landing_2026_12_16.md`. Your first
   tool call must be one read of that file and nothing else. Then follow the order it gives."
2. **Wait** for Claude Code's closing message. Edit no file under `C:\s\MS` while it runs.
3. **Then:** a Cowork session on Opus verifies the landing at the objects and does item 2 of "Next".
