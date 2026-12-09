# Decision surface — what the sittings of the measurement-design phase read (ruling 5 of 2026-11-27), 2026-12-09

> **STATUS: DECISION SURFACE; RULED "A" by the user, 2026-12-09, 09:33 (`records/cowork/rulings/cowork_rulings_log.md`,
> entry of that time).** *Former wording, kept:* "DECISION SURFACE, delivered for reading. Nothing is asked in the turn
> that delivers it; NOT RULED."
> Cowork, 2026-12-09 (Stockholm), the sitting started on `records/cowork/progress.md` ("Next", item 2) that verified
> the landing commit `d322790894`. The full form, because the user named this kind of surface (the standing file
> `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §1 items 9 and 22).
>
> **Documentation and algorithm, kept apart.** This surface only sets procedure: what each Cowork sitting of the
> measurement-design phase reads, and what it does not read. **It changes no algorithm, and no question it prepares
> changes one.** The analysis method as currently decided is the one the standing file's §3 states: the five
> specification files (`FRAMEWORK.md`, the L0/L1, L2 and L3 specifications and the voice-leading axis file) at the
> blobs of the second coherence-review edit list, commit `f1787735cb…`. No measurement-design specification exists
> yet; how the analysis is graded today is stated in `docs/rules/gate_and_preset_policy.md`, which this surface does
> not change.
>
> **Labels**, kept on the claims that carry the decision: [checked] read at the object by this sitting; [relayed]
> taken from a record this sitting did not re-read at its own home; [reading] this sitting's inference, the user's to
> correct.

## 0. What is being decided, from the beginning

**The measurement-design phase** is the fifth of the six phases the user ruled on 2026-08-15 (preparation, pilot,
framework, detail specifications, measurement design, audit). Its definition, in the words of
`ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md` §3.5 [checked, lines 326 to 347]:

- *Purpose:* *"derive the measurement layer's DESIGN content — metric definitions, grading conventions,
  what-is-ground-truth decisions"*. In plain words: write down, as a specification, how the output of the harmonic
  analysis is to be compared with human analyses, which human analyses count as the standard, and how good that
  standard itself is.
- *Inputs:* *"the ruled grading conventions (the user's rulings survive the sort as design intent); the fit ledgers
  and measurement records via the fact-gate;"* and the ground-truth ceiling measurement of open item OI-179, *"desk
  simulation first"*. The fact-gate is the admission test in front of `EMPIRICAL_FINDINGS_LEDGER.md`: *"does the
  fact survive the implementation being thrown away?"* [checked at the ledger's §1]. OI-179 is the open item that
  says nobody has measured how far two human analysts agree on this repertoire, so a remaining disagreement between
  our analysis and one analyst cannot yet be told apart from a disagreement between analysts.
- *Postcondition:* *"the measurement layer's specifications derived and ratified; the ceiling measurement designed
  (not necessarily run — its own gates govern)"*.
- *Constraints:* *"no change to any running measurement tool, gate or committed reference"*; and nothing the
  measurements produced reaches the analysis redesign *"except through the fact-gate"*.

The live home for amendments to phase constraints, `PHASE_CONSTRAINTS_AND_STOP_RULES.md`, holds one ratified
amendment, for the framework phase, and nothing for this phase [checked: the file read whole].

**Ruling 5 of 2026-11-27**, in its own words: *"whenever a different kind of work from the present one (the L3
application's stretches) begins, revisit what the session-start read and the other standing reads need to contain
for that work — whole documents, and parts of documents that could be left out or moved to separate files — and put
it to the user as a decision surface before the new kind of work begins"* [relayed: quoted from
`ratification_surfaces/cowork_l3_ratification_standing_reads_surface_2026_11_29.md` §0, which read it at handoff
entry 1260 §0 item 5].

**The question this surface prepares:** what a Cowork sitting of this phase reads at its start and for its work.
One real choice remains (§2). Everything in §1 follows from rules already made.

**A term used below.** A *deriving sitting* is a sitting that writes statements of a measurement-design
specification. A sitting that writes a decision surface, prepares inputs, compares, or verifies a Claude Code run
is not a deriving sitting. The phase definition's own word is *"deriving session"* (§3.8).

## 1. What the record already settles, stated so it is not asked again

1. **Ruling 5 reaches this phase.** The standing file's §1 item 9 applies it to every new kind of work, and its §4
   item 3 names this surface as the phase's first act [checked].
2. **What every sitting reads at its start.** `records/cowork/progress.md` whole (5,199 bytes today, capped at
   10,000 by `tools/audit/size_cap_check.py`); the session-start comparison of `STATUS.md`, `DECISIONS.md` and
   `tools/audit/nongating_apparatus_rows.json` by size against the values `progress.md` records, a changed file read
   in full (the standing file §1 item 6); and of the standing file (25,086 bytes) its §1 and §4 with the lists under
   §4. Its §3 is read by a sitting that puts a ratification question, because each such question states the
   currently decided method (the user's rule of 2026-10-07). Its §2 is read only by a sitting that writes an edit
   list. `CLAUDE.md` is loaded into the sitting's context as the project's instructions and is not read as a step
   [checked for this sitting; for later sittings a reading].
3. **The phase's own definition** is read by the first sitting of each kind of work in the phase: §3.5 and §3.8 of
   the phase-definition surface (lines 326 to 347 and 385 to 394), not the surface whole (47,596 bytes).
4. **What the framework says about measurement** is read at its places, not whole (`FRAMEWORK.md` is 202,710 bytes):
   §10, *Quality and testing* (lines 1283 to 1374), which holds the nine behavioral statements B1 to B9, each with
   what would falsify it, and the three bounds on every claim of correctness; and the three places that hand a
   question to this phase: line 149, line 783 and design point DP-P at lines 1267 to 1271 (how the terms of L2's
   candidate score are combined and fitted) [checked: §10 and DP-P read; lines 149 and 783 seen as single lines].
5. **Reads for the work itself follow the user's rule of 2026-11-27, 20:45** (the standing file §1 item 7): only
   what the work needs, at the ranges it quotes or applies. For this phase that gives:
   - the five specification files, each at the statements a measurement definition grades, never whole (they are
     149,808, 234,311, 273,840 and 197,130 bytes beside `FRAMEWORK.md`);
   - `docs/score_inventory.md` (28,316 bytes) at the corpus a question concerns, since `CLAUDE.md`'s table sends
     every task involving scores there;
   - `cowork_design_doc_template.md` and `docs/rules/conventions.md` by a sitting that writes a specification or a
     decision surface (`CLAUDE.md`'s table);
   - the open item OI-179 at its index row (`OPEN_ITEMS.md` line 235) and its detail file `open_items/OI-179.md`, by
     the sitting that takes up the ceiling measurement; `OPEN_ITEMS.md` itself (368,345 bytes) is not read whole;
   - the standing file's list *For the measurement-design phase* (eight entries carried from earlier rulings), each
     at the ruling it names, by the sitting whose work takes that input up.
6. **Published research is read by tool and checked at the paper.** Papers are read through
   `reading_pass/tools/paper_digest.py` or by a subagent that returns a short summary; a claim is checked at the
   paper when a statement of ours first rests on it; a summary is a pointer and never evidence (the standing file §1
   items 15, 17 and 23). Literature questions go to Academia in its fixed claim format (the ratified retrospective,
   `cowork_detail_phase_retrospective_2026_12_08.md` §3 item 1).
7. **The research compilation lies outside this repository.** Its handover is
   `C:\s\ms-antigravity\PHASE6_SOFTWARE_PROJECT_HANDOFF_2026_12_02.md` (the standing file's list). Only `C:\s\MS` is
   connected to this sitting [checked at the device-info call]. A sitting that takes up the compilation's empirical
   comparisons needs the folder `C:\s\ms-antigravity` connected as well; the handover line for that sitting will
   say so.
8. **Not read, unless a question quotes a line of it:** `ARCHITECTURE.md` (533,188 bytes), the four comparison
   reading files under `ratification_surfaces/`, the blind derivations and their briefs, `STATUS_ARCHIVE.md`,
   `DECISIONS.md` whole, and the ruling records whole.
9. **The model.** Opus (`claude-opus-5-5`) for the design and derivation sittings of this phase; Claude Code with
   Sonnet, or Codex with Sol 6.2, for mechanical batches (the standing file §1 item 23).
10. **How the phase is cut into pieces of work is not decided here.** Which specifications the measurement layer
    gets, in what order, and where the desk simulation of the ceiling measurement sits, go on a surface of their
    own after this one, as the granularity of the L3 ratification act did.

Items 1 to 10 are derived from the record. They are not offered as choices; the user overrules any of them by
saying so.

## 2. The one choice that remains: whether a deriving sitting reads the existing measurement material first

**The facts.**

- The phase definition says: *"The implementation-blind rule binds every deriving session"* (§3.8) [checked]. The
  rule, in the same surface's words (lines 117 to 121): the derivation sessions are *"barred from
  implementation-derived material, reading independent sources plus what the fact-gate has admitted. Derive BEFORE
  comparing: the derived statement and its defense are written before the current text or history is opened;
  implementation descriptions found in current specifications are quarantined as audit questions, never absorbed as
  design input."* [checked].
- The user set the first half of that rule aside once, for the framework phase only, on 2026-08-28
  (`PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2.1) [checked]. That entry records what came with it: the document
  written that way *"rests on the current division being right wherever it agrees with it"*, a checkable claim that
  the arrangement does not check, carried as an exposure under principle #18 and *"not discharged"*. `FRAMEWORK.md`
  §10.3 records the second consequence: with an informed author the placement test *"can no longer speak to
  independence, only to coverage"* [checked].
