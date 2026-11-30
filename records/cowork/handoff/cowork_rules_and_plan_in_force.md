# The rules and the plan in force — the standing file of ruling 3 of 2026-11-27

> **What this file is.** The one place a Cowork sitting reads for the rules the handoff entries used to carry in their
> "rules in force" section, and for the plan of what comes next. It is updated in place. A sitting that changes a rule, or the plan, updates this file in the same
> act, and keeps the former wording beside the change. Handoff entries no longer carry a "rules in force" section; they
> carry only what a sitting established, its state and its next step (ruling 3 of 2026-11-27, entry 1260 §0 item 3).
>
> **What it is not.** It is a list of pointers in plain words, not a new home for any rule (#6). Each line names the
> rule's home; the home's wording governs. The rules that live in `CLAUDE.md`, in `cowork_audit_protocol.md`, in the
> ruling records and in the user's memory preferences stand at those homes and are not repeated here.
>
> **Labels.** **[checked]** read at the home by the sitting that wrote the line; **[relayed]** taken from a record that
> sitting did not re-read at its home; **[reading]** that sitting's inference, open to the user's overruling.
>
> **No algorithm is defined, decided or changed by this file.** The currently decided L3 method is as §4 gives it.

---

## 1. How this file and the handoff entries are kept

1. **Updated in place, former wordings kept** beside the change, dated (ruling 3 of 2026-11-27) [checked, entry 1260 §0
   item 3].
2. **Handoff entries from now on carry only:** what the sitting established and at which object; its state, including
   the three values of §2 item 6; and the next step with who does what. The user's words to the sitting, the files
   staged and the declared shell use go to a **log file beside the entry**, named as the entry with `_log` before
   `.md` (for example `cowork_handoff_entry_one_thousand_two_hundred_and_ninety_seven_log.md`). The log is kept but is
   not read by default [checked, entry 1260 §0 item 3 and §3 item 6; the name and the log naming as proposed there are
   taken as ruled by Ruling 2 of `records/cowork/rulings/cowork_rulings_2026_11_28_reading_list_sitting.md`, which
   names the file *"as proposed at entry 1260 §3 item 6"* — [reading] for the log naming].
3. **Nothing is written that will need pruning** (the user's words of 2026-11-27, 20:45, entry 1265 §0). So this file
   states a rule once and points at its home. A plan step that is done moves to the plan's *Done* line, named with the
   entry that did it, and its detail stays in that entry [reading: how this sitting fits ruling 3's "former wordings
   kept", which it reads as reaching changed rules, to the 20:45 words].

## 2. Standing rules for every sitting

1. **A message to the user either asks him ONE question or hands over to another session, never both** (entry 1215 §0)
   [relayed through entry 1259 §0].
2. **Who does what.** Cowork writes and checks dispatches and never runs them; the user hands them to Claude Code (the
   user's rule of 2026-09-27, D-252).
   Claude Code does every git act, pushing to the central repository included (entry 1235 §0) [relayed through entry
   1259 §0]. Every handover to Claude Code uses the long opening line of 2026-10-26 (*"Read and execute `<path>`. Your
   first tool call must be one read of that file and nothing else …"*). The instruction to hand a dispatch to Claude
   Code comes only from the sitting that wrote and checked it (the user's rule of 2026-10-26).
3. **A sitting is read only once its handoff entry is landed** (the user's rule of 2026-10-14), unless the user says
   otherwise for that sitting.
4. **Degradation.** A sitting watches for the degradation tells (the user's rule of 2026-08-15) and hands over at a
   verified stop when two appear [relayed through entry 1259 §0].
5. **Capacity is judged out loud** before work whose size is not obvious, and a sitting may split work across sittings,
   handing over at a verified stop (entry 1295 §4 step 2; entry 1296 §3 and §4 step 2) [checked at both].
6. **The session-start read by ruling 2 of 2026-11-27.** Each sitting compares `STATUS.md`, `DECISIONS.md` and the
   gating answer (`tools/audit/nongating_apparatus_rows.json`) by size and modification time with the values in the
   newest handoff entry; a changed file is read in full; every handoff entry records the values it found [checked,
   entry 1260 §0 item 2].
7. **Reading lists hold only what the work needs** (the user's words of 2026-11-27, 20:45, entry 1265 §0 item 1): a
   record or a dispatch is read at the ranges whose words the work quotes or applies, never whole by default. **Boot
   lists are fitted to the next sitting's role**: earlier entries read only where a point they carry is not restated
   (entry 1264 §6 item 3) [checked at both].
8. **Decided context-saving acts are put in place as soon as they fit** (the user's ruling of 2026-11-27, 20:22, entry
   1264 §6) [checked].
9. **Ruling 5 of 2026-11-27:** whenever a different kind of work begins, the standing reads for it are revisited and put
   to the user as a decision surface before that work begins [checked, entry 1260 §0 item 5].
10. **Established scripts** (`tools/audit/stretch_verify/`, one committed tool, Decision 1 of 2026-11-24) are staged and
    run, their fingerprints checked where an order asks for it, not read each time; their negative test belongs to
    establishment only. Bounds of `cowork_handoff.md` and `cowork_audit_protocol.md` are re-read only if their size or
    modification time changed. Handoff entries record what was established and at which object, not lists of files or
    commands (entry 1259 §2 item 6 (b), (d), (e); the user's rule of 2026-09-27) [checked at entry 1259].
11. **The shell.** Each sitting's opening line states what it may run. At present: read-only searches with the container
    shell on staged copies; `gitobj.py` and `blobout.py` of `tools/audit/stretch_verify/` run with `python3 -I` on
    staged copies; `cp` into the container's own folders; and a read-only `python3 -I` reading staged copies; writing
    only in the container, and nothing on the device's disk except through the commit tool. Every later opening line
    carries this (Ruling 1 (1)(c) of `records/cowork/rulings/cowork_rulings_2026_11_29_split_speed_sitting.md`, updated
    2026-11-29, entry 1305) [checked]. Anything beyond the line is asked for first.
    *Former wording, kept (2026-11-29, entry 1305):* "At present: read-only searches with the container shell on staged
    copies, and `gitobj.py` and `blobout.py` of `tools/audit/stretch_verify/` run with `python3 -I` on staged copies,
    writing only in the container; nothing else in any shell (entry 1290 §0; the opening line of entry 1296 §4)
    [checked]."
12. **A file a Cowork sitting lands under `records/cowork/handoff/` or `records/cowork/rulings/` while Claude Code runs a
    batch that lists those folders** (`gen_per_session_reading.py`, `gen_evidence_pin_membership.py`) can trip that
    batch; nothing is written there while such a batch runs (entry 1284 §2, the standing lesson) [checked].
13. **Ruling records are interim carriers**, written at the first ruling and landed in git by the next Claude Code
    dispatch's first act (the P-4 clause, as the banners of the application-approach, reading-list and
    `rebuild.py`-transition ruling records state it) [checked at those three banners].
14. **Carried from older entries, not re-read:** the rules entry 1026 §3 carries (entry 912 §3, the user's ruling "3" of
    entry 957 §2 item 1, Rulings 12 to 14 of the record of 2026-11-15, the user's ruling "A" of entry 1020 §2 item 1)
    [relayed through entries 1259 §0 and 1254 §3; whether any of them still reaches present work was not established].
15. **A landing is proved by staging back and comparing, every time.** The commit tool can write the copy it holds from
    before a rewrite made a moment earlier; it did so twice on 2026-11-29 (entry 1298 §2). If the staged-back copy
    differs, commit again, guarded by the new modification time, and compare again (added 2026-11-29) [checked].

## 3. Standing rules for the way rulings are now applied to the specifications

1. **The application approach** (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_28_application_approach_sitting.md`,
   the user's word "1") [checked]: each family ruling's record carries an edit list (file, exact current text found
   once, new text, ruling); one applier tool, established by a pilot before anything rests on it; rulings applied family
   by family, or a few at a time, each by a short Claude Code run with a fixed opening line (first checks, land the
   ruling record, run the applier and the guards, commit and push); no ledger, big dispatch, release period or
   per-stretch instruction; each run's commit verified at the objects before the next family's edit list is written
   against the amended text; a generated count table matching each numbered amendment to an edit and a landed site.
2. **The applier is `tools/audit/stretch_verify/apply_edit_list.py`, ESTABLISHED within one declared bound** (entry
   1295 §2 items 2 to 4: Edit 1 of the pilot, the successor, not checked at an object because its base blob is packed)
   [checked at entry 1295]. Its known limits, carried to the standing applier-run instruction (entry 1295 §2 item 5):
   the path rules do not refuse a Windows drive prefix; "refusal is total" does not hold in two places (an error while
   moving the changed files into place after the first has moved; a failure writing the final report after files were
   changed).
   **Since the first applier run** (added 2026-11-30, entry 1355) [relayed from §6's former item 2, entries 1330, 1331
   and 1347]: the drive prefix is refused in code (a colon refused), and the two places where refusal is not total, with
   temporary files that a refusal can leave behind, are stated in the applier's docstring under *LIMITS*. Nothing above
   was removed.
3. **`rebuild.py` stands beside the applier until the first applier run, which removes it** and updates the README's
   applier section, its `rebuild.py` row and its banner in the same commit (Ruling 1 of
   `records/cowork/rulings/cowork_rulings_2026_11_29_rebuild_transition_sitting.md`, "A"; the advance ratification #23
   requires) [checked].
   **Done** (added 2026-11-30, entry 1355) [relayed from §6's former item 2, entry 1347]: removed, with the README
   updated, in commit `d048d8c540`.
4. **`DEFECT_TYPES.md` is read whole, unsplit,** in the self-check after each Claude Code run of this kind of work
   (Ruling 1 of the reading-list record, "1a") [checked].
5. **The reading lists for this kind of work** are those derived in §2 of
   `ratification_surfaces/cowork_reading_list_surface_applier_work_2026_11_28.md` (Claude Code for a later applier run;
   the Cowork edit-list writer; the Cowork verifier). They stand unless the user overrules them; the one standing
   applier-run instruction with a per-run header in each edit-list file is labelled a reading there [checked].
   **They cover the L3 ratification act's edit lists too, so ruling 5 of 2026-11-27 (§2 item 9) asks for no new
   standing-reads surface there** (settled from the record; added 2026-11-29, entry 1328) [reading]: writing edit lists
   and running the applier is the kind of work ruling 5 was already met for; only the source differs. For the act, the
   writer reads the act's ruling records whole (§2.3 item 1) and each act surface at the exact wordings its ruling
   adopted, in place of a family surface's table of rows (§2.3 item 2). Whether the act also writes a line in the
   reading file's §15 (the *"Now first"* item below: *"§15 of the reading file still reads NOTHING"*) is not settled
   here; the writer settles it from the record first. Nothing in this item's earlier wording was removed.
   *(Added 2026-11-30, entry 1355 [relayed from §6's former item 2, entry 1350]: settled, no line in the reading file's
   §15. The *"Now first"* item is now on §6's Done line.)* **Fitted to route C:** item 8 below.
6. **A lesson for every edit list** (entry 1295 §2 item 1) [checked]: its declarations section states any choice about
   how much of a ruling is quoted, not only how a quotation is laid out.
7. **The two pilot-only rulings** — the edit lists' new texts from the wordings ratified at the L3 release
   (`…_2026_11_28_pilot_edit_list_source_sitting.md`, "B"), and the line on a WITHHELD row written as on any other row
   with the heading's mark untouched (`…_2026_11_28_withheld_row_line_sitting.md`) — are scoped by their words to the
   pilot [relayed through entries 1289 and 1290 §0; the two records not re-read]. Whether the ground of the first (the family ruling records carry no exact wordings) also governs where later
   edit lists take their new texts is **UNSETTLED** here; the sitting that writes the first later edit list settles it
   from the record first, and puts it to the user only if a real choice remains [reading].
   **Settled from the record for the L3 ratification act's amendments** (added 2026-11-29, entry 1328) [reading]: their
   new texts are the exact wordings each act surface gives, as its ruling adopted them. The pilot-only ruling's ground,
   that the family ruling records carry no exact wordings, does not hold for this source. Ruling 1 (a) of the
   application-approach record says the user's ruling covers the words themselves. Where an amendment's ruling adopted
   no exact wording, the edit-list writer flags it and does not author words. The sentence above is kept as it stood.
8. **The lighter route for applier runs, ruled "E"** (Ruling 1 of
   `records/cowork/rulings/cowork_rulings_2026_11_30_lighter_applier_route_sitting.md`; surface
   `ratification_surfaces/cowork_lighter_applier_route_surface_2026_11_30.md`; added 2026-11-30, entry 1352) [checked]:
   act 5's line-by-line diff reading is dropped for every run; the second L3-act edit list runs under the present
   standing instruction so corrected; from the list after it, a run lands only its edit list, any ruling records and
   surfaces not yet in git and a modified instruction, the header is cut to H1, H3, H4, a short H5, H7 and H8, the other
   writing-side files go by a landing run the user calls, and verification is the first act of the next writing
   sitting. It amends no earlier ruling; the record's words govern, this is a pointer. Items 1 to 7 above stand.
   **Route C's two instructions, and what the writer settled from the record** (added 2026-11-30, entry 1355; both
   instructions checked, entry 1356):
   - **The instructions:** `records/cc/instructions/cc_instruction_applier_run_lighter_2026_11_30.md` (every later
     applier run; the earlier standing instruction stays as it is, unused) and
     `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md` (handoff entries, logs, this file, and any
     ruling records and surfaces not yet in git). Each carries a short banner; the history of its checks and corrections
     goes to the handoff entries, not the banner.
   - **The surface's §7, settled** [checked at the two tools; reading where marked]: (1) `tools/audit/gen_per_session_reading.py`
     lists `records/cowork/handoff/` from the disk and stops, exit 2, on any file there that no commit added, and
     `tools/audit/gen_evidence_pin_membership.py` lists the ruling records from the disk. So an applier run stops if a
     handoff file is untracked, and the landing run comes first whenever one is; since every writing sitting writes an
     entry, in practice a landing run precedes each applier run [reading]. The landing run also lands ruling records and
     surfaces not yet in git, because a ruling record is landed by the next Claude Code run's first act (§2 item 13).
     Both runs keep the regeneration step. (2) When the landing run is called is the user's; (1) says when it is needed.
     (3) Repairs are not covered: a repair is a dispatch of its own.
   - **The edit-list header under route C:** H1, H3, H4, a short H5 (exit 0, `applied`, C1 to C4 `true`, every edit
     found once), H7 and H8, as the lighter instruction's §0 defines them. A rerun on a landed list needs a rerun check
     recorded in its banner, which makes it a tracked modification the run can find.
   - **The reading lists, fitted** (the reading-list surface §2.2 to §2.4): Claude Code reads what each instruction's §2
     lists, `DEFECT_TYPES.md` whole by ruling "1a" (not put to the user again; at 18,368 bytes, the change is not judged
     worth a question). The edit-list writer reads as §2.3 gives. The verifier, as the first act of the next writing
     sitting (§2.4), reads: the three git reference files; each commit of the run and its trees down to each changed
     path, by `gitobj.py`; a regenerated artifact's two blobs, by `blobout.py`, where the report names a movement; the
     run's report whole; and Claude Code's closing message, treated as unverified. It compares each changed file's blob
     with H4's expected blob and each landed path with the report's list; it does not read the diff line by line. For a
     landing run, it checks that the landing commit holds exactly the paths the report lists and that each landed blob
     equals the file on disk. This departs from §2.4 in two places (added 2026-11-30, entry 1356) [reading]: the count
     table is not read, because it is checked with the edit list before the run; and the trees are walked with
     `gitobj.py` in place of `treediff.py`, which the opening line's shell list does not name.

## 4. The algorithm, as currently decided (stated because a ruling question must say whether it changes it)

Nothing in this file or in any ruling it lists changes an algorithm. The L3 method is `FRAMEWORK.md` §5's L3 block, with
cadence cues at L1 and cadence type at L3, as amended by the 55 L3 family ruling records of 2026-11-02 to 2026-11-08;
those amendments are written into `cowork_derived_specification_l3_2026_11_08.md`, not yet ratified (Ruling 1 of the
application-approach record, its last paragraph) [checked]. In particular, the cadence mass is L3-S19 as ratified
(Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_03_l3_cadence_mass_sitting.md`): it comes only from the doubt
already carried, never from a product of per-span marginals; mass L2 does not publish is carried as unaccounted; no
cadence type carries a fixed lowering of its confidence; the top note does not nudge the mass [relayed through entry 1295
§0].

## 5. Rules scoped to finished work — recorded so they are not mistaken for live ones

The following were scoped by their own words to the L3 application's stretches and Tasks 4 and 5, which closed with
session 41, verified at entry 1286 [checked at that entry's heading] [reading, that each is so scoped, at its words; the
user may overrule]. They are not live for the new
route; where their substance continues, it continues through §3: Ruling 1 (a)–(f) and Ruling 2 of 2026-11-24, with
decision 3's narrowing (entries 1221 and 1241 §0); Rulings A, B and C of 2026-11-27 (entry 1259 §2 item 5) and Ruling A's
extensions to Task 4 and Task 5 (entries 1276 and 1280 §0); ruling 1 of 2026-11-27, Claude Code's stretch reading list
(entry 1260 §0 item 1), and the four protocol orders carried into the stretches (entry 1262 §2 item 2 (i)–(iv)); the
measurement block of entry 1262 §0, ended with Task 3; the Task 4 and Task 5 reading-list rulings (entries 1276 and 1280
§0); the *Open*-pointers ruling (entry 1282 §0); the session-41 resumption ruling (entry 1284 §0); and entry 1259 §2 item
6 (a), the `rebuild.py` extension, overtaken by the applier.

**One point to carry, from those:** the four protocol orders of entry 1262 §2 item 2 — the pin with `git hash-object
-w`; the report's five-item self-check, uncertainty on any comparison included; every number in a report read at its
object with the tool named; and a waiting instruction run only if its banner records its check as made — bind any
Claude Code instruction that does not read the protocol. The sitting that writes the standing applier-run instruction
decides which of them it carries, from the record first [reading].
**Decided from the record: it carries all four** (added 2026-11-29, entry 1328) [reading]. The paragraph above says they
bind any instruction that does not read the protocol, and the reading-list surface §2.1 item 9, kept by §2.2, keeps the
protocol out of an applier run. The pilot dispatch (`records/cc/instructions/cc_instruction_pilot_applier_l3_cadence_mass_2026_11_28.md`)
carried (i) (its §1, the P-2 departure with `git hash-object -w`), (iii) (its §5 item 10) and (iv) (its §1 check 0, the
banner) [checked at those lines]. It carried (ii) only in part: its §5 item 8 checks the principles, the conventions and
`DEFECT_TYPES.md`, but names neither the figure-citation item (D-431), nor the file-tools item (D-253), nor uncertainty on
any comparison (#24) [checked at that item]. So the standing instruction gives (ii)'s five items whole.

## 6. The plan

**Done, so not listed further; the detail stays in the entries named** (moved here 2026-11-30 by the sitting whose
handoff entry is 1355, under §1 item 3; this section's text as it stood up to entry 1353 is in this file's blob in the
landing commit `5e535c4049`, and entry 1354's addition is in entry 1354 §2 and §3) [relayed from this section's former
text]:
- the pilot, the applier established (entry 1295); this standing file (entry 1297);
- the `CLAUDE.md` split of ruling 4 of 2026-11-27: classified, checked, dispatched, run in commits `32579802cc` and
  `500e20b16a`, verified (entries 1298 to 1308);
- the L3 ratification act: its standing reads and granularity ruled, eleven surfaces ruled, the act closed (entries 1309
  to 1327);
- the standing applier-run instruction with the first applier run (surface 9's two fixes, `rebuild.py` removed), after
  the `CLAUDE.md` split's staleness was probed and repaired (entries 1328 to 1347);
- the second L3-act edit list, written, checked and applied, and the lighter route ruled "E" (entries 1348 to 1354);
- route C's two instructions written (entry 1355) and checked, with this file's §3 and §6 (entry 1356).

**Next, in this order:**
1. **The landing run**, handed to Claude Code (entry 1356 §4).
2. **The later applier runs**, family by family, under route C: an edit list written and checked; the landing run if
   any handoff file is untracked; then the applier run; each verified as the first act of the next writing sitting
   before the next edit list is written against the amended text.

**Owed, not yet placed in that order:**
- **The five verdicts missing from `tools/audit/gen_guard_classification.py`** (`gen_l0_l1_outgoing_population.py`,
  `gen_l2_withheld_documents.py`, `gen_l3_outgoing_population.py`, `gen_per_session_reading.py`,
  `gen_withheld_family_reading.py`), each a judgment under the user's ruling R4 of 2026-08-04 (entry 1337) [reading].
- **The British spelling *"summarises"*** in two new texts of the L3 file (Edits 33 and 37 of the second list, both the
  face (h) surface's wording, the second inside a quotation), with the file's other British spellings: the sitting that
  next writes against the L3 file settles from the record whether they are fixed or recorded as discarded (entry 1354
  §2 item 6) [reading].
- **Carried by the L3 ratification act's close, owed, not placed** (added 2026-11-29, entry 1327) [reading, from the
  surface 11 part 2 §4]: the catalog's final content, which catalog rows (among them 46.14 and 57.453) wait on, *"confirmed
  at the ratification act"* though the L3 file holds none to confirm, where it is confirmed UNSETTLED; D-406 and D-341,
  sent *"by L2 Ruling 1 to the ratification act"*, which act UNSETTLED; the register status of D-033 and D-034 (with
  D-472's) for the register's own route; Δ7 (what earns a layer) for the coherence review.
- **After the L3 application's close, owed:** the documentation-only corrections of entry 1254 §2 item 3
  (findings 9, 10, 11 and 16), as staleness fixes in a dispatch of their own, with the reading file's missing §10 entry
  for Row 3.5 (iii)'s remainder (the granularity surface §3 (ii); added 2026-11-29, entry 1311); and B6, with the L3 ratification act's
  decision on L3-S6 (entry 1254 §3 step 3) [relayed: carried by pointer through entries 1260 §3 item 8 and 1276 §3 step
  3, and not named since; whether they are done was not re-checked]. The external audit report is at
  `ratification_surfaces/external_audit_report_2026_11_27.md`; its links to `FRAMEWORK.md` give line numbers of
  2026-11-27, so a passage is found by its words (entry 1312) [relayed].

**After the L3 cycle** (entry 1259 §2 item 4; entry 1254 §3 step 4) [checked at those entries]: the whole-architecture
coherence review that ends the detail phase; the measurement-design phase; the voice-leading second axis, *"with its own
layers"*, *"not ready"*; the boundary contracts. The plan does not say how many sittings these take.
**One input to the coherence review from the L3 ratification act** (added 2026-11-30, entry 1356) [checked at the
record]: L3-S30's Defense sentence on `V6 V65` stays as written and goes with audit finding 9 to that review (Ruling 1
of `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_f_sitting.md`). The audit's findings that go
there are in entry 1254 §2 item 3.
**Input to the coherence review, and a routing to the measurement-design phase** (the user's ruling "Agree with B",
22:42 on 2026-11-29, recorded in `records/cowork/rulings/cowork_rulings_2026_11_29_antigravity_placement_sitting.md`;
added 2026-11-29 by the sitting booted on entry 1323) [checked at the record]: the research compilation at
`C:\s\ms-antigravity` is considered at the whole-architecture coherence review that closes the detail-specification
phase, triggered by the compilation's own handover with its research-map ↔ software-architecture compatibility
appendix, and read through that handover. Its empirical comparisons go to the measurement-design phase, each measured
before anything is adopted (the user's rule of 2026-10-07). It is a placement only: it changes no algorithm and pauses
nothing; the L3 ratification act continues. Declined: A (now, pausing the act) and C (after measurement design).
*Former wording of this paragraph, kept (2026-11-29, entry 1323): the paragraph ended at "The plan does not say how
many sittings these take." and named no input to the coherence review.*
**For the measurement-design phase** (Ruling 3 of the face (a) record, 2026-11-29, entry 1313) [checked]: test whether
publishing, as the principal chord symbol, the merged symbol with the greatest total mass would improve chord-symbol
accuracy. It may not be adopted before it is measured (#18 to #20).
Also for that phase (added 2026-11-29, entry 1323) [reading]: key-areas Ruling 2's named later route, a nested, weighed
key-area grouping, *"a question opened by measurement, not decided"* (the 2026-11-03 key-areas record §2b) [checked at
the record].

**Open with the user, not ruled** [relayed, through entries 1211 §3 step 2, 1192 §3 step 3 and 1218 §2 item 5; not
re-checked whether each still stands]: entry 1185 §3 step 4; the four overrulable choices of entry 1191 §2 item 3;
session 2's §L.15 amendment 4 (session 8's report §6 item 3); the settlements of entry 1205 §2 item 2, entry 1208 §2 item
2 and entry 1210 §2 item 2; and whether to remove the untracked duplicate
`records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` (byte-identical to
session 18's instruction; entry 1218 §2 item 5).

---

*Provenance: written by the Cowork sitting booted on entry 1296, 2026-11-29 (Stockholm), from entry 1259 §0 and entry
1260 §0 as its starting content (entry 1260 §3 item 6; the reading-list surface §4). Updated in place since by the
sittings booted on entries 1297 to 1353, each change recorded in that sitting's handoff entry; the account of each
update to the one recorded in entry 1353 stands in this file's blob in commit `5e535c4049`, and the sitting booted on
entry 1353 added §6 item 2's last paragraph, recorded in entry 1354. Updated by the sitting booted on entry 1354
(its handoff entry 1355), 2026-11-30: §6's finished history moved out under §1 item 3; §3 items 2, 3, 5 and 8 gained
sentences, nothing in them removed; nothing in §1, §2, §4 or §5 changed. Updated by the sitting booted on entry 1355
(its handoff entry 1356), 2026-11-30: §3 item 8's status and one sentence on the verifier's list; §6's Done and Next
lines; one input to the coherence review.*
