# Ruling record — 2026-11-28 — how rulings are applied to the specifications from now on

> **STATUS: RULING RECORD.** Cowork, 2026-11-28 (Stockholm), the sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_eighty_six.md`, doing entry 1283 §3 Part A.
> An interim carrier under the standing clause that a sitting record is written at the first ruling (P-4) and lands in
> git at the next dispatch's Task 0. Both git reference files read `249fa4da9bb4b2158b8cc3f2d39e04019a28b909` at this
> sitting's boot [checked].

## 0. What was put, and in what form

The surface is `ratification_surfaces/cowork_application_approach_surface_2026_11_28.md`. It stands alone and is not
reproduced here (#6). It was written after a fact-check at the objects. It was checked for coherence, completeness,
correctness and words that claim too much in a turn of its own (its §5: fourteen corrections, plus one at delivery, none
changing the recommendation). It was delivered whole as text in a later turn. The choice question was put alone in the
turn after that, in plain text, with no widget. The surface carried five alternatives, each weighed towards the ultimate
objective, towards the guiding principles and marked for its meta level, with a recommendation in those three terms:
1. edit lists at ruling time, one applier tool, applied family by family, and a count table;
2. the same, with Claude Code's edit tool and a check list;
3. one application act with less ceremony;
4. the current form unchanged;
5. edit lists applied all at once at the end.

## 1. Ruling 1 — alternative 1 (the user's word: "1")

**How rulings are applied to the specifications from now on:**
- (a) **Each family ruling's record carries an edit list.** Per edit, it gives:
  - the file;
  - the exact current text, found once by the ruling sitting;
  - the new text;
  - the ruling it comes from.

  The user's ruling covers the words themselves. The reading-file lines are generated from the family surface's table of
  rows and disposition words.
- (b) **One applier tool**, written once and **established by a pilot before anything rests on it (#19)**. It:
  - refuses any edit whose current text is not found exactly once;
  - checks that the diff touches only the listed sites and that each new text is present;
  - writes a short report.

  It absorbs `tools/audit/stretch_verify/rebuild.py` rather than standing beside it (#6).
- (c) **The rulings are applied family by family**, or a few at a time, each by a short Claude Code run with a fixed
  opening line: first checks, land the ruling record, run the applier and the guards, commit and push. There is no
  ledger, no big dispatch, no release period and no per-stretch instruction. Each run's commit is verified at the
  objects before the next family's edit list is written against the amended text.
- (d) **A generated count table** matches each numbered amendment of each ruling record to an edit and a landed site.

**The pilot, as the surface gives it:**
1. Write the edit lists of one or two L3 families from their ruling records alone.
2. Apply them to the declared start commit of the L3 application (`e855ff2a38883bc453b3f1c83cb20b9fd89cda05`).
3. Compare the result with what the L3 application's sessions produced at the same sites.
4. Record time and sittings per family.

**What the ruling amends.** No ruling in force:
- It decides what the next layer's route ruling says at its step 2.
- It adds an edit-list section, with numbered amendments, to the form of a family ruling record.
- It conforms to the dispatch-protocol clauses of `cowork_audit_protocol.md` [the surface's reading].
- It triggers ruling 5 of 2026-11-27 (entry 1260 §0), whose reading-list surface for the applier runs is owed before the
  first such run.

**Documentation and working procedure only. Algorithm: no change.** The currently decided L3 method stands as ruled:
`FRAMEWORK.md` §5's L3 block with cadence cues at L1 and cadence type at L3, as amended by the 55 L3 family ruling
records of 2026-11-02 to 2026-11-08. Those amendments are now written into
`cowork_derived_specification_l3_2026_11_08.md`, which is not yet ratified.

## 2. Ruling 2 — the pilot runs BEFORE the L3 ratification act (the user's word: "A")

**What was put.** A short surface of its own, delivered in the turn after Ruling 1 was recorded, because the main surface
named the pilot's timing without weighing it:
- A: the pilot before the ratification act;
- B: the pilot after it.

Each was weighed towards the objective, towards the principles and for its meta level. The recommendation was A, and
the surface marked as unsettled whether the L3 ratification act will itself produce amendments. The question was put
alone in the next turn, in plain text, with no widget.

**As ruled.** The pilot runs before the L3 ratification act. The pilot is:
- the applier tool written by a Claude Code run;
- the edit lists of one or two L3 families written from their ruling records alone;
- those edits applied to `e855ff2a38883bc453b3f1c83cb20b9fd89cda05` and compared with what the L3 application produced
  at the same sites;
- time and sittings recorded.

The tool is established (#19) before the first act that could rest on it. If the ratification act produces amendments,
they go through the new route.

**Owed before the pilot's first Claude Code run:** the reading-list surface of ruling 5 of 2026-11-27 (entry 1260 §0)
for the new kind of work.

**Documentation and working order only. Algorithm: no change.** The currently decided L3 method stands as in §1.

## 3. What this record does NOT do

It writes no dispatch, builds no tool and runs no pilot. It edits no specification, no reading file and no tracked document. It does
not change how the L3 ratification act is run. It allocates no decisions-register identity: rule (c) of the register is
suspended, and `cowork_register_rule_c_suspension_2026_08_28.md` is the route.

*Provenance: Cowork, 2026-11-28 (Stockholm), the sitting booted on entry 1286. The user's words: the opening
instruction; "continue"; "continue"; "continue"; "1"; "continue"; "A".*