- The existing measurement material is of two kinds, and one file holds both. `docs/rules/gate_and_preset_policy.md`
  (47,963 bytes, 529 lines; read whole by this sitting, which is not a deriving sitting) holds, at lines 175 to 313,
  ten grading and measurement conventions, each with the date it was ruled and its reason: (1) the human annotation
  is the only ground truth; (2) an exotic mode is graded against the minor key of its parent collection; (3) key
  agreement is reported against both the home key and the local key; (4) an abstention counts as a disagreement on
  the root axis, and on the key axis is left out of the denominator with its duration published; (5) a measurement
  publishes its coverage denominator and its breakdown by corpus; (6) a layer is judged on accuracy over the cases
  it answered and on correct abstention, never on raw coverage; (7) during the rebuild an increment is graded by
  direction, not against a fixed threshold; (8) a defensible modal reading that the major/minor ground truth cannot write
  down is a limit of the ground truth; (9) a modulation detector is judged on modulation correctness, not on the
  agreement percentage; (10) the crediting rule is not amended to count a tonicization label as agreeing with the
  annotator's modulated numeral (decisions-register entry D-656). Conventions 1, 2, 3, 7 and 8 name the user as their
  ratifier; for 5, 6, 9 and 10 the file says *"the record states no ratifier"*; for 4 it says *"ruled and
  mechanically enforced"* without a name [checked].
