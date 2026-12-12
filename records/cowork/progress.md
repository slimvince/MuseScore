# Progress — the one current-state file (overwritten each time)

The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git. The full text before the consolidation of 2026-12-11
is `records/cowork/progress_full_before_consolidation_2026_12_11.md`.

**A new session's first act is `device_stage_files` on this file, then the Read tool; no device shell before it.**
**Working-tree files are read as staged copies through the Read tool, never with `cat`, `sed`, `grep` or `wc` in either
shell** (`docs/rules/conventions.md` lines 371 to 412). The device shell is for git object queries (`git hash-object`,
`git rev-parse`, `git grep` on `HEAD`) and for running scripts. *When in Rome* is a nested clone under
`tools/dcml/when_in_rome` (its `HEAD` `aa7539f1cf`): list it with `device_list_dir`.

## State (written by the session started 09:38 on 2026-12-12, `claude-opus-5-5`)

- **Verified at the objects:** the run of `records/cc/instructions/cc_instruction_chapter5_portion2_application_2026_12_11.md`.
  Commits `7a50bc0c57` (the Cowork files), `bc4610c2f1` (the edit list applied), `4c36321ea7` (the census) and
  `7b8cfa0461` (the report) on `master` and on the central repository; the two specification files at the edit list's
  H4 after-blobs; the census at its predicted blob `5382f855…`; the report read in full; `guard_state.json` unchanged at
  `1a675cb9…`. The report's finding on L3 line citations drifted by six: none found outside the three the list
  updated and dated records [checked: `git grep` on `7b8cfa0461`].
- **The census read and placed, the user consulted:** the counts did not bear out three descriptions written from K025
  (the two files of a TAVERN pair the same: 23 of 27 pairs; every block but the last closing at a `||`: 16 blocks per
  side not; one `Form:` line per phrase file: 1,110 per side against 1,060 phrases), and the folder holds four files that
  are not TAVERN. Put to the user in chat as changing no decision; his word *"continue"* (the rulings log, 2026-12-12,
  09:50). **Written and checked, not yet run:** the edit list
  `records/cowork/edit_lists/edit_list_measurement_design_chapter5_portion2_census_2026_12_12.md` (7 edits,
  documentation only, one file; checked by the applier on a copy, expected blob in its H4), the listing
  `records/cowork/measurement_design_ch5/listing_tavern_pairs_2026_12_12.txt` with its script `listing_tavern_pairs.py`,
  and the dispatch `records/cc/instructions/cc_instruction_chapter5_portion2_census_placement_2026_12_12.md`.
- **Rewritten in place by this session, landed by the run:** this file; the standing file's §3 (the L3 file's decided
  blob now `56c07cd70a…` at `bc4610c2f1`); the rulings log, its entry of 2026-12-12, 09:50 appended.
- **Found, not acted on, routed:** K501's held files name a theme and five variations where the TAVERN paper's Table 1
  lists 12 (to OQ-M7, in the edit list); BCMH's chorale 001 spine writes the fermata sign `;` on 3 of its 6 fermata
  chords' harmony labels, which M-S35 (d)'s pinned reading of the spines must state (in the edit list, M-S51 (d)).
- **Errors of this session, classed:** none found at landing [reading].
- **Guard state** [from the former state, unchanged by the last run]: `gen_evidence_pin_membership.py --check` FAILS
  ("STALE vs the derivation"); summary 62 passing, 14 failing; `gen_derivation_boot_pack.py --check` passes with a changed
  stdout; `gen_retirement_caller_check.py --check` keeps its `KeyError`. None traced; not caused by a run.
- **Carried:** the sorting work (wave 11, next item N-305; SHA-256 prefixes in git at `744b611fa5`'s version of this
  file); found-not-settled items (a), (c) to (f), (h); offered to the user, not put: an Academia question on test
  annotations seen by a language model, OQ-L2-20; not landed: `scratch_artifacts/`, the untracked `-1.md` instruction and
  `bwv1049_03_presto.mscx`; `tools/audit/claude_md_finer_archive.json` modified, never staged.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.

## The step in hand

Chapter 5's second portion: ratified, applied, census counted and placed in an edit list; the Claude Code run that
lands it not yet made.

## Next

1. **A new Cowork session, after the Claude Code run:** verify the run at the git objects (the commits on `master` and
   the central repository, the specification file at the edit list's H4 after-blob, the report read in full, the guard
   comparison). Then item 2. Model: Opus 5.5 (`claude-opus-5-5`), effort high (item 2 writes L3 wordings from a
   published reference).
2. **Then:** the DCML vocabulary for L3 owed by the ruling of 2026-12-11, 21:05 (six types written from the DCML
   reference under L3-S17's rules R1 to R6), its own surface, ruling and edit list; and chapter 5's third portion
   (harmonic rhythm, calibration; Academia's question 5). Which first is to be judged against the plan.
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
   and OQ-M14 to OQ-M19; L3-S8's defense (*"phrase-end candidates"*), judged not stale by the edit list of 2026-12-11's
   §1 item 6.

## Who does what

1. **Now: the user** hands the dispatch to Claude Code (Sonnet 5.5, effort medium), with the opening line the session
   started 09:38 on 2026-12-12 gives in its closing message. Nothing else goes to Claude Code.
2. **After Claude Code's closing message:** the user starts a new Cowork session, Opus 5.5, effort high, with `C:\s\MS`
   connected (writable), and pastes: "C:\s\MS\records\cowork\progress.md: do item 1 of its "Next" section, and continue
   as it says. Your first act is to stage that file with device_stage_files and read the staged copy with the Read tool;
   use no device shell before you have read it."
3. The session started 09:38 on 2026-12-12 is read only once this file is landed.
