# Progress — the one current-state file (overwritten each time)

The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git. The full text before the consolidation of 2026-12-11
is `records/cowork/progress_full_before_consolidation_2026_12_11.md`.

**A new session's first act is `device_stage_files` on this file, then the Read tool; no device shell before it.**
**Working-tree files are read as staged copies through the Read tool, never with `cat`, `sed`, `grep`, `wc`, `awk`,
`head`, `tail` or `diff` in either shell, container copies included** (`docs/rules/conventions.md` lines 375 to 416).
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

## State (session of 2026-12-14 from 21:37, `claude-opus-5-5`)

- **At this session's start** [checked on the device]: `HEAD`, `master` and `origin/master` all `2a059a730b…`; the
  three comparison files equal the values below; none read.
- **The second gathered list is written and checked** (`records/cowork/edit_lists/edit_list_gathered_specification_fixes_second_2026_12_14.md`,
  29 edits, all documentation, to `FRAMEWORK.md` and the L2 and measurement-design files). Ruled in this session:
  item 10, an applied chord's degree (the rulings log, 21:40, Edit 27); items 5 and 8, M-S48 (a)'s two mismatches and
  *side A*, *side B* (21:42, Edits 28 and 29). The applier on copies gave the list's H4 and H5 [checked by tool].
- **Its dispatch is written and checked:**
  `records/cc/instructions/cc_instruction_gathered_specification_fixes_second_run_2026_12_14.md` (Claude Code on
  Sonnet, effort medium). It lands the rulings log, the standing file, this file, the list and itself, applies the
  list, and runs the guard at start and end. Owed item 18 is not in it (the standing file says why).
- **Not yet committed:** the four records and the dispatch the run lands.
- **Observed, not touched:** `tools/audit/claude_md_finer_archive.json` listed as modified (`git ls-files -m`).
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- Their modification times at this session's start: 1795856653, 1796750283, 1796597307 [checked: `stat` on the
  device].
- **Errors of the session from 21:37, classed:** **two tells counted, wording ahead of the object**, both in the
  dispatch's *What the run can make stale* and both corrected at the objects before handover: (1) the boot pack's
  subjects *"recorded as spent"*, where only the L2 subject's entry was read; (2) four guard runs that *"read"*
  `FRAMEWORK.md`, where a name search was the only check. Found by the sweep for wide claims, as was a third, corrected
  in the list's banner (Edits 15 to 26 *"put to him in full"*). So the session hands over at this verified stop. Slips against this file's shell rule, none reading a
  working-tree file and nothing resting on them: `cut` on `git grep` output, `grep` on a `git ls-files` listing, `head` on the evidence-pin check's output, and `sed` printing the container copy of the list's banner. A
  print of `guard_state.json` from its git object printed far more than needed (cost only).

## Next

1. **Claude Code runs the dispatch above** (see *Who does what*).
2. **A new Cowork session verifies that run at the git objects (route C)**: each commit on its predicted parent, every
   blob the dispatch predicts at its commit and on disk, the report read in full; then brings the standing file up to
   date (§3 if needed, §4 item 3, Owed item 4 done).
3. Then the standing file's Owed item 19 (*figure*), its own step; and the L3 gaps of OQ-M26 (1), (2) and OQ-M27 as an
   L3 act with its own surface (Owed item 16), when the user places it.

## Who does what

1. **Now: the user** starts a new Claude Code session on Sonnet (`claude-sonnet-5-5`), effort medium [judgment: a
   mechanical run whose results are predicted], in `C:\s\MS`, and pastes:
   "Read and execute `records/cc/instructions/cc_instruction_gathered_specification_fixes_second_run_2026_12_14.md`.
   Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read
   in parallel with it. Then follow the order it gives."
   Then waits for its closing message. Nothing goes to a Cowork session while it runs.
2. **After it closes: the user** starts a new Cowork session on Opus (`claude-opus-5-5`), effort medium [judgment:
   verification at the objects against predicted values], attached to `C:\s\MS`, and pastes:
   "C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section. Your first act is to stage that file with
   device_stage_files and read the staged copy with the Read tool; use no device shell before you have read it."
3. This session writes nothing further once the user has acted on this handover; it answers questions from what it
   has read.