- Around that passage the same file holds the design of the measurement that runs today: the definition of the
  regression stop and its unit (lines 13 to 20), the baselines, the names of the measuring tools, the two-tier class
  policy (lines 353 to 394), and history. Inside the conventions passage itself, tool and function names and
  measured values appear in the reasons [checked]. A second file, `docs/precision_metric_design.md` (30,600 bytes),
  is a draft design of the precision metric; its banner says *"DRAFT. Design + scoping only"* [checked at the
  banner; not read further].
- §3.5 owes no statement-by-statement disposition of the outgoing texts. That duty is in the detail-specification
  phase's postcondition (§3.4), not in this phase's; here the outgoing operational files *"become untrusted sources
  and audit subjects"* [checked at both sections].

So the phase definition gives the conventions to a deriving sitting as input and keeps the design of today's
measurement from it until its own statement is written, and the two stand in one file.

### A — as the record stands: the conventions are read, the existing design only after the derived statement

A deriving sitting reads lines 175 to 313 of `docs/rules/gate_and_preset_policy.md` as the ruled conventions, with
the independent sources (published research, the annotation standards of the ground-truth corpora, the ledger). It
does not open the remainder of that file, `docs/precision_metric_design.md`, the measuring tools or their reports until
its derived statement and the defense of that statement are written. Then it compares, and each difference goes to
the user as a finding. A tool or function name met inside the conventions passage is set aside as a question for
the audit, as the rule already says. Where exactly the line runs inside the file (lines 175 to 313 in, the remainder
after) is this sitting's reading of §3.5's word *"conventions"*.

