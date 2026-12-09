# Rulings log: every ruling of the user's, one dated entry each, appended in order

> **What this file is.** From 2026-12-08 the user's rulings are recorded here, one dated entry per ruling, instead of
> one ruling-record file per sitting (R4 of the working-method redesign, ruled under Ruling 1 "B" of
> `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`). The per-sitting ruling
> records written before this file stay where they are and are cited as before. **No algorithm is defined, decided or
> changed by this header.**
>
> **How it is kept.** Append only: a new entry goes at the end, and an earlier entry is never edited. A correction is a
> new entry that names the entry it corrects. Git keeps the file's history.
>
> **The form of an entry.** A heading of the form *"## 2026-12-09, 10:15: the subject in plain words"*; then the
> question as it was put, or the surface it was put on; **the user's words**, verbatim, in italics; **what is ruled**,
> in plain words; **algorithm:** whether the ruling only files or amends documentation, or also changes the algorithm
> as the specification defines it; and a paragraph opening *Provenance:* (in italics, as the per-sitting records write
> it) that names the surface or document ruled from and, for a generated document, the commit it was ruled at, written
> as the words "at commit" followed by the hash in backticks. That paragraph is where
> `tools/audit/gen_evidence_pin_membership.py` reads what a ruling was taken from, as it does in the per-sitting
> records. It also reads the quoted block that stands before a file's first `##` heading, which in this file is this
> header; it does not read a quoted block below a `##` heading. *(Corrected 2026-12-09: the sentence formerly ended
> "as it does in the per-sitting records; it does not read a quoted block that stands below a heading", which was wrong
> for this header, read by the tool because it stands before the first `##` heading; checked at the tool's
> `own_statement_blocks`.)*

## Entries

## 2026-12-08, 22:23: R5, how the files Cowork writes get into git

The question, put in plain text after the surface and the benefits and drawbacks had been given: Option 1, Claude Code
does all the git work and commits and pushes at the end of every step; or Option 2, Cowork may run `git add` and
`git commit` on the files it wrote, which needs the user's delete permission for `C:\s\MS` and skips the guard pass.
Cowork recommended Option 1.

**The user's words:** *"ok, go with your recommendation"*

**What is ruled:** Option 1. Claude Code keeps every git act, committing and pushing at the end of every step; Cowork
gets no device-shell git act and no delete permission. Files Cowork writes are landed by the next Claude Code run's
first act, as before.

**Algorithm:** none. This files and amends working-method documentation only.

*Provenance:* R5 of `ratification_surfaces/cowork_working_method_redesign_surface_2026_12_08.md` (a hand-written
surface, not a generated one), under Ruling 1 "B" of
`records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`.

## 2026-12-09, 08:01: R7, which checks become scripts

