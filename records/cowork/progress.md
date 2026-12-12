# Progress — the one current-state file (overwritten each time)

The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git. The full text before the consolidation of 2026-12-11
is `records/cowork/progress_full_before_consolidation_2026_12_11.md`.

**A new session's first act is `device_stage_files` on this file, then the Read tool; no device shell before it.**
**Working-tree files are read as staged copies through the Read tool, never with `cat`, `sed`, `grep` or `wc` in either
shell** (`docs/rules/conventions.md` lines 371 to 412). The device shell is for git object queries (`git hash-object`,
`git rev-parse`, `git grep` on `HEAD`; not `git status`) and for running scripts. *When in Rome* is a nested clone under
`tools/dcml/when_in_rome` (its `HEAD` `aa7539f1cf`): list it with `device_list_dir`.

## State (written by the session started about 17:50 on 2026-12-12, `claude-opus-5-5`, at its handover)

- **Written and on disk, not committed:** the edit list
  `records/cowork/edit_lists/edit_list_l3_dcml_cadence_vocabulary_2026_12_12.md` (blob `0c4c10e7bd…`, proved by hash
  after the write) and the dispatch `records/cc/instructions/cc_instruction_l3_dcml_cadence_vocabulary_application_2026_12_12.md`.
  The list carries the ruling of 2026-12-12, 17:45: 12 applier edits, the surface's (1), (2) and (4) to (12). The
  applier, run on copies, applied all 12 with C1 to C4 true; expected blobs: L3 file `6b1d31e333…`, measurement-design
  file `e8e344089e…` [checked]. Tip unchanged: `4ee2f51e8a` [checked: `git rev-parse`].
- **Question 5 stands:** the 17:45 entry is the log's last; no correction [checked at the log].
- **The surface's edit (13)** (the standing file §3) and three staleness fixes there (line 161's blob pointer, line
  171, line 173's *"None changes …"*, the plan's lines 198 to 200) are the next Cowork sitting's, after it verifies the
  application commit; the texts are the list's §3, ready but for the commit hash. Why not the applier: the list's §1
  item 5 [reading, the user's to correct].
- **Found, documentation only** (the list's §1 item 6), to the next gathered specification-edit list: M-S48 (a)'s
  clause after the new semicolon reads ambiguously; the coined names are spelled with *1̂* in L3 and *^1* in M-S49 (c).
- **Errors of this session, classed.** (1) Against the read rule: `diff` and `sed -n` run once in the container on
  the applier's output copy of the L3 file, to view the changed passages; only that view rests on them, the applier's
  checks do not. (2) A build-script assertion named the surface's line 649 as 650; it failed before anything was
  written and was corrected. Neither is among the seven tells. No tell counted.
- **Guard state** [from the former state, not re-run]: `gen_evidence_pin_membership.py --check` FAILS ("STALE vs the
  derivation"); summary 62 passing, 14 failing; `gen_derivation_boot_pack.py --check` passes with a changed stdout;
  `gen_retirement_caller_check.py --check` keeps its `KeyError`. None traced; not caused by a run.
- **Carried:** the surface's §8 open points for the user; the report's two findings of 2026-12-12 (*side A*/*side B*
  undefined in the measurement-design file, first use line 3476; *block* for lines between two `||`) and the L2 terms
  table's wording of an applied chord's degree, to the next gathered list; *figure* for a reported value: OI-229. The
  sorting work (wave 11, next item N-305); found-not-settled items (a), (c) to (f), (h); offered, not put: an Academia
  question on test annotations seen by a language model, OQ-L2-20; the *right place, wrong type* breakdown; never
  landed: `scratch_artifacts/`, the untracked `-1.md` instruction, `bwv1049_03_presto.mscx`;
  `tools/audit/claude_md_finer_archive.json` modified, never staged.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.

## The step in hand

The application run by Claude Code (the dispatch above), then its verification.

## Next

1. **Verify the application at the git objects** (route C): the run's commits and pushes, the two files at the
   list's H4 after-blobs, the report read whole. Then enter the list's §3 in the standing file, with the commit
   verified, and say in this file that it waits for landing. Reads: the run's report; the list's §0 and §3; the
   standing file §3 and §4 item 3. Model `claude-opus-5-5`, effort medium (checks against predicted values, one
   documentation edit). Then item 2, judging its size out loud first.
2. **Academia's unrequested research of 2026-12-11** (`C:\s\ms-antigravity\academia_extra_research_2026-12-11\`, seven
   folders, unread; the user has not judged it): Batch 33 of `reading_pass/research_sorting.md`, by the procedure of
   Batches 29 to 32, before the third portion is derived. Placement from folder names only [reading]: benchmark size →
   M-S18 (d) and the third portion; label crosswalk → M-S34's pairs; deceptive chord examples → M-S49, OQ-L3-14; modal
   scoring → M-S7, M-S8; MusicXML stress cases → the build phase's tests; the jazz benchmark → chapter 1, #9, #21.
3. **Then:** chapter 5's third portion (harmonic rhythm, calibration; Academia's question 5).
4. **Owed, a step of its own:** the surface's §8 points for the user (R5's overtaken condition; which chords L2 may
   publish with an applied target; *none of this vocabulary's types* beside *no cadence*); British spellings in the
   specification files, each site judged, and whether OI-229 covers spelling.
5. **Carried:** the standing file's §4 and its Owed list; Owed item 7 with Academia's rows; the audit questions §C1.5,
   §C2.5, §C3.5, §C4.5's A12, §C5.5, §C5.11 and §C5.17; the reserved-word finding on chapters 1 to 4; OQ-M6 to OQ-M12
   and OQ-M14 to OQ-M19; L3-S8's defense, judged not stale (edit list of 2026-12-11, §1 item 6).

## Who does what

1. **Now: the user** hands the dispatch to Claude Code (Sonnet, effort medium) with the long opening line, and waits
   for its closing message. Nothing is written under `records/cowork/` meanwhile. This file is landed by the run.
2. **Then: the user** starts a new Cowork session (`claude-opus-5-5`, effort medium), `C:\s\MS` writable and
   `C:\s\ms-antigravity` connected, and pastes: "C:\s\MS\records\cowork\progress.md: do item 1 of its "Next" section,
   and continue as it says. Your first act is to stage that file with device_stage_files and read the staged copy with
   the Read tool; use no device shell before you have read it."
3. The session started about 17:50 on 2026-12-12 is read only once this file is landed.
