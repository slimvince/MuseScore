# Progress — the one current-state file (overwritten each time)

The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git. The full text before the consolidation of 2026-12-11
is `records/cowork/progress_full_before_consolidation_2026_12_11.md`.

**A new session's first act is `device_stage_files` on this file, then the Read tool; no device shell before it.**
**Working-tree files are read as staged copies through the Read tool, never with `cat`, `sed`, `grep` or `wc` in either
shell** (`docs/rules/conventions.md` lines 371 to 412). The device shell is for git object queries (`git hash-object`,
`git rev-parse`, `git grep` on `HEAD`) and for running scripts. *When in Rome* is a nested clone under
`tools/dcml/when_in_rome` (its `HEAD` `aa7539f1cf`): list it with `device_list_dir`.

## State (written by the session started 21:20 on 2026-12-11, `claude-opus-5-5`)

- **Written and checked, not yet run:** the edit list
  `records/cowork/edit_lists/edit_list_measurement_design_chapter5_portion2_2026_12_11.md` (22 edits: OQ-M13's L3 act
  of 19:32 and 21:01 into the L3 file, the second portion's eight terms into §0 in seven rows, staleness fixes), checked
  by a fresh reader whose findings are recorded and applied in its §1 item 8, and by the applier on copies (expected
  blobs in its H4); and the dispatch `records/cc/instructions/cc_instruction_chapter5_portion2_application_2026_12_11.md`,
  which lands this step's files, applies the list and runs the owed census.
- **The census owed before any figure rests on M-S47 to M-S51** is the script
  `records/cowork/measurement_design_ch5/census_tavern_pairs_chorales.py` (new; git objects only; stamps the clone's
  commit; `Tests` left out), run by the dispatch into `census_tavern_pairs_chorales_2026_12_11.tsv` beside it. This
  session ran it once to predict the output's blob; its figures are **not yet read into the specification**: that is
  item 1 below. Its part 4 reproduces the earlier census's `||` and `Form:` totals less the two `Tests` files [checked].
- **The falsifier clause of L3-S11** stands in the edit list as Edit 7, recorded as included; the user may drop it
  before the run (the rulings log, 21:01).
- **Rewritten in place by this session, landed by the run:** this file; the standing file's §3 (the three L3 rulings of
  19:32, 21:01 and 21:05 named) and its plan item 3 (stale "Next in the phase").
- **Errors of this session, classed:** one of completeness, caught by the fresh reader before landing: a first draft of
  the edit list left the file's banner, chapter 5's banner, M-S49's heading, three L3 line citations that the L3 edits
  shift, and L3's §1 item 2 stale, and three §0 rows short of their statements' conditions. One of the reader's own
  (a line shift counted as five, read at the file as six) was caught at the file. The census script's first form called
  git once per file and timed out on the computer; rewritten to one batch read before any output was used.
- **Guard state** [from the former state, unchanged]: `gen_evidence_pin_membership.py --check` FAILS ("STALE vs the
  derivation"); summary 62 passing, 14 failing; `gen_derivation_boot_pack.py --check` passes with a changed stdout;
  `gen_retirement_caller_check.py --check` keeps its `KeyError`. None traced; not caused by a run.
- **Carried:** the sorting work (wave 11, next item N-305; SHA-256 prefixes in git at `744b611fa5`'s version of this
  file); found-not-settled items (a), (c) to (f), (h); offered to the user, not put: an Academia question on test
  annotations seen by a language model, OQ-L2-20; not landed: `scratch_artifacts/`, the untracked `-1.md` instruction and
  `bwv1049_03_presto.mscx`; `tools/audit/claude_md_finer_archive.json` modified, never staged.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.

## The step in hand

Chapter 5's second portion: ratified; edit list and dispatch written and checked; the Claude Code run not yet made.

## Next

1. **A new Cowork session, after the Claude Code run:** verify the run at the git objects (the commits, the two files at
   the edit list's H4 after-blobs, the census output at the dispatch's predicted blob, the report read in full, the
   guard comparison). Then read the census output and place it: M-S50 (f)'s TAVERN reading on all 27 pairs (the two
   classes of `Form:` line, and where the two files' `||` and `Form:` positions differ), BCMH's `||` per source for
   M-S51 (d), and the stamped totals in §C5.13; fix the staleness this leaves (§C5.18's *Not yet done*; the standing
   file §3's blob for the L3 file), a documentation-only list landed by the next run. If a figure contradicts a ratified
   reading, it goes to the user. Model: Opus 5.5 (`claude-opus-5-5`), effort high (judging whether counts bear out a
   ratified reading).
2. **Then:** the DCML vocabulary for L3 owed by the 21:05 ruling (six types written from the DCML reference under
   L3-S17's rules R1 to R6), its own surface, ruling and edit list; and chapter 5's third portion (harmonic rhythm,
   calibration; Academia's question 5). Which first is to be judged against the plan.
3. **Academia's unrequested research of 2026-12-11** (`C:\s\ms-antigravity\academia_extra_research_2026-12-11\`, six
   folders, not read by any session; the user has not judged it): route it as Batch 33 of
   `reading_pass/research_sorting.md` by the procedure of Batches 29 to 32, before the third portion is derived.
   Placement judged from folder names only [reading]: benchmark size → M-S18 (d) and the third portion; cross-format
   label differences and the label crosswalk → M-S34's pairs; deceptive chord examples → M-S49 and OQ-L3-14; modal
   scoring rules → M-S7, M-S8; musicXml stress cases → the build phase's tests.
4. **Owed, a step of its own:** British spellings in the specification files, each site judged, and whether OI-229
   covers spelling.
5. **Carried:** the standing file's §4 and its Owed list; Owed item 7 with Academia's rows; the audit questions §C1.5,
   §C2.5, §C3.5, §C4.5's A12, §C5.5, §C5.11 and §C5.17; the reserved-word finding on chapters 1 to 4; OQ-M6 to OQ-M12
   and OQ-M14 to OQ-M19; L3-S8's defense (*"phrase-end candidates"*), judged not stale by the edit list's §1 item 6.

## Who does what

1. **Now: the user** hands the dispatch to Claude Code (Sonnet 5.5, effort medium), with the opening line the session
   started 21:20 gives in its closing message. Nothing else goes to Claude Code.
2. **After Claude Code's closing message:** the user starts a new Cowork session, Opus 5.5, effort high, with `C:\s\MS`
   connected (writable), and pastes: "C:\s\MS\records\cowork\progress.md: do item 1 of its "Next" section, and continue
   as it says. Your first act is to stage that file with device_stage_files and read the staged copy with the Read tool;
   use no device shell before you have read it."
3. The session started 21:20 is read only once this file is landed.
