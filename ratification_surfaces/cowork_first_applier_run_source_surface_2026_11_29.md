# Decision surface — what the first applier run carries, and so what comes next in the plan (2026-11-29)

*Written by the Cowork sitting booted on handoff entry 1308. **[checked]** means read at the object by this sitting;
**[relayed]** means taken from a record this sitting did not verify at its object; **[reading]** means this sitting's
inference.*

**What kind of decision this is.** It is about the order of work, which is governance apparatus, not about the analysis
software. **It ONLY decides documentation and working order. No alternative below changes any algorithm the
specifications define.** The currently decided L3 method is `FRAMEWORK.md` §5's L3 block, with cadence cues at L1 and
cadence type at L3, as amended by the 55 L3 family ruling records of 2026-11-02 to 2026-11-08. Those amendments are
written into `cowork_derived_specification_l3_2026_11_08.md`, which is not yet ratified (the standing file
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` §4 [checked]). Alternative A leads to a later act in which
the algorithm may change, but this decision does not change it.

---

## 0. Words used here

- A **family ruling** is one of the user's rulings on a group of related rows of a comparison reading file. L3 had 55 of
  them.
- An **edit list** is the section a family ruling's record now carries: for each edit, the file, the exact current text
  (found once), the new text, and the ruling it comes from (Ruling 1 (a) of
  `records/cowork/rulings/cowork_rulings_2026_11_28_application_approach_sitting.md` [checked]).
- The **applier** is the one tool that reads an edit list and makes the edits,
  `tools/audit/stretch_verify/apply_edit_list.py`. It was established by the pilot within one declared bound, and it has
  two known limits that are still open (the standing file §3 item 2 [checked]).
- An **applier run** is a short Claude Code run that lands a ruling record, runs the applier and the guards, commits and
  pushes (Ruling 1 (c) [checked]).
- The **standing applier-run instruction** is the one fixed instruction every applier run reads. A short header in each
  edit-list file carries what changes from run to run. That design is a reading of the reading-list surface §2.2
  [checked that it is labelled a reading there].
- The **L3 ratification act** is the user's ratification, on a decision surface, of the L3 derived specification as a
  whole. The L3 reading file's §15 still reads NOTHING [relayed through the standing file §6].
- The **audit's documentation-only corrections** are four findings of the external audit, recorded at handoff entry 1254
  §2 item 2 as numbers 9, 10, 11 and 16, which change wording only. They are owed as staleness fixes after the L3
  application's Task 5 closed (entry 1254 §2 item 3 and §3 step 3 [checked]).

## 1. The facts

1. **The plan's next item** is the standing applier-run instruction, written and established together with the first
   applier run. That run also removes `rebuild.py` and updates the applier's README in the same commit, closes or states
   the applier's two known limits, with a negative test for a Windows drive prefix, and pushes (the standing file §6 item
   2 and §3 item 3 [checked]). **The run needs a first edit list. No edit list exists apart from the pilot's:**
   `records/cowork/edit_lists/` holds only `edit_list_pilot_l3_cadence_mass_2026_11_28.md` [checked at the folder's
   listing today].
2. **No family ruling is waiting to be applied.** All 55 L3 family rulings were applied by the L3 application, which
   closed with session 41 (the standing file §4 and §5 [checked]). The standing file names no other family ruling
   [checked]. This sitting did not search the rulings folder for a ruling made after 2026-11-08 that the standing file
   leaves out [not checked].
3. **The record does not place the L3 ratification act.** The reading-list ruling says *"Where the L3 ratification act
   falls among these is not decided by this ruling; any amendment it produces goes by the new route"* (Ruling 2 of
   `records/cowork/rulings/cowork_rulings_2026_11_28_reading_list_sitting.md` [checked]). The standing file lists the act
   under *"Owed, not yet placed in that order"* [checked].
4. **What the L3 ratification act is to weigh.** Entry 1254 routed the audit's L3 findings 1, 5, 6 (its L3 side), 7 and
   8, and L3's half of finding 16, to that act. Findings 1, 5, 7 and 8 are marked as changing the algorithm (entry 1254 §2
   items 2 and 3 [checked]). So the act may produce amendments, and those would be the first real family edit list. It may
   also produce none [reading].
5. **What the audit's documentation-only corrections need.** Entry 1254 records only a one-line summary of each finding.
   **The audit report itself was "not landed, not in the repository"** (entry 1254 §2 item 1 [checked]). So writing
   those corrections as an edit list means first deriving each one again from the specification text. Entry 1254 also
   gave findings 9, 10 and 11 a second destination, the whole-architecture coherence review, because they lie in files
   that are already ratified (its §2 item 3 [checked]). Whether they have been made since is not recorded (the standing
   file §6 [checked]). The L2 specification still has 218,121 bytes and the L3 specification 220,485, the sizes entry
   1254 staged [checked at today's listing]. **So the L2 and L3 corrections have very probably not been made** [reading].
   The L0/L1 specification and `FRAMEWORK.md` have changed since, through the L3 application's Task 4, and this sitting
   did not check whether finding 10 or 11 is still open there.
6. **Who writes an edit list is settled:** the sitting that takes the family ruling writes it, finding each current text
   exactly once (Ruling 1 (a) [checked]). It is not part of this question.

## 2. The alternatives

### A — the L3 ratification act comes next; the standing applier-run instruction is written with the first family edit list it produces

- *Towards the ultimate objective (maximum-precision inference, #4):* it reaches the open questions that bear on
  inference first. Findings 1, 5, 7 and 8 are about how L3 is specified to work, and the act is also the gate to the
  coherence review that ends the detail phase (the standing file §6, *After the L3 cycle* [checked]). Cost: the standing
  instruction and the removal of `rebuild.py` wait for the act. If the act produces no amendments, they wait longer, for
  the next source of family rulings.
- *Towards the guiding principles:* the applier's first real use is the purpose it was made for, a family ruling's edit
  list (Ruling 1 (a) to (c)). #6 holds, because `rebuild.py` and the applier stand side by side a little longer, but
  that is already declared and bounded with a retirement (the standing file §3 item 3, under #23) [checked].
- *Meta level:* it acts on the specification, meaning the analysis. The standing instruction it later carries is
  apparatus.
- *Note:* the act is a new kind of work for this route. Under ruling 5 of 2026-11-27 (the standing file §2 item 9), its
  standing reads would be put to the user before it begins [reading, that it reaches the act].

### B — the first applier run carries the audit's documentation-only corrections; the L3 ratification act after it

- *Towards the ultimate objective:* it gives no direct gain in inference. The corrections fix wording in the
  specifications, which keeps code comparable against a correct specification (#10 (b)). It delays the L3 ratification
  act by the length of one edit-list sitting, one check and one Claude Code run, plus a verifying sitting [reading:
  about three sittings].
- *Towards the guiding principles:* it establishes the standing instruction early, on edits that are wording only, so a
  fault in the instruction would be found on edits where little rests on it (#19). Against it: each correction has to be
  derived again from a one-line summary, because the report is not in the repository. That is work built on a summary
  rather than on its source, which the user names as a degradation tell, and a correction derived that way is a
  premise that has not been checked (#18). It also anticipates the coherence review on findings 9, 10 and 11, which
  entry 1254 gave to that review as well.
- *Meta level:* it acts on documentation correctness, and it advances the apparatus, the standing instruction, first.

**Not offered as an alternative:** carrying the stale line-number citations in
`tools/audit/decisions/backbone_decisions.json` (entry 1308 §2 item 4 (b)) on the first applier run. That file is
generated register data. Rule (d) of the decisions register changes it by editing the source data and regenerating, a
step the applier does not do [checked at `CLAUDE.md`'s decisions-register section]. So the applier does not fit it, and
it stays its own staleness dispatch, as entry 1308 has it.

## 3. Recommendation: A

- *Towards the objective:* of the two, only the L3 ratification act can change how L3 infers, and in the standing file's
  plan it comes before the review that ends the detail phase. B puts wording-only maintenance ahead of it.
- *Towards the principles:* B's early-establishment merit is real, but it buys that by deriving corrections from a
  summary of an absent report, a premise not checked at its source (#18). A uses the applier for what it was made for. The
  side-by-side state of `rebuild.py` and the applier is already declared and bounded (#23).
- *Meta level:* A acts on the analysis first. B acts on the apparatus and the documentation first.

**What A sets in motion, if chosen:** the next Cowork sitting prepares the L3 ratification act. It first puts that act's
standing reads to the user under ruling 5 of 2026-11-27, if the record shows ruling 5 reaches it. The standing applier-run
instruction is written by the sitting that writes the first family edit list the act produces. The audit's
documentation-only corrections stay owed as they are.

**What B sets in motion, if chosen:** the next Cowork sitting derives the documentation-only corrections again at the
specification text, writes them as an edit list with the run header, has it checked, and writes the standing applier-run
instruction with it. The L3 ratification act follows after that run is verified.

## 4. What this surface does NOT do

It writes no dispatch, no edit list and no instruction. It edits no specification and no tracked document, and it
changes no rule. It allocates no decisions-register identity: rule (c) of the register is suspended, and
`cowork_register_rule_c_suspension_2026_08_28.md` is the route.

## 5. The question, to be put alone in a later turn

What does the first applier run carry: A (the L3 ratification act first, with the standing instruction written for its
first family edit list) or B (the audit's documentation-only corrections first, then the ratification act)?

## 6. The sitting's own check, run as a separate pass before delivery

Each claim was compared with its object, for coherence, completeness, correctness and words that claim too much.
1. The claim "no family ruling is waiting" originally read as if established across the rulings folder. It now says only
   what the standing file shows, and marks the folder as not searched (§1 item 2).
2. The claim that the L2 and L3 corrections were not made rests on file sizes. It is labelled a reading, and it is limited
   to those two files. The L0/L1 file and `FRAMEWORK.md` have changed and are marked as not checked (§1 item 5).
3. The claim that the L3 act "may produce amendments" is limited to the findings marked as changing the algorithm, and it
   says the act may produce none (§1 item 4).
4. The reach of ruling 5 to the ratification act is labelled a reading (§2 A, §3).
5. "About three sittings" for B is labelled a reading.
6. In the recommendation, "the only pending act that can change how L3 infers" was too wide, because the coherence review
   can also change it. It now reads "of the two, only …".

Re-checked and standing: the folder listing of `records/cowork/edit_lists/`; the quotation of Ruling 2 of the
reading-list record; entry 1254 §2 items 1 to 3 and §3 step 3; the standing file §3 items 2 and 3, §4, §5 and §6; the
two specification sizes against today's listing.

*Provenance: Cowork, 2026-11-29 (Stockholm), the sitting booted on entry 1308.*
