# Progress — the one current-state file (overwritten each time)

The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git. The full text before the consolidation of 2026-12-11
is `records/cowork/progress_full_before_consolidation_2026_12_11.md`.

**A new session's first act is `device_stage_files` on this file, then the Read tool; no device shell before it.**
**Never search the whole repository from the device shell** (`find .` or a `grep -r` from the root): use
`git ls-files | grep …`, `git grep` or a named folder. *When in Rome* is a nested clone: run `git` inside
`tools/dcml/when_in_rome`, and never redirect output into it.

## State (written by the session started 12:44 on 2026-12-11, `claude-opus-5-5`)

- **Chapter 4 of the measurement design is ratified** (the rulings log, 2026-12-11, 12:39, "A", with 11:30, 12:31,
  12:33 and 12:38, and the correction of 12:45).
- **Done by this session** [checked at the files]: the edit list
  `records/cowork/edit_lists/edit_list_measurement_design_chapter4_2026_12_11.md` (25 edits: the ruled wordings of
  §C4.3 into chapters 1 and 3, §0's row *pivot*, the six terms of §C4.1 moved to §0, staleness fixes (chapter 4's
  statuses among them), and owed fixes (a), (b), (d) and (f) of the former "Next" item 2), checked by tool (the applier on copies) and by a fresh reader; the
  dispatch `records/cc/instructions/cc_instruction_chapter4_application_2026_12_11.md`, which lands this step's files
  and applies the list in one run, checked the same way; the standing file's §3 and §4 item 3 brought up to date in
  place. Expected after the run: the specification file at blob `5afe1cc85332…` (214,018 bytes).
- **Found item (g), settled by the list:** OI-179's row gets a dated note (the row stays verbatim: the register check
  requires it). Principle #21 carries no count (`docs/rules/guiding_principles.md` line 143), so its half of (g) was a
  misreading in this file and nothing there is changed.
- **Errors of this session** (the user's addendum of 2026-12-05, part B): none of the seven degradation tells counted [reading]. A slip against this file's rule: a `grep -r` from the
  repository root in the device shell (it timed out; nothing was written); and a scratch
  listing written at the repository root by a redirect, moved to `scratch_artifacts/cowork_land_table_2026_12_11.txt`
  (deleting is not allowed in the device shell). Caught by the fresh reader and corrected
  before landing: the specification banner's algorithm sentence first worded as an exception to *"changes no
  algorithm"* rather than in the log's *"bears on"*; wrong act numbers in the edit list's §1; *"two different
  readings"* where chapter 4 has concurrent analyses; chapter 4's *Status* lines and two sentences of §C4.3's note
  missed as stale; two dispatch wordings (the stop rule without its exceptions, act 3's copy).
- **Sorting work done** (wave 11). Next free item number: **N-305**. Current files (SHA-256 prefixes): sorting file
  `9a0549f063a2c2c4…`; ledger `de18c6b7fc70f0b1…` (459 entries); edit list `reading_pass/research_edit_list_2026_12_10.md`
  `3f59ba836abecd1d…`; applier form `bb8d6c1a6d7da94a…`; hand decisions `4805aa3582f41327…`; measurement list
  `4382e0c0f365fb10…` with its chapter 5 file `aa0636d88c7edecc…`. Both lists' check records describe earlier versions.
- **Found, not settled** [checked unless marked]: (a) the sorting file's Counts section does not match a count of each
  batch's `| N-` rows. (c) Batch 10's finding 2 waits on P-X0's frozen specification. (d) Batch 6's row of the Flexible
  Harmonic Chorale Annotations against the corpus-discovery review's line 58. (e) Ruling 1's hidden-offer clause met for
  20 of Batch 15 part 4's 21 records [reading]. (f) Wave 5, passed on [relayed]. Q8's plan step against the standing
  file's §6. (h) *When in Rome* holds Tymoczko's analyses of 51 Mozart movements beside DCML's.
- **Staleness in rows, for the edit list** [checked]: rows citing `CLAUDE.md` for texts now in `docs/rules/`; shifted
  line numbers of cited L2 and L3 statements.
- **Offered to the user, not yet put:** a follow-up question to Academia (test annotations seen by a language model);
  OQ-L2-20 for Academia too.
- **Not landed, and not landed by the dispatch:** `scratch_artifacts/recheck_wave_kit/`, `scratch_artifacts/recheck_packets/`,
  `scratch_artifacts/routing_check_2026_12_10/` (159 files; `reading_pass/research_sorting.md` cites them; the
  research-lines dispatch kept `scratch_artifacts/` out, and this one follows it); the untracked
  `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`.
- **The standing lighter applier-run instruction is stale** [checked]: its act 2 names four tools the guard holds as
  historical records (the standing file §2 item 8), and it lacks the regeneration rule (§4, Owed item 6). Until it is
  corrected, an applier run goes by a dispatch of its own, as this step's does.
- `tools/audit/claude_md_finer_archive.json` shows as modified in `git status` at its committed blob; not touched.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.

## The step in hand

Chapter 4's adopted wordings are in a checked edit list; Claude Code lands this step's files and applies it. Then
chapter 5 (elaborations, cadences, phrases).

## Next

1. **Now:** Claude Code runs `records/cc/instructions/cc_instruction_chapter4_application_2026_12_11.md` (Sonnet,
   effort medium).
2. **Then, in a new Cowork session:** verify that run at the git objects (its report; commits Z1, Z2 and, if made, Z3;
   the four target files at the blobs its act 2 predicts; act 3's guard comparison) and record what it found here; then
   derive **chapter 5** of the measurement design (elaborations, cadences, phrases), under the phase's standing reads
   (the rulings log, 2026-12-09, 09:33). Model: Opus 5.5 (`claude-opus-5-5`), **effort high** (a derivation of
   specification statements, the same kind of work as chapter 4).
3. **Owed to the next dispatch that edits specification text** (fixed without asking, ruling of 2026-09-22): British
   spellings in the specification files, each site judged (quoted titles keep their spelling), and whether OI-229
   covers spelling; "the lines Z2 inserted" could not be located.
4. **Carried:** the standing file's §4 and its Owed list (items 4, 6, 11, 14 and 15 among them); Owed item 7 with
   Academia's rows MD3-Q1-C31 to C48, MD3-Q2-C24 and M-S23 (c); the audit questions §C1.5, §C2.5, §C3.5 and §C4.5's
   A12; the reserved-word finding on chapters 1 and 2 (`docs/rules/conventions.md` lines 49 to 74), with Owed item 11,
   now also chapters 3 and 4's *figure* and *interval* (one word to be chosen for the whole file); OQ-M6 to OQ-M8.

## Who does what

1. **Next: Claude Code**, Sonnet (`claude-sonnet-5-5`), effort medium, started by the user with the opening line of the
   ruling of 2026-10-26 on the dispatch above. The session started 12:44 gives the user that line. No Cowork session
   runs while it runs.
2. **After its closing message: a new Cowork session**, Opus 5.5 (`claude-opus-5-5`), effort high, `C:\s\MS` connected
   (writable) and `C:\s\ms-antigravity` (read only), started on this file: "Next" item 2.
3. Earlier sessions are read only; the session started 12:44 is read only once it has handed the dispatch over.
