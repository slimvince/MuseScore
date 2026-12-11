# Progress — the one current-state file (overwritten each time)

The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git. The full text before the consolidation of 2026-12-11
is `records/cowork/progress_full_before_consolidation_2026_12_11.md`.

**A new session's first act is `device_stage_files` on this file, then the Read tool; no device shell before it.**
**Never search the whole repository from the device shell** (`find .` or a `grep -r` from the root): use
`git ls-files | grep …`, `git grep` or a named folder. *When in Rome* is a nested clone: run `git` inside
`tools/dcml/when_in_rome` (with `ls-files -z`: without it git quotes non-ASCII paths), and never redirect output into
it. `git status` over the whole tree times out in the device shell; use `git log`, `git rev-parse` and
`git hash-object` on named paths, or `git status --porcelain -uall -- <named folders>`.

## State (written by the session started 17:42 on 2026-12-11, `claude-opus-5-5`)

- **Chapters 1 to 4 of the measurement design, and chapter 5's first portion with the elaborations, are ratified**; the
  tip is `fdbce9ea8c` (`origin/master` the same) [checked at the session's start]. Chapter 5's remaining portions: (2)
  phrase ends, the cadence and its type, sections; (3) the harmonic rhythm and the calibration of the published
  uncertainty. Neither is written.
- **This session wrote and checked one Claude Code dispatch** ("Next" item 1 of the former state):
  `records/cc/instructions/cc_instruction_chapter5_portion1_application_2026_12_11.md`, with its edit list
  `records/cowork/edit_lists/edit_list_measurement_design_chapter5_portion1_2026_12_11.md` (11 edits). Edit 1 moves the
  fourteen terms of §C5.1 and §C5.7 to §0 in twelve rows, each meaning cut from the ratified statement it cites (the
  rulings log, 17:40); Edit 2 writes the sentence beneath OQ-L2-13 owed by the ruling of 17:39; Edits 3 to 10 are
  staleness fixes (the two term lists, M-S44 (f)'s "owed", the *Status* of M-S44 to M-S46, the file's head status,
  the banner's sentence on the widening of M-S20 (b) in the standing file §3's words, and M-S45 (a)'s "not yet
  ratified"). The applier, run on copies on
  the computer and in the container, gave the measurement-design file `b4d8b2b5b6…` and the L2 file `508b4e0d5d…`
  [checked]. A fresh reader checked the edit list; its findings were applied (the list's §1 item 6). The
  dispatch follows chapter 4's checked dispatch act for act, its values checked at the objects by this session.
- **British spellings ("Next" item 2 of the former state): judged out of scope of this dispatch.** More than a hundred
  sites in the five derived specification files; a site inside a quotation keeps its spelling, so each needs a judgment; whether OI-229 covers spelling is not checked. Carried as its own step ("Next" item 3).
- **Not yet in git** (lands with the dispatch's act 1) [checked: `git status --porcelain -uall` on the named folders]:
  modified, the specification file, `reading_pass/research_sorting.md` (Batch 32), `reading_pass/academia_question_queue.md`,
  the standing file, the rulings log and this file; untracked, the chapter 5 surface, `records/cowork/measurement_design_ch5/`
  (11 files; its `__pycache__/` is ignored), the edit list and the dispatch.
- **Errors of this session:** (1) the fresh reader was given the edit list before its expected blobs were filled in (it
  flagged it; answered); (2) a count of sites said to cover six files when the search covered five, and a claim on
  where those sites stand that was never counted (both corrected before landing); (3) the reason first written for
  Edits 6 to 8 (that *Settled as derived* means ratified) was not checked at the file, and was wrong (the reader found
  it; corrected). Two tells of the degradation rule (a count not derived; an assertion about an unexamined thing):
  handover at this verified stop.
- **Found, not settled (guard apparatus)** [carried]: (i) `gen_retirement_caller_check.py --check` fails (`KeyError:
  'cc_report_amendment_landing.md'`) in the committed guard state, its traceback carrying the shell's drive letter (the
  dispatch's act 3 asks whether that is the only difference); (ii) `gen_evidence_pin_membership.py --check` passes in
  the committed state and fails ("STALE vs the derivation") at the start of both runs of 2026-12-11, not examined;
  (iii) `gen_derivation_boot_pack.py --check` passes with stdout differing from the committed state.
- **Sorting work** (wave 11). Next free item number **N-305**. SHA-256 prefixes: sorting file `48eb4a1baa35e726…`;
  ledger `de18c6b7fc70f0b1…` (459 entries); edit list `3f59ba836abecd1d…`; applier form `bb8d6c1a6d7da94a…`; hand
  decisions `4805aa3582f41327…`; measurement list `4382e0c0f365fb10…`, its chapter 5 file `aa0636d88c7edecc…`.
- **Found, not settled** [carried]: (a) the sorting file's Counts section against a count of each batch's `| N-` rows.
  (c) Batch 10's finding 2 waits on P-X0's frozen specification. (d) Batch 6's Flexible Harmonic Chorale Annotations row
  against the corpus-discovery review's line 58. (e) Ruling 1's hidden-offer clause met for 20 of Batch 15 part 4's 21
  records [reading]. (f) Wave 5 [relayed]. Q8's plan step against the standing file's §6. (h) *When in Rome* holds
  Tymoczko's analyses of 51 Mozart movements beside DCML's. Rows citing `CLAUDE.md` for texts now in `docs/rules/`, and
  shifted line numbers of cited L2 and L3 statements (staleness, for an edit list).
- **Offered to the user, not yet put:** an Academia question on test annotations seen by a language model; OQ-L2-20.
- **Not landed:** `scratch_artifacts/`; the untracked
  `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` and
  `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`. The standing lighter applier-run instruction is stale
  (the standing file §2 item 8; §4 Owed item 6). `tools/audit/claude_md_finer_archive.json` is listed as modified,
  `git hash-object` giving its committed blob (`1df4f20771…`); never staged.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.


## The step in hand

Chapter 5's first portion and the elaborations: ratified and applied in the working tree; the dispatch that lands them
and applies the edit list is written and checked, not yet run.

## Next

1. **Now, the user:** hand the dispatch to Claude Code (see "Who does what").
2. **After Claude Code's closing message, a new Cowork session:** first verify the run at the git objects (its report
   `records/cc/reports/cc_report_chapter5_portion1_application_2026_12_11.md`; commits Z1 and Z2 on `origin/master`; the
   two target files at the blobs above; act 3's outcome, and whether the guard's one difference is the drive letter's
   case only); then derive chapter 5's second portion (phrase ends, the cadence and its type, sections), with
   Academia's answers routed in Batch 32 as its sources. Model: Opus 5.5 (`claude-opus-5-5`), effort high (derivation
   of specification text, each claim checked at its source).
3. **Owed, a step of its own** (fixed without asking, ruling of 2026-09-22): British spellings in the specification
   files, each site judged (quoted titles, quoted rulings and former wordings keep theirs), and whether OI-229 covers
   spelling. Fits a later dispatch that edits specification text.
4. **Carried:** the standing file's §4 and its Owed list (items 4, 6, 11, 14 and 15 among them); Owed item 7 with
   Academia's rows MD3-Q1-C31 to C48, MD3-Q2-C24 and M-S23 (c); the audit questions §C1.5, §C2.5, §C3.5, §C4.5's A12,
   §C5.5 and §C5.11; the reserved-word finding on chapters 1 to 4 (`docs/rules/conventions.md` lines 49 to 74), with
   Owed item 11, and *reconciliation notes* in §C5.7's banner; OQ-M6 to OQ-M12.

## Who does what

1. **Now: the user** gives Claude Code, on Sonnet 5.5 (`claude-sonnet-5-5`), effort medium, the dispatch's opening line
   (given by the session started 17:42 in its closing message), and waits for its closing message. The Cowork side
   touches no file the dispatch names while it runs.
2. **Then: a new Cowork session**, Opus 5.5, effort high, `C:\s\MS` connected (writable) and `C:\s\ms-antigravity`
   connected (read only), started on this file: "Next" item 2.
3. Earlier sessions are read only; the session started 17:42 is read only once this file is written.