The question, put in plain text after the decision surface for R7, R9, R10 and R6's open point had been given: A, no
new script now, the whole-file convention checker (the retrospective's P-4) staying under the hold until the redesign
is done; or B, lift that hold and build and establish the checker as part of the redesign. Cowork recommended A.

**The user's words:** *"a"*

**What is ruled:** A. R7's written part goes in: mechanical checks are scripts run by the writer; a check needing
judgment goes to a fresh subagent or new session given only the artifact and the question; the labels [checked],
[relayed] and [reading] are kept only on claims that carry a decision. No new script is built now; P-4 stays held
until the redesign is done.

**Algorithm:** none. This files and amends working-method documentation only.

*Provenance:* R7 of `ratification_surfaces/cowork_working_method_redesign_surface_2026_12_08.md` (a hand-written
surface, not a generated one), under Ruling 1 "B" of
`records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`; the choice put in the Cowork
sitting of 2026-12-08 to 09 that verified commit `bfa277fff1`.

## 2026-12-09, 08:05: R9, which rules become hooks

The question, put in plain text after the same surface: A, nothing new (the working-tree read rule is already a hook,
armed; the push to `musescore/MuseScore` is already blocked by `pushurl = disabled` for the `upstream` remote in the
local `.git/config`; the exit-code rule stays prose); B, A plus a small check in the record that the `upstream` push
address stays disabled, built like `tools/audit/guard_armed_check.py` and established once; or C, B plus a hook that
blocks or warns on a shell command without the exit echo. Cowork recommended B.

**The user's words:** *"b"*

**What is ruled:** B. The working-tree read rule and the upstream-push ban are recorded as enforced (the first by the
armed hook, the second by the local git configuration); a check is built that fails when the `upstream` remote's push
address is not disabled, and it is established before anything rests on it (#19). The exit-code rule of
`docs/rules/bash_rules.md` stays a written rule; no hook is built for it.

**Algorithm:** none. This files and amends working-method documentation and adds one checking tool.

*Provenance:* R9 of `ratification_surfaces/cowork_working_method_redesign_surface_2026_12_08.md` (a hand-written
surface, not a generated one), under Ruling 1 "B" of
`records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`; the choice put in the Cowork
sitting of 2026-12-08 to 09 that verified commit `bfa277fff1`.

## 2026-12-09, 08:09: R10, the size cap

The question, put in plain text after the same surface: A, a separate small check script run among the first checks of
every Claude Code landing (written into the standing landing instruction, which is owed an update for R3 in any case);
B, the same check as one more run of the guard runner; or C, no tool, the cap a written rule only. Cowork recommended
A, with a cap of 10,000 bytes for `records/cowork/progress.md` (6,696 bytes when the question was put) beside the 200
lines for `CLAUDE.md` (174 lines when the question was put), and asked whether 10,000 bytes was the right cap.

**The user's words:** *"A. If we have not done that already, maybe claude can be a master that is always read and that
points to satellite sub-laude.md:s that are read depending on task."*

**What is ruled:** A. A check script fails when `CLAUDE.md` passes 200 lines or `records/cowork/progress.md` passes
10,000 bytes; it is established before anything rests on it (#19) and runs among the first checks of every Claude Code
landing. The cap of 10,000 bytes is the recommended value, which the user's "A" did not dispute; he did not name
another. A new standing rule names the rule it replaces (R10's written part). The user's second sentence is a
suggestion, answered in the sitting: `CLAUDE.md` is already such a core (R1, commit `d947e06242`), with its table
*"Read when the task touches it"* pointing to the files under `docs/rules/`.

**Algorithm:** none. This files and amends working-method documentation and adds one checking tool.

*Provenance:* R10 of `ratification_surfaces/cowork_working_method_redesign_surface_2026_12_08.md` (a hand-written
surface, not a generated one), under Ruling 1 "B" of
`records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`; the choice put in the Cowork
sitting of 2026-12-08 to 09 that verified commit `bfa277fff1`.

## 2026-12-09, 08:10: R6's open point, the form of a surface for a real choice that changes no algorithm

The question, put in plain text after the same surface: for a real choice that changes no algorithm and that the user
has not named, A, always the full form; B, a short form (each alternative with one line per ground, the recommendation
kept, the question still alone in a later turn, one decision per turn); or C, B's short form with the question in the
same message as the surface. Cowork recommended B.

**The user's words:** *"B"*

**What is ruled:** B. For a real choice that changes no algorithm and that the user has not named, the surface gives
every alternative with one line on each of the three grounds (towards the ultimate objective, towards the guiding
principles, the meta level), and a recommendation; the question comes alone in a later turn, one decision per turn.
Algorithm decisions, and anything the user names, keep the full form of `docs/rules/conventions.md`'s decision-surface
order, steps 3 to 6.

**Algorithm:** none. This files and amends working-method documentation only.

*Provenance:* R6 of `ratification_surfaces/cowork_working_method_redesign_surface_2026_12_08.md` (a hand-written
surface, not a generated one), under Ruling 1 "B" of
`records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`; the point left unsettled at
item 22 of §1 of `records/cowork/handoff/cowork_rules_and_plan_in_force.md`; put in the Cowork sitting of 2026-12-08 to
09 that verified commit `bfa277fff1`.

## 2026-12-09, 09:33: the measurement-design phase's standing reads, and what a sitting that writes specification statements may read first

The question, put in plain text after the decision surface
`ratification_surfaces/cowork_measurement_design_standing_reads_surface_2026_12_09.md` had been delivered: A, a sitting
that writes statements of the measurement specification reads the ten ruled grading conventions (lines 175 to 313 of
`docs/rules/gate_and_preset_policy.md`) and independent sources first, and opens the rest of today's measurement
design only after its own statement and the defense of that statement are written; B, everything that exists as design
input, which sets the blind-derivation rule aside for this phase by a second amendment in
`PHASE_CONSTRAINTS_AND_STOP_RULES.md`; or C, A with the ten conventions first rewritten into a separate input file
with the tool names and measured values removed. Cowork recommended A.

**The user's words:** *"A"*

**What is ruled:** A. The surface's section 1 (items 1 to 10, the reads that follow from rules already made, which the
user did not overrule) stands with it. The blind-derivation rule of section 3.8 of
`ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md` binds the measurement-design phase as it stands;
no amendment is made to `PHASE_CONSTRAINTS_AND_STOP_RULES.md`. Where the line runs inside
`docs/rules/gate_and_preset_policy.md` (lines 175 to 313 are the conventions; the remainder is read after the derived
statement is written) was put as the surface's reading and was not disputed.

**Algorithm:** none. This files and amends working-method documentation only. The method currently decided is the one
the standing file's section 3 states.

*Provenance:* the decision surface named above (a hand-written surface, not a generated one), written by the Cowork
sitting that verified the landing commit `d322790894`; the phase definition it rests on is section 3.5 and section 3.8
of `ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md`.

## 2026-12-09, 09:53: how the measurement-design phase is cut into chapters, and where the ceiling's desk simulation sits

The question, put in plain text after the decision surface
`ratification_surfaces/cowork_measurement_design_granularity_surface_2026_12_09.md` had been delivered and checked by a
fresh reader: where the desk simulation of the ground-truth ceiling (open item OI-179) sits. A, first, before any
chapter, on a unit of measurement assumed in advance; B, after chapters 1 (the ground truth), 2 (the common rules of
every measurement) and 3 (chord root, Roman numeral, local key and its mode), as chapter 4 with the ceiling's design,
followed by chapters 5 and 6; or C, the whole ceiling last, after chapters 5 and 6. Cowork recommended B.

**The user's words:** *"B"*

**What is ruled:** B. The measurement-design specification is written as one file in six chapters, in the order 1, 2,
3, 4, 5, 6; chapter 4 opens with the desk simulation, traced on the unit and agreement rule chapters 2 and 3 define,
and then designs the ceiling measurement. The surface's section 1 (one file; the six chapters and what each covers;
each chapter ratified before the chapters resting on it are derived; chapter 6 names a metric and a ground truth for
each routed input and leaves each input's full premise ledger to its build; literature questions to Academia first;
the model) stands with it, not overruled.

**Algorithm:** none. This sets the order of work only. The method currently decided is the one the standing file's
section 3 states.

*Provenance:* the decision surface named above (a hand-written surface, not a generated one), written by the Cowork
sitting that verified the landing commit `76374a32a1`; it rests on section 3.5 of
`ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md` and on `open_items/OI-179.md`.

## 2026-12-09, 15:31: whether a RomanText analysis can be graded on the key of the whole piece (M-S5)

The question, put in plain text after the ratification surface
`ratification_surfaces/cowork_measurement_design_chapter1_ratification_surface_2026_12_09.md` (question 1 of four) had
been delivered: whether the key of the whole piece (the global key) has a ground truth in a RomanText analysis, which
writes only a sequence of keys. A, adopt M-S5 of chapter 1 as derived: only DCML analyses are graded on the global
key, and a RomanText piece counts as not covered in that comparison; B, take a RomanText analysis's first key as its
global key, as a declared assumption; or C, derive a global key from the whole key sequence by a stated rule of ours,
as a declared assumption. Cowork recommended A.

**The user's words:** *"A"*

**What is ruled:** A. M-S5 of `cowork_derived_specification_measurement_design_2026_12_09.md` stands as derived: no
global key is taken from a RomanText analysis by any rule of ours; the global-key comparison runs only on annotations
whose own standard writes a global key; a RomanText-annotated piece enters that comparison's coverage denominator as
not covered. Convention 3's two reported key columns stay; the local-key column runs on RomanText analyses as before.
What today's governing measurement takes as the chorales' global key is an audit question (§C1.4 item 1 of the
chapter), not changed now.

**Algorithm:** none of the analysis. This decides the measurement's ground-truth rule; no running measurement tool,
gate or committed reference changes now. The method currently decided is the one the standing file's section 3 states.

*Provenance:* the ratification surface named above, written by the Cowork sitting that verified `refs/heads/master` =
`604c172476…`; the statement rests on the DCML documentation and the *When in Rome* syntax guide as cited in M-S5.

## 2026-12-09, 15:33: convention 2's rule or its explanation, for three of the five dominant-family exotic modes (OQ-M3)

The question, put in plain text as question 2 of the ratification surface
`ratification_surfaces/cowork_measurement_design_chapter1_ratification_surface_2026_12_09.md`: convention 2
(`docs/rules/gate_and_preset_policy.md` lines 193 to 197) grades an exotic mode against *"the minor key of the
collection it belongs to"* and explains this as *"the key it is the dominant of"*; the two agree for the Phrygian
dominant and the Mixolydian ♭6 and differ for the altered scale, the Lydian dominant and the Lydian augmented. A, leave
OQ-M3 open, to the audit with the convention's own measurement report (audit question A3 of chapter 1); B, the rule
governs now and the explanation is corrected; or C, the explanation governs now and the rule is corrected. Cowork
recommended A. (The user first answered *"continue"*; Cowork asked again for the choice.)

**The user's words:** *"A"*

**What is ruled:** A. OQ-M3 of `cowork_derived_specification_measurement_design_2026_12_09.md` stays open and goes to
the audit phase together with A3. Convention 2 stands as ruled, unamended. Chapter 1 is ratified without settling
OQ-M3 (subject to question 4 of the same surface).

**Algorithm:** none of the analysis; the decided method produces none of the five modes (L2-S6). No running
measurement tool, gate, committed reference or ruled convention changes. The method currently decided is the one the
standing file's section 3 states.

*Provenance:* the ratification surface named above; the convention's text read at its file by the same sitting.

## 2026-12-09, 15:36: the form of the measurement-design specification file, against the template's fourteen sections

The question, put in plain text as question 3 of the ratification surface
`ratification_surfaces/cowork_measurement_design_chapter1_ratification_surface_2026_12_09.md`:
`cowork_design_doc_template.md` binds every specification to its fourteen sections *"in full"* (its lines 77 to 85),
while the ratified L2 and L3 derived specifications use their own form (terms, subject, how to read a statement, the
statements, open questions, the derivation's record) and neither mentions the template. A, the L2 and L3 form for this
file, the fourteen-section question kept open for all the derived specifications together; B, this file follows the
fourteen sections; or C, the L2 and L3 form plus one closing section mapping the fourteen. Cowork recommended A.

**The user's words:** *"A"*

**What is ruled:** A. `cowork_derived_specification_measurement_design_2026_12_09.md` keeps the form its banner states
(one file; a §0 terms table; six chapters in order; statements M-S1 onward across all chapters, each with Defense,
Source class, Status and, where it carries load, Premise and Falsifier; open questions OQ-M1 onward). Whether and how
the derived specifications meet the template's fourteen sections stays an open point for all of them together; it is
recorded as open, neither met nor waived.

**Algorithm:** none. This rules the documentation's form only. The method currently decided is the one the standing
file's section 3 states.

*Provenance:* the ratification surface named above; the template's kind list read at its file, and the L2 and L3 files
searched for "template" and "fourteen", by the same sitting.

## 2026-12-09, 15:37: ratification of chapter 1 of the measurement-design specification (the ground truth)

The question, put in plain text as question 4 of the ratification surface
`ratification_surfaces/cowork_measurement_design_chapter1_ratification_surface_2026_12_09.md`: A, ratify chapter 1 of
`cowork_derived_specification_measurement_design_2026_12_09.md` as corrected after its fresh-reader check, with the
rulings of 15:31, 15:33 and 15:36; B, ratify with named statements held back; or C, do not ratify and re-derive.
Cowork recommended A.

**The user's words:** *"A"*

**What is ruled:** A. Chapter 1 is ratified: statements M-S1 to M-S10 as written, M-S5 as ruled at 15:31; open
questions OQ-M1 (to chapter 2), OQ-M2 (for when the church modes are admitted) and OQ-M3 (open, to the audit with A3,
as ruled at 15:33); the nine comparison findings of §C1.4, for the audit phase; the audit questions A1 to A3 of §C1.5;
and the check record of §C1.6. The two readings the surface named stand with it, not corrected: M-S4 (b) and M-S7 (b),
that a Dorian or Phrygian passage the DCML standard writes as a minor key is minor on the same tonic; and M-S1, that
principle #21 presupposes a human analysis. Chapter 2 may now be derived on it.

**Algorithm:** none of the analysis. This fixes the measurement's ground-truth rules; no running measurement tool,
gate, committed reference or ruled convention changes now. The method currently decided is the one the standing
file's section 3 states (the five specification files at the blobs of commit `f1787735cb…`).

*Provenance:* the ratification surface named above and the chapter at sha256 `a201597c…` (before the rulings were
written into it), both written by the Cowork sitting that verified `refs/heads/master` = `604c172476…`.

## 2026-12-09, 17:20: which corpus figure leads, the pooled share or the mean over pieces (M-S12)

The question, put in plain text as question 1 of the ratification surface
`ratification_surfaces/cowork_measurement_design_chapter2_ratification_surface_2026_12_09.md`, after the surface had
been delivered: A, the pooled duration share over the corpus leads, the mean over pieces published beside it, per
corpus (M-S12 as derived); B, the mean over pieces leads, the pooled share beside it; or C, no headline, both always
given together and every later decision stating which it rests on. Cowork recommended A.

**The user's words:** *"A"*

**What is ruled:** A. M-S12 of `cowork_derived_specification_measurement_design_2026_12_09.md` stands as derived: a
corpus figure is the agreeing duration summed over the corpus's graded pieces divided by their graded duration summed;
the mean over pieces, each piece one equal weight, is published beside it; both per corpus (convention 5).

**Algorithm:** none of the analysis. This fixes how the measurement forms a corpus figure; no running measurement tool,
gate, committed reference or ruled convention changes now. The method currently decided is the one the standing file's
section 3 states.

*Provenance:* the ratification surface named above (a hand-written surface, not a generated one) and chapter 2 of the
specification file, both written by the Cowork sitting that derived chapter 2; neither is yet in git.

## 2026-12-09, 17:24: what L2's combination weights are fitted to (M-S20 (a))

The question, put in plain text as question 2 of the ratification surface
`ratification_surfaces/cowork_measurement_design_chapter2_ratification_surface_2026_12_09.md`: A, the duration-weighted
acceptable agreement of the whole label, on the development pieces, computed by the measurement the specification
defines (M-S20 (a) as derived); B, a weighted sum of the parts' acceptable agreements, the sum's weights ruled by the
user; or C, left open until chapter 3 has defined the parts. Cowork recommended A.

**The user's words:** *"A"*

**What is ruled:** A. M-S20 (a) of `cowork_derived_specification_measurement_design_2026_12_09.md` stands as derived:
L2's combination weights are fitted to the duration-weighted acceptable agreement of the whole label (a whole label
agreeing only where every graded part agrees; any recorded reading credited), on the development pieces, computed by the
one measurement the specification defines. Which parts make up the whole label is chapter 3's. This answers L2-S38's
unsettled point *"what exactly the graded measure is"*, as far as chapter 2 can.

**Algorithm:** it bears on the algorithm as the specification defines it, without changing any ratified wording: it
fills an open point of L2-S38, deciding what the combination weights will be fitted to. No weight is fitted now; no
running measurement tool, gate, committed reference or ruled convention changes. The method currently decided is the
one the standing file's section 3 states.

*Provenance:* the ratification surface named above (a hand-written surface, not a generated one) and chapter 2 of the
specification file, both written by the Cowork sitting that derived chapter 2; neither is yet in git.

## 2026-12-09, 17:25: ratification of chapter 2 of the measurement-design specification (the common rules of every measurement)

The question, put in plain text as question 3 of the ratification surface
`ratification_surfaces/cowork_measurement_design_chapter2_ratification_surface_2026_12_09.md`: A, ratify chapter 2 of
`cowork_derived_specification_measurement_design_2026_12_09.md` as corrected after its fresh-reader check, with the
rulings of 17:20 and 17:24; B, ratify with named statements held back; or C, do not ratify and re-derive. Cowork
recommended A.

**The user's words:** *"A"*

**What is ruled:** A. Chapter 2 is ratified: statements M-S11 to M-S22 as written, M-S12 as ruled at 17:20 and M-S20 (a)
as ruled at 17:24; OQ-M1 answered by M-S15; the new open question OQ-M4; the nine comparison findings of §C2.4 and the
audit questions A4 to A8 of §C2.5, for the audit phase; and the check record of §C2.6. The six readings the surface
named stand with it, not corrected: M-S15 (D-352's bar applied to every axis, as L2-S38 applies it); M-S18 (a) (the
movements of one work, or the variations of one set, resampled as one unit); M-S20 (c) (the all-weights-one arm stays
mandatory); M-S17 (correct abstention graded only on no-harmony passages until OQ-M4 is answered); M-S19 (c) (the split
by work, a stricter form of L2-S38's split by piece, no L2 wording changed); M-S16 (a) (a "silent" span agrees with a
no-harmony label). Chapter 3 may now be derived on it.

**Algorithm:** none of the analysis beyond the ruling of 17:24, which fills L2-S38's open point on what the combination
weights are fitted to without changing any ratified wording. No running measurement tool, gate, committed reference or
ruled convention changes now. The method currently decided is the one the standing file's section 3 states (the five
specification files at the blobs of commit `f1787735cb…`), with the ruling of 17:24.

*Provenance:* the ratification surface named above and the chapter at sha256 `41947960…` (before this ruling was written
into its banner), both written by the Cowork sitting that derived chapter 2; neither is yet in git.

## 2026-12-09, 21:55: the cadential six-four in grading (M-S26)

The question, put in plain text as question 1 of the ratification surface
`ratification_surfaces/cowork_measurement_design_chapter3_ratification_surface_2026_12_09.md`: A, the strict share
grades the label as written and the acceptable share also credits either of L2-S29's two readings (tonic in second
inversion, dominant in root position over the same bass) at a cadential six-four, its duration published as a class
(M-S26 as derived, a named widening of M-S15 (b)); B, graded as written in both shares; or C, every cadential six-four
converted to one theory before grading. Cowork recommended A.

