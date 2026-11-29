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
6. **A lesson for every edit list** (entry 1295 §2 item 1) [checked]: its declarations section states any choice about
   how much of a ruling is quoted, not only how a quotation is laid out.
7. **The two pilot-only rulings** — the edit lists' new texts from the wordings ratified at the L3 release
   (`…_2026_11_28_pilot_edit_list_source_sitting.md`, "B"), and the line on a WITHHELD row written as on any other row
   with the heading's mark untouched (`…_2026_11_28_withheld_row_line_sitting.md`) — are scoped by their words to the
   pilot [relayed through entries 1289 and 1290 §0; the two records not re-read]. Whether the ground of the first (the family ruling records carry no exact wordings) also governs where later
   edit lists take their new texts is **UNSETTLED** here; the sitting that writes the first later edit list settles it
   from the record first, and puts it to the user only if a real choice remains [reading].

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

## 6. The plan

**Done, so not listed further:** the pilot (applier established, entry 1295); this standing file (entry 1297); the
split's decision surface and its two rulings (entry 1298); the split's step a, the classification of all six sections,
in `ratification_surfaces/cowork_claude_md_split_classification_2026_11_29.md` (entries 1298 to 1304, the last part
landed by the sitting that wrote entry 1305).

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
      writing its handoff entry.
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
3. **The later applier runs**, family by family, each verified before the next edit list is written.

**Owed, not yet placed in that order:**
- **The L3 ratification act** (Task 3 (d): §15 of the reading file still reads NOTHING). Where it falls among the steps
  above is not decided; any amendment it produces goes by the new route (Ruling 2 of each 2026-11-28 record) [checked].
- **After the L3 application's close, owed:** the documentation-only corrections of entry 1254 §2 item 3
  (findings 9, 10, 11 and 16), as staleness fixes in a dispatch of their own; and B6, with the L3 ratification act's
  decision on L3-S6 (entry 1254 §3 step 3) [relayed: carried by pointer through entries 1260 §3 item 8 and 1276 §3 step
  3, and not named since; whether they are done was not re-checked].

**After the L3 cycle** (entry 1259 §2 item 4; entry 1254 §3 step 4) [checked at those entries]: the whole-architecture
coherence review that ends the detail phase; the measurement-design phase; the voice-leading second axis, *"with its own
layers"*, *"not ready"*; the boundary contracts. The plan does not say how many sittings these take.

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
2026-11-29: §6 item 1 step B gained the record that its dispatch is written; nothing was removed.*
