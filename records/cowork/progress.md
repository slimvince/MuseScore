# Progress — the one current-state file (overwritten each time)

The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git. The full text before the consolidation of 2026-12-11
is `records/cowork/progress_full_before_consolidation_2026_12_11.md`.

**A new session's first act is `device_stage_files` on this file, then the Read tool; no device shell before it.**
**Working-tree files on the computer are read as staged copies, never with `cat`, `sed`, `grep`, `wc`, `awk`, `head`,
`tail` or `diff` in the device shell** (`docs/rules/conventions.md` lines 375 to 416). Container files (staged copies,
the session's own scratch) and git object output may be read with shell text utilities (R-6 of the retrospective,
ratified 2026-12-15, 18:52; `conventions.md` follows with the next gathered list).
The device shell is for git object queries (`git hash-object`, `git rev-parse`, `git cat-file`, `git ls-tree`, `git show
<hash>:<path>`, `git grep` on `HEAD`, `git diff <blob> <blob>`), `git ls-files -m` and `git ls-files -o`, `stat` for the
session-start comparison, and running scripts. **No `git status` in any form and no `git diff` of the whole tree
there.** The device has no scratch folder and `/tmp` there is not writable: a file the shell writes goes beside the
records it serves. **A line range or a count put into a reader's brief is read at its object first.** A file given to
a subagent is staged first and given by its staged path. Edit on a container copy with the Edit tool, land with
`device_commit_files` guarded by the device file's modification time, prove by `git hash-object` on both sides. Do not
list the repository's root folder or `records/cowork/handoff/`. For a file not in git, a heading list is printed by a
short Python script over the staged copy; to find passages, a Python script may print line numbers only, never content.
`git ls-files -o` on a whole folder lists ignored files too and is slow on the device: name the folders. The
modification time in milliseconds for the landing guard: `stat -c '%.3Y' <path>` on the device, not a folder listing.
**A landing call waits for the edit it lands; never send both in one parallel batch.**

## State (session of 2026-12-15 from 23:04, `claude-opus-5-5`)

- **Pace (R-2):** step in hand: the work before the audit. 7 of its 8 acts are done and checked; 13 sittings so far.
  The eighth act, the one Claude Code run before the audit, is written and now checked by a sitting that wrote none
  of it; it waits for the user to hand it to Claude Code.
- **Checked this sitting:** `records/cc/instructions/cc_instruction_pre_audit_run_2026_12_15.md`, its three portions
  under `records/cowork/pre_audit_run/`, the third list's Edit 10 as moved by the ruling of 2026-12-15, 21:36, and
  correction (b)'s four coordinates of the rulings-sort surface. The dispatch's banner records what was run at which
  object [checked]. Nothing in the dispatch or the portions was found wrong. One change: this file was rewritten to
  hand over, so the dispatch's §2 check 7 carries its new blob.
- **Not reproduced by the check** (only the run gives them): the guard runs of acts 0 and 7 on the computer, item 7's
  check on the computer's own Python and music21, and item 8's test.
- **Open with the user:** nothing to rule.
- **Carried, unchanged:** `tools/audit/claude_md_finer_archive.json` is listed as modified, not touched. The user may
  delete ten files under `scratch_artifacts/` (`fw_f978eba6f8.tmp_md`, `fw_7714418649.tmp_md` and eight
  `figure_run_*` files). Under `.git/objects`, 141 `tmp_obj_*` files remain; none is a lock file.
- **Not yet committed:** the 35 paths of the dispatch's §2 check 7, this file and the dispatch among them. They go
  with that run's act 1.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- Their modification times at this session's start: 1795856653, 1796750283, 1796597307 [checked: `stat` on the
  device, unchanged]. **After the run** both of the last two change by design: act 4 rewrites `DECISIONS.md`
  unchanged, and act 5 adds OI-385 to the gating answer. The run's report gives their new sizes and times.
- **Errors of this session, classed:** three, each caught by the next run of the same step and corrected before
  anything rested on it; noise. (1) A device shell command redirected its output to `/dev/stdout`, which that shell
  refuses. (2) The test of item 14 (A)'s fix was first run on a copy of the check without
  `tools/audit/output_encoding.py` beside it, so every copy failed on the import; run beside it, it gave the portion's
  result. (3) A script cutting the first portion's replacement texts at first took its `~~~python` block for a text
  block. None is a degradation tell.

## Next

1. **The user hands the dispatch to Claude Code** ("Who does what", steps 1 and 2). While it runs, no Cowork session
   writes any file the dispatch names.
2. **A new Cowork session verifies the run at the git objects** (the standing file §4 item 4). It reads Claude Code's
   report in full as unverified, checks each commit against the dispatch's predictions, and reads in full the two
   session-start files the run changes by design (`DECISIONS.md` and `tools/audit/nongating_apparatus_rows.json`),
   recording their new sizes and modification times here. Then the audit opens, its standing reads put to the user
   first (the standing file §1 item 9).

## Who does what

1. **Now: the user** starts Claude Code in `C:\s\MS` on Sonnet (`claude-sonnet-5-5`), effort medium [the dispatch's own
   opening: a mechanical run whose results are predicted], and pastes:
   "Read and execute `records/cc/instructions/cc_instruction_pre_audit_run_2026_12_15.md`. Your first tool call must
   be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then
   follow the order it gives."
2. **Wait** for Claude Code's closing message. If it stops, give it no new instruction; take its closing message to
   step 3.
3. **Then: the user** selects Opus (`claude-opus-5-5`), effort medium [judgment: a check of commits against predictions
   already written down], starts a new Cowork session attached to `C:\s\MS`, and pastes:
   "C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section. Your first act is to stage that file with
   device_stage_files and read the staged copy with the Read tool; use no device shell before you have read it."
4. This session writes nothing further once this file and the dispatch are landed; it answers questions from what
   it has read.