**The user's words:** *"A"*

**What is ruled:** A. M-S26 of `cowork_derived_specification_measurement_design_2026_12_09.md` stands as derived. At a
cadential six-four as M-S26 (c) defines it (a DCML `V(64)`; a RomanText `Cad64`; or a RomanText `I64` whose next label in
the same key is a root-position dominant over the same bass), the strict share grades the label as written, and the
acceptable share also credits the analysis's chord if it is either of L2-S29's two readings. This widens chapter 2's
M-S15 (b) for this one named case. It answers, for grading, the point the ruling beside L2-S29 left to measurement
design, *"whether the grading accepts either rival"*. DP-N stays open.

**Algorithm:** it bears on the algorithm as the specification defines it, without changing any ratified wording of the
analysis: through M-S20 (a), what the combination weights are fitted towards at cadential six-fours. No weight is fitted
now; no running measurement tool, gate, committed reference or ruled convention changes. The method currently decided
is the one the standing file's section 3 states (the five specification files at the blobs of commit `f1787735cb…`).

*Provenance:* the ratification surface named above (a hand-written surface, at sha256 `4c917e61e4944760…`) and chapter 3
of the specification file at sha256 `3f6ed93a9637cdae…`, both written by the Cowork sitting that derived chapter 3;
neither is yet in git.

