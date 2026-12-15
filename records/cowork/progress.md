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

## State (session of 2026-12-15 from about 17:10, `claude-opus-5-5`)

- **The owed L3 act's edit list and its dispatch are written and checked.** The list
  `records/cowork/edit_lists/edit_list_l3_oq_m26_m27_2026_12_15.md` carries the surface's §5 items 1 to 16 as 18
  edits to the L3 file (edits 1 to 10, algorithm as L3's specification defines it) and the measurement-design file
  (edits 11 to 18: rules of the measurement and documentation), from their blobs at `e72d1a1b12` (`782e8290aa`,
  `d47c4f2c92`). Checked by tool: current texts cut by an asserting script; the applier run on copies gave
  `b4462a8d62` and `9a42c2a6d0` [checked]. Its §1 declares the form chosen (the L3 file's *(was: …)* and *(added; …)*
  parentheses; the date and time of each ruling for *<date of ruling>*; item 15's one sentence taken from the
  questions as ruled). Its §3 holds the surface's item 17 (the standing file's Owed item 16 marked done) and three
  staleness fixes of the standing file's §3, ready but for the application commit's hash.
- **The dispatch** `records/cc/instructions/cc_instruction_l3_oq_m26_m27_application_2026_12_15.md` (route C,
  following the checked dispatch of the second gathered run): lands this file, the rulings log, the surface,
  `reading_pass/research_sorting.md`, the list and itself; applies the list; guard runs at start and end, expected
  equal. Its blobs, the evidence-pin check, the size cap and the upstream check were run on the device [checked].
- **Found while deriving, carried, not decided:** L3-S30 does not state its classes beside an augmented sixth (the
  surface §4). The list's §3 (a) gives it a line in the standing file's Owed item 16.
- **Carried, unchanged:** `tools/audit/claude_md_finer_archive.json` is listed as modified (`git ls-files -m`), not
  touched. The user may delete `scratch_artifacts/fw_f978eba6f8.tmp_md`, `fw_7714418649.tmp_md`,
  `figure_run_gs_head.json`, `figure_run_gs_live.txt`, `figure_run_crlf_md.txt`, `figure_run_crlf_other.txt`,
  `figure_run_expected_blobs.txt`, `figure_run_sizecap.txt`, `figure_run_upstream.txt` and `figure_run_pin.txt`.
- **Owed, not placed:** the measurement-design file's citations of its own lines may be stale after the move of the
  checking records (the figure edit list's §3, `records/cowork/edit_lists/edit_list_reserved_word_figure_2026_12_14.md`; two re-pointed ones were found correct on 2026-12-15, the rest are not checked); the
  five register quotes (Owed item 20).
- **Not yet committed:** this file, the rulings log, the surface, `reading_pass/research_sorting.md`, the list and the
  dispatch; all six go with the dispatch's act 1.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- Their modification times at this session's start: 1795856653, 1796750283, 1796597307 [checked: `stat` on the
  device, unchanged].
- **Errors of this session, classed:** (1) a line number in the build script was one short (4489 for 4490); its
  assertion stopped the script, nothing was written. (2) Two declarations in the list's §1 item 4 named one edit too
  many and one kind of parenthesis too few; found on re-reading before landing and corrected. Degradation tells: none
  of the seven.

## Next

1. **The dispatch's run by Claude Code** (who does what, step 1).
2. **Verification at the git objects** of the run's commits against the dispatch's predictions (route C, its first act),
   then the list's §3 entered into the standing file in place, with the application commit's hash; the standing
   file, this file and any finding of the report go with the next Claude Code landing run.

## Who does what

1. **Now: the user** opens a new Claude Code session on Sonnet (`claude-sonnet-5-5`), effort medium [judgment: every
   result of the run is predicted; nothing is derived], in `C:\s\MS`, and pastes exactly: "Read and execute
   `records/cc/instructions/cc_instruction_l3_oq_m26_m27_application_2026_12_15.md`. Your first tool call must be one
   read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow
   the order it gives." Wait for its closing message. Do not start a Cowork session while it runs.
2. **Then: the user** starts a new Cowork session on Opus (`claude-opus-5-5`), effort medium [judgment: a
   verification against written predictions and four located edits whose words are given], attached to `C:\s\MS`, and
   pastes: "C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section. Your first act is to stage that file
   with device_stage_files and read the staged copy with the Read tool; use no device shell before you have read it."
   If the run stopped, paste its closing message after that line.
3. This session writes nothing further once this file is landed; it answers questions from what it has read.
