# Decision surface — what each side reads for the new way of applying rulings (the pilot and the applier runs), under ruling 5 of 2026-11-27 (2026-11-28; checked §7, delivered; question 1 ruled "1a", question 2 ruled "2b", see `records/cowork/rulings/cowork_rulings_2026_11_28_reading_list_sitting.md`)

*Written by the Cowork sitting booted on handoff entry 1287, doing that entry's §3 step 1. **[checked]** means read at
the object by this sitting; **[relayed]** means taken from a record this sitting did not verify at its object;
**[reading]** means this sitting's inference; **[prediction]** means an expected value, to be measured.*

**What kind of decision this is.** It is about how this project works, not about the analysis software. It ONLY
changes documentation and working procedure: which files each side reads, and when two standing files are changed. **No
alternative below changes any algorithm that the specifications define.** The currently decided L3 method stands as
ruled: `FRAMEWORK.md` §5's L3 block, with cadence cues at L1 and cadence type at L3, as amended by the 55 L3 family
ruling records of 2026-11-02 to 2026-11-08. Those amendments are written into
`cowork_derived_specification_l3_2026_11_08.md`, which is not yet ratified (Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_11_28_application_approach_sitting.md`, its last paragraph [checked]).

**Meta level.** Governance apparatus. It is worth its cost because the new route makes many short Claude Code runs, one
per family or a few families, instead of one long act. A fixed reading cost is now paid once per run, so it counts many
more times than before.

---

## 0. Words used here

- A **family ruling** is one of the user's rulings on a group of related rows of a comparison reading file (for L3,
  `ratification_surfaces/cowork_comparison_l3_reading.md`). L3 had 55 family ruling records.
- An **edit list** is the new section that a family ruling's record carries from now on. For each edit it gives the file,
  the exact current text (found once), the new text, and the ruling the edit comes from. Ruling 1 (a) of 2026-11-28 created it.
- The **applier** is the one tool that reads an edit list and makes the edits. It refuses an edit whose current text is
  not found exactly once, checks that the change touches only the listed places and that each new text is present, and
  writes a short report. It takes over `tools/audit/stretch_verify/rebuild.py` (Ruling 1 (b)).
- The **pilot** is the run that establishes the applier before anything rests on it (#19). Claude Code writes the
  applier, applies the edit lists of one or two L3 families to the L3 application's declared start commit
  `e855ff2a38883bc453b3f1c83cb20b9fd89cda05`, and compares the result with what the L3 application produced at the same
  places. Time and sittings are recorded (Ruling 1 and Ruling 2 of 2026-11-28).
- An **applier run** is a later short Claude Code run for one family, or a few. It makes its first checks, lands the
  ruling record, runs the applier and the guards, commits and pushes (Ruling 1 (c)).
- The **session-start read** is what a session reads before its work: six named sections of `CLAUDE.md`, and
  `STATUS.md`, `DECISIONS.md` and the list of gating row identities. Under **ruling 2 of 2026-11-27** these last
  three are compared by size and modification time with the values in the newest handoff entry, and read only if one
  of them has changed.
- A **reading list** is the list, in an instruction or a handoff entry, of what the next session reads.

---

## 1. The facts

**1. Why this surface is owed now.** Ruling 5 of 2026-11-27 (handoff entry 1260 §0 item 5 [checked]) says, in its own
words: *"whenever a different kind of work from the present one (the L3 application's stretches) begins, revisit what
the session-start read and the other standing reads need to contain for that work — whole documents, and parts of
documents that could be left out or moved to separate files — and put it to the user as a decision surface before the
new kind of work begins."* Ruling 2 of 2026-11-28 says this surface is owed before the pilot's first Claude Code run
[checked].

**2. How ruling 5 has been applied before, and the two rulings that frame it [checked at each entry].**
- For Task 4 of the L3 application (entry 1276 §0 ruling 1), the user chose a **minimized list, unsplit**. The
  instruction listed each item Claude Code reads, and the rules of two large files Claude Code no longer reads were
  written into the instruction as orders.
- For Task 5 (entry 1280 §0 ruling 1): a **minimized list** again. The close pointed at the session reports rather
  than copying their lists.
- The user's words of 2026-11-27 at 20:45 (entry 1265 §0): every reading list a sitting writes holds only what the work
  needs, read at the ranges the work quotes or applies, never whole by default; and nothing is written that will need
  pruning.
- The user's words of 2026-11-27 at 20:22 (entry 1264 §6): *"All decided context-saving action should be put in place
  and activated as soon as it fits!"* That entry read them as giving rulings 3 and 4 of 2026-11-27 (below) the
  timing *"as soon as it fits"* [the reading is that entry's; carried by entries 1265, 1266 and 1276 unchallenged].

**3. What every Claude Code session carries today.**
- **`CLAUDE.md` is loaded whole into Claude Code's context at the start of every session**, as a project memory file.
  Session 41's instruction says so and STOPs if it is not loaded (its §2 item 2 [checked]). It is **170,510 bytes**
  [checked at the listing]. The six sections a session reads at start are 105,441 characters of it
  (`tools/audit/session_start_read_size.json`, `at_the_tree` [checked]). The remainder is loaded too, because the
  whole file is loaded. It is the largest fixed read of a Claude Code session, and no reading list can remove it: only
  changing the file can.
- **The three files compared under ruling 2:** `STATUS.md` 12,041 bytes, `DECISIONS.md` 120,603 bytes, and the gating
  list (2,826 characters, inside the 178,066-byte `tools/audit/nongating_apparatus_rows.json`) [checked at the
  listings and at that artifact]. Each is read only if it has changed.
- **`DEFECT_TYPES.md`**, 18,368 bytes and 69 lines [checked]. It holds 26 defect types as table rows, numbered DT-1 to
  DT-26, with remarks on further instances below the table. It was read whole for the self-check after the work in
  sessions 40 and 41 (their instructions' reading lists [checked]) and in session 39 (the Task 4 ruling's list, entry
  1276 §0 ruling 1 item 6 [checked]; session 39's instruction itself not read here). The self-check in `CLAUDE.md`'s last section asks that the work be checked against *"the known problem types
  in `DEFECT_TYPES.md`"* [checked].
- **No longer read by Claude Code since stretch 27 (ruling 1 of 2026-11-27, after its check):** the topmost block of
  `records/cowork/handoff/cowork_handoff.md` (lines 1–255, 19,122 bytes) and the dispatch-protocol sections of
  `cowork_audit_protocol.md` (102,143 bytes) [the sizes checked by entry 1265 §2 item 5, relayed here]. Instead, the
  rules of theirs a session relies on are written into its instruction as orders (session 41's instruction §2
  [checked]).
- **Not read in sessions 40 and 41:** `BUILD_AND_TEST.md` (session 40's instruction §2 [checked]: searched whole by the
  writing side, it carries no guard command). Session 41 read only the two usage lines of
  `tools/audit/gen_guard_state.py`, the guard runner (its §2 item 9 [checked]).

**4. What every Cowork sitting carries.** `CLAUDE.md` is loaded whole here too: it is in this sitting's context
[checked]. The session-start read follows ruling 2. Each sitting reads only the earlier handoff entries and files its role
needs. That is the writing side's own practice, in force since entry 1264 §6 item 3 [checked].

**5. Two decided rulings that are not yet carried out [checked at entry 1260 §0 and the listings].**
- **Ruling 3 of 2026-11-27: one standing file of the rules and the plan in force**, updated in place, so that handoff
  entries carry only what a sitting established, its state and the next step. The proposed name is
  `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. **It does not exist** [checked at the listing of
  `records/cowork/handoff/`]. It is Cowork-side work, and since entry 1265 it has been carried on capacity judgments.
- **Ruling 4 of 2026-11-27: `CLAUDE.md`'s six session-start sections are split.** Each section's operative rules stay in
  `CLAUDE.md`. Their defences, the reasons and histories, move word for word to a companion file, read when a rule is
  challenged or its scope is unclear. In its own words: *"A move, not a copy. The largest act; comes last; needs a
  dispatch Claude Code executes."* It has not been done.
- **The order of the four rulings is part of them.** Entry 1260 §0 [checked]: *"Order: 1 first, from stretch 27 on;
  then 2, then 3, then 4."* Entry 1264 §6 replaced the *proposed timing* of rulings 3 and 4 with *as soon as it fits*;
  it did not touch the order [reading, at its words]. Rulings 1 and 2 are in force. **So ruling 3, the standing file,
  comes before ruling 4, the `CLAUDE.md` split.**
- **The split of `DEFECT_TYPES.md`** was noted for a later revisit on the user's word (*"remember defect-types.md for
  a later revisit"*, entry 1276 §0). It is not decided.

**6. What the new work is [checked at the ruling record of 2026-11-28].**
- **The pilot's Claude Code run:**
  - writes the applier, taking over `rebuild.py` (3,683 bytes; its README is 6,847 bytes and states the script's
    *Limits* [checked]), with a negative test;
  - applies the edit lists of one or two L3 families to `e855ff2a…`;
  - compares the result with the L3 application's result at the same places.
- **The edit lists for the pilot** are written by the Cowork side **"from their ruling records alone"** (Ruling 2).
- **Later applier runs:** one short Claude Code run per family or a few families, each with a **fixed opening line**,
  and **"no ledger, no big dispatch, no release period and no per-stretch instruction"** (Ruling 1 (c)). Each run's
  commit is verified at the objects before the next family's edit list is written.

**7. Two practical facts for the Cowork side's reading [checked unless marked].**
- **The start commit is readable.** The commit object `e855ff2a…` is a loose object in `.git/objects/e8/` (276 bytes)
  [checked at the listing]. The established script `tools/audit/stretch_verify/gitobj.py` reads loose objects; its
  README names no route for packed ones [checked]. **Whether that commit's trees and file contents are also loose, so that a Cowork sitting can
  read the start-commit text of each target file through the established scripts, was not checked. [UNSETTLED]** If
  they are packed, the pilot instruction's first acts must write out those texts for the edit-list writer instead.
- **The guards fail in a known way.** At session 41's end the guard runner reported 83 tools, 70 passing and 13
  failing [relayed from entry 1286 §2, which checked it at `tools/audit/guard_state.json`]. An applier run that "runs
  the guards" therefore needs that known-failing set to judge its own run.

---

## 2. What each side reads, derived from the rulings, where the record already answers it

These lists are derived from the rulings in §1. **They are not put to the user as choices**, because the record
answers them (the user's rule of 2026-08-28: no manufactured options). Each item names the ruling it follows. §3 puts
the two points the record leaves open.

### 2.1 Claude Code, the pilot run

1. **The instruction**, as its first tool call, read alone (the opening line of 2026-10-26). Its provenance and the
   check note are kept outside the file Claude Code reads (ruling 1 of 2026-11-27, last part).
2. **`CLAUDE.md`:** already loaded. It is not read again, and the run STOPs if it is not loaded (session 41's form).
3. **The session-start read by ruling 2:** the instruction gives the three files' sizes and modification times, and a
   file is read only if it has changed. Kept, not dropped: ruling 2 already reduces it to a comparison, and
   `CLAUDE.md` records that `DECISIONS.md` was considered for a conditional read and ruled out, because *"rulings bind
   mechanically only if every session reads them"* [checked].
4. **`tools/audit/stretch_verify/rebuild.py` whole and its README whole** (10,530 bytes together): the applier takes
   them over, so Claude Code must know what they do and where their *Limits* lie.
5. **The edit lists:** the applier reads them. Claude Code reads only the format the instruction gives, not the
   content as prose. Their effect is read once, as the diff, in the self-check (`CLAUDE.md`'s last section requires the
   diff of every touched file to be re-read).
6. **The L3 application's result at the same places:** compared by the tool or by `git` between the two commits. It is
   not read as prose.
7. **`DEFECT_TYPES.md`:** see §3, question 1.
8. **The guard runner's two usage lines only**, and the known-failing set written into the instruction (§1 item 7).
9. **Not read:**
   - `cowork_handoff.md` and the protocol's dispatch-protocol section, whose rules the run relies on are carried as
     orders (as since stretch 27);
   - `BUILD_AND_TEST.md` (as session 41; nothing is built or tested);
   - the big dispatch, the L3 session reports, the ruling records;
   - every handoff entry.

**[prediction, to be measured]** Leaving out the loaded `CLAUDE.md`, the pilot reads the instruction plus about 30 KB.

### 2.2 Claude Code, a later applier run

It reads the same list as 2.1, with two changes. It does not read `rebuild.py` and its README, which are absorbed by then.
And it reads the applier's own usage text instead.

**On the instruction itself, the record answers it [reading; the user may overrule].** A *fixed opening line* that names a file means the same file
every time. With *"no per-stretch instruction"*, that makes it **one standing applier-run instruction**, written in
the pilot and established with the applier. What changes from run to run goes in a short header at the top of each
edit-list file:
- the ruling record to land;
- the expected start commit;
- the three ruling-2 values;
- the expected list of changed files.

The header is checked with the edit list in the ruling sitting's own check turn. **[reading]** This replaces writing
and comparing an instruction per run (the form of sessions 39 to 41) with nothing. The exact header is the pilot
dispatch's to design.

### 2.3 Cowork, the sitting that writes edit lists

1. **The family's ruling record, whole.** Every numbered amendment must become an edit, and the count table checks that
   nothing is missed. So the whole record is the work's own range (entry 1265's rule: read what the work applies),
   as the Task 4 ruling also had it (entry 1276 §0 ruling 1 item 2).
2. **The family's ratification surface, at its table of rows and disposition words only.** The reading-file lines are
   generated from it (Ruling 1 (a)).
3. **Each target file at the places the edits touch, located by search, at the text the edits apply to.** For the pilot,
   that is the text at `e855ff2a…` (§1 item 7). For a later family, it is the text at the commit the last applier run
   left, as verified.
4. **The session-start read by ruling 2**, and the newest handoff entry. Earlier entries are read only where a point
   they carry is not restated.
5. **Kept out for the pilot, by Ruling 2's "from their ruling records alone":**
   - the big dispatch's ledger entries for the chosen families;
   - the L3 application's instructions and reports for those places;
   - the target files at the current commit.

   Reading any of them would let the L3 application's result shape the edit list, and the comparison would then no
   longer test the applier against an independent result.

### 2.4 Cowork, the sitting that verifies an applier run

Under Ruling 1 (c), this is the first act of the next ruling sitting. It reads:
- the three git reference files;
- the commit object;
- the applier's report, in full;
- the count table;
- the changed paths, by the established `treediff.py`.

It reads Claude Code's closing message in full and treats it as unverified until checked at the objects (the user's rule
of 2026-09-03).

---

## 3. The two points the record leaves open

### Question 1 — `DEFECT_TYPES.md` in the self-check after each Claude Code run

**What is being decided.** Whether Claude Code reads the whole defect catalogue after every run (18,368 bytes), or
less. The user asked for this to be revisited (§1 item 5). With many short runs, the cost recurs per run.

**Alternative 1A — read it whole, unsplit (as sessions 39 to 41).**
- *Towards the ultimate objective (maximum-precision inference, #4):* under Ruling 1 the applier is meant to make each
  later amendment to the specifications. A defect in it, or in a run, would spread to every family. A self-check against the whole
  catalogue gives the best chance of catching a defect nobody foresaw, which is what the self-check is for.
- *Towards the guiding principles:* `CLAUDE.md`'s self-check names *"the known problem types"* without a narrower
  scope [checked]. #6: no second home for any defect type.
- *Cost:* about 18 KB per run. That is about a tenth of the loaded `CLAUDE.md` [arithmetic].
- *Meta level:* none added; this keeps the present practice.

**Alternative 1B — read only the rows the instruction names as bearing on tools and documentation.** For example,
DT-11 (hand-transcribed measurement number), DT-12 (stale anchor or dangling reference), DT-18, DT-20, DT-23 to DT-26 [reading, from the
table's row titles only; not a vetted selection].
- *Towards the objective:* it saves perhaps two thirds of the 18 KB per run [prediction]. But a defect of a type the
  writer did not foresee is the one the self-check is there to catch, and a pre-selected list cannot catch it.
- *Towards the principles:* the selection would be a completeness claim checked only inside a scope nobody checked.
  That is exactly the shape the catalogue itself names as **DT-26** (*"a completeness claim proven only WITHIN a scope
  that was itself never checked"* [checked at its row]). It also conflicts with the self-check's wording.
- *Meta level:* a writing-side judgment per instruction. That is small, but it recurs.

**Alternative 1C — split the file into two:** one for defects in analysis code, one for defects in tools and records.
- *Towards the objective:* the same saving as 1B, and it is fixed once instead of chosen per run. The same risk applies,
  moved into the split.
- *Towards the principles:* a standing file changes, and which defect belongs where is itself a judgment. Some types
  plainly fit both, for example DT-2, an unestablished measurement tool or constant. The split would either copy rows
  (#6) or force one home for a defect that belongs to both. It also needs a Claude Code dispatch of its own.
- *Meta level:* apparatus. It changes a standing file for a saving of about 12 KB per run.

**Recommendation: 1A, read it whole.**
- *Towards the objective:* the tool being established is meant to make each later specification amendment, so the
  self-check's reach matters more than before.
- *Towards the principles:* 1B and 1C narrow the self-check in exactly the way DT-26 warns against, and 1C adds a
  file change and a dispatch.
- *Meta level:* 1A adds nothing.
- *Cost:* small next to `CLAUDE.md`'s loaded size, which question 2 is about. The revisit the user asked for is
  then done, and the answer is to leave the file as it is.

### Question 2 — when rulings 3 and 4 (the standing file, then the `CLAUDE.md` split) are carried out, relative to the pilot

**What is being decided.** Rulings 3 and 4 are decided, and so is their order: 3 before 4 (§1 item 5). Their timing,
*as soon as it fits*, is entry 1264's reading of the user's words (§1 item 2). The new route makes that timing matter
more, because every applier run loads the whole `CLAUDE.md` (170,510 bytes). The record does not say whether the two
should be carried out before the pilot, after it, or later. Ruling 3 is Cowork work and needs no dispatch. Ruling 4
needs a Claude Code dispatch of its own. Only one instruction may be dispatched at a time (the parked-instruction
rule), so the split and the pilot cannot run side by side. And the pilot cannot carry the split: they are separate
concerns, and the record's practice is one revertible commit per edit set (the application-approach surface §2
[checked]).

**Alternative 2A — ruling 3, then the split, then the pilot.**
- *Towards the objective:* every run from the pilot on loads the smaller file. But the pilot, which is on the way to
  the L3 ratification act and to the next layer, waits for the standing file and for one more dispatch: a writing
  sitting, a check, a Claude Code run and a verifying sitting [prediction: three or four sittings in all]. The split is
  *"the largest act"*.
- *Towards the principles:* #19 is untouched. The split moves defences word for word (#12) and changes no rule.
- *Meta level:* apparatus, at a high level, done before the work it serves.

**Alternative 2B — the pilot first; then ruling 3 and then the split, both before the first later applier run.**
Ruling 3 may be done earlier if a sitting has room, as long as it comes before the split.
- *Towards the objective:* the pilot is not delayed. Only one run, the pilot, pays the full `CLAUDE.md` cost, and every
  later applier run gets the smaller file. **[prediction]** If the defences are a large share of the six sections,
  each later run saves tens of KB. That share was not measured here. **[UNSETTLED]**
- *Towards the principles:* as 2A. It also keeps the pilot's measured time and sittings about the applier alone, not
  mixed with the split.
- *Meta level:* the same apparatus act, placed where its saving starts to recur.

**Alternative 2C — leave the timing to the sittings' capacity judgments, as now.**
- *Towards the objective:* since entry 1265 both have been carried on such judgments without being done. The cost
  recurs per run, now more often than before.
- *Towards the principles:* nothing changes. *Meta level:* none added.

**Recommendation: 2B, the pilot first; then ruling 3 and then the split, both before the first later applier run.**
- *Towards the objective:* it does not delay the tool on the critical path, and the saving starts where it recurs.
- *Towards the principles:* it keeps each act one concern and one revertible commit. It also keeps the pilot's
  measurement clean.
- *Meta level:* 2B is the same acts as 2A, placed better. 2C leaves undone two decided acts whose value the new route
  raises.

**What 2B would set in motion, in order:**
1. The pilot dispatch.
2. The standing file of ruling 3, written by a Cowork sitting, unless an earlier sitting has already had room for it.
3. The split's dispatch, written and checked after the pilot's commit is verified and the standing file exists.
4. The later applier runs.

Where the L3 ratification act falls between these is unchanged by this question. It is Cowork work, and any
amendment from it goes by the new route (Ruling 2 of 2026-11-28).

---

## 4. What the standing file of ruling 3 holds — stated, not asked

The new kind of work does not change what the file would hold: the rules and the plan in force, starting from entry
1259 §0 and entry 1260 §0 (entry 1260 §3 item 6 [checked]). **[reading]** Only its timing is asked, in question 2.

---

## 5. What this surface does NOT do

- It writes no dispatch, builds no tool, runs no pilot, edits no specification, no reading file and no tracked
  document.
- It does not change any rule of `CLAUDE.md` or of `cowork_audit_protocol.md`. The lists in §2 carry those rules as
  orders, as the Task 4 and Task 5 lists did.
- It allocates no decisions-register identity: rule (c) of the register is suspended, and
  `cowork_register_rule_c_suspension_2026_08_28.md` is the route.

## 6. The questions, to be put one per turn, after this surface has been read

1. `DEFECT_TYPES.md` in each Claude Code run's self-check: 1A, 1B or 1C?
2. Rulings 3 and 4 (the standing file, then the `CLAUDE.md` split) relative to the pilot: 2A, 2B or 2C?

## 7. The sitting's own check, run as a turn of its own before delivery

Coherence, completeness, correctness and words that claim too much, each claim compared with its object. Corrections
made (the surface is not yet delivered, so no former wording is kept, by the user's rule of 2026-11-27 at 20:45):
1. **Material:** ruling 4's quotation had dropped *"comes last"* behind an ellipsis, and the rulings' stated order
   (*"1 first …; then 2, then 3, then 4"*, entry 1260 §0) was missing. It is restored in §1 item 5. Question 2 now puts
   ruling 3 before ruling 4 in every alternative, and §4 no longer leaves ruling 3's timing to a separate judgment.
   The recommendation's substance is unchanged: the pilot first.
2. What Claude Code stopped reading was dated "since the Task 4 ruling"; it was since stretch 27 (ruling 1 of
   2026-11-27, after its check). It was given as the whole of two files; it was lines 1–255 of `cowork_handoff.md` and
   the protocol's marked sections, with their sizes (§1 item 3, §2.1 item 9).
3. The `DEFECT_TYPES.md` reads of sessions 39 to 41 are now labelled by what was read: sessions 40 and 41 at their
   instructions, session 39 through the Task 4 ruling's list. `BUILD_AND_TEST.md` not being read is now checked at
   session 40's instruction too.
4. Claims too wide: "the largest single read of every Claude Code run" became "the largest fixed read of a session";
   "reads loose objects only" became "reads loose objects; its README names no route for packed ones"; "will make
   every later amendment" became "is meant to make each later amendment"; the standing-instruction derivation in §2.2
   is now labelled a reading.
5. An inapt principle reference was replaced: one revertible commit per edit set is cited to the record's practice,
   not to #14, which concerns behaviour changes.
6. Added for completeness (§2.1 item 3): why the three ruling-2 files stay in the session-start read.
7. Words: "expected figure" became "expected value", "the rest" became "the remainder", "notes" became "remarks", "usage
   note" became "usage text" (`CLAUDE.md`'s reserved musical words). DT-11 and DT-12 are named as the catalogue names
   them.

Re-checked and standing: every size and modification time against the listings; the quotations of ruling 5, Ruling 1
(c), Ruling 2, the self-check and DT-26 at their sources; 18,368 / 170,510 is about a tenth; 3,683 + 6,847 = 10,530.
Left open and marked: whether the start commit's trees and file contents are loose, and what share of the six
`CLAUDE.md` sections is defence.

*Provenance: Cowork, 2026-11-28 (Stockholm), the sitting booted on entry 1287.*