## 2026-12-09, 21:58: augmented sixths in the root share (M-S25 (c))

The question, put in plain text as question 2 of the ratification surface
`ratification_surfaces/cowork_measurement_design_chapter3_ratification_surface_2026_12_09.md`: A, a moment the ground
truth labels as an augmented sixth is left out of the root share's graded duration and its duration published as a
class, its quality, bass note and whole label graded as M-S24 defines them (M-S25 (c) as derived); or B, such moments
counted as root disagreements, their duration published as a class. Cowork recommended A.

**The user's words:** *"A"*

**What is ruled:** A. M-S25 (c) of `cowork_derived_specification_measurement_design_2026_12_09.md` stands as derived. The
root share is graded where both the annotation's standard and the theory of the chord name a root; ground-truth
augmented sixths are a published class outside it. An augmented sixth the analysis publishes where the ground truth
labels another chord stays a root disagreement (M-S16 (d)).

**Algorithm:** documentation only. It changes how the root share is reported; it does not change what the combination
weights are fitted to (the whole label, where the root is not a condition) or any ratified wording of the analysis. No
running measurement tool, gate, committed reference or ruled convention changes. The method currently decided is the
one the standing file's section 3 states.

*Provenance:* the ratification surface named above (a hand-written surface, at sha256 `4c917e61e4944760…`) and chapter 3
of the specification file, both written by the Cowork sitting that derived chapter 3; neither is yet in git.