- *Towards the ultimate objective (maximum-precision inference, #4):* every later claim about precision rests on
  this layer (#19, #21). A metric derived without sight of today's metric is an independent test of it: where the
  two agree, the agreement means something, and where they differ, the difference is a finding. The audit then has
  a measurement specification that was not written from the tools it is used to examine.
- *Towards the guiding principles:* keeps §3.8 as ruled; meets #18 (no load on the unchecked claim that today's
  measurement design is right); #1 and #2 (the derivation starts from published research on the specific question).
- *Meta level:* acts on the analysis's measurement. No new apparatus: the rule, the quarantine and the comparison
  already exist in the phase definition.
- *Cost:* the comparison after each derivation is extra work that B does not have. The two files named above are
  about 78,000 bytes together and no disposition record is owed; what other outgoing measurement texts there are
  was not searched, and how many sittings the comparison adds is not established.

### B — the rule set aside for this phase, as it was for the framework phase

A deriving sitting may read all the existing measurement material as design input, under the incumbency rule the
framework phase used: reading what exists is permitted, citing it as a reason is not (decisions-register entry D-190). It
needs the user's ruling, entered in `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2 as a second amendment.

- *Towards the ultimate objective (#4):* no evidence found by this sitting says that reading today's design first
  would make the measurement more correct. It would make the specification converge on today's design faster,
  which helps only where today's design is right, and that is the unchecked claim.
- *Towards the guiding principles:* departs from §3.8 by ruling, which the user may do (his rule of 2026-10-07 lets
  the objective override a design rule where there is reason to expect better inference; none is shown here). It
  carries the same #18 exposure the framework amendment records as not discharged, now on the layer that grades
  everything else. The audit's examination of the measuring tools against this specification would be weaker for it.
- *Meta level:* acts on the analysis's measurement; one act on the governance record (the amendment).
- *Cost:* the lowest of the three in sittings [reading: no comparison step, no second pass]. This is the ground the
  user's rule of 2026-12-02 (maximum progress, minimum credits, *"without too much sacrifice in regards to prime
  objective"*) could prefer it on.

### C — A, with the conventions first rewritten into a separate input file

As A, but before any derivation a sitting that is not deriving writes the ten conventions into a new file with the
tool names and measured values removed, checked by a fresh reader, and deriving sittings read that file and not the
passage. This is how the detail-specification phase prepared its blind sessions (the briefs at the repository's top
folder, 20,128 to 41,093 bytes each) [reading, from the file names and sizes; the briefs were not opened].

- *Towards the ultimate objective (#4):* a little more isolation than A. What it removes from sight is names and
  measured values inside the user's own reasons, which A already sets aside by rule.
- *Towards the guiding principles:* a second statement of the ten conventions beside their home strains #6 (one
  home per concern) unless every line is a quotation with a pointer.
- *Meta level:* an act on the project's own apparatus, a new input document and its check, before any work on the
  measurement. The user's rule of 2026-08-25 on such acts applies.
- *Cost:* at least one sitting and a check before the phase's first derivation.

### Recommendation: A

A is what the phase definition already says, so it needs no ruling beyond not overruling it. Under A and C the new
measurement specification tests today's measurement design; under B it does not. B is cheaper, and the
saving is real, but it is bought on the one layer where an inherited error is hardest to see afterwards, because
every other check reads its results through that layer. C buys little over A and starts the phase with an act on
the apparatus. If the pace under A proves poor on the first derivation, that is measured work per sitting, and the
choice can be put again with that number.

## 3. What this surface does NOT do

It does not decide how the phase is cut into pieces of work, derive or change any measurement definition, change a
running tool, gate or committed reference, or change an algorithm. It edits no tracked file other than itself,
writes no dispatch, and allocates no decisions-register identity.

*Provenance: Cowork, 2026-12-09 (Stockholm), from the objects named at each label, read through the file tools on
staged copies. No device-shell call was made.*
