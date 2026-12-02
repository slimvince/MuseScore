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
    **If a re-commit from the same container path still lands the old copy, commit from a fresh container filename**
    holding the same content: on 2026-12-02 the tool landed an earlier copy of a just-edited file five times, once on a
    guarded re-commit of the same path, and each of the three copies committed under a new name landed at once (added
    2026-12-02, entry 1396) [checked].
16. **Optimize every change of task character** (the user's rule of 2026-12-02, 00:48, entry 1395): *"whenever the CC or
    cowork task change character, the procedure, the required reading and the LLM-model and ambition should be
    optimized for the task at hand. Optimized = max progress speed, min LLM tokens spent without too much sacrifice in
    regards to prime objective. Maybe the tools we make for handling a task should do the actual work and off-load
    context usage from cowork / CC; "trust the tools"."* What it asks of a sitting [reading, his to correct]: whoever
    writes the handover or dispatch that starts a new kind of work states, for that work, the procedure, the reading
    list, the model, and the ambition, each chosen for speed and token cost with the prime objective kept; mechanical
    work is moved into a tool run in the container, so its output, not the raw material, reaches the context. A tool
    trusted this way is checked once against hand results before it carries load (principle #19), and nothing a tool
    summarises is quoted from its summary: quotations and figures are still read at the source. It sits beside ruling 5
    of 2026-11-27 (item 9), which already asks for the standing reads to be revisited when the work changes kind.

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
those amendments are written into `cowork_derived_specification_l3_2026_11_08.md`, which has since been through the L3
ratification act of 2026-11-29, surface by surface, with L3-S30's Defense sentence on `V6 V65` held out unratified
[checked at that file's banner, 2026-11-30, by the sitting booted on entry 1357]. *Former wording, kept (staleness fix
under the user's rule of 2026-09-22):* "those amendments are written into `cowork_derived_specification_l3_2026_11_08.md`,
not yet ratified (Ruling 1 of the application-approach record, its last paragraph) [checked]." In particular, the cadence mass is L3-S19 as ratified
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
- route C's two instructions written (entry 1355) and checked, with this file's §3 and §6 (entry 1356);
- the landing run, run in commits `2d42ef4c58` to `a0aa2d0ac9` and verified at the objects (entry 1357);
- what comes next, put to the user on the rewritten surface
  `ratification_surfaces/cowork_next_work_after_l3_cycle_surface_rewrite_2026_11_30.md` and ruled **"A"**: the
  voice-leading axis next, the coherence review after it (Ruling 1 of
  `records/cowork/rulings/cowork_rulings_2026_11_30_next_work_sitting.md`; entry 1359).

**Next, in this order** (added 2026-11-30, entry 1359): **0. The voice-leading axis's route**, by Ruling 1 of the
next-work record: its first act is the preparatory derivation of the axis's slice of the reading pass, preceded by
settling from the record whether the outgoing axis texts go on a withheld-documents list; then the reading of that
slice (the gate), derivation, comparison, family rulings, application and ratification. The standing reads are the
surface's §7, ratified with the ruling. Items 1 and 2 below stand as written; item 1 is done (the Done line above).
**Progress on item 0** (added 2026-11-30, entry 1361) [checked]: the withheld-documents question settled from the record
(entry 1360 §2 item 1); the slice's test and population ruled on the surface
`ratification_surfaces/cowork_axis_slice_criterion_population_surface_2026_11_30.md` — Ruling 1 "1a" (the candidacy
criterion read for the axis, against `FRAMEWORK.md` §5's second-axis section as it stands) and Ruling 2 "2c" (the named
literature, the unregistered held files, and a fresh targeted search), both in
`records/cowork/rulings/cowork_rulings_2026_11_30_axis_slice_sitting.md`. **Next within item 0:** the targeted search
sitting, then the slice derivation written, checked and put by name, then its reading (the gate).
**Progress on item 0, continued** (added 2026-12-01, entry 1362) [checked]: the targeted search is done; its list of
sources found and not held is `ratification_surfaces/cowork_axis_targeted_search_list_2026_12_01.md`. **Next within item
0:** the next sitting downloads the papers the list gives an open link for, with the user's approval in its opening
text, then writes the slice derivation.
**Progress on item 0, continued** (added 2026-12-01, entry 1363) [checked]: the device shell could not download (its
proxy refused arxiv.org as not on the allow list); the user downloaded the papers by hand, and 29 of the list's papers
(with one paper's examples file) are in `docs/research_papers/`, each checked at page 1 and named in entry 1363 §2. The
slice derivation was judged too large for one sitting. **Next within item 0:** the slice derivation, split across
sittings as entry 1363 §3 says.
**Progress on item 0, continued** (added 2026-12-01, entry 1364) [checked]: the derivation's part 1 is written, checked
and landed as `cowork_axis_slice_derivation_2026_12_01.md` — population (iii), the 29 placed papers, and population (i),
the named literature, each held paper judged at its first pages; `docs/research_papers/BIBLIOGRAPHY.md` gains the
voice-leading axis branch (32 rows) and its README the same files. **Next within item 0:** population (ii) in later
sittings, as entry 1364 §3 says; then the derivation's check as a whole, and the slice put by name.
**Progress on item 0, continued** (added 2026-12-01, entry 1365) [checked]: population (ii) is found — the derivation's
§8 lists the held files `BIBLIOGRAPHY.md` does not register as rows 54 to 192 (139 rows, 144 files), with no verdict yet;
one held file under a row marked not held (Rohrmeier & Cross) is corrected in the bibliography as a staleness fix.
**Next within item 0:** the judgments of rows 54 to 192 in batches, as entry 1365 §3 says; then the derivation's check as
a whole, and the slice put by name.
**Progress on item 0, continued** (added 2026-12-01, entry 1366) [checked]: population (ii), batch 1 — rows 54 to 73
judged in the derivation's §9 (4 admitted, 16 not), each with a row in `BIBLIOGRAPHY.md`'s new population (ii)
section and a README line; every judged paper gets a row, whatever its verdict (a reading settled from Ruling 2's
words, §9's head). **Next within item 0:** rows 74 to 192 in batches, as entry 1366 §3 says; then the derivation's
check as a whole, and the slice put by name.
**Progress on item 0, continued** (added 2026-12-01, entry 1367) [checked]: population (ii), batch 2 — rows 74 to 95
judged in the derivation's §9.4 (4 admitted, 18 not), each with a row in `BIBLIOGRAPHY.md`'s population (ii) section
and a README line. **Next within item 0:** rows 96 to 192 in batches, as entry 1367 §3 says; then the derivation's
check as a whole, and the slice put by name.
**Progress on item 0, continued** (added 2026-12-01, entry 1368) [checked]: population (ii), batch 3 — rows 96 to 115
judged in the derivation's §9.5 (1 admitted, 19 not), each with a row in `BIBLIOGRAPHY.md`'s population (ii) section
and a README line. **Next within item 0:** rows 116 to 192 in batches, as entry 1368 §3 says; then the derivation's
check as a whole, and the slice put by name.
**Progress on item 0, continued** (added 2026-12-01, entry 1369) [checked]: population (ii), batch 4 — rows 116 to 135
judged in the derivation's §9.6 (1 admitted, 19 not), each with a row in `BIBLIOGRAPHY.md`'s population (ii) section
and a README line. **Next within item 0:** rows 136 to 192 in batches, as entry 1369 §3 says; then the derivation's
check as a whole, and the slice put by name.
**Progress on item 0, continued** (added 2026-12-01, entry 1370) [checked]: population (ii), batch 5 — rows 136 to 155
judged in the derivation's §9.7 (2 admitted, 18 not), each with a row in `BIBLIOGRAPHY.md`'s population (ii) section
and a README line. **Next within item 0:** rows 156 to 192 in batches, as entry 1370 §3 says; then the derivation's
check as a whole, and the slice put by name.
**Progress on item 0, continued** (added 2026-12-01, entry 1371) [checked]: population (ii), batch 6 — rows 156 to 175
judged in the derivation's §9.8 (3 admitted, 17 not), each with a row in `BIBLIOGRAPHY.md`'s population (ii) section
and a README line. **Next within item 0:** rows 176 to 192, as entry 1371 §3 says; then the derivation's check as a
whole, and the slice put by name.
**Progress on item 0, continued** (added 2026-12-01, entry 1372) [checked]: population (ii), batch 7 — rows 176 to 192
judged in the derivation's §9.9 (2 admitted, 15 not), each with a row in `BIBLIOGRAPHY.md`'s population (ii) section
and a README line; every row of population (ii), 54 to 192, now has a verdict. **Next within item 0:** the derivation's
check as a whole, as a pass of its own, then the slice put to the user by name, as entry 1372 §3 says.
**Progress on item 0, continued** (added 2026-12-01, entry 1373) [checked]: the derivation's check as a whole was judged
too large for one sitting and split in two. Its first half (completeness, the absolutes, §5 and §6, and what putting
the slice by name requires) is done, in the derivation's §10; no verdict changed; one head row of the folder's
`README.md` corrected as a staleness fix. **Next within item 0:** the second
half, coherence across the parts, as entry 1373 §3 says; then the slice put to the user by name.
**Progress on item 0, continued** (added 2026-12-01, entry 1374) [checked]: the second half of the check, coherence
across the parts, is done in the derivation's §11; the check as a whole is finished. No verdict changed; four wording
points are recorded there, not changed. The derivation's title and banner line were changed once, their former wording
kept. **Next within item 0:** the slice put to the user by name, after reading how the L2 and L3 slices were put, at
their objects, as entry 1374 §3 says.
**Progress on item 0, continued** (added 2026-12-01, entry 1375) [checked]: the slice was put to the user by name,
in the form the L2 and L3 slices were put (entry 111; entry 394): shown, not ratified, no question asked. His next word,
"Continue", is read as no challenge to any placement — a reading, not a ruling. The slice is 47 admitted papers (31 on
the doubt default); the derivation's status line now says it was put, its former wording kept. **Next within item 0:**
the reading of the 47 papers (the gate), as entry 1375 §3 says; nothing about the axis is derived before it.
**Progress on item 0, continued** (added 2026-12-01, entry 1376) [checked]: the reading has begun. Its order (stated,
not ruled), where progress is recorded and how the commission's extract form applies are settled from the record in
`reading_pass/axis_slice_reading_progress.md` §1 and §2. Row 1 (Cambouropoulos, LBDM) is read whole at the object,
extracted, landed and proved; CENTRAL, its second extraction owed. **Next within item 0:** the next paper in that file's
order, row 2, as entry 1376 §3 says.
**Progress on item 0, continued** (added 2026-12-01, entry 1377) [checked]: row 2 (Pearce, Müllensiefen & Wiggins, ISMIR
2008) is read whole at the object, extracted, landed and proved, with its row in the progress file's §3; CENTRAL, its
second extraction owed. **Next within item 0:** row 3 in the progress file's order, as entry 1377 §3 says.
**Progress on item 0, continued** (added 2026-12-01, entry 1378) [checked]: row 3 (Rodríguez-López, Volk &
Bountouridis, ISMIR 2014; the top-level `docs/research_papers/000294.pdf`, confirmed at page 1) is read whole at the
object, extracted, landed and proved, with its row in the progress file's §3; CENTRAL, its second extraction owed.
**Next within item 0:** row 6 in the progress file's order, as entry 1378 §3 says.
**Progress on item 0, continued** (added 2026-12-01, entry 1379) [checked]: row 6 (Höthker, Thom & Spevak, Universität
Karlsruhe, venue and year not printed; `docs/research_papers/Volltext.pdf`, confirmed at page 1) is read whole at the
object, extracted, landed and proved, with its row in the progress file's §3; NOT CENTRAL [reading, open to the user],
so no second extraction owed. **Next within item 0:** row 7 in the progress file's order, as entry 1379 §3 says.
**Progress on item 0, continued** (added 2026-12-01, entry 1380) [checked]: row 7 (Cenkerová, Hartmann & Toiviainen,
SMC 2018; `docs/research_papers/smc_2018_005.pdf`, confirmed at page 1) is read whole at the object, extracted, landed
and proved, with its row in the progress file's §3; CENTRAL [reading, open to the user, the doubt stated in the
extract], its second extraction owed. **Next within item 0:** row 8 in the progress file's order, as entry 1380 §3 says.
**Progress on item 0, continued** (added 2026-12-01, entry 1381) [checked]: row 8 (Guan, Dong, Liu & Li, *Entropy* 27,
460, 2025; `docs/research_papers/entropy-27-00460.pdf`, confirmed at page 1) is read whole at the object (16 pages),
extracted, landed and proved, with its row in the progress file's §3; CENTRAL [reading, open to the user, the doubt
stated in the extract], its second extraction owed. **Next within item 0:** row 62 in the progress file's order, as
entry 1381 §3 says.
**Progress on item 0, continued** (added 2026-12-01, entry 1382) [checked]: row 62 (Bassan, Adi & Rosenschein, arXiv
2207.00760v1, 2022; `docs/research_papers/bassan_2022_unsupervised_symbolic_music_segmentation_ensemble_temporal.pdf`,
confirmed at page 1) is read whole at the object (5 pages), extracted, landed and proved, with its row in the progress
file's §3; CENTRAL [reading, open to the user, the doubt stated in the extract], its second extraction owed. **Next
within item 0:** row 67 in the progress file's order, as entry 1382 §3 says.
**Progress on item 0, continued** (added 2026-12-01, entry 1383) [checked]: row 67 (Bod, *Journal of Artificial
Intelligence Research* 17, 2002, pp. 289–308; `docs/research_papers/bod_2002_unified_model_structural_organization_language_music.pdf`,
confirmed at page 1 as the whole journal paper) is read whole at the object (20 pages), extracted, landed and proved,
with its row in the progress file's §3; CENTRAL [reading, open to the user, the doubt stated in the extract], its second
extraction owed. **Next within item 0:** row 150 in the progress file's order, as entry 1383 §3 says.
**Progress on item 0, continued** (added 2026-12-01, entry 1384) [checked]: row 150 (Pearce, Müllensiefen & Wiggins,
*Perception* 39, 2010, pp. 1367–1391; `docs/research_papers/pearce_mullensiefen_wiggins_2010_perception_auditory_boundary_model_comparison.pdf`,
confirmed at page 1) is read whole at the object (26 pages, the last a publisher's banner), extracted, landed and proved,
with its row in the progress file's §3; NOT CENTRAL [reading, open to the user, the doubt stated in the extract], no
second extraction owed. **Next within item 0:** row 5 in the progress file's order, as entry 1384 §3 says.
**Progress on item 0, continued** (added 2026-12-01, entry 1385) [checked]: row 5 (Rodríguez López & Volk, Utrecht
UU-CS-2012-015; `docs/research_papers/2012-015.pdf`, confirmed at page 1) has 82 pages, too many for one sitting; split
across sittings at its section boundaries under §2 item 5. PDF pages 1–20 are read as page images and a PARTIAL extract
is landed and proved; no centrality verdict until the paper is read whole. **Next within item 0:** row 5's PDF pages
21–37, as entry 1385 §3 says.
**Progress on item 0, continued** (added 2026-12-01, entry 1386) [checked]: row 5's PDF pages 21–37 (the rest of §4.3,
§5 and §6 — the paper's body) are read as page images, Tables 8, 9 and 10 again at a higher resolution; the same PARTIAL
extract is extended, landed and proved, and the progress file's "Partly read" paragraph and "Not read" line updated; no
centrality verdict until page 82. **Next within item 0:** row 5's PDF pages 38–60 (Appendices A to E and Table 14), as
entry 1386 §3 says.
**Progress on item 0, continued** (added 2026-12-01, entry 1387) [checked]: row 5's PDF pages 38–49 (Appendices A to E
and Table 14's first five entries, TPG to Cypher) are read as page images, two crops again at a higher resolution; the
split of pages 38–60 was split again at a table-entry boundary under §2 item 5. The same PARTIAL extract is extended,
landed and proved, and the progress file's "Partly read" paragraph and "Not read" line updated; no centrality verdict
until page 82. **Next within item 0:** row 5's PDF pages 50–60 (Table 14 from MPM to its end, Modus at p. 57), as entry
1387 §3 says.
**Progress on item 0, continued** (added 2026-12-01, entry 1388) [checked]: row 5's PDF pages 50–60 (Table 14 from MPM
to its end at MTSSM) are read as page images, one formula again at a higher resolution; Table 14 is now read whole. The
same PARTIAL extract is extended, landed and proved, and the progress file's "Partly read" paragraph and "Not read" line
updated; no centrality verdict until page 82. **Next within item 0:** row 5's PDF pages 61–82 (Table 15, pp. 61–74;
the references, pp. 75–82), as entry 1388 §3 says.
**Progress on item 0, continued** (added 2026-12-01, entry 1389) [checked]: row 5's PDF pages 61–74 (Table 15 whole,
RAAM to E4SS, twelve entries) are read as page images at a higher resolution; pages 61–82 were split at the table's end
under §2 item 5. The same PARTIAL extract is extended, landed and proved, and the progress file's "Partly read"
paragraph and "Not read" line updated; no centrality verdict until page 82. **Next within item 0:** row 5's PDF pages
75–82 (the references) with the closing acts, as entry 1389 §3 says.
**Progress on item 0, continued** (added 2026-12-01, entry 1390) [checked]: row 5's PDF pages 75–82 (the references)
are read as page images; the paper is now read whole across six sittings. The same PARTIAL extract is extended, landed
and proved, and the progress file's "Partly read" paragraph and "Not read" line updated. The closing acts were not done:
the sitting stopped at a verified stop on a degradation report (entry 1390 §2). **Next within item 0:** row 5's closing
acts (the first-pass banner, the centrality verdict, the progress file's table row and account), as entry 1390 §3 says.
**Progress on item 0, continued** (added 2026-12-01, entry 1391) [checked]: row 5's closing acts are done — the
first-pass banner, the centrality verdict NOT CENTRAL (a reading, open to the user), the progress file's table row and
one-line account; landed and proved.
**The user's direction of 2026-12-01 on how ambitious the work is now** (asked after Claude reported, unprompted under
his instruction of 2026-09-26, that the reading pass's checking had become over-ambitious relative to the work; entry
1391 §2) [checked, his words as written in the conversation, 23:47 to 23:54]:
- *"We should make sure that when we look at all the research you have not seen - this is when we should ensure prime
  objective."*
- *"Now, we need a more or less coherent (but not necessarily the best) idea on how things could be inferred - and that
  can be compared to and bettered (or not) when we include all the knowledge from outside this project."*
- *"Worst case- based on what we know, there are gaps that makes impossible to describe a coherent algorithm. Maybe we
  will have to accept that for certain step we currently do not know how to process - leaving gaps in our inference
  method."*
What follows from it [reading, his to correct]: the detail phase, the voice-leading axis included, aims at a coherent
baseline, not the best one; a step that cannot yet be filled is left as a bounded gap (what it receives, what it must
deliver, what it would have to decide, and a stand-in that marks the material unknown rather than guessing), and a gap
whose inputs and outputs are not even known is recorded as a gap in the architecture; the later review that brings in
the external research (the compilation at `C:\s\ms-antigravity` among it) is where the prime objective is secured, and
it needs its own planning when reached; the remaining axis papers are read lean — the method, its inputs and outputs,
its measured results with their test sets, quotations checked at the page, and no bibliographic forensics unless a
specification claim rests on them — in order of importance to the axis, stopping when each step has either a coherent
method that fits the rest or is shown to be a bounded gap. This changes no algorithm; it changes the reading pass's
depth and the detail phase's aim.
**Next within item 0:** the overlap check — list the research compilation's own index (the folder `C:\s\ms-antigravity`,
to be asked for once) and match it against the axis slice's remaining rows, recording which papers or methods it
already covers; then the remaining reading re-ordered by importance and put to the user with the lean form, as entry
1391 §3 says. **Stated, not ruled:** the overlap check opens the compilation before the coherence review, where the
user's ruling "B" of 2026-11-29 (above) placed its consideration; it is proposed as a scoping act only — finding what
the compilation already covers so the axis does not read it twice — and adopts nothing from it [reading]. The user
asked for no ruling on it; he may overrule it.
*(The Next line above is kept as the former Next line; it is done, as the note below records.)*
**Progress on item 0, continued** (added 2026-12-02, entry 1392) [checked]: the overlap check is done and landed as
`reading_pass/axis_slice_compilation_overlap.md` (proved byte for byte). Of the 37 unread rows, 2 are covered by a
compilation audit report (34, 186), 10 by a first-pass assessment, 6 by a stage-1 reading, 1 is named only as a lead
(26), and 18 were not found in the compilation's two index files — among them the rows at the centre of the axis (16,
17, 18; 14, 15; 10, 13; 19 to 21; most of 22 to 29). The compilation's per-paper extracts are short assessments written
for its own question, so a covered row is not a read row for the axis; the file states its bound. The remaining reading
was put to the user re-ordered by importance [reading, his to overrule]: (1) rows 16, then 17 where 16 leaves a
question; (2) 32, 164, 18; (3) 30, then 26, 23, 27 as comparators, the rest of group 7 only if the step is still open;
(4) 14, 15, 77; (5) 34 and 186 as an axis section added to our existing extracts, then 177; (6) 10, 13, 89, 128; (7)
last and only if the stopping rule has not fired: 9, 66, 92, 101, 148, 163, 55, 76, 156, 19 to 21. Stream separation is
moved up from last because the axis's patterns presuppose voices [reading]. The user answered "continue" to the stated
next step (begin row 16); the sitting then judged its capacity insufficient for a whole page-image reading plus the
handover, and handed over before opening the paper.
**Next within item 0:** read row 16 — Finkensiep & Rohrmeier, *Modeling and Inferring Proto-Voice Structure in Free
Polyphony*, ISMIR 2021, held as `docs/research_papers/Finkensiep und Rohrmeier - 2021 - MODELING AND INFERRING
PROTO-VOICE STRUCTURE IN FR.pdf` (310,322 bytes) — in the lean form above, then continue down the stated order.
*(The Next line above is kept as the former Next line; it is done, as the note below records.)*
**Progress on item 0, continued** (added 2026-12-02, entry 1393) [checked]: row 16 is read whole at the object in the
lean form (8 pp., as page images) and landed: its extract
`reading_pass/extracts/finkensiep-rohrmeier-2021-modeling-and-inferring-proto-voice-structure-in-free-polyphony.md`, and
the progress file's §3 table row, one-line account and "Not read" line (proved byte for byte; the extract's first commit
wrote the copy from before a last edit, as rule 15 warns, and was committed again, then identical). What it gives the
axis [reading]: a representation — voices as a network of lines built by stepwise elaboration and horizontalization,
which covers implied polyphony without prior stream separation and keeps every derivation as a rival — and no means of
choosing among derivations (no evaluation; 119,940 derivations for half a measure; whole pieces not parsable
exhaustively), so on its own a bounded gap. Judged CENTRAL, with the doubt that row 17 may carry the load. The question
it leaves meets entry 1392 §3 step 4's condition for reading row 17 next.
**Next within item 0:** row 17 — Finkensiep, *The Structure of Free Polyphony*, doctoral thesis, EPFL, 2023 — in the
lean form, aimed at the question row 16 leaves (how derivations are weighted or chosen, how a whole piece is parsed in
practical time, and the schema-recognition case study). It is a thesis, so its length is to be established at the
listing and capacity judged before opening it; whether it is held in `docs/research_papers/` is not yet checked. Then
continue down the stated order (32, 164, 18, …).
*That Next line is done* (added 2026-12-02, entry 1394).
**Progress on item 0, continued** (added 2026-12-02, entry 1394) [checked]: row 17 is held at
`docs/research_papers/EPFL_TH9403.pdf` (321 pp.) and read at the object in the lean form, PARTIAL — chapter 3, §7.7.2,
chapter 9 and §10.3 whole, the parts entry 1393 §3 step 3 aimed at — and landed: its extract
`reading_pass/extracts/finkensiep-2023-the-structure-of-free-polyphony.md` and the progress file's §3 table row,
one-line account and "Not read" line (proved byte for byte; the progress file's first commit wrote the copy from before
the edit, as rule 15 warns, and was committed again, then identical). What it gives the axis [reading]: a scoring of
rival derivations learned from hand derivations (measured on 14 of the thesis's own analyses), and no practical search
for a whole piece, which the source states is unsolved — so row 16's bounded gap narrows to search. The thesis reprints
row 16 whole as chapter 6 (row 16's re-grading is the user's) and the slice's row 40, listed as not held, as chapter 3.
Judged CENTRAL.
**Next within item 0:** row 32 — Sears & Widmer, skip-grams for voice-leading patterns, *Journal of Mathematics and
Music* (`docs/research_papers/sears_widmer_2021_jmm_voice_leading_skipgrams.pdf`; the held file is the author's arXiv
preprint and the journal year is not established, as the derivation's row 32 records [checked at that row]) — in the
lean form; the compilation's first-pass assessment
`C:\s\ms-antigravity\reading_pass\extracts\sears-widmer-2021-jmm-voice-leading-skipgrams.md` may be staged as a starting
summary, nothing adopted from it. Then 164, 18, and onward as the order gives it. Row 17's unread parts are read only if
a later question needs them [reading, his to overrule].
*That Next line is done* (added 2026-12-02, entry 1395).
**Progress on item 0, continued** (added 2026-12-02, entry 1395) [checked]: rows 32, 164 and 18 are read at the object
in the lean form, at the text layer, in one sitting, and landed: their extracts
`reading_pass/extracts/sears-widmer-2020-beneath-or-beyond-the-surface.md`,
`reading_pass/extracts/sears-et-al-2017-modeling-harmony-with-skip-grams.md` and
`reading_pass/extracts/carter-enyi-rabinovitch-2021-onset-and-contiguity.md`, and the progress file's three §3 table
rows, one joint one-line account and "Not read" line (each landing proved byte for byte). The compilation's first-pass
assessment of row 32 was not opened. Verdicts [reading, his to overrule]: row 32 NOT CENTRAL (a corpus discovery
pipeline measured only by one cadence's rank, chosen on the same data; its bass-and-top-voice encoding with skips may
become the stand-in for the stock patterns); row 164 NOT CENTRAL (row 32's method in an earlier form); row 18 CENTRAL (a
per-voice reduction by metric onset and stepwise contiguity, then scale-degree skeletons matched within a piece,
reproducing three hand analyses with settings chosen per case; needs voices as input), its second extraction owed or
judged unnecessary by the user.
**How reading is now done** (added 2026-12-02, entry 1395; under §2 item 16) — the user's words to the sitting booted on
entry 1394: *"one paper read per reading... not good(?). As always (!) - optimize the usage of llm-credits for the task
at hand. Now we are doing reading - reqwuired reading should be optimzed."* The procedure that follows from them and
from §2 item 16 [reading, his to correct]:
- **Session start, without folder listings:** the three compares are taken from ONE staging call of `STATUS.md`,
  `DECISIONS.md` and `tools/audit/nongating_apparatus_rows.json` (the staging result gives size and modification time;
  nothing enters the context). The standing file is staged alone and only §2 and the §6 range named in the entry are read.
- **The tool does the mechanical reading:** `reading_pass/tools/paper_digest.py`, run with `python3 -I` on staged
  papers, writing only in the container. Its `map` gives, for a batch of papers, page counts, words per page, page 1's
  first lines, and a heading-and-caption map with page numbers; its `pages` prints chosen pages, with `--layout` for
  tables. Checked on rows 32, 164 and 18 against the pages found by hand: every section and table location agreed
  [checked]. It is a reading aid: nothing is quoted from its map; quotations and figures are read in its `pages`
  output, which is the paper's own text.
- **Batches:** the next papers in the order are staged in one call with the progress file, the derivation (searched,
  never read whole) and the tool; capacity is judged once for the batch from the map's word counts; only the lean
  form's pages are printed.
- **Ambition, unchanged in substance:** the lean form; extracts of about 4–8 KB, written once in final form and swept
  for absolutes before landing; the compilation's first-pass assessments not opened (nothing may be adopted from them).
- **Landing:** each extract landed and proved when written; the progress file once per batch. Its "Not read" line is
  rewritten without adding a new former wording: the former wordings are recomputable from §3's table of read rows and
  the order, which principle #12's recomputable clause allows; the ones already there stay [reading, his to overrule].
- **Model:** `claude-opus-5-5`. Not Fable (its cost, the user's verdict of 2026-11-12). A cheaper model is not proposed
  for the reading itself: the extracts carry centrality verdicts that steer the axis, and this sitting's three
  caught slips were precision slips of exactly that kind [reading, his to overrule].
**Next within item 0:** the next batch — row 30 (`docs/research_papers/karystinaios_2023_musical_voice_separation_link_prediction.pdf`),
row 26 (`docs/research_papers/VoiceSeparation.pdf`, McLeod & Steedman, author copy, 21 pp.), row 23
(`docs/research_papers/000163.pdf`, Madsen & Widmer, ISMIR 2006, 4 pp.), then row 27
(`docs/research_papers/2011.03028v1.pdf`, Gray & Bunescu, arXiv, 58 pp., its lean parts only) [checked at
`docs/research_papers/README.md` and the derivation's rows] — read as recorded just above, as many as capacity allows;
then onward in the stated order.
*That Next line is done for rows 30, 26 and 23; row 27 is carried to the line below* (added 2026-12-02, entry 1396).
**Progress on item 0, continued** (added 2026-12-02, entry 1396) [checked]: rows 30, 26 and 23 are read at the object in
the lean form, at the text layer, by the procedure above, and landed: their extracts
`reading_pass/extracts/karystinaios-foscarin-widmer-2023-musical-voice-separation-as-link-prediction.md`,
`reading_pass/extracts/mcleod-steedman-undated-hmm-based-voice-separation-of-midi-performance.md` and
`reading_pass/extracts/madsen-widmer-2006-separating-voices-in-midi.md`, and the progress file's three §3 table rows,
one joint account and "Not read" line (each landing proved byte for byte). Verdicts [reading, his to overrule]: all three
NOT CENTRAL, on one ground — each separates a note list into monophonic voices, the task `FRAMEWORK.md` §5's *NOT A
LAYER* list places at L0 for a notated score [relayed through the derivation], and none decides one of the axis's four
named objects; each is routed to L0's reading. A cross-paper finding is recorded in rows 30's and 26's extracts: row 30's
stated correspondence with row 26's test sets does not hold as printed. Row 27 was not opened: capacity, judged out loud
after the third landing.
**Next within item 0:** row 27 (`docs/research_papers/2011.03028v1.pdf`, Gray & Bunescu, arXiv, 58 pp., its lean parts
only) as a comparator, read as recorded above under "How reading is now done"; the tool's map of it is in the reading
of entry 1396 (pp. 1–2 abstract and introduction, §2's opening, §§4–8 in part, §9 on p. 35; references from p. 35).
Since rows 30, 26 and 23 were all graded on the L0 ground, the reading of row 27 may first check at its pages whether
the same ground decides it, and then read only as far as that needs [reading, his to overrule]. Then onward in the
stated order, as many as capacity allows.
*That Next line is done for row 27* (added 2026-12-02, entry 1397).
**Progress on item 0, continued** (added 2026-12-02, entry 1397) [checked]: row 27 is read at the object in part, in the
lean form as a comparator, at the text layer, by the procedure above, and landed:
`reading_pass/extracts/gray-bunescu-2020-from-note-level-to-chord-level-neural-network-models-for-voice-separation.md`,
with the progress file's §3 table row, one-line account and "Not read" line (each landing proved byte for byte). The L0
ground was checked first at its pages and decides it: Definition 1 (p. 3) separates a notated score into monophonic
voices, which may share notes. Verdict [reading, his to overrule]: NOT CENTRAL, routed to L0's reading. Two findings
are recorded in its extract: pseudo-polyphony is handled by a hard-coded repeated-pitch-chain rule and not measured, so
the four group-7 rows read give no tested method for implied polyphony; and its Table 8 figures for row 23 (P 95.94,
R 70.11) match no figure printed in row 23's pages [checked at both]. The progress file's provenance line lacked the
sentence for rows 30, 26 and 23; added, as a staleness fix.
**Next within item 0:** rows 14, 15, 77 (part-writing), in §2's order of the progress file, read as recorded above under
"How reading is now done"; these are the axis's own methods, not comparators, so the lean form's full reading applies,
not the L0 check. The rest of group 7 is read first only if the user holds that step still open (carried to him, entry
1397 §3) [reading, his to overrule]. Then onward in the stated order, as many as capacity allows.
*That Next line is done for rows 14, 15 and 77* (added 2026-12-02, entry 1398).
**Progress on item 0, continued** (added 2026-12-02, entry 1398) [checked]: rows 14, 15 and 77 (the part-writing group)
are read at the object in the lean form, at the text layer — 14 and 15 whole, 77 whole but the references, figures not
viewed — and landed, each proved byte for byte:
`reading_pass/extracts/chew-huang-undated-palestrina-pal-a-grammar-checker-for-music-compositions-in-the-style-of-palestrina.md`,
`reading_pass/extracts/araujo-constante-schiavoni-deluchi-2019-harmonia-a-musescores-plugin-to-teach-music.md`,
`reading_pass/extracts/conklin-2002-representation-and-discovery-of-vertical-patterns-in-music.md`; the progress file
gains three §3 table rows, one joint one-line account, a rewritten "Not read" line and its provenance sentence, landed
once and proved. All three NOT CENTRAL [reading, his to overrule], so the part-writing group's three rows yield no
central method: row 14 is a rule checker whose rules come from Benjamin's textbook (1979), with no measurement; row 15
is a MuseScore plugin with no method described and no measurement; row 77 discovers significant per-voice interval
patterns in 185 Bach chorales, mostly cadential formulae by its abstract, measured by counts and p-values only, with no
recognition test. Two small findings in row 77's extract: its Table 1 is out of p-value order at one row with the
criterion unstated, and its prose and a figure caption word the lifted viewpoint differently.
**Where the derivation is** (added 2026-12-02, entry 1398) [checked]: `cowork_axis_slice_derivation_2026_12_01.md` is at
the repository root, not under `records/cowork/handoff/` or `ratification_surfaces/`; earlier entries name it by file
name only.
**Next within item 0:** rows 34 and 186, then 177 — group 5, the coupling of the two axes, as the order of the note
added by entry 1392 gives it. **The task changes character here** (§2 item 16): rows 34 (AnalysisGNN) and 186 (McLeod &
Rohrmeier 2024) already have extracts from earlier slices
(`reading_pass/extracts/karystinaios-hentschel-neuwirth-widmer-2025-analysisgnn-unified-music-analysis.md`, 68,946
bytes; `reading_pass/extracts/mcleod-rohrmeier-2024-chord-tone-alterations-suspensions.md`, 5,377 bytes) [checked at
the folder listing]. **Procedure** [reading, his to overrule]: (1) settle from the record whether each gets a new
extract or an axis section in its existing one — the progress file §2 says it is settled when reached, and the note
added by entry 1392 proposed axis sections; search the existing extracts for their section headings and coupling
paragraphs, never read whole; (2) find the papers' paths in `docs/research_papers/README.md` and the derivation (both
searched); (3) stage the papers with `reading_pass/tools/paper_digest.py` and the progress file in one call, run `map`,
and read in the lean form only the parts that bear on the coupling of the two axes; (4) land and prove each change,
then the progress file once. **Model:** `claude-opus-5-5`. **Ambition:** unchanged, the lean form.
*That Next line is done* (added 2026-12-02, entry 1399).
**Progress on item 0, continued** (added 2026-12-02, entry 1399) [checked]: the form was settled from the record without
a question — `cowork_reading_pass_commission_2026_08_30.md` §4 requires *"Per paper, one extraction file"*, so rows 34
and 186 got an axis section added at the end of their existing extracts, everything above it untouched (the prefix
compared byte for byte), and row 177 a new extract,
`reading_pass/extracts/noden-skinner-1984-tonal-ambiguity-in-the-opening-measures-of-selected-works-by-chopin.md`.
Read at the object at the text layer in the lean form: row 34 at pp. 2–3, 8, 11–12; row 186 at pp. 1–4, the data paragraph on p. 5, pp. 8 and 10–12 (its
first at-the-object read; the 2026-08-30 pass was relayed); row 177 whole, Table 1 viewed. Each landed and proved byte
for byte; the progress file gains three §3 table rows, one joint one-line account, a rewritten "Not read" line and its
provenance sentence, landed once and proved. **All three NOT CENTRAL for the axis** [reading, his to overrule]: row 34
holds none of the axis's four objects among its twenty tasks, so it is not the joint model across the axes the
derivation asked about; row 186's suspension is an alteration of the chord label decided with no voice feature, so it
sits with the spine's publication — the open doubt is whether a prepared-and-resolved suspension should become an axis
fact, which its authors' future-work sentence points at; row 177 is an argued stance, not a method. One small finding:
two of row 177's Table 1 values (Preludes 2.08, Nocturnes 2.2) cannot be reproduced from what is printed.
**Next within item 0:** group 6, chord voicing and arrangement — row 10 (`docs/research_papers/2008_kitahara_ICMPC2008.pdf`,
Kitahara et al., ICMPC 10, 2008, 4 pp.), row 13 (`docs/research_papers/2024ULILB047.pdf`, Maccarini, doctoral thesis,
Lille 2024, 209 pp.; its lean parts only, chosen from its contents and the derivation's row), row 89
(`docs/research_papers/Extracting Patterns from Brazilian Guitar Trajano_ECAI_2006.pdf`), row 128
(`docs/research_papers/melkonian_2019_music_as_language_probabilistic_temporal_graph_grammars.pdf`) [checked at
`docs/research_papers/README.md` and the derivation's rows] — read as recorded above under "How reading is now done";
these are the axis's own objects, so the lean form's full reading applies; no change of task character. Then onward
as the order of the note added by entry 1392 gives it.
*That Next line is done* (added 2026-12-02, entry 1400).
**Progress on item 0, continued** (added 2026-12-02, entry 1400) [checked]: rows 10, 13, 89 and 128 read at the object
at the text layer in the lean form and landed, each extract proved byte for byte: row 10 whole (4 pp.); row 89 whole
(5 pp.); row 128 all but p. 3's typeclass machinery and the references; row 13 PARTIAL, by its lean parts only
(contents, abstract, chapter 3's opening and §§3.1–3.1.3 in part, chapter 6's goals, data, ground truth, evaluation and
results; the rest as its extract's banner names it). The progress file gains four §3 table rows, one joint one-line
account, a rewritten "Not read" line and its provenance sentence, landed once and proved. **All four NOT CENTRAL for
chord voicing** [reading, his to overrule]: none analyses a voicing in a score. Row 10 generates jazz organ voicings
from chord symbols with a Bayesian network, judged only by expert ratings (its outer-voice split is the doubt); row 13's
layer taxonomy is a formal account of arrangement as instrument groups with roles per measure, routed to the texture
rows, its corpus to measurement design, and its blend classifier is near-tied with a rule-based baseline on a test set
chosen by that baseline's extremes; row 89 discards pitch by design; row 128 has no measured result. One small finding,
recorded in its extract only: row 10's Table 2 counts sum to 698 where its design gives 598 (row 13's Table 3.1 was
checked the same way and agrees).
**Next within item 0:** the order of the note added by entry 1392 has reached its item (7): *"last and only if the
stopping rule has not fired: 9, 66, 92, 101, 148, 163, 55, 76, 156, 19 to 21"*. Whether the stopping rule (recorded
above as what follows from the user's words, a reading his to correct: read in order of importance, *"stopping when each step has either a
coherent method that fits the rest or is shown to be a bounded gap"*) has fired is a judgment the record does not
settle, so it is put to the user by the next sitting as a decision surface, with the facts: which of the axis's four
objects now have a CENTRAL row, and which have none [reading]. No reading of item (7) before his ruling.
*That Next line is done* (added 2026-12-02, entry 1401).
**Progress on item 0, continued** (added 2026-12-02, entry 1401) [checked]: the stopping-rule question was put to the
user as a decision surface, delivered as text, and the choice asked in a separate later turn. The facts it rested on,
from the progress file's §2 and §3 and the Centrality sections of the ten CENTRAL extracts: the accepted melodic phrase
has seven CENTRAL rows (1, 2, 3, 7, 8, 62, 67), each with a method of its own; part-writing (14, 15, 77) and chord
voicing (10, 13, 89, 128) have none, and no row of item (7) belongs to either; the stock outer-voice patterns have three
CENTRAL rows (16, 17, 18), each with a stated doubt, and four unread rows in item (7) (163, 55, 76, 156); texture (19 to
21) is unread and its belonging to the axis unknown. **The user's ruling, 2026-12-02, 09:14: "c"**, choosing option C:
read only rows 163, 55, 76, 156 and 19, 20, 21, in the lean form; stop for the accepted melodic phrase (rows 9, 66, 92,
101, 148 not read for the axis); part-writing and chord voicing to be written up as bounded gaps in the detail
specification. **Stated, not ruled:** the rest of group 7 (stream separation) is not read, because each of its four read
rows (30, 26, 23, 27) was graded the earlier layer's by the charter's placement [reading, his to overrule]. This changes
no algorithm and no specification. One record correction: entry 1400 §3 step 2 named an extract section "Whether the
method belongs to the axis"; none of the ten CENTRAL extracts has it, and the Centrality section was read in its place.
**Next within item 0:** read rows 163 (Sears, *The Classical Cadence as a Closing Schema*, PhD thesis, McGill, 2016,
`sears_2016_mcgill_phd_thesis_classical_cadence_closing_schema.pdf`), 55 (Giraud, Groult, Leguy & Levé, *Computational
Fugue Analysis*, CMJ 2015, `2015-cmj-fugues.pdf`), 76 (Smith, *Computer Aided Statistical Analysis of Motive Use and
Compositional Idiom*, MMus thesis, Sydney, 2012), 156 (Long, *Reassessing the Plagal Cadence in Byrd and Morley*, MTO
2022, with its examples file), then 19 (Giraud and others, *Towards Modeling Texture in Symbolic Data*, ISMIR 2014), 20
(Parada-Cabaleiro and others, *Automatic Recognition of Texture in Renaissance Music*, ISMIR 2021) and 21 (Simonetta and
others, *A Convolutional Approach to Melody Line Identification in Symbolic Scores*, arXiv 1906.10547), in the lean form;
file names as the derivation `cowork_axis_slice_derivation_2026_12_01.md` gives them, the folder to be confirmed at the
listing; for rows 19 to 21 the derivation gives no file name. Each reading records first whether the method is the axis's
at all. Then the reading slice closes for the axis, by the ruling above.
*That Next line is done for rows 163, 55, 76, 156 and 19* (added 2026-12-02, entry 1402).
**Progress on item 0, continued** (added 2026-12-02, entry 1402) [checked at each extract as landed]: rows 163, 55,
76, 156 and 19 read in the lean form, each extract landed and proved by staging back and comparing, and recorded in
the progress file's §3 with its table rows and one-line accounts. All five NOT CENTRAL [reading, open to the user],
each with its doubt stated in its extract. Row 163 (a 539-page thesis) read by its lean parts only: the abstract and
chapter 4, which fitted the sitting. Row 19 is recorded as bearing on the axis in part: its detector finds parallel
and doubled motion without voice separation, a fact part-writing and chord voicing read. No falsifier, so no STOP.
The sitting stopped before row 20 at a verified point: one degradation tell had appeared (a claim first written
from the reading tool's map instead of the page, corrected at the page before landing) and the context was heavy.
Row 163's extract needed one re-commit from a fresh container filename (§2 item 15). This changes no algorithm and
no specification.
**Next within item 0:** read rows 20 (Parada-Cabaleiro, Schmitt, Batliner, Schuller & Schedl, *Automatic Recognition of
Texture in Renaissance Music*, ISMIR 2021, `docs/research_papers/104343.pdf`, identified by
`docs/research_papers/README.md`, 9 pp.) and 21 (Simonetta, Cancino-Chacón, Ntalampiras & Widmer, *A Convolutional
Approach to Melody Line Identification in Symbolic Scores*, arXiv 1906.10547, `docs/research_papers/1906.10547v1.pdf`,
8 pp.), in the lean form, each first recording whether its method is the axis's at all. Then the reading slice closes
for the axis, by the ruling above.
*That Next line is done* (added 2026-12-02, entry 1403).
**Progress on item 0, continued** (added 2026-12-02, entry 1403) [checked at each extract as landed]: rows 20 and 21
read in the lean form, each extract landed and proved by staging back and comparing, and recorded in the progress
file's §3 with two table rows and one joint one-line account; its "Not read" line now says the seven rows of the
ruling "c" are read. Both NOT CENTRAL [reading, open to the user], each with its doubt in its extract. Row 21 bears on
which line carries the melodic phrase; its results are given only as plots, read approximately from a rendered page.
No falsifier, so no STOP. **The reading slice is closed for the axis**, by the ruling "c". The sitting stopped after
landing, without writing the closing decision surface entry 1402 §3 gave it: two degradation tells had appeared, both
claims about row 21's results, one written from a coarse view of a plot and one against a caption already read, each
corrected at the page before landing [checked at the landed extract]. This changes no algorithm and no specification.
**Next within item 0:** the change of task character from reading to the axis's detail specification work, with
part-writing and chord voicing as bounded gaps (the ruling "c"), put to the user as a decision surface carrying the
procedure, the standing reads, the model and the ambition for that work (ruling 5 of 2026-11-27, §2 item 9; §2 item
16), by a new writing sitting.
*That Next line is done* (added 2026-12-02, entry 1404).
**Progress on item 0, continued** (added 2026-12-02, entry 1404) [checked]: the decision surface
`ratification_surfaces/cowork_axis_specification_route_surface_2026_12_02.md` was landed, proved byte for byte (its
first commit wrote the copy from before a last edit, as §2 item 15 warns, and was committed again from a fresh container
filename, then identical) and delivered whole as text; its two questions were put alone, one per turn. **The user's
rulings, 2026-12-02: "B" (10:05)** — the axis's specification is written by the lean route: the axis's shape first;
ONE new file in the six-field form, object by object, the outgoing design and the axis study not opened during
derivation; comparison against them inside the same file per object; one decision surface per object, his words
written in place by Cowork, no applier run for the new unratified file; one ratification act; Claude Code only for
landing runs and applier edits to ratified files. It amends Ruling 1 of 2026-11-30 in those four declared places.
**"b" (10:08)** — the second extraction owed for the ten CENTRAL papers is made per load-bearing claim, when the
statement resting on it is written: the page read afresh, the claim written from it, then compared with the first
extract; a CENTRAL paper nothing rests on carries none until something does — a declared narrowing of `CLAUDE.md`'s
theory-grounding corollary and the commission's §4 for this derivation. Both in
`records/cowork/rulings/cowork_rulings_2026_12_02_axis_specification_route_sitting.md`. The standing reads, the model
(`claude-opus-5-5`) and the ambition (a coherent baseline; each step a six-field method or a bounded gap) are the
surface's §5, ratified with Ruling 1 by not being overruled. This changes no algorithm and no specification.
**Next within item 0:** the axis's shape act (Ruling 1 step 1), by a new writing sitting, under the surface's §5 reads:
for each of the four objects of `FRAMEWORK.md` §5's second-axis section, what it receives (L0's notated voices; the
spine's published facts), what it delivers, and whether it is a method (from the CENTRAL rows) or a bounded gap
(part-writing and chord voicing by the ruling "c"); one placement statement each for texture and stream separation;
written as the opening of the new specification file `cowork_derived_specification_voice_leading_axis_2026_12_02.md`
(the repository root, beside the L3 file), landed and proved. If the shape needs an amendment to `FRAMEWORK.md`, that
is put to the user as a surface of its own before the derivation proceeds. Then the derivation object by object, as
Ruling 1 gives it.
*That Next line is done* (added 2026-12-02, entry 1405).
**Progress on item 0, continued** (added 2026-12-02, entry 1405) [checked]: the axis's shape act is written and landed,
proved byte for byte, as the opening of `cowork_derived_specification_voice_leading_axis_2026_12_02.md` (repository
root): eight shape statements in the six-field form — the four objects as the axis's units; what the axis receives
(L0's notated record; L1's per-voice relations and chordal count, metric strength and notated boundary evidence; L2's
and L3's published facts, none recomputed); stream separation not the axis's (the notated voice is the line); the
accepted melodic phrase a method (baseline chosen among rows 1, 2, 3, 7, 8, 62, 67 at its derivation); the stock
outer-voice patterns a method for a baseline in row 18's two-step shape extended to the outer pair, with the protovoice
route of rows 16 and 17 a rival whose search half is a bounded gap; part-writing and chord voicing bounded gaps; texture
not an object. Three Ruling 2 second extractions made at the page (row 1 pp. 1–2; row 17 p. 223; row 18 [3.1]–[3.5],
[4.6], [4.8], [6.4]), all agreeing, one paragraph citation in row 18's extract differing ([3.5] for the key-finder, at
the page [4.6] and [4.8]), recorded in the file's §4, the extract not edited. **The user's ruling "A" (10:20)** on
`ratification_surfaces/cowork_axis_consume_line_surface_2026_12_02.md`: `FRAMEWORK.md`'s second-axis section gains a
*Consumes* line (L0's notated record and the spine's published facts; a declared catalogue of the stock patterns as fixed
reference knowledge) and the boundary table a row L0 → voice-leading axis; with it, shown and not asked, the charter's L1
*Publishes* list gains the per-voice relations and the chordal count (staleness). Recorded in
`records/cowork/rulings/cowork_rulings_2026_12_02_axis_consume_line_sitting.md`, written in place in the new file. This
amends documentation only and changes no algorithm.
**Next within item 0:** the derivation of the first object, the accepted melodic phrase, in the new file, by a new
writing sitting (Ruling 1 of 2026-12-02, step 2), then its comparison step and its decision surface. **Owed, not yet
placed:** the edit list for `FRAMEWORK.md` carrying Ruling 1 of the consume-line record and its staleness fix, written
and checked by a Cowork sitting before the next landing run, applied by the applier through Claude Code with that run.
*That Next line is done in part* (added 2026-12-02, entry 1406): the derivation is written; the comparison step and the
decision surface are not.
**Progress on item 0, continued** (added 2026-12-02, entry 1406) [checked]: the accepted melodic phrase is derived and
landed, proved byte for byte, as §5 of `cowork_derived_specification_voice_leading_axis_2026_12_02.md`: six statements
MP-1 to MP-6 — L1's per-voice relations read as the line's three quantities; LBDM's change-and-proximity strength (row 1)
as the baseline at provisional values; per voice the strength, the local-peak candidates, a principal set by Simple
Picker (row 2) at a provisional *k*, the other candidates as rivals, the strength an unvalidated mass, whole-segmentation
rivals a bounded gap; the other six CENTRAL methods as recorded rivals; a chordal voice's pitch quantity left out and
marked; L1's flags and metric class admitted only by held-out measurement. Ruling 2 comparisons at seven papers' text
layers, all agreeing. **Open question 2 put, not settled:** the per-voice strength is in substance the per-voice half of
the former phrase-boundary primitive that L3 holds as evidence (L3-S8, L3-S9 (i)); D-479 (LIVE) publishes per-voice and
texture boundaries and is not named in the L3 file; L3-S42 gives the per-voice phrase to the axis. This changes no
algorithm and no ratified specification.
**Next within item 0:** the comparison step for the accepted melodic phrase (the outgoing axis design and the axis study
at their melodic-phrase sections) and its decision surface, open question 2 first, by a new writing sitting (entry 1406
§3). Then the second object.
*That Next line is done* (added 2026-12-02, entry 1407): the comparison and the decision surface are written and ruled.
**Progress on item 0, continued** (added 2026-12-02, entry 1407) [checked]: the comparison is §6 of the axis file — no claim
of §5 contested at the sections read; four additions made to §5 as draft text (MP-3 rests and elision as a bounded gap;
MP-4 the Essen collection held but off-repertoire, a staleness fix; MP-5 top-note as a rival admitted by measurement;
MP-6 L3's phrase ends as a candidate term). The surface `ratification_surfaces/cowork_melodic_phrase_surface_2026_12_02.md`
was ruled **"D"** (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_02_melodic_phrase_surface_sitting.md`): the
axis computes and publishes the three weight-free per-voice profiles (MP-3 (e), the home of D-479's per-voice half); L3
reads them as fitted terms. The decided arithmetic is unchanged; L3's algorithm as specified changes where its input comes
from. Written in place in the axis file.
**Next within item 0:** the derivation of the second object, the stock outer-voice patterns (shape statement 5, open
question 3), in the axis file, by a new writing sitting (entry 1407 §3); then its comparison and its surface.
**Owed, not yet placed, now two rulings:** one edit list, written and checked by a Cowork sitting before the next landing
run, applied by the applier through Claude Code with that run, carrying (1) Ruling 1 of the consume-line record with the
L1 list's staleness fix (`FRAMEWORK.md`) and (2) Ruling 1 of the melodic-phrase surface record: L3-S42 (i) amended to name
the one read; L3's *Consumes* line in `FRAMEWORK.md` naming the axis's per-voice profiles, with the coherence review told
this one fact is settled; a note in the L3 file that D-479's texture half is L3's and its per-voice half the axis's.
*That Next line is half done* (added 2026-12-02, entry 1408): the derivation is written; its comparison and surface
are not.
**Progress on item 0, continued** (added 2026-12-02, entry 1408) [checked]: §7 of the axis file derives the stock
outer-voice patterns in six statements, SP-1 to SP-6 — the outer lines as L1's highest and lowest sounding pitch per
slice, not notated voices (open question 3, settled subject to ruling; the notated voices a rival); one structural tone
per window by row 18's onset and contiguity points, the windows L2's principal spans, fixed windows as rival reductions;
scale degrees read against L2's tonality under each whole reading; exact two-line matching of a declared catalogue,
one-line and every-second-window matches as rivals, tolerant matching a bounded gap; a uniform stand-in mass, row 17's
classifier the recorded rival, the protovoice route unchanged; further terms admitted by measurement. Every value
provisional. **Open question 5 put, not settled:** whether the axis's declared catalogue and L3's catalog of named
progressions (which holds line-defined entries matched on chords only, D-507) are one catalogue or two. Ruling 2
comparisons in §4; one citation differs in row 17's extract (p. 79, not pp. 74, 77). This changes no algorithm and no
ratified specification.
**Next within item 0:** the comparison of §7 with the outgoing documents (the outgoing axis design and the idiom study
at their stock-pattern sections), then its decision surface — open question 3 and open question 5 — by a new writing
sitting (entry 1408 §3). Then the next object, in the order the route ruling gives.
*That Next line is done* (added 2026-12-02, entry 1409).
**Progress on item 0, continued** (added 2026-12-02, entry 1409) [checked]: §8 of the axis file compares §7 with the
outgoing documents (C-11 to C-19): no paper claim contested; SP-1 found to falsify shape statement 3 as worded (C-12);
open question 5 answered from the record — two catalogues, the catalog of named progressions keeping each pattern's chord
half, the axis's catalogue its outer-line half, one entry identity in both (C-17; D-408, D-507's home), subject to the
user; two conditions added to SP-6 (acyclicity for L3 terms; the held Mozart schema annotations). The surface
`ratification_surfaces/cowork_outer_lines_surface_2026_12_02.md` was ruled **"A"** (Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_12_02_outer_lines_surface_sitting.md`): the outer lines are the sounding
extremes; shape statement 3 reworded to admit a line built without inference from L1's published facts. Written in place
in the axis file. No ratified specification and no decided algorithm changes; nothing is added to the owed edit list.
The user's frame, given with the ruling: the axis draft is to be coherent enough to compare with the external research
compilation of the upcoming task, not final.
**Next within item 0:** the derivation of the third and fourth objects, part-writing and chord voicing and arrangement
(shape statements 6 and 7, both bounded gaps), in the axis file, by a new writing sitting (entry 1409 §3); then their
comparison and surface.
*Its first half is done* (added 2026-12-02, entry 1410).
**Progress on item 0, continued** (added 2026-12-02, entry 1410) [checked]: §9 (part-writing, PW-1 to PW-4) and §10
(chord voicing and arrangement, VC-1 to VC-3) of the axis file are written, both as the bounded gaps the ruling "c" made
them; no row read gives an analysis method, no candidate is adopted, and no paper page was re-read. Dissonance treatment
is read from L2's elaboration relation (PW-4). Each object has a part that needs no decision — relative motion and
vertical intervals (PW-2); the per-slice distribution, doubling, omission and spacing (VC-1) — recorded and not
published, since shape statements 6 and 7 as ruled publish nothing beyond the stand-in: open questions 6 and 7 of the
axis file, for the user. No ratified specification and no decided algorithm changes; nothing is added to the owed edit
list.
**Next within item 0:** the comparison of §9 and §10 with the outgoing documents, and their decision surface on open
questions 6 and 7, by a new sitting (entry 1410 §3). With that the axis's four objects are derived and compared, and the
axis draft is ready for the comparison with the external research compilation the user named on 2026-12-02.
*Its comparison half is done* (added 2026-12-02, entry 1410's next sitting).
**Progress on item 0, continued** (added 2026-12-02, entry 1410's next sitting) [checked]: §11 of the axis file
compares §9 and §10 with the outgoing documents (C-20 to C-28): no paper claim contested; additions marked in PW-2 (the
unit of "kept" in parallel motion; the decision-free part's domain is every onset of either voice and needs no L2
reading), PW-3 (a chordal-voice candidate; rules over scale degrees and leaps; ground-truth routes) and VC-2 (the
dictionary's §5.3 exclusion). Carried to the coherence review: the advisory's home (C-20) and the outgoing texture
classifier against shape statement 8 (C-27). Open questions 6 and 7 judged to leave no real choice [reading]: the
ruling "c" made the two objects gaps because no read row gave a method, and the decision-free parts need none; the
principles favour publishing them. No decision surface with alternatives; the user is asked by this sitting, in a
later turn, to ratify the derivation (D-599) or overrule it. Nothing in shape statements 6 and 7, PW-2 or VC-1 is
changed before he speaks. No ratified specification and no decided algorithm changes; nothing is added to the owed
edit list.
**Next within item 0:** the user's word on open questions 6 and 7; then, if ratified, the edits to shape statements 6
and 7, PW-2 and VC-1 written in place, and the handoff entry.
*That Next line is done* (added 2026-12-02, entry 1411).
**Progress on item 0, continued** (added 2026-12-02, entry 1411) [checked]: the user ratified the derivation, **"yes"**
(Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_02_part_writing_voicing_sitting.md`): the decision-free parts
of part-writing (relative motion and the spelled vertical intervals, at every onset of either voice, no L2 reading) and
of chord voicing (per slice and reading: distribution, doubling, omission, spacing) are published at the baseline; the
rest of each stays a bounded gap. Written in place in the axis file, former wording kept. With that the axis's four
objects are derived and compared, and the axis draft is ready for the comparison with the external research
compilation the user named on 2026-12-02. No ratified specification and no decided algorithm changes; nothing is added
to the owed edit list.
**Next within item 0:** the comparison with the external research compilation — a different kind of work, so its
procedure, reading list, model and ambition are put to the user first (§2 items 9 and 16), by a new sitting (entry 1411
§3).
*That Next line is done* (added 2026-12-02, entry 1412).
**Progress on item 0, continued** (added 2026-12-02, entry 1412) [checked]: the decision surface
`ratification_surfaces/cowork_next_work_after_axis_draft_surface_2026_12_02.md` was landed, proved byte for byte and
delivered whole as text; its question was put in a later turn. **The user's ruling, 12:09: "Yes, do B. The external
research project is nearing completion, but is not there yet."** (Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_12_02_next_work_after_axis_draft_sitting.md`): the owed edit list of the
two rulings (the consume-line record's Ruling 1 with the L1 list's staleness fix; the melodic-phrase record's Ruling 1)
and the landing of the untracked files, the axis draft among them, come before the comparison; the edit list is exactly
those two rulings. The comparison with the compilation waits for the user's word that it is ready [reading, from his
words]; the surface's §3 stands as its plan. The model for the Claude Code runs is not decided. This changes no
algorithm and no specification.
**Next within item 0:** the edit list and the Claude Code handover under route C (§3 item 8), by a new writing sitting
(entry 1412 §3); then the runs, verified as the first act of the sitting after.
*That Next line is done in its writing half* (added 2026-12-02, entry 1413).
**Progress on item 0, continued** (added 2026-12-02, entry 1413) [checked]: only two pieces of the owed edit list had
words a ruling adopted (the axis's *Consumes* line and the L0 → axis row); the L1 staleness fix, the four parts of the
melodic-phrase ruling and every amendment note had none, so by §3 item 7 their words were proposed on
`ratification_surfaces/cowork_edit_list_wordings_surface_2026_12_02.md` (P1 to P8) and **ratified "yes"** (Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_12_02_edit_list_wordings_sitting.md`). Written: the edit list
`records/cowork/edit_lists/edit_list_axis_consume_and_profiles_2026_12_02.md` (nine edits, two files, route C header,
replayed over container copies); and a correction of the landing-run instruction, which did not land the axis draft or
the `reading_pass/` files and now does. The axis file's open question 4 gained its settled-for-one-fact line
(staleness). This changes no algorithm beyond the melodic-phrase ruling's change of input source.
**Next within item 0:** a NEW Cowork sitting, which wrote none of it, checks the edit list and the corrected landing
instruction and records its check in each banner (entry 1413 §3); then it hands the landing run and the applier run to
the user for Claude Code; then the runs are verified as the first act of the sitting after.
*That Next line is done in its checking half, not in its handover half* (added 2026-12-02, entry 1414).
**Progress on item 0, continued** (added 2026-12-02, entry 1414) [checked]: the edit list was checked at the objects
(start blobs in the start commit's tree, an independent replay giving H4's after-blobs, every word against P1 to P8) and
needed no correction; its banner records the check. The landing instruction's five changes hold against Ruling 1 (c),
but the new §0 sentence said every writing-side file other than an edit list goes by the landing run, which is wider
than the ruling and conflicts with the instruction's own §1 check 4 (a modified applier-run instruction goes by the
applier run); narrowed in place, former wording kept. By the banner rule that one correction needs a check by a sitting
other than 1413 and 1414. Also fixed: the wordings surface §2 named the *Beside* note P7 where §3 and the ruling record
name it P8. No algorithm and no specification changes.
**Next within item 0:** a NEW Cowork sitting checks the landing instruction's corrected §0 sentence and records the
check in its banner (entry 1414 §3); then it hands the landing run and the applier run to the user for Claude Code; then
the runs are verified as the first act of the sitting after.
**Progress on item 0, continued** (added 2026-12-02, entry 1415) [checked]: the landing instruction's corrected §0
sentence was checked by a sitting that made neither correction, against Ruling 1 (c) read through the surface's
alternative C, and against §0, §1 check 4, act 2 and §5; it agrees, no correction; the banner records the check. Both
instructions now carry the checks their banners ask for. The landing run and then the applier run were handed to the
user for Claude Code (entry 1415 §4). No algorithm and no specification changes.
**Next within item 0:** the two runs, landing run first; then the next writing sitting verifies both as its first act
(§3 item 8).
**Progress on item 0, continued** (added 2026-12-02, entry 1416) [checked]: the landing run is verified at its report
and its commits (`8f7482a55f`, `fb591a1786`, report `d27afe341d`); its end-state guard run was restored, not committed.
The cause: an axis section appended to the McLeod–Rohrmeier extract now follows a cut that `gen_derivation_boot_pack.py`
declares to run to the end, for the frozen subjects `l2` and `l3`. The repair dispatch
`records/cc/instructions/cc_instruction_frozen_extra_append_repair_2026_12_02.md` makes the tool print, not stop, for a
frozen subject only, and then runs the landing run in the same Claude Code session, whose act 4 brings the guard record
back in line. The landing instruction is corrected to land the root `cowork_*.md` files (the slice derivation was left
behind) and the two bibliography files. The applier run was NOT run and waits. No algorithm and no specification
changes. **The user's rule of 2026-12-02 (entry 1416 log):** one and only one instruction at a time.
**Next within item 0:** a NEW Cowork sitting checks the dispatch and the correction and hands the dispatch alone; on the
run's closing message it hands the applier run alone, writing nothing (entry 1416 §3 and §4).
*That Next line is done in its checking half* (added 2026-12-02, entry 1417).
**Progress on item 0, continued** (added 2026-12-02, entry 1417) [checked]: the repair dispatch and the landing
instruction's correction were checked at the objects by a sitting that wrote neither; no correction to either; each
banner records the check. The repair dispatch was handed to the user alone (entry 1417 §4). No algorithm and no
specification changes.
**Next within item 0:** the repair run, which runs the landing run in the same session; on its closing message this
sitting compares the last sentence and, if it matches, hands the applier run alone, writing nothing; then the next
writing sitting verifies all three runs as its first act (§3 item 8).
**The order as it stood before, kept:**
1. **What comes next is put to the user** as a decision surface, by a new writing sitting (added 2026-11-30, entry
   1357) [reading]. The choice is among the items under *Owed* below and the work *After the L3 cycle*. Since that
   work is of a different kind, the surface also carries the standing reads for it (ruling 5 of 2026-11-27, §2 item 9).
   **Written and withdrawn** (added 2026-11-30, entry 1358) [checked]: `ratification_surfaces/cowork_next_work_after_l3_cycle_surface_2026_11_30.md`
   was delivered and then withdrawn for correction, not ruled on; the rewrite, with the voice-leading axis design
   document and the coupling question placed properly, is entry 1358 §3's. The item's text above is kept as it stood.
2. **The later applier runs**, family by family, under route C: an edit list written and checked; the landing run if
   any handoff file is untracked; then the applier run; each verified as the first act of the next writing sitting
   before the next edit list is written against the amended text.
   **Settled from the record: no family edit list is waiting or owed** (added 2026-11-30, entry 1357) [reading, on the
   following]. `FRAMEWORK.md` §5 has no layer after L3 [checked at its headings]. No family ruling record in
   `records/cowork/rulings/` is dated after 2026-11-08 [checked at the folder listing]. All the L3 ratification act's
   amendments went into its two edit lists (Ruling 1 of
   `records/cowork/rulings/cowork_rulings_2026_11_30_l3_act_edit_list_cut_sitting.md`) [checked], both applied and
   verified (this section's Done line, entries 1347 and 1354) [relayed]. The 55 L3 family ruling records were applied by
   the L3 application, closed with session 41 (§5) [relayed]. This step stands for any later ruling that carries an edit
   list.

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
lines; one input to the coherence review. Updated by the sitting booted on entry 1356 (its handoff entry 1357),
2026-11-30: §6's Done line; a new Next item 1; a settled note under Next item 2, whose text is kept as it stood.
Updated by the sitting booted on entry 1357, 2026-11-30: §4's statement that the L3 amendments are not yet ratified,
overtaken by the L3 ratification act, corrected with its former wording kept; and §6 Next item 1's note that the
surface was written and withdrawn (its handoff entry 1358). Updated by the sitting booted on entry 1358, 2026-11-30:
§6's Done line gains the ruled next-work surface; §6 gains Next item 0 (the axis's route), the earlier Next list kept
as it stood (its handoff entry 1359). Updated by the sitting booted on entry 1360, 2026-11-30: §6 gains a progress
note under Next item 0, nothing removed (its handoff entry 1361). Updated by the sitting booted on entry 1361,
2026-12-01: §6 gains a second progress note under Next item 0, nothing removed (its handoff entry 1362). Updated by the sitting booted on entry 1362, 2026-12-01: §6 gains a third progress
note under Next item 0, nothing removed (its handoff entry 1363). Updated by the sitting booted on entry 1363,
2026-12-01: §6 gains a fourth progress note under Next item 0, nothing removed (its handoff entry 1364). Updated by the
sitting booted on entry 1364, 2026-12-01: §6 gains a fifth progress note under Next item 0, nothing removed (its handoff
entry 1365). Updated by the sitting booted on entry 1365, 2026-12-01: §6 gains a sixth progress note under Next item 0,
nothing removed (its handoff entry 1366). Updated by the sitting booted on entry 1366, 2026-12-01: §6 gains a seventh
progress note under Next item 0, nothing removed (its handoff entry 1367). Updated by the sitting booted on entry 1367,
2026-12-01: §6 gains an eighth progress note under Next item 0, nothing removed (its handoff entry 1368). Updated by the
sitting booted on entry 1368, 2026-12-01: §6 gains a ninth progress note under Next item 0, nothing removed (its handoff
entry 1369). Updated by the sitting booted on entry 1369, 2026-12-01: §6 gains a tenth progress note
under Next item 0, nothing removed (its handoff entry 1370). Updated by the sitting booted on entry 1370, 2026-12-01:
§6 gains an eleventh progress note under Next item 0, nothing removed (its handoff entry 1371). Updated by the
sitting booted on entry 1371, 2026-12-01: §6 gains a twelfth progress note under Next item 0, nothing removed (its
handoff entry 1372). Updated by the sitting booted on entry 1372, 2026-12-01: §6 gains a thirteenth progress note under
Next item 0, nothing removed (its handoff entry 1373). Updated by the sitting booted on entry 1373, 2026-12-01: §6
gains a fourteenth progress note under Next item 0, nothing removed (its handoff entry 1374). Updated by the sitting booted on entry 1374, 2026-12-01: §6 gains a fifteenth progress note under Next item 0,
nothing removed (its handoff entry 1375). Updated by the sitting booted on entry 1375, 2026-12-01: §6 gains a
sixteenth progress note under Next item 0, nothing removed (its handoff entry 1376). Updated by the sitting booted on
entry 1376, 2026-12-01: §6 gains a seventeenth progress note under Next item 0, nothing removed (its handoff entry
1377). Updated by the sitting booted on entry 1377, 2026-12-01: §6 gains an eighteenth progress note under Next item 0,
nothing removed (its handoff entry 1378). Updated by the sitting booted on entry 1378, 2026-12-01: §6 gains a
nineteenth progress note under Next item 0, nothing removed (its handoff entry 1379). Updated by the sitting booted on
entry 1379, 2026-12-01: §6 gains a twentieth progress note under Next item 0, nothing removed (its handoff entry 1380). Updated by the sitting
booted on entry 1380, 2026-12-01: §6 gains a twenty-first progress note under Next item 0, nothing removed (its handoff
entry 1381). Updated by the sitting booted on entry 1381, 2026-12-01: §6 gains a twenty-second progress note under Next
item 0, nothing removed (its handoff entry 1382). Updated by the sitting booted on entry 1382, 2026-12-01: §6 gains a
twenty-third progress note under Next item 0, nothing removed (its handoff entry 1383). Updated by the sitting booted
on entry 1383, 2026-12-01: §6 gains a twenty-fourth progress note under Next item 0, nothing removed (its handoff entry
1384). Updated by the sitting booted on entry 1384, 2026-12-01: §6 gains a twenty-fifth progress note under Next item 0,
nothing removed (its handoff entry 1385). Updated by the sitting booted on entry 1385, 2026-12-01: §6 gains a
twenty-sixth progress note under Next item 0, nothing removed (its handoff entry 1386). Updated by the sitting booted on
entry 1386, 2026-12-01: §6 gains a twenty-seventh progress note under Next item 0, nothing removed (its handoff entry
1387). Updated by the sitting booted on entry 1387, 2026-12-01: §6 gains a twenty-eighth progress note under Next item
0, nothing removed (its handoff entry 1388). Updated by the sitting booted on entry 1388, 2026-12-01: §6 gains a
twenty-ninth progress note under Next item 0, nothing removed (its handoff entry 1389). Updated by the sitting booted on
entry 1389, 2026-12-01: §6 gains a thirtieth progress note under Next item 0, nothing removed (its handoff entry 1390). Updated by the sitting
booted on entry 1390, 2026-12-01: §6 gains a thirty-first progress note, the user's direction of 2026-12-01 on how
ambitious the work is now, and a new Next line under item 0, nothing removed (its handoff entry 1391). Updated by the
sitting booted on entry 1391, 2026-12-02: §6 gains a thirty-second progress note (the overlap check done) and a new Next
line under item 0, the former Next line kept, nothing removed (its handoff entry 1392). Updated by the sitting booted
on entry 1392, 2026-12-02: §6 gains a thirty-third progress note (row 16 read and landed) and a new Next line under item
0 (row 17), the former Next line kept, nothing removed (its handoff entry 1393). Updated by the sitting booted
on entry 1393, 2026-12-02: §6 gains a thirty-fourth progress note (row 17 read in part and landed) and a new Next line
under item 0 (row 32), the former Next line kept with a note that it is done, nothing removed (its handoff entry 1394).
Updated by the sitting booted on entry 1394, 2026-12-02: §6 gains a thirty-fifth progress note (rows 32, 164 and 18 read
and landed), the user's words of that sitting on how reading is done with the procedure that follows from them, and a new Next line
under item 0 (row 30 onward), the former Next line kept with a note that it is done; §2 gains item 16, the user's rule of
2026-12-02 on optimizing each change of task character; nothing removed (its handoff entry 1395).
Updated by the sitting booted on entry 1395, 2026-12-02: §6 gains a thirty-sixth progress note (rows 30, 26 and 23 read
and landed) and a new Next line under item 0 (row 27), the former Next line kept with a note that it is done for three
rows; §2 item 15 gains the fresh-filename practice; nothing removed (its handoff entry 1396).
Updated by the sitting booted on entry 1396, 2026-12-02: §6 gains a thirty-seventh progress note (row 27 read in part
and landed) and a new Next line under item 0 (rows 14, 15, 77), the former Next line kept with a note that it is done;
nothing removed (its handoff entry 1397).
Updated by the sitting booted on entry 1397, 2026-12-02: §6 gains a thirty-eighth progress note (rows 14, 15 and 77 read
and landed), a note on where the derivation is, and a new Next line under item 0 (rows 34, 186, then 177, with the
procedure for the change of task character), the former Next line kept with a note that it is done; nothing removed
(its handoff entry 1398).
Updated by the sitting booted on entry 1398, 2026-12-02: §6 gains a thirty-ninth progress note (rows 34, 186 and 177
read and landed, the form settled from the record) and a new Next line under item 0 (rows 10, 13, 89, 128), the former
Next line kept with a note that it is done; nothing removed (its handoff entry 1399).
Updated by the sitting booted on entry 1399, 2026-12-02: §6 gains a fortieth progress note (rows 10, 13, 89 and 128
read and landed) and a new Next line under item 0 (the stopping-rule question before item (7) of the order), the former
Next line kept with a note that it is done; nothing removed (its handoff entry 1400).
Updated by the sitting booted on entry 1400, 2026-12-02: §6 gains a forty-first progress note (the stopping-rule
surface and the user's ruling "c") and a new Next line under item 0 (rows 163, 55, 76, 156, 19, 20, 21), the former
Next line kept with a note that it is done; nothing removed (its handoff entry 1401).
Updated by the sitting booted on entry 1401, 2026-12-02: §6 gains a forty-second progress note (rows 163, 55, 76, 156
and 19 read and landed) and a new Next line under item 0 (rows 20, 21), the former Next line kept with a note that it
is done for those five rows; nothing removed (its handoff entry 1402).
Updated by the sitting booted on entry 1402, 2026-12-02: §6 gains a forty-third progress note (rows 20 and 21 read
and landed; the slice closed for the axis) and a new Next line under item 0 (the decision surface on the change to
the detail specification work), the former Next line kept with a note that it is done; nothing removed (its handoff
entry 1403).
Updated by the sitting booted on entry 1403, 2026-12-02: §6 gains a forty-fourth progress note (the route surface and
the user's rulings "B" and "b") and a new Next line under item 0 (the axis's shape act), the former Next line kept with
a note that it is done; nothing removed (its handoff entry 1404).*