## 2026-12-09, 21:59: ratification of chapter 3 of the measurement-design specification (chord root, Roman numeral, local key and its mode)

The question, put in plain text as question 3 of the ratification surface
`ratification_surfaces/cowork_measurement_design_chapter3_ratification_surface_2026_12_09.md`: A, ratify chapter 3 of
`cowork_derived_specification_measurement_design_2026_12_09.md` as corrected after its fresh-reader check, with the
rulings of 21:55 and 21:58; B, ratify with named statements held back; or C, do not ratify and re-derive. Cowork
recommended A.

**The user's words:** *"A"*

**What is ruled:** A. Chapter 3 is ratified: statements M-S23 to M-S30 as written, M-S26 as ruled at 21:55 and M-S25 (c)
as ruled at 21:58; the new open question OQ-M5; the ten new terms of §0; the eight comparison findings of §C3.4 and the
audit questions A9 to A11 of §C3.5, for the audit phase; and the check record of §C3.6. OQ-L2-7 and the finding 13
entry beside OQ-L2-1 of the L2 specification are answered for grading (M-S30). The nine readings the question named
stand with it, not corrected: M-S24 (a) 3 (the degree counted from the innermost key the chord is read in); M-S27 (c)
(convention 3 read as the analysis's local key graded against each of the annotation's two keys); M-S27 (d) (the
constant-key reference taken from the annotation's own most-used local key); M-S28 (d) (exact, one beat and one bar as
the three tolerances); M-S28 (f) (at a pivot the strict share grades against the new key, a named widening of M-S15
(a)); M-S29 (b) (crediting either reading where the annotation records both is not the amendment convention 10
forbids); M-S24 (a) (an augmented sixth's degree and inversion replaced by the interval from the tonic to its bass
note); M-S26 (a) (`Cad64` read as `I64`); M-S30 (a) (equal-valued edges merged on both sides, refining M-S13). Chapter 4
may now be designed on it.

**Algorithm:** none of the analysis beyond the ruling of 21:55, which decides, through M-S20 (a), what the combination
weights are fitted towards at cadential six-fours without changing any ratified wording. No running measurement tool,
gate, committed reference or ruled convention changes now. The method currently decided is the one the standing file's
section 3 states (the five specification files at the blobs of commit `f1787735cb…`), with the ruling of 21:55.

*Provenance:* the ratification surface named above (a hand-written surface, at sha256 `4c917e61e4944760…`) and chapter 3
of the specification file, both written by the Cowork sitting that derived chapter 3; neither is yet in git.
