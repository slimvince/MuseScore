# Progress — the one current-state file (overwritten each time)

The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git. The full text before the consolidation of 2026-12-11
is `records/cowork/progress_full_before_consolidation_2026_12_11.md`.

**A new session's first act is `device_stage_files` on this file, then the Read tool; no device shell before it.**
**Working-tree files are read as staged copies through the Read tool, never with `cat`, `sed`, `grep`, `wc`, `awk`,
`head`, `tail` or `diff` in either shell, container copies included** (`docs/rules/conventions.md` lines 371 to 412).
The device shell is for git object queries (`git hash-object`, `git rev-parse`, `git cat-file`, `git ls-tree`, `git show
<hash>:<path>`, `git grep` on `HEAD`, `git diff <blob> <blob>`), `git ls-files -m` and `git ls-files -o` (neither leaves
a lock), `stat` for the session-start comparison, and running scripts. **No `git status` in any form and no `git diff`
of the whole tree there.** The device has no scratch folder: a file the shell writes goes beside the records it serves.
**A line range or a count put into a reader's brief is read at its object first, never estimated.** A file given to a
subagent is staged first and given by its staged path. Edit on a container copy with the Edit tool, land with
`device_commit_files` guarded by the device file's modification time, prove by `git hash-object` on both sides. Do not
list the repository's root folder (a very long listing); read a modification time with a one-line Python `os.stat` in
the device shell.

## State (the session started 21:42 on 2026-12-13, `claude-opus-5-5`)

- **Done this session:** the edit list for chapter 6's comparisons portion (the rulings log, 2026-12-13, 21:40),
  `records/cowork/edit_lists/edit_list_measurement_design_chapter6_portion2_2026_12_13.md`, blob `2ec37f3e08…`: 7 edits
  to the measurement-design specification (the banner's clause *RATIFIED*, range §C6.7 to §C6.11, former wording kept;
  the status lines of M-S65 to M-S69; a sentence at §C6.12's close). Start blob `cccad32365…` [checked on the device];
  expected blob after `c9fc3b3518…` [checked: the applier on a copy, every check true]. Not given to a fresh reader;
  why, and the words this side wrote, are in the list's banner and §1 item 2. And its dispatch,
  `records/cc/instructions/cc_instruction_chapter6_portion2_application_2026_12_13.md`, modeled act for act on the first
  portion's checked dispatch. The standing file §4 item 3 brought up to date (a staleness fix). The evidence-pin check
  exits 0 with the rulings log as on disk [checked on the device].
- **Git** [checked at this session's start]: `master` and `origin/master` both at `87bb8eef2e…`; unchanged.
- **Not yet in git** (all landed by the dispatch's act 1): this file, the standing file, the measurement-design file,
  the rulings log, the comparisons portion's surface and its 16 readers' records in
  `records/cowork/measurement_design_ch6/`, the edit list, the dispatch.
- **To the next gathered specification-edit run** (unchanged): M-S62 (e) cites *"line 121"* for the paragraph before §0
  on candidate parallel methods, which is line 133 at blob `cccad32365…` [relayed]; the earlier report's findings (1)
  *log score* lacking its introduction, (2) *figure* in the numerical sense in M-S59 (c) and M-S33 (c); F1 of the
  chapter-5 run; and the chapter-6 report's §9 finding (two passages that still speak of M-S64 (b)'s choice as open,
  at blob `cccad32365…` lines 5597 to 5598 and 6073 to 6074 [checked]; after the edit list they move down by 2).
- **Observed, not touched:** `git ls-files -m` lists `tools/audit/claude_md_finer_archive.json`, whose
  `git hash-object` equals its blob at `HEAD` (`1df4f20771…`).
- **Errors of this session, classed:** two. (1) Caught before landing: the edit list's §1 item 4 first stated a search
  result narrower than the search showed (it left out the status lines and two other uses of *surface*); corrected.
  (2) A breach of the read rule above: the applier's result on a container copy was compared with the staged copy of
  the specification by the shell's `diff`, not by a script, and later this file's size was read with `wc` on its
  container copy; neither result is affected (the dispatch was compared with its model by a Python script). Neither
  error is one of the seven degradation tells; none counted.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- The session started 21:42: the three files equal those sizes and the modification times of the first portion's
  list's H3 [checked: `os.stat` on the device, about 21:45]; none read.

## Next

1. **Claude Code runs the dispatch** (see *Who does what*). Its run lands the files above, applies the 7 edits, runs the
   guard at start and end, and writes its report
   `records/cc/reports/cc_report_chapter6_portion2_application_2026_12_13.md`.
2. **The next Cowork session verifies that run at the git objects** (route C, the standing file §2 item 3): the
   specification at blob `c9fc3b3518…` in the application commit's tree, the landed files at the blobs of the
   dispatch's §2 check 6, the report read in full and every finding in it judged. Then **the voice-leading portion**
   (§C6.1's third bullet; its literature question goes to Academia at its start). The L3 gaps of OQ-M26 (1), (2) and
   OQ-M27 are owed as an L3 act with its own surface (Owed item 16); the user places when.
3. **The next gathered specification-edit run** takes the findings listed under *State*, with the standing file's
   Owed items 4 and 11.

## Who does what

1. **Now: the user hands the dispatch to Claude Code.** Start a new Claude Code session in `C:\s\MS`, model
   `claude-sonnet-5-5`, effort medium (a mechanical run whose results are predicted in the dispatch). Paste exactly:
   "Read and execute `records/cc/instructions/cc_instruction_chapter6_portion2_application_2026_12_13.md`. Your first
   tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel
   with it. Then follow the order it gives."
2. **Wait** for Claude Code's closing message. While it runs, start no Cowork session on this repository and touch no
   file it names. If it stops, start a new Cowork session as in step 3 and paste its stop message after the line.
3. **Then: the user** starts a new Cowork session, model `claude-opus-5-5`, effort high [judgment, not measured: after
   the verification the sitting begins a derivation, the voice-leading portion]. Connect `C:\s\MS` writable. Paste:
   "C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section, and continue as it says. Your first act is to
   stage that file with device_stage_files and read the staged copy with the Read tool; use no device shell before you
   have read it."
4. The session started 21:42 writes nothing further once the dispatch is landed on the device; it answers questions
   from what it has read.
