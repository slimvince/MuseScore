# Progress — the one current-state file (replaces the numbered handoff entries; overwritten each time)

The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git.

## State (2026-12-09, written by the Cowork sitting that verified the landing run of `a6751007a0` and routed Academia's chapter 1 answers)

- **The landing run of 2026-12-09 (fourth) is verified at the git objects.** Commits `a6751007a0` (the landing) and
  `7b6f09a3df` (the report) each recompute to their own hash, in one parent chain from the start commit `b077755083`,
  subjects as the instruction gives them. The landing commit changes exactly `records/cowork/progress.md` and
  `reading_pass/academia_question_queue.md`; the report commit the report alone; neither touches `tools/`. No
  regeneration commit and no end-state commit: `tools/audit/guard_state.json` on disk is blob `b9b74ce522…`, unchanged
  (the fourth run to meet Owed item 15). The landed progress file and the report equal their committed blobs on disk
  (`blobhash.py`); the queue file was changed after the landing by the user (below). `refs/heads/master` and
  `refs/remotes/origin/master` both read `7b6f09a3df…` (local refs; GitHub not read). The report was read in full; it
  agrees with the objects, with one slip of no consequence: it calls `progress.md` "98 lines", and the landed blob has
  85 line feeds (the report's own stat line gives 98 as that file's changed-line count, which was not checked here).
- **Academia's four answers are routed: Batch 29 of `reading_pass/research_sorting.md`.** 161 claim rows, all parsed;
  the 62 saved sources match Academia's manifest checksums; all 92 quoted sentences are in their sources word for word
  (script established by a negative test and two reads by eye); the two table citations and seven metadata counts
  were recomputed and agree. No answer contradicts a ruled grading convention. Three points are recorded there for
  chapter 1 [reading]: (a) the DCML documentation writes Lydian and Mixolydian pieces under the same-tonic major key;
  (b) RomanText has no separate global key, which bears on convention 3's global-key column for *When in Rome*; (c) the
  nearest published practice for grading modes keeps the tonic, while convention 2 maps the five exotic modes to their
  parent collection's minor key; these cover different modes and do not conflict, but chapter 1 states the mapping for
  every mode with its defense.
- **The queue file:** the user had moved the chapter 1 questions under *Sent* without a date; this sitting added the
  sent date and the routing pointer (a staleness fix).
- **Chapter 1 was judged not to fit this sitting and was not begun** (see *The step in hand*).
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- **This sitting wrote three files to the disk, not yet in git:** this file, `reading_pass/research_sorting.md` and
  `reading_pass/academia_question_queue.md` (all modified). The landing run lands them.
- The sitting ran on `claude-opus-5-5`. Container-side only: `gitobj.py`, `treediff.py`, `blobout.py`, `blobhash.py`
  with `python3 -I`, pdftotext and `python3 -I` scripts on staged copies. No device-shell call was made.

## The step in hand and its progress

The measurement-design phase: its standing reads and its cut are ruled; no chapter is written yet. Chapter 1 (the
ground truth) now has its independent sources: Academia's answers, routed in Batch 29, at
`C:\s\ms-antigravity\academia_chat_2026_12_09\` (the four `md-ch1-question-*-claims.md` files and the source archive,
whose `sources/` folder holds every cited file). One sitting derives chapter 1 under the standing-reads ruling "A": it
reads the ten ruled grading conventions (`docs/rules/gate_and_preset_policy.md` lines 175 to 313) and the independent
sources first (the answers, each claim checked at its saved source where a statement rests on it;
`EMPIRICAL_FINDINGS_LEDGER.md`), writes its statements and their defense, and only then opens the rest of today's
measurement design and compares, each difference a finding for the user. Its other reads are the standing-reads
surface's §1 (the phase definition's §3.5 and §3.8 at lines 326 to 347 and 385 to 394; `docs/score_inventory.md` at the
corpora concerned; `cowork_design_doc_template.md` and `docs/rules/conventions.md`). The new specification file's name
and form are that sitting's to propose with chapter 1. Batch 29's three points for chapter 1 are among its inputs.
**Why not this sitting:** the verification and the routing used most of its context; a derivation whose every
statement is checked at its source, followed by the comparison, would run past what it could carry safely.

## Next

1. **Claude Code, model Sonnet,** runs the standing landing run,
   `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`. Expected landing set: this file,
   `reading_pass/research_sorting.md` and `reading_pass/academia_question_queue.md` (each modified). Expected and not a
   STOP: the end-state guard run may again reproduce the committed `guard_state.json`, so that no end-state commit
   exists (Owed item 15).
2. **Then a new Cowork sitting, model `claude-opus-5-5`, with `C:\s\MS` and `C:\s\ms-antigravity` connected:** verifies
   item 1's landing at the git objects, then derives chapter 1 as *The step in hand* says; if, after the verification,
   it judges chapter 1 will not fit, it says so and hands over before beginning. Its first message states the model it
   runs on; if that is not `claude-opus-5-5`, it says so before any work.
3. **Carried:** the standing file's §4 and its Owed list, items 14 and 15 among them.

## Who does what

Now, in this order:

1. Open ONE NEW Claude Code session in `C:\s\MS`. **Choose the model `claude-sonnet-5-5` in the model picker before
   you paste anything.** Then paste:

   ```
   Read and execute `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
   ```

2. Wait for its closing message. Do not change any file in `C:\s\MS` while it runs.
3. Connect BOTH `C:\s\MS` and `C:\s\ms-antigravity` to ONE NEW Cowork session. **Choose the model `claude-opus-5-5`
   in the model picker before you paste anything.** Then paste:

   ```
   Read and follow C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section. Make the device-info call first. Allowed in the container on staged copies: read-only searches; tools\audit\stretch_verify\gitobj.py, blobout.py, blobhash.py and treediff.py, run with python3 -I; pdftotext and python3 -I scripts for checking claims at their saved sources; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

This file is this session's handover. This Cowork session is read only from now on.
