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

## State (the session started 14:38 on 2026-12-14, `claude-opus-5-5`)

- **The ratification surface of chapter 6's voice-leading portion** is read whole by this session:
  `ratification_surfaces/cowork_measurement_design_chapter6_portion3_ratification_surface_2026_12_14.md` (blob
  `3e1e933540…`), checked by one fresh reader (its findings file
  `records/cowork/measurement_design_ch6/ch6_portion3_surface_reader_findings_2026_12_14.md`, blob `34d24eca27…`).
  **Its four questions are not put yet**: (1) OQ-M32, widen the interim's grading half to the two lists' classes;
  (2) the last reader's T6, whether the identification has failed; (3) T9, whether fifteen annotation files enter
  precision; (4) ratify the portion. None changes an algorithm of the analysis. The measurement-design file is unchanged
  at blob `fca4139a3d…`.
- **A landing run is handed to the user** (his word of 14:38: *"time to let cc commit and push"*):
  `records/cc/instructions/cc_instruction_landing_chapter6_portion3_records_2026_12_14.md`, for Claude Code on Sonnet.
  It lands this step's Cowork-side files and edits nothing. **While it runs, Cowork writes no file it names.** Its
  result is verified at the git objects before any ruling is recorded in the log.
- **Five working-method and documentation proposals** of an earlier session, checked against the record (the user's
  request of 14:38): `ratification_surfaces/cowork_five_working_method_proposals_check_2026_12_14.md`, also given in the
  chat. (2) the banner's former wordings removed, a rule already in force (§1 item 19 of the
  standing file; `CLAUDE.md` line 6), made without a question in the ratification edit list; (5) a sweep of the labels
  not proposed; (1) a stop rule for a reader loop, (3) the records of the checking moved out of the specification, and
  (4) the long passages of M-S74 (b) and §C6.13 split into lettered parts, each a real choice that changes no
  algorithm: their questions in the short form, one per turn, after question 4.
- **Errors of this session, classed:** two shell uses on working-tree files against the read rule above (`wc -c` on
  three instruction files, `cat … | wc -c` on the portion's records, `wc -c` on two container copies of its own, all
  for byte counts only); not among the seven
  tells.
- **No algorithm changed in the specifications yet**: MP-3's amendment is ruled and written in its edit list
  (`records/cowork/edit_lists/edit_list_axis_mp3_picker_threshold_2026_12_14.md`, blob `0465f1af89…`), not applied.
  The method currently decided is the standing file's section 3, MP-3 at its wording of 2026-12-06.
- **Git:** `master` and `origin/master` at `19188cb578…` [checked: `git rev-parse`, 14:40], before the landing run.
- **To the next gathered specification-edit run** (unchanged): the MP-3 edit list; M-S62 (e) cites *"line 121"* for the
  paragraph before §0 on candidate parallel methods, which is line 133 at blob `cccad32365…` [relayed]; the earlier
  report's findings (1) *log score* lacking its introduction, (2) *figure* in the numerical sense in M-S59 (c) and M-S33
  (c); F1 of the chapter-5 run; and the chapter-6 report's §9 finding (blob `c9fc3b3518…` lines 5599 to 5600 and 6075
  to 6076).
- **Observed, not touched:** `tools/audit/claude_md_finer_archive.json` listed as modified (its content equals HEAD's
  blob), and the untracked paths outside the record folders.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- At this session's start the three files equaled those sizes and the modification times 1795856653, 1796750283,
  1796597307 [checked: `os.stat` on the device]; none read.

## Next

1. **When the landing run has ended:** verify it at the git objects (the commits, `origin/master`, the landed blobs).
2. **Put the surface's four questions**, one per turn, each alone, in its order (§1 of the surface); record each answer
   in the rulings log as it comes. Where an answer calls for new wordings (Q1 A or D, Q2 C, Q3 B or C), write them and
   put them to the user before the edit list (the standing file §2 item 5). Then the edit list of the ratification
   (status lines of M-S70 to M-S74, the banner's clause, those wordings, and proposal (2)'s removal of the banner's
   former wordings).
3. **Then the three proposal questions** (1), (3), (4), one per turn, in the short form, from the check file above.
4. The L3 gaps of OQ-M26 (1), (2) and OQ-M27 are owed as an L3 act with its own surface (Owed item 16); the user places
   when.
5. **The next gathered specification-edit run** takes the edit list and findings listed under *State*, with the
   standing file's Owed items 4 and 11.

## Who does what

1. **Now: the user** hands the landing run to Claude Code, as this session's chat says.
2. This session continues with *Next* items 1 to 3.
