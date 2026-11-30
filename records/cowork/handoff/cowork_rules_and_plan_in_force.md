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
3. **`rebuild.py` stands beside the applier until the first applier run, which removes it** and updates the README's
   applier section, its `rebuild.py` row and its banner in the same commit (Ruling 1 of
   `records/cowork/rulings/cowork_rulings_2026_11_29_rebuild_transition_sitting.md`, "A"; the advance ratification #23
   requires) [checked].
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

**Done, so not listed further:** the pilot (applier established, entry 1295); this standing file (entry 1297); the
split's decision surface and its two rulings (entry 1298); the split's step a, the classification of all six sections,
in `ratification_surfaces/cowork_claude_md_split_classification_2026_11_29.md` (entries 1298 to 1304, the last part
landed by the sitting that wrote entry 1305); **the `CLAUDE.md` split itself, item 1 below** (updated 2026-11-29,
entry 1308): run by Claude Code in commits `32579802cc` (the writing-side files) and `500e20b16a` (the split), pushed,
and verified at the objects by the sitting booted on entry 1307; the detail is in entry 1308. Item 1's text below is
kept as it stood. **The L3 ratification act** (the *"Now first"* item below), closed with surface 11 part 2 ruled
(updated 2026-11-29, entry 1327); its text below is kept as it stood.

