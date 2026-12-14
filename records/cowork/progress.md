# Progress — the one current-state file (overwritten each time)

The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git. The full text before the consolidation of 2026-12-11
is `records/cowork/progress_full_before_consolidation_2026_12_11.md`.

**A new session's first act is `device_stage_files` on this file, then the Read tool; no device shell before it.**
**Working-tree files are read as staged copies through the Read tool, never with `cat`, `sed`, `grep`, `wc`, `awk`,
`head`, `tail` or `diff` in either shell, container copies included** (`docs/rules/conventions.md` lines 371 to 412).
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

## State (session of 2026-12-14 from 16:58, `claude-opus-5-5`)

- **At this session's start** [checked on the device]: `HEAD`, `master` and `origin/master` all `cc777dede6…`; the
  two specifications and the axis file at the blobs the last run left (`66abc12865…`, `c80bbd25c4…`, `81b9b90e6c…`).
- **The gathered specification-edit run is split in two** (capacity judged out loud, the standing file §1 item 5):
  the first list takes only what needs no new words; the second takes what needs words or a judgment.
- **Written and checked, not yet run:** the first list,
  `records/cowork/edit_lists/edit_list_gathered_specification_fixes_first_2026_12_14.md` (3 edits: M-S62 (e)'s
  *"line 121"* made *"line 113"*; §C6.13's nine split paragraphs re-wrapped, words unchanged, finding (a) of the
  voice-leading run, one place not two; the L2 banner's bare *part* made *portion*, Owed item 11 (A)); the move script
  `records/cowork/edit_lists/move_checking_records_out_of_measurement_design_2026_12_14.py` (the ruling of 16:56;
  tested on a copy: proof passes, a second run refuses); and the dispatch
  `records/cc/instructions/cc_instruction_gathered_specification_fixes_first_run_2026_12_14.md`, which lands the
  files below, applies the MP-3 list, then the first list, then runs the move. Every expected blob in it was computed
  by running the applier and the move script on copies [checked by tool].
- **Discarded under #10** (the first list's §1 item 5): the chapter-6 report's §9 finding; neither passage misleads a
  builder, and one moves out with the checking records. The user may reopen it.
- **Moved to the standing file's Owed item 17:** the two findings on `gen_retirement_caller_check.py --check` (tool
  fixes). Owed item 11 brought up to date.
- **For the second gathered list** (each from the progress file at commit `474b2bc358`, bullet *Carried, unchanged*,
  unless named): Owed item 4 (six wordings wider than their papers; page checks first); Owed item 11 (B), at least 51
  lines of the L2 file by a pattern search, scope to settle; *log score* lacking its introduction (the chapter 5
  third-portion report §8 item 1; whether M-S55 (e) carries it is unchecked); *figure* in M-S59 (c) and M-S33 (c)
  (same report, item 2; 302 lines of the file hold the word; OI-229); F1: M-S49 (d) cites the L3 file's lines 787 to
  796 for R3 to R5 [relayed: now 795 to 804], and M-S49 (e) 2 cites its line 848 for the *Subdominant half cadence*
  row, now 859 [checked: `git grep` on `HEAD`], (e) 1's lines 1659 to 1661 not checked; M-S48 (a)'s ambiguous
  clause; *1̂* against *^1* (F2); F3, no *Defense* line beside L3-S17's DCML entry; *side A*/*side B* undefined (first
  use then line 3476 [relayed]); *block* for lines between two `||`; the L2 terms table's wording of an applied
  chord's degree.
  F1 and F3 both touch line citations into the L3 file, so they go together. The same bullet also carried items not
  meant for this list (its surface's §8 open points; Batch 34's six handed-on points; found-not-settled items (a), (c)
  to (f), (h); an offered Academia question), which later versions also dropped; whether each was settled is not
  checked.
- **Not yet committed** (landed by the dispatch's act 1): this file, the standing file, the rulings log,
  `docs/rules/conventions.md`, `CLAUDE.md`, the first list, the move script and the dispatch.
- **Observed, not touched:** `tools/audit/claude_md_finer_archive.json` listed as modified (equal to its committed
  blob `1df4f20771…`); about 400 untracked paths outside the record folders.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- At this session's start (16:58) the three files equaled those sizes and the modification times 1795856653,
  1796750283, 1796597307 [checked: `stat` on the device]; none read.
- **Errors of this session, classed:** no tell counted. Slips against this file's shell rule, none reading a
  working-tree file: `sed`, `head` and `tail` used on `git show` and `git log` output; one `git log --find-object`
  timed out. Two tools run with a `--check` they do not take (usage errors, nothing changed).

## Next

1. **Claude Code runs the dispatch** (see *Who does what*).
2. **Then a new Cowork session** verifies that run at the git objects (route C): the four commits it predicts, the
   blobs of the three specifications and the six record files, and the report read in full. It brings the standing
   file's §3 and §4 item 3 up to date (MP-3 entered), then writes the second gathered list from the items above,
   putting any new wording to the user first (the standing file §2 item 5).
3. The L3 gaps of OQ-M26 (1), (2) and OQ-M27 are owed as an L3 act with its own surface (Owed item 16); the user places
   when.

## Who does what

1. **Now: the user** gives Claude Code (Sonnet, `claude-sonnet-5-5`, effort medium) this line, alone:
   "Read and execute `records/cc/instructions/cc_instruction_gathered_specification_fixes_first_run_2026_12_14.md`.
   Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read
   in parallel with it. Then follow the order it gives." Wait for its closing message. Do not start a Cowork session
   while it runs.
2. **Then the user** starts a new Cowork session on Opus (`claude-opus-5-5`), effort high [judgment, not measured: it
   verifies a run and then judges items that need words], attached to `C:\s\MS`, and pastes:
   "C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section. Your first act is to stage that file with
   device_stage_files and read the staged copy with the Read tool; use no device shell before you have read it."
3. A session that hands over writes nothing further once this file is landed; it answers questions from what it
   has read.
