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

## State (the session started 19:14 on 2026-12-13, `claude-opus-5-5`)

- **This session** [checked: `git hash-object` on the device after each landing]: wrote, checked and landed the edit
  list `records/cowork/edit_lists/edit_list_measurement_design_chapter6_portion1_2026_12_13.md` (blob `d9c57d9de9…`;
  12 edits, one file; checked by tool and by a fresh reader, its §1 item 7) and the Claude Code dispatch
  `records/cc/instructions/cc_instruction_chapter6_portion1_application_2026_12_13.md`. Applied by the applier on a
  copy, the list takes the measurement-design file from blob `c48d126e98…` to **`133f00f9fd…`** (648,441 bytes, 6,297
  line feeds). The list's §1 item 3 flags the words this side wrote where the ruling gave none (M-S64's heading, (b)'s
  lead-in, the premise, the §0 row, §C6.3, §C6.6). **Claude Code has not run the dispatch yet.**
- **Git** [checked]: `master` and `origin/master` both at `7d21ccb16f…`, unchanged by this session.
- **Not yet in git** (landed by the dispatch's act 1): this file, the standing file, the rulings log, the
  measurement-design file at `c48d126e98…`, the 24 files of `records/cowork/measurement_design_ch6/`, the surface, the
  edit list and the dispatch.
- **Unchanged from earlier entries:** the earlier report's findings (1) *log score* lacking its introduction, (2)
  *figure* in the numerical sense in M-S59 (c) and M-S33 (c), and F1 of the chapter-5 run wait for the next gathered
  specification-edit run.
- **Observed, not touched:** `git ls-files -m` lists `tools/audit/claude_md_finer_archive.json`, but `git hash-object`
  on it prints its blob at `HEAD`, `1df4f20771…` [checked]: its content is unchanged.
- **Errors of this session, recorded and classed:** (1) M-S64's new heading said *every sounding spelled pitch*
  without the pedal-point exception (b) states, an absolute wider than its rule; (2) the list's §1 claimed Edit 7
  points to the former-wording note, which it does not; both found by the fresh reader and corrected before landing.
  (3) Shell-rule slips, no file's content affected: a Python line count, `sed` and `diff` on container copies, the last
  two to make the reader's files. None is one of the seven degradation tells.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- The session started 19:14: the three files equal those sizes [checked: `os.stat` on the device, first act after this file]; none read.

## Next

1. **Verify the dispatch's run at the objects** (route C: the next writing sitting's first act). Read the report
   `records/cc/reports/cc_report_chapter6_portion1_application_2026_12_13.md` in full, as unverified. Then check at the
   git objects: Z1 holds the 31 paths of the dispatch's §2 check 6 at the blobs it lists; Z2 changes only the
   measurement-design file, to blob `133f00f9fd…`; `master` equals `origin/master`; and whether `guard_state.json` and
   `evidence_pin_membership.json` were committed, as the report says. Then fix in the standing file's §4 plan item 3 the
   line on chapter 6 (its first portion ratified 2026-12-13, 19:08, entered by commit Z2), a staleness fix.
2. **Chapter 6, the comparisons portion** (§C6.1 of the measurement-design file names it: the research compilation's
   empirical comparisons C0 to C7 and the sorting row N-139), then **the voice-leading portion** (its literature question
   goes to Academia at its start [reading: that one is needed]). The L3 gaps of OQ-M26 (1), (2) and OQ-M27 are owed as
   an L3 act with its own surface (Owed item 16); the user places when.
3. **The next gathered specification-edit run** takes the earlier report's findings (1) and (2) and F1, with the
   standing file's Owed items 4 and 11.

## Who does what

1. **Now: the user** hands the dispatch to Claude Code: a new Claude Code session, model `claude-sonnet-5-5`, effort
   medium (a mechanical run with every result predicted). Paste:
   "Read and execute `records/cc/instructions/cc_instruction_chapter6_portion1_application_2026_12_13.md`. Your first
   tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel
   with it. Then follow the order it gives."
   Wait for its closing message. Nothing is written under `records/cowork/` while it runs.
2. **After it: the user** starts a new Cowork session, model `claude-opus-5-5`, effort medium (verification at the
   objects and one staleness fix; no specification text is written). Connect `C:\s\MS` writable. Paste:
   "C:\s\MS\records\cowork\progress.md: do item 1 of its "Next" section, and continue as it says. Your first act is to
   stage that file with device_stage_files and read the staged copy with the Read tool; use no device shell before you
   have read it."
3. This session writes nothing further once the dispatch is on disk; it answers questions from what it has read.