**Next, in this order** (Ruling 2 of the reading-list record, "2b"; entry 1296 §2 item 1) [checked]:
1. **The `CLAUDE.md` split of ruling 4 of 2026-11-27, as ruled on 2026-11-29** (updated 2026-11-29, entry 1298). How it
   is done is set by `ratification_surfaces/cowork_claude_md_split_surface_2026_11_29.md` §2 (derived, standing unless
   the user overrules) and by `records/cowork/rulings/cowork_rulings_2026_11_29_claude_md_split_sitting.md`: Ruling 1
   ("1a"), beyond the histories the narrow reasons move and each rule's purpose stays; Ruling 2 ("2a"), a second Cowork
   sitting checks the classification and the user is not asked per passage [checked]. The earlier rulings it rests on:
   Rulings 1 and 3 of `records/cowork/rulings/cowork_rulings_2026_08_17_governing_surface_split.md`; Ruling 1 of
   `…_2026_09_08_defense_satellite_sitting.md`; `…_2026_09_11_satellite_arc_close.md` [checked]. Its steps:
   a. **Classification sittings (Cowork):** done, see the *Done* line (updated 2026-11-29, entry 1305);
   **then, replacing steps b to d (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_29_split_speed_sitting.md`,
   2026-11-29, 12:16; its words govern, this is a pointer) [checked]:** three Cowork sittings and one Claude Code run.
   A. the sitting that classified part 3 hands over (part 3 was already classified, landed and proved before the
      ruling, entry 1305);
   B. **a sitting that wrote no part of the classification checks it, narrowed to what MOVES** (each moving passage's
      ends occur once, its class is right under §0, nothing a session must act on goes with it; the doubt lists
      skimmed, STAY rows not re-checked; the accepted risk is that a needed rule ends up only behind a pointer), and in
      the same sitting **writes the Claude Code dispatch**: first establishing from the record whether
      `tools/audit/stretch_verify/apply_edit_list.py` can carry the moves as an edit list (its limits and the
      `rebuild.py` tie, §3 items 2 and 3) — an edit list if it can, a plain dispatch if not; it asks the user only if a
      real choice remains. **B's check and the edit-list question are done** (updated 2026-11-29, entry 1306), in
      `ratification_surfaces/cowork_claude_md_split_check_2026_11_29.md`: the moves are checked, with one end corrected,
      and they go by a plain dispatch. **B's dispatch writing goes to the next sitting**, split off on capacity under §2
      item 5 (entry 1306). That sitting wrote no part of the classification or of the check.
      Nothing in B's earlier wording was removed.
      **B's dispatch is written** (updated 2026-11-29, entry 1307):
      `records/cc/instructions/cc_instruction_claude_md_split_2026_11_29.md`, with its script
      `tools/audit/gen_claude_md_split_2026_11_29.py`, whose `--check` was run on the staged `CLAUDE.md` and passed.
      The companion is `CLAUDE_ARCHIVE.md` (the split surface §2 item 2). Its first commit lands the writing-side files;
      its second is the split. Nothing in B's earlier wording was removed;
   C. **a sitting that did not write the dispatch checks it**, tells the user to hand it to Claude Code with the long
      opening line of 2026-10-26, stays open while Claude Code runs, and verifies the commit at the objects before
      writing its handoff entry. **C is done** (updated 2026-11-29, entry 1308); see the *Done* line.
   **For every split sitting from now on:** it reads only what its work uses (the classification file's §0 and the
   section it works on, this file's §2 and §6, `CLAUDE.md` at the target lines), nothing whole by default whatever an
   earlier entry says; and a classification writes only the table row, the exact searched ends of each moving passage
   and one line of reason per doubt item, with no "for the pointer" notes (Ruling 1 (1)(a) and (b)). Ruling 2 ("2a") of
   the split sitting's record stands, its check narrowed as in B.

   *Former wording of steps b to d, kept (2026-11-29, entry 1305):* "b. **a check sitting** that did not write the
   classification (Ruling 2); c. **the dispatch sitting:** writes the Claude Code dispatch from the checked
   classification, and establishes at the objects which untracked writing-side files its first act lands (handoff
   entries, their logs, ruling records, this file, the surface); d. **a sitting that did not write the dispatch checks
   it**; only that sitting tells the user to hand it to Claude Code; then a sitting verifies the commit at the objects."

   *Former wording of step a, kept (2026-11-29, entry 1305):* "**Classification sittings (Cowork):** the six
   session-start sections classified passage by passage into one file, section by section across sittings as capacity
   needs; `cowork_claude_md_live_rule_classification_2026_09_08.md` (not ruled; made against an older `CLAUDE.md`) may
   be a starting point [reading];"

   *Former wording of item 1, kept (2026-11-29):* "**The `CLAUDE.md` split of ruling 4 of 2026-11-27:** each of the six
   session-start sections keeps its operative rules in `CLAUDE.md`; their defences (reasons and histories) move word for
   word to a companion file, read when a rule is challenged or its scope is unclear. A move, not a copy. Its own Claude
   Code dispatch, written and checked by Cowork sittings, run by Claude Code, verified at the objects. Its two
   preconditions are met: the pilot's commit is verified (entries 1294 and 1295) and this file exists. **Points for the
   writing sitting [reading]:** whether ruling 5 of 2026-11-27 (§2 item 9) reaches a one-off dispatch of this kind,
   settled from the record first; which untracked writing-side files (handoff entries, their logs, ruling records, this
   file) the dispatch's first act must land; and the share of the six sections that is defence, not measured there (the
   reading-list surface, question 2, marks it UNSETTLED)."
2. **The standing applier-run instruction, with the first applier run:** it removes `rebuild.py` and updates the README
   in the same commit (§3 item 3); it closes or states the limits of §3 item 2, with a negative test for the drive
   prefix; it gives the applier's usage as established (pilot dispatch line 77, relayed through entry 1295 §3); it pushes
   to the central repository. Before it, the first family's edit list must exist; `records/cowork/edit_lists/` holds
   only the pilot's [checked at the folder's listing, 2026-11-29].
   **Placed after the L3 ratification act, and written with its first family edit list** (Ruling 1 of
   `records/cowork/rulings/cowork_rulings_2026_11_29_first_applier_run_sitting.md`, the user's word "A"; added
   2026-11-29, entry 1309) [checked]: no family ruling was waiting to be applied, so the first edit list comes from that
   act. The sitting that takes the act's first family ruling writes that edit list (Ruling 1 (a) of 2026-11-28) and the
   standing instruction with it. If the act produces no amendments, this item waits for the next source of family
   rulings. Nothing in item 2's earlier wording was removed.
   **Begun** (added 2026-11-29, entry 1328): three of the four points entry 1327 §3 step 2 named are settled from the
   record (§3 items 5 and 7, §5's last paragraph). The fourth, **how the act's amendments are cut into edit lists**
   (one, or a few at a time; Ruling 1 (c) of 2026-11-28 allows either), is a real choice and goes to the user on a
   decision surface first. The act's sources are faces (a) to (h), **surface 9** (its two staleness fixes, the surface 9
   record §2: *"Each fix goes by the new route with the act's other amendments"*), surface 10 and surface 11 parts 1 and
   2. Surface 9 is missing from the list of sources in the act's item below, in the part 2 record §2 and in entry 1327
   §3 step 3; this line corrects that omission [checked at the surface 9 record]. The list of amendments itself is not
   yet written.
   **The cut is ruled "D"** (added 2026-11-30, entry 1329) [checked]: surface
   `ratification_surfaces/cowork_l3_act_edit_list_cut_surface_2026_11_30.md`, ruling in
   `records/cowork/rulings/cowork_rulings_2026_11_30_l3_act_edit_list_cut_sitting.md`. Two edit lists: **the first
   applier run** carries the standing instruction, the `rebuild.py` removal with the README update, the applier-limits
   work with the drive-prefix negative test, and a small first list of **surface 9's two staleness fixes**; **after
   that commit is verified, one second list** carries all the act's other amendments. Open, for the writer: whether the
   first run closes the applier's limits in code or only states them; the reading file's §15 line; the applier's
   docstring, which still says *"NOT YET ESTABLISHED"*. Nothing in item 2's earlier wording was removed.
   **The first edit list and the standing instruction are written, not yet checked** (added 2026-11-30, entry 1330)
   [checked at the landed copies]: `records/cowork/edit_lists/edit_list_l3_act_first_surface_9_2026_11_30.md` (surface
   9's two fixes; its §0 is the run's header, its §3 the one-off acts) and
   `records/cc/instructions/cc_instruction_applier_run_standing_2026_11_30.md` (the same file every run; a run's edit
   list is the one untracked file under `records/cowork/edit_lists/`). The three open points are settled from the record
   in the edit list's §3 [reading]: the drive prefix closed in code (a colon refused), the two non-total places stated
   in the docstring, not closed; the docstring's staleness fixed in the same commit; the reading file's §15 line left to
   the second list's writer. **Next:** a sitting that wrote neither checks both, then tells the user to hand the run to
   Claude Code. Nothing in item 2's earlier wording was removed.
   **Both are checked** (added 2026-11-30, entry 1331) [checked at the objects, as both banners record]: the edits,
   the expected blobs, the landing list and the eleven one-off changes hold; corrected in place, former wordings kept,
   were the applier's docstring text in Changes 3 and 4 (a refusal can leave temporary files behind, a third *LIMITS*
   item, so the applier's expected blob is now `1b54c76d…`), two over-wide sentences in the edit list's §3, act 4's
   commit subject, and in the instruction one self-contradicting STOP item, one act number, and a temporary-file check
   in act 5 (c). For H6, `<N>` is 1331. **Next:** the user hands the run to Claude Code with the long opening line of
   2026-10-26, naming the standing instruction; then a Cowork sitting verifies the run's commits at the objects before
   the second list is written. Nothing in item 2's earlier wording was removed.
   **The first run stopped at act 3** (added 2026-11-30, entry 1332) [checked at the objects]: the landing commit
   `7184dbed8a` and the report commit `105b1839e8` are verified; the edit list was not applied. Two act-3 checks
   (`gen_defense_share.py`, `gen_per_session_reading.py`) stop on staleness the `CLAUDE.md` split commit `500e20b16a`
   left behind, not on anything the landing changed (entry 1332 §2 item 4). **Next:** a Cowork sitting writes the
   repair (the re-authored end-anchor table, the artifacts needing a writing run, how it goes to Claude Code given act
   3's admission rule, and the edit list's header for the rerun), a sitting that did not write it checks it, and then
   the run goes again. Nothing in item 2's earlier wording was removed.
   **The staleness is wider; a read-only probe comes first** (added 2026-11-30, entry 1333) [checked at the staged
   files, [reading] where entry 1333 §2 says so]: `gen_defense_share.py` needs three authored parts redone (its
   end-anchor table, its marker table, whose `Evidence:` and `Founding instance` rows now match nothing, and its known
   miss, which no longer occurs), and many guards mention `CLAUDE.md`; the last guard run was at `d7b7756b66`, before the
   split. So a probe is written, not checked:
   `records/cc/instructions/cc_instruction_split_staleness_probe_2026_11_30.md` (lands the writing side's files, runs
   the guard runner in its checking form, runs alone each guard newly failing, changes nothing else). **Next:** a sitting
   that did not write it checks it and tells the user to hand it over; a sitting verifies its commits and writes the
   repair from its report and entry 1333 §2, as a separate run, the standing instruction unchanged; a sitting that did
   not write the repair checks it; the repair runs; then the applier run goes again. Nothing in item 2's earlier wording
   was removed.
   **The probe is checked** (added 2026-11-30, entry 1334) [checked at the objects, as its banner records]: nothing in
   its orders changed; two notes added to its banner (the guard runner will end act 2 with its *"no authored
   invocation"* line, naming `tools/audit/gen_claude_md_split_2026_11_29.py`, and exit 1; act 3 runs guards from the
   repository root). For H3, `<N>` is 1334. **Next:** the user hands the probe to Claude Code with the long opening line
   of 2026-10-26; then a sitting verifies its commits at the objects and writes the repair as above. That the split's
   script is not in the runner's list is one more item for the repair [reading]. Nothing in item 2's earlier wording
   was removed.
   **The probe ran; its commits are verified and its report is read** (added 2026-11-30, entry 1335) [checked at the
   objects]: the landing commit `69d71a3e7f` and the report commit `c132e659a1`, pushed. Ten guards fail now that did
   not fail at the last guard run: seven are stale artifacts, and three stop on content the split moved
   (`gen_defense_share.py`, `gen_per_session_reading.py`, `gen_derivation_boot_pack.py`). Part of what each needs is
   established at the desk in entry 1335 §2 items 4 to 6; the split script goes in the runner as NOT RUN, an applier,
   with a verdict in `gen_guard_classification.py` [reading, settled from the record]. **Next:** a new sitting writes
   the repair (split off on capacity under §2 item 5); a sitting that did not write it checks it; the repair runs; then
   the applier run goes again. Nothing in item 2's earlier wording was removed.
   **The repair is written, not checked** (added 2026-11-30, entry 1336) [checked at the staged files, [reading]
   where entry 1336 §2 says so]: `records/cc/instructions/cc_instruction_split_staleness_repair_2026_11_30.md`. The
   boot-pack question is settled from the record: a frozen subject's withheld passage whose opening left `CLAUDE.md`
   for `CLAUDE_ARCHIVE.md` is printed and never compared, its record kept (removing the passages would misdescribe the
   frozen packs; the historical class is excluded by D-646). **Next:** a sitting that wrote no part of it checks it and
   tells the user to hand it over; a sitting verifies its commits; then the applier run goes again. Nothing in item
   2's earlier wording was removed.
   **The repair is checked** (added 2026-11-30, entry 1337) [checked at the staged files, as its banner records]: the
   "old" texts hold and E1 to E5 apply; corrected in place, former wordings kept, were the classification steps
   (`tools/audit/gen_guard_classification.py` already stops at the start commit, five live guards having no verdict
   there, so the repair now expects that stop exactly and neither writes nor stages its artifact), act 4 item 2's
   contradiction with item 1, E1.1's comment, a new E1.5 (the tool's count of anchors that wrap across a line break),
   and act 3's artifact names. For H3, `<N>` is 1337. **Next:** the user hands the repair to Claude Code with the long
   opening line of 2026-10-26; then a sitting verifies its commits at the objects; then the applier run goes again.
   **Owed, not placed** [reading]: the five missing verdicts in `gen_guard_classification.py`
   (`gen_l0_l1_outgoing_population.py`, `gen_l2_withheld_documents.py`, `gen_l3_outgoing_population.py`,
   `gen_per_session_reading.py`, `gen_withheld_family_reading.py`), each a judgment under the user's ruling R4 of
   2026-08-04. Nothing in item 2's earlier wording was removed.
   **The repair stopped at its first checks** (added 2026-11-30, entry 1338) [checked at the objects]: one commit,
   the report `a7f276bfea`, pushed; nothing landed, edited or regenerated. It stopped at §1 check 6, which expects no
   tool to import `gen_derivation_boot_pack.py`: three do (`gen_l2_outgoing_population.py`,
   `gen_l2_withheld_documents.py`, `gen_withheld_family_reading.py`). The check's own reason, that an importer would
   carry the printed lines E2 adds to `build`, does not hold for any of them: none calls `build` or `build_subject`
   (entry 1338 §2 items 3 and 4). **Next:** a new sitting corrects check 6 and what it reaches; a sitting that did not
   write the correction checks it and tells the user to hand the repair over again; a sitting verifies its commits;
   then the applier run goes again. Nothing in item 2's earlier wording was removed.
   **The repair instruction is corrected, not checked** (added 2026-11-30, entry 1339) [checked at the staged files,
   and at the landed copy]: §1 check 6 now expects the three importers and two non-import mentions, then that no
   importer calls the module's `build`, `build_subject`, `main` or `withhold_passage`, or reads its docstring, each with
   an exact expected output; H1 is the report commit `a7f276bfea`, the hashes in §1 checks 4 and 5 and in act 3 follow
   it; §1 check 0 requires the correction's check; act 6 writes a new report path. Former wordings are kept in place.
   `<N>` of H3 is named by the checking sitting. **Next:** a sitting that did not write the correction checks it and
   tells the user to hand the repair to Claude Code with the long opening line of 2026-10-26; a sitting verifies its
   commits; then the applier run goes again. Nothing in item 2's earlier wording was removed.
   **The correction is checked** (added 2026-11-30, entry 1340) [checked at the objects, as the instruction's banner
   records]: nothing in the instruction changed but the check record; the difference to the file the first run pinned
   is exactly the declared correction, E1 to E5 unchanged; H1's tree differs from its parent's only by the first run's
   report; check 6's two expected outputs hold at the staged copies. For H3, `<N>` is 1340. **Next:** the user hands the
   repair to Claude Code with the long opening line of 2026-10-26; then a sitting verifies its commits at the objects;
   then the applier run goes again. Nothing in item 2's earlier wording was removed.
   **The repair's second run stopped at act 4 item 1** (added 2026-11-30, entry 1341) [checked at the objects]: the
   landing commit `95c478e3bd` (exactly H3's fourteen paths), the repair commit `1550468dc5` (exactly the five files,
   E1 to E5 as written) and the report commit `c445ee9d57` are verified, pushed. The ten artifacts act 3 rewrote stand
   modified and uncommitted; `guard_state.json` is unchanged. The one guard outside H4 that failed,
   `gen_period_stratum_split.py --check`, records the SHA-256 of `tools/audit/specification_document_set.json`, which
   act 3 rewrote (only its `CLAUDE.md` line citations moved; the members and the fields that tool reads are unchanged);
   the tool's other two inputs are unchanged. So the cause is a downstream artifact the instruction's act 3 did not
   list, not the committed report (entry 1341 §2 item 5). **Next:** a new sitting corrects the repair instruction to go
   on from this state; a sitting that did not write the correction checks it and tells the user to hand it over; a
   sitting verifies its commits; then the applier run goes again. Nothing in item 2's earlier wording was removed.
   **The repair instruction is corrected a second time, not checked** (added 2026-11-30, entry 1342) [checked at the
   staged files, and at the landed copy]: a new §0A of
   `records/cc/instructions/cc_instruction_split_staleness_repair_2026_11_30.md` governs the third run, with a note at
   each place it changes; nothing was deleted. H1 is `c445ee9d57`; act 2 is not run again and §1 check 6 is retired;
   §1 check 5 expects the ten artifacts at their exact blobs; act 3 runs the writing form of
   `gen_period_stratum_split.py` (expected blob `872565e4…`, worked out by running its `build` over container copies)
   and of `gen_per_session_reading.py` (act 1's landing adds handoff entries it counts), and only the checking form of
   the other nine; act 4 commits eleven artifacts and the guard state; act 6 writes
   `cc_report_split_staleness_repair_third_run_2026_11_30.md`. The search entry 1341 §3 asked for found no other
   artifact left stale within its stated scope (entry 1342 §2). **Next:** a sitting that did not write the correction checks it and tells the
   user to hand the repair to Claude Code with the long opening line of 2026-10-26; a sitting verifies its commits; then
   the applier run goes again. Nothing in item 2's earlier wording was removed.
   **The second correction is checked** (added 2026-11-30, entry 1343) [checked at the objects, as the instruction's
   banner records]: the tip and its three commits hold; the difference to the file the second run pinned is additions
   only, E1 to E5 unchanged; the ten artifacts are at §0A item 5's blobs; the period tool's expected blob `872565e4…` was
   reproduced over container copies. Corrected in place, former wordings kept: §0A item 4's sentence on the second run's
   guard results (it could be read as placing the two importers among the fourteen `[FAIL]` lines), and the
   second-correction record's account of what `gen_july_screen.py` reads from the period split (it also reads three
   fields of the widened block, not the changed one; the conclusion stands). For §0A item 2, `<N>` is 1343. **Next:**
   the user hands the repair to Claude Code with the long opening line of 2026-10-26; nothing is written under
   `records/cowork/handoff/` or `records/cowork/rulings/` while it runs (§2 item 12); then a sitting verifies its commits at the objects; then the applier run goes again.
   Nothing in item 2's earlier wording was removed.
   **The repair's third run ended; its commits are verified** (added 2026-11-30, entry 1344) [checked at the objects]:
   the landing commit `7971142109` (exactly §0A item 2's eight paths, `<N>` 1343), the regeneration commit `9e2295d303`
   (exactly the twelve paths of §0A item 7; ten of its eleven artifacts at the blobs §0A items 5 and 6.1 give, the
   per-session one rewritten as §0A item 6.2 expects) and the report commit `5c57d177e3`, pushed. The new guard state
   lists as failing exactly the thirteen tools of the baseline guard state `e824dc01…` (H4). **The repair ends here.**
   **Next:** the applier run goes again. A new sitting checks the standing applier-run instruction and the first edit
   list against the current tip and corrects what needs it (entry 1332 named the edit list's header for the rerun); a
   sitting that did not write the correction checks it and tells the user to hand the run to Claude Code with the long
   opening line of 2026-10-26; then a sitting verifies its commits before the second list is written. Nothing in item
   2's earlier wording was removed.
   **The standing instruction and the first edit list are corrected for the rerun, not checked** (added 2026-11-30,
   entry 1345) [checked at the staged files and the tip's objects]: the edit list's H2 is now `5c57d177…`; its H6 is
   replaced (entries 1344 to `<N>` with their logs, untracked; the standing file, the instruction and the edit list as
   tracked modifications), the first run's H6 kept below it marked FORMER; a note under H7 names this run's report,
   `…_run_2.md`. The instruction now finds an edit list that is tracked and modified as well as an untracked one (§0,
   §1 checks 0 and 5), requires a check recorded after a banner's latest correction (§1 check 0), and writes a rerun's
   report under a new name instead of over the earlier one (act 7, §4 item 11). H3, H4, H5, H8 and the one-off acts'
   start blobs hold unchanged at the new tip. Former wordings are kept in place. **Next:** a sitting that did not write
   the correction checks both, names `<N>` in the edit list's banner, and tells the user to hand the run to Claude
   Code with the long opening line of 2026-10-26; then a sitting verifies its commits before the second list is
   written. Nothing in item 2's earlier wording was removed.
   **The corrections are checked** (added 2026-11-30, entry 1346) [checked at the objects, as both banners record]:
   nothing in either file changed but the check records; the tip `5c57d177…` and its trees hold, the untracked set in
   the record folders is entries 1344 and 1345 with their logs (and the excepted duplicate), the three tracked
   modifications are at H6's blobs, H4 and H5 and §3's expected blobs were reproduced in memory. For H6, `<N>` is 1346.
   **Next:** the user hands the run to Claude Code with the long opening line of 2026-10-26, naming the standing
   instruction; nothing is written under `records/cowork/handoff/` or `records/cowork/rulings/` while it runs (§2 item
   12); then a sitting verifies its commits at the objects before the second list is written. Nothing in item 2's
   earlier wording was removed.
   **The run's commits are verified; item 2 is done** (added 2026-11-30, entry 1347) [checked at the objects]: the
   landing `8862583ca6` (exactly H6's nine paths, `<N>` 1346), the regeneration `89fe23583a`
   (`tools/audit/per_session_reading.json` alone, every moved field traced to the landing), act 4's commit `d048d8c540`
   (the applier at `1b54c76d…`, the README at `7efbdcf2…`, `rebuild.py` removed), the application `d9b609ce6d` (the L3
   file alone, at `9a78f4bd…`, which the edit list's own blocks give when replayed on the start blob), the report
   `f77a0b509b` and the end-state guard run `7bf1245075` (the guard summary unchanged, so no guard turned red when
   `rebuild.py` was removed), pushed. **Next:** a new sitting writes the second edit list against the L3 text at
   `7bf1245075`, and with it corrects act 5's diff command in the standing instruction, which the repository's guard
   refuses (entry 1347 §2 item 4). Nothing in item 2's earlier wording was removed.
   **The second list is begun, in three parts in one file** (added 2026-11-30, entry 1348) [checked at the landed
   copy]: `records/cowork/edit_lists/edit_list_l3_act_second_2026_11_30.md`. Judged out loud under §2 item 5, the
   whole list did not fit one sitting, so it is written in parts: **part 1 is written** (the declarations and fifteen
   edits for faces (a) to (c), each current text found once and each ruled wording found once in a read-only replay
   over the L3 file at `9a78f4bd…`); **part 2** is faces (d) to (h) and surface 10; **part 3** is surface 11 parts 1
   and 2, the header §0, the count table, and the points the file's §3 carries (the item j marks, a ratification
   banner, the reading file's §15 line, act 5's diff command, and entry 1347 §2 item 4 (b) and (c)). **Next:** a new
   sitting writes part 2. No check and no Claude Code run until all three parts are written. Nothing in item 2's
   earlier wording was removed.
   **Part 2 of the second list is written** (added 2026-11-30, entry 1349) [checked at the landed copy]: §1 items 8 to
   12 and Edits 16 to 41, for faces (d) to (h) and surface 10, in the same file; a read-only replay of all forty-one
   edits over the L3 file at `9a78f4bd…` finds each current text once at its turn, with nothing overlapping, and each
   of part 2's ruled wordings once in the result. The file's §3 gains two points for the checking sitting or part 3:
   Edit 19's mark on a *Ruled* line, which face (d) Ruling 3 orders without words, and face (f) Ruling 1's unratified
   `V6 V65` sentence, which only a ratification banner would show. **Next:** a new sitting writes part 3. No check and
   no Claude Code run until it is written. Nothing in item 2's earlier wording was removed.
   **Part 3 of the second list is written; the whole list is written, not checked** (added 2026-11-30, entry 1350)
   [checked at the landed copies]: the header §0 (H1 to H8, with H4's three after-blobs and H5's sixty lines from a
   read-only replay of all sixty edits over container copies of the L3 file, `FRAMEWORK.md` and IC-L1), §1 items 13 to
   19, Edits 42 to 60 (surface 11 parts 1 and 2; face (b) Ruling 1's item j marks; the L3 file's banner recording the
   act, a staleness fix), §3's points each marked settled or open, the count table, and §5's one-off acts (the
   applier's docstring and README name the run that made the colon refusal). Act 5's diff command in the standing
   instruction is corrected in place. Settled from the record: no line in the reading file's §15; the bare reserved
   words of the first list stay for the reserved-word cleanup, its own work item to be ratified. Still open for the checking sitting: Edit 6's words, Edit 19's
   mark with Edits 58 and 59, and the points of the list's §3 item 8. **Next:** a sitting that wrote none of the list
   and not the instruction's correction checks both, names `<N>` for H6, and tells the user to hand the run to Claude
   Code with the long opening line of 2026-10-26; then a sitting verifies its commits at the objects. Nothing in item
   2's earlier wording was removed.
   **The check is split in two; the first half is done, with two corrections** (added 2026-11-30, entry 1351)
   [checked at the landed copies]: judged out loud under §2 item 5, the whole check did not fit one sitting. Checked
   and found to hold: the header's H2, H3, H4's start blobs and H6's blobs and untracked set; a read-only replay of all
   sixty edits giving H5 exactly; §5's one-off changes and blobs; entry 1350's correction of act 5's diff command; and
   the new words of Edits 42 to 60 against their surfaces and records. §3 item 8's three points are accepted as
   written. Corrected, former wordings kept: Edit 60's opening claim (so H4's L3 after-blob is now `c22cedeb…`), and a
   new H5a with the standing instruction's act 5, because H5's lines are not the diff's lines when the edits do not
   stand in file order. **Next:** a second checking sitting, which wrote no part of the list or of any correction,
   checks the words of Edits 1 to 41, settles §3 items 1 and 6 (Edits 6 and 19, with Edits 58 and 59), checks entry
   1351's corrections, records the full check in both banners, names `<N>` for H6, and only then tells the user to hand
   the run to Claude Code. Nothing in item 2's earlier wording was removed.
   **The check is finished by the same sitting, and a decision surface comes first** (added 2026-11-30, entry 1351,
   on the user's word of 16:07) [checked at the landed copies]: the words of Edits 1 to 41 hold; §3 items 1 and 6 are
   settled from the record (Edit 6 writes the ratified line exactly; the marks of Edits 19, 58 and 59 are this side's
   form, a reading the user may overrule). Still owed before any run: a check of entry 1351's two corrections by
   another sitting, and `<N>` for H6. **Next, before any Claude Code run:** a decision surface on a lighter applier
   route (entry 1351 §3 B), written, checked and put to the user. The paragraph above, whose *Next* this replaces, is
   kept as it stood.
   **The decision surface is ruled "E"** (added 2026-11-30, entry 1352) [checked at the landed copies]: §3 item 8
   above. Done in this sitting, each marked at its place with the former wording kept: the standing instruction's act 5
   and §5 (the diff reported, not compared with header lines and not a STOP); the second list's H5a made orientation
   only, its H6 gaining the ruling record and the surface, and act 1's subject naming them. **Next:** a sitting that
   made neither entry 1351's corrections nor this sitting's checks entry 1351's Edit 60 correction (with H4's L3
   after-blob `c22cedeb…`) and this sitting's corrections, records its check in both banners naming its own entry, names
   `<N>` for H6 as that entry, and tells the user to hand the run to Claude Code with the long opening line of
   2026-10-26; then a sitting verifies its commits; then the lighter instruction and the landing-run instruction are
   written, and checked by another sitting, before the next list's run. Nothing in item 2's earlier wording was removed.
   **The corrections are checked; the run is ready** (added 2026-11-30, entry 1353) [checked at the objects, as both
   banners record]: Edit 60's corrected opening holds against the granularity ruling; a read-only replay of the sixty
   edits reproduces H4 (the L3 file's after-blob `c22cedeb…` included), H5 and H5a; entry 1352's corrections hold
   against the ruling "E"; the untracked set at the tip `7bf1245075…` is entries 1347 to 1352 with their logs, the
   second list, the ruling record and its surface, and the excepted duplicate. Nothing in either file changed but the
   check records. For H6, `<N>` is 1353. **Next:** the user hands the run to Claude Code with the long opening line of
   2026-10-26, naming the standing instruction; nothing is written under `records/cowork/handoff/` or
   `records/cowork/rulings/` while it runs (§2 item 12); then a sitting verifies its commits at the objects; then the
   lighter instruction and the landing-run instruction are written and checked before the next list's run. Nothing in
   item 2's earlier wording was removed.
3. **The later applier runs**, family by family, each verified before the next edit list is written.

**Now first, before item 2 above (placed by Ruling 1 of the 2026-11-29 first-applier-run record; added 2026-11-29,
entry 1309) [checked]:**
- **The L3 ratification act** (Task 3 (d): §15 of the reading file still reads NOTHING [relayed]). The user ratifies the
  L3 derived specification as a whole, on a decision surface over its text. Entry 1254 §2 items 2 and 3 route to it the
  audit's L3 findings 1, 5, 6 (its L3 side), 7, 8 and L3's half of 16 [checked]. Any amendment it produces goes by the
  new route (Ruling 2 of each 2026-11-28 record). **Ruling 5 reaches the act, and its standing reads are ruled**
  (updated 2026-11-29, entry 1310) [checked]. They are set by
  `ratification_surfaces/cowork_l3_ratification_standing_reads_surface_2026_11_29.md` §1 items 1 to 7, which stand
  unoverruled, and by `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_standing_reads_sitting.md`
  (the user's word "B"). Under that ruling, the user attaches the external audit report once, to the first act sitting
  whose part carries one of the six findings; that sitting lands it under `ratification_surfaces/` and proves the
  landing. **The act's steps, in order:**
  a. **the granularity surface**: how the L3 file is cut into surfaces. The L3 route record §2 step 3 says *"its
     granularity decided first"*; L2's precedent is one face at a time. The L3 file adds two parts L2 lacked, *Statements
     added by the L3 family rulings* and *Notes*. That sitting also establishes whether any rows the L3 application
     could not place remain, and where they go;
  b. the ratification surfaces, as step a rules.
  **Step a is done; it is ruled "A"** (updated 2026-11-29, entry 1311) [checked]: eleven surfaces, set by
  `ratification_surfaces/cowork_l3_ratification_granularity_surface_2026_11_29.md` and
  `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_granularity_sitting.md`. In order: faces (a) to (h),
  one each, each pointing to the added blocks on its subject; the added statements at lines 1496–1823; the added
  statements at lines 1824–2043; and a closing surface for §0, §1, §2, §4 and §5 with the *Notes*, where the display-list
  fix for Row 3.5 (iii)'s remainder is shown without a question. **Step b begins with face (a)**, whose sitting receives
  and lands the audit report. Of the rows the application could not place, nothing else remains for the act. Nothing
  in steps a and b above was removed.
  **The audit report is landed** (updated 2026-11-29, entry 1312) [checked]: the user attached it to the sitting booted on
  entry 1311, which wrote it unchanged to `ratification_surfaces/external_audit_report_2026_11_27.md` (28,568 bytes,
  SHA-256 `f09e25b5d4ae1495afb6dd2038ac4e85fd3d7239d4ca390a36d2d2b83a081949`) and proved the landing by staging it back
  and comparing. Each act sitting reads it at the range of its findings, beside entry 1254 §2 item 2. Its links to
  `FRAMEWORK.md` give line numbers of 2026-11-27, before that file grew; find a passage by its words, not its line.
  **Face (a), surface 1, is ruled** (updated 2026-11-29, entry 1313) [checked]: surface
  `ratification_surfaces/cowork_l3_ratification_face_a_surface_2026_11_29.md`, rulings in
  `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_a_sitting.md`, all three "Yes":
  - Ruling 1: L3-S1, S3, S4 and S5 (i), (iii), (iv) are ratified as derived;
  - Ruling 2: L3-S6's mass sentence and falsifier are amended to follow ruled L3-S34, which is the act's first
    amendment and goes by the new route;
  - Ruling 3: L3-S6's principal rule is kept.

  L3-S2, S5 (ii) and S7 were confirmed against their rulings. **Next: face (b), surface 2.** Nothing in this item's
  earlier wording was removed.
  **Face (b), surface 2, is ruled** (updated 2026-11-29, entry 1314) [checked]: surface
  `ratification_surfaces/cowork_l3_ratification_face_b_surface_2026_11_29.md`, rulings in
  `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_b_sitting.md`, both "Yes":
  - Ruling 1: L3-S10, S11 and S13 are ratified as derived;
  - Ruling 2: L3-S9 is ratified with its body, premise, falsifier and defense amended to name the two ruled terms (the
    restatement relation; accelerating harmonic rhythm), the act's second amendment.

  L3-S8, S12 and S14 were confirmed against their rulings. Two staleness fixes were shown without a question: L3-S8's
  status (OQ-L3-3 answered; L3's half of finding 16 on this face) and a bracket at line 443. **Next: face (c), surface
  3.** Nothing in this item's earlier wording was removed.
  **Face (c), surface 3, is ruled** (updated 2026-11-29, entry 1315) [checked]: surface
  `ratification_surfaces/cowork_l3_ratification_face_c_surface_2026_11_29.md`, rulings in
  `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_c_sitting.md`:
  - Ruling 1 ("Yes"): L3-S16 (apart from feature (3)), L3-S18 and L3-S21 ratified as derived;
  - Ruling 2 ("C"): L3-S16's feature (3) published as two relations named apart, against the phrase's first span and
    against the last span before the phrase. It adds one published feature;
  - Ruling 3 ("Yes"): L3-S19's mass sentence and falsifier amended to say the mass includes the phrase-end doubt, as its
    ruling decided (finding 7, second half). Documentation;
  - Ruling 4 ("B"): L3-S17 amended so that view (i) does not publish a vocabulary's perfect/imperfect subtype where that
    vocabulary's definition needs the melody (finding 8). It changes the algorithm.

  L3-S15, L3-S19's body and L3-S20 were confirmed against their rulings. **Carried to the closing surface:** release
  Ruling 23 sends the IC-L1 S-50 rewording, the charter's phrase-boundary sentence and the charter half of one type per
  vocabulary to this act; this corrects the reading of entry 1314 §2 item 2. **Carried to face (g):** whether a cadence
  also carries a mass given L2's principal reading (UNSETTLED). **Next: face (d), surface 4.** Nothing in this item's
  earlier wording was removed.
  **Face (d), surface 4, is ruled** (updated 2026-11-29, entry 1316) [checked]: surface
  `ratification_surfaces/cowork_l3_ratification_face_d_surface_2026_11_29.md`, rulings in
  `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_d_sitting.md`, all three "yes":
  - Ruling 1: L3-S23's Defense, Source class, Premise and Falsifier ratified as derived. Documentation;
  - Ruling 2: L3-S23's family (ii) amended to read every declared vocabulary's type (view (i); view (ii) once
    established) and both tonality relations, (3a) and (3b), following face (c) Ruling 2 and cadence-type Rulings 1 and 2.
    It changes the algorithm;
  - Ruling 3: finding 5, alternative A. In L3-S22 no two sections of one reading share an extent, a section is either
    undivided or tiled by two or more sections, and branches may end at different depths. It changes the algorithm.

  L3-S22 apart from finding 5, L3-S23's body and L3-S24 whole were confirmed against their rulings. One staleness fix
  was shown without a question: the bracket at line 870. **Carried to surface 9:** span-kinds part C's quotation of
  L3-S22's former wording. **Carried to surface 11:** §0's term *Section* against L3-S22's units. **Next: face (e),
  surface 5.** Nothing in this item's earlier wording was removed.
  **Face (e), surface 5, is ruled** (updated 2026-11-29, entry 1317) [checked]: surface
  `ratification_surfaces/cowork_l3_ratification_face_e_surface_2026_11_29.md`, rulings in
  `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_e_sitting.md`, both "yes":
  - Ruling 1: L3-S25, L3-S26, L3-S27 and L3-S29 ratified as derived. Documentation;
  - Ruling 2: L3-S28's continuo-grain figure under a bass note with nothing sounding above it is the empty figure,
    published as a value; its Falsifier gains a *Not falsified by* clause. It changes the algorithm.

  L3-S28 whole and OQ-L3-7 were confirmed against their rulings. One staleness fix was shown without a question: a
  bracket after L3-S28's Defense's first sentence (IC-L1 S-50 now lists the per-slice spelled intervals). **Carried to
  surface 11:** §0's term *Figured bass* against L3-S28. The held bass note stays with the coherence review (finding 4).
  **Next: face (f), surface 6.** Nothing in this item's earlier wording was removed.
  **Face (f), surface 6, is written and checked, not yet ruled** (updated 2026-11-29, entry 1318) [checked]: surface
  `ratification_surfaces/cowork_l3_ratification_face_f_surface_2026_11_29.md`, delivered, then checked with fourteen
  corrections marked in place. Its three questions are not yet put; a new sitting puts them, one per turn, from the
  checked surface's §7:
  1. L3-S30 ratified as derived, apart from point 2 and the Defense sentence on `V6 V65`, which goes with finding 9 to
     the coherence review. Documentation only;
  2. L3-S30's span durations where a harmonic span crosses a phrase unit's edge, alternative P (the part inside, marked
     as cut). It changes the algorithm;
  3. L3-S31 and audit finding 1, alternative A (the count of any class from the marginals; counts by class from the
     covering multi-span forms, with unaccounted mass, as ruled L3-S34 requires). It changes the algorithm.

  The ruling beside L3-S30 was confirmed against its record. **Carried to face (g):** how the per-phrase-unit records'
  mass is formed, since they also rest on L3's phrase decision. Nothing in this item's earlier wording was removed.
  **Face (f), surface 6, is ruled** (updated 2026-11-29, entry 1319) [checked]: rulings in
  `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_f_sitting.md`, all three "yes":
  - Ruling 1: L3-S30 ratified as derived, apart from the edge case of Ruling 2 and the `V6 V65` Defense sentence, which
    stays as written and goes with finding 9 to the coherence review. Documentation;
  - Ruling 2: alternative P. A phrase unit's series of span durations lists the parts of L2's spans inside the unit,
    a part cut at the unit's edge marked as cut; the Falsifier gains its two clauses. It changes the algorithm;
  - Ruling 3: alternative A for L3-S31 and finding 1. Counts by class come from the covering multi-span forms with
    unaccounted mass (ruled L3-S34); the count of boundaries of any class comes from the per-span marginals and is
    published per bar. It changes the algorithm.

  **Carried to face (g):** finding 1's share on face (g)'s list; how the per-phrase-unit records' mass is formed; and
  whether a cadence also carries a mass given L2's principal reading (UNSETTLED). **Next: face (g), surface 7.** Nothing
  in this item's earlier wording was removed.
  **Face (g), surface 7, is ruled** (updated 2026-11-29, entry 1320) [checked]: surface
  `ratification_surfaces/cowork_l3_ratification_face_g_surface_2026_11_29.md`, delivered, then checked with seven
  corrections marked in place; rulings in `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_g_sitting.md`,
  all three "yes". L3-S32 to L3-S36 were confirmed against Ruling 2 of the 2026-11-03 mass-and-status record. All three
  rulings amend L3-S34:
  - Ruling 1: alternative A. A view read at a position an L3 decision fixes (the cadence, a phrase unit's
    harmonic-rhythm record) has its mass composed with L3's phrase readings as L3-S35 composes them, unaccounted
    remainder published. It changes the algorithm (the per-phrase-unit record gains a defined mass);
  - Ruling 2: confirmed. Each such view and each of its rivals carries both masses, given L2's principal reading and
    over L2's published readings. It changes the algorithm; closes face (c)'s UNSETTLED point;
  - Ruling 3: alternative A. L3-S34's falsifier refutes a multi-span mass formed from per-span marginals in any way, not
    only as a product. Documentation only; closes finding 1 for the L3 file.

  **Carried to surface 11:** the L3 file's §1 point 1 sentence that face (g) *"splits in two"*. **Next: face (h),
  surface 8.** Nothing in this item's earlier wording was removed.
  **Face (h), surface 8, is written and checked, not yet ruled** (updated 2026-11-29, entry 1321) [checked]: surface
  `ratification_surfaces/cowork_l3_ratification_face_h_surface_2026_11_29.md`, delivered, then checked with nine
  corrections marked in place. All six statements, L3-S37 to L3-S42, were confirmed against their rulings. Two
  staleness fixes are shown without a question: L3-S37's sentence that the charter's table has no L0 → L3 row (the
  row is in `FRAMEWORK.md` since 2026-11-28, boundaries Ruling 1), with its Defense, Source class, Status (which
  cited a §7 the file lacks), and Premise; and L3-S40's last sentence, still putting OQ-L3-10 as a question (L3's
  half of finding 16). **One question, not yet put:** a new sitting puts it from the checked surface's §7 — what L3
  reads beyond the edge when it asks for more music (the open point (b) of edge-of-span Ruling 1), alternative A as a
  confirmation: an enlargement L3 asks for widens the span L0, L1 and L2 publish over, and L3 publishes only over its
  own working span. It changes the algorithm. **Carried to surface 11:** the file's §1 item 4 and line 89 (*"repeated
  in §7"*); the glossary's *working span* against A's two spans. Nothing in this item's earlier wording was removed.
  **Face (h), surface 8, is ruled** (updated 2026-11-29, entry 1322) [checked]: ruling in
  `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_h_sitting.md`, the user's word "yes":
  - Ruling 1: alternative A, confirmed. When L3 asks for more music, the caller runs L0, L1 and L2 over the enlarged
    span; L2 publishes over it, asking for its own context beyond it (L2-S22); L3 reads that publication and still
    publishes only over its own working span, the rest being evidence (D-260). It changes the algorithm; L3-S40 gains
    the sentences and Falsifier clauses of the surface §5. Closes the open point (b) of edge-of-span Ruling 1.

  The record also notes that the two staleness fixes (L3-S37 and the charter's table; L3-S40's last sentence) were shown
  without a question. All eight faces are ruled. **Next: surface 9**, the added statements at lines 1496–1823. Nothing
  in this item's earlier wording was removed.
  **Surface 9 is done, with no question put** (updated 2026-11-29, entry 1323) [checked]: surface
  `ratification_surfaces/cowork_l3_ratification_surface_9_added_statements_2026_11_29.md`, delivered, then checked with
  four corrections marked in place; record `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_surface_9_sitting.md`,
  which holds no new ruling (the user's word after the check: "continue", no objection raised). The key-areas,
  display, span-kinds and chord-span pair blocks are confirmed word for word against their rulings. Two staleness
  fixes were shown without a question, both going by the new route:
  - a note after span-kinds part C: point 2 quotes L3-S22's former body; point 5 is overtaken by the chord-span pair
    ruling;
  - a *"What this supersedes"* line after the key-areas block: D-472 is decided against by key-areas Ruling 2. The
    register is not edited by the act; D-472's status is for the register's own route.

  **Carried to surface 11:** span-kinds part A's list of spans L3 reads and part C's closing sentence, as pointers beside
  the *working span* point. **Next: surface 10**, the added statements at lines 1824–2043. Nothing in this item's
  earlier wording was removed.
  **Surface 10 is written and checked, not yet ruled** (updated 2026-11-29, entry 1324) [checked]: surface
  `ratification_surfaces/cowork_l3_ratification_surface_10_added_statements_2026_11_29.md`, delivered, then checked with
  eight corrections marked in place (its §8). All ten blocks (architecture rules A to F; literature facts; the
  suggestion tool; modal counts; bass role) were confirmed word for word against their rulings, and no staleness fix is
  owed. **One question, not yet put:** a new sitting puts it from the checked surface's §4 and §7. It asks whether the
  modal counts are also published for the key areas of L2's rival readings, which modal-counts Ruling 1 left
  undecided; it is put as a confirmation of alternative B (every key area of every whole reading L2 publishes), with A
  (the principal reading only) stated. It changes the algorithm. **Carried to surface 11:** three L3 outputs missing
  from the charter's L3 *Publishes* list (the modal counts, the bass role per slice, the catalog matches), which the
  application left to the user (surface §5); and the suggestion-tool record's Ruling 1 list in the *Notes*. Nothing in
  this item's earlier wording was removed.
  **Surface 10 is ruled** (updated 2026-11-29, entry 1325) [checked]: ruling in
  `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_surface_10_sitting.md`, the user's word "yes":
  - Ruling 1: alternative B, confirmed. L3 publishes D-276's modal counts for every key area of every whole reading L2
    publishes, each set with its reading. It changes the algorithm; the modal-counts block gains one sentence (the
    record §1), without the optional mass clause, which L3-S34 already covers. Closes the open point of modal-counts
    Ruling 1.

  The two items carried to surface 11 stand as above. **Next: surface 11**, the closing surface. Nothing in this item's
  earlier wording was removed.
  **Surface 11 is in two parts; part 1 is ruled** (updated 2026-11-29, entry 1326) [checked]: surface
  `ratification_surfaces/cowork_l3_ratification_surface_11_closing_part_1_2026_11_29.md`, delivered, then checked with
  seven corrections marked in place (its §6); ruling in
  `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_surface_11_part_1_sitting.md`, the user's word "yes":
  - Ruling 1: the L3 file's §0, §1, §2, §4, §5 and *Notes* ratified as derived, with seven staleness fixes by the
    applier route (§0's *Section*, *Figured bass* and *Working span*, with two span-kinds notes; §1 items 1 and 4 and
    line 89; Row 3.5 (iii)'s remainder added to the display list). Documentation only.

  The split into two parts is this side's derivation from release Ruling 23 and the granularity ruling's split clause
  (the surface §0), not a ruling. **Next: surface 11, part 2**, the items about files other than the L3 file: release
  Ruling 23's three remaining points; the three charter *Publishes* items carried from surface 10; whether the
  application dispatch's Task 4 *Not written* items 5, 6 and 8 join them, settled from the record first; and how the act
  closes. Nothing in this item's earlier wording was removed.
  **Surface 11, part 2, is ruled, and the act closes** (updated 2026-11-29, entry 1327) [checked]: surface
  `ratification_surfaces/cowork_l3_ratification_surface_11_closing_part_2_2026_11_29.md`, delivered, then checked with
  seven corrections marked in place (its §7); ruling in
  `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_surface_11_part_2_sitting.md`, the user's word "Yes":
  - Ruling 1: nine items, in the surface's words as corrected: IC-L1 S-50's highest-pitch item confirmed as written; in
    `FRAMEWORK.md`, the phrase-boundary paragraph (both sentences), one cadence type per vocabulary (L3 *Publishes* and
    §3.2), the catalog matches (L3 *Consumes* and *Publishes*), the modal counts, the chord member of the lowest sounding
    note per slice, §3.2's last sentence, and the highest sounding pitch at the L1 list; IC-L1 S-49's sub-item. All by
    the applier route, former wordings kept. Documentation only.

  Task 4 *Not written* items 5 and 8 joined part 2, settled from the record; item 6 stays with OQ-L3-1. **The act
  closes** with this part, on the L2 act's precedent (this side's derivation, the surface §5). Its amendments (faces (a)
  to (h), surface 10, surface 11 parts 1 and 2) go by the applier route. **Next: item 2 above**, the first edit list with
  the standing applier-run instruction. Nothing in this item's earlier wording was removed.
  *Former wording of this item's last sentence, kept (2026-11-29, entry 1310):* "Whether ruling 5 of 2026-11-27 (§2
  item 9) reaches the act, so that its standing reads are put to the user first, is settled from the record by the
  sitting that prepares it [reading]."

**Owed, not yet placed in that order:**
- *Former wording of the L3 ratification act's line, kept (2026-11-29, entry 1309):* "**The L3 ratification act** (Task
  3 (d): §15 of the reading file still reads NOTHING). Where it falls among the steps above is not decided; any
  amendment it produces goes by the new route (Ruling 2 of each 2026-11-28 record) [checked]."
- **Carried by the L3 ratification act's close, owed, not placed** (added 2026-11-29, entry 1327) [reading, from the
  surface 11 part 2 §4]: the catalog's final content, which catalog rows (among them 46.14 and 57.453) wait on, *"confirmed
  at the ratification act"* though the L3 file holds none to confirm, where it is confirmed UNSETTLED; D-406 and D-341,
  sent *"by L2 Ruling 1 to the ratification act"*, which act UNSETTLED; the register status of D-033 and D-034 (with
  D-472's) for the register's own route; Δ7 (what earns a layer) for the coherence review.
- **After the L3 application's close, owed:** the documentation-only corrections of entry 1254 §2 item 3
  (findings 9, 10, 11 and 16), as staleness fixes in a dispatch of their own, with the reading file's missing §10 entry
  for Row 3.5 (iii)'s remainder (the granularity surface §3 (ii); added 2026-11-29, entry 1311); and B6, with the L3 ratification act's
  decision on L3-S6 (entry 1254 §3 step 3) [relayed: carried by pointer through entries 1260 §3 item 8 and 1276 §3 step
  3, and not named since; whether they are done was not re-checked].

**After the L3 cycle** (entry 1259 §2 item 4; entry 1254 §3 step 4) [checked at those entries]: the whole-architecture
coherence review that ends the detail phase; the measurement-design phase; the voice-leading second axis, *"with its own
layers"*, *"not ready"*; the boundary contracts. The plan does not say how many sittings these take.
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
1260 §0 as its starting content (entry 1260 §3 item 6; the reading-list surface §4), with the §0 of entries 1261 to 1296
and the ruling records they name. No former wording is kept in this first version, as there is none. Updated in place
by the sitting booted on entry 1297, 2026-11-29: §2 item 15 added; §6's Done line and item 1 changed, item 1's former
wording kept beside it. Updated in place by the sitting booted on entry 1304, 2026-11-29: §6's Done line gained step a,
and step a's text changed, its former wording kept beside it. Updated again by the same sitting on the user's ruling of
2026-11-29, 12:16: §2 item 11 and §6 item 1's steps b to d replaced, their former wordings kept beside them. Updated
by the sitting booted on entry 1305, 2026-11-29: §6 item 1 step B gained the record that its check is done and that its
dispatch writing goes to the next sitting; nothing was removed. Updated by the sitting booted on entry 1306,
2026-11-29: §6 item 1 step B gained the record that its dispatch is written; nothing was removed. Updated by the
sitting booted on entry 1307, 2026-11-29: §6's Done line gained the split, and step C the record that it is done;
nothing was removed. Updated by the sitting booted on entry 1308, 2026-11-29, on the user's ruling "A": §6 gained the
L3 ratification act as the next item and item 2 its placement; the act's former line is kept under "Owed". Updated by
the sitting booted on entry 1309, 2026-11-29, on the user's ruling "B": the act's item gained its ruled standing reads
and its steps a and b; its former last sentence is kept beside them. Updated by the sitting booted on entry 1310,
2026-11-29, on the user's ruling "A": the act's item gained the record that step a is done and how step b runs, and
the *Owed* line gained the Row 3.5 (iii) §10 entry; nothing was removed. Updated by the sitting booted on entry 1311,
2026-11-29: the act's item gained the record that the audit report is landed; nothing was removed. Updated by the sitting
booted on entry 1312, 2026-11-29: the act's item gained the record that face (a) is ruled, and *After the L3 cycle*
gained the measurement question of Ruling 3; nothing was removed. Updated by the sitting booted on entry 1313,
2026-11-29: the act's item gained the record that face (b) is ruled; nothing was removed. Updated by the sitting booted on entry
1314, 2026-11-29: the act's item gained the record that face (c) is ruled; nothing was removed. Updated by the sitting booted on
entry 1315, 2026-11-29: the act's item gained the record that face (d) is ruled; nothing was removed. Updated by the sitting booted on entry 1316, 2026-11-29: the act's item gained the record that face (e) is ruled;
nothing was removed. Updated by the sitting booted on entry 1317, 2026-11-29: the act's item gained the record that the
face (f) surface is written and checked, its questions not yet put; nothing was removed. Updated by the sitting booted
on entry 1318, 2026-11-29: the act's item gained the record that face (f) is ruled; nothing was removed. Updated by the
sitting booted on entry 1319, 2026-11-29: the act's item gained the record that face (g) is ruled; nothing was removed.
Updated by the sitting booted on entry 1320, 2026-11-29: the act's item gained the record that the face (h) surface is
written and checked, its question not yet put; nothing was removed. Updated by the sitting booted on entry 1321,
2026-11-29: the act's item gained the record that face (h) is ruled; nothing was removed. Updated by the sitting booted
on entry 1322, 2026-11-29: the act's item gained the record that surface 9 is done, and the measurement-design line
gained the key-area grouping route; nothing was removed. Updated by the sitting booted on entry 1323, 2026-11-29, on
the user's ruling "Agree with B" (22:42): *After the L3 cycle* gained the research compilation's placement at the
coherence review and the routing of its empirical comparisons to the measurement-design phase; nothing was removed.
Updated again by the same sitting, at its handoff (entry 1324): the act's item gained the record that the surface 10
surface is written and checked, its question not yet put; nothing was removed. Updated by the sitting booted on entry
1324, 2026-11-29, on the user's word "yes": the act's item gained the record that surface 10 is ruled; nothing was
removed. Updated by the sitting booted on entry 1325, 2026-11-29, on the user's word "yes": the act's item gained the
record that surface 11 is in two parts and part 1 is ruled; nothing was removed. Updated by the sitting booted on entry
1326, 2026-11-29, on the user's word "Yes": the act's item gained the record that part 2 is ruled and the act closes, the
*Done* line gained the act, and *Owed* gained the act's carried points; nothing was removed. Updated by the sitting
booted on entry 1327, 2026-11-29: §3 items 5 and 7 and §5's last paragraph gained the points settled from the record,
and §6 item 2 the record that it is begun, with surface 9 added to the act's sources; nothing was removed. Updated by
the sitting booted on entry 1328, 2026-11-30, on the user's word "D": §6 item 2 gained the record that the cut is
ruled; nothing was removed. Updated by the sitting booted on entry 1329, 2026-11-30: §6 item 2 gained the record that
the first edit list and the standing instruction are written; nothing was removed. Updated by the sitting booted on
entry 1330, 2026-11-30: §6 item 2 gained the record that both are checked; nothing was removed. Updated by the sitting
booted on entry 1331, 2026-11-30: §6 item 2 gained the record that the first run stopped at act 3; nothing was removed
(this line added by the sitting booted on entry 1332, which found it missing). Updated by the sitting booted on entry
1332, 2026-11-30: §6 item 2 gained the record that a read-only probe comes first; nothing was removed. Updated by the
sitting booted on entry 1333, 2026-11-30: §6 item 2 gained the record that the probe is checked; nothing was removed.
Updated by the sitting booted on entry 1334, 2026-11-30: §6 item 2 gained the record that the probe ran and its commits
are verified; nothing was removed. Updated by the sitting booted on entry 1335, 2026-11-30: §6 item 2 gained the
record that the repair is written; nothing was removed. Updated by the sitting booted on entry 1336, 2026-11-30: §6
item 2 gained the record that the repair is checked, and the owed classification verdicts; nothing was removed.
Updated by the sitting booted on entry 1337, 2026-11-30: §6 item 2 gained the record that the repair stopped at its
first checks; nothing was removed. Updated by the sitting booted on entry 1338, 2026-11-30: §6 item 2 gained the record
that the repair instruction is corrected; nothing was removed (this line added by the sitting booted on entry 1339,
which found it missing). Updated by the sitting booted on entry 1339, 2026-11-30: §6 item 2 gained the record that the
correction is checked; nothing was removed. Updated by the sitting booted on entry 1340, 2026-11-30: §6 item 2 gained
the record that the repair's second run stopped at act 4 item 1, its commits verified; nothing was removed. Updated by
the sitting booted on entry 1341, 2026-11-30: §6 item 2 gained the record that the repair instruction is corrected a
second time; nothing was removed. Updated by the sitting booted on entry 1342, 2026-11-30: §6 item 2 gained the record
that the second correction is checked; nothing was removed (this line added by the sitting booted on entry 1343, which
found it missing). Updated by the sitting booted on entry 1343, 2026-11-30: §6 item 2 gained the record that the
repair's third run ended, its commits verified; nothing was removed. Updated by the sitting booted on entry 1344,
2026-11-30: §6 item 2 gained the record that the standing instruction and the first edit list are corrected for the
rerun; nothing was removed. Updated by the sitting booted on entry 1345, 2026-11-30: §6 item 2 gained the record
that the corrections are checked; nothing was removed. Updated by the sitting booted on entry 1346, 2026-11-30: §6
item 2 gained the record that the run's commits are verified; nothing was removed (this line added by the sitting
booted on entry 1347, which found it missing). Updated by the sitting booted on entry 1347, 2026-11-30: §6 item 2
gained the record that the second list is begun in three parts, part 1 written; nothing was removed. Updated by the
sitting booted on entry 1348, 2026-11-30: §6 item 2 gained the record that part 2 is written; nothing was removed. Updated by the sitting booted on entry 1349, 2026-11-30: §6 item 2 gained the record that part 3 is written; nothing was
removed. Updated by the sitting booted on entry 1350, 2026-11-30: §6 item 2 gained the record that the check is split
and its first half done, and, after the user's word of 16:07, that the check is finished and a decision surface on a
lighter applier route comes first; nothing was removed. Updated by the sitting booted on entry 1351, 2026-11-30, on the
user's word "E": §3 gained item 8, and §6 item 2 the record that the surface is ruled; nothing was removed. Updated by the sitting booted on entry
1352, 2026-11-30: §6 item 2 gained the record that the corrections are checked and the run is ready; nothing was
removed.*
