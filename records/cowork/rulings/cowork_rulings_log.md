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

## 2026-12-09, 22:21: when the comparison with the external research resumes

The question, put in plain text after a decision surface delivered in chat (not as a landed file) by the Cowork sitting
that verified the landing commit `dbe32c3ab6…` at the git objects: when the sorted results of the external research
(`reading_pass/research_sorting.md`, 31 batches) are written into the specifications. The record gave that writing no
slot: the comparison procedure "A" of 2026-12-02 was carried out as far as it goes, the placement procedure sorted the
research in 31 batches (whether they cover every research file is in `reading_pass/research_ledger.md`'s coverage
section, not read when the question was put), and the sorting file says its destinations are "gathered for one later Claude Code run", with no time
set. A, now, before chapter 4: one gathered edit list from the sorting file's destinations (confirmations beside our
statements, alternatives as candidate parallel methods, candidate answers attached to their open questions), the "new
question" items put to the user one per turn, and one measurement list built from every row that names it, rows needing
chapter 5's facts marked as waiting for chapter 5; Claude Code applies the list in one run with the placement
procedure's step 4 checking script; then chapters 4, 5 and 6, chapter 6 taking the whole measurement list as its input.
B, chapters 4 to 6 first, then the writing. C, harmony and key rows now, the rest after chapter 6. Cowork recommended A.

**The user's words:** *"A"*

**What is ruled:** A, as stated above. Before anything rests on it, the first sitting of this work establishes whether
the placement procedure's step 7 (an independent spot-check of a sample of the sorting) has been done, and whether any
sorted row has already been written into a specification by an earlier edit-list run; neither was checked when the
question was put. Whether the per-row measurement list falls inside chapter 6 as the granularity ruling of 09:53 cut it
was not established; under this ruling chapter 6 takes the whole list.

**Algorithm:** none. This sets the order of work only. The work it schedules will raise algorithm questions (declaring a
research method a parallel method changes the algorithm as the specification defines it); each is put to the user
separately and labeled so. The method currently decided is the one the standing file's section 3 states, with chapters
1 to 3 of the measurement-design specification ratified.

*Provenance:* the surface delivered in chat at about 22:19 on 2026-12-09; the facts it rested on read at
`records/cowork/rulings/cowork_rulings_2026_12_02_research_comparison_procedure_sitting.md`,
`cowork_research_placement_procedure_2026_12_02.md` §2 to §3, the sorting file's banner and rows, and
`ratification_surfaces/cowork_measurement_design_granularity_surface_2026_12_09.md` §1 item 2.

## 2026-12-09, 22:42: every handover names the effort level as well as the model

No question was put; the user gave the instruction after the handover of the sitting that did the sorting's spot-check.

**The user's words:** *"rewrite handoff so we also everytime specify LLM effort"*

**What is ruled:** every handover, to a new Cowork session or to Claude Code (in the progress file's *Who does what*
and *Next*, and in every dispatch's opening), names the effort level the next session is to run at, beside the model:
one of low, medium, high, xhigh or max, with one line on why that level fits the task. It is chosen under the user's
rule of 2026-12-02 that each change of task character is optimized (max progress speed, min tokens spent without too
much sacrifice towards the prime objective). This widens item 23 of §1 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md`, which named only the model; it replaces no other rule.
The handover of 22:40 was rewritten under it.

**Algorithm:** none. This files and amends working-method documentation only.

*Provenance:* the user's instruction in the Cowork sitting that did the spot-check of
`reading_pass/research_sorting.md` (`reading_pass/research_sorting_spot_check_2026_12_09.md`); no surface.

## 2026-12-09, 22:47: how much of the research sorting is re-checked

The surface, a short-form one (a real choice that changes no algorithm), delivered in chat by the Cowork sitting started
on `records/cowork/progress.md` ("Next", item 1): after step 7's spot-check
(`reading_pass/research_sorting_spot_check_2026_12_09.md`), how many of the 441 placement rows of
`reading_pass/research_sorting.md` are re-checked against the research text. A, the six batches the spot-check sends
back (6, 7, 9, 13, 16 and 24; 154 rows), as step 7 says; B, every batch (441 rows), the six first; C, the six plus a
second even sample of two rows from each of the other sixteen, a failure sending its batch back; D, the six whole plus
every row classed "Our current method rules otherwise" or "Alternative path or building block" in the other sixteen
(154 + 113 = 267 rows). The surface stated, checked at the sorting file by script, that the spot-check's sample favored
those two classes (24 of the 33 drawn, against 157 of the 441 rows), with 5 failures in 24 there and 1 in 9 elsewhere,
so its 18% is not a rate for the whole file. Cowork recommended B. The user answered after the surface, before the
question was put in its own turn.

**The user's words:** *"B"*

**What is ruled:** B. Every batch of placement rows is re-checked against the research text, Batches 6, 7, 9, 13, 16
and 24 first, then the other sixteen; each corrected row's former wording is kept in the sorting file's corrections
section, capacity is judged out loud after each batch, and the judgment of each row goes to a fresh reader, as the
progress file's "Next" item 1 states. Batches 27 to 31 (Academia's routing) are not placement rows and are outside this
ruling; their check stays where the progress file places it.

**Algorithm:** none. This files and amends working-method documentation only. The method currently decided is the one
§3 of `records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the
measurement-design specification ratified.

*Provenance:* the surface delivered in chat at about 22:45 on 2026-12-09, resting on
`reading_pass/research_sorting_spot_check_2026_12_09.md` §2 to §5, `cowork_research_placement_procedure_2026_12_02.md`
§2 step 7, and the sorting file at SHA-256 `23d978e792cd142a…`, its rows counted by class and batch by a script written
and run in the container (not kept).

## 2026-12-10, 08:18: numbers past N-220 in the research ledger

The surface, a short-form one (a real choice that changes no algorithm), delivered in chat at 08:17 by the Cowork
sitting started 2026-12-10 08:16 on `records/cowork/progress.md` (the question it carried under "For the user, found
2026-12-10"). Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_05_file_26_point_sitting.md` reads that any
number past N-220 needs the user's ruling, and the header of `reading_pass/tools/gen_research_ledger.py` (line 39) says
the same; N-221 and N-222 were entered by the re-check of 2026-12-09 with no such ruling in this log, and two new points
of the re-check of Batch 24 parts 2 and 3 were held for it. A, N-221 and N-222 stand and the re-check gives each later
new point the next free number, each listed in the re-check record with its source line and the reason no earlier row
carries it; B, the user rules each number as it arises; C, new points are not numbered but held outside the ledger
until the edit list. Cowork recommended A.

**The user's words:** *"A"*

**What is ruled:** A. N-221 and N-222 stand. From this ruling on, a new item found by the re-check of the research
sorting (the ruling of 2026-12-09, 22:47) that no earlier row carries is entered as a `| New item |` row with the next
free number, N-223 first, numbers given by one writer only; the re-check record lists each with its research file and
line and the reason no earlier row carries it. The two points held by the re-check of Batch 24 parts 2 and 3 (Mearns
and others' comparison of theory-based against perception-based values; Davis's analyses of implied voices) are such
items. The header sentence of `reading_pass/tools/gen_research_ledger.py` on the N-numbering and the sorting file's
sentence on how a new item enters the ledger are amended to say so, their former wordings kept.

**Algorithm:** none. This files and amends documentation only: the identifiers of the research ledger. The method
currently decided is the one §3 of `records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1
to 3 of the measurement-design specification ratified.

*Provenance:* the surface delivered in chat at 08:17 on 2026-12-10, resting on the file-26 record's Ruling 1 (its
lines 28 to 36), the ledger script's header (its lines 34 to 44), the ledger's rows N-220 to N-222, and
`reading_pass/research_sorting_recheck_2026_12_09.md` (its "Found on the way, for the user" point of Batch 24 parts 2
and 3).

## 2026-12-10, 15:55: the form in which the research sorting's rows are written beside our statements

The surface, a short-form one (a real choice that changes no algorithm), delivered in chat at 15:53 by the Cowork
sitting started 2026-12-10 15:47 on `records/cowork/progress.md` ("Next", item 1): how a destination "beside" a statement
in `reading_pass/research_sorting.md` is written into the specifications under the ruling of 2026-12-09, 22:21, no
wording having been ruled (item 5 of §2 of `records/cowork/handoff/cowork_rules_and_plan_in_force.md`). A, a short
bullet under each named statement or open question, made only of the procedure's class names and the row identifiers,
the explanation once near the top of each file; B, the same lines gathered in one section at the end of each
specification file; C, a line that also says in words what the research says, taken from the row's reason; D, nothing in
the specification files, a generated index beside the ledger with one pointer sentence per specification. Cowork
recommended A.

**The user's words:** *"A"*

**What is ruled:** A, with the wordings the surface proposed:
- once per specification file, near its top: *"A bullet headed 'Research' under a statement names the rows of
  `reading_pass/research_sorting.md` that bear on it, by class (the ruling of 2026-12-09, 22:21). The classes are as
  sorted, some a reading; a row's claim about a paper is not yet traced unless the row says so. A candidate parallel
  method listed in `FRAMEWORK.md` §8.7 is not admitted; admitting one is a separate ruling that changes the
  algorithm."*
- under a statement or open question: *"- Research. Confirmation: N-79, N-89. Our current method rules otherwise,
  unmeasured: I-03. Alternative path or building block: P-AF. Candidate answer: N-95. Measurement input: NC-10."*
  (the identifiers are the surface's example), naming only the classes that apply; a row sorted in parts names its
  part, as "N-12 (b)";
- in `FRAMEWORK.md` §8.7, one paragraph opening with the same sentence and listing the candidate identifiers in two
  groups, parallel methods and building blocks;
- "New question" rows are not written until the user rules each; "Outside our layers" rows stay in the ledger only.

Stated on the surface as settled by the record, not put as a choice: a row written into §8.7 is listed as a candidate,
not admitted, because the ruling of 2026-12-09, 22:21 adopted "alternatives as candidate parallel methods" and said that
declaring one is put to the user separately as an algorithm question; the placement procedure's §3 wording "as a
declared parallel method" is overtaken by it for this writing.

**Algorithm:** none. This files and amends documentation only: the form of the research lines in the specifications.
The method currently decided is the one §3 of `records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with
chapters 1 to 3 of the measurement-design specification ratified; at present it is the only method specified.

*Provenance:* the surface delivered in chat at 15:53 on 2026-12-10, resting on `cowork_research_placement_procedure_2026_12_02.md`
§3 and §5, `FRAMEWORK.md` §8.7, the existing "Beside" bullets of the L2 specification (L2-S38's), and the sorting file at
SHA-256 `4f5a859d4cf40e25…`, its destinations counted by a script written and run in the container (not kept): 180 rows
naming §8.7, 367 rows whose destination says "beside".

## 2026-12-10, 16:47: whether the charter's "Spelling is given" and "Meter is given" bind every method (new question 1)

The surface, a short-form one, delivered in chat at about 16:44 by the Cowork sitting started 2026-12-10 16:23 on
`records/cowork/progress.md` ("Next", item 2): new question 1 of Batch 9's re-check in `reading_pass/research_sorting.md`.
Are the design points "Spelling is given, not inferred" and "Meter is given" (`FRAMEWORK.md` §5, the L0 block) product-wide
rules that exclude any parallel method inferring spelling or meter, or design statements of our current method, so that
such a method stays a candidate under `FRAMEWORK.md` §8.7, entering only through a redesign of the layers ruled under
condition (iii)? A, product-wide rules: the six rows (I-01 (a), I-02 (b), I-06 (b), BS-2 (b), BS-3 (b), T3 (a)) stay as
research lines beside §8.7, and the charter gets a sentence, its wording to be ruled. B, design statements of our method:
the six are listed in §8.7 as candidate parallel methods, the charter unchanged. Cowork recommended B. The question was
answered before it was put in a turn of its own.

**The user's words:** *"B is probably better when also considering that is is not uncommon for composers (especially when
using any notation software that of course does not know harmony -that is what we are trying to solve(!)) to misspell
notes (sharps? flats?). It might be less common that time signatures are erroneous in a score, but I can imagine cases
where the choice of time signature sometimes is a matter of "taste" or even something a medieval piece of music is forced
into."*

**What is ruled:** B. The two design points are design statements of our current method, not product-wide rules; a
parallel method that infers spelling or meter is a candidate under §8.7, entering only through a redesign of the layers by
the user's ruling (condition (iii)). The six rows are listed in §8.7's paragraph as candidate parallel methods, not
admitted. Not ruled, recorded: the user's reasons bear on the charter's wording under the two design points, which says
that for a notated score the question "does not arise"; a misspelled note or a time signature chosen by taste is a case
where it does. Whether that wording is amended is not decided here.

**Algorithm:** none. This files and amends documentation only: the status of two charter design points and the list in
which six research rows stand. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified: spelling read as written and never inferred (S-14), meter read from the time signature and bar
lines, a score without one marked "unmetered" (S-12).

*Provenance:* the surface delivered in chat at about 16:44 on 2026-12-10, resting on `FRAMEWORK.md` §8.7 (its first
paragraph and conditions (i) to (iii)) and the L0 block's three design points, read at the file; Batch 9's re-check in
the sorting file at SHA-256 `4f5a859d4cf40e25…`; and `reading_pass/research_edit_list_hand_decisions.tsv` at
`59b0724e06cb255a…`.

## 2026-12-10, 17:16: what condition (ii) of `FRAMEWORK.md` §8.7 lets a parallel method at L3 read (new question 2)

The surface, a short-form one, delivered in chat at about 16:55 by the Cowork sitting started 2026-12-10 16:23 on
`records/cowork/progress.md` ("Next", item 2): new question 2 of Batch 9's re-check in `reading_pass/research_sorting.md`.
Condition (ii) reads *"It reads only facts that some layer below its lowest layer publishes, and re-derives none."* L0
publishes "The notated record, whole" to L1 and to the voice-leading axis, but to L3 only the key-signature value, the
spellings of the notes L2's facts reference, and slurs and dynamics only if measured to help (`FRAMEWORK.md` §5's
contract table). A, any fact any lower layer publishes, so a method at L3 may read the whole notated record; B, only what
the contract rows into its layer list; C, left open until a candidate parallel method at L3 needs a fact outside the
contracts into L3, nothing written now, the question staying recorded at I-07's row. Stated on the surface: no row turns
on it today, I-07 needing facts no layer publishes (condition (iii)) under either reading. Cowork recommended C.

**The user's words:** *"C"*

**What is ruled:** C. Condition (ii)'s reach is left open, nothing is written into a specification, and the question is put
again when a candidate parallel method at L3 needs a fact outside the contract rows into L3. I-07's row in the sorting
file keeps the question as it stands.

**Algorithm:** none. Nothing is filed or amended. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified; its L3 reads only what the contract rows into L3 list.

*Provenance:* the surface delivered in chat at about 16:55 on 2026-12-10, resting on `FRAMEWORK.md` §8.7's condition (ii)
and §5's contract table (rows L0 → L1, L0 → L3, L1 → L3, L2 → L3, L0 → voice-leading axis), read at the file, and I-07's
row in the sorting file at SHA-256 `4f5a859d4cf40e25…`.

## 2026-12-10, 17:39: whether `FRAMEWORK.md` §2's C-2 binds every method (new question 3)

The surface, a short-form one, delivered in chat at about 17:35 by the Cowork sitting started 2026-12-10 17:18 on
`records/cowork/progress.md` ("Next", item 2), with a clarification at 17:38 on the user's question whether key
signature and tonality are kept apart: new question 3 of Batch 13's re-check in `reading_pass/research_sorting.md`. Is
C-2 (*"The signature is a weak prior on the tonality at the start and at a notated signature change, and nothing
else"*) a product-wide rule that excludes a parallel method using the key signature as more than a weak prior (N-8
(b): the signature as a bounding envelope for the home key in Classical and Romantic scores, the prior conditioned on
period), or a design statement of our current method? A, product-wide: N-8 (b) off the candidate list, C-2 to get a
sentence, its wording to be ruled. B, our current method only: N-8 (b) stays a candidate parallel method under §8.7,
listed and not admitted, nothing else changed. Cowork recommended B. The question was put alone at 17:39.

**The user's words:** *"B"*

**What is ruled:** B. C-2 is a design statement of our current method, not a product-wide rule. N-8 (b) stands in
`FRAMEWORK.md` §8.7's paragraph as a candidate parallel method, not admitted; admitting it is a separate ruling that
changes the algorithm. C-2's wording is unchanged. Stated in the clarification, not ruled: the key signature is the
notated fact, the tonality (key and mode) is inferred from the music, and C-2 keeps the one from deciding the other.

**Algorithm:** none. This files documentation only: the status of C-2 and the list in which one research row stands.
The method currently decided is the one §3 of `records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with
chapters 1 to 3 of the measurement-design specification ratified: the written signature is one term of the candidate
score, a weak prior acting at the start and at each notated signature change, never constraining the tonalities, with
weight on the tonalities one accidental either side of the signature, and no tonality or mode tag of the file read
(L2-S17).

*Provenance:* the surface delivered in chat at about 17:35 on 2026-12-10, resting on `FRAMEWORK.md` §2 (C-1, C-2) and
§8.7's first paragraph, L2-S17 of `cowork_derived_specification_l2_2026_10_10.md`, read at the files; N-8's row and
Batch 13's re-check in the sorting file at SHA-256 `4f5a859d4cf40e25…`; and
`reading_pass/research_edit_list_hand_decisions.tsv` at `7f6a4991b2c40610…`.

## 2026-12-10, 17:50: how readings of several methods are grouped for the user (new question 4)

The surface, a short-form one, delivered in chat at about 17:45 by the Cowork sitting started 2026-12-10 17:18 on
`records/cowork/progress.md` ("Next", item 2): new question 4 of Batch 13's re-check in `reading_pass/research_sorting.md`
(N-24 (b)). Our text does not say how the readings of several methods are grouped for the user, whether by the musical
claims they make, and what follows from each relation between two readings; `FRAMEWORK.md` §8.7 and C-9 settle only the
method label, the evidence the methods share and the lossy translation used in grading. A, write it now as an open
question under §8.7, with a wording proposed on the surface; B, leave it open until a second method is admitted,
nothing written, N-24 (b) keeping the question in the sorting file and the research line under §8.7 pointing to N-24.
Cowork recommended B. The question was answered before it was put in a turn of its own.

**The user's words:** *"B'"* (the apostrophe as typed).

**What is ruled:** B. Nothing is written into a specification; the question is raised again when a parallel method is
admitted, which is itself a separate ruling. N-24 (b)'s row keeps the question as it stands.

**Algorithm:** none. Nothing is filed or amended. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified; it is the only method specified, each published reading carrying its method's name (§8.7),
the cutting of a name back for comparison belonging only to grading (C-9).

*Provenance:* the surface delivered in chat at about 17:45 on 2026-12-10, resting on `FRAMEWORK.md` §8.7 and C-9, read
at the file, N-24's row and Batch 13's re-check in the sorting file at SHA-256 `4f5a859d4cf40e25…`, and
`reading_pass/research_edit_list_2026_12_10.md` at `ed472fd73225dc4e…`.

## 2026-12-10, 17:58: how an event sounding in two spans is counted (N-42, filed as an open question)

The surface, a short-form one, delivered in chat at about 17:52 by the Cowork sitting started 2026-12-10 17:18 on
`records/cowork/progress.md` ("Next", item 2), the question put alone at 17:55: N-42 of `reading_pass/research_sorting.md`,
class New question. L2-S9 gives an event sounding across a span boundary one assignment in each span; L2-S32's content
term counts each span's events in duration-weighted and metric-weighted forms; the L2 specification does not say whether
such an event's attack counts in both spans, nor how its duration is shared. A, file it as OQ-L2-19 in the L2
specification's §4 with the wording proposed; B, nothing in the specification, two counting conventions to the
measurement list. Cowork recommended A.

**The user's words:** *"A. and when we get to "solve" this we should remember that a note struck has different sustain
depending on instrument. Tempo must also be considered to estimate where in a score a piano note in comparison to other
sounding notes probably is actually not head anymore. An organ or violin sounds indefinetely."*

**What is ruled:** A, with the wording proposed, written after the last open question of the L2 specification's §4
(after OQ-L2-18):

> - **OQ-L2-19 (L2-S9, S32) — an event sounding in two spans.** L2-S9 gives an event that sounds across a span
>   boundary one assignment in each span, and L2-S32's content term counts each span's events in duration-weighted and
>   metric-weighted forms. Neither says whether such an event's attack counts in both spans or only in the span where
>   it is struck, nor how its duration is shared between them. One published answer counts the attack once and
>   apportions the duration (research row N-42). Its melodic links are read once, by the elaboration evidence (L2-S24),
>   not by this term.

Recorded, not ruled, for when the question is answered: the user's point that a struck note's sustain depends on the
instrument (a piano note decays, so with the tempo it may no longer be heard against other sounding notes, while an organ
or a violin note sounds as long as it is held). Whether a sentence carrying it is added to OQ-L2-19 is not decided here.

**Algorithm:** none. This files documentation only: one open question. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified: an event sounding across a span boundary receives one assignment in each span (L2-S9), the
content term counts purity and coverage in duration-weighted and metric-weighted forms (L2-S32), and whether the attack
counts in both spans is not decided.

*Provenance:* the surface delivered in chat at about 17:52 on 2026-12-10, resting on L2-S9, L2-S24, L2-S32 and §4
(OQ-L2-17 and OQ-L2-18) of `cowork_derived_specification_l2_2026_10_10.md`, read at the file, and N-42's row in the
sorting file at SHA-256 `4f5a859d4cf40e25…`.

## 2026-12-10, 17:59: a sentence on instrument sustain added to OQ-L2-19

The question, put alone in chat at about 17:59 by the Cowork sitting started 2026-12-10 17:18, following the entry of
17:58 (which it adds to, without correcting it): should a sentence carrying the user's point on sustain be added at the
end of OQ-L2-19?

**The user's words:** *"yes."*

**What is ruled:** the sentence below is added at the end of OQ-L2-19, after *"not by this term."*:

> Any answer must allow for the instrument: a struck note, such as a piano's, decays, so, depending on the tempo, it
> may no longer be heard against the other sounding notes, while an organ or a violin note sounds for as long as it is
> held.

**Algorithm:** none. This files documentation only: one sentence in an open question. The method currently decided is
as the entry of 17:58 states it.

*Provenance:* the question put in chat at about 17:59 on 2026-12-10, resting on the user's words recorded in the entry of
17:58.

## 2026-12-10, 18:01: whether the content term grows with the number of notes (N-244, filed as an open question)

The surface, a short-form one, delivered in chat at about 18:00 by the Cowork sitting started 2026-12-10 17:18 on
`records/cowork/progress.md` ("Next", item 2): N-244 of `reading_pass/research_sorting.md`, class New question. L2-S32
does not say whether its purity and coverage counts are sums over the span's events or proportions of them; as sums the
term grows with the number of sounding events. A, file it as OQ-L2-20 in the L2 specification's §4, after OQ-L2-19, with
the wording proposed; B, nothing in the specification, sums against proportions to the measurement list. Cowork
recommended A. The question was answered before it was put in a turn of its own.

**The user's words:** *"A  Might be a good candidate to give to Academia to try and answer"*

**What is ruled:** A, with the wording proposed, written after OQ-L2-19 in the L2 specification's §4:

> - **OQ-L2-20 (L2-S32) — the content term's size in dense textures.** L2-S32 counts purity and coverage in
>   duration-weighted and metric-weighted forms, but does not say whether those counts are sums over the span's events
>   or proportions of them. If they are sums, the term grows with the number of sounding events, and in a dense texture
>   it can outweigh the other terms of the candidate score. Whether, and how, the term is normalised for the number of
>   events is not stated (research row N-244). The whole-reading normalisation of L2-S35 is a different matter: it makes
>   the masses of all readings sum to one, and does not set one term's weight against another's.

Recorded, not ruled: the user's suggestion that the question might be given to Academia to try to answer. No
question to Academia is written or sent by this entry.

**Algorithm:** none. This files documentation only: one open question. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified: the content term counts purity and coverage in duration-weighted and metric-weighted forms
(L2-S32), the masses of all whole readings of the working span sum to one (L2-S35), and whether the content term is a
sum or a proportion is not decided.

*Provenance:* the surface delivered in chat at about 18:00 on 2026-12-10, resting on L2-S32, L2-S35 and §4 of
`cowork_derived_specification_l2_2026_10_10.md`, read at the file (with a search for "normalis", "normaliz",
"proportion" and "density"), and N-244's row in the sorting file at SHA-256 `4f5a859d4cf40e25…`.

## 2026-12-10, 18:03: repeated attacks of one pitch (N-264, filed as an open question)

The surface, a short-form one, delivered in chat at about 18:02 by the Cowork sitting started 2026-12-10 17:18 on
`records/cowork/progress.md` ("Next", item 2): N-264 of `reading_pass/research_sorting.md`, class New question, with
N-194. L2-S24 reads an event's following note as the next onset in the same voice, so a repeated pitch is followed by
itself at a unison; whether repeated attacks are grouped as one note when the elaboration relations are tested is not
stated. A, file it as OQ-L2-21 in the L2 specification's §4, after OQ-L2-20, with the wording proposed; B, nothing in
the specification, N-194 on the measurement list covering only one written part carrying two lines. Cowork
recommended A. The question was answered before it was put in a turn of its own.

**The user's words:** *"A"*

**What is ruled:** A, with the wording proposed, written after OQ-L2-20 in the L2 specification's §4:

> - **OQ-L2-21 (L2-S24) — repeated attacks of one pitch.** L2-S24 reads an event's following note as the relation
>   published at the next onset in the same voice, so a pitch struck again in the same voice has the repeated attack as
>   its following note, at a unison. Whether repeated attacks of one pitch in a voice are grouped as one note when the
>   elaboration relations are tested is not stated (research rows N-264 and N-194). Grouping them could let a relation
>   be seen that the repetition now hides; taking one attack as the note could hide that the others were struck, and an
>   anticipation is itself a pitch struck again.

**Algorithm:** none. This files documentation only: one open question. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified: each attack is its own event, an event's following note is the next onset in the same voice
(L2-S24), and nothing groups repeated attacks.

*Provenance:* the surface delivered in chat at about 18:02 on 2026-12-10, resting on L2-S24 of
`cowork_derived_specification_l2_2026_10_10.md` (its lines 1040 to 1046), read at the file, and the rows N-264 and N-194
in the sorting file at SHA-256 `4f5a859d4cf40e25…`, whose record of the search for repeated attacks was relayed, not
repeated.

## 2026-12-10, 18:05: a cadence's place in the larger form (N-267 (b), filed as an open question)

The surface, a short-form one, delivered in chat at about 18:04 by the Cowork sitting started 2026-12-10 17:18 on
`records/cowork/progress.md` ("Next", item 2): N-267 (b) of `reading_pass/research_sorting.md`, class New question, with
N-252. L3-S16 publishes a cadence in its arrival span's tonality with that tonality's relation to the phrase's first
span and to the last span before the phrase; no statement relates it to the tonality of a containing section or of the
piece, and the method publishes no global key of its own (M-S27 (c)). A, file it as OQ-L3-16 in the L3 specification's
§4, after OQ-L3-15, with the wording proposed; B, nothing in the specification. Cowork recommended A. The question was
answered before it was put in a turn of its own.

**The user's words:** *"A"*

**What is ruled:** A, with the wording proposed, written after OQ-L3-15 in the L3 specification's §4:

> - **OQ-L3-16 (L3-S16, L3-S24) — a cadence's place in the larger form.** L3-S16 publishes a cadence in its arrival
>   span's tonality, with that tonality's relation to the tonality of the phrase's first span and of the last span
>   before the phrase. No statement relates it to the tonality of a section that contains it, or of the piece, and the
>   method publishes no global key of its own (M-S27 (c)). Whether a cadence also carries that relation, so that local
>   closure (an authentic cadence in the dominant) and its role in the form (a departure from the home key still to be
>   answered) are stated as two claims, each with the span and key it concerns, is not stated (research row N-267 (b),
>   with N-252).

**Algorithm:** none. This files documentation only: one open question. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified: a cadence is published in its arrival span's tonality with the two relations of L3-S16 (3a) and
(3b); L3 publishes key areas and sections; no global key is published.

*Provenance:* the surface delivered in chat at about 18:04 on 2026-12-10, resting on L3-S16, L3-S24, the key-areas
entries (K1, K2) and §4 (OQ-L3-15 the last) of `cowork_derived_specification_l3_2026_11_08.md`, M-S27 (c) of
`cowork_derived_specification_measurement_design_2026_12_09.md`, read at the files, and N-267's row in the sorting file
at SHA-256 `4f5a859d4cf40e25…`.

## 2026-12-10, 18:08: how retained readings relate to each other (N-90, nothing written)

The surface, a short-form one, delivered in chat at about 18:07 by the Cowork sitting started 2026-12-10 17:18 on
`records/cowork/progress.md` ("Next", item 2): N-90 of `reading_pass/research_sorting.md`, class New question. L2-S41
publishes each rival with its extent, spans, fields and whole-reading mass, and the best whole readings ranked; no
statement says whether L2 also describes how two retained readings relate (for example by their tonal distance over
time) or leaves that to a consumer. A, file it as OQ-L2-22 with the wording proposed; B, nothing written, every fact
such a description needs being already published. Cowork recommended B. The question was answered before it was put in
a turn of its own.

**The user's words:** *"B Are you saying this belongs to the presentation layer, or is there still an interpretation to
do first?"* (the question answered in chat, not ruled).

**What is ruled:** B. Nothing is written into a specification; N-90's row keeps the suggestion.

**Algorithm:** none. Nothing is filed or amended. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified: L2 publishes rivals as whole objects with extent, spans, fields and mass, and the best whole
readings ranked (L2-S41); tonal distance enters only as a cost inside the score (L2-S34 (i)).

*Provenance:* the surface delivered in chat at about 18:07 on 2026-12-10, resting on L2-S34 and L2-S41 of
`cowork_derived_specification_l2_2026_10_10.md`, read at the file, and N-90's row in the sorting file at SHA-256
`4f5a859d4cf40e25…`.

## 2026-12-10, 18:11: one analytical convention through a whole reading (N-96 (b), filed as an open question)

The surface, a short-form one, delivered in chat at about 18:10 by the Cowork sitting started 2026-12-10 17:18 on
`records/cowork/progress.md` ("Next", item 2): N-96 (b) of `reading_pass/research_sorting.md`, class New question.
L2-S29 carries the cadential six-four under two readings as rivals, publishing at each occurrence the one the evidence
favours, no theory principal (DP-N open); nothing says whether one whole reading may mix the two theories. A, file it as
OQ-L2-22 in the L2 specification's §4, after OQ-L2-21, with the wording proposed; B, nothing written. Cowork recommended
A. The question was answered before it was put in a turn of its own.

**The user's words:** *"A"*

**What is ruled:** A, with the wording proposed, written after OQ-L2-21 in the L2 specification's §4:

> - **OQ-L2-22 (L2-S29, L2-S1, L2-S41) — one convention through a whole reading.** L2-S29 carries the cadential six-four
>   under two readings, a tonic chord in second inversion (`I6/4`) and a dominant with the sixth and fourth as
>   elaborations (`V(64)`), the decision publishing at each occurrence the one the evidence favours, with no theory
>   principal (DP-N). Nothing says whether one whole reading may use one theory at one cadence and the other at the
>   next, or whether a whole reading's successive choices follow one analytical convention, nor how such a convention
>   would be carried beyond L2-S41's consecutive spans (research row N-96 (b)).

**Algorithm:** none. This files documentation only: one open question. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified: at each cadential six-four both readings are carried as rivals and the one the evidence favours
is published (L2-S29; DP-N open); grading accepts either (M-S26); nothing ties the choices at different cadences
together.

*Provenance:* the surface delivered in chat at about 18:10 on 2026-12-10, resting on L2-S29 and its ruled entry
(`cowork_rulings_2026_10_05_l2_cadential_six_four_sitting.md`, Ruling 1, as quoted in the L2 specification), L2-S41 of
`cowork_derived_specification_l2_2026_10_10.md`, read at the file, this log's entry of 2026-12-09, 21:55 (M-S26), and
N-96's row in the sorting file at SHA-256 `4f5a859d4cf40e25…`.

## 2026-12-10, 18:13: melodic motion as evidence for a mode (N-112, its second part filed as an open question)

The surface, a short-form one, delivered in chat at about 18:12 by the Cowork sitting started 2026-12-10 17:18 on
`records/cowork/progress.md` ("Next", item 2): N-112 of `reading_pass/research_sorting.md`, class New question, which asks
whether rāga music is inside the product's repertoire and which of its features (melodic motion beside a pitch hierarchy)
transfer to the evidence for an admitted mode. A, file only the second part as OQ-L2-23 in the L2 specification's §4,
after OQ-L2-22, with the wording proposed, the repertoire question not written; B, file both parts; C, nothing written.
Cowork recommended A. The question was answered before it was put in a turn of its own.

**The user's words:** *"A"*

**What is ruled:** A, with the wording proposed, written after OQ-L2-22 in the L2 specification's §4:

> - **OQ-L2-23 (L2-S6, the modal increment) — melodic motion as evidence for a mode.** The modal increment beside L2-S6
>   admits a mode once a theory-built pitch profile and chord-expectation table for it is read on our side, so a mode is
>   recognised by its pitch collection and the chords it expects. Whether the way a mode's melodies move, beside the
>   hierarchy of its pitches, is also evidence for it, as one published study of North Indian rāgas treats it, is not
>   stated (research row N-112, with N-111, N-104 and N-216).

Not written, not ruled: whether rāga music is inside the product's repertoire, a question of the product's scope.

**Algorithm:** none. This files documentation only: one open question. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified: two modes, major and composite minor; other modes only through the named increment, each needing
a theory-built pitch profile and chord-expectation table read on our side (L2-S6); nothing names melodic motion as modal
evidence.

*Provenance:* the surface delivered in chat at about 18:12 on 2026-12-10, resting on L2-S6 and its entries (lines 331 to
388) of `cowork_derived_specification_l2_2026_10_10.md`, read at the file, and N-112's row in the sorting file at SHA-256
`4f5a859d4cf40e25…`; Jairazbhoy 1971 not read, the row resting on its research file.

## 2026-12-10, 18:20: whether the figure enters the progression term (N-290, filed as an open question)

The surface, a short-form one, delivered in chat at about 18:19 by the Cowork sitting started 2026-12-10 18:15 on
`records/cowork/progress.md` ("Next", item 2): N-290 of `reading_pass/research_sorting.md`, class New question. L2-S34
(iii) puts the progression term on the pair of adjacent chords read as degrees in their tonalities; L2-S31 lets a pair
term read both spans' fields; no statement says whether the figure enters the pair the progression term counts. A, file
it as OQ-L2-24 in the L2 specification's §4, after OQ-L2-23, with the wording proposed; B, nothing written, N-290's row
keeps it; C, decide now that the figure enters the term (an algorithm change). Cowork recommended A. The question was
answered before it was put in a turn of its own.

**The user's words:** *"A"*

**What is ruled:** A, with the wording proposed, written after OQ-L2-23 in the L2 specification's §4:

> - **OQ-L2-24 (L2-S34 (iii), L2-S28, L2-S31) — the figure in the progression term.** L2-S34 (iii) puts a
>   progression term on the pair of adjacent chords read as degrees in their tonalities, and its falsifier names root
>   intervals and a continuing root, not the figure. L2-S31 lets a pair term read both spans' fields, so the figure
>   (which chord member the reading takes as the bass, L2-S28) may enter the pair, but no statement says whether it
>   does. If it does not, two readings that differ only in figure, such as V to I against V to I6, receive the same
>   value from this term. Whether the progression term reads the figure is not stated (research row N-290).

**Algorithm:** none. This files documentation only: one open question. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified: the progression term reads the pair of adjacent chords as degrees in their tonalities,
including the cadential progressions, its weights fitted; it may not read root intervals without the tonality nor
reward a continuing root (L2-S34 (iii) and its falsifier); whether it reads the figure is not decided.

*Provenance:* the surface delivered in chat at about 18:19 on 2026-12-10, resting on the table of terms (line 54),
L2-S28 (line 1197), L2-S31 (lines 1313 and 1314) and L2-S34 (lines 1430 to 1462) of
`cowork_derived_specification_l2_2026_10_10.md`, read at the file, and N-290's row in the sorting file at SHA-256
`4f5a859d4cf40e25…`; Ponsford, Wiggins and Mellish 1999 not read, the row resting on its research file's line 7.

## 2026-12-10, 18:27: which of Batches 8, 17, 20 and 26 are re-checked (finding (g) of `records/cowork/progress.md`)

The surface, a short-form one, delivered in chat at about 18:23 by the Cowork sitting started 2026-12-10 18:15 on
`records/cowork/progress.md` ("Next", item 2). Batches 8, 17, 20 and 26 of `reading_pass/research_sorting.md` hold file
rows only (48, 12, 1 and 38, counted by script), so the ruling of 2026-12-09, 22:47 does not reach them; in waves 6 and 7
the re-check found missed offers in file rows that said "nothing new" (Batch 19's fifth part, file 27, from which N-267
came; Batch 21's fourth part, files 11 and 13, from which N-277 came). Batch 8 is an inventory of papers' own texts,
Batch 17 of run logs ("a record; no offer"), Batch 20 one second-pass extract, Batch 26 research extracts marked "nothing
new" or "none" with reasons; Batch 26's second part, finding 3 (file 8, a stream-separation method) rests on Batch 21's
fourth part's finding 1 and Batch 25's sixth part's finding 3, both since corrected to place such methods at N-277. A,
re-check Batches 26 and 20 in the way of the waves, Batch 8 left to finding (b), Batch 17 as it is; B, re-check all four;
C, no re-check, only Batch 26's second part, finding 3, corrected against its precedents. Cowork recommended A. Asked
how much more B is than A, Cowork gave the research files' sizes, measured by script: A 39 files, about 54 KB; B 99
files, about 2,624 KB, Batch 8 alone 2,551 KB of whole papers' texts, Batch 17 19 KB.

**The user's words:** *"How much work is B over A?"*, then *"A"*

**What is ruled:** A. Batches 26 and 20 of the sorting file are re-checked by fresh readers in the way of the re-check
waves (record `reading_pass/research_sorting_recheck_2026_12_09.md`); Batch 8 is left to finding (b), whether a paper is
a source and not a proposal; Batch 17 is not re-checked.

**Algorithm:** none. The re-check corrects rows of the research sorting; whatever it finds comes to the user as
questions in the usual way. The method currently decided is unchanged: §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md`, with chapters 1 to 3 of the measurement-design specification
ratified.

*Provenance:* the surface delivered in chat at about 18:23 on 2026-12-10, resting on the sorting file at SHA-256
`4f5a859d4cf40e25…` (Batches 8, 17, 20 and 26 and their rows, counted and their files measured by script; Batch 26's
second part, finding 3, read at the file) and the re-check record's wave 7 notes (lines 4425 to 4436), read at the file.

## 2026-12-10, 18:31: how the §8.7 paragraph of candidates opens (the edit list's point 1)

The surface, a short-form one, delivered in chat at about 18:30 by the Cowork sitting started 2026-12-10 18:15 on
`records/cowork/progress.md` ("Next", item 2): point 1 of "Points the ruling does not settle, for the user" in
`reading_pass/research_edit_list_2026_12_10.md`. The ruling of 15:55 placed in `FRAMEWORK.md` §8.7 "one paragraph opening
with the same sentence"; the explanation that ruling gave has three sentences, and the edit list took the third, marked
as a reading. A, the third sentence only, as built; B, the second and third; C, all three. Cowork recommended A.

**The user's words:** *"A"*

**What is ruled:** A. The §8.7 paragraph of candidates opens with *"A candidate parallel method listed in `FRAMEWORK.md`
§8.7 is not admitted; admitting one is a separate ruling that changes the algorithm."*, then lists the candidate
identifiers in two groups, parallel methods and building blocks. The edit list's reading stands as ruled; its marker
"[reading … open to the user's correction]" is overtaken, to be brought up to date when the edit list is next
regenerated ("Next" item 3).

**Algorithm:** none. This settles the wording of one documentation paragraph. The method currently decided is the one
§3 of `records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified; no candidate in §8.7 is admitted.

*Provenance:* the surface delivered in chat at about 18:30 on 2026-12-10, resting on the ruling of 15:55 in this log and
the edit list (SHA-256 `ed472fd73225dc4e…`), its lines 28 to 32, 178 to 184 and 878 to 881, read at the file.

## 2026-12-10, 18:32: research lines whose place is a table row (the edit list's point 2)

The surface, a short-form one, delivered in chat at about 18:31 by the Cowork sitting started 2026-12-10 18:15 on
`records/cowork/progress.md` ("Next", item 2): point 2 of "Points the ruling does not settle, for the user" in
`reading_pass/research_edit_list_2026_12_10.md`. Three places named by the sorting are rows of tables: `FRAMEWORK.md` §5's
contract rows L0 → L3 and L0 → voice-leading axis (one line, I-07) and the L2 specification's §0 term Reading (N-49 (a));
a bullet cannot stand inside a table, so the edit list writes each line after its table, not naming the row. A, as
built; B, the line after the table names its row; C, the text inside the row's last cell. Cowork recommended B.

**The user's words:** *"B"*

**What is ruled:** B, with the wordings proposed. Where the place is a table row, the line follows the table and names
its row after "Research":
- after `FRAMEWORK.md` §5's table: *"- Research, for the rows L0 → L3 and L0 → voice-leading axis. Our current method
  rules otherwise, unmeasured: I-07."*
- after the L2 specification's table of terms: *"- Research, for the term Reading. Confirmation: N-49 (a)."*
The edit list's generator is changed to write these when it is next regenerated ("Next" item 3).

**Algorithm:** none. This settles where and how three documentation lines are written. The method currently decided is
the one §3 of `records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the
measurement-design specification ratified.

*Provenance:* the surface delivered in chat at about 18:31 on 2026-12-10, resting on the ruling of 15:55 in this log and
the edit list (SHA-256 `ed472fd73225dc4e…`), its lines 76 to 82, 256 to 262 and 881, read at the file.

## 2026-12-10, 18:34: what "the harmonic rhythm" marks in the measurement list (its first general reading)

The surface, a short-form one, delivered in chat at about 18:33 by the Cowork sitting started 2026-12-10 18:15 on
`records/cowork/progress.md` ("Next", item 2): the first of the three general readings in the header of
`reading_pass/research_measurement_list_2026_12_10.md`, "chord boundaries and chord durations are the harmonic rhythm",
on which 20 rows were marked as waiting for chapter 5. M-S13 of chapter 2 of the measurement-design specification,
ratified, already grades where the analysis places its harmonic boundaries (over- and under-segmentation, with its
paragraph on different harmonic rhythms). Sorted by the reasons the hand-decision file gives [reading], 14 rows are about
boundary placement (BS-1 (a), BS-1 (c), N-68, N-82, N-109, N-136, N-139, N-149, N-168, N-177, N-192, N-205, N-235, N-245)
and 6 about a chord's own length (T6 (b), L2-19, L2-19a/b, P-H0, N-130, N-132). A, keep the reading; B, narrow it, the 14
boundary rows losing the harmonic-rhythm mark, the 6 keeping it; C, drop all 20 marks. Cowork recommended B.

**The user's words:** *"B"*

**What is ruled:** B. In the measurement list, "the harmonic rhythm" is a chord's own length as a fact in itself; a row
that measures where chord boundaries fall is not marked for it, M-S13 grading boundary placement. Done in this sitting:
the 13 rows marked for the harmonic rhythm alone are removed from `reading_pass/research_measurement_list_chapter5.tsv`;
N-136 keeps its bass-note mark; the generator's header sentence states the narrowed reading; the list was regenerated
(row parts 387, waiting for chapter 5 now 71, harmonic rhythm 6), and a script comparing the former and new lists found
exactly those 14 rows changed, in their chapter 5 column only. The sorting of the 14 rests on the stated reasons, not on
the rows reread, and stands as a reading open to the user's correction.

**Algorithm:** none. This changes marks in a documentation list that chapter 6 takes as its input; no metric or ground
truth is chosen and no specification text changes. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified; boundary placement is graded by M-S13.

*Provenance:* the surface delivered in chat at about 18:33 on 2026-12-10, resting on C2.1, M-S13 (lines 636 to 660) and
C3.1 of `cowork_derived_specification_measurement_design_2026_12_09.md`, read at the file, and the hand-decision file at
SHA-256 `b4bbfd0000a67c38…`, read at the file. After the change: the list `09e1808526920ead…`, the hand decisions
`1d8f860091cbd271…`, the generator `411defc68d2bd591…`.

## 2026-12-10, 18:36: which of Batches 27 to 31 (Academia's routing) are checked

The surface, a short-form one, delivered in chat at about 18:35 by the Cowork sitting started 2026-12-10 18:15 on
`records/cowork/progress.md` ("Next", item 2): "the check of Batches 27 to 31's routing", left not done by
`reading_pass/research_sorting_spot_check_2026_12_09.md` (its line 126) and outside the ruling of 2026-12-09, 22:47.
Batches 29 to 31 route Academia's answers for chapters 1 to 3, whose derivations cite the claim tables directly (M-S13,
for example, cites MD2-Q1-C25 to C43, read at the measurement-design specification); Batches 27 and 28 route the eight
evidence reports and task 2 to statements no chapter has yet worked through. A, check Batches 27 and 28 by a fresh
reader (each routing row, the report's answer in brief, the statements it names: is a routing wrong or a statement
missing); B, check all five; C, no check. Cowork recommended A.

**The user's words:** *"A"*

**What is ruled:** A. The routing rows of Batches 27 and 28 of `reading_pass/research_sorting.md` are checked by a fresh
reader as described; Batches 29 to 31 are not. Correction to the surface's figures: the surface said "about nineteen
rows" for A and "about thirty" for B without a count; counted by script after the ruling, A is 18 routing rows (Batch 27:
8 report rows and 5 rows of other pieces; Batch 28: 5) and B would have been 31.

**Algorithm:** none. A check would correct routing rows of the sorting file only. The method currently decided is the
one §3 of `records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the
measurement-design specification ratified.

*Provenance:* the surface delivered in chat at about 18:35 on 2026-12-10, resting on the spot-check record's lines 29 to
32 and 126, Batches 27 to 31 of the sorting file at SHA-256 `4f5a859d4cf40e25…` (their tables counted by script), and
M-S13 of `cowork_derived_specification_measurement_design_2026_12_09.md`, read at the files.

## 2026-12-10, 18:46: whether a paper's own text offers (finding (b))

The surface delivered in chat at about 18:45 by the Cowork sitting started 2026-12-10 18:38 on
`records/cowork/progress.md` ("Next", item 2, finding (b)), the choice question put in the next turn. The reading of
`reading_pass/research_sorting.md` Batch 8, part 1, "What follows for the procedure", item 1 ("A paper's text is a
source, not a proposal."), marked open to the user's correction and relied on by Batch 15's sorting and by the ruling
of 18:27 (Batch 8 left to this finding). A, the reading stands: only the research's own writing (its registries,
specifications, audit reports and extracts) offers an entry; a paper's text is a source for checking the research's
claims (step 6 of the placement procedure, ruling 26), and Batch 8 needs no re-check. B, a paper's own text can offer:
Batch 8's 48 files (41 papers) read for offers by fresh readers before item 3's run. Cowork recommended A.

**The user's words:** *"A"*

**What is ruled:** A. A paper's text is a source, not a proposal: it carries no entry and no class. Batch 8 is not
re-checked. The research inventory's rows for papers are read the same way (the placement procedure's §6).

**Algorithm:** none. The ruling decides which files the sorting treats as offering; no statement of the algorithm
changes. The method currently decided is the one §3 of `records/cowork/handoff/cowork_rules_and_plan_in_force.md`
states, with chapters 1 to 3 of the measurement-design specification ratified.

*Provenance:* the surface delivered in chat at about 18:45 on 2026-12-10, resting on the sorting file's lines 845 to 856
and 1682 to 1685, the placement procedure's line 139, and `reading_pass/extracts/pauwels-2016-prior-knowledge.md` and
`mauch_2010_extract.txt` in `C:\s\ms-antigravity`, read at the files.

## 2026-12-10, 20:29: the training repertoire named with a published reading (N-298 (a), filed as an open question)

The surface delivered in chat before 20:29 by the Cowork sitting started 2026-12-10 19:48 on
`records/cowork/progress.md` ("Who does what", item 1), the choice question to follow in a later turn; the user answered
before it was put. N-298 (a) of `reading_pass/research_sorting.md`, class New question: whether a published reading
names, in terms a reader recognises, the repertoire its tables and weights were fitted on. L2-S38 fits every weight from
annotated, freely licensed music and shows the fit pool in the fit record; L2-S45 publishes the provenance of D-275,
which `cowork_notation_output_contract.md` §2 defines as the embedded table set's source-artifact hashes, the selected
weight-vector identity and the decoder's version; `FRAMEWORK.md` §8.7 names the method on each published reading; no
statement settles the repertoire's name. A, file it as OQ-L2-25 in the L2 specification's §4, after OQ-L2-24, with the
wording proposed; B, nothing written, N-298's row keeps it; C, add the repertoire's name to L2-S45's published list now
(a change to what the specified method publishes). Cowork recommended A. N-298 (b) was not asked (its class, Our
current method rules otherwise, stands, in both lists).

**The user's words:** *"A"*

**What is ruled:** A, with the wording proposed, written after OQ-L2-24 in the L2 specification's §4:

> - **OQ-L2-25 (L2-S45, L2-S38) — the training repertoire named with a published reading.** L2-S38 fits every weight
>   from annotated, freely licensed music and shows the fit pool in the fit record. L2-S45 publishes the provenance of
>   D-275, which `cowork_notation_output_contract.md` §2 defines as the table set's source-artifact hashes, the selected
>   weight-vector identity and the decoder's version. No statement says whether a published reading names, in terms a
>   reader recognises, the repertoire its tables and weights were fitted on, or only identifies the fitted values.
>   Published work reports that models fitted on different repertoires give different key readings of one passage
>   (research row N-298).

**Algorithm:** none. This files documentation only: one open question. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified: every table and weight is fitted from annotated, freely licensed music, the fit pool shown in
the fit record (L2-S38); each published reading carries D-275's provenance and its method's name (L2-S45, `FRAMEWORK.md`
§8.7); no intermediate quantity of L2's scoring is published (L2-S45); whether the training repertoire is named with
the reading is not decided.

*Provenance:* the surface delivered in chat before 20:29 on 2026-12-10, resting on L2-S38 (lines 1641 to 1645 and
1665 to 1667) and L2-S45 (lines 1992 to 1999) of `cowork_derived_specification_l2_2026_10_10.md`, `DECISIONS.md` line
243, `cowork_notation_output_contract.md` lines 52 to 57, `FRAMEWORK.md` lines 999 to 1005, read at the files, and
N-298's row in the sorting file at SHA-256 `c0912cf0f387f015…`; White 2014 and White and Quinn 2018 not read, the item
resting on the two research files' line 5 (`C:\s\ms-antigravity\reading_pass\extracts\`), read.

## 2026-12-10, 21:16: a harmony-only mass and role readings inside one harmony (T2 (b) with T29 (d), filed as an open question)

The surface, a short-form one, delivered in chat at about 21:14 by the Cowork sitting started 2026-12-10 21:10 on
`records/cowork/progress.md` ("Who does what", item 1, the user having said at 21:10 that the unruled New questions are
put now), the question put alone at 21:16: T2 (b) and T29 (d) of `reading_pass/research_sorting.md`, class New question.
L2-S1 makes each event's assignment part of a reading; L2-S40 gives a span-rival's mass as the total mass of the whole
readings containing that span "with that start, that end and that reading of it", without saying whether that reading
includes its events' assignments; L2-S45 admits an evidence-class fact about the music without asking for a
per-assignment record of the supporting partner. A, file it as OQ-L2-26 in the L2 specification's §4, after OQ-L2-25,
with the wording proposed; B, nothing written, the two rows keeping the question; C, decide now that L2 publishes a
harmony-only mass (a change to what the specified method publishes). Cowork recommended A.

**The user's words:** *"A"*

**What is ruled:** A, with the wording proposed, written after OQ-L2-25 in the L2 specification's §4:

> - **OQ-L2-26 (face (g); L2-S1, L2-S40, L2-S45) — a harmony-only mass, and role readings inside one harmony.** L2-S1
>   makes each event's assignment part of a reading, so two readings that differ only in one note's assignment are two
>   readings. L2-S40 gives a span-rival's mass as the total mass of the whole readings that contain that span "with
>   that start, that end and that reading of it", and does not say whether a span's reading there includes the
>   assignments of its events. No statement says whether L2 also publishes a mass for each harmonic reading summed over
>   all its assignments, ranks the assignment readings inside one harmonic reading, or publishes, per assignment, the
>   partner note that supports it and the status of that relation; L2-S45 admits such a record as an evidence-class
>   fact about the music without asking for one. The external research's candidate method P-X0 ranks harmonic readings
>   by mass summed over their role assignments and ranks role readings only inside each (research rows T2 (b) and
>   T29 (d)).

**Algorithm:** none. This files documentation only: one open question. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified: L2 ranks whole readings, assignments included (L2-S1), publishes each span-rival's marginal mass
and the best whole readings, ranked (L2-S40, L2-S41); whether a harmony-only mass, a ranking of role readings inside one
harmony or a per-assignment supporting-partner record is published is not decided.

*Provenance:* the surface delivered in chat at about 21:14 on 2026-12-10, resting on L2-S1 (line 120), L2-S40 (line
1750), L2-S41, L2-S42 and L2-S45 (line 1992) of `cowork_derived_specification_l2_2026_10_10.md` at SHA-256
`4958973dba0dc3d8…`, read at the file; the T2 and T29 rows and §7 item 2c of
`cowork_research_methods_comparison_l2_2026_12_02.md`; and T2 (b) and T29 (d) in the sorting file at SHA-256
`d3709c78ab458c0d…`. P-X0's own text not read: the item rests on the comparison file's reading of it.

## 2026-12-10, 21:18: one piece of evidence in several terms (T5 (a) with OD-2, filed as an open question)

The surface, a short-form one, delivered in chat at about 21:17 by the Cowork sitting started 2026-12-10 21:10 on
`records/cowork/progress.md` ("Who does what", item 1), the question put alone at 21:18: T5 (a) and OD-2 of
`reading_pass/research_sorting.md`, class New question, OD-2's row naming T5 as its question. Metric and duration
evidence enter the boundary term (L2-S12), the assignments (L2-S25) and the span content term (L2-S32), the weights fitted
together (L2-S38); at the cadential six-four the 4–3 or 6–5 motion is credited in the dominant rival (L2-S29 and its
ruling); no statement requires or bars one owner per piece of evidence, nor says whether the `I6/4` rival receives the
same contribution. A, one open question, OQ-L2-27, with the wording proposed; B, two separate open questions; C,
nothing written; D, a single-owner rule decided now (a change to the algorithm). Cowork recommended A.

**The user's words:** *"A"*

**What is ruled:** A, with the wording proposed, written after OQ-L2-26 in the L2 specification's §4:

> - **OQ-L2-27 (face (b), (d), (e), (f); L2-S12, L2-S25, L2-S29, L2-S32, L2-S38) — one piece of evidence in several
>   terms.** Metric strength enters the boundary term (L2-S12), metric position and duration enter assignments as terms
>   (L2-S25), and the span content term has metric-weighted and duration-weighted forms (L2-S32); the weights are fitted
>   together (L2-S38). No statement says whether one piece of evidence may enter several terms or must have one owner.
>   At the cadential six-four (L2-S29) the 4–3 or 6–5 motion is credited in the dominant rival, whose sixth and fourth
>   are suspension-class elaborations; no statement says whether the `I6/4` rival receives the same contribution from
>   that motion, or whether the motion has one owner. The external research's candidate methods give each piece of
>   evidence one owner, and its decision on the six-four counts the motion once, with the same declared contribution
>   for either reading (research rows T5 (a) and OD-2).

**Algorithm:** none. This files documentation only: one open question. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified: metric and duration evidence enter the boundary term, the assignments and the span content
term, all weights fitted together (L2-S12, L2-S25, L2-S32, L2-S38); the cadential six-four is carried as two rivals, the
motion read as elaborations in the dominant rival (L2-S29); whether one piece of evidence must have one owner is not
decided. T5 (b) stays on the measurement list.

*Provenance:* the surface delivered in chat at about 21:17 on 2026-12-10, resting on L2-S12 (line 563), L2-S25 (line
1103), L2-S29 and its ruling (lines 1249 to 1270), L2-S32 (line 1365) and L2-S38 (line 1641) of
`cowork_derived_specification_l2_2026_10_10.md` at SHA-256 `4958973dba0dc3d8…`, read at the file; the T5 row of
`cowork_research_methods_comparison_l2_2026_12_02.md`; and T5 (a), OD-2 and the re-check's T5 correction in the sorting
file at SHA-256 `d3709c78ab458c0d…`. P-A0, P-X0 and the frozen P-X0 specification not read: the item rests on the
comparison file and on OD-2's row.

## 2026-12-10, 21:20: a limit on open partner searches (T9 (b), re-sorted as a candidate answer to OQ-L2-8)

The surface, a short-form one, delivered in chat at about 21:19 by the Cowork sitting started 2026-12-10 21:10 on
`records/cowork/progress.md` ("Who does what", item 1), the question put alone at 21:20: T9 (b) of
`reading_pass/research_sorting.md`, class New question, whether partner search has a limit on open obligations (the
research's capacity V, an obligation not admitted closing as overflow without its credit). Stated on the surface as a
reading: our method keeps no open obligation, L2-S33 reading an elaboration's partner from the adjacent span's candidate
reading, so a cap is one more result-changing reduction of the search, which OQ-L2-8 keeps open and D-202 defers. A, file
it as a new open question, OQ-L2-28, beside L2-S33; B, re-sort the row to Candidate answer to OQ-L2-8, as one possible
effort-setting dial; C, the row left as it stands, nothing written. Cowork recommended B.

**The user's words:** *"B"*

**What is ruled:** B. T9 (b)'s class becomes Candidate answer, its destination OQ-L2-8, as one possible effort-setting
dial; corrected in the sorting file, former wording kept, its research line written beside OQ-L2-8 when the edit list is
next regenerated. No open question is filed. OQ-L2-28 is not used.

**Algorithm:** none. This amends documentation only: the class of one research row and one research line. The method
currently decided is the one §3 of `records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1
to 3 of the measurement-design specification ratified: an elaboration's partner is read from the adjacent span's
candidate reading, with no count limit (L2-S33); whether exact search is affordable, and which result-changing dials
the effort setting gets, is open (OQ-L2-8; D-202 deferred).

*Provenance:* the surface delivered in chat at about 21:19 on 2026-12-10, resting on L2-S33 (lines 1396 to 1425) and
OQ-L2-8 (lines 2377 to 2402) of `cowork_derived_specification_l2_2026_10_10.md` at SHA-256 `4958973dba0dc3d8…`, read at
the file; the T9 row of `cowork_research_methods_comparison_l2_2026_12_02.md`; and T9 (b) in the sorting file at
SHA-256 `d3709c78ab458c0d…`.

## 2026-12-10, 21:21: the status of an elaboration's relation (T10 (b) with OD-3b, filed as an open question)

The surface, a short-form one, delivered in chat at about 21:21 by the Cowork sitting started 2026-12-10 21:10 on
`records/cowork/progress.md` ("Who does what", item 1), the question put alone at 21:21: T10 (b) and OD-3b of
`reading_pass/research_sorting.md`, class New question, OD-3b's row naming T10 (b) as the question it answers for P-X0.
An assignment names an elaboration with its relation (L2-S1) and every published item carries its establishment status
(L2-S45); a truncated publication is marked (L2-S22, D-263); no statement says whether an assignment records, per
relation, whether the partner the relation needs was observed, lay outside the music read, or is known absent. A, file
it as OQ-L2-28 with the wording proposed; B, nothing written; C, decide now that each assignment publishes a
per-relation status (a change to what the specified method publishes). Cowork recommended A.

**The user's words:** *"A"*

**What is ruled:** A, with the wording proposed, written after OQ-L2-27 in the L2 specification's §4:

> - **OQ-L2-28 (face (a), (c), (h); L2-S1, L2-S22, L2-S45) — the status of an elaboration's relation.** An assignment
>   names an elaboration together with its relation (L2-S1), and every published item carries its establishment status
>   (L2-S45); where the enlargement loop ends at the safety cap, the publication is marked truncated (L2-S22, D-263). No
>   statement says whether an assignment also records, per relation, whether the partner note the relation needs was
>   observed, lay outside the music read, or is known absent, nor what those statuses are called. The external
>   research's candidate method P-X0 keeps five exclusive statuses per relation (observed, censored, not established
>   within its search horizon, absent, and overflow) and withdraws all of a role's credit when a relation it requires
>   is absent, overflowed or unreached (research rows T10 (b) and OD-3b).

**Algorithm:** none. This files documentation only: one open question. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified: each assignment names its relation and carries an establishment status (L2-S1, L2-S45); L2
enlarges its context at the edge until its publication settles, a publication ended by the safety cap being marked
truncated (L2-S22); whether a per-relation status of the partner is recorded is not decided.

*Provenance:* the surface delivered in chat at about 21:21 on 2026-12-10, resting on L2-S1 (line 120), L2-S22 (lines
930 to 937) and L2-S45 (lines 1992 to 2003) of `cowork_derived_specification_l2_2026_10_10.md` at SHA-256
`4958973dba0dc3d8…`, read at the file; the T10 row of `cowork_research_methods_comparison_l2_2026_12_02.md`; and T10 (b)
and OD-3b in the sorting file at SHA-256 `f8efbca2d7d63c3e…`. The frozen P-X0 specification not read: the item rests on
OD-3b's row and the comparison file.

## 2026-12-10, 21:33: the evidence outside the selection, shown with the reading (T11 (b), filed as an open question)

The surface, a short-form one, delivered in chat at about 21:25 by the Cowork sitting started 2026-12-10 21:10 on
`records/cowork/progress.md` ("Who does what", item 1): T11 (b) of `reading_pass/research_sorting.md`, class New
question, the research's display extent. The user answered at 21:29 that inference made outside the selection should not
be withheld, the presentation deciding what to do with it; Cowork set out at 21:30 that publishing context readings as
results would revise D-260 (*"Analysis output covers exactly the selection; everything loaded beyond it is evidence,
never a result"*, `cowork_bounded_context_design.md` §2 and §7) and offered a revised surface. The user rephrased at
21:31 (*"in order for a human to better understand what has been inferred - is it not useful to also be able to present
evidence?"*); Cowork answered that showing the context as evidence for the selection's reading fits D-260 as ruled and
L2-S45's evidence-class facts, and put a second revision: A, file OQ-L2-29 with the wording proposed; B, decide now that
L2 publishes the context's extent and its context readings marked as evidence (a change to what the specified method
publishes, its wording on a full surface); C, nothing written. Cowork recommended A.

**The user's words:** *"As long as it is presented as "evidence outside selection" and "inference inside selection" the
user will understand how to interpret/use it. Yes, A."*

**What is ruled:** A, with the wording proposed, written after OQ-L2-28 in the L2 specification's §4:

> - **OQ-L2-29 (face (c), (h); L2-S22, L2-S45, L2-S48; D-260) — the evidence outside the selection, shown with the
>   reading.** L2's publication covers exactly the working span, and the music it reads beyond it is evidence, never a
>   result (L2-S48, D-260); L2 stops asking for context when its in-span publication stops changing (L2-S22), which
>   settles the reading of the selection but not that of the context. No statement says whether L2 publishes, as
>   evidence for its reading of the selection, how far the music it read reaches and its readings of that music, each
>   marked as evidence, not a result, and with whether it is settled (a context that reaches the start or end of the
>   score being settled there), so that a person can see what the reading rests on; L2-S45 admits evidence-class facts
>   about the music without asking for these. A finer account of which music a claim rests on most would need a
>   defined measure, since every note bears on the whole-reading score. The user's view of 2026-12-10: being able to
>   present the evidence helps a person understand what has been inferred. The external research's candidate method
>   P-X0 defines a display extent as the smallest interval holding the selection and the evidence for the reading's
>   claims (research row T11 (b)).

Recorded, not ruled, for when the question is answered: the user's point that the presentation keeps the two apart as
"evidence outside selection" and "inference inside selection". Whether a sentence carrying it is added to OQ-L2-29 is
not decided here. D-260 is not revised.

**Algorithm:** none. This files documentation only: one open question. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified: L2 publishes over exactly the working span, the music read beyond it being evidence, never a
result (L2-S48, D-260); it enlarges its context until its in-span publication settles (L2-S22); whether the context's
extent or readings are published as evidence is not decided.

*Provenance:* the surface and its two revisions delivered in chat between about 21:25 and 21:32 on 2026-12-10, resting
on L2-S22 (lines 930 to 937), L2-S45 (lines 1992 to 2003) and L2-S48 (lines 2140 to 2165) of
`cowork_derived_specification_l2_2026_10_10.md` at SHA-256 `4958973dba0dc3d8…`, L3-S40 of
`cowork_derived_specification_l3_2026_11_08.md` (lines 1480 to 1500), `DECISIONS.md` lines 273 to 277,
`cowork_bounded_context_design.md` §2, §3 and §7, and `cowork_notation_output_contract.md` (searched for "context",
"extent" and "display"), read at the files; the T11 row of `cowork_research_methods_comparison_l2_2026_12_02.md`; and
T11 (b) in the sorting file at SHA-256 `f8efbca2d7d63c3e…`.

## 2026-12-10, 21:36: a sign constraint on a fitted weight (T21 (a), re-sorted as a measurement input)

The surface, a short-form one, delivered in chat at about 21:35 by the Cowork sitting started 2026-12-10 21:10 on
`records/cowork/progress.md` ("Who does what", item 1): T21 (a) of `reading_pass/research_sorting.md`, class New
question, whether a fitted weight is constrained in sign (the research's role credit never negative). Stated on the
surface as a reading: L2-S38 states no constraint, so the fit as written is unconstrained; a constraint is part of the
fit's declared set-up under #20 and M-S19, and whether it helps is T21 (b)'s measurement. A, file it as OQ-L2-30 beside
L2-S38; B, re-sort the row to Measurement input, joined to T21 (b); C, the row left as it stands. Cowork recommended B.
The user answered before the question was put, asking that the turn between a surface and its question check the
surface before putting it.

**The user's words:** *"Since you do not do anything (check the decision surface again before presenting the actual
question, you get my answer now: B"*

**What is ruled:** B. T21 (a)'s path becomes "measurement only" and its class Measurement input, with T21 (b); corrected
in the sorting file, former wording kept. No open question is filed; OQ-L2-30 is not used. Recorded with it, the
user's instruction on the form: the turn between a surface and its choice question checks the surface against its
sources, corrects it where needed, and then puts the question.

**Algorithm:** none. This amends documentation only: the class of one research row. The method currently decided is
the one §3 of `records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the
measurement-design specification ratified: every weight of the candidate score is fitted from annotated music, no sign
constraint stated (L2-S38); every fit declares its held-out data and capacity budget before fitting (M-S19, #20).

*Provenance:* the surface delivered in chat at about 21:35 on 2026-12-10, resting on L2-S38 (line 1641) of
`cowork_derived_specification_l2_2026_10_10.md` at SHA-256 `4958973dba0dc3d8…` and M-S19 (lines 822 to 841, in Chapter 2)
of `cowork_derived_specification_measurement_design_2026_12_09.md`, read at the files, each also searched for "sign",
"negative", "constrain" and "regulari"; the T21 row of `cowork_research_methods_comparison_l2_2026_12_02.md`; and T21 (a)
and (b) in the sorting file at SHA-256 `f8efbca2d7d63c3e…`.

## 2026-12-10, 21:45: a relation repeated in doubled voices (T23, filed as an open question)

The surface delivered in chat at about 21:41 by the Cowork sitting started 2026-12-10 21:39 on
`records/cowork/progress.md` ("Who does what", item 1), checked against its sources in the next turn (four corrections:
the glossary's definition of an event, line 49, makes an octave doubling two events, a unison doubling not settled by
it; "inactive" cited from L2-S24's *Status*, not its premise; the P-X0 quotation is its points 3 and 4; a time in
`progress.md`), the question put at about 21:44: T23 of `reading_pass/research_sorting.md`, class New question. A, file
it as OQ-L2-30 in the L2 specification's §4, after OQ-L2-29, with the wording proposed; B, a sentence added to OQ-L2-27
instead; C, re-sorted as a Measurement input; D, a counting rule decided now (a change to the algorithm). Cowork
recommended A.

**The user's words:** *"A"*

**What is ruled:** A, with the wording proposed as corrected, written after OQ-L2-29 in the L2 specification's §4:

> - **OQ-L2-30 (face (d); L2-S1, L2-S24, L2-S33) — a relation repeated in doubled voices.** Each event has its own
>   assignment (L2-S1 (iv)), and its voice-leading evidence is read per notated voice (L2-S24), so two notated voices
>   moving in parallel, as in doubling at the octave, two events by the definition of an event, carry two copies of one
>   elaboration relation. No statement says whether each copy earns its own elaboration credit or whether the copies
>   share one; a fitted weight (L2-S38) scales every copy alike and does not decide it. The external research's
>   candidate method P-X0 counts a literally shared piece of evidence once and divides a relation's credit equally among
>   the surviving parallel copies (research row T23).

**Algorithm:** none. This files documentation only: one open question. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified: each event sounding in a span has an assignment (L2-S1 (iv)); voice-leading evidence is read per
notated voice from L1's per-voice relations, the elaboration term inactive inside a chordal voice (L2-S24); an
elaboration whose anchor lies in the adjacent span reads that span's candidate reading (L2-S33); every weight is fitted
(L2-S38); how copies of one relation in doubled voices count is not decided.

*Provenance:* the surface and its check delivered in chat between about 21:41 and 21:44 on 2026-12-10, resting on the
glossary (line 49), L2-S1 (lines 120 to 125), L2-S24 and its entries (lines 1041 to 1094) and L2-S33 (lines 1396 to
1432) of `cowork_derived_specification_l2_2026_10_10.md` at SHA-256 `4958973dba0dc3d8…`, read at the file and searched
for copies, counted once, twice, duplicat, several voices, doubl, unison and parallel; OQ-L2-9 (line 2403); lines 176 to
185 of `C:\s\ms-antigravity\PHASE6_PX0_CANDIDATE_SPECIFICATION_FROZEN_2026_11_23.md`; the T23 row (line 101) of
`cowork_research_methods_comparison_l2_2026_12_02.md`; and T23 (line 366) with its corrections in the sorting file at
SHA-256 `983b6a72d8cbba58…`.

## 2026-12-10, 21:49: what counts as a step on the spelled interval (T26 (b), filed as an open question)

The surface delivered in chat at about 21:46 by the Cowork sitting started 2026-12-10 21:39 on
`records/cowork/progress.md` ("Who does what", item 1), checked against its sources in the next turn (two corrections:
the L2 specification writes only the appoggiatura and the escape tone in terms of step, passing and neighbour being
defined by approach and departure in one line as theory, L2-S24's defense, so the claim that a chromatic passing note
"fits no named relation" was taken out of the wording; the freeze review's point m-3 also asks that the treatment be
stated), the question put at about 21:48: T26 (b) of `reading_pass/research_sorting.md`, class New question. A, file it
as OQ-L2-31 in the L2 specification's §4, after OQ-L2-30, with the wording proposed as corrected; B, re-sorted as a
Measurement input; C, a same-letter chromatic inflection decided now to count as a step (a change to the algorithm).
Cowork recommended A.

**The user's words:** *"A"*

**What is ruled:** A, with the wording proposed as corrected, written after OQ-L2-30 in the L2 specification's §4:

> - **OQ-L2-31 (face (a), (d); L2-S8, L2-S24) — what counts as a step on the spelled interval.** L1 publishes each
>   voice's spelled melodic interval (L2-S24). The ruling beside L2-S8 defines the appoggiatura and the escape tone by
>   step and leap ("leapt to and left by step; stepped to and left by leap"); passing, neighbour, suspension and
>   anticipation are defined by approach and departure in one line, as theory (L2-S24's defense). No statement says
>   what a step is on the spelled interval. The known case is a same-letter chromatic inflection, such as C to C♯, as
>   in a chromatic passing or neighbour note. The external research's candidate method P-X0 measures steps in spelled
>   diatonic degrees and reports the inflection as unknown; its own first freeze review notes that chromatic passing
>   and neighbour notes then match no template (research rows T26 (a) and (b)).

**Algorithm:** none. This files documentation only: one open question. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified: L1 publishes each voice's spelled melodic interval, read and not re-derived (L2-S24); the
admitted relations are the eight of L2-S8 with the unclassified elaboration as the residue; the appoggiatura and the
escape tone are defined by step and leap; what a step is on the spelled interval is not defined.

*Provenance:* the surface and its check delivered in chat between about 21:46 and 21:48 on 2026-12-10, resting on L2-S8
and its ruling (lines 429 to 470) and L2-S24 (lines 1041 to 1073) of `cowork_derived_specification_l2_2026_10_10.md` at
SHA-256 `4958973dba0dc3d8…`, read at the file and searched for chromatic, semitone, augmented unison, same letter,
inflection, diatonic step, augmented second, diminished third, enharmonic, stepwise and passing; OQ-L2-4 and OQ-L2-9
(lines 2353 and 2403); lines 48 to 56 of `C:\s\ms-antigravity\PHASE6_PX0_CANDIDATE_SPECIFICATION_FROZEN_2026_11_23.md`
and line 145 of `C:\s\ms-antigravity\INDEPENDENT_FREEZE_REVIEW_PX0_CANDIDATE_SPECIFICATION_2026_11_23.md`; the T26 row
(line 114) of `cowork_research_methods_comparison_l2_2026_12_02.md`; and T26 (a) and (b) (lines 373 and 374) in the
sorting file at SHA-256 `983b6a72d8cbba58…`.

## 2026-12-10, 21:52: which method's reading is put first (C5 (b), filed as an open question beside `FRAMEWORK.md` §8.7)

The surface delivered in chat at about 21:50 by the Cowork sitting started 2026-12-10 21:39 on
`records/cowork/progress.md` ("Who does what", item 1), checked against its sources in the next turn (the research's
two quotations read at its files, no longer relayed; the owner's ratification dated 19 November, not 18; ours already
labels readings by method and does not combine scores across methods, so the lead is the only point of difference;
`FRAMEWORK.md` §S9's list of open items noted, the place beside §8.7 kept as the row and the procedure give it), the
question put at about 21:51: C5 (b) of `reading_pass/research_sorting.md`, class New question [reading]. A, file it as
an open question beside §8.7 in `FRAMEWORK.md` with the wording proposed; B, nothing written; C, a fallback order of
methods declared in advance decided now (a product-wide rule). Cowork recommended A.

**The user's words:** *"A"*

**What is ruled:** A, with the wording proposed, written beside §8.7 of `FRAMEWORK.md`:

> - **Open beside §8.7 — which method's reading is put first.** §8.7 lets more than one method stand behind the one
>   entry to inference, names each reading's method, and compares masses only between readings of one method until a
>   measurement decides how readings of different methods are weighed. It does not say which method's reading the
>   product puts first when several methods publish and no such measurement has been made. At present only one method
>   is specified, so the question has no case yet. The external research's answer is a fallback order of methods
>   declared in advance on development data, the first eligible method with a complete reading leading (research rows
>   C5 (a) and (b)).

**Algorithm:** none. This files documentation only: one open question. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified: one entry to inference, the only method specified being the one the derived L0 to L3
specifications state (§8.7); every reading names its method; masses are compared only within one method until a
measurement decides; which method's reading leads when several publish is not decided.

*Provenance:* the surface and its check delivered in chat between about 21:50 and 21:51 on 2026-12-10, resting on
§8.7 (lines 999 to 1041) and §S9 (line 2487) of `FRAMEWORK.md` at SHA-256 `38b135a3fc26adb0…`, read at the file; line 135 (§6.4)
of `C:\s\ms-antigravity\PHASE6_FALSIFICATION_AND_INTEGRATION_PROTOCOL.md` and line 60 of
`C:\s\ms-antigravity\USER_RULING_ANALYSIS_SCOPE_AND_ALTERNATIVES_2026_11_18.md`, read at the files; and C5 (b) (line
682), finding 5 (lines 656 to 661) and the output ruling's file row (line 1622) in the sorting file at SHA-256
`983b6a72d8cbba58…`.

## 2026-12-10, 21:57: which licences the fit pool admits (NC-04 (b), filed as an open question)

The surface delivered in chat at about 21:54 by the Cowork sitting started 2026-12-10 21:39 on
`records/cowork/progress.md` ("Who does what", item 1), checked against its sources in the next turn (one substantive
correction: `cowork_score_census.md` §8c, which `ARCHITECTURE.md` names as the constraint's own detailed block and
which is marked user-ratified 2026-07-04, gives the pool as "PD / CC0 / CC-BY(-SA)", so two ratified texts of D-292
disagree on CC-BY-SA and the surface's "the binding text is the closed list" was wrong; Cowork's recommendation moved
from B to A; smaller: L3-S14's Falsifier worded "holds music under"; the question filed in the L2 specification's §4
only, naming L3-S14; the MIT examples relayed from finding 2), the question put at about 21:56: NC-04 (b) of
`reading_pass/research_sorting.md`, class New question [reading]. A, file it as OQ-L2-32 with the wording proposed as
corrected; B, as A and both Falsifiers aligned now with `ARCHITECTURE.md`'s list; C, D-292 widened now; D, nothing
written. Cowork recommended A.

**The user's words:** *"A"*

**What is ruled:** A, with the wording proposed as corrected, written after OQ-L2-31 in the L2 specification's §4:

> - **OQ-L2-32 (face (f); L2-S38, with L3-S14; D-292) — which licences the fit pool admits.** D-292's rule in
>   `ARCHITECTURE.md` restricts the pool a shipped value is fitted on to "public-domain, CC0 and CC-BY sources", and
>   L2-S38's and L3-S14's Defense repeat that list; the constraint's own detailed block, `cowork_score_census.md` §8c,
>   gives the pool as "PD / CC0 / CC-BY(-SA)" and places the When in Rome analyses in it, and D-292's plain words say
>   "permissively-licensed". The two Falsifiers catch only "a non-commercial or unstated licence". Whether the pool
>   admits CC-BY-SA, and whether it admits other licences that may permit distribution with a GPL v3 product (MIT, as
>   S3 and Taking-Form carry; GPLv3, as the Flexible Harmonic Chorale Annotations carry), is not decided; it is a
>   licensing question before it is a measurement one. Once it is decided, the Falsifiers are aligned with the list
>   (research rows NC-04 (a) and (b)).

**Algorithm:** none. This files documentation only: one open question. D-292, the census block and both Falsifiers
are not edited. The method currently decided is the one §3 of `records/cowork/handoff/cowork_rules_and_plan_in_force.md`
states, with chapters 1 to 3 of the measurement-design specification ratified: every weight is fitted from annotated
music, none set by hand (L2-S38, L3-S14); a shipped value is fitted only on the pool D-292 admits, whose two ratified
texts differ on CC-BY-SA; which class the chorale analyses fall in stays open (OI-271, beside L2-S38).

*Provenance:* the surface and its check delivered in chat between about 21:54 and 21:56 on 2026-12-10, resting on
L2-S38 (lines 1641 to 1702) of `cowork_derived_specification_l2_2026_10_10.md` at SHA-256 `4958973dba0dc3d8…`; L3-S14 (lines 568
to 593) of `cowork_derived_specification_l3_2026_11_08.md` at SHA-256 `53c574a132074b62…`; `ARCHITECTURE.md` lines 340 to 352;
`decisions/group_L.md` D-292 (from line 53); `cowork_score_census.md` lines 291 to 296; `OPEN_ITEMS.md` OI-271 (line
200), each read at the file; and NC-04 (a) and (b) (lines 750 and 751), Batch 6's finding 2 (lines 715 to 722) and its
correction (line 10832) in the sorting file at SHA-256 `983b6a72d8cbba58…`.

## 2026-12-10, 22:08: a key for the whole piece (N-252, filed as an open question)

The surface delivered in chat at about 22:06 by the Cowork sitting started 2026-12-10 21:58 on
`records/cowork/progress.md` ("Who does what", item 1): N-252 of `reading_pass/research_sorting.md`, class New question
[reading], with N-150 and N-267 (b). The research's audit of Noland and Sandler 2006 (its lines 85 to 87) sums the
per-moment key probabilities over the whole piece and takes the largest total as the piece's key; L2-S45 publishes the
tonality per span with its rivals and their mass and no key for the whole piece, and M-S27 (c) records that the decided
method publishes no global key of its own. A, file it as OQ-L2-33 in the L2 specification's §4 beside L2-S45, with the
wording proposed; B, file it in the L3 specification's §4 after OQ-L3-16; C, nothing written. Cowork recommended A. In
the next turn (about 22:07) the surface was checked against its sources and three points corrected (the source of "L3
publishes key areas" is the key-areas ruling of 2026-11-03, K1, not OQ-L3-16's text; the search's reach is the L2 and
L3 specifications, `FRAMEWORK.md` and the measurement design; that adding an L2 output takes a ruling of its own is a
reading by L3-S24's defence), none changing the alternatives or the wording; then the question was put.

**The user's words:** *"A"*

**What is ruled:** A, with the wording proposed, written in the L2 specification's §4 after OQ-L2-32:

> - **OQ-L2-33 (L2-S45) — a key for the whole piece.** L2 publishes the tonality per span with its rivals and their
>   mass (L2-S45). It publishes no key for the whole piece, and the measurement design records that the decided method
>   publishes no global key of its own (M-S27 (c)). Whether a key for the whole piece is published, by which layer, and
>   how it would be read from the per-span tonalities (for example, the tonality whose mass, summed over the piece's
>   whole duration, is largest) is not stated. Publishing one would add an item to the charter's list, which is a
>   separate ruling (research row N-252, with N-150 and N-267 (b)).

**Algorithm:** none. This files documentation only: one open question. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified: L2 publishes the segmentation, the tonality per span, the chord per span, the assignments per
event and the rivals with their mass (L2-S45); L3 publishes sections and key areas (K1, K2); no key for the whole piece
is published; key agreement is graded per moment against the annotation's local key and, on DCML annotations only, its
global key (M-S27 (a) and (c); M-S5).

*Provenance:* the surface and its check delivered in chat at about 22:06 and 22:07 on 2026-12-10, resting on
`C:\s\ms-antigravity\AUDIT_REPORT_019_Noland_Sandler_KeyHMM_2006.md` lines 83 to 87, L2-S45 of
`cowork_derived_specification_l2_2026_10_10.md` (its line 1992), M-S27 of
`cowork_derived_specification_measurement_design_2026_12_09.md` (its lines 1280 to 1290), OQ-L3-16 (this log, 18:05),
the key-areas section of `cowork_derived_specification_l3_2026_11_08.md` (its lines 1719 to 1727) and L3-S24's defence,
read at the files, and N-252's row (line 2801 of the sorting file).

## 2026-12-10, 22:12: an order of closure strength among cadence types (N-16 (b), filed as an open question)

The surface delivered in chat at about 22:10 by the Cowork sitting started 2026-12-10 21:58 on
`records/cowork/progress.md` ("Who does what", item 1): N-16 (b) of `reading_pass/research_sorting.md`, class New
question [reading]. The research's audit of Sears, Pearce, Caplin and McAdams 2018 (its lines 39, 85 to 90 and 154)
recommends the order perfect authentic, imperfect authentic, half, deceptive, evaded. In the next turn (about 22:11) the
surface was checked against its sources and corrected: it had asserted, from L3-S23's first line only, that nothing
there bears on how much a cadence counts; L3-S23 (ii), read whole, enters the type of the cadence closing the preceding
phrase under each declared vocabulary as fitted terms, their weights measured (OQ-L3-11), so the wording proposed first
was withdrawn and the question narrowed to publication. A, file the narrowed question as OQ-L3-17 in the L3
specification's §4 after OQ-L3-16, with the corrected wording; B, nothing in the specification. Cowork recommended A.

**The user's words:** *"A"*

**What is ruled:** A, with the corrected wording, written in the L3 specification's §4 after OQ-L3-16:

> - **OQ-L3-17 (L3-S17, L3-S19, L3-S23) — an order of closure strength among cadence types.** L3-S17 declares three
>   cadence vocabularies and makes none principal; no statement orders one vocabulary's types by how strongly they
>   close. One study, as the research reports it, compares two orders of Caplin's five types and supports perfect
>   authentic, imperfect authentic, half, deceptive, evaded over an order that places the half cadence last. Whether L3
>   publishes such an order as a fact about a cadence, and under which vocabulary, is not stated. The order does not
>   enter the method otherwise: a cadence's type is evidence for a section boundary through fitted terms whose weights
>   are measured (L3-S23 (ii), OQ-L3-11), and L3-S19 bars any fixed, by-rule lowering of a cadence's mass by its type
>   (research row N-16 (b), with the focused reading of Rosner and Narmour 1992 as a second pointer).

Owed as sorting work, not ruled here: N-16's row to note the order as a measurement input beside OQ-L3-11 (a check on
whether the fitted cadence-type weights come out in that order), and to name
`C:\s\ms-antigravity\reading_pass\extracts\rosner_narmour_1992_music_perception_harmonic_closure.md` line 5 as a second
pointer (already passed on by Batch 25's re-check).

**Algorithm:** none. This files documentation only: one open question. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified: a cadence's type is computed under each of three declared vocabularies, none principal
(L3-S17); its mass comes only from L2's rival readings and L3's rival phrase ends, no type lowering it by rule (L3-S19);
a section boundary reads the preceding cadence's type under each vocabulary as fitted terms, weights measured and open
(L3-S23 (ii), OQ-L3-11); no order of closure strength is published or imposed.

*Provenance:* the surface and its check delivered in chat at about 22:10 and 22:11 on 2026-12-10, resting on
`C:\s\ms-antigravity\AUDIT_REPORT_021_Sears_CadenceExpectations_2018.md` lines 39, 80 to 90 and 150 to 154, L3-S17
(line 687), L3-S19 with its ruled block (lines 844 to 885), L3-S23 (lines 964 to 1000) and OQ-L3-11 (line 1687) of
`cowork_derived_specification_l3_2026_11_08.md`, read at the files, and N-16's row (line 2881 of the sorting file).

## 2026-12-10, 22:21: the highest sounding pitch at a cadential arrival as evidence for the tonality (N-110, filed as an open question)

The surface delivered in chat at about 22:17 by the Cowork sitting started 2026-12-10 22:14 on
`records/cowork/progress.md` ("Who does what", item 1): N-110 of `reading_pass/research_sorting.md`, class New question
[reading], with N-257. de Clercq 2015, read at its second extract, proposes that Bach sets the soprano note at a fermata
mostly as scale degree 1, 2 or 3 of the tonic or a closely related key (1,420 of 1,761 internal cadences, the rule
proposed from and scored on the same chorales); L2-S34's three families read no highest sounding pitch; L3-S16 (6)
publishes that pitch's degree at the arrival in the tonality L2 decided and sends nothing back (Ruling 1 a). A, file it
as OQ-L2-34 in the L2 specification's §4 beside L2-S34; B, file it in the L3 specification's §4; C, nothing written.
Cowork recommended A. In the next turn (about 22:20) the surface was checked against its sources and four points
corrected: the search claim narrowed (the L2 specification's line 1091 names "the chordal voice's highest note" as a
repair route beside L2-S24, not as tonality evidence); L2-S13's Defense (line 606) already cites the paper for the
arrival's place; "a candidate cadential arrival", a term L2 does not define, replaced by the arrival of a cadential
progression that L2-S34 (iii) reads; the paper's degrees are read against the chorale's global tonic (extract item 12,
Tables 5 and 6). None changed the alternatives; then the question was put.

**The user's words:** *"A"*

**What is ruled:** A, with the corrected wording, written in the L2 specification's §4 after OQ-L2-33:

> - **OQ-L2-34 (L2-S34) — the highest sounding pitch at a cadential arrival as evidence for the tonality.** L2-S34's
>   three families read the distance between tonalities, the tonality–chord cost and the pair of adjacent chords read
>   as degrees in their tonalities. None reads the highest sounding pitch. L3 publishes that pitch's scale degree at
>   the arrival as a feature of the cadence, in the tonality L2 has decided, and sends nothing back (L3-S16 (6),
>   Ruling 1 a). One corpus study of the Bach chorales, as its extract reports it, finds the soprano note at the
>   fermata, read against the chorale's global tonic, set mostly as scale degree 1, 2 or 3 of the tonic or a closely
>   related key (1,420 of 1,761 internal cadences; the rule was proposed from and scored on the same chorales). Whether
>   L2's choice of tonality should weigh the scale degree of the highest sounding pitch at the arrival of a cadential
>   progression that L2-S34 (iii) reads, taken from L1's highest sounding pitch per slice, as a fitted term, is not
>   stated (research row N-110, with N-257).

Owed as sorting work, not ruled here: N-110's row (line 2983 of the sorting file) quotes the research's audit for the
paper's model ("minimizes the difference in scale degree", the audit's line 39) and the audit counts "1,761 (approx.)"
cadences "involving modulation" (its line 55); the second extract (items 28, 31 and 38) gives a default rule, not a
minimized cost, and 1,761 internal cadences with 1,420 matches. The row's reason is corrected with its former wording
kept.

**Algorithm:** none. This files documentation only: one open question. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified: L2 decides the tonality with the chords (DP-E) through L2-S34's three fitted families, none of
which reads the highest sounding pitch; L3 publishes that pitch's scale degree at each arrival as cadence feature (6),
in L2's tonality, and sends nothing back (L3-S16, Ruling 1 a).

*Provenance:* the surface and its check delivered in chat at about 22:17 and 22:20 on 2026-12-10, resting on
`C:\s\ms-antigravity\AUDIT_REPORT_034_deClercq_2015.md` lines 31 to 55 and 81,
`reading_pass/extracts_second_pass/declercq-2015-a-model-for-scale-degree-reinterpretation.md` items 12, 28, 31, 38 and
41 and Tables 5 and 6, L2-S34 (lines 1433 to 1497), L2-S13's Defense (line 606) and the note beside L2-S24 (line 1091)
of `cowork_derived_specification_l2_2026_10_10.md`, L3-S16 with its ruled blocks (lines 641 to 685) of
`cowork_derived_specification_l3_2026_11_08.md`, DP-E (`FRAMEWORK.md` line 1177), read at the files, and N-110's row
(line 2983 of the sorting file).

## 2026-12-10, 22:25: the final, the range and the initial as evidence for a mode (N-111, filed as an open question)

The surface delivered in chat at about 22:23 by the Cowork sitting started 2026-12-10 22:14 on
`records/cowork/progress.md` ("Who does what", item 1): N-111 of `reading_pass/research_sorting.md`, class New question
[reading], with N-104 and N-216. Cornelissen and others 2020, read at its held page text, classify the eight church modes
in 20,865 plainchant melodies: the textbook features (final, range, initial) reach F1 scores of 90% and 86% on two
genres, a model on melodic units 93% and 95%, contour alone 81–83%. The melodic-motion half of N-111 is already OQ-L2-23
(ruled 18:13); the units from the sung text are barred as evidence by L0/L1 S-2. A, file the final, range and initial
as OQ-L2-35 beside L2-S6's modal increment; B, widen OQ-L2-23's ruled wording instead; C, nothing new written. Cowork
recommended A. In the next turn (about 22:24) the surface was checked against its sources and three points corrected:
the paper's natural units are neumes, syllables and words (its §4.3), neumes a notation grouping, so S-2 bars only the
text's units; the pages read (abstract, §4.1 to §4.3) do not attribute the 93–95% to one kind of unit, and the paper's 4- and 6-gram baselines also reach top scores on
antiphons with pitch; OQ-L2-23 was ruled about four hours earlier, not three. None changed the alternatives; then the
question was put.

**The user's words:** *"A"*

**What is ruled:** A, with the corrected wording, written in the L2 specification's §4 after OQ-L2-34:

> - **OQ-L2-35 (L2-S6, the modal increment) — the final, the range and the initial as evidence for a mode.** The modal
>   increment beside L2-S6 admits a mode once a theory-built pitch profile and chord-expectation table for it is read
>   on our side. Whether the melody's final note, its range and its first note are also evidence for a mode, as the
>   textbook procedure for the church modes holds, is not stated. One study of plainchant reports these three features
>   reaching F1 scores of 90% and 86% on two genres, against 93% and 95% for a model built on melodic units, which does
>   best with units taken from the notation's neumes or the sung text's syllables and words; the text's units are
>   barred as evidence by L0/L1 S-2. The study classifies a whole monophonic chant, not a local mode. Melodic motion as
>   evidence is OQ-L2-23 (research row N-111, with N-104 and N-216).

Owed as sorting work, not ruled here: N-111's row (line 5165 of the sorting file) rests only on the research's short
reading ("not traced: Cornelissen and others 2020 not read"); the paper's held page text has now been read for the
figures above, and the row's trace column and reason are corrected with former wordings kept.

**Algorithm:** none. This files documentation only: one open question. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified: two modes, major and composite minor; modal evidence reaches the user only as counted,
un-rounded per-degree inflections, never as an inferred mode label; another mode only through the named increment,
recognized by its theory-built pitch profile and chord-expectation table (L2-S6); no statement reads a final, a range or
melodic units as modal evidence.

*Provenance:* the surface and its check delivered in chat at about 22:23 and 22:24 on 2026-12-10, resting on
`C:\s\ms-antigravity\reading_pass\extracts\cornelissen_2020_mode_classification_natural_units_plainchant.md` lines 5 and
11, the paper's page text
`C:\s\ms-antigravity\all_extracted\cornelissen_2020_mode_classification_natural_units_plainchant_extract.txt` (abstract,
§3.2, §4.1 to §4.3, §5), L2-S6 with its entries (lines 332 to 375) of `cowork_derived_specification_l2_2026_10_10.md`,
S-2 (lines 203 to 206) of `cowork_derived_specification_l0_l1_2026_09_03.md`, OQ-L2-23 (this log, 18:13), read at the
files, and N-111's row (line 5165 of the sorting file).

## 2026-12-10, 22:28: a return from the end to the opening, and closure at the end, declared rather than assumed (N-113, filed as an open question)

The surface delivered in chat at about 22:26 by the Cowork sitting started 2026-12-10 22:14 on
`records/cowork/progress.md` ("Who does what", item 1): N-113 of `reading_pass/research_sorting.md`, class New question
[reading]. Mouton and Pachet 1995, read at its held page text (pages 6 and 7), hold that in jazz chord sequences the end
implicitly turns back to the beginning and that this must be represented explicitly (an opening C read as I of C major
only when the closing G7 is joined to it), against a classical assumption that endings resolve in the main tonality;
neither is measured. L2-S46 closes a loop in the pair terms only at junctions L1 publishes from notated repeats and
endings (L0/L1 S-27, S-42); L2-S18 decides the principal reading over the whole sequence by no ending rule. A, file it
as OQ-L2-36 in the L2 specification's §4 beside L2-S46 and L2-S18; B, file it in the L0/L1 specification beside OQ-9's
answer; C, nothing written. Cowork recommended A. In the next turn (about 22:27) the surface was checked against its
sources and three points corrected: "a reading our method would plausibly get wrong" withdrawn as unexamined (how our
candidate score reads the example is not traced); "lead sheets, which are a use case" narrowed to the record (jazz is a
common use case, the user's principle beside L2-S6, line 385; the paper's system reads chord symbols, barred as evidence
by L0/L1 S-2); "a position paper" replaced by what was read (pages 6 and 7 report the example only; the research's
reading, line 5). None changed the alternatives; then the question was put.

**The user's words:** *"A"*

**What is ruled:** A, with the corrected wording, written in the L2 specification's §4 after OQ-L2-35:

> - **OQ-L2-36 (L2-S46, L2-S18) — a return from the end to the opening, and closure at the end, declared rather than
>   assumed.** A repeat junction that L1 publishes from notated repeats and endings closes a loop in the pair terms
>   (L2-S46; L0/L1 S-27, S-42); a piece with no notated return has no adjacency from its last span to its first, and the
>   principal reading is decided over the whole sequence by no ending rule (L2-S18). One published account of a system
>   analysing jazz chord sequences, from chord symbols that L0/L1 S-2 bars as evidence here, holds that the end of a
>   sequence implicitly turns back to its beginning and that this must be represented explicitly, its example being an
>   opening C read as I of C major only when the closing G7 is joined to it; the same account sets beside it a classical
>   assumption that endings resolve in the main tonality. Neither is measured there, and how our reading behaves on
>   such a piece is not examined. Whether an unnotated return may be declared for a piece, by what and at which layer
>   (L1's junction list or an input declaration), and whether an expected closure ever enters as evidence, is not
>   stated (research row N-113; the carried clause on segno and coda signs beside L2-S46 is the notated case).

Owed as sorting work, not ruled here: N-113's row (line 7130 of the sorting file) says "not traced: Mouton and Pachet
1995 not read"; the held page text has now been read at pages 6 and 7, and the row's trace column and reason are
corrected with former wordings kept.

**Algorithm:** none. This files documentation only: one open question. The method currently decided is the one §3 of
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` states, with chapters 1 to 3 of the measurement-design
specification ratified: L2 works in notated order; only junctions L1 publishes from notated repeats and endings give a
span more than one predecessor, closing a loop in the pair terms (L2-S46); without a notated return there is no
adjacency from a piece's end to its start; the principal reading is decided by the candidate score over the whole
sequence with no ending rule (L2-S18); no key for the whole piece is published (OQ-L2-33).

*Provenance:* the surface and its check delivered in chat at about 22:26 and 22:27 on 2026-12-10, resting on
`C:\s\ms-antigravity\reading_pass\extracts\mouton-pachet-1995.md` line 5, the paper's page text
`C:\s\ms-antigravity\all_extracted\mouton-pachet-1995_extract.txt` (pages 6 and 7), L2-S18 (lines 768 to 809), L2-S46
with its entries (lines 2050 to 2102), the note beside OQ-L2-8 (lines 2398 to 2402) and the principle beside L2-S6
(line 385) of `cowork_derived_specification_l2_2026_10_10.md`, S-2 (lines 203 to 206), S-27 (lines 805 to 810), S-42
(lines 1222 to 1235) and OQ-9 (lines 1731 to 1737) of `cowork_derived_specification_l0_l1_2026_09_03.md`, read at the
files, and N-113's row (line 7130 of the sorting file).

## 2026-12-10, 22:33: an elaboration whose expected resolution never sounds (N-227, filed as an open question)

The surface delivered in chat at about 22:31 by the Cowork sitting started 2026-12-10 22:29 on
`records/cowork/progress.md` ("Who does what", item 1): N-227 of `reading_pass/research_sorting.md`, class New question
[reading]. Noden-Skinner 1984, read at its held page text (page 3 per `reading_pass/extracts/noden-skinner-1984-tonal-
ambiguity-in-the-opening-measures-of-selected-works-by-chopin.md`), hears the F of the sounded F-major first-inversion
chord (VI6) in the A-minor Mazurka, Op. 17 No. 4, as an appoggiatura to E whose resolution never sounds, the piece
ending on it; footnote 4 names Thomson 1983 for a different reading of the same Mazurka; nothing is measured. L2-S8
defines the appoggiatura as leapt to and left by step and the unclassified elaboration as a note foreign to the chord
that fits no named relation. A, file it as OQ-L2-37 in the L2 specification's §4 beside L2-S8 and its premise, naming
OQ-L2-13; B, nothing written. Cowork recommended A. In the next turn (about 22:32) the surface was checked against its
sources and four points corrected: "I searched the L2 specification" was the row's search, now run by this sitting
(no "implied", "unresolved", "never sound", "does not resolve"; "resolution" three times, none about a single note's
resolution; "not sound" five times, none about a resolution); L2-S10 (lines 497 to 500), missed, admits a chord whose
root or third does not sound, so the A-minor reading is admissible; "the F gets the unclassified elaboration" narrowed
to what the definitions settle (not an appoggiatura; whether another named relation such as pedal point fits depends
on voice leading in Examples 1 to 4, not viewed); the rivals citation widened from L2-S15 alone to L2-S15's carried
charter wording and L2-S40. The row's two readings became three (the chord-tone reading of the sounded VI6 added).
None changed the alternatives; then the question was put.

**The user's words:** *"A"*

**What is ruled:** A, with the corrected wording, written in the L2 specification's §4 after OQ-L2-36:

> - **OQ-L2-37 (L2-S8, L2-S10; OQ-L2-13) — an elaboration whose expected resolution never sounds.** L2-S8 defines the
>   appoggiatura as leapt to and left by step and the unclassified elaboration as a note the reading finds foreign to
>   the chord that fits no named relation; L2-S10 admits a chord whose root or third does not sound, but no statement
>   names a resolution that is implied and never sounded. One published and attributed reading (Noden-Skinner 1984, the
>   A-minor Mazurka, Op. 17 No. 4, with a different reading of the same piece by Thomson 1983) hears the F of a sounded
>   F-major first-inversion chord as an appoggiatura to E that never arrives, the piece ending on it. Three readings
>   of such a note are open: an appoggiatura whose resolution is implied; a note foreign to the A-minor chord under
>   another named relation or the unclassified one; a chord tone of the sounded chord. Which our reading takes, and
>   whether an implied, unsounded resolution may ever count, is not stated; how our reading behaves on the passage is
>   not examined, and how often the unclassified elaboration fires is unknown (OQ-L2-13).

Owed as sorting work, not ruled here: N-227's row (line 7552 of the sorting file) names two readings and says "not
traced: Noden-Skinner 1984 not read"; the paper was read whole at the object for our extract and its page text has
now been read at page 3; the row's reason (three readings, L2-S10 named) and trace column are corrected with former
wordings kept.

**Algorithm:** none. This files documentation only: one open question. The method currently decided: a span's chord is
chosen among rivals by the candidate score and published with the rivals' mass (L2-S15, L2-S40); a chord is admissible
without a sounding root or third (L2-S10); an event is a chord tone only if its spelled pitch class is a chord member
(L2-S10); a foreign note gets one of the eight relations of L2-S8, the appoggiatura only if leapt to and left by step,
the unclassified elaboration if it fits none; elaborations are learned and graded only through the chord labels
(OQ-L2-13's interim). Which rival our score prefers on this passage is not traced.

*Provenance:* the surface and its check delivered in chat at about 22:31 and 22:32 on 2026-12-10, resting on
`C:\s\ms-antigravity\reading_pass\extracts\noden-skinner-1984-tonal-ambiguity.md` lines 5 and 7, the paper's page text
`C:\s\ms-antigravity\all_extracted\Tonal Ambiguity in the Opening Measures of Selected Works by Chopin - College Music
Symposium_extract.txt` (lines 70 to 79 and 156), our extract named above, L2-S8 (lines 429 to 467), L2-S10 (lines 497
to 512), L2-S15 (lines 664 to 668), L2-S40 (lines 1750 to 1754) and OQ-L2-13 (lines 2437 to 2450) of
`cowork_derived_specification_l2_2026_10_10.md`, read at the file, and N-227's row (line 7552 of the sorting file).

## 2026-12-10, 22:44: whether the charter's DP-A binds every method (P-GNN0 (b), the DP-A question)

The surface delivered in chat at about 22:39 by the Cowork sitting started 2026-12-10 22:35 on
`records/cowork/progress.md` ("Who does what", item 1): P-GNN0 (b) of `reading_pass/research_sorting.md`, the question
whether the design point DP-A (`FRAMEWORK.md` §9, lines 1093 to 1105, *"Divide the deciding by published field … CHOSEN:
no"*) is a product-wide rule binding every method or a design statement of our method, which `FRAMEWORK.md` §8.7
(line 1003: each method is bound by the product-wide rules and the guiding principles, *"and not by another method's
own design statements"*) leaves to be settled per design point; the ruling of 16:47 answered it for "Spelling is
given, not inferred" and "Meter is given" only. The research's P-GNN0 predicts the label's parts as separate outputs
and requires a passage decoder that makes them consistent (`C:\s\ms-antigravity\PHASE6_PROSPECTIVE_PATH_CARDS_2026_11_19.md`
lines 89 to 100; deferred, `PHASE6_LEGAL_ASSEMBLY_GRAPH.md` line 108). A, a product-wide rule: P-GNN0 (b) and L2-05 (b)
stay research lines beside DP-A, P-GNN0 (a), L2-17 and BS-5 (a) are withdrawn from §8.7, and the charter gets a
sentence, its wording to be ruled. B, a design statement of our method: P-GNN0 (b) and L2-05 (b) are listed in §8.7 as
candidate parallel methods, not admitted, DP-A unchanged. Cowork recommended B. In the next turn (about 22:41) the
surface was checked against its sources and four points corrected: the evidence under A was misstated (DP-A's later
systems did add reconciling machinery and gained from it, .462 to .491 and .762 to .859; P-GNN0's decoder is that kind of
machinery, and nothing in our record measures such a system against deciding the reading whole [reading]), so B rests on
§8.7 and the objective, not on evidence for P-GNN0; the publication contract of condition (i) is the charter's L2
"Publishes" list (lines 549 to 553), not L2-S1 and L2-S27, and it fixes the published fields, not their agreement;
BS-5 (a) (line 827 of the sorting file) was missed among the rows A would withdraw; the row's search re-run (the rulings
log names DP-A nowhere). None changed the alternatives; then the question was put.

**The user's words:** *"b"*

**What is ruled:** B. DP-A is a design statement of our current method, not a product-wide rule. A parallel method that
decides the published fields by separate deciders is a candidate under §8.7, bound by the L2 publication contract under
condition (i). P-GNN0 (b) and L2-05 (b) are listed in §8.7's paragraph as candidate parallel methods, not admitted; DP-A's
text is unchanged; the research line beside DP-A stands as the edit list writes it.

Owed as sorting work, not ruled here: P-GNN0 (b)'s row (line 451 of the sorting file) still reads "unless DP-A binds it"
and "this question stays open"; its hand decision (`reading_pass/research_edit_list_hand_decisions.tsv`, line 12) calls the
question pending. Both are corrected, former wordings kept, and the edit list regenerated.

**Algorithm:** none. This files and amends documentation only: the status of one charter design point and the list in
which research rows stand. The method currently decided: L2 decides the partition into spans, each span's tonality, its
chord and each note's role in one reading, the search's unit being the whole reading (L2-S1); the chord is decided whole,
as degree, quality, figure and applied target read against the tonality, with no chord symbol published (L2-S27). It is
the only method the specification states (§8.7).

*Provenance:* the surface and its check delivered in chat at about 22:39 and 22:41 on 2026-12-10, resting on
`FRAMEWORK.md` lines 549 to 553, 1003 and 1093 to 1105, read at the file; L2-S1 (lines 120 to 140) and L2-S27 (lines
1179 to 1196) of `cowork_derived_specification_l2_2026_10_10.md`; the research files named above; the rows P-GNN0 (b),
L2-05 (b), L2-17 and BS-5 (a) in the sorting file at SHA-256 `983b6a72d8cbba58…`; and the hand decisions at
`cfa985040d93ece6…`.

## 2026-12-10, 22:54: whether the charter's DP-E binds every method (N-83 (b), the DP-E question)

The surface delivered in chat at about 22:50 by the Cowork sitting started 2026-12-10 22:47 on
`records/cowork/progress.md` ("Who does what", item 1): N-83 (b) of `reading_pass/research_sorting.md` (line 4326), the
question whether the design point DP-E (`FRAMEWORK.md` §9, lines 1177 and 1178, *"CHOSEN: with the chords; a tonality
change is located at a harmonic boundary"*, its rival *"an independent tonality track changing anywhere"*) is a
product-wide rule binding every method or a design statement of our method, which `FRAMEWORK.md` §8.7 (line 1003)
leaves to be settled per design point. The research's N-83 (b) is Chew's geometric key-boundary search
(`C:\s\ms-antigravity\AUDIT_REPORT_047_Chew_2002.md`, lines 9, 10, 12, 22 and 32). The surface read DP-E in two halves
[reading]: where the tonality may change already binds every method through §8.7's condition (i) (lines 1023 to 1025)
and the charter's L2 "Publishes" list (lines 549 to 553: a partition into spans whose boundaries are a subset of L1's
change points, the tonality per span); what the question settles is whether "with the chords" binds every method. A,
a product-wide rule: N-83 (b) stays a published alternative beside DP-E, not in §8.7, and the charter gets a sentence,
its wording to be ruled. B, a design statement of our method: N-83 (b) is listed in §8.7 as a candidate parallel
method, not admitted, DP-E unchanged. Cowork recommended B. In the next turn (about 22:52) the surface was checked
against its sources and four points corrected: the earlier rulings are four design points in three rulings (16:47,
17:39 and 22:44), not "three"; the 4.6 and 1.8 point figures are named with Rocher et al. 2010 under L2-S20 only, DP-B
giving them rounded with no paper named; a change point is an onset or release of an *eligible* note (line 393), so
that Chew's onset boundaries are our change points holds only as a reading, eligibility not checked; and what
condition (ii) implies for the supplied number of key changes and the closure assumption is a reading. The search of
the sorting file and the edit list for "DP-E binds" and "unless DP-E" re-run: only N-83 (b)'s row and its re-check note
(line 14316). None changed the alternatives; then the question was put.

**The user's words:** *"B"*

**What is ruled:** B. DP-E is a design statement of our current method, not a product-wide rule. A parallel method
that decides the tonality apart from the chords is a candidate under §8.7, bound by the L2 publication contract under
condition (i), so that its tonality changes only at its own span boundaries, and by condition (ii). N-83 (b) is listed
in §8.7's paragraph as a candidate parallel method, not admitted; DP-E's text is unchanged; the research line beside
DP-E stands as the edit list writes it.

Owed as sorting work, not ruled here: N-83 (b)'s row (line 4326 of the sorting file) still reads "unless DP-E binds it"
and "this question stays open", and calls the search "DP-E's rejected rival", which holds only for its being decided
without the chords [reading]; its hand decision (`reading_pass/research_edit_list_hand_decisions.tsv`, line 60) calls
the question pending. Both are corrected, former wordings kept, and the edit list regenerated.

**Algorithm:** none. This files and amends documentation only: the status of one charter design point and the list in
which a research row stands. The method currently decided: L2 decides the partition into spans, each span's tonality,
its chord and each note's role in one reading (L2-S1); boundaries are L1's change points, decided together with the
tonality and the chord (L2-S11); each span has exactly one tonality, changing only at a span boundary (L2-S16); the
tonality terms read the chords the reading proposes and a recency-weighted account of the spelled scale degrees, not a
global pitch-class profile (L2-S20).

*Provenance:* the surface and its check delivered in chat at about 22:50 and 22:52 on 2026-12-10, resting on
`FRAMEWORK.md` lines 393, 549 to 553, 1003, 1023 to 1025, 1093 to 1112 and 1177 to 1178, read at the file; L2-S11,
L2-S14, L2-S16 and L2-S20 of `cowork_derived_specification_l2_2026_10_10.md`; the audit named above; the rows N-83, N-55
and L2-03 in the sorting file at SHA-256 `983b6a72d8cbba58…`; and the hand decisions at `cfa985040d93ece6…`.

## 2026-12-10, 23:02: whether the charter's DP-B binds every method (N-60 (b), the DP2 question)

The surface delivered in chat at about 22:56 by the Cowork sitting started 2026-12-10 22:55 on
`records/cowork/progress.md` ("Who does what", item 1): N-60 (b) of `reading_pass/research_sorting.md` (line 2797),
attached to "the question whether the charter's design point DP2 … binds a parallel method" (hand decisions, line 51).
The surface found that DP2 (`FRAMEWORK.md` line 2334) and §S4 (b) (line 2088) stand in Appendix B, the first-stage
draft, "NEVER EDITED AFTER STAGE TWO OPENED", and that the governing design point is the charter's DP-B (§9, lines 1107
to 1110, *"Divide by time scale: tonality first, then chord? … CHOSEN: no"*, its ground the measured 5-point tonality
and 2-point chord cost of separating them, and C36), so the question was put of DP-B. The research's N-60 (b) is Noland
and Sandler's 2006 hidden Markov model of key over ordered pairs of chords taken from hand-annotated transcriptions,
inversions collapsed to root position (`C:\s\ms-antigravity\AUDIT_REPORT_019_Noland_Sandler_KeyHMM_2006.md`, lines 38,
47, 48 and 166). The surface noted, as readings, that §8.6 (line 996) bars the hand-annotated chords as input and that
§8.7's condition (ii) bars a parallel method at L2 from reading our method's chords, so such a method would decide its
own chords first and then the tonality. A, a product-wide rule: N-60 (b) stays a published alternative beside DP-B, not
in §8.7, the charter gets a sentence, its wording to be ruled, and N-58 is looked at again. B, a design statement of our
method: N-60 (b) is listed in §8.7 as a candidate parallel method, not admitted, DP-B unchanged. Cowork recommended B.
In the next turn (about 22:59) the surface was checked against its sources and four points corrected: the earlier
rulings are five design points in four rulings (16:47 spelling and meter, 17:39 C-2, 22:44 DP-A, 22:54 DP-E), not 17:39
for meter; DP-B gives 5 and 2 rounded, the 4.6 and 1.8 points being L2-S20's, with Rocher et al. 2010, Table 5; DP2
itself names no paper, §S4 (b) (line 2089) names Noland and Sandler; "tested by measurement" is the user's position of
2026-10-07, not §8.7's text. DP15 (line 2398) was confirmed as DP-O's first-stage counterpart (line 1255); the searches
for "DP2" and "DP-B" in the sorting file, the edit list, the hand decisions and this log were re-run. None changed the
alternatives; then the question was put.

**The user's words:** *"B"*

**What is ruled:** B. DP-B is a design statement of our current method, not a product-wide rule. A parallel method
that decides the tonality after its own chords, or the chords after the tonality, is a candidate under §8.7, bound by
the product-wide rules (among them §8.6) and by §8.7's conditions. N-60 (b) is listed in §8.7's paragraph as a candidate
parallel method, not admitted; DP-B's text is unchanged; the research line beside DP-B stands.

Owed as sorting work, not ruled here: N-60 (b)'s row (line 2797 of the sorting file) still reads "unless DP2 binds it",
names DP2 and §S4 (b) where DP-B governs, and carries the pointer "as I-01 and I-02 (b) are", stale since 16:47; its
hand decision (line 51) calls the question pending. The edit list writes research lines into Appendix B, which is never
edited: under §S4 (b) (line 2088; N-58 and N-60 (b), hand decisions lines 50 and 88) and under DP15 (line 2398), whose
charter counterparts are DP-B and DP-O. All are corrected, former wordings kept, and the edit list regenerated.

**Algorithm:** none. This files and amends documentation only: the status of one charter design point and the list in
which a research row stands. The method currently decided: L2 decides the partition into spans, each span's tonality,
its chord and each note's role in one reading, the search's unit being the whole reading (L2-S1); where the boundaries
fall is decided together with the tonality, the chord and the assignments, never before the chord or after it (L2-S11);
each span has exactly one tonality, changing only at a span boundary (L2-S16); the tonality terms read the chords the
reading proposes and a recency-weighted account of the spelled scale degrees, not a global pitch-class profile (L2-S20).

*Provenance:* the surface and its check delivered in chat at about 22:56 and 22:59 on 2026-12-10, resting on
`FRAMEWORK.md` lines 996, 1003, 1023 to 1025, 1107 to 1110, 1255, 1853 to 1878, 2088 to 2097, 2334 to 2337 and 2398,
read at the file; L2-S1, L2-S11, L2-S16 and L2-S20 of `cowork_derived_specification_l2_2026_10_10.md`, read at the file;
the audit named above; the rows N-58 and N-60 in the sorting file at SHA-256 `983b6a72d8cbba58…`; the edit list's
lines 168 to 176 and 1689 to 1693; and the hand decisions at `cfa985040d93ece6…`.

## 2026-12-11, 09:05: the untracked files of the ms-antigravity repository committed and pushed

The question, put alone in chat at 08:46 on 2026-12-11 (progress file, "Next" item 3, its last sentence): should the
dispatch for Claude Code commit the three folders `academia_chat_2026_12_04`, `academia_chat_2026_12_09` and
`academia_chat_2026_12_09_2` in `C:\s\ms-antigravity` and push them to its own GitHub repository? The question noted
that 53 PDF files under `external_documents/` are untracked there too and were not part of it. Three questions of the
user's on what "untracked" means, and on the repository being a git repository of its own, were answered before he
ruled: untracked means git has never been told to record the file and keeps no copy or history of it; it says nothing
about whether the research has been read or used; the commit is made in the ms-antigravity repository and pushed to
`slimvince/ms-antigravity`, not to this repository.

**The user's words:** *"yes including what you say is untracked"*

**What is ruled:** the dispatch commits every untracked file of the ms-antigravity repository, the three folders
(183 files) and the 53 PDF files under `external_documents/` (236 files in all, counted by `git ls-files --others
--exclude-standard` in that repository on 2026-12-11), in one commit there, and pushes it to its remote's `main`.
Nothing tracked there is changed.

**Algorithm:** none. This files records of the external research in its own repository; no specification text and no
method is touched.

*Provenance:* the question and the user's answer in chat on 2026-12-11 between 08:46 and 09:05; the ms-antigravity
repository's file list read on the user's computer by the Cowork session started 08:46 that day.

## 2026-12-11, 10:40: an error known for certain in the ground truth is corrected in our copy of the corpus files only

The question, put in chat from 10:17 on 2026-12-11: finding 3 of the chapter 4 desk simulation
(`records/cowork/measurement_design_ch4/desk_simulation_2026_12_11.md` §5): chorale 003's BCMH spine sets E minor at
bar 5 and has no key token for the return to A minor at bar 7, so its labels from bar 7 name chords in E minor that do
not sound. The Cowork side first proposed counting such passages in the main figures with a second, diagnostic figure
without them, flagged by a rule of ours; the user rejected that, and the Cowork side then wrongly said convention 1
would need amending.

**The user's words:** *"Of course we cannot find errors in ground truth."* (10:35); *"IFF we KNOW for certain there is
an error in the ground truth we use for testing and tuning - then we could correct our copy of ground truth."* (10:38);
*"I an NOT saying we fix errors somewhere in our method/code/spec/implementation. Ideally - like if the annotators
published a correction we would simply swap "files". IFF we know for sure that there is a correction to be made we
would apply it in our copy of ground truth - and our implementation would not know (could not tell that we have
corrected it)."* (10:40)

**What is ruled:** no rule of ours flags or discounts passages of a ground-truth annotation inside a measurement; a
difference between two annotations counts as disagreement, whatever its cause. Only where an error is known for certain
is our copy of the corpus file corrected, as a publisher's corrected file would be swapped in; the method, the
specifications and the implementation are unchanged and cannot tell. This fits M-S9 (b) of
`cowork_derived_specification_measurement_design_2026_12_09.md` as ratified (differences from the release recorded with
the measurement); each such correction is one recorded, revertible change put to the user (#14).

**Algorithm:** none. No documentation is amended by this ruling, and no measurement method changes.

*Provenance:* the chat of 2026-12-11 between 10:17 and 10:40; the desk simulation file named above (not in git when
ruled); M-S9 (b) read at the specification file at commit `027dad960f`.

## 2026-12-11, 10:41: how an error is known for certain is settled case by case

The question, raised by the user at 10:41 after the entry above: how the correct answer is known when something in a
ground-truth file looks wrong.

**The user's words:** *"The question remains - how can we know the "correct" answer if we happen to find something
"fishy"? Let us leave that to the actual cases when/if the appear."*

**What is ruled:** no general rule for establishing that an error is certain is written now; it is settled for each
case when one arises. Chapter 4 of the measurement design carries no such rule.

**Algorithm:** none. Procedure only.

*Provenance:* the chat of 2026-12-11 at 10:41.

## 2026-12-11, 11:30: the ceiling's basis is a stated combination, each pair in a fixed role (M-S34, alternative C)

The question, put in chat at 11:29 on 2026-12-11 after the decision surface
`ratification_surfaces/cowork_measurement_design_chapter4_ceiling_basis_surface_2026_12_11.md` had been put at about
11:28: which basis the ceiling of chapter 4 of `cowork_derived_specification_measurement_design_2026_12_09.md` uses
(statement M-S34). A: TAVERN's two encoders only (true annotator agreement, on classical piano variations). B: the
chorale pairs only (*When in Rome*'s native analyses against BCMH's own spines; between-tradition agreement of unknown
independence, a proxy). C: a stated combination, each pair in a fixed role, no figure standing in for another.

**The user's words:** *"C"*

**What is ruled:** alternative C. (1) The chorale pairs give the ceiling the analysis's chorale figures are read
against, declared as between-tradition agreement of unknown independence. (2) TAVERN's two encoders give true annotator
agreement on classical piano music, published as its own figure and declared off-repertoire. (3) The Mozart sonata
pairs (DCML against Tymoczko's native analyses) and the Beethoven sonata pairs (BPS against DCML) are graded the same
way; set beside (2), they give a measured size for how far between-tradition agreement falls short of true annotator
agreement on classical piano music, published as a reading aid to (1) and never applied to it as a correction. M-S34's
*Status* in chapter 4 is set to this ruling.

**Algorithm:** none. This decides a part of the measurement method in the measurement-design specification; the
analysis's method (the five specification files at the blobs of commit `f1787735cb…`) is unchanged.

*Provenance:* the chat of 2026-12-11 between 11:13 and 11:30; the surface named above; chapter 4 as written by the
Cowork session started 11:13 (not in git when ruled).

## 2026-12-11, 12:31: RomanText's `||` is read per source, by its place in the line (amended M-S3 (e), alternative A)

The question, put in chat at about 12:29 on 2026-12-11 as question 1 of the surface
`ratification_surfaces/cowork_measurement_design_chapter4_ratification_surface_2026_12_11.md` (delivered for reading at
about 12:25): how the measurement reads RomanText's `||` mark (the amended wording of M-S3 (e) proposed in §C4.3 of
`cowork_derived_specification_measurement_design_2026_12_09.md`). A: pinned per source, with the default rule by place
in the line (between two numerals with the new key's token before the second, part of a pivot; before a beat token or at
the end of a measure's line, a phrase boundary; at any other place, the source's pinned rule). B: keep the ratified
wording, pinned per corpus. C: pinned per source with no default rule.

**The user's words:** *"A"*

**What is ruled:** alternative A. The amended wording of M-S3 (e) in §C4.3 is adopted as proposed, to be written into
chapter 1 when chapter 4 is ratified (question 4 of the same surface).

**Algorithm:** none. This amends how the measurement reads the human annotation; the analysis's method (the five
specification files at the blobs of commit `f1787735cb…`) is unchanged. It decides which human marks are pivots, so how
a pivot is credited (question 2 of the same surface) applies at the places it picks out.

*Provenance:* the chat of 2026-12-11 from 12:00; the surface named above; chapter 4 as corrected by the Cowork session
started 12:00 (not in git when ruled).

## 2026-12-11, 12:33: a human pivot chord is credited with either of its two written readings on the whole label (amended M-S28 (f), alternative B)

The question, put in chat at about 12:32 on 2026-12-11 as question 2 of the surface
`ratification_surfaces/cowork_measurement_design_chapter4_ratification_surface_2026_12_11.md`: how a human pivot chord
(one chord written in two keys at once) is credited under the amended wording of M-S28 (f) proposed in §C4.3 of
`cowork_derived_specification_measurement_design_2026_12_09.md`. A: amended, the widening of M-S15 (a) on the local-key
share only, so that the whole label is credited only at the main reading (the new key, named in advance). B: amended,
the widening reaching every share the two readings differ on, the whole label included, so that either written reading
is credited. C: the ratified wording kept, side-by-side pivots not recognised.

**The user's words:** *"B"*

**What is ruled:** alternative B. At a pivot's span, the acceptable share credits either of the two written readings,
each with its own key, on every share on which they differ, the local-key share and the whole label among them. The
strict share still grades against the main reading (the new key). §C4.3's amended M-S28 (f) is worded so, to be written
into chapter 3 when chapter 4 is ratified (question 4 of the same surface).

**Algorithm:** bears on the algorithm as the specification defines it. No ratified wording of the analysis changes
(L2-S19 still publishes a pivot as one span with one tonality and the other reading as a rival), but chapter 2 fits L2's
combination weights to the acceptable share of the whole label (M-S20 (a)), so this decides that the fit is pushed
towards neither of the two written readings at a pivot. The decided method is otherwise the five specification files at
the blobs of commit `f1787735cb…`.

*Provenance:* the chat of 2026-12-11 from 12:00; the surface named above; chapter 4 as corrected by the Cowork session
started 12:00 (not in git when ruled).

## 2026-12-11, 12:38: no residual is called irreducible on the strength of agreement with one annotator (M-S38 (c), alternative A)

The question, put in chat at about 12:35 on 2026-12-11 as question 3 of the surface
`ratification_surfaces/cowork_measurement_design_chapter4_ratification_surface_2026_12_11.md`, in the short form:
whether M-S38 (c) of chapter 4 of `cowork_derived_specification_measurement_design_2026_12_09.md` narrows what principle
#21 and M-S10 expect. A: narrow as derived; a residual inside the ceiling is called not distinguishable from annotator
disagreement, never irreducible. B: allow "irreducible" against a ceiling between two independent annotators on the
same music.

**The user's words:** *"A"*

**What is ruled:** alternative A. M-S38 (c) stands as derived: no residual is called irreducible on the strength of
agreement with one annotator; a residual inside the ceiling is called not distinguishable from annotator disagreement.
This is a declared narrowing of what #21 and M-S10 expect; neither text is amended by this ruling.

**Algorithm:** none. This decides how measured results are read in the measurement-design specification; the
analysis's method (the five specification files at the blobs of commit `f1787735cb…`) is unchanged.

*Provenance:* the chat of 2026-12-11 from 12:00; the surface named above; chapter 4 as corrected by the Cowork session
started 12:00 (not in git when ruled).

## 2026-12-11, 12:39: ratification of chapter 4 of the measurement-design specification (the ceiling)

The question, put in plain text as question 4 of the ratification surface
`ratification_surfaces/cowork_measurement_design_chapter4_ratification_surface_2026_12_11.md`: A, ratify chapter 4 of
`cowork_derived_specification_measurement_design_2026_12_09.md` as corrected after its two fresh-reader checks, with the
rulings of 12:31, 12:33 and 12:38; B, ratify with named statements held back; or C, do not ratify and re-derive. Cowork
recommended A.

**The user's words:** *"A"*

**What is ruled:** A. Chapter 4 is ratified: statements M-S31 to M-S39 as written, M-S34 as ruled at 11:30 and M-S38 (c)
as ruled at 12:38; the five new terms of §C4.1, to be moved to §0; the open questions OQ-M6 to OQ-M8 and the answer to
OQ-M5 (M-S39); the ten comparison findings of §C4.5 and the audit question A12, for the audit phase; and the check record
of §C4.6. With it, the amended wordings of §C4.3 are adopted for the ratified chapters: M-S3 (e) as ruled at 12:31
(chapter 1), M-S28 (f) as ruled at 12:33 (chapter 3), §0's row *pivot* and the last sentence of M-S30 (a), each in the
exact words §C4.3 gives. Those four, and the move of the five terms, enter the file by an edit list applied by Claude
Code (the standing file §2 item 1). Two points stand as the record settles them, with no choice put: the chorales'
reference side is *When in Rome*'s native analysis (M-S33 (a)); a between-tradition ceiling supports no verdict before
OI-179's proxy premise is validated (M-S38 (e)). Chapter 5 may now be designed on chapters 1 to 4.

**Algorithm:** none of the analysis beyond the ruling of 12:33, which decides, through M-S20 (a), that L2's combination
weights are pushed towards neither written reading at a human pivot chord, without changing any ratified wording of the
analysis. No running measurement tool, gate, committed reference or ruled convention changes now. The method currently
decided is the one the standing file's section 3 states (the five specification files at the blobs of commit
`f1787735cb…`), with the rulings of 2026-12-09, 21:55 and 2026-12-11, 12:33.

*Provenance:* the ratification surface named above (a hand-written surface) and chapter 4 of the specification file,
corrected by the Cowork sitting started 12:00; neither is yet in git.

## 2026-12-11, 12:45: correction to the entry of 12:39 (the number of chapter 4's new terms)

Not a ruling of the user's: a correction under the header's rule that an earlier entry is never edited. The entry of
2026-12-11, 12:39 says "the five new terms of §C4.1" and "the move of the five terms". §C4.1 of
`cowork_derived_specification_measurement_design_2026_12_09.md` holds six rows of terms (pair; reference side, compared
side; true annotator agreement; between-tradition agreement; source; phrase boundary) [checked at the file]. The count
was written without being derived, by the Cowork session started 12:00, in the ratification surface and in the question
put in chat as well. What is ratified is the terms as §C4.1 lists them; the count changes nothing ruled.

**Algorithm:** none.

*Provenance:* the entry of 12:39; §C4.1 of the specification file named above (not in git).

## 2026-12-11, 17:38: question 1 of the chapter 5 ratification surface (bass notes with no written figure, M-S43 (b))

The question, put in plain text as question 1 of
`ratification_surfaces/cowork_measurement_design_chapter5_portion1_ratification_surface_2026_12_11.md`: A, leave a
bass note with no written figure outside the graded duration of the figured-bass shares and publish its duration per
piece and per corpus; B, read every unfigured bass note as 5/3; or C, as A, with a side share over unfigured bass notes
read as 5/3, marked as resting on a rule of ours. Cowork recommended A.

**The user's words:** *"A"*

**What is ruled:** A. M-S43 (b) of `cowork_derived_specification_measurement_design_2026_12_09.md` stands as derived:
an unfigured bass note is outside the graded duration (read under M-S16 (c)), its duration published; the measurement
supplies no figure there. Applied to M-S43 (b), its *Status* and its *Falsifier* in the specification file, each former
wording kept where the file keeps one. No ratified rule of chapters 1 to 4 is amended.

**Algorithm:** none of the analysis. The ruling decides which stretches the figured-bass shares are taken over; those
shares can stop the adoption of fitted weights only if the widening of M-S20 (b) is ratified under question 3. The
method currently decided is the one the standing file's section 3 states (the five specification files at the blobs of
commit `f1787735cb…`), with the rulings of 2026-12-09, 21:55 and 2026-12-11, 12:33.

*Provenance:* the chat of 2026-12-11 from 17:31; the surface named above, as checked and corrected by the Cowork
session started 17:31; chapter 5 of the specification file (neither yet in git).

## 2026-12-11, 17:39: question 2 of the chapter 5 ratification surface (grading against the labels' marks under OQ-L2-13's interim, M-S44 (f))

The question, put in plain text as question 2 of
`ratification_surfaces/cowork_measurement_design_chapter5_portion1_ratification_surface_2026_12_11.md`: which reading of
the interim ruled for OQ-L2-13 on 2026-10-05 (Ruling 3 of `cowork_rulings_2026_10_05_l2_fit_sitting.md`) holds for
grading the analysis's elaboration assignments against the marks annotators write. A, the first reading (marks written
in the chord labels are grading "through the chord labels", so M-S45 and M-S46 stand against DCML; RomanText `Pedal:`
lines, written outside the labels, are not graded); B, the first reading, and the interim widened to RomanText pedal
lines; C, the second reading (the assignments graded only by what they do to the chord; M-S45 and M-S46 do not stand).
Cowork recommended B.

**The user's words:** *"B"*

**What is ruled:** B. The first reading of the interim holds: grading the analysis's assignments against the DCML
changes and pedal marks and against RomanText's bracketed notes, `V54` and `9` figures is grading through the chord
labels. The interim's grading half is widened to RomanText's `Pedal:` lines; its rule for the fit (*"any counted table
touching chord tones and elaborations is counted from roles derived from the chord labels"*) is unchanged, and
OQ-L2-13 stays open. M-S45 and M-S46 stand as written. Applied in
`cowork_derived_specification_measurement_design_2026_12_09.md` to M-S44 (f), the *Status* lines of M-S44, M-S45 and
M-S46, and the chapter's banner, each former wording kept. **Owed to the next dispatch:** one sentence beneath OQ-L2-13
in `cowork_derived_specification_l2_2026_10_10.md`, after the interim's quotation, recording that on 2026-12-11, 17:39
the user widened the interim's grading half to RomanText `Pedal:` lines (M-S44 (f) of the measurement-design
specification), its rule for the fit unchanged.

**Algorithm:** no ratified statement of the analysis's algorithm changes, and the fit's objective and the interim's
rule for the fit are unchanged. The ruling decides that M-S45 and M-S46 exist, so their values can stop the adoption of
fitted weights if the widening of M-S20 (b) is ratified under question 3. The method currently decided is the one the
standing file's section 3 states (the five specification files at the blobs of commit `f1787735cb…`), with the
rulings of 2026-12-09, 21:55 and 2026-12-11, 12:33.

*Provenance:* the chat of 2026-12-11 from 17:31; the surface named above, as checked and corrected by the Cowork
session started 17:31; chapter 5 of the specification file (neither yet in git).

## 2026-12-11, 17:40: ratification of chapter 5's first portion and the elaborations (question 3 of the surface)

The question, put in plain text as question 3 of
`ratification_surfaces/cowork_measurement_design_chapter5_portion1_ratification_surface_2026_12_11.md`: A, ratify §C5.1
to §C5.12 of `cowork_derived_specification_measurement_design_2026_12_09.md` as checked and corrected, with the rulings
of 17:38 and 17:39 and with the named rules and readings; B, ratify without the widening of M-S20 (b); C, ratify the
first portion only and hold the elaborations for another check; D, do not ratify. Cowork recommended A.

**The user's words:** *"A"*

**What is ratified:** A. Statements M-S40 to M-S46 as written, M-S43 (b) as ruled at 17:38 and M-S44 (f) as ruled at
17:39; the new terms of §C5.1 and §C5.7, to be moved to §0; the open questions OQ-M9 to OQ-M12; the comparisons of
§C5.4 and §C5.10 and the audit questions of §C5.5 and §C5.11, for the audit phase; the census scripts and outputs in
`records/cowork/measurement_design_ch5/`; and the check records of §C5.6 and §C5.12. With it, named in the surface and
ratified with the chapter: the widening of M-S20 (b) (the chapter's banner: every agreement value of chapter 5 that
carries an uncertainty range is reported for a fitted model, and a fall beyond its uncertainty stops the adoption of
fitted weights; durations, classes and tables stop nothing); the widening of M-S15 (b) at a cadential six-four and the
choice among readings (both M-S45 (f)); the refinement of M-S11 (M-S45 (c)); and the readings the surface lists in
question 3 (M-S41 (c) and (d), M-S42 (c), M-S43 (d), M-S44 (d), M-S45 (a), (b), (c) and (h), M-S46 (c)). Carried, not
decided: OQ-M9 to OQ-M12, the audit questions, the readings left to each corpus's reader, and the two wording matters
the surface names. Applied to the two status banners of chapter 5, each former wording kept; the move of the terms to
§0 enters the file by an edit list applied by Claude Code (the standing file §2 item 1). Chapter 5's second portion may
now be designed on chapters 1 to 4 and this portion.

**Algorithm:** no ratified statement of the analysis's algorithm changes, and nothing is added to what L2's fit aims at
(M-S20 (a)). The widening of M-S20 (b) bears on the method through which fitted weights are adopted; recorded in the
standing file's §3. No running measurement tool, gate, committed reference or ruled convention changes now. The method
currently decided is the one the standing file's section 3 states (the five specification files at the blobs of
commit `f1787735cb…`), with the rulings of 2026-12-09, 21:55, 2026-12-11, 12:33 and this one.

*Provenance:* the chat of 2026-12-11 from 17:31; the surface named above, as checked and corrected by the Cowork
session started 17:31; chapter 5 of the specification file (neither yet in git).

## 2026-12-11, 19:32: OQ-M13, which instant L3 publishes as a phrase end

The question, put in plain text after a decision surface given in the chat (the Cowork session started 19:01): A, the
onset of the phrase's last slice, with one added rule that at an elided boundary the closing phrase's end is the elided
position, M-S47 standing as written; or B, the end edge of the phrase's unit, with L3-S10's arrival reworded, L3-S11 as
the elision's own rule and L3-S10's defense sentence on exemplar 3 corrected, M-S47 (a), (b), (e) and (h) re-derived.
Either an L3 act; neither changes the units L3 decides. Cowork recommended A.

**The user's words:** *"A"*

**What is ruled:** A. L3 publishes as a phrase end the onset of the phrase's last slice (L3's terms table: a slice is
the half-open stretch between consecutive change points); at an elided boundary (L3-S11) the closing phrase's end is the
elided position, which is also the arrival of its cadence and the beginning of the next phrase. M-S47 of the
measurement-design specification stands as written for the onset, and OQ-M13 is answered. The L3 act this calls for
amends L3's terms table (the *Phrase end* entry), L3-S10 (its first two sentences) and L3-S11 (the added rule); its
exact wordings are not adopted by this ruling and are to be put to the user with the ratification of chapter 5's second
portion, then entered by edit list with that portion's (the standing file §2 items 1 and 5). Optional, documentation
only, to be put with it: L3-S8's *"candidate phrase ends"* read as candidate unit boundaries.

**Algorithm:** yes, as L3's specification defines it: the ruling fixes which instant L3 publishes as a phrase end, which
L3's text left open, and fixes it at elided boundaries, where L3-S10 and L3-S11 as written disagreed. It changes no
unit L3 decides, no candidate set, no rival or mass, and no arrival L3-S10's defense places. Until the edit list is
applied, the currently decided L3 text is the one the standing file's section 3 names (the five specification files at
the blobs of commit `f1787735cb…`), read with this ruling.

*Provenance:* the chat of 2026-12-11 from 19:01; the decision surface given there, resting on M-S47's premise and
OQ-M13 in §C5.14 and §C5.15 of `cowork_derived_specification_measurement_design_2026_12_09.md` (not yet in git) and
on the L3 specification at commit `e1e3793935`.

## 2026-12-11, 21:01: the wordings of OQ-M13's L3 act (question 1 of chapter 5's second-portion surface)

The question, put in plain text as question 1 of
`ratification_surfaces/cowork_measurement_design_chapter5_portion2_ratification_surface_2026_12_11.md` (§1): A, keep
the words *"last moment"* in L3 and define them as the phrase end; or B, as A but also reword L3-S10's third sentence so
that *"last moment"* leaves L3's text. Both write the instant ruled at 19:32, amend the terms table, L3-S10's first and
second sentences and L3-S11, add a clause to L3-S11's falsifier (beyond the places the 19:32 ruling named, offered as
separable), and reword L3-S8 and L3-S9 (documentation only). Put in the same message, against the one-decision-per-turn
rule: whether the falsifier clause stays or is dropped. Cowork recommended B.

**The user's words:** *"B"*

**What is ruled:** B. The second part of the message was not answered separately; B as the surface words it includes
the falsifier clause, and the surface says the clause stays unless the user drops it, so it is recorded as included;
the user may drop it before the edit list is applied. The adopted wordings, for the edit list (each former wording kept
in the L3 file's *(was: …)* form):
- **Terms table, *Phrase end*:** *"The position in the record at which L3 publishes the end of a phrase as L3 decides
  it: the start of the phrase's last slice (a change point, or the working span's start edge), except at an elided
  phrase boundary, where it is the elided position (L3-S10, L3-S11)."*
- **L3-S10, first sentence:** *"A phrase end and its cadential arrival are published as two positions, which may
  coincide; at an elided boundary they are the one position of L3-S11."*
- **L3-S10, second sentence:** *"The phrase end is the start of the last slice of the phrase as L3 decides it, except
  at an elided boundary, where it is the elided position (L3-S11)."*
- **L3-S10, third sentence:** *"The cadential arrival is the start of the L2 harmonic span that sounds at the phrase
  end, when that span completes a cadential progression."*
- **L3-S11, added after its last sentence:** *"That position, the boundary the phrase model decided, is also the closing
  phrase's end (L3-S10), not the start of that phrase's last slice."*
- **L3-S11's falsifier:** the observable becomes *"grouping units and published phrase ends at an elided cadence"*; the
  decision rule gains, after *"or if the closing phrase loses its cadence"*, *", or if, in a reading that marks the
  boundary elided, the closing phrase's end is published at any position other than the elided one"*.
- **L3-S8:** *"Every change point and both span edges are candidate phrase ends."* becomes *"Every change point and both
  span edges are candidate boundaries of the partition's units, and the end of each phrase is fixed by the boundary that
  closes it, as L3-S10 states."*
- **L3-S9, its opening:** *"The evidence bearing on a phrase end at a candidate position p falls into five families."*
  becomes *"The evidence bearing on a candidate unit boundary at position p, and so on the end of the phrase that
  boundary would close (L3-S10), falls into five families."*

The word *"start"* stands for the 19:32 ruling's *"onset"*: the same instant, worded so as not to collide with L3's
defined *onset* (an event's beginning). The quotation of the 2026-11-02 ruling below L3-S8 stays as it is.

**Algorithm:** yes, as L3's specification defines it, and only as ruled at 19:32: these words put into L3's text the
instant that ruling fixed; they change no unit, candidate set, rival or mass L3 decides. The L3-S8 and L3-S9 rewordings
are documentation only. Not decided here: OQ-M18 (which unit a trailing rest belongs to) and OQ-M19 (where L3-S9's
phrase-length term is measured from). Until the edit list is applied, the currently decided L3 text is the one the
standing file's section 3 names (the five specification files at the blobs of commit `f1787735cb…`), read with the
ruling of 19:32 and this one.

*Provenance:* the chat of 2026-12-11 from 20:34; the surface named above, as checked by a fresh reader and corrected
(not yet in git); the L3 specification at commit `e1e3793935`.

## 2026-12-11, 21:05: which of the analysis's cadence types is compared with DCML's (M-S49 (e); question 2 of chapter 5's second-portion surface)

The question, put in plain text as question 2 of
`ratification_surfaces/cowork_measurement_design_chapter5_portion2_ratification_surface_2026_12_11.md` (§2): way 1,
declare a DCML cadence vocabulary at L3 beside the three declared now and compare types by identity, way 3 holding
until it is applied; way 2, map each declared vocabulary's types onto DCML's six by a fixed table in the
measurement-design specification; way 3, grade the cadence's place only, the types published beside each matched pair
as counts, with no type share. Cowork recommended way 1, with way 3 until it is applied.

**The user's words:** *"1"*

**What is ruled:** way 1. L3 is to declare a fourth cadence vocabulary, DCML's, its six types (PAC, IAC, HC, DC, EC,
PC) written from the DCML reference as functions of L3-S16's features under rules R1 to R6, named with its vocabulary
(R1); the type share of M-S49 compares the DCML type of a label with this vocabulary's type by identity. Until that L3
act is applied, way 3 holds: the cadence's place is graded (M-S48) and the types are published beside each matched pair
as counts, with no type share. The vocabulary's own table and wordings are not written by this ruling: they are a
further L3 act, with its own surface, ruling and edit list. Applied to M-S49 (e) and its *Status*, and to §C5.13's
paragraph on documentation and algorithm, in `cowork_derived_specification_measurement_design_2026_12_09.md`.

**Algorithm:** yes, as L3's specification defines it: L3 will publish one more cadence-type view; no vocabulary becomes
principal (L3-S17 unchanged on that point), and no existing type, rule or feature changes. The measurement side is
documentation. Until the L3 act is applied, the currently decided L3 text is the one the standing file's section 3
names (the five specification files at the blobs of commit `f1787735cb…`), read with the rulings of 19:32, 21:01 and
this one.

*Provenance:* the chat of 2026-12-11 from 20:34; the surface named above, as checked by a fresh reader and corrected
(not yet in git); M-S49 (e) of the measurement-design specification (not yet in git); the L3 specification at commit
`e1e3793935`.

## 2026-12-11, 21:08: ratification of chapter 5's second portion (question 3 of its surface)

The question, put in plain text as question 3 of
`ratification_surfaces/cowork_measurement_design_chapter5_portion2_ratification_surface_2026_12_11.md` (§3): A, ratify
§C5.13 to §C5.18 of `cowork_derived_specification_measurement_design_2026_12_09.md` as checked and corrected, with the
rulings of 21:01 and 21:05 and the named points and readings; C, ratify all but M-S50 (f), holding the TAVERN `Form:`
reading until all 27 pairs are counted; D, do not ratify. No option B, since the widening of M-S20 (b) ruled at 17:40
already covers every agreement value of chapter 5. Cowork recommended A.

**The user's words:** *"A"*

**What is ratified:** A. Statements M-S47 to M-S51 as written, M-S49 (e) as ruled at 21:05; the new terms of §C5.13
(*phrase-end position*, *phrase-beginning position*, *RomanText boundary recall*, *cadence place*, *type share*,
*authentic-merged type share*, *right place, wrong type*, *section beginning*), to be moved to §0; the open questions
OQ-M14 to OQ-M19; the comparison of §C5.16 and the audit question of §C5.17, for the audit phase; the census script
`census_phrases_cadences.py` and its two outputs in `records/cowork/measurement_design_ch5/`; and the check records of
§C5.18 and of the surface. With it, the readings the surface names: M-S47 (b) (the RomanText `||` matching rule and the
TAVERN barline caution), M-S47 (c) (which annotation per value; positions graded strictly), M-S49 (d) (a decline counted
as a disagreement in the headline type share, the share over typed pairs beside it), M-S50 (f) (TAVERN's first `Form:`
line per theme or variation read as a section beginning, no figure resting on it until all 27 pairs are counted), and
the further readings listed in the surface's §3. Stated, not ruled anew: the widening of M-S20 (b) of 17:40 reaches this
portion's agreement values. Carried, not decided: OQ-M14 to OQ-M19, the audit question, the census owed before any
figure rests on M-S47 to M-S51, and the DCML vocabulary for L3 owed by the ruling of 21:05. Applied to the status lines
of chapter 5's banner, §C5.13, M-S47 to M-S51 and §C5.18; the move of the terms to §0 and the L3 act of 21:01 enter by
an edit list applied by Claude Code (the standing file §2 item 1).

**Algorithm:** no ratified statement of the analysis's algorithm changes under this ruling; the L3 changes are those
of 19:32, 21:01 and 21:05. Through the widening of M-S20 (b), this portion's agreement values bear on which fitted
weights are adopted; nothing is added to what L2's fit aims at (M-S20 (a)). No running measurement tool, gate,
committed reference or ruled convention changes now. The method currently decided is the one the standing file's
section 3 states (the five specification files at the blobs of commit `f1787735cb…`), with the rulings of 2026-12-09,
21:55, 2026-12-11, 12:33, 17:40, 19:32, 21:01, 21:05 and this one.

*Provenance:* the chat of 2026-12-11 from 20:34; the surface named above, as checked by a fresh reader and corrected;
chapter 5 of the specification file (neither yet in git).

## 2026-12-12, 09:50: the census of the TAVERN pairs and the chorales placed; three descriptions corrected, no decision changed

The session started 09:38 on 2026-12-12 (`claude-opus-5-5`) read the census the entry of 2026-12-11, 21:08 carried as
owed before any figure rests on M-S47 to M-S51 (`records/cowork/measurement_design_ch5/census_tavern_pairs_chorales_2026_12_11.tsv`,
landed at commit `4c36321ea7…`) and, before writing anything, set out in chat where its counts do not bear out
descriptions in the ratified text written from K025 (§C5.13, M-S50 (f), M-S51 (d)): the two files of a pair carry the
same `||` and `Form:` lines in 23 of the 27 pairs, not in all; 16 blocks per side begin without a `||`, against
*"every block they open but a piece's last ends at a `||`"*; each side's 1,110 `Form:` lines exceed the paper's 1,060
phrases by 50; and the folder holds four files that are not TAVERN conversions, whose `Form:` lines the TAVERN
reading, pinned *"for the folder"*, does not class. It judged that none of these changes a decision of the portion,
that the count bears out the first-line reading (301 first lines per side, equal to one theme plus the paper's Table
1 variations in 26 of 27 pieces), and that no alternative remained, and said it would write the corrections as
documentation on "continue".

**The user's words:** *"continue"*

**What follows:** the corrections and the counts enter by the edit list
`records/cowork/edit_lists/edit_list_measurement_design_chapter5_portion2_census_2026_12_12.md`, documentation only,
with the listing `records/cowork/measurement_design_ch5/listing_tavern_pairs_2026_12_12.txt` and its script. M-S50
(f)'s reading is pinned for the 27 pairs' files, which its heading (*The TAVERN conversions*) already limits it to; the
four other files' `Form:` lines are read under M-S50 (a). The condition of 21:08 on M-S50 (f), no figure resting on it
until all 27 pairs are counted, is met; M-S51 (d) still puts OQ-M7 before any TAVERN figure.

**Algorithm:** no algorithm of the analysis and no rule of the measurement changes. The method currently decided is
the one the standing file's section 3 states: the five specification files at the blobs of commit `f1787735cb…`, the
L3 file since at its blob of commit `bc4610c2f1…` (the rulings of 2026-12-11, 19:32 and 21:01 entered), with the
rulings named in the entry of 21:08.

*Provenance:* the chat of 2026-12-12 from 09:38.

## 2026-12-12, 17:45: the DCML cadence vocabulary for L3 (the L3 act owed by the ruling of 2026-12-11, 21:05): its readings, its table and its wordings

The questions, put in plain text on `ratification_surfaces/cowork_l3_dcml_cadence_vocabulary_surface_2026_12_12.md`
(fifth draft, SHA-256 prefix `5922aeb021c228c1`), which was delivered whole in the chat before any question. Five
questions, each with its alternatives weighed and a recommendation. Question 1 (its §3): whether the names in the
DCML reference's *Cadence type* column put a condition on the chords before the arrival: A, nothing is required of
them; B, a dominant is required for PAC, IAC and DC; C, the definitions are taken from the Mozart paper's typology.
Cowork recommended A. Question 2 (§4): how an arrival on a chord with an applied target is typed: A, the chord is read
in the temporary key of its target, so that `I/V` is a tonic chord and `V/vi` is V; B, it is read by its place in the
span's key; C, every such chord is neither a tonic chord nor V; D, the chord before is read. Cowork recommended A.
Question 3 (§5): a close with the fourth then the first scale degree in the bass: A, PC wherever its line fits,
before PAC, IAC and DC; B, PC never published; C, A narrowed by a further condition (four forms); D, *type not
computable* where two lines fit; E, both types published; F, a held-out count first. Cowork recommended A. Question 4
(§6): whether DCML's view (i) types become evidence for section boundaries under L3-S23 (ii): X, as that statement
is written; Y, not at all; Z, as candidate terms admitted only on a held-out gain. Cowork recommended X. Question 5
(§7): the wordings of the L3 act, written for A, A, A and X, and with them, by name, readings 1 to 6 of the surface's
§2.2 and the reading of *"^4--^1 in the bass"* in its §2.1 (i). Question 1 was put alone at 17:44; the user answered
all the questions in one message.

**The user's words:** *"IF you are only repeating the surfaces again with no quality check of each surface - then I
can say that I agree with all of your recommendations"*

**What is ruled:** the condition holds: the question messages still to come would have restated the surface's §4 to
§7, with no further check between them. So: question 1, A; question 2, A; question 3, A; question 4, X. Question 5
carried no line headed *Recommendation*; the surface proposed its wordings and readings, and this session reads the
user's words as ratifying them as written [reading; told to the user in the same sitting, his to correct by a later
entry before the edit list is applied]. The questions were answered in one message by the user's own choice. Ruled
with these answers:
- The six types are the six lines of the reference's *Usage* column, read as the surface's §2.2 names: one type per
  arrival, PAC and IAC only on a tonic chord, HC on V, DC on any other chord; a *tonic chord* is a chord of degree I,
  unaltered, of any quality, on any bass; *V* is a chord of degree V, unaltered, with a major third, with or without a
  seventh, on any bass; the bass is L3's *structural bass* and the upper voice is the highest sounding pitch at the
  arrival (L3-S16, feature (6)).
- Nothing is required of the chords before the arrival, except by PC's line (question 1).
- A chord with an applied target is read in the temporary key of its target, in which L2 counts its degree, and the
  scale degrees of the bass, of the highest pitch and of the penultimate chord's bass are counted in that key; this is
  how rule R6 applies in this vocabulary to such a chord (question 2).
- PC takes every close its line fits, before PAC, IAC and DC (question 3).
- In view (i) no type is published as PAC or IAC: a tonic chord at the arrival is published as *DCML: authentic, bass
  on ^1* or *DCML: authentic, bass not on ^1*, names coined in this act (L3-S17's sentence on view (i) followed as it
  stands). EC is never published. *None of this vocabulary's types* is never the answer at an arrival; *type not
  computable* is the answer in the cases the block of the surface's §7.1 (2) lists.
- L3-S23 (ii) applies as written: DCML's view (i) types enter the evidence for section boundaries as fitted terms
  (question 4).
- The wordings are those of the surface's §7, edits (1) to (13), the date written there as a placeholder being
  2026-12-12, 17:45. They enter the files by an edit list written from that section and applied by Claude Code.

**Algorithm:** yes, as L3's specification defines it. L3 declares a fourth cadence vocabulary and publishes one more
cadence-type view, defined as above (the surface's §7.1, edits (1) and (2)); with it, and with no change of text,
L3-S23 (ii) takes in DCML's view (i) types as fitted terms (edit (3)). The sentence on how R6 applies to a chord with
an applied target holds for this vocabulary only; R6's own text does not change. No type, rule or feature of the three
vocabularies declared before changes, and no vocabulary becomes principal. Two rules of the measurement change (the
surface's §7.2): M-S49 (c) gains the sentence on how DCML's view (i) is graded, and M-S48 (a)'s count of arrivals
typed *none* is taken over the three other vocabularies. The surface's §7.3, edits (6) to (13), is documentation
only. Until the edit list is applied, the currently decided method is the one the standing file's section 3 names,
read with the rulings of 2026-12-11 and this one, and the cadence's type is not graded (way 3 of the ruling of
2026-12-11, 21:05).

Carried, not decided (the surface's §8): when a span *"completes a cadential progression"* (L3-S10); R5's waiting
condition, overtaken in the L3 file; whether L2 may publish a chord of degree I with an applied target, which the
places read in the L2 file do not say; the L2 terms table's wording of the degree of an applied chord, documentation
only; the files' use of *none of this vocabulary's types* beside *no cadence*; and the offered breakdown of the
*right place, wrong type* pairs.

*Provenance:* the chat of 2026-12-12 from 17:16; the surface named above (not yet in git), written by the session
started 17:16 on 2026-12-12 (`claude-fable-5-2`) from the fourth draft and the fourth fresh reader's findings
(`records/cowork/l3_dcml_vocabulary/`, not yet in git), with no fifth reader; the L3 specification at commit
`4ee2f51e8a`.

## 2026-12-13, 09:21: no seventh fresh reader of chapter 5's third portion; the portion goes to the ratification surface

The surface, put in plain text in the chat by the session started 09:13 on 2026-12-13 (`claude-opus-5-5`) after it had
written the sixth correction, as recorded in the measurement-design specification's §C5.24, *Whether a seventh reader
is needed*: findings at derived rules ran 9, 5, 6 and 7 over the last four rounds, not falling, while this round's
findings 1 and 2 carried real weight. Option 1, a seventh fresh reader on the passages the sixth correction changes at
a rule (about two sessions); option 2, the portion to the ratification surface with the sixth correction checked by
the correcting sitting only. Each was given with one line on the objective, the principles and the cost. Cowork
recommended option 2, with less confidence than usual, and said under the user's instruction of 2026-09-26 that it
judged the checking to have become over-ambitious for this portion; it named option 1's case. The surface said the
question would follow in a later turn; the user answered before it was put.

**The user's words:** *"2"*

**What is ruled:** option 2. No seventh reader. The third portion of chapter 5 goes to its ratification surface with
the sixth correction checked by the correcting sitting only, against the sixth reader's answers file. The routing of
Academia's delivery of 2026-12-13 comes before that surface (`records/cowork/progress.md`, *Next*).

**Algorithm:** none. This rules on the checking process only; it files no specification text beyond the sentence in
§C5.24 that records it, and changes no algorithm. The method currently decided is the one the standing file's section
3 states.

*Provenance:* the chat of 2026-12-13 from 09:13; the measurement-design specification's §C5.24 at its blob
`6bf3a6add8…` on disk, not yet in git (the sixth correction, its diff
`records/cowork/measurement_design_ch5/portion3_sixth_correction_diff_2026_12_13.diff`). With the sentence recording
this ruling added, the specification is blob `12ca5bf4bb…` and that diff is regenerated to include it.

## 2026-12-13, 13:15: the six questions of chapter 5's third-portion surface, and the portion ratified

The questions, put in plain text on
`ratification_surfaces/cowork_measurement_design_chapter5_portion3_ratification_surface_2026_12_13.md` (blob
`ba401f6422…`, checked by one fresh reader, its 35 findings in
`records/cowork/measurement_design_ch5/portion3_surface_reader_findings_2026_12_13.md`), which was delivered whole in
the chat before any question. Question 1 (its §1): how positions are matched within a tolerance, M-S28 (b): A, most
pairs, then smallest summed distance, then a pinned order; A2, as A, with, for M-S28's key changes, most hits before the
smallest distance; B, nearest-first stated exactly; C, count first; D, both matchings. Cowork recommended A2. Question 2
(§2): no-harmony stretches in the harmonic rhythm, M-S52 (d): A, way (A), M-S16 (a)'s treatment kept; B, way (B), left
out, a named departure from M-S16 (a). Cowork recommended B. Question 3 (§3): unreadable labels on the ceiling pairs,
M-S59 (c): A, M-S33 (c)'s asymmetry kept; B, the symmetric rule as derived; C, B with the analysis's figure on a paired
piece formed on the ceiling's basis. Cowork recommended B. Question 4 (§4): which values stop the adoption of fitted
values, with OQ-M23: A, the bar-count share and every point of the coverage curve; A2, A and the divisor; B, the
bar-count share only, the curve and every calibration value reported; C, the bar-count share and one declared point;
D, A and some calibration values. Cowork recommended B. Question 5 (§5): M-S47 (c)'s clause that DCML phrase marks
*"carry no alternative"*: A, reword only; B, reword and publish the count per corpus; C, extend acceptable crediting to
these positions. Cowork recommended B. Question 6 (§6): ratify §C5.19 to §C5.24: A, as checked and corrected, with the
rulings on questions 1 to 5 and the points of the surface's part 0; C, all but the rules the sixth correction wrote;
D, not. Cowork recommended A. No question had yet been put; the user answered all six in one message by his own choice.

**The user's words:** *"Do you need to first check you decisions surfaces? If not, I agree with your recommendations."*

**What is ruled:** the condition was answered first, in the same sitting: no further check is needed. The surface's
first draft was checked by a fresh reader and corrected; the parts written after that check (question 1's A2,
question 5 as a question, question 6's C) were checked by the writing session at the specification's statements they
cite, and A2's adopted words were read against M-S47 (c), M-S48 and M-S50 (c), which take M-S28 (b)'s matching: there
every matched pair is a hit, so A2's added step changes nothing outside M-S28 [reading]. So: question 1, A2; question
2, B; question 3, B; question 4, B; question 5, B; question 6, A. Ruled with these answers:
- **M-S28 (b)'s first sentence** becomes: *"Each change of either side is matched to at most one change of the other,
  within the tolerance. Of all the matchings that meet this, the one taken has the largest number of matched pairs;
  among those, the largest number of hits; among those, the smallest sum of the distances between the two changes of
  each pair, each distance as the statement that uses this matching defines it; and a tie that remains is broken by an
  order fixed in advance and pinned with the measurement tool (#16)."* Its former wording is kept. The follow-on
  rewordings are as the surface's §1, A, states them (M-S47 (b) and (c), M-S50 (c), and every other place that calls
  this matching *"nearest first"*), documentation only.
- **M-S52 (d):** way (B) is the rule, a named departure from ratified M-S16 (a) for the values of M-S53 and M-S58 (h)
  only. Way (A)'s text and the clauses that apply only under it are removed, former wordings kept; M-S52 (b)'s rule for
  the analysis's silent-span edges stands.
- **M-S59 (c):** the symmetric rule as derived, a named departure from ratified M-S33 (c) for the harmonic-rhythm values
  on the pairs; the remedy (the surface's C) is not adopted.
- **M-S59 (b):** only the bar-count share stops the adoption of L2's fitted weights. The coverage curve's points and
  every calibration value are reported and stop nothing; M-S59 (b)'s sentence that a rising calibration gap is reported
  as a finding (#15) is widened to every calibration value and to the curve. OQ-M23 is answered "not now". The curve
  may be made a stop value later, by a ruling, once comparing masses across working spans is established (OQ-M22). The
  ratified widening of M-S20 (b) is narrowed for these values, by name.
- **M-S47 (c):** the clause is reworded to what the DCML reference and the held tables show (299 alternatives writing a
  phrase mark, 278 matching the main reading, 21 only in the alternative; 2 alternatives leaving out a mark the main
  reading writes), the strict grading unchanged, and the number of such cases published per corpus beside the phrase
  values. Its sense is adopted here, its exact words not; the edit list's writer flags them (the standing file §2
  item 5).
- **The portion:** §C5.19 to §C5.24 ratified as checked and corrected, with these rulings and the surface's part 0:
  choice (2) as derived, with its named departure from #6 (S-35's rule implemented in L1 and in the measurement tool,
  with M-S52 (e)'s direct check); OQ-M20 answered as derived (the acceptable crediting for a reliability map; the claim
  read on uncontested music first); OQ-M25 kept open; OQ-M21 carried as an L2 question; OQ-M22 and OQ-M24 open;
  OQ-M26 (1), OQ-M26 (2) and OQ-M27 carried as an owed L3 act with its own surface; the new terms of §C5.19 to §0, and
  a new §0 row for the L2 and L3 terms used (*mass*, *span-rival*, *principal reading*, *effort setting*, *withheld
  total mass per span*); the comparison of §C5.22 and the audit questions of §C5.23, for the audit phase; the census
  scripts and outputs and the readers' records; the rules marked [reading] in the portion, as written. Applied to the
  specification file by an edit list applied by Claude Code (the standing file §2 item 1).

**Algorithm:** no ratified statement of the analysis's algorithm changes, and nothing is added to what L2's fit aims
at. Through the widening of M-S20 (b) as narrowed here, the bar-count share joins the values whose fall beyond their
uncertainty stops the adoption of L2's fitted weights, and the matching ruled under question 1 decides the matched
values that can stop it (M-S20 (b), M-S51 (b)). No running measurement tool, gate, committed reference or ruled
convention changes now. The method currently decided is the one the standing file's section 3 states: the five
specification files at the blobs of commit `f1787735cb…`, the L3 file at its blob `6b1d31e333…` of commit
`38b4829e8b…`, read with the rulings named there and this one.

*Provenance:* the chat of 2026-12-13 from 12:49; the surface and its reader's record named above (not yet in git); the
measurement-design specification at blob `12ca5bf4bb…` on disk (not yet in git).

## 2026-12-13, 18:34: chapter 6's first portion: a seventh fresh reader limited to the measurement, with a stop condition that can be met

The surface, put in plain text in the chat by the session started 18:22 on 2026-12-13 (`claude-opus-5-5`) after it had
written the sixth correction, as recorded in the measurement-design specification's §C6.6, *Whether a seventh reader
is needed*. Under the user's instruction of 2026-09-26, Cowork said the readers loop had stopped converging: findings at
derived rules ran five, four, three and three; each correction of such a finding derives a rule, so the stop condition
(no finding at any derived rule) cannot be met; and four of the sixth reader's ten findings were at the record of the
checking, not the measurement. A, a seventh reader under the rule as written; B, a seventh reader given only the
changes to the measurement statements and the sections around them, not §C6.6's record of the checking, the portion
going to the surface once no upheld finding changes what a measurement statement says, findings at wording or at the
record fixed without another reader; C, the portion to the surface now, the sixth correction's three rules put on it
for the user's reading. Each was given with one line towards the objective, towards the principles and on cost. Cowork
recommended B. The surface said the question would follow in a later turn; the user answered before it was put.

**The user's words:** *"B"*

**What is ruled:** B. A seventh fresh reader is given the sixth correction's changes to §0 and §C6.1 to §C6.5 of the
measurement-design specification, with what they cite, and not its changes to the banner or to §C6.6. The portion goes
to its ratification surface once no upheld finding of a reader changes what a measurement statement says (a statement's
heading, lettered clauses, defense, premise, false-negative path or falsifier, a §0 row, or §C6.1 to §C6.5). An upheld
finding that changes only wording, or only the record of the checking, is corrected by the answering sitting without
another reader. This replaces, for chapter 6's first portion, the stop condition §C6.6 wrote (*"If its findings stand
at wording only and at no derived rule"*).

**Algorithm:** none. This rules on the checking process only; it files no specification text beyond the sentence in
§C6.6 that records it, and changes no algorithm. The method currently decided is the one the standing file's section
3 states.

*Provenance:* the chat of 2026-12-13 from 18:22; the measurement-design specification's §C6.6 at its blob
`0d02aeda80…` on disk, not yet in git (the sixth correction; the sixth reader's records in
`records/cowork/measurement_design_ch6/`).

## 2026-12-13, 19:07: chapter 6's first portion, question 1: which tones make M-S64's ornament subset

The surface `ratification_surfaces/cowork_measurement_design_chapter6_portion1_ratification_surface_2026_12_13.md`, at
blob `0805ad5243…` on disk, not yet in git, delivered whole in the chat by the session started 19:01 on 2026-12-13
(`claude-opus-5-5`); the question put alone in a later turn. M-S64 (b) of the measurement-design specification gave
three ways for which tones count as standing beyond the label's chord: A, the tones a DCML label marks, a RomanText
annotation giving no subset; B, the marked tones of either standard, values per corpus; C, every sounding spelled pitch
that is not a member of the label's chord as M-S23 reads it, marked or not, over any annotation that meets M-S9, the
pedal points M-S46 grades excepted. Each was given in the short form (towards the objective, towards the principles,
meta level, cost). Cowork recommended C, moderate confidence.

**The user's words:** *"C"*

**What is ruled:** C. M-S64's ornament subset is taken over every sounding spelled pitch that is not a member of the
label's chord as M-S23 reads it, marked or not, over any annotation that meets M-S9, a pedal point the annotation marks
being excepted where M-S46 grades it, as M-S64 (b) (C) words it. The moments of a ground-truth cadential six-four stay
out (M-S26 (c)). The edit list that follows the portion's ratification writes the way ruled into M-S64's heading, (b),
its premise, the §0 row *ornament subset* and §C6.3, and removes ways A and B and the clauses that apply only under
them, former wordings kept. This is a rule of the measurement; it takes effect in the file with the portion's
ratification (question 2, not yet put).

**Algorithm:** none. This rules a rule of the measurement only; it files no specification text now and changes no
algorithm of the analysis. M-S64's values are diagnostic and stop no fit. The method currently decided is the one the
standing file's section 3 states: the five specification files at the blobs of commit `f1787735cb…`, the L3 file since
at blob `6b1d31e333…` of commit `38b4829e8b…`, read with the rulings named there.

*Provenance:* the chat of 2026-12-13 from 19:01; the surface named above; the measurement-design specification at blob
`c48d126e98…` on disk, not yet in git, M-S64 (b).

## 2026-12-13, 19:08: chapter 6's first portion, question 2: ratified

The same surface, at blob `0805ad5243…`, its question 2, put alone after the ruling of 19:07: A, ratify the §0 rows 222
to 226 and §C6.1 to §C6.5 as checked and corrected, with the ruling on question 1, the ruling of 18:34 read for this
portion as met; B, an eighth fresh reader first, given only the seventh reader's corrections M1 (M-S60 (d)'s bracket,
*"not necessarily within either one alone"*) and M4 (M-S61 (c): a built outermost level's own key changes not graded,
the global key having none), both of which changed a lettered clause, then the question again; C, do not ratify. Each
given with one line towards the objective, towards the principles, on its meta level and on cost. Cowork recommended A,
moderate confidence, B's case named: the 18:34 ruling, read item by item, is not met for M1 and M4.

**The user's words:** *"A"*

**What is ruled:** A. Chapter 6's first portion of the measurement-design specification is ratified, at its blob
`c48d126e98…` on disk, with M-S64 (b) as ruled at 19:07 (way C): statements M-S60 to M-S64; the §0 rows 222 to 226 (the
decided principal symbol and the greatest-mass symbol, the differing duration, the ornament subset, the false-change
share, the matched change set and the missed-change share); the five terms and three restricted values of §C6.1, with
the requirement that the rule selecting the matched change set be declared and pinned at the measurement's build before
it runs; the departure from item 3 of the granularity surface of 2026-12-09 that §C6.1 names; §C6.3 (no open question
handed on; the next number stays OQ-M28); §C6.4's comparison as findings, changing nothing running; §C6.5's question for
the audit phase on caveat (D) of `docs/rules/gate_and_preset_policy.md`; and the rules marked [reading] in §C6.1 to
§C6.5, as written. The corrections M1 and M4 are ratified as the answering sitting checked them, without an eighth
reader: for this portion the ruling of 18:34 is read as met. §C6.6 and the readers' records in
`records/cowork/measurement_design_ch6/` stand as the record of the checking and are not ruled on. The edit list that
follows makes the status lines of M-S60 to M-S64 and the banner's clause on this portion read *ratified*, and writes
the 19:07 ruling into M-S64.

**Algorithm:** none. This ratifies rules of the measurement and documentation; it changes no algorithm of the analysis
as the specifications define it (§C6.4, the paragraph after item 6), adds nothing to the values that stop the adoption
of L2's fitted weights or to what L2's fit aims at, and changes no running measurement tool, gate, committed reference
or ruled convention. The method currently decided is the one the standing file's section 3 states: the five
specification files at the blobs of commit `f1787735cb…`, the L3 file since at blob `6b1d31e333…` of commit
`38b4829e8b…`, read with the rulings named there.

*Provenance:* the chat of 2026-12-13 from 19:01; the surface named above; its reader's findings file
`records/cowork/measurement_design_ch6/ch6_portion1_surface_reader_findings_2026_12_13.md` at blob `2f92b23169…`; the
measurement-design specification at blob `c48d126e98…` on disk, not yet in git.

## 2026-12-13, 20:23: chapter 6's comparisons portion: the stop condition of 18:34 applies from its first reader

The surface, put in plain text in the chat by the session started 20:20 on 2026-12-13 (`claude-opus-5-5`), as item 1
of `records/cowork/progress.md`'s *Next* asks, before any reader of the portion. The ruling of 18:34 was ruled for
chapter 6's first portion only, so the record did not answer the question for the comparisons portion (§C6.7 to
§C6.11 of the measurement-design specification). A, the 18:34 stop condition applies to the comparisons portion from
its first reader; B, the stricter condition this file wrote for the first portion before 18:34 (a reader's findings at
wording only and at no derived rule), which the first portion's loop showed cannot be met. Each was given with one line
towards the objective, towards the principles and on cost, A also on its meta level. Cowork recommended A, with fairly
high confidence. The surface said the question would follow in a later turn; the user answered before it was put.

**The user's words:** *"A"*

**What is ruled:** A. Chapter 6's comparisons portion goes to its ratification surface once no upheld finding of a
reader changes what a measurement statement says (a statement's heading, lettered clauses or table, defense, premise,
false-negative path or falsifier, a §0 row, or §C6.7 and §C6.9 to §C6.11, which stand to this portion as §C6.1 to
§C6.5 stood to the first [reading: of the recording sitting]). An upheld finding that changes only wording, or only the
record of the checking (§C6.12, the banner's clause on the portion, the readers' records), is corrected by the
answering sitting without another reader.

**Algorithm:** none. This rules on the checking process only; it files no specification text beyond the sentence in
§C6.12 that records it, and changes no algorithm. The method currently decided is the one the standing file's section
3 states.

*Provenance:* the chat of 2026-12-13 from 20:20; the ruling of 18:34 above; the measurement-design specification at
blob `a09c587c53…` on disk, not yet in git.

## 2026-12-13, 21:20: chapter 6's comparisons portion: the stop condition of 20:23 read as met after the fourth reader

The surface, put in plain text in the chat by the session started 21:02 on 2026-12-13 (`claude-opus-5-5`) after it had
answered and corrected the fourth fresh reader's findings (§C6.12 of the measurement-design specification;
`records/cowork/measurement_design_ch6/ch6_portion2_fourth_reader_findings_answers_2026_12_13.md`, *The stop
condition*). The readers' findings ran 25, 21, 14 and 4. Of the fourth reader's four, J1 and J2 change an evidence
label inside a lettered clause of M-S65, not what the clause says; J3 changes the last sentence of the §0 row *arm of a
research comparison*, what the word means unchanged; J4 is record. The 20:23 ruling does not say whether a label is part
of what a statement says, and lists §0 rows by name. A, the stop condition read as met: the portion goes to its
ratification surface, the corrections of J1 to J3 named on it for the user's reading; B, a fifth reader given only those
corrections, then the surface once no upheld finding changes a statement. Each was given with one line towards the
objective, towards the principles and on cost, with the precedent of the ruling of 19:08. Cowork recommended A, fairly
high confidence. The surface said the question would follow in a later turn; the user answered before it was put.

**The user's words:** *"A"*

**What is ruled:** A. For chapter 6's comparisons portion, the stop condition of 20:23 is read as met after the fourth
reader. The corrections of J1 to J3 stand as the answering sitting checked them, without a fifth reader, and are named
on the portion's ratification surface for the user's reading. The portion (§C6.7 to §C6.11 of the measurement-design
specification, at its blob `eaa5096784…` on disk with the sentences recording this ruling added) goes to that surface.

**Algorithm:** none. This rules on the checking process only; it files no specification text beyond the sentences in
§C6.12 and the banner that record it, and changes no algorithm. The method currently decided is the one the standing
file's section 3 states.

*Provenance:* the chat of 2026-12-13 from 21:02; the ruling of 20:23 above; the measurement-design specification at
blob `eaa5096784…` on disk, not yet in git; the four readers' records in `records/cowork/measurement_design_ch6/`.

## 2026-12-13, 21:23: when the checking of a measurement-design portion stops (replaces the stop condition of 20:23)

Given by the user unprompted, in the opening message of the Cowork session started 21:23 on 2026-12-13
(`claude-opus-5-5`), with the instruction to record it in this log, dated 2026-12-13, and apply it. No surface was put.

**The user's words:** *"Before the third reader runs, record this ruling of mine in the rulings log, dated 2026-12-13,
and apply it. It replaces the stop condition of 2026-12-13, 20:23, and applies from now on to the comparisons portion
and to every later portion of the measurement design. (1) A portion goes to its ratification surface once no upheld
finding of a reader changes what is graded, by which value, on which pieces, or what is adopted or not adopted. Every
other upheld finding is still corrected and recorded, at the objects, without another reader. Examples of the other
kind: wording, a citation or a line number, a label, a source class, a heading that matches its clauses, or the record
of the checking. Whether a finding is of the first kind is stated for each finding in the answers file, with its
reason. (2) Before corrections are landed, the writer checks every passage of the portion, and of §0, that cites or
restates a statement or open question it has just changed, and corrects any that no longer agree. This is part of the
self-check and needs no reader. This ruling changes no algorithm of the analysis and no measurement statement; it
changes only when the checking stops."*

**What is ruled:** as the user's words state it, for chapter 6's comparisons portion and every later portion of the
measurement-design specification (chapter 6's voice-leading portion among them). Item (1) replaces the stop condition
of 20:23 above; item (2) is added to the writer's self-check. The ruling of 21:20 above read the condition this one
replaces; under this one, the comparisons portion's outcome is the same, as follows.

**When it was recorded, against the record.** The words *"Before the third reader runs"* did not match the state
found: the third and fourth readers of the comparisons portion had already run in the session started 21:02, and the
ruling of 21:20 had read the 20:23 condition as met after the fourth [checked: `records/cowork/progress.md`; this log's
entry of 21:20; the specification on disk at blob `a51e698d47…` by `git hash-object`]. This was told to the user in the
chat at about 21:25, before anything was landed. The ruling is applied to the state found:
- (1) The fourth reader's findings, J1 to J4, are classed one by one in its answers file
  (`records/cowork/measurement_design_ch6/ch6_portion2_fourth_reader_findings_answers_2026_12_13.md`, *Under the
  ruling of 21:23*): none is of the first kind. So the portion goes to its ratification surface without a fifth
  reader, as at 21:20. The first to third readers' answers files, written before this ruling, are not reclassed; a
  fourth reader ran after each of them in any case.
- (2) The passages of the portion and of §0 that cite or restate what the corrections of J1 to J3 changed were checked
  after the fact (those corrections were landed at 21:20): all still agree, and none is corrected. The passages are
  named in the same answers file.

**Algorithm:** none, in the user's words: this changes no algorithm of the analysis and no measurement statement; it
changes only when the checking stops. It files no specification text beyond the sentences in §C6.12 and the banner
that record it. The method currently decided is the one the standing file's section 3 states.

*Provenance:* the chat of 2026-12-13 from 21:23; the rulings of 20:23 and 21:20 above; the measurement-design
specification at blob `a51e698d47…` on disk, not yet in git; the fourth reader's records in
`records/cowork/measurement_design_ch6/`.

## 2026-12-13, 21:40: chapter 6's comparisons portion: ratified

The surface `ratification_surfaces/cowork_measurement_design_chapter6_portion2_ratification_surface_2026_12_13.md`, at
blob `a5edadf02d…` on disk, not yet in git, delivered whole in the chat by the session started 21:23 on 2026-12-13
(`claude-opus-5-5`) after one fresh reader had checked it (K1 to K20, all upheld and corrected; its findings file
`records/cowork/measurement_design_ch6/ch6_portion2_surface_reader_findings_2026_12_13.md`, blob `8380a32b34…`). One
question: A, ratify the §0 rows *arm of a research comparison* and *paired comparison* (as extended) and §C6.7 to
§C6.11 as checked and corrected; B, do not ratify. Each given with one line towards the objective, towards the
principles, on its meta level and on cost. Cowork recommended A, fairly high confidence. The surface said the question
would follow in a later turn; the user answered before it was put.

**The user's words:** *"Unless you firast need to quality check the decision surface, I agree with A"*

**What is ruled:** the condition was answered first, in the same sitting: no further check is needed. The surface was
checked by a fresh reader and every finding corrected; no correction changed the question, its alternatives or the
recommendation; the writer checked the passages restating the corrections (the banner, A, the recommendation and §2).
So: A. Chapter 6's comparisons portion of the measurement-design specification is ratified, at its blob `cccad32365…` on
disk: statements M-S65 to M-S69; the §0 row *arm of a research comparison* and the extension of the §0 row *paired
comparison* to two such arms; the requirement that every declared subset's rule (strata, protected kinds of passage) be
declared and pinned before its measurement runs; the departure from item 3 of the granularity surface of 2026-12-09
(one term defined; three values formed: C3's two endpoints and C4's legal-factor rate); OQ-M28 and OQ-M29 handed on,
open, the next number OQ-M30; §C6.10's comparison as findings, changing nothing running; §C6.11 (no audit question);
the corrections of J1 to J3 as the answering sitting checked them; and the rules marked [reading] in §C6.7 to §C6.11, as
written. §C6.12 and the readers' records in `records/cowork/measurement_design_ch6/` stand as the record of the checking
and are not ruled on. The edit list that follows makes the status lines of M-S65 to M-S69 read *ratified*, and the
banner's clause on this portion read *ratified* with its range narrowed from §C6.7 to §C6.12 to §C6.7 to §C6.11.

**Algorithm:** none. This ratifies rules of the measurement and documentation; it changes no algorithm of the analysis
as the specifications define it, adds no value of the decided method, adds nothing to the values that stop the
adoption of L2's fitted weights or to what L2's fit aims at, and changes no running measurement tool, gate, committed
reference or ruled convention. The method currently decided is the one the standing file's section 3 states: the five
specification files at the blobs of commit `f1787735cb…`, the L3 file since at blob `6b1d31e333…` of commit
`38b4829e8b…`, read with the rulings named there.

*Provenance:* the chat of 2026-12-13 from 21:23; the surface and its reader's findings file named above; the
measurement-design specification at blob `cccad32365…` on disk, not yet in git.

## 2026-12-14, 13:22: the reader loop on chapter 6's voice-leading portion: settle its two open subjects first

The question, put alone after a surface given in the chat at 13:19 by the session started 12:56 on 2026-12-14
(`claude-opus-5-5`), once nine fresh readers had checked the portion under the ruling of 2026-12-13, 21:23 (upheld
findings of the first kind per reader 18, 11, 2, 3, 2, 3, 4, 6, 4): A, keep the loop as ruled, a fresh reader after
every round until no upheld finding is of the first kind; B, stop now and go to the ratification surface, every rule
marked *the user's to correct* put there; C, first settle Simple Picker's weights and spread form (a question on MP-3
of the axis specification, preceded by a look for where the authors fix them) and which entries of the DCML schema
annotations are graded (preceded by Claude Code fetching that repository's history), then one last reader on those
settlements only, then the ratification surface. Each given with one line towards the objective, towards the
principles and on cost. Cowork recommended C.

**The user's words:** *"C"*

**What is ruled:** C. The two subjects are settled first, each after its look-up, each put to the user as its own
question where a real choice remains: the picker's weights and spread form (an amendment of MP-3, so an algorithm
change, ratified as such) and which schema entries are graded (measurement design). Then one fresh reader checks the
corrections those settlements make, and only those; then the portion goes to its ratification surface, whatever that
reader finds, its upheld findings answered and corrected as before and put on the surface. For this portion this
replaces the stop condition of the ruling of 2026-12-13, 21:23 after that one reader; the rest of that ruling (each
finding's kind stated, the self-check of the passages restating a correction) stands.

**Algorithm:** none by this ruling. It amends working-method documentation only. The settlement of the picker's weights
it orders will change the algorithm as the axis specification defines it, and is ratified as such when put.

*Provenance:* the chat of 2026-12-14 from 12:56; the ninth reader's findings and answers in
`records/cowork/measurement_design_ch6/`; the measurement-design specification at blob `6ae53c8cca…` on disk, not yet
in git.

## 2026-12-14, 13:29: the picker's threshold amended to the authors' code; the schema entries the authors' own check keeps

The two decisions the ruling of 13:22 ordered, put on one surface in the chat by the session started 12:56 on
2026-12-14 (`claude-opus-5-5`) after its two look-ups
(`records/cowork/measurement_design_ch6/ch6_portion3_lookups_picker_and_schema_history_2026_12_14.md`, sections 1 and
2). **Decision 2**, Simple Picker's threshold in MP-3 (c) of the voice-leading axis specification: A, amend MP-3 to the
authors' own code (Pearce's IDyOM, `apps/segmentation.lisp`): the mean of the earlier strengths weighted 1 to *m*, the
earliest 1 and the latest *m*, and the spread the unweighted sample standard deviation of the same strengths; B, row 2's
printed formula with those weights; C, the weighted standard deviation with those weights; D, left to the
implementation. **Decision 3**, which entries of the DCML schema annotations M-S74 (c) grades: A, none; B, all 273 at the
pin with a bound; C, those that pass the authors' own check against the schema's prototype, found by running the
authors' code on the pin, falling back to B if it cannot be run; D, only the eleven subtypes whose counts equal Table 1's.
Each given with one line towards the objective, towards the principles and on cost. Cowork recommended A for Decision 2
and C, falling back to B, for Decision 3.

**The user's words:** *"if you are not going to quality check the decision surfaces I agree with your
recommendations."*

**What is ruled:** the condition was answered first, in the same sitting: the surfaces were checked at their sources
before this entry was written (the look-up record, section 3). The check found one wrong statement and one omission in
Decision 2 (IDyOM's history begins in 2007, not 2016; the code's spread differs from row 2's words as well as its print)
and one fact Decision 3 lacked (the authors' saved run names, by note ID, the thirty annotations its check excluded,
agreeing per variant with the pin's excess over Table 1 in eight of nine variants), which makes C cheaper; none changed
an alternative or a recommendation, and all were reported to the user with this entry. So: **Decision 2, A** and
**Decision 3, C, falling back to B.** For Decision 2, MP-3 (c) is to read: Simple Picker's threshold is the linearly
weighted mean of the voice's earlier strengths, weights 1 to *m* from the earliest to the latest, plus *k* unweighted
sample standard deviations of the same strengths, as the first author's own code computes it; the difference from row
2's print and words is recorded at MP-3. Its exact wording is written and put to the user before its edit list (§2 item
5 of the standing file). For Decision 3, M-S74 (c) grades the entries at the pin that pass the authors' own check
against the schema's prototype, identified first from the saved run's warnings and, if that fails, by running the
authors' code; if neither can be done, all 273 entries at the pin with the bound that up to 29 lie beyond the paper's
count. Then one last reader on these corrections only, then the ratification surface (the ruling of 13:22).

**Algorithm:** Decision 2 **changes the algorithm** as the voice-leading axis specification defines it, once MP-3's
amended wording is ratified and entered: the picker's weights and spread become defined (its other unfixed points,
such as its outcome at a voice's first strength, are not decided by this ruling). Decision 3 changes the
measurement design only. The method currently decided is the one the standing file's section 3 states, MP-3 at its
ratified wording, until the amendment is entered.

*Provenance:* the chat of 2026-12-14 from 12:56; the look-up record named above, at blob `784eb4bad4…` on disk, not yet
in git; the measurement-design specification at blob `6ae53c8cca…` on disk, not yet in git.

## 2026-12-14, 13:46: MP-3 (c)'s amended wording adopted as given

The wording the ruling of 13:29 ordered, put to the user in the chat by the session started 13:37 on 2026-12-14
(`claude-opus-5-5`), alone, after the surface (the session's first reply, before 13:44) and a check of it at its sources
in a turn of its own: four texts for the voice-leading axis specification
(`cowork_derived_specification_voice_leading_axis_2026_12_02.md`, blob `81b9b90e6c…`, equal to the current commit's):
MP-3 (c) anew, an addition to MP-3's *Defense*, an addition to its *Status*, and the *Simple Picker* row of §5's table
of terms. The check corrected two defects before the question: the *Defense*'s *"row 2 cites no software"* was too wide
(row 2 names Grouper's implementation, p. 92; it names none of Simple Picker), now *"row 2 names no implementation of
Simple Picker"*; and *"computes it"* in the table row, now *"computes them"*. The question offered adoption as given, or
without (c)'s closing sentence on the gap.

**The user's words:** *"adopt as given"*

**What is ruled:** the four texts, (c)'s closing sentence included, word for word as written in the edit list
`records/cowork/edit_lists/edit_list_axis_mp3_picker_threshold_2026_12_14.md` (its *Status* placeholder filled with
this ruling's time). MP-3 (c) reads: *"**(c)** a principal set of boundaries, the candidates that also pass Simple
Picker's threshold as the first author's own code computes it: *s_n > k · σ + μ_w*, where, the voice's earlier
strengths being *s′_1, …, s′_m* from the earliest to the latest, *μ_w = Σ_{j=1..m} j · s′_j / Σ_{j=1..m} j* is their
linearly weighted mean, the earliest weighted 1 and the latest *m*, and *σ = √(Σ_{j=1..m} (s′_j − s̄)² / (m − 1))*,
with *s̄* their unweighted mean, is their unweighted sample standard deviation; *k* = 0.5 as a provisional value. The
threshold has no value where the voice has fewer than two earlier strengths; this statement fixes no outcome there,
nor how far back the earlier strengths reach;"*

**Algorithm:** **changes the algorithm** as the voice-leading axis specification defines it, once the edit list is
applied: Simple Picker's weights and spread become defined as above, *k* unchanged. The outcome where a voice has fewer
than two earlier strengths (under the old wording, one) and how far back the earlier strengths reach stay unfixed,
and the statement says so. The *Defense*, *Status* and table-row texts are documentation only. Until the list is
applied, the method currently decided is MP-3 at its wording ratified 2026-12-06, as the standing file's section 3
states.

*Provenance:* the chat of 2026-12-14 from 13:37; IDyOM at `3da4b9998f…` (`apps/segmentation.lisp`, `utils/utils.lisp`),
read in the session's cloud workspace; row 2 at `docs/research_papers/PearceMW08.pdf`, p. 92, at the page image and
text layer; the look-up record
`records/cowork/measurement_design_ch6/ch6_portion3_lookups_picker_and_schema_history_2026_12_14.md`.

## 2026-12-14, 15:26: chapter 6's voice-leading portion, question 1: OQ-M32 settled, the two lists' classes may grade L2's assignments

The question, put alone at about 15:25 by the session started 14:38 on 2026-12-14 (`claude-opus-5-5`), from §1 of the
surface `ratification_surfaces/cowork_measurement_design_chapter6_portion3_ratification_surface_2026_12_14.md` (blob
`3e1e933540…`, in git since commit `25ae32fc8a…`): whether the grading half of the interim ruling on OQ-L2-13 is widened
to the classes of the two lists of listed departures (Dahn's web page; Fitsioris and Conklin's Table 2), so that M-S70
(c)'s class agreement is formed. A, widen; B, hand OQ-M32 on open; C, do not widen and remove class agreement; D, form
class agreement for the fermata class alone now, the other classes waiting on OQ-M32. Each given with one line towards
the objective, towards the principles and on cost. Cowork recommended A, with moderate confidence over B.

**The user's words:** *"A"*

**What is ruled:** A. The grading half of the interim ruling on OQ-L2-13 (2026-10-05; widened to RomanText's `Pedal:`
lines 2026-12-11, 17:39) is widened to the classes of the two lists, so that class agreement is formed as M-S70 (c)
defines it, by a map from the analysis's facts to each list's classes declared and pinned before the measurement runs.
OQ-M32 is settled. Owed by the edit list of the portion's ratification, its exact wordings put to the user first (the
standing file §2 item 5): M-S70's heading, (c), *Defense* and *Falsifier* reworded so that class agreement is formed
without waiting on OQ-M32; OQ-M32 marked settled; and one sentence beneath OQ-L2-13 in the L2 specification recording
the widening, its rule for the fit unchanged, as for the `Pedal:` widening.

**Algorithm:** none. A rule of the measurement and documentation. The interim's rule for the fit (*"any counted table
touching chord tones and elaborations is counted from roles derived from the chord labels"*) is unchanged, and
OQ-L2-13 stays open. The method currently decided is the one the standing file's section 3 states.

*Provenance:* the chat of 2026-12-14 from 14:38; the surface named above.

## 2026-12-14, 15:28: chapter 6's voice-leading portion, question 2: the identification of the schema entries stands, checked by the authors' code at the build

The question, put alone at about 15:27 by the same session, from §1 of the same surface: whether the identification
of the 244 admitted DCML schema entries (§C6.13: 29 of the authors' thirty saved-run warnings matched to one entry each
at the pin `76f810a1a5…`, the kept counts equal to the paper's Table 1 in all twenty subtypes) has failed in the sense
of the ruling of 13:29 (the last reader's T6). A, not failed, kept as written; B, failed, the authors' code run on the
clone now; C, not failed now, and the authors' code run on the clone at the build, before any value of M-S74 (c)
carries load. Each given with one line towards the objective, towards the principles and on cost. Cowork recommended C,
with moderate confidence over A.

**The user's words:** *"C"*

**What is ruled:** C. The identification is read as not having failed; the 244 are graded and the 29 not admitted, with
the identification's bounds published beside every value, as §C6.13 and M-S74 (c) state. Added: at the build, before
M-S74 (c) is first measured, the authors' check (their notebook and `classify.jl`) is run on the clone at the pin as a
check of the identification (#19); if its kept set differs from the 244, the difference is a STOP put to the user before
any value is used (#13); if it cannot be run, the identification stands with its bounds. The *[reading; the user's to
correct]* on §C6.13's sentence (lines 6949 to 6952 at blob `fca4139a3d…`) is settled by this ruling. Owed by the edit
list, its exact wordings put to the user first: one sentence in M-S74 (c) and one in its *Falsifier*.

**Algorithm:** none. A rule of the measurement. The method currently decided is the one the standing file's section 3
states.

*Provenance:* the chat of 2026-12-14 from 14:38; the surface named above; the ruling of 13:29 above.

## 2026-12-14, 15:33: chapter 6's voice-leading portion, question 3: the fifteen annotation files enter precision, and precision without them is published beside

The question, put alone at about 15:29 by the same session, from §1 of the same surface: whether the fifteen DCML
annotation files at the pin (twelve movements) that hold only entries not admitted enter M-S74 (c)'s schema precision
(the last reader's T9). A, they enter, as written; B, they are left out, counted and published; C, they enter, and
precision without them is published beside, never in place. Each given with one line towards the objective, towards
the principles and on cost. Cowork recommended C, with moderate confidence.

**The user's words:** *"C"*

**What is ruled:** C. A file whose entries are all not admitted is a file the annotation holds, so its movement enters
precision for that schema, as M-S74 (c) states (its *[reading; the user's to correct]* settled by this ruling); and
precision formed without those fifteen files is published beside the precision with them, never in its place, as M-S74
(b) publishes its single-note values beside its full values. Owed by the edit list, its exact wordings put to the user
first: one sentence in M-S74 (c) and one in its *Falsifier*.

**Algorithm:** none. A rule of the measurement. The method currently decided is the one the standing file's section 3
states.

*Provenance:* the chat of 2026-12-14 from 14:38; the surface named above.

## 2026-12-14, 15:35: chapter 6's voice-leading portion, question 4: ratified

The question, put alone at about 15:34 by the session started 14:38 on 2026-12-14 (`claude-opus-5-5`), from §1 of the
surface `ratification_surfaces/cowork_measurement_design_chapter6_portion3_ratification_surface_2026_12_14.md` (blob
`3e1e933540…`): A, ratify the four §0 rows and §C6.13 to §C6.17 as checked, corrected and settled by questions 1 to 3;
B, do not ratify. Each given with one line towards the objective, towards the principles and on cost, and the readings
still marked *yours to correct* named one by one. Cowork recommended A, with fairly high confidence.

**The user's words:** *"A"*

**What is ruled:** A. Chapter 6's voice-leading portion of the measurement-design specification is ratified, at its
blob `fca4139a3d…` (in git since commit `25ae32fc8a…`), as settled by the rulings of 15:26, 15:28 and 15:33 above:
statements M-S70 to M-S74; the four §0 rows *with-and-without comparison*, *chordal-voice duration*, *listed
departure* and *stage position*; the values formed beyond item 3 of the granularity surface of 2026-12-09, as named in
§C6.13; OQ-M30, OQ-M31, OQ-M33 and OQ-M34 handed on, open, the next number OQ-M35 (OQ-M32 settled at 15:26); §C6.16's
comparison as findings, changing nothing running; §C6.17's correction and its four audit questions; the corrections
of the last reader's T1 to T12 as answered; and the rules marked [reading] in §C6.13 to §C6.17 as written, those
marked *the user's to correct* included, except as the rulings of 15:28 and 15:33 settle them. §C6.18 and the readers'
records in `records/cowork/measurement_design_ch6/` stand as the record of the checking and are not ruled on. With
this, all three portions of chapter 6, and so all six chapters, are ratified. Next: the exact wordings the rulings of
15:26, 15:28 and 15:33 call for, put to the user; then one edit list making the status lines of M-S70 to M-S74 read
*ratified*, the banner's clause on this portion read *ratified* with its range §C6.13 to §C6.17, entering those
wordings, and removing the former wordings kept in the banner's status paragraph (documentation only, under §1 item
19 of the standing file, no question needed).

**Algorithm:** none. This ratifies rules of the measurement and documentation; it changes no algorithm of the analysis
as the specifications define it, adds no value of the decided method, adds nothing to the values that stop the
adoption of L2's fitted weights or to what L2's fit aims at, and changes no running measurement tool, gate, committed
reference or ruled convention. The method currently decided is the one the standing file's section 3 states: the five
specification files at the blobs of commit `f1787735cb…`, the L3 file since at blob `6b1d31e333…` of commit
`38b4829e8b…`, read with the rulings named there; MP-3 at its wording of 2026-12-06 until its edit list is applied.

*Provenance:* the chat of 2026-12-14 from 14:38; the surface named above; the measurement-design specification at
blob `fca4139a3d…`.

## 2026-12-14, 15:51: chapter 6's voice-leading portion, the wordings its rulings of 15:26, 15:28 and 15:33 call for, adopted as given

The wordings the rulings of 15:26, 15:28 and 15:33 above order, put to the user in the chat at about 15:51 by the
session started 15:40 on 2026-12-14 (`claude-opus-5-5`), alone, after they were written (the session's first reply)
and checked at their sources in a turn of their own: W1 to W10 of
`records/cowork/measurement_design_ch6/ch6_portion3_ratification_wordings_2026_12_14.md` (blob `54f9955564…`, not yet
in git), each quoted or described in the question, with the staleness fixes S1 and S2 and the two settled markers
named as made without a question. The check corrected three defects before the question: W2 said both that the interim
has the assignments graded *"only through the chord labels"* and that its grading half is widened, now *"only through
the chord labels except where its grading half is widened"*; W6 used *listed departures*, a term the L2 specification
does not define, now *"the classes in which Dahn's list and Fitsioris and Conklin's list place their instances of
consecutives in Bach's chorales"*; W7's *"before any value of (c) is first measured"* is now *"before (c) is first
measured"*, the ruling's words. The question offered adoption as given, or naming a wording to change.

**The user's words:** *"adopt as given"*

**What is ruled:** W1 to W10, word for word as written in that file: for 15:26, M-S70's heading, (c), *Defense* and
*Falsifier* (W1 to W4), OQ-M32 marked settled (W5), and one sentence beneath OQ-L2-13 in the L2 specification (W6);
for 15:28, one sentence in M-S74 (c) and one clause in its *Falsifier* (W7, W8); for 15:33, one sentence in M-S74 (c)
and one clause in its *Falsifier* (W9, W10). They enter by the portion's ratification edit list, with S1 and S2 and the
two markers as staleness fixes. The bound in §C6.13 that the authors' check *"was not run at the pin"* is not
reworded: the rulings do not say what becomes of it once the check has run, and it is read again then.

**Algorithm:** none. Documentation and rules of the measurement. The method currently decided is the one the standing
file's section 3 states: the five specification files at the blobs of commit `f1787735cb…`, the L3 file since at blob
`6b1d31e333…` of commit `38b4829e8b…`, read with the rulings named there; MP-3 at its wording of 2026-12-06 until its
edit list is applied.

*Provenance:* the chat of 2026-12-14 from 15:40; the wordings file named above; the measurement-design specification
at blob `fca4139a3d…` and the L2 specification at blob `508b4e0d5d…`, both at commit `167d436227`; the surface
`ratification_surfaces/cowork_measurement_design_chapter6_portion3_ratification_surface_2026_12_14.md` (blob
`3e1e933540…`).

## 2026-12-14, 15:57: proposal (4), the two long passages split into parts, words unchanged

The surface, in the short form for a real choice that changes no algorithm, given at about 15:55 by the session
started 15:40 on 2026-12-14 (`claude-opus-5-5`) from §4 of
`ratification_surfaces/cowork_five_working_method_proposals_check_2026_12_14.md` (in git since commit `25ae32fc8a…`):
whether M-S74 (b) (one list item, lines 7458 to 7560) and §C6.13's paragraph *"What the portion does not do"* (lines
6885 to 7008), both at blob `fca4139a3d…`, are split into parts with every word kept. A, split both in the voice-leading
portion's ratification edit list: M-S74 (b) into numbered sub-items under (b), in the form M-S32 (d) uses, the numbers
the only new characters; the §C6.13 paragraph into plain paragraphs, no labels; split points at sentence ends where the
subject changes, chosen by Cowork and named in the edit list; a one-off script in the Claude Code run proving the text
equal once the numbers and line breaks are removed. B, leave both as they are. Each given with one line towards the
objective, towards the principles and on cost. Cowork recommended A, with fairly high confidence. The user answered
from the surface, before the question was put alone.

**The user's words:** *"A"*

**What is ruled:** A, as described above. The split is its own edit in the ratification edit list of chapter 6's
voice-leading portion; no word of either passage changes; existing citations of M-S74 (b) stay valid.

**Algorithm:** none. Documentation only: the layout of two passages. The method currently decided is the one the
standing file's section 3 states.

*Provenance:* the chat of 2026-12-14 from 15:40; the check file named above; the measurement-design specification at
blob `fca4139a3d…`, at commit `167d436227`.

## 2026-12-14, 16:46: proposal (1), when a series of fresh readers stops: a standing rule

The surface, in the short form for a real choice that changes no algorithm, given at about 16:45 in the chat by the
session started 16:38 on 2026-12-14 (`claude-opus-5-5`) from §1 of
`ratification_surfaces/cowork_five_working_method_proposals_check_2026_12_14.md`: the ruling of 2026-12-13, 21:23
covers only measurement-design portions, all of which are now ratified, so no stop rule covers the fresh readers of the
work still ahead (the audit, the owed L3 act). A, no standing rule, each stalled loop put to the user as at 13:22; B, a
standing rule making the pattern of the ruling of 13:22 automatic after a third reader that still has an upheld
finding of the first kind, with *first kind* defined for work other than a measurement-design portion; C, a hard cap of
three readers, then the surface with the remaining findings marked the user's to correct. Each given with one line
towards the objective, towards the principles and on the meta level and cost. The earlier draft's form, a line added
to the ruling of 21:23, was named and not offered: it would govern nothing further. Cowork recommended B, with the
wording given below. The user answered from the surface, before the question was put alone.

**The user's words:** *"B"*

**What is ruled:** B, with the wording as given, entered as item 27 of the standing file's §1:

> 27. **When a series of fresh readers stops** (generalizes the user's ruling of 2026-12-14, 13:22; replaces no rule).
> Where work is checked by fresh readers in turn until no upheld finding is of the first kind, and the third reader
> still has such a finding, no fourth reader runs. The writer names the open subjects those findings fall in and
> settles each one first, by a look-up at its source, putting it to the user as its own question where a real choice
> remains. Then one fresh reader checks the corrections those settlements make, and only those. Then the work goes to
> its surface whatever that reader finds; its upheld findings are answered and corrected as before. A finding is of
> the first kind when it changes what the work decides. For a measurement-design portion, that means what is graded,
> by which value, on which pieces, or what is adopted or not adopted (the ruling of 2026-12-13, 21:23). For other
> work, it means a statement that a decision, a measurement or the code rests on. Every other upheld finding is
> corrected and recorded at the objects without another reader, and each finding's kind is stated, with its reason,
> in its answers file.

**Algorithm:** none. Working-method documentation only: one item added to the standing file's §1. The method
currently decided is the one the standing file's section 3 states.

*Provenance:* the chat of 2026-12-14 from 16:38; the check file named above (in git since commit `25ae32fc8a…`); this
log's entries of 2026-12-13, 21:23 and 2026-12-14, 13:22.

## 2026-12-14, 16:52: a short-form surface ends with its question unless it still needs a check

Given by the user in the chat of the session started 16:38 on 2026-12-14 (`claude-opus-5-5`), in answer to Cowork's
note that both short-form surfaces of the afternoon (15:57 and 16:46) were answered from the surface before the question
was put alone, and that the separate turn had then only added a round trip; no surface was put.

**The user's words:** *"ok. Yes, if you do not need to quality check your decision surface after presenting a first
version of it, then I should answer it directly. If you need to check it after you have presented it, then my answer
comes after your QA."*

**What is ruled:** for the short form (the standing file's §1 item 22, from the ruling of 2026-12-09, 08:10): a surface
that needs no check after it is presented ends with its question and is answered directly; a surface that still needs
its check after it is presented says so at its top, and its question comes alone in a later turn, after that check. One
decision per turn stands. Entered in item 22, replacing its clause *"the question alone in a later turn"* for the short
form. Whether the same holds for full-form surfaces (algorithm decisions, and those the user has named) was asked in
the same chat and is not ruled by this entry.

**Algorithm:** none. Working-method documentation only. The method currently decided is the one the standing file's
section 3 states.

*Provenance:* the chat of 2026-12-14 from 16:38; this log's entries of 2026-12-14, 15:57 and 16:46.

## 2026-12-14, 16:53: the same for full-form surfaces

Given by the user in the same chat, in answer to Cowork's question whether the ruling of 16:52 above, given on the
short form, also holds for full-form surfaces (algorithm decisions, and those the user has named for the full form),
which until then had the choice question in a separate, later turn under the rule of 2026-08-17 and 2026-08-21.

**The user's words:** *"yes"*

**What is ruled:** the ruling of 16:52 holds for both forms. A decision surface that needs no check after it is
presented ends with its question and is answered directly; one that still needs its check after it is presented says
so at its top, and its question comes alone in a later turn, after that check. The surface is still delivered as text
the user has seen, self-contained, with no multiple-choice widget; one decision per turn stands. Entered in the
standing file's §1 item 22, in `docs/rules/conventions.md` (the paragraph on consequential decisions and step 6 of the
decision-surface order) and in `CLAUDE.md`'s line on decision surfaces, the same day.

**Algorithm:** none. Working-method documentation only. The method currently decided is the one the standing file's
section 3 states.

*Provenance:* the chat of 2026-12-14 from 16:38; the entry of 16:52 above.

## 2026-12-14, 16:56: proposal (3), the records of the checking moved out of the measurement-design specification

The surface, in the short form, checked before it was presented and ending with its question (the rulings of 16:52 and
16:53 above), given at about 16:55 in the chat of the session started 16:38 on 2026-12-14 (`claude-opus-5-5`), from §3
of `ratification_surfaces/cowork_five_working_method_proposals_check_2026_12_14.md` re-measured at the specification's
blob `66abc12865…`: the eleven sections recording the fresh-reader checking (§C1.6, §C2.6, §C3.6, §C4.6, §C5.6, §C5.12,
§C5.18, §C5.24, §C6.6, §C6.12, §C6.18) hold 1,439 of the file's 8,182 lines and 144 KB of its 851 KB; those of chapters
1 to 5 were ratified with their chapters, those of chapter 6 were not ruled on; 109 lines elsewhere in the file cite them
by section name; no script under `tools/` names the file or these sections (`git grep` at commit `cc777dede6`). A, move
all eleven in the next gathered specification-edit run; B, the same move as its own Claude Code run now; C, leave them.
Each given with one line towards the objective, towards the principles and on the meta level and cost. Cowork
recommended A.

**The user's words:** *"A"*

**What is ruled:** A. In the next gathered specification-edit run, a script moves each of the eleven sections' text,
words and bytes unchanged, into one record file per chapter under `records/cowork/measurement_design_ch1/` to `ch6/`
(the folders for chapters 1 to 3 created); each section keeps its heading and one pointer line naming where its text now
stands; the script proves the moved text identical to what was removed; a Cowork session verifies the run at the git
objects. Citations of the sections by name stay as they are.

**Algorithm:** none. Documentation only: where the records of the checking are kept; no word of them and no
specification statement changes. The method currently decided is the one the standing file's section 3 states.

*Provenance:* the chat of 2026-12-14 from 16:38; the check file named above (in git since commit `25ae32fc8a…`); the
measurement-design specification at blob `66abc12865…`, at commit `cc777dede6`.

## 2026-12-14, 21:24: the corrected wordings of six claims of ours that go further than the papers they cite

The question, put in plain text at about 21:20 in the chat of the session started 21:04 on 2026-12-14
(`claude-opus-5-5`), after each claim was read at its paper: the standing file's Owed item 4. Most places it names are
in `FRAMEWORK.md` Appendix B, which its banner says is never edited, so the corrections were put for the main text: (1)
§14.1, Koops and others' finding as one study's, after DP-K's wording of 2026-08-31; (2) DP-P and L2-S38's Defense,
Och's held-out pair 11.3 against 17.2 with the development pair 12.2 against 19.6 named as such, and the
measurement-design file's lines 985 to 991 made past with DP-P's present lines; (3) L2's charter, the result quoted as
Catteau and others' given to the one study, Rocher and others, that reports both signs; (4) L0, Raphael and Stoddard
began without voices and proposed a voiced model, rather than *"could not"* add one; (5) and (6) DP-O, its sources
named and Tsushima and others' findings as the paper states them (*"often"*, *"when the model size is small"*). Each
was quoted beside the text it replaces, and the question asked whether the six were adopted as written.

**The user's words:** *"adopted as written"*

**What is ruled:** the six wordings, as written into Edits 4 to 11 of
`records/cowork/edit_lists/edit_list_gathered_specification_fixes_second_2026_12_14.md`. Appendix B of `FRAMEWORK.md`
is not edited.

**Algorithm:** none. Documentation only: what the framework and two specifications say the cited papers found; no
specification statement's rule changes. The method currently decided is the one the standing file's section 3 states.

*Provenance:* the chat of 2026-12-14 from 21:04; the papers held in `docs/research_papers/` (not in git); `FRAMEWORK.md`
at blob `7f10864529…`, the L2 specification at blob `dc40e5cf7e…` and the measurement-design specification at blob
`51abfc3fc9…`, at commit `2a059a730b`.

## 2026-12-14, 21:27: British spellings in the specifications, discarded under principle #10

The surface, in the short form, ending with its question, given at about 21:26 in the chat of the session started 21:04
on 2026-12-14 (`claude-opus-5-5`): the standing file's Owed item 11 (B). A pattern search outside quotations finds
British spellings on about 55 lines of the L2 file, 30 of the L3 file, 20 of the measurement-design file and 35 of
`FRAMEWORK.md` (some in Appendix B), against the American English of `docs/rules/conventions.md` line 8. A, the L2
file only; B, the own text of every specification file and `FRAMEWORK.md`'s main text; C, no edit, the finding
recorded as discarded under #10, the convention still binding all new text. Each given with one line towards the
objective, towards the principles and on the meta level and cost. Cowork recommended C.

**The user's words:** *"C"*

**What is ruled:** C. The British spellings already in the specifications and in `FRAMEWORK.md` are not edited. The
finding is DISCARDED under #10, dated 2026-12-14: a spelling can neither lead to something being built that does not
serve maximum-precision inference nor stop the code being compared with its specification. It is not an open
obligation. The American English of `docs/rules/conventions.md` binds all text written from now on.

**Algorithm:** none. Documentation only, and no word changes. The method currently decided is the one the standing
file's section 3 states.

*Provenance:* the chat of 2026-12-14 from 21:04; the counts by a pattern script over the L2, L3 and measurement-design
specifications and `FRAMEWORK.md` at blobs `dc40e5cf7e…`, `6b1d31e333…`, `51abfc3fc9…` and `7f10864529…`, at commit
`2a059a730b`.

## 2026-12-14, 21:30: *log score* renamed *mean log mass* in the measurement-design specification

The surface, in the short form, ending with its question, given at about 21:29 in the chat of the session started 21:04
on 2026-12-14 (`claude-opus-5-5`): the value M-S55 (e) defines, named *log score* on 13 lines of the measurement-design
file, is a numerical *score*, a new collision `docs/rules/conventions.md` forbids (lines 49 and 60 to 63); the research
M-S55 cites for its form, Korzeniowski and Widmer, calls it the *average log-probability*. A, rename it *mean log mass*
on all 13 lines and add at M-S55 (e) *"Published practice calls the same form the average log-probability (the defense
below)."*; B, keep it as a research name, explained once and annotated at every other use; C, discard under #10. Each
given with one line towards the objective, towards the principles and on the meta level and cost. Cowork recommended
A.

**The user's words:** *"A"*

**What is ruled:** A, written as Edits 15 to 26 of
`records/cowork/edit_lists/edit_list_gathered_specification_fixes_second_2026_12_14.md`. Twelve of the 13 lines name
M-S55's value and take *mean log mass*. On the thirteenth, line 4152, *log score* names the research's value for a model
of durations, not M-S55's, so it takes the research's own words, *an average log-probability of durations*; this was
found when the edits were written, after the ruling, and is put to the user's correction.

**Algorithm:** none. Documentation only: the name of a reported value and one sentence on its published name; what is
measured, on which pieces, and what it stops do not change. The method currently decided is the one the standing file's
section 3 states.

*Provenance:* the chat of 2026-12-14 from 21:04; the measurement-design specification at blob `51abfc3fc9…`, at commit
`2a059a730b`.

## 2026-12-14, 21:32: *figure* for a number, the next word of the OI-229 cleanup as its own step

The surface, in the short form, ending with its question, given at about 21:31 in the chat of the session started 21:04
on 2026-12-14 (`claude-opus-5-5`): a Claude Code report (`records/cc/reports/cc_report_chapter5_portion3_application_2026_12_13.md`
§8 item 2) found *figure* for a number in M-S59 (c) and M-S33 (c); 265 lines of the measurement-design file hold
*figure* or *figures* in both senses, unsorted, in the file that grades the figured-bass figure; principles #17 (f),
#19 and #24 of `CLAUDE.md` use the word for a value; Ruling 30 of
`records/cowork/rulings/cowork_rulings_2026_08_09_fifth_stop.md` fixes the cleanup's order (`docs/rules/conventions.md`
lines 80 to 101). A, the two statements only, in the second gathered list; B, every numerical *figure* in the file, in
that list; C, *figure* as the next word of the OI-229 cleanup, its own step after that list: an inventory derived by
script across `CLAUDE.md`, `ARCHITECTURE.md` and the specifications, sorted by sense and checked by a fresh reader,
then its own surface with the replacement words; D, discard under #10. Each given with one line towards the objective,
towards the principles and on the meta level and cost. Cowork recommended C.

**The user's words:** *"C"*

**What is ruled:** C. Nothing about *figure* goes into the second gathered list. After that list, *figure* is the next
word of the OI-229 cleanup, taken in Ruling 30's order as its own step: the inventory first, by script, sorted by sense
and checked by a fresh reader, then a surface to the user with the replacement words. The step is entered as an owed
item in the standing file.

**Algorithm:** none. Documentation only: which word names a number; no word changes now. The method currently decided
is the one the standing file's section 3 states.

*Provenance:* the chat of 2026-12-14 from 21:04; the measurement-design specification at blob `51abfc3fc9…`, at commit
`2a059a730b`.

## 2026-12-14, 21:40: an applied chord's degree, counted in the temporary key of its target, written into L2's terms table

The question, put in plain text at about 21:39 in the chat of the session started 21:37 on 2026-12-14
(`claude-opus-5-5`), after both passages were read again at their files: the L2 file's terms table (line 56) defines
the degree as *"the scale step of the chord's root relative to the span's tonality"* for every chord, which read
literally makes `V/V` in C major degree II; the L3 file's DCML entry (line 880), ratified 2026-12-12, 17:45, says a
chord with an applied target *"is read in the temporary key of its target, in which L2 counts its degree"*, and L2-S18
(*"V/V in C against V in G"*) and OQ-L3-1's answer, item 3 (`#viio6/iv` is E in C minor; L3 lines 1699 to 1700) count
it the same way. The wording put: the definition's first sentence to read *"**Degree**: the scale step of the chord's
root relative to the span's tonality, or, for a chord with an applied target, relative to the temporary key of its
target (so `V/V` has degree V and applied target V), with any alteration, such as ♭II or ♯IV."*, the rest of the cell
unchanged. The question asked whether it was adopted as written.

**The user's words:** *"adopt as written"*

**What is ruled:** the wording, as written into Edit 27 of
`records/cowork/edit_lists/edit_list_gathered_specification_fixes_second_2026_12_14.md`. The terms table's next
sentence (*"In a minor tonality the steps are counted on the natural-minor collection"*) is not changed: under the
file's reserved-word rule bare *key* means tonality, so a minor temporary key is a minor tonality [reading].

**Algorithm:** none. Documentation only: the terms table brought into line with what the L3 file's ratified DCML entry,
L2-S18 and OQ-L3-1's answer already state. The method currently decided is the one the standing file's section 3
states; on this point, a chord's degree is counted from the span's tonality, and for a chord with an applied target
from the temporary key of that target, the target read as a temporary tonic in the mode of its own quality.

*Provenance:* the chat of 2026-12-14 from 21:37; the L2 specification at blob `dc40e5cf7e…` and the L3 specification
at blob `6b1d31e333…`, at commit `2a059a730b`.

## 2026-12-14, 21:42: two wordings in the measurement-design specification, M-S48 (a)'s two mismatches and *side A*, *side B*

The question, put in plain text at about 21:41 in the chat of the session started 21:37 on 2026-12-14
(`claude-opus-5-5`), after both passages were read at the file and the listing `listing_tavern_pairs_2026_12_12.txt`
was read: (1) in M-S48 (a) (lines 3408 to 3412) the sentence on the DCML vocabulary stands between the two counted
mismatches, so *"and a phrase end ..."* can be read as left out of the count; the wording put numbers the two
mismatches and places the DCML clause inside the first: *"(1) an arrival that ... (L3-S18), the DCML vocabulary being
left out of this count because it never gives that answer at an arrival; and (2) a phrase end that ..."*. (2) §C5.13
names *side A* and *side B* (lines 3230 and 3231, and line 3582, which refers to §C5.13) without saying which file is
which; the listing gives side A as `analysis.txt` and side B as `analysis_B.txt` (8 and 10 WoO 66 rows); the wording
put defines them at the first use of *side* in that sense, line 3223: *"Each side, side A the `analysis.txt` files and
side B the `analysis_B.txt` files, writes 1,067 `||` and 1,110 `Form:` lines."* The question asked whether both were
adopted as written.

**The user's words:** *"adopted as written"*

**What is ruled:** both wordings, as written into Edits 28 and 29 of
`records/cowork/edit_lists/edit_list_gathered_specification_fixes_second_2026_12_14.md`.

**Algorithm:** none, and no rule of the measurement changes. Documentation only: (1) removes a misreading, what is
counted staying the two mismatches the sentence names; (2) names the files the counts were already taken on. The
method currently decided is the one the standing file's section 3 states.

*Provenance:* the chat of 2026-12-14 from 21:37; the measurement-design specification at blob `51abfc3fc9…`, at commit
`2a059a730b`; `records/cowork/measurement_design_ch5/listing_tavern_pairs_2026_12_12.txt`.

## 2026-12-14, 22:39: *value* for *figure* where it names a number, and *works out* for the one verb

The surface, in the short form, ending with its question, given at about 22:38 in the chat of the session started
22:23 on 2026-12-14 (`claude-opus-5-5`), on the inventory ruled at 21:32: `records/cowork/reserved_words/figure_inventory_sorted.tsv`,
derived by `figure_inventory.py` and `figure_inventory_sort.py` beside it from the git objects of commit `70537e5271…`
across `CLAUDE.md`, `ARCHITECTURE.md`, `docs/rules/` (which holds the rule text R1 moved out of `CLAUDE.md` unchanged)
and the six specification files, checked by one fresh reader (`figure_reader_findings.md`, every finding of the
second kind and answered in `figure_reader_findings_answers.md`): 708 occurrences, of which 211 name a number, 435 are
musical, 27 name the word as a word, 26 stand inside a file, element or event name, 8 are numbered pictures in a
paper and 1 is the verb *figures out* (`ARCHITECTURE.md` line 7408). Stated as settled: the musical, word-named and
name rows and the pictures' labels stay as written; former wordings kept in the text stay as written; the two rows
quoting a live passage (F0347, F0682) follow their source. Put: A, *value(s)* on all 211 number rows; B, *number(s)*;
C, a word chosen per row; each given with one line towards the objective, towards the principles and on the meta level
and cost; and *works out* for the verb. Cowork recommended A. The question asked whether A and *works out* were adopted
as written.

**The user's words:** *"yes"*

**What is ruled:** A: on every row the inventory sorts as *number*, *figure* becomes *value* and *figures* becomes
*values*, the rest of each sentence unchanged, except a row standing inside a former wording kept in the text, which
stays as written; *"figures out"* at `ARCHITECTURE.md` line 7408 becomes *"works out"*. The words are entered by an edit
list written against the inventory's rows, applied by route C. Bare *interval* for an uncertainty range, beside several
of these rows, is not part of this ruling (OI-229's own collision).

**Algorithm:** none. Documentation only: which word names a number. What is measured, on which pieces, and what any
value stops do not change. The method currently decided is the one the standing file's section 3 states.

*Provenance:* the chat of 2026-12-14 from 22:23; the inventory files named above, at commit `70537e5271…`.

## 2026-12-15, 08:58: *measured value(s)* on the 27 colliding rows of the *figure* edit list (B)

The surface, in the short form, ending with its question, given at about 08:50 in the chat of the session started
08:28 on 2026-12-15 (`claude-opus-5-5`), on the sort written into §3 of
`records/cowork/edit_lists/edit_list_reserved_word_figure_2026_12_14.md` (*Owed item (1), done*; landed, blob
`5b55119662…`): of the 53 rows `figure_value_neighbors.py` lists, 17 same sense, 13 another sense nearby but reading
right, 23 colliding; and 4 more colliding weakly in the same statements outside its three-line window (F0372, F0373,
F0374, F0394), so 27. Rows 4442 (F0669) and 4608 (F0672) of the measurement-design file are wrong under the bare
replacement whichever word stands, so both alternatives reworded them. Put: A, the ruled *value(s)* kept on all 27, only
those two reworded; B, *measured value(s)* on the 27, with the word order changed at lines 856, 902 and 939 as well;
each row's wording under both given in full, one line towards the objective, towards the principles and on the meta
level and cost. Cowork recommended B. The question named B and A in one sentence; the user's first answer, *"Yes"*
(08:51), did not say which, and was not recorded; Cowork asked once more, naming B.

**The user's words:** *"Adopt B as written"*

**What is ruled:** B, the wordings as given in that chat, row by row:
F0004 (`CLAUDE.md` line 86) and F0044 (`docs/rules/guiding_principles.md` line 130): *"the headline claim is the held-out
measured value."* F0041 (`docs/rules/guiding_principles.md` line 98): *"measured values enter docs only via generated
artifacts"*. In the measurement-design file: F0333 (line 155) *"pieces graded once for the published measured value"*;
F0389 (901) *"graded once, for the measured values that are published"*; F0390 (902) *"The headline is the measured value
on the test pieces (#20)."*; F0391 (915) *"the headline is the held-out measured value (#20)"*; F0392 and F0393 (916)
*"reported its best measured value on the data it was graded on, which makes the measured value optimistic"*; F0394
(939) *"A measured value from test pieces that share a work, or the same music, with any fit or development piece"*;
F0370 (760) the heading of (b), *Two measured values.*; F0371 (763) *"and those measured values are published"*; F0372 (765) *"the
per-annotation measured values show how much that matters"*; F0373 (785) *"the per-annotation measured values are
published with it"*; F0374 (787) *"derived for the pair of measured values"*; F0379 (832) *"its duration is published
beside the measured value"*; F0380 (856) *"A declined moment given a value by the measurement; a measured value of the
key axis published without the declined duration beside it."*; F0661 and F0662 (4202) *"the two measured values need
not be equal [reading]. Both measured values, the withheld mass at a moment and L2-S42's withheld total mass per span,
are published"*; F0668 (4424) *"Both measured values of M-S54 (c), the withheld mass at a moment and"*; F0669 (4442)
*"rival recall is therefore stated with M-S54 (c)'s two measured values of the withheld mass"*; F0672 (4608) *"M-S33
(c)'s two orientations give the same measured value for each of the four values"*; F0674 (4618) *"which takes the
analysis's measured value and the ceiling's on the same pieces"*; F0675 (4620) *"so the two measured values stand on one
duration"*; F0676 (4621) *"while the analysis's measured value on the same piece, formed against the reference side,
keeps it"*; F0677 and F0678 (4625) *"while the analysis's measured value keeps both, so the two measured values then
differ"*. Every other edited row keeps the ruling of 2026-12-14, 22:39 (*value(s)*, the rest of the sentence unchanged).

**Algorithm:** none. Documentation only: which words name a number on 27 rows. What is measured, on which pieces, and
what any value stops do not change. The method currently decided is the one the standing file's section 3 states.

*Provenance:* the chat of 2026-12-15 from 08:28; the ten files at the H4 start blobs of the edit list (commit
`70537e5271…`), read at the file; the edit list's §3 at blob `5b55119662…`.

## 2026-12-15, 17:06: OQ-M26 (1), an unaccounted remainder beside each of an L3 rival's two masses (question 1 of the owed L3 act's surface)

The surface `ratification_surfaces/cowork_l3_oq_m26_m27_surface_2026_12_15.md` (landed, blob `2aff804a7c…`), the L3 act
owed by the ruling of 2026-12-13, 13:15 (the standing file §4, Owed item 16), delivered whole in the chat of the session
started 16:38 on 2026-12-15 (`claude-opus-5-5`), with question 1 alone after it. Question 1 (its §2): A, each of the
two masses of an L3 rival (its mass given L2's principal reading and its marginal mass) is published with its own
unaccounted remainder, and a view read at a position an L3 decision fixes carries L3-S35's remainder of each form in
place of L2's withheld mass and the mass beyond the ranked list, L3-S34's sum-to-one falsifier applying in each form;
B, the remainder beside the marginal mass only, as L3-S35's statement reads. Put as the ratification of a derivation
(L3-S13's withheld rivals take mass from both forms; IC-L1 Ruling 62 item 7; the ground of mass-and-status Ruling 1,
D-295). Cowork recommended A.

**The user's words:** *"yes"*

**What is ruled:** A, with the surface's §5.1 items 1 to 4 as its wordings and §5.2 item 12 (M-S58 (a)) as the rule of
the measurement that follows; the date in those items is this entry's.

**Algorithm:** yes, as L3's specification defines it: L3 publishes a remainder beside its masses given L2's principal
reading (the mass they do not cover), and the views read at a position an L3 decision fixes list L3-S35's remainder of
each form in place of L2's items. No reading L3 decides and no mass already stated changes. One rule of the
measurement changes (M-S58 (a): that remainder published beside the table formed from those masses). Until the edit
list is applied, the currently decided method is the one the standing file's section 3 states, read with this ruling.

*Provenance:* the chat of 2026-12-15 from 16:38; the surface at blob `2aff804a7c…`, read at the git objects of
`e72d1a1b12`.

## 2026-12-15, 17:08: OQ-M26 (2), the continuo-grain figure carries mass one (question 2 of the owed L3 act's surface)

The same surface (blob `2aff804a7c…`), its §3, put alone in its own turn after the ruling of 17:06. A, the
continuo-grain figure (L3-S28), wherever it is published, carries mass one and no unaccounted mass, since nothing it
reads has a rival (L1's spelled intervals above the lowest sounding pitch, S-50; L0's spelling and key signature), and
the status L3-S33 gives a view; B, L3-S34's rule as worded, the mass of L2's published readings with L2's withheld mass
unaccounted; C, facts with no rival exempted from carrying a mass, against L3-S32 and the charter. Put as the
ratification of a derivation. Cowork recommended A.

**The user's words:** *"yes"*

**What is ruled:** A, with the surface's §5.1 items 5 to 7 as its wordings and §5.2 item 14 (M-S54 (d)) as the
measurement's consequence; the date in those items is this entry's.

**Algorithm:** yes, as L3's specification defines it: a mass, one, is stated for the continuo-grain figure where none
was stated; nothing L3 decides changes. In the measurement, M-S54 (d)'s hold on this figure's table lifts and its
existing rules form it, with a single mass bin; no new rule of the measurement. Until the edit list is applied, the
currently decided method is the one the standing file's section 3 states, read with this ruling and that of 17:06.

*Provenance:* the chat of 2026-12-15 from 16:38; the surface at blob `2aff804a7c…`.

## 2026-12-15, 17:09: OQ-M27, the change classes at a silent span's edge (question 3 of the owed L3 act's surface)

The same surface (blob `2aff804a7c…`), its §4, put alone in its own turn after the ruling of 17:08. B, at a boundary
where either span is one L2 publishes as *silent* (L2-S44), L3-S30 publishes the root, quality, figure and
applied-target classes with the named reason *a silent span at this boundary*, counts none of them as a boundary of
its class, and publishes the tonality class from the tonalities L2 publishes for the two spans; A, the four chord
classes published as changed; C, all five with the named reason until L2 settles which tonality a silent span
carries. Put as the ratification of a derivation. Cowork recommended B.

**The user's words:** *"yes"*

**What is ruled:** B, with the surface's §5.1 items 8 and 9 as its wordings, §5.2 items 10, 11 and 13 (M-S52 (b),
M-S58 (h)) as the rules of the measurement that follow, and §5.3 items 15 to 17; the date in those items is this
entry's. With the rulings of 17:06 and 17:08, every question of the surface is answered, and OQ-M26 (1), OQ-M26 (2)
and OQ-M27 are answered as the surface's §5 words them.

**Algorithm:** yes, as L3's specification defines it: L3-S30 is completed for boundaries at a silent span's edge, and
the per-class counts and L3-S31's sums per class take no chord-class boundary there from readings in which the span is
silent. No unit, candidate set, rival or stated mass of L3 changes, and nothing reaches L2. In the measurement, the
analysis's side reads the tonality class at such boundaries, the other four count as a disagreement in the
root, quality, figure and applied-target classes against the ground truth's classes there, and M-S58 (h)'s clause on
those boundaries is removed. Until the edit list is applied, the currently decided method is the one the standing
file's section 3 states, read with this ruling and those of 17:06 and 17:08.

Carried, not decided: which classes L3-S30 publishes at a boundary beside an augmented sixth (the surface §4).

*Provenance:* the chat of 2026-12-15 from 16:38; the surface at blob `2aff804a7c…`.

## 2026-12-15, 18:19: the measurement-design phase's retrospective draws on the full sweep, by the retrospective sitting's own scripts (C)

The surface `ratification_surfaces/cowork_measurement_design_close_surface_2026_12_15.md`, in the full form, delivered
in the chat of the session started 18:05 on 2026-12-15 (`claude-opus-5-5`) and corrected at 18:15 on the user's words
*"I think you mistakenly believe reaching ultimate / prime objective FAST is good. Progress is important but not if it
compromises prime/ultimate objective."*: the first version rated speed towards the ultimate objective and recommended
B; the corrected one rates a route towards the objective by how few of the phase's lessons it can miss, counts speed
as a cost on the meta level, and recommends C. It states as settled by the record: the phase's postcondition met
(`ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md` §3.5); the phase closing with a retrospective
(§3.9 there); the audit next (§3.6), its standing reads put first; and the placements of its §1 item 6. Put: A, the
2026-12-08 precedent's route; B, A plus extracts of the user's words from this log and of the classed errors of the
committed progress versions; C, B plus extracts of the stops, their causes and the findings of the phase's Claude
Code reports and of the lines the reports and surfaces set aside for a later act, all by scripts the retrospective
sitting runs itself on the git objects, each checked by a hand count, each lesson resting on its source line read at
its file. Cowork recommended C.

**The user's words:** *"C"*

**What is ruled:** C, with the surface's §4 (reads, model `claude-opus-5-5` at effort high, ambition: one retrospective
file of numbered proposals, the sitting judging out loud after the extracts whether the reading fits one sitting) and
its §3 as the retrospective's carried agenda. The placements of the surface's §1 item 6 stand with it: P-2 to P-6 of
2026-12-08 and the continuation of the OI-229 cleanup go to this retrospective; the next gathered list of
documentation fixes is written after the retrospective is ratified and applied before the audit opens.

**Algorithm:** none. Order of work and procedure only. The method currently decided is the one the standing file's
section 3 states.

*Provenance:* the chat of 2026-12-15 from 18:05; the surface at blob `34df9271eb…` (landed, not yet in git), read
against the git objects at commit `8f4c24d687`.

## 2026-12-15, 18:52: the measurement-design phase's retrospective ratified as written

The retrospective `cowork_measurement_design_phase_retrospective_2026_12_15.md` (repository root; landed, not yet in
git, blob `f232c9dfcc…`), written by route C (the entry of 18:19 above) and delivered whole in the chat of the session
started 18:36 on 2026-12-15 (`claude-opus-5-5`), with the question whether it is ratified as written, its
recommendation adopted wherever it offers alternatives, or ruled differently on any item.

**The user's words:** *"ratified"*

**What is ruled:** the retrospective as written. P-2 (b) of 2026-12-08 is discarded under #10; P-2 (a), P-3 (for
application runs) and P-5 are recorded as absorbed; P-6 is taken in R-2's form. R-1 to R-11 are adopted with their
recommendations: R-8, alternative B (each remaining reserved word counted in the six specification files before any
further word is chosen); R-11, destination (a) for OQ-M17, OQ-M18, OQ-M19, OQ-M21 and the classes at a boundary beside
an augmented sixth. R-3 changes the rule of 2026-08-21 (one decision per turn) for a surface that needs no check after
it is presented: it ends with all its questions, which may be answered together. R-6 narrows the Cowork read rule to
the device's working tree. R-7's supersession of `cowork_engage_arc_plan.md` for the order of work is ruled. The
routings of the retrospective's §5 stand. Its §7 places each item: R-1, R-3, R-5, R-6, R-7 and R-10 as edits in the
next gathered list of documentation fixes, whose wordings go to the user where none is adopted (the standing file §2
item 5); R-2 from the next progress file on; R-4 and R-8's count by the writer of that list, before it is written; R-9
with Owed item 15; R-11 and §5 items 1 and 6 by the audit's opening surface. With this, the measurement-design phase
is closed (`ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md` §3.9).

**Algorithm:** none. Documentation, records, tooling and order of work only. The method currently decided is the one
the standing file's section 3 states.

*Provenance:* the chat of 2026-12-15 from 18:36; the retrospective at blob `f232c9dfcc…`, read against the git objects
at commit `8f4c24d687`.

## 2026-12-15, 19:15: the reserved-word cleanup reads a sample first (question 1 of the pre-audit cleanup surface, A)

The short-form surface `ratification_surfaces/cowork_pre_audit_cleanup_surface_2026_12_15.md` (landed, not yet in git,
blob `75ffb0c7aa…`), written under R-8 and R-4 of the measurement-design phase's retrospective (the entry of 18:52
above) and delivered whole in the chat of the session started 19:01 on 2026-12-15 (`claude-opus-5-5`). It needed no
check after it was presented, so it ended with all three of its questions (R-3). Question 1: which of the 19 remaining
reserved words the cleanup of OI-229 takes next, given the counts of
`records/cowork/reserved_words/remaining_words_count_2026_12_15.md` (3,382 bare uses in the six specification files,
not sorted into musical and non-musical uses). A, a script draws 10 bare uses of each word (190 in all, a fixed seed),
one sitting reads and sorts each as musical or not, and the user chooses words with each word's estimated non-musical
share and its uncertainty range in hand; B, the six least-used words (*instrument*, *stem*, *dynamic*, *flat*,
*sharpen*, *resolution*; 103 bare uses) sorted whole and their non-musical uses qualified in the next gathered list; C,
no word before the audit. Cowork recommended A.

**The user's words:** *"as recommended"* (in the opening message of the session started 19:15 on 2026-12-15,
`claude-opus-5-5`, answering all three questions together).

**What is ruled:** A. The sample is drawn by the counting script `records/cowork/reserved_words/remaining_words_count.py`
(its form rules, one path), read and sorted in one sitting, and its result goes to the user, who then chooses the words
for the next gathered list. That list is not written before he has chosen.

**Algorithm:** none. Which documentation is edited, and in what order. The method currently decided is the one the
standing file's section 3 states.

*Provenance:* the chat of 2026-12-15 from 19:15; the surface at blob `75ffb0c7aa…`, read against the git objects at
commit `8f4c24d687`.

## 2026-12-15, 19:15: principle #17 (f) does not reach a published study's value (question 2 of the pre-audit cleanup surface, A)

The same surface (blob `75ffb0c7aa…`), its question 2, answered in the same message. The finding: two open questions
of the L2 specification, OQ-L2-34 and OQ-L2-35, quote a published study's numbers by hand, each worded as the study's
own value, and no specification statement rests on either number yet. A, #17 (f) (*"no hand-transcribed measurement
numbers"*) is about this project's own measured values; a published value is cited to its paper and checked at the
paper when a specification statement first rests on it (the standing file §1 item 15); nothing to edit. B, it reaches
them, and each published value enters a specification only through a generated extract of its paper. Cowork
recommended A.

**The user's words:** *"as recommended"*

**What is ruled:** A. Principle #17 (f) reaches this project's own measured values and not a published study's value
cited to its paper. OQ-L2-34 and OQ-L2-35 stand as written. The finding (research lines, finding 4; the placement list
of 2026-12-15, §2) is settled by this ruling.

**Algorithm:** none. A reading of a principle on how numbers enter documents. The method currently decided is the one
the standing file's section 3 states.

*Provenance:* as the entry above.

## 2026-12-15, 19:15: the wordings of R-1, R-3, R-5, R-6, R-7 and R-10 adopted as written (question 3 of the pre-audit cleanup surface)

The same surface (blob `75ffb0c7aa…`), its question 3, answered in the same message: the exact words, at their homes,
of the six rules of the retrospective ruled at 18:52 above whose wording was not adopted with that ruling (the
standing file §2 item 5). Cowork recommended them as written.

**The user's words:** *"as recommended"*

**What is ruled:** the six wordings as the surface's question 3 writes them, at the homes it names: R-1 (the standing
file §2, new item 9, with §1 item 24's clause amended); R-3 (the standing file §1 item 22, `docs/rules/conventions.md`
at its line 349 at the surface's blob, and `CLAUDE.md`'s line on decision surfaces); R-5 (`docs/rules/conventions.md`,
a new paragraph after its line 174); R-6 (`docs/rules/conventions.md`, a new paragraph after its line 416); R-7
(`CLAUDE.md`'s corollaries paragraph, and a new last paragraph of `cowork_engage_arc_plan.md`'s banner); R-10
(`docs/rules/bash_rules.md`, a new paragraph after its last line). Each goes into the next gathered list of
documentation fixes as written. Until that list is applied, each rule stands at the rulings of 18:52 and in these
words, and its homes read as before.

**Algorithm:** none. Rules of the working method only. The method currently decided is the one the standing file's
section 3 states.

*Provenance:* as the entry above.

## 2026-12-15, 19:26: the next gathered list takes *sharpen*, *register*, *tie*, *flat* and *instrument* (the sample's choice, A)

The sample file `records/cowork/reserved_words/remaining_words_sample_2026_12_15.md` (landed, not yet in git, blob
`906beb2d90…`), written under the ruling of 19:15 above (question 1 of the pre-audit cleanup surface, A) and delivered
whole in the chat of the session started 19:15 on 2026-12-15 (`claude-opus-5-5`). It drew 10 bare uses of each of the
19 remaining reserved words (all 5 of *sharpen*; 185 in all), sorted each one as musical, as the verb *to measure*, or
as a non-musical sense the convention says must be qualified, and estimated each word's non-musical share with its 95%
range. Its question: which words go into the next gathered list. A, the five words whose uses are most often
non-musical and that are few (*sharpen*, *register*, *tie*, *flat*, *instrument*; 186 bare uses to sort, about 119
non-musical by the estimate); B, A with *part* and *rest* (632 bare uses to sort); C, A with *part* (454 bare uses to
sort); or other words the user names. Cowork recommended A.

**The user's words:** *"My answer to the sample's choice: A."* (in the opening message of the session started 19:26 on
2026-12-15, `claude-opus-5-5`).

**What is ruled:** A. The next gathered list takes *sharpen*, *register*, *tie*, *flat* and *instrument*. Each word's
bare uses in the six specification files (Appendix B of `FRAMEWORK.md` left out) are sorted whole when its edit list is
written; its non-musical uses are qualified as `docs/rules/conventions.md` lines 60 to 79 say, or, for a verb use the
convention gives no qualified form for, reworded with the wording put to the user; uses inside kept former wordings or
inside quotation marks stand as they are. The other fourteen words are not in that list.

**Algorithm:** none. Which documentation is edited. The method currently decided is the one the standing file's
section 3 states.

*Provenance:* the chat of 2026-12-15 from 19:26; the sample file at blob `906beb2d90…`, its staged copy hashed equal to
that blob in this sitting.

## 2026-12-15, 19:54: the non-musical uses of *register* are written *the decisions register* and *the citation register* (question 1 of the five words' wording questions)

The record `records/cowork/reserved_words/five_words_sort_2026_12_15.md` (landed, not yet in git, blob `97b09e4169…`),
written under the ruling of 19:26 above, sorted the 53 bare uses of *register* in the six specification files
(Appendix B of `FRAMEWORK.md` left out): 7 musical, 20 inside quotations, 1 inside a kept former wording, 25 to edit.
The convention names only *the open-items register*, so their wording was put to the user, in the chat of the session
started 19:40 (`claude-opus-5-5`), with all 25 uses quoted: *the decisions register* (before a noun,
*decisions-register*) for the 16 uses meaning the decisions register, five of them by Cowork's reading; *the
citation register* (`FRAMEWORK.md`'s own name, line 1840) for the 8 uses meaning the research folder's list of
sources, one of them (line 1895) by reading and one (line 1840) already qualified; *counts as* for the verb at
`FRAMEWORK.md` line 1299. Naming the file (*`DECISIONS.md` entry*) was set aside, because `DECISIONS.md` is the index
and entries also live in the `decisions/` group files.

**The user's words:** *"yes"* (2026-12-15, 19:54, in answer to *"Do you approve this wording for the 25 uses,
including the five that rest on my reading?"*).

**What is ruled:** the 25 uses take the wordings in the record's table *"register, the wording put to the user"*, the
five read uses included. Consequence carried to the dispatch: `QUALIFIERS` in `remaining_words_count.py` gains
*decisions* and *citation* for *register* (the record's finding 2).

**Algorithm:** none. Which documentation is edited. The method currently decided is the one the standing file's
section 3 states.

*Provenance:* the chat of 2026-12-15 from 19:40; the record at blob `97b09e4169…`.

## 2026-12-15, 19:56: *tie* in the sense of an equality is written *equality* and *are equal* (question 2 of the five words' wording questions)

The record `records/cowork/reserved_words/five_words_sort_2026_12_15.md` (blob `97b09e4169…`) sorted the 99 bare uses
of *tie*: 59 musical, 5 inside quotations, 4 inside kept former wordings, 31 to edit. Of the 31, 20 name the act of
choosing between equal readings (its flag, rule or order) and take the convention's *tie-break*; 11 name the equality
itself, for which the convention gives no form. Their wording was put to the user in the chat of the session started
19:40 (`claude-opus-5-5`), each of the 11 sentences shown as it would read: *equality* for the noun, *are equal* for
the verb, *is resolved* for *is broken* where an equality is the subject, and *exactly equal candidate scores* for
`FRAMEWORK.md`'s *exact score ties* (lines 1016 and 1711). The ruled precedent (Ruling 1 of the axis ratification
surface 3: *"two notes would reach the same points"*) was shown, with why it fits none of the noun uses.

**The user's words:** *"yes"* (2026-12-15, 19:56, in answer to *"Do you approve equality and are equal for these 11
uses, and exactly equal candidate scores for the two FRAMEWORK.md lines?"*).

**What is ruled:** the 11 uses take the wordings in the record's table *"tie, the wording put to the user"*.

**Algorithm:** none. Which documentation is edited. The method currently decided is the one the standing file's
section 3 states.

*Provenance:* the chat of 2026-12-15 from 19:40; the record at blob `97b09e4169…`.

## 2026-12-15, 19:56: *sharpen* is written *makes … more precise*, *strengthened* and *refined* (question 3 of the five words' wording questions)

The record `records/cowork/reserved_words/five_words_sort_2026_12_15.md` sorted the 5 bare uses of *sharpen*: all
non-musical, none inside a quotation or a kept former wording, all 5 to edit; the convention gives no qualified form.
Their wording was put to the user in the chat of the session started 19:40 (`claude-opus-5-5`), each sentence shown
as it would read: `FRAMEWORK.md` line 317, *makes the harmonic analysis more precise*; line 538, *its ground is
strengthened*; L0/L1 lines 428 and 509, *Given (charter), refined.*; L0/L1 line 1698, *S-44's proxy hazard,
refined.* The three uses of *refined* changed the record's first proposal (*made more precise*, *stated more
precisely*), because the L0/L1 file's source-class labels are single past-tense words (*derived*, *extended*).

**The user's words:** *"yes"* (2026-12-15, 19:56, in answer to *"Do you approve these five wordings, with refined at
L0/L1 lines 428, 509 and 1698?"*).

**What is ruled:** the 5 uses take those wordings; the record's rows 2625 to 2627 are updated to *refined* in this
sitting.

**Algorithm:** none. Which documentation is edited. The method currently decided is the one the standing file's
section 3 states.

*Provenance:* the chat of 2026-12-15 from 19:40; the record as amended in this sitting.

## 2026-12-15, 19:57: *flat* in three senses the convention's *featureless* does not fit is written *unnested*, *absent* and *as one level* (question 4 of the five words' wording questions)

The record `records/cowork/reserved_words/five_words_sort_2026_12_15.md` sorted the 12 bare uses of *flat*: 5
musical, 2 inside quotations, 5 to edit. Two (the voice-leading axis file's lines 672 and 675, a profile with no
peaks) take the convention's *featureless*. Three have senses *featureless* would change, and their wording was put
to the user in the chat of the session started 19:40 (`claude-opus-5-5`), each sentence shown as it would read:
`FRAMEWORK.md` line 1307, *an unnested sequence* (against a recursive grammar); L2 lines 611 to 612, *a repertoire
whose gradient is absent*; the measurement-design file's line 3596, *the annotation is read as one level*. The two
uses taking *featureless* were shown beside them.

**The user's words:** *"yes"* (2026-12-15, 19:57, in answer to *"Do you approve unnested, absent and as one level for
the three uses above?"*). An earlier *"yes"* of 19:57, sent before this question was shown, was not taken as an answer.

**What is ruled:** the 3 uses take those wordings. With the rulings of 19:54 and 19:56 above, every wording the
record put to the user is answered; the record's 73 edits stand as its tables give them.

**Algorithm:** none. Which documentation is edited. The method currently decided is the one the standing file's
section 3 states.

*Provenance:* the chat of 2026-12-15 from 19:40; the record at blob `566747136b…`.

## 2026-12-15, 20:09: *the entry carried beside L2-S44's Ruling 2* in M-S52 (b) (Owed item 21; Edit 6 of the third gathered list)

The gathered list `records/cowork/edit_lists/edit_list_gathered_specification_fixes_third_2026_12_15.md` (landed, not
yet in git, blob `d5cc24d53b…`), written by the session started 19:58 on 2026-12-15 (`claude-opus-5-5`), carries Owed
item 21 as its Edit 6. M-S52 (b) of the measurement-design file (line 3960 at blob `9a42c2a6d0…`) reads *"the note
carried beside L2-S44's Ruling 2"*, a bare *note* in the sense *remark*, which `docs/rules/conventions.md` (lines 65 to
66) forbids. The convention gives *remark*, *annotation* or *entry*; M-S52 (b) was worded by the ruling of 17:09
above, so the word was put to the user (the standing file §2 item 5), in that session's chat, with the passage
quoted. Cowork recommended *entry*, the name the record gives the passages placed beside a statement; *annotation*
would collide with the ground truth's labels in that file, and *remark* would be a second name for the same thing.

**The user's words:** *"yes"* (2026-12-15, 20:09, in answer to *"Do you approve "the entry carried beside L2-S44's
Ruling 2" for M-S52 (b)?"*).

**What is ruled:** M-S52 (b) reads *"the entry carried beside L2-S44's Ruling 2"*, as Edit 6 of the list writes it.
The same phrase in OQ-M27's kept former wording stays as history.

**Algorithm:** none. Which documentation is edited. The method currently decided is the one the standing file's
section 3 states.

*Provenance:* the chat of 2026-12-15 from 19:58; the list at blob `d5cc24d53b…`.

## 2026-12-15, 21:36: R-5's paragraph placed after line 253 of `docs/rules/conventions.md`, not line 174 (Edit 10 of the third gathered list)

The pre-audit cleanup surface (`ratification_surfaces/cowork_pre_audit_cleanup_surface_2026_12_15.md`, answered *as
recommended* at 19:15 above) placed R-5's paragraph *"after line 174, the paragraph on how far documentation sync
reaches"*, and the third gathered list's Edit 10 did so. The session started 21:11 on the progress file ("Next",
item 1), writing the pre-audit dispatch (`claude-opus-5-5`), found by running the run's decisions-register acts on a
clone of the central repository at `8f4c24d687…`: the paragraph after line 174 begins *"**★ AND IT BEARS ON A GATE
VERDICT** … THIS rule decides what PHASE 1 OWES"*, whose *"IT"* and *"THIS rule"* mean the rule of line 158; with R-5
between them a reader takes them as R-5. And `tools/audit/decisions/gen_true_half_reach.py --check` and
`gen_true_half_reach_rows.py --check`, both passing, quote that rule from its opening words to *"**★ AND IT BEARS ON A
GATE VERDICT"*, so they fail, and regenerating their files would record R-5 as part of that rule's text. Put to the
user in that chat as a surface with three ways: (A) after line 174, as adopted; (B) after line 253, the last line of
the same list item, where no later paragraph of the item points back; (C) a list item of its own. Recommended: B,
measured on the clone: both checks stay as at the start.

**The user's words:** *"B"* (2026-12-15, 21:36).

**What is ruled:** R-5's paragraph, worded as the surface writes it, follows line 253 of `docs/rules/conventions.md`
(at blob `c08bfbc5e8…`), inside the same list item; Edit 10 is rewritten so.

**Algorithm:** none. Where a rule of the working method is written. The method currently decided is the one the
standing file's section 3 states.

*Provenance:* the chat of 2026-12-15 from 21:11.

## 2026-12-16, 01:39: the audit's blind passes are carried out by executing sessions (question 1 of the audit's standing-reads surface, A)

The full-form surface `ratification_surfaces/cowork_audit_standing_reads_surface_2026_12_16.md` (landed, not yet in git, blob `e249aa09a9…`), the audit's opening surface under ruling 5 of
2026-11-27 (the standing file §1 item 9) and the retrospective's §7, delivered in the chat of the session started 01:25
on 2026-12-16 (`claude-opus-5-5`). It needed no check after it was presented, so it ended with all four of its
questions (R-3). Question 1: who carries out the blind passes of `cowork_audit_protocol.md` (P5, P8), given that the
progress file and the standing file, mandatory start reads of every Cowork sitting, name suspects, and that the
self-check of `CLAUDE.md` reads `DEFECT_TYPES.md`. A, executing sessions (Claude Code, or a fresh session of another
kind for the second pass) booted from `CLAUDE.md` and their dispatch alone; B, fresh Cowork sittings from a curated boot
list, the carried items moved out of the two files behind a pointer; C, blinding set aside for this audit. Cowork
recommended A.

**The user's words:** *"as recommended"* (2026-12-16, 01:39, answering all four questions together).

**What is ruled:** A. Each blind pass is a dispatch to an executing session that boots from `CLAUDE.md` and its dispatch
alone. Before release, a script cross-checks the dispatch's required reads and its body against every withholding
requirement (P5, DT-20); the script is checked once against a hand check before it carries load. The open-items detail
files, the list of what is carried to the audit and `DEFECT_TYPES.md` enter with the second pass, not the first. A
first-pass session makes its freeze commit before it runs `CLAUDE.md`'s self-check. Cowork sittings write, check and
adjudicate, with their start reads unchanged.

**Algorithm:** none. How the audit is run and what its sessions read. The method currently decided is the one the
standing file's section 3 states.

*Provenance:* the chat of 2026-12-16 from 01:25; the surface at blob `e249aa09a9…`, read against the git objects at
commit `ba72321172`.

## 2026-12-16, 01:39: the per-row verdicts are written by Sonnet first, its error rate measured (question 2 of the audit's standing-reads surface, B)

The same surface (blob `e249aa09a9…`), its question 2, answered in the same message: on which model the executing
sessions write the verdict for each row of the audit's inventory (P2). A, Opus throughout; B, Sonnet on the first
portion of the inventory, its error rate measured by P6's random sample verified in depth by Opus, and Opus for the
remaining rows only if that rate exceeds a threshold declared before the portion is run; C, Codex with Sol 6.2.
Cowork recommended B.

**The user's words:** *"as recommended"*

**What is ruled:** B. The threshold, and which rows make the first portion, are put on the next surface (how the audit
is cut and ordered), with the inventory's size, before the portion is run.

**Algorithm:** none. The model of the audit's executing sessions. The method currently decided is the one the standing
file's section 3 states.

*Provenance:* as the entry above.

## 2026-12-16, 01:39: Claude Code with Sonnet for the audit's mechanical batches, Codex when the user says credits are low (question 3 of the audit's standing-reads surface, A)

The same surface (blob `e249aa09a9…`), its question 3, answered in the same message, answering the retrospective's §5
item 6: which of the audit's mechanical batches go to Codex with Sol 6.2. A, Claude Code with Sonnet by default, Codex
for a batch that makes no commit once the user says Claude credits are low; B, Codex by default for every batch that
makes no commit. Cowork recommended A.

**The user's words:** *"as recommended"*

**What is ruled:** A. A batch done by Codex is an untrusted draft, landed and committed by Claude Code and checked at
the files (the standing file §1 items 2 and 23). The user may switch any batch to Codex at any time.

**Algorithm:** none. The routing of mechanical work. The method currently decided is the one the standing file's
section 3 states.

*Provenance:* as the entry above.

## 2026-12-16, 01:39: five recorded lessons become rules of how the audit is run; DT-17 and DT-22 stay catalog signatures (question 4 of the audit's standing-reads surface, B)

The same surface (blob `e249aa09a9…`), its question 4, answered in the same message, answering the retrospective's §5
item 1 and the pending rows of `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §3: which of DT-17, DT-20, DT-21, DT-22, DT-26,
C31's half (a) and C40's method half become constraints or stop rules of the audit. A, all seven; B, all but DT-17 and
DT-22, which name defect types and would hand the blind first pass a portion of the catalog P8 withholds, P3 covering
them in that pass; C, none now. Cowork recommended B.

**The user's words:** *"as recommended"*

**What is ruled:** B. DT-20, DT-21, DT-26, C31's half (a) and C40's method half become constraints or stop rules of the
audit, each stated without its recorded instances. DT-17 and DT-22 stay catalog signatures for the second pass (P8).
C45's reading three stays pending until tuning; the other DT rows are recorded as absorbed through the self-check. The
wordings are not adopted here: they go to the user with the edit list that writes them into
`PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2 (the standing file §2 item 5).

**Algorithm:** none. Rules of how the audit is run. The method currently decided is the one the standing file's
section 3 states.

*Provenance:* as the entry above.

## 2026-12-16, 09:05: which code P9 leaves out of the audit (question 1 of the audit's cut-and-order surface, B)

The short-form surface `ratification_surfaces/cowork_audit_cut_and_order_surface_2026_12_16.md` (landed, not yet in
git, blob `ef7888b91d…`), checked by two fresh readers in turn before it was presented (the standing file §1 item 27),
delivered in the chat of the session started 08:38 on 2026-12-16 (`claude-opus-5-5`). It needed no check after it was
presented, so it ended with all six of its questions. Question 1: which code P9 leaves out of the audit, given two
open retirement maps (R1 to R10, OI-65; the joint estimator's six-item map with the legacy path OI-180's note names)
and OI-259's record that R1 to R10's fate is left to the fix plan. A, what either map names; B, what the six-item map
and OI-180's legacy path name, code that only R1 to R10 names audited with its verdict recording RETIRES(R<n>); C,
everything audited, P9's partition set aside; D, OI-259 put to the user first. Each exemption follows a settling step,
function by function, and a row the step cannot settle is audited. Cowork recommended B.

**The user's words:** *"A"* (09:04), which Cowork asked him to place, then *"sorry, I go with all of your
recommendations"* (2026-12-16, 09:05, answering all six questions together).

**What is ruled:** B. P9's partition is made against the six-item map and the legacy path OI-180's note names, settled
function by function before the inventory is cut, never reaching the joint estimator module (P9's boundary ruling);
code that only R1 to R10 names is audited, its verdict recording RETIRES(R<n>).

**Algorithm:** none. The audit's scope. The method currently decided is the one the standing file's section 3 states.

*Provenance:* the chat of 2026-12-16 from 08:38; the surface at blob `ef7888b91d…`, read against the git objects at
commit `65c6a95e60`.

## 2026-12-16, 09:05: the measurement tools that enter the audit (question 2 of the audit's cut-and-order surface, B)

The same surface (blob `ef7888b91d…`), its question 2: whether population B, the 144 measurement tools, enters the
audit. A, not now; B, the 45 files outside the flagged class (the class's 30 cited members, nine data files, six
tests) and `tools/stage5_fit_driver.py`, held by a caller, the other 98 flagged files waiting for their fact check; C,
all 144. Cowork recommended B.

**The user's words:** as the entry above.

**What is ruled:** B. The 46 files enter (4,539 rows), each compared with the measurement-design file where it
computes what that file specifies, and given a disposition outside a charter otherwise; the 98 others enter only if
their fact check keeps them.

**Algorithm:** none. The audit's scope. The method currently decided is the one the standing file's section 3 states.

*Provenance:* as the entry above.

## 2026-12-16, 09:05: code outside the module that calls into it enters the audit, found by a caller scan (question 3 of the audit's cut-and-order surface, A)

The same surface (blob `ef7888b91d…`), its question 3: whether code outside the module that includes or calls it
enters the audit. A, the functions that call into the module, found by a caller scan over the whole of `src/` outside
the module, reconciled as DT-26 requires and checked once against a hand count; B, the 26 including files whole; C, out.
Cowork recommended A.

**The user's words:** as the entries above.

**What is ruled:** A. The caller scan is added to the inventory generator as a mechanical batch, checked once against
a hand count before it carries load (#19); the rows it finds are sized and enter the audit.

**Algorithm:** none. The audit's scope and a measurement tool. The method currently decided is the one the standing
file's section 3 states.

*Provenance:* as the entries above.

## 2026-12-16, 09:05: write-back code is audited as a consumer of the published facts (question 4 of the audit's cut-and-order surface, A)

The same surface (blob `ef7888b91d…`), its question 4: the scope of the code that writes the reading back into the
score, for which no charter of `FRAMEWORK.md` §5 exists. A, audited as a consumer, after L3 and the voice-leading axis,
the absent charter recorded once as a finding; B, out; C, a charter written first. Cowork recommended A.

**The user's words:** as the entries above.

**What is ruled:** A.

**Algorithm:** none. The audit's scope and order. The method currently decided is the one the standing file's section
3 states.

*Provenance:* as the entries above.

## 2026-12-16, 09:05: the first portion is the L0 and L1 rows, after the mixed files' functions are tagged by layer (question 5 of the audit's cut-and-order surface, B)

The same surface (blob `ef7888b91d…`), its question 5, left to it by ruling (2) of 01:39: which rows make the first
portion. A, L0 and L1 with each mixed file placed whole by its first charter; B, the functions of the 25 mixed files
tagged by layer first (a mechanical batch with a second tagger's sample, also DT-21's re-verification of those files),
then the L0 and L1 rows only; C, a random portion. Cowork recommended B.

**The user's words:** as the entries above.

**What is ruled:** B. The first portion is cut after question 1's settling step.

**Algorithm:** none. The audit's order. The method currently decided is the one the standing file's section 3 states.

*Provenance:* as the entries above.

## 2026-12-16, 09:05: the threshold, 5% on the upper bound, 120 rows checked by Opus in every portion (question 6 of the audit's cut-and-order surface, A)

The same surface (blob `ef7888b91d…`), its question 6, left to it by ruling (2) of 01:39: the threshold above which
Opus takes over, and how often Sonnet's error rate is measured. A, 5% judged on the upper bound of the 95% Wilson
interval, a random sample of 120 rows per portion (every row of a smaller portion) drawn by a seed recorded first and
checked by Opus; B, the first portion only, 60 rows, 5% on the point estimate; C, as A at 2% with 200 rows. Cowork
recommended A.

**The user's words:** as the entries above.

**What is ruled:** A, with its two extensions of ruling (2): the rate is measured in every portion, and a portion whose
bound exceeds 5% (more than one disagreement in 120) has its rows rewritten by Opus, who then writes the rest.

**Algorithm:** none. The audit's conduct. The method currently decided is the one the standing file's section 3
states.

*Provenance:* as the entries above.

## 2026-12-16, 11:17: the batch tool's diagnostic options neither keep code in the audit nor take it out (question 1 of the audit's settling surface, C)

The short-form surface `ratification_surfaces/cowork_audit_settling_surface_2026_12_16.md` (landed, not yet in git,
blob `09396a535f…`), checked by a fresh reader before it was presented, delivered in the chat of the session started
09:08 on 2026-12-16 (`claude-opus-5-5`), ending with all three of its questions. Question 1: what the batch tool's
diagnostic options count as in ruling (1)'s settling step. Strict, production callers (5 module functions exempt, 24
rows); C, neither production nor the legacy arm, so code only they run is audited as unreached (203 functions and 95
types exempt, 2,735 rows of A, 12 caller units outside the module); wide, the legacy arm (304 functions and 168 types,
3,739 rows). Cowork recommended C, as a reading, not as the ruling's literal test.

**The user's words:** *"as recommended"* (2026-12-16, 11:17, answering all three questions together).

**What is ruled:** C. The diagnostic options are treated as tests are: they run code, but no production output depends
on them. The settling record's reading C (`records/cowork/audit_settling/settling_record_2026_12_16.md`, output
`out/rows_settled_reading_c.csv`) is the settling step's result.

**Algorithm:** none. The audit's scope. The method currently decided is the one the standing file's section 3 states.

*Provenance:* the surface above; the user's words in the session's chat.

## 2026-12-16, 11:17: mixed units with an L0 or L1 charter go in the first portion (question 2 of the audit's settling surface, A)

The same surface (blob `09396a535f…`), its question 2: where the six mixed units whose charters include L0 or L1 and
that stay in the audit go (`buildGrid`, `buildEventMeasMap`, `buildAdapterFacts`, `analyzeSectionFromRecord`, and the
file scopes of `regiontonecollector.h` and `regiontoneprimitives.cpp`; 64 rows). A, the first portion, each row
compared there with every charter of its unit; B, each of their charters' portions; C, the portion of their last
charter. Cowork recommended A.

**The user's words:** as the entry above.

**What is ruled:** A.

**Algorithm:** none. The audit's order. The method currently decided is the one the standing file's section 3 states.

*Provenance:* as the entry above.

## 2026-12-16, 11:17: the caller units outside the module are tagged by unit before the first pass (question 3 of the audit's settling surface, A)

The same surface (blob `09396a535f…`), its question 3: the scan's caller units outside the module, which carry no
layer tag (56 outside tests, 12 of them exempt under C; 99 in test files, not rows of the audit). A, tagged by unit
first under the unit taggers' brief with a second tagger's sample, their L0 and L1 units joining the first portion; B,
after the layers, with write-back, as seams. Cowork recommended A.

**The user's words:** as the entries above.

**What is ruled:** A. The tagging runs in a Claude Code batch with the first portion's mechanical cut.

**Algorithm:** none. The audit's order. The method currently decided is the one the standing file's section 3 states.

*Provenance:* as the entries above.

## 2026-12-16, 13:07: the mixed outside unit `notationcomposingbridgehelpers.h` stays in the first portion (question 1 of the audit's rules-wordings surface, A)

The short-form surface `ratification_surfaces/cowork_audit_rules_wordings_surface_2026_12_16.md` (landed, not yet in
git, blob `b1105f78d9…`), checked by two fresh readers before it was presented, delivered in the project chat by the
session started 12:22 on 2026-12-16 (`claude-opus-5-5`), ending with both its questions. Question 1: the one caller unit
outside the module that the first portion's run tagged `mixed` with an L0 or L1 charter, the file scope of
`src/notation/internal/notationcomposingbridgehelpers.h` (charters L0, L1, L2 and write-back; 3 rows), placed in the
first portion by the dispatch writer's reading of ruling (3) of 11:17. A, it stays, each row compared there with every
charter of its unit, as ruling (2) of 11:17 treats the module's mixed units; B, it comes out and goes to the portion of
its next charter, L2, the row list going from 293 rows to 290. Cowork recommended A.

**The user's words:** *"as recommended"* (2026-12-16, 13:07, answering both questions together).

**What is ruled:** A. `tools/audit/specaudit/portion1_rows.csv` stands as committed in `d9d66a2039`.

**Algorithm:** none. The audit's order. The method currently decided is the one the standing file's section 3 states.

*Provenance:* the surface above; the user's words in the project chat.

## 2026-12-16, 13:07: the five rules of how the audit is run, adopted as worded (question 2 of the audit's rules-wordings surface, A)

The same surface (blob `b1105f78d9…`), its question 2: the wordings that ruling (4) of 2026-12-16, 01:39 (B) left to
the user, of the five rules taken from DT-20, DT-21, DT-26, C31's half (a) and C40's method half, with the edit list
`records/cowork/edit_lists/edit_list_audit_rules_2026_12_16.md` that writes them into
`PHASE_CONSTRAINTS_AND_STOP_RULES.md` as its §2.2. A, adopted as written; B, amended in the user's words. Cowork
recommended A.

**The user's words:** as the entry above.

**What is ruled:** A. The five rules stand as the surface's §2 words them, for the audit phase; a blind pass's dispatch
carries their bodies only. The edit list is applied by the next Claude Code run, its placeholders filled from this
entry.

**Algorithm:** none. Rules of how the audit is run. The method currently decided is the one the standing file's
section 3 states.

*Provenance:* as the entry above.

## 2026-12-16, 15:13: a premise fixed by a ruling, not research, takes the new word RULED (decision card, A)

The P6 check of the first blind pass over the first portion
(`records/cowork/audit_pass1/p6_sample_check_portion1_2026_12_16.md`) found that the dispatch gave the premise family
no word for a condition a ratified specification statement or a ruling fixes with no research cited, and that the pass
had read such premises as THEORY. The rewrite's dispatch needed the word settled first. A decision card in the thread
of the session started 15:05 (`claude-opus-5-5`) asked: *"Which word should a premise get when a ruling, not
research, fixes it?"* A, add a word, RULED: premises fixed by a ratified statement or ruling get RULED, plain
definitions get FACT; B, keep THEORY for anything a specification statement fixes; C, use FACT for both. Cowork
recommended A.

**The user's words:** the tap on option A, *"Add a word, RULED"* (2026-12-16, 15:13).

**What is ruled:** A. In the audit's premise family, `RULED` is a condition fixed by a ratified specification statement
or by a ruling stated in the pass's reads, with no research cited for that point; `FACT` covers a condition the code or
a measurement bears out, or one true by definition; `THEORY` is kept for cited published research; `ASSUMPTION` is none
of these. For the audit this extends P2's premise set and principle 17 (a)'s FACT; the rewrite's dispatch
(`records/cc/instructions/cc_instruction_audit_rewrite1_portion1_2026_12_16.md`) and its check carry it.

**Algorithm:** none. The audit's rubric. The method currently decided is the one the standing file's section 3 states.

*Provenance:* the decision card and the chat of 2026-12-16 from 15:05; the P6 record above.

## 2026-12-16, 16:35: the adjudication of the first portion's findings, three questions, as recommended

The adjudication of the Opus rewrite's 79 findings over the first portion
(`records/cowork/audit_rewrite1/adjudication_rewrite1_portion1_2026_12_16.md`, with its `.csv`) sorted them by the
ruled method (`cowork_spec_code_audit_adjudication_method.md`: the arm question first, then the standard, then the
class) and put three questions in the project chat (2026-12-16, about 16:30). (1) Adopt the sort and its routes: 37
findings of live code against the ratified L0/L1 specification and 23 of L1 items never built go to the fix plan; 8
reached only through the legacy arm retire with it and owe no fix; 7 apparatus findings are rowed; F-1 and F-14 go
elsewhere (question 2); F-33 goes to L3's portion. (2) F-1 (write-back has no charter) and F-14 (the chord-track staff
found by its name) go to the phase-3 inventory of decisions never taken. (3) F-2 (on a transposing part shown
transposed the note model reads the written spelling) is kept in the fix plan's order, or fixed now as a one-off.
Cowork recommended yes, yes, and the fix plan's order.

**The user's words:** *"as recommended"* (2026-12-16, 16:35).

**What is ruled:** (1) the sort and its routes are adopted as the adjudication record states them, with its three
corrections (F-23 and F-39 narrower; F-28 and F-29 not live; `NoteModel::extend` legacy-only, no placement owed) and
its two cautions (the joint arm's fixes move with the training extraction and a refit; the legacy-only reader of the
boundary marks must be replaced by the L1 build before the legacy arm retires). (2) F-1 and F-14 go to the phase-3
inventory of decisions never taken; the audit decides neither. (3) F-2 stays in the fix plan's order, after the
audit; no one-off fix now.

**Algorithm:** none. No code is changed by these rulings.

*Provenance:* the project chat of 2026-12-16 from 16:30; the adjudication record above.

## 2026-12-16, 20:39: the second pass over the first portion, two questions, as recommended

The Cowork side's check of the audit's second pass over the first portion
(`records/cowork/audit_pass2/pass2_judgment_portion1_2026_12_16.md`) put two questions in the project chat (2026-12-16,
about 20:38). (1) The pass moved four constants of `jointfactadapter.cpp` (lines 53, 56 twice, 58) from ESTABLISHED to
UNCLEAR. P2 gives UNCLEAR one meaning, consumer status ambiguous, and sends it to the user; each value is fixed by
definition and the defect is that each is a copy. Keep ESTABLISHED, record the four copies as DT-3 findings, and count
0 verdict errors from this pass; or take UNCLEAR. (2) Add a catalogue type for a comment that states the wrong arm
(four instances in the portion's files). Cowork recommended keeping ESTABLISHED, and adding the type.

**The user's words:** *"As recommended"* (2026-12-16, 20:39).

**What is ruled:** (1) The four verdicts stay ESTABLISHED; hits H-9 to H-12 of the pass stand as DT-3 findings (fix
plan, class 1); the pass's disagreements count 0 verdict errors toward the audit's error estimate (P6). UNCLEAR stays
the information-loss sweep's word, not a constant's. (2) `DEFECT_TYPES.md` gains DT-27, a wrong-arm comment, with the
four instances as its founding record; the row is written by Cowork and landed by Claude Code.

**Algorithm:** none. No code is changed by these rulings.

*Provenance:* the project chat of 2026-12-16 from 20:37; the check record above.

## 2026-12-17, 07:13: P4 over the first portion, two questions, as recommended; the first portion signed off

The Cowork side's check of P4's fire counts over the first portion
(`records/cowork/audit_p4/p4_judgment_portion1_2026_12_17.md`) put two questions in the project chat (2026-12-17, about
07:12). (1) The 361 DCML chorale files store fermatas as chord articulations, which `chordHasFermata`
(`note_model.cpp:73-86`) does not read, so no chorale fermata reaches the analysis: route it to the fix plan like the
other live findings, with a note to establish later which measurements ran on such files, or look into it now.
(2) Certify the first portion as audited, its findings carried by the fix plan, the six pedal branches recorded as
counted on no score. Cowork recommended the fix plan, and yes.

**The user's words:** *"As recommended"* (2026-12-17, 07:13).

**What is ruled:** (1) The fermata finding is class 1 and goes to the fix plan, with the note that which measurements
ran on articulation-encoded fermatas is to be established there. (2) **The first portion of the audit (the 293 rows of
L0 and L1, `tools/audit/specaudit/portion1_rows.csv`) is certified as audited**: both passes of P8 done, P6 measured,
P4 counted, its findings routed by the rulings of 2026-12-16 16:35 and 20:39 and this one; the six pedal branches
(`metricweights.cpp:147`, `:152`, `:158`, `:163`, `:173`, `note_model.cpp:409`) are recorded as exercised by no score of
either set.

**Algorithm:** none. No code is changed by these rulings.

*Provenance:* the project chat of 2026-12-17 from 07:11; the check record above.

## 2026-12-17, 07:45: the second portion's blind pass is one portion written in nine runs (question in the project chat, A)

The Cowork session started 07:14 (`claude-opus-5-5`) put one question in the project chat (2026-12-17, about 07:40):
the second portion (L2) holds 2,643 rows, about nine times the first, too many for one Opus session. A, one portion
written in 8 runs by folder (213 to 421 rows each, each with its own freeze commit) and a 9th run that locates L2-S1
to L2-S49, then one P6 sample of 120 over the whole portion and one adjudication, second pass and P4; B, each run its
own portion with its own sample and cycle; C, one run. Cowork recommended A.

**The user's words:** *"as recommended"* (2026-12-17, 07:45).

**What is ruled:** A. A failed sample puts the whole portion's rows up for rewriting.

**Algorithm:** none. The audit's conduct.

*Provenance:* the project chat of 2026-12-17 from 07:40.

## 2026-12-17, 22:49: the second portion's findings, adjudicated (question in the project chat, as recommended)

The Cowork session started 07:14 (`claude-opus-5-5`) adjudicated the 212 findings of the second portion's blind pass
(`records/cowork/audit_portion2/adjudication_portion2_2026_12_17.md` and its `.csv`) and put three points in the
project chat (2026-12-17, about 22:47): (1) adopt the sort and its routes (A 70 and B 24 class 1 into the fix plan;
C 68 class 6, no fix; D 33 apparatus; E 13 comment rows; F 4 class 4); (2) the four class-4 findings go to the phase-3
inventory of decisions never taken; (3) the augmented sixth that production shows as a Major chord (F-8-3, F-6-11)
and the German and French sixths scored with the Italian's members (F-2-9) stay in the fix plan's order, after the
audit, or the write-back mapping is fixed now as a one-off. Cowork recommended yes, yes, and after the audit.

**The user's words:** *"As recommended"* (2026-12-17, 22:49).

**What is ruled:** (1) the sort and routes as written, with the corrections the record states (run 2's four identity
weights ESTABLISHED; run 3's 11 mixed rows CONFIRMED; F-1-17 class 1); (2) the four class-4 findings to the phase-3
inventory; (3) the augmented-sixth output is fixed in the fix plan's order, after the audit.

**Algorithm:** none. No code is changed by this ruling.

*Provenance:* the project chat of 2026-12-17 from 22:47; the adjudication record above.

## 2026-12-17, 22:52: the second portion's second pass is written in nine runs (decision card, A)

The Cowork session started 07:14 asked (2026-12-17, about 22:51) how P8's second pass over the 2,643 rows of the
second portion is split: A, nine runs like the blind pass (run 1 classes every catalogue type and runs the mechanical
ones over all rows, and lands the waiting records; runs 2 to 9 review one batch each against the review types, one
disagreement count at the end); B, five runs of two batches each; C, one run. Cowork recommended A.

**The user's choice:** A, "Nine runs, like pass 1" (2026-12-17, 22:52, on the card).

**What is ruled:** A.

**Algorithm:** none. The audit's conduct.

*Provenance:* the project's thread of 2026-12-17 from 22:51.

## 2026-12-18, 12:04: a harvest step in every portion, after its adjudication (question in the project chat, as recommended)

The coordinator put two choices in the project chat (2026-12-18, 11:48), after a look through the legacy and dormant
code for useful behavior the specifications lack (the thread "Find useful code missing from specs"; six candidates
kept, eight rejected): (A) measure the key-duration modulation test, which might lead to a change of L2-S31; (B) add a
short harvest step to each later portion, after its adjudication. The user asked whether one large sweep after all
the audit's steps would do instead; the coordinator recommended the step per portion (cheap while the adjudication's
sort is fresh; a find can still shape that layer's design and the fix plan's order), with a short roll-up across
portions at the end.

**The user's words:** *"B, either this or we do one large sweep after all audit steps?"* (12:04:32), then, to the
recommendation of a step per portion plus a roll-up, *"ok, go ahead."* (12:04:46).

**What is ruled:** each portion gets a **harvest** step after its adjudication: every finding sorted legacy, dormant
or "both right", and the code the portion leaves out of the audit (the settling step's exemptions), gets a yes or no
on "useful and missing from the specification". The yeses go to the phase-3 list; the user gets the short list at
the portion's sign-off. A short roll-up across portions comes at the audit's end. **No legacy code is deleted before
its harvest.** The first and second portions were harvested by that thread (2026-12-18, 11:48); the second portion's
sign-off carries its list. Choice A (the measurement) is not ruled here.

**Algorithm:** none. The audit's conduct.

*Provenance:* the project chat of 2026-12-18 from 11:48.

## 2026-12-18, 12:31: the second pass over the second portion adjudicated (four questions in the project chat, as recommended)

The Cowork side adjudicated the second pass over the second portion (nine runs, `4ed6fa6a6e`..`af59513131`, each
re-checked on a clone with 0 problems; record `records/cowork/audit_portion2/pass2_adjudication_portion2_2026_12_18.md`
and its `.csv`) and put four questions in the project chat (2026-12-18, 12:30): (1) adopt the adjudication as written,
including the rejection of runs 3 and 4's routes of the identity weights, the disk loader and `FittedAdapter::load` to
measurement, since its §1 counts the joint diagnostics as production; (2) keep the nine mixed record rows in L2 as
`CONFIRMED` (the mixed-row clarification applied evenly), not routed to L3; (3) add four problem types to the catalogue
(DT-28 to DT-31) and widen three signatures (DT-23, DT-26, DT-27 with DT-2); (4) fix the inventory generator's gap
before P4: one small run fixes the generator and audits the rows it missed.

**The user's words:** *"as recommended"* (12:31:34), to the four.

**What is ruled:** all four as recommended. The error estimate stands at 15 in 2,643 (Wilson upper bound 0.9%): the
blind pass's verdicts stand, with the 19 disagreements as corrections. The generator fix (question 4), written by the
Cowork side, was reconciled against a compiler's list of record members and declarations (libclang over the 68
headers of population A): every field statement the compiler lists (1,218) is a row, and every declaration, two
defaulted destructors aside; 37 rows the first version gave are statements, not members or declarations (15 of them
rows of the first two portions; their verdicts are void, no fix). The rows the first version missed outside the exempt
code: 21 of the first portion, 65 of the second, 273 of later portions (`gap_rows.py`). The first two portions' 86 are
audited by one run before the second portion's P4; the 273 are listed for their portions.

**Algorithm:** none. The audit's conduct and its apparatus.

*Provenance:* the project chat of 2026-12-18 from 12:30.

## 2026-12-18, 22:28: Claude Code instructions are designed for parallel work

**Asked:** nothing; the user's standing rule, given while the second portion's P4 run was working.

**The user's words:** *"While cc is working. THere is a lot of missed opportunity not parallellizing work for CC. Not
CC does things in sequence on one CPU kernel that could have been parallellized on separate kernels. I gave CC a rule
to parallellize whenver possible - design the pieces of work for CC to make this possible. You need such a rule too
because CC will do exactly what you instruct even if that is not the fastest (thanks to parallell processing)."*
(22:28:57).

**What is ruled:** every instruction the Cowork side writes for Claude Code splits its work into independent pieces
that run at once (parallel subagents, or processes on separate cores: score sweeps split across processes, sharded
test runs, per-batch or per-file work), and keeps in sequence only the steps that truly depend on each other. Where
one judgment must stay with one writer, the instruction says why. It replaces the blanket "use no subagent" line the
audit's instructions carried. The P4 run then working was left as written. Home: §1 item 28 of the rules in force.

**Algorithm:** none. The conduct of the work.

*Provenance:* the project chat of 2026-12-18, 22:28.

## 2026-12-18, 22:34: the second portion (L2) is certified as audited

**Asked:** certify the second portion (L2) as audited, its findings carried by the fix plan, with the harvest list
(the pass-2 adjudication's §8)? *Recommended: yes.*

**The user's words:** the option "Certify L2" chosen on the decision card (22:34:04).

**What is ruled:** the second portion is certified: the blind pass (2,643 rows; P6 1 in 120), its adjudication
(2026-12-17, 22:49), pass 2 (2026-12-18, 12:31; error 15 in 2,643), the 86 gap rows and P4
(`records/cowork/audit_p4/p4_judgment_portion2_2026_12_18.md`). Its findings are carried by the fix plan; its
harvest list stands. Portion 3 (L3) opens next.

**Algorithm:** none. The audit's conduct.

*Provenance:* the project's decision card of 2026-12-18, 22:34.

## 2026-12-19, 09:22: the third portion's adjudication (L3)

**Asked:** the three choices of `records/cowork/audit_portion3/adjudication_portion3_2026_12_19.md` (P6 0 in 120,
`p6_sample_check_portion3_2026_12_19.md`): adopt the sort; mark fields that only tests write UNCLEAR; build the
missing L3 parts after the L2 rebuild as one fix-plan item. *Recommended: yes to all three.*

**The user's words:** "as recommended" (project chat, 09:22:57).

**What is ruled:** (1) the sort is adopted: A 45 (class 1, fix plan), B 49 (class 1 MISSING, the L3 build), C2 51
(class 6, no fix while unwired; harvest), D 5 (rowed), E 12 (comment rows). (2) Fields that only tests write are
UNCLEAR (batch 4's reading); pass 2 brings batches 1 and 5 into line. (3) The missing L3 parts are built after the
L2 rebuild, as one fix-plan item.

**Algorithm:** none. The audit's conduct and the fix plan's order.

*Provenance:* the project chat of 2026-12-19, 09:22.

## 2026-12-19, 10:58: the second pass over the third portion (L3), and the inventory's branch scan

**Asked:** the two choices of `records/cowork/audit_portion3/pass2_adjudication_portion3_2026_12_19.md` §3, the first as
corrected in the project chat before the answer: (1) fix the inventory generator's one real bug (a plain `if` on a line that also
holds an `else if` got no row: 2 rows, both in the third portion, none in the first two), audit those 2 rows in the P4
run, which counts them too; loops stay outside the inventory, as its definition of a branch (`if`, `switch`, `?:`)
says; (2) add a type for comments that name layers by an old numbering, and widen DT-26 to "tests only" claims made
from a search of `src/` alone. *Recommended: yes to both.*

**The user's words:** "as recommended" (project chat, 10:58:29).

**What is ruled:** (1) `tools/audit/gen_inventory.py`'s `extract_branches` skips only the `if` an `else` precedes; the
two rows `src/composing/analysis/joint/jointrender.cpp:81:branches:4` and `:83:branches:2` join the third portion and
are given their verdicts and counts in its P4 run; the later portions' inventories are taken with the fixed generator.
(2) DT-32 is added to `DEFECT_TYPES.md` and DT-26's signature widened (the note of 2026-12-19 under the table).

**Algorithm:** none. The audit's instrument and catalogue.

*Provenance:* the project chat of 2026-12-19, 10:58.

## 2026-12-20, 01:26: the third portion (L3) certified; more work per Claude Code dispatch from portion 4 on

**Asked:** (1) the decision card "Certify L3 (the audit's third portion) as audited?", after the P4 run
`55cb7c1c6a`..`c4a3ad6ec3` and the Cowork side's reading `records/cowork/audit_p4/p4_judgment_portion3_2026_12_20.md`.
(2) Earlier, in the project chat of 2026-12-19, 22:48 to 22:49, whether Claude Code could do more work per dispatch.

**The user's words:** (1) the card's option "Certify L3" (2026-12-20, 01:26). (2) "as soon as it it is possible,
remember CC is currently working on "Instruction audit P4 portion 3." (2026-12-19, 22:49), answering the proposal
to bundle the steps that need no ruling between them.

**What is ruled:** (1) The third portion is certified. The fix plan carries its live-code fixes, its missing L3 parts
(built after the L2 rebuild), the harvest's two yes items, and the two Schulhoff inputs of the ruling of 2026-12-19,
21:29 (the component targets, to re-grade Schulhoff on its supported components, and the five cadence cases, as test
cases for the rebuilt cadence detector; reference and test data only, never inference input). G-3-1 is merged into
F-3-5, and G-3-2 into the missing figured bass. (2) From portion 4 on, the steps that need no ruling between them run
in one dispatch: the blind passes of portions 4 to 7 at once, with P4 of portions 4 to 6 after their freeze; then
one card; then pass 2 of portions 4 to 7 at once, with a catch-up batch for rows the adjudications move; then one
card for the pass-2 choices and the sign-off. The blind pass and the rulings stay separate. The plan:
`records/cowork/audit_plan_portions4to7_2026_12_19.md`.

**Algorithm:** none. The audit's sequence.

*Provenance:* the decision card of 2026-12-20, 01:26; the project chat of 2026-12-19, 22:49.

## 2026-12-20, 09:05: the adjudication of portions 4 to 7; the DCML parser's roots; the spelling reading; the Python inventory gap

**Question:** the Cowork side put four choices to the user on one decision card after the blind pass over portions 4
to 7 (`70e9a54d54`..`f3aeb75130`, frozen at `0e3ad0b416`) and its P6 samples (portion 4, 0 of 120; 5, 0 of 120; 6, 1
of 120; 7, 1 of 120; every Wilson upper bound under 5 %): (1) adopt the sort of the 370 findings
(`records/cowork/audit_bundle47/adjudication_bundle47_2026_12_20.md`: 166 to the fix plan, portion 7's in its
measurement group; 95 builds the specifications require; 32 exempt or unreached; 20 tag moves; 44 wrong comments; 13
specification questions recorded for the fix plan); (2) the DCML parser's roots of minor-key numerals
(`tools/dcml_parser.py`, `_compute_root_pc`): DCML roots them on the natural minor scale whatever their case and adds a
semitone for each `#`, where the parser adds one for a lower-case vi or vii and the `#` on top, so `#viio` is rooted
on the tonic, `#vi` ten semitones above it, and a lower-case vi or vii a semitone high; (3) the six spelling findings
kept as code-wrong under the reading of L3-S5 that a display layer showing its own respelling does not falsify it;
(4) the inventory generator's Python reader skipped the literals 0.0 and 1.0 (and -1.0) with the integers 0 and 1.

**The user's words:** the card's option "All four as recommended" (2026-12-20, 09:05).

**What is ruled:** (1) The sort is adopted. (2) The parser fix comes first in the fix plan's measurement group, and
every DCML-graded root figure is suspect until re-graded after it; the audit does not stop, since no verdict depends
on those figures; the RomanText path through the same function (`dcml_parser.py:579`) is checked separately before
the fix. (3) The spelling findings stay code-wrong under that reading of L3-S5. (4) The generator skips only the
integers 0 and 1; the 175 literals it now gives are audited in paste 2's catch-up batch, with the rows the
adjudication moves.

**Algorithm:** none. The audit's sequence.

*Provenance:* the decision card of 2026-12-20, 09:05.

## 2026-12-20, 09:58: the AnalysisGNN review's lessons go into the plan

**The question:** Academia's research of 2026-12-20 held nine pieces, one for the inference project: a review of
AnalysisGNN, a joint model of harmony, cadences and phrases (`C:\s\ms-antigravity\academia research 2026-12-20` (the piece "Joint score analysis in inference architecture")). Where do its lessons go?

**The user's words:** "good, the one for us goes in the intended place in plan." (project chat, 2026-12-20, 09:58).

**What is ruled:** the lessons join the fix plan (the plan, §4 item 4): the modular design stays and a joint model is
only a later comparison; non-chord tones are kept, not deleted before analysis; cadences are never forced to line up
with phrase ends; modes and borrowed chords keep their own layer; Roman-numeral accuracy is reported whole and by its
parts (key, degree, quality, inversion), weighted by duration. Each is measured before adoption (#18 to #20). The other
eight pieces belong to the extraction tool, not to this project.

**Algorithm:** none now; inputs to the fix plan.

*Provenance:* the project chat of 2026-12-20, 09:58.

## 2026-12-21, 11:45: the audit's portions 4 to 7 signed off, and paste 2's choices

**The question:** paste 2 (`8d97f3cb5c`..`10f6d91245`) gave the catch-up rows' verdicts, the second pass and P4 of
portions 4 to 7. Its adjudication (`records/cowork/audit_bundle47/pass2_adjudication_bundle47_2026_12_21.md`, §4) and
P4 judgment (`records/cowork/audit_p4/p4_judgment_bundle47_2026_12_21.md`) proposed: adopt the sort and the error
estimates (1 of 501, 12 of 907, 7 of 1,351, 48 of 4,966, all under 5%); the concert-pitch bug (`note_model.cpp:54`
and `:97` read `tpc()`, which follows the display, with the sounding pitch) fixed by `tpc1()`, class 1, L1; a
performance group in the fix plan (the per-tie-chain and per-click whole-score decodes, the record cache, the
0xC0000409 abort), proved by unchanged snapshot goldens, any moved golden to the user; the 13 proposed open-items rows
written (row 13 an edit of OI-131); a production crash seen through a driver is an open item and the run goes on (act
10 over rule 5); five new problem types DT-33 to DT-37; the run's departures accepted; the measurement-procedure
rules for later counting runs; the harvest's one YES (per-note retuning protection) to the phase-3 list; one closing
run of five parallel pieces (the two missing functions' rows, the When in Rome pickup run, nine Grep-trap claims, the
open-items rows and the types).

**The user's words:** the card's option "All as recommended" (2026-12-21, 11:45).

**What is ruled:** all of the above, as proposed. **Portions 4 to 7 (voice-leading, write-back, outside, measurement)
are certified as audited** (step 7 of 7). A finding of the closing run goes to the fix plan without reopening the
sign-off.

**Algorithm:** none. The audit's sequence.

*Provenance:* the decision card of 2026-12-21, 11:45.

## 2026-12-21, 13:19: the fix plan (phase 5 of 5) starts with the measurement and performance groups at once

The user chose, on a card, "Yes, both groups at once" (recommended), after the audit (phase 4 of 5) closed
(`records/cowork/audit_close_2026_12_21.md`). The fix plan opens as `records/cowork/fix_plan/fix_plan_opening_2026_12_21.md`
proposes: Cowork reviews the fix lists of group 1 (measurement: the DCML parser's roots first, then the numeral patterns
of `compare_analyses.py:176` and `compare_rn.py:179`, the When in Rome alignment with the joint arm's split measures
measured before OI-184's pickup repair, OI-391) and group 2 (performance: OI-386, OI-387, OI-388); then one parallel
Claude Code run carries both, each fix proved on its own (graders by a measured before and after, with one re-baseline
whose effect on the headline numbers is shown to the user; performance by unchanged snapshot goldens, a moved golden
going to the user). Live code by layer, the builds and the comment rows follow, in that order.

## 2026-12-21, 23:37: run 1 of the fix plan, the five rulings

**The question:** run 1 of the fix plan (`19065b83ea`..`5a3209a31a`, report
`records/cc/reports/cc_report_fix_plan_run1_2026_12_21.md`) left five points. The checked surface
(`ms_fix_plan_2026_12_21/run1/surface_run1_rulings_2026_12_21.md` in the project files, two fresh readers) put them:
(1) P1's tuning difference on the bwv806 prelude, bars 5 and 6, split-and-slur on (two notes move 2 cents, the ties
change): ratify and remove the duplicated lookup in run 2, revert `3077235ff7`, or re-analyze after each split or slur
edit; (2) P4's force-exit on the joint path: keep it, row the framework's teardown defect and make an empty or
incomplete analysis exit with an error and a message in run 2 (H-7.5-38 moved forward), keep it and leave that for
later, or revert; (3) the two records the fixes made stale (`tools/joint_estimator/count_inventory.json`, the a8 bucket
split in `tools/robust_stop/summary.json` and `manifest.json`): regenerate both in run 2, each with the fix that
completes it, or the gate's split now and the inventory later; (4) the gate protocol for the split-measure repair
(#22): drafted now for the user to rule, or later; (5) settled by standing rules, open to objection: OI-391's build
stamp stays open for the five C++ writers and run 2 adds a re-runnable test of their refusal; run 2 writes the
report's 7 new open-items rows and its notes on 11 rows.

**The user's words:** "Agree with all your recommendations" (project chat, 2026-12-21, 23:37, answering the surface).

**What is ruled:** (1) (a): P1's behavior is ratified (#14), and run 2 removes the duplicated lookup (#6). (2) (a): P4
stays; the framework defect gets a row; run 2 makes an empty or incomplete joint analysis exit non-zero with a message.
(3) (b): `count_inventory.json` is regenerated with the fix of OI-186's remaining part, and the gate's bucket split
with the split-measure repair's re-baseline; until then both are known to be out of step with the code. (4) (a):
Cowork drafts the protocol now and puts it to the user as a surface. (5) No objection: OI-391 stays open for the build
stamp; run 2 adds the C++ writers' test and writes the 7 rows and the 11 notes.

**Algorithm:** P1 (region tuning reads one analysis per call) is ratified. No other algorithm changes.

*Provenance:* the project chat of 2026-12-21, 23:37.

## 2026-12-22, 00:22: the gate's protocol for the When in Rome alignment repair

**The question:** the surface `ms_fix_plan_2026_12_21/run2/surface_split_measure_gate_protocol_2026_12_21.md` (project
files; four fresh readers under rule 27), drafted on the ruling of 2026-12-21, 23:37 (question 4): (1) how a When in
Rome label's tick is found: (a) music21 places the labels from the file alone, (b) the grader anchors each label to
its bar's start read from the score's MusicXML (pickup bar 0, the two pieces of a split bar one bar), with music21's
rules for the beat and the pickup, or (c) the analysis program publishes its bar grid; (2) how the gate judges a
grader change that moves label placement or the scored duration: (a) the duration rule is not applied to that commit,
which passes by fixed checks (analysis hashes unchanged, every moved label accounted for against M4, music21's own
placement as the independent check with the expected differences named in advance and a misplaced piece put to the
user before the re-baseline, every moved run explained, snapshot, intervals) and a ratified re-baseline, with a
declared grader-change mode in `tools/robust_stop_diff.py`, (b) the rule on time graded both before and after, (c) a
rate for good, or (d) today's rule with the checks; (3) Part B, open to objection: the repair goes ahead now (reading
the 13:19 fix-plan ruling as taking the gate's part out of the 2026-07-20 bundle with the reader unification); the 35
tools that call `parse_rntxt_file` directly are routed through `load_wir_regions` first; the repair commit changes
nothing else, its "before" a fresh a8 run at its parent; inputs fingerprinted; the outgoing reference snapshotted;
intervals; the re-baseline ratified by the user, with the key/quality split refreshed in it; the analysis side of the
split-bar lookup recorded as a dated note on OI-390.

**The user's words:** "agree with your recommendations" (project chat, 2026-12-22, 00:22, answering the coordinator's
restatement: Q1 (b) with (a) as its independent check, Q2 (a), no objection on Q3).

**What is ruled:** (1) (b), with music21's whole-file placement as the independent check; the second bar grid in the
grader is declared (#23) as a lasting separation of the instrument from the program it measures, kept to bar starts
and tested. (2) (a). (3) Part B as written. The protocol is written into block (A) of
`docs/rules/gate_and_preset_policy.md` before the repair is made (#22).

**Algorithm:** the gate's grader (When in Rome label placement) and the gate's rule for grader changes of this kind.

*Provenance:* the project chat of 2026-12-22, 00:22.

## 2026-12-22, 00:33: where the reader unification (with the split-bar fix in the analysis) goes in the fix plan

**The question** (surface `surface_split_bar_analysis_fix_timing_2026_12_21.md`, four fresh readers, rule 27; its
Objective ground re-weighed against inference precision at the user's request of 00:32): where the reader unification
ruled on 2026-07-20 (OI-184) goes in the fix plan. It reads split bars as one bar in the analysis's own fact layer,
recounts the note-side tables and refits the weights: (a) right after the gate repair (group 1); (b) in group 3, right
after the L1 layer has been checked against its specification; (c) after the builds (group 4).

**Ruled (b)** (Vincent, project chat, 00:33: "b"). The unification is placed in group 3 of 5, immediately after L1's
check against its specification. Its change, its measured effect on precision and its re-baseline come to the user
to ratify before adoption. OI-184's interim leave-out rule for the fitted tables stays in force until then.

## 2026-12-22, 06:29: run 2 of the fix plan, the seven rulings on the When in Rome alignment repair

**The questions** (surface `records/cowork/fix_plan/surface_run2_rulings_2026_12_22.md`, three fresh readers and a
corrections reader, rule 27; report `records/cc/reports/cc_report_fix_plan_run2_2026_12_22.md`, `270da0620f`). The
repair (G3) was built and checked, not committed: check 3 did not hold, 15 chorales unplaced.

**Ruled, all as recommended** (Vincent, project chat, 06:29: "yes to all recommendations"):
1. The eleven chorales whose score writes out a repeat the analysis marks with a repeat sign: (b) the reader unfolds
   the repeat signs on load (files unchanged) for the nine without written-out endings (bwv20.7, bwv110.7, bwv112.5,
   bwv190.7, bwv227.1, bwv245.40, bwv277, bwv279, bwv366); bwv244.40 and bwv348 (endings only in Note lines) left
   out of the graded set and listed. Checked by the root test and the bar-by-bar identity of the written-out passage,
   not by music21's unfolding.
2. bwv140.7, bwv324, bwv48.3, bwv374 and bwv62.6: (b) left out of the graded set, listed, each an open item to place
   later.
3. The three diagnostic scripts partly uncorrected on the 12 transposed chorales: (a) the one call G1a left in
   `cc_layer3_keymode_baseline.py` routed as ruled at 00:22, and the three music21 readers (`cc_layer3`, `cc_layer4`,
   `compare_when_in_rome`) corrected through one helper in the shared reader (`dcml_parser`).
4. The programs that rebuild the fitted tables, weights, folds and calibration maps: (b) they take the new placement
   now; the committed artifacts remain the fit-time record until group 3; the break in their re-derivation from HEAD
   is declared under #23, retired at the reader unification.
5. Check 3 also runs the root test on every graded chorale; any below 85 % is examined before the re-baseline (the
   threshold set from run 2's figures). bwv364 (84 %) is examined in the commit run.
6. A missing score: the gate stops; a changed score: it warns, as for the analysis files.
7. Part B, no objection: bwv226.2 becomes the 13th transposed edition under OI-142's rule, in its own commit, ratified
   with the re-baseline; the reviewers' code points; the commit run writes its prediction first; the register; a note
   on OI-388.

The re-baseline is not ratified by this; it comes to the user with the measured figures.

## 2026-12-22, 11:33: run 3 of the fix plan's seven questions (all as recommended)

**The question:** `records/cowork/fix_plan/surface_run3_rulings_2026_12_22.md` (three fresh readers and a corrections
reader), on run 3's report (`def1008c09`): the alignment repair W stopped on three chorales whose written-out repeat is
not note for note; bwv226.2's correction T measured alone (root agreement 77.03 → 77.46 %); the side reports' piece D
held for one line outside its brief; bwv364 placed correctly.

**The user's answer** (project chat, 11:33): "all as recommended". That is:

1. **bwv245.40 and bwv279** (one alto pickup note differs; two bass notes an octave lower): (a) left out and listed
   (OI-405). The note-for-note rule stays as ruled; no rule is loosened after seeing the failures and no difference is
   allowed by name.
2. **bwv190.7** (the When in Rome file marks repeats at m8 and m14 but not at m10; the score is A A B B C C D): (d)
   left out and listed, and the missing sign reported to the When in Rome maintainers; the user sees the text before it
   is sent. If a corrected file is published, the ruled rule places it (the changed-file warning fires first).
3. **The tie rule** (a note written as two tied notes counts as the same note): (a) kept (#15). It decides bwv277.
4. **A repeat sign at the end of a line:** (a) W's reading kept (the second pass begins at the point of the bar where
   the passage began). It decides bwv277; the note-for-note check guards it.
5. **D's extra line** in `tools/compare_bach_wir.py`: (a) allowed, with a test of the call.
6. **The check script's automatic cause** for a chorale under 85 %: (a) dropped; every chorale under 85 % is listed and
   examined before the re-baseline, and no run stops on the script's guess.
7. **Part B, no objection:** run 4 measures W, W with T and T on top of W; the user ratifies the new baseline from
   those figures; the run after commits W and T as separate commits with the snapshot and the re-baseline; the two test
   files W edited because of the missing-score stop stay edited; check 2 compares with run 2's committed placement; the
   register is updated.

**What follows:** the leave-out list becomes ten (the seven of 06:29, bwv245.40, bwv279, bwv190.7). Run 4 applies D
(with its line and a call test, committed after a8 is proved unchanged) and re-measures W and T. Not ratified by this:
the new baseline.

## 2026-12-22, 13:18: the new grading baseline (the When in Rome alignment repair W and bwv226.2's correction T)

**The question:** `records/cowork/fix_plan/surface_run4_rebaseline_2026_12_22.md` (three fresh readers and a
corrections reader), on run 4's report (`e812a20dc0`): W and W with T measured under the protocol of block (A), every
judged check held; our analysis unchanged (17,644 `.ours.json` hashes equal).

**The user's answer** (project chat, 13:18): "1: yes, a / 2: no objections". That is:

1. **The re-baseline is ratified (#14), from the "with W and T" figures, every preset:** root agreement 86.59 %,
   Roman-numeral agreement 72.53 %, key agreement 56.44 % (home) and 82.57 % (local), hard-stop duration 1,009,320,
   scored duration 8,078,400, 316 chorales graded. The graded set falling from 326 to 316 (the ten of OI-405) is
   accepted; `robust_stop_diff.py --grader-change` reporting `COVERAGE SHRUNK` and `WiR SOURCE DRIFT` for it is expected.
2. **Part B, no objection:** the commit run commits W and T as separate commits, snapshots the outgoing reference and
   re-baselines with the key/quality split refreshed (00:22 Part B), its record hashing each file independently of line
   endings; T's figures on the new placement (offset 3, coverage 0.923 on 78 aligned regions) go into the offsets file;
   texts and hashes T makes stale are corrected in T's commit; the missing tests are added (W's `h3` line in W's commit;
   the layer 3 and layer 4 side-report calls in a commit of their own); the check-3 summary wording and
   `gen_fold_assignment`'s count of a left-out chorale are fixed; bwv364 stays graded; the register records the commit
   (OI-390, OI-405) and gets a line for the 06:29 Q3 correction of the music21 side readers; the table-rebuilding
   programs read the new placement from W on, the committed tables staying the fit-time record until group 3 (#23);
   the layer 3 key report says when it skips a chorale (#12).

**What follows:** run 5, the commit run. Group 1 of 5's alignment repair is then done.

## 2026-12-22, 17:28: run 6's held fixes and the gate's three measurement questions

**The question.** The surface `records/cowork/fix_plan/surface_run6_rulings_2026_12_22.md` (three fresh readers, then
two corrections readers), from run 6's report (`ff475d1b45`) and N's measurements D1 to D3.

**The ruling (Vincent, project chat: "All as recommended").**
1. **Q1 (a):** the re-baseline for K1-3 (When in Rome Neapolitan read), K1-4 (applied chains rooted through the whole
   chain), K2-5's spelling equivalence and K8-6 (the a8 title line) is ratified on these stacked figures: root
   agreement +0.0208 points [0.0000, +0.0439], Roman numerals +0.0178 [+0.0029, +0.0382], local key −0.0149, bucket
   exact +46,080 ticks [+35,040, +57,360], hard-stop duration 1,009,320 → 1,007,640, root-failing runs +3 / −6. The
   next run commits the four fixes with a snapshot of the outgoing reference and the re-baseline, only if the
   protocol's checks hold and its figures equal these; otherwise it stops and comes back.
2. **Q2 (a):** the #23 gap declared at 06:29 (Q4 (b)) is widened to K4's four differences (calibration maps' gap
   direction sign, fit ledgers' provenance, the audit's default rule list, theta_fit's loader skips) and to the L3
   calibration label moving from the home key to the local key (Q3 (a)); bounded to the committed fit-time records,
   retired at group 3's refit.
3. **Q3 (a):** as M-S5 says, the home-key column reads "not covered" on When in Rome files; the local-key column stays.
   This withdraws on these files block (A)'s rule that key agreement is reported against both keys (OI-143); block (A)
   is rewritten before the change.
4. **Q4 (a′):** the design's five counting conventions (C1 to C5, M-S11, M-S16, M-S17) in the gate and every grading
   tool, replacing OI-33 and OI-155. Annotated silent time where our analysis publishes nothing (40,320 ticks today) is
   charged to root and Roman-numeral agreement but classed (a), so the hard stop does not count it; block (B)'s class
   (a) is extended to silent time and blocks (A) and (B) are rewritten before the change. C2 changes the graded time,
   so its commit is judged by block (A)'s grader-change protocol.
5. **Q5 (b):** the R10-b non-increase stop stays, as a regression test on the gate's fixed chorales; M-S18 and M-S21
   apply in full to every claim and finding (defects and direction declared beforehand, a move counts only where its
   paired interval excludes zero, a fall in any other figure beyond its uncertainty reported). A named departure from
   M-S21 (b) and #24 for the stop only.
6. **Part B, no objection:** K2-5 split, its exact-only part committed after its own proof, compare_rn's figure labeled
   "whole label (exact)" until the gate's column is re-measured in the design's form; K1-3's checks hold under "any
   other move explained" and the checking tool gains the causes "a label now read" and "a root changed at an unchanged
   place"; K7-5 re-made to import from `run_bach_preset`; stale side records regenerated with their completing runs
   (calibration maps at group 3); `BUILD_AND_TEST.md` corrected; register rows as proposed plus H-7.2-5 (unvalidated
   class (a)/(b) proxy) and the OI-33 drift; the next run carries the held-back C++ work and the performance group's
   later remedies.

**What follows.** Two re-baselines, each brought to Vincent: first Q1's four fixes; then, in a later run, Q3 (a),
Q4 (a′), Q5 (b)'s intervals and the gate's Roman-numeral column in M-S24's form, measured together and ratified
before anything is committed.

## 2026-12-22, correction to the 17:28 entry: background analysis was not approved

The 17:28 entry's Part B item 6 says "the next run carries the held-back C++ work and the performance group's later
remedies". That wording did not approve analysis in the background (OI-387's third remedy, "decode in the
background"). The surface's Q6 said only "the remaining speed improvements", and OI-387 (2026-12-21, 11:45) requires
each remedy to be its own ratified commit. Run 7's instruction builds, proves and times the background trial (P3) and
then removes it, holding it for the user. Whether background analysis is allowed at all, and in which form, is a
separate question put to the user on 2026-12-22 (`records/cowork/fix_plan/surface_bounded_span_2026_12_22.md`, Q3 to
Q5). The user's words of 18:06 (project chat) are recorded with that question: a score changing during the analysis
and a score changing after it are separate problems; an always-in-the-background form needs detection of every change
that can affect the analysis and a way to force an analysis regardless. Item 6 still covers skipping analyses nobody
sees, computing each note's inputs once per analysis and scoring in parallel.

## 2026-12-22, 18:21: how much a click analyzes, and background analysis

**The question.** The surface `records/cowork/fix_plan/surface_bounded_span_2026_12_22.md` (three fresh readers, then a
corrections reader), from the user's challenge of 17:59 that a note click analyzes the whole score, and their points on
background analysis of 18:06.

**The user's words (project chat, 18:21):** *"Q1. How much should a click analyze?" - have this not been decided over
and over again already? Why are we coming back to this again and again? / Q2: a / Q3: a / Q4: do not know - one could
try and look in musescore how it is done for Cantai. / Q5: a / Q6: no objection"*

**What stands and what is ruled.**
1. **Q1 is not a new ruling.** The extent was decided on 2026-07-02 (D-030, D-031) and in the entries D-260 to D-265
   (ratified 2026-08-02): a click's analysis covers exactly the selection, reads further music only as evidence, and
   grows until its reading of the selection stops changing; the amount is discovered, never chosen. OI-210's extent
   axis is decided by those entries. OI-212 (the producer analyzes the whole score) is a conformance defect against
   them. The question is not put to the user again unless new measured evidence against those entries is presented
   as such.
2. **Q2 (a):** run 8 measures first, read-only, then the build: a premise list and predictions (#17), one specified
   growing rule, a harness that hands the C++ analysis a slice of the score, a grader of the analysis against the DCML
   human analyses (built if missing), accuracy on the gate's chorales and the DCML pieces, agreement with the whole
   score where it finishes, answers on the 23 large scores, and cost.
3. **Q3 (a):** no background analysis for now; decided after the bounded span is measured in C++.
4. **Q4 open**, not ruled. At the user's suggestion MuseScore's own practice was read (Cowork, 2026-12-22, read-only;
   corrected at the user's challenge of 18:25). The online-sound renderer that Cantai voices use is a closed library
   (MuseSampler) and a cloud service, but the client side is in the source: processing runs automatically at an
   interval or only when the user triggers it ("process-online-sounds"; muse framework `musesamplerwrapper.cpp`,
   `src/playback/internal/onlinesoundscontroller.cpp`); an edit to an online track re-enables processing
   (`onlinesoundsstatusmodel.cpp`); the library reports the ranges it is rendering, which MuseScore converts from seconds
   to ticks against the current score and draws on the score (`notationregionsbeingprocessedmodel.cpp:322-361`, shown by
   `NotationView.qml:236`). Which ranges need re-rendering appears to be decided inside the closed library (inferred: the
   client hands it every event again). The events it renders come from the playback model, which reads the score only on
   the main thread, re-extracts only the edit's changed range (`playbackmodel.cpp:75-95`) and hands the worker a value
   copy; nothing reads the live score from another thread while edits are allowed; save and export make the main thread
   wait. That practice resembles option (a), a fixed copy, and is the reference for the "always in the background, plus
   a way to force it" option when background analysis comes up again.
5. **Q5 (a):** run 7's background trial finishes as evidence, held for the user's ruling, never committed by run 7.
6. **Q6, no objection:** the correction to the 17:28 entry (filed with this entry); run 7's other speed work continues;
   notes on OI-210, OI-212 and OI-387; the conflict between D-011 and D-030 rowed as OI-430, to go to the user with the build.

**Algorithm:** none ruled; the extent is the one D-030 and D-260 to D-265 already state.

## 2026-12-22, 21:24 to 22:28: the user's requirements on whole-score analysis (project chat)

**The user's words:** 21:24 *"Does this mean that everytime we (CC) run tests and measurements we reinfer ENTIRE score
over and over (=this is yet another reason for tests/measurements requiring hours)?"*; 22:27 *"Have we once and for
all, FINALLY eradicated ANY possibility that the entire score is inferred when the entire score is NOT selected by
end-user or you or CC or anybody anywhere anyhow?"*; 22:28 *"YEs, we have ALWAYS said we extend beyond selection when
it improves inference, that is NOT news."*

**What follows (requirements, not a new algorithm).** (1) The bounded-span build covers every caller, not only a note
click: the producer cannot be called without a stated span; the whole score is an explicit request only (the batch
tool, the gate, select-all); an inventory lists every caller at HEAD and the span it asks for; the guard test covers
all of them. Growing beyond the selection for evidence stays as D-030 and D-260 to D-265 say and is never put to the
user again; only the safety cap's size may come back, and only if run 8's figures show it matters and the entries do
not settle it. (2) Repeated whole-score analysis is designed out of tests and measurements without weakening a proof;
run 8 states the saving, measured or marked as an estimate. Answered at 22:27: not yet eradicated; built only after
run 8's measurement.

## 2026-12-23, 10:18 to 10:25: the surface after run 7, and two standing rules (project chat)

**The question.** `records/cowork/fix_plan/surface_run7_rulings_2026_12_23.md` (three fresh readers, then a corrections
reader). Its Q2 was re-weighed in the project chat at 10:22 for the end user only (the coordinator's post), and its
recommendation changed from (a) to (b); the surface's Q2 grounds that used test overload are withdrawn (see the rule of
10:22 below).

**The user's words:** 10:18 *"Errr .... Am I to answer your questions FIRST or dispatch to CC first? Remember we have rules in
place to make sure everything is always done i the right order …"*; 10:22 *"Do not use reasoning (pros and cons) for our
testing processes as basis for what to do in real life scenario (end user using musescore)."*; 10:25 *"Q1-Q3 - as
recommended"*.

**Ruled.**
1. **Q1 (a):** the rule against asking decided questions again is added to step 2 of the decision-surface rule in
   `docs/rules/conventions.md`, in the surface's wording (live `DECISIONS.md` entries and rulings named and quoted;
   a decided question is not asked again; reopened only on new measured evidence; a conflict between two is put to
   the user).
2. **Q2 (b):** the decoder's parallel scoring (P5, OI-426) stays as it is until run 8 has measured where the decode's
   time goes; keeping it, a one-thread default or removing it is then weighed for the end user only.
3. **Q3, no objection:** Part B items 1 to 5 (the joint analysis measured once, done with the gate rule rewrite of
   the second re-baseline, D-003; run 8 profiles the decode; B2-2 re-made in run 8; the diagnostic key-signature mode
   stays held; the register lines of run 7, landed with run 8).
4. **Standing rule (10:22):** what the program does for an end user in MuseScore is weighed only on the end user's
   situation, never on what suits this project's tests or measurements. Recorded in step 2 of the decision-surface
   rule.
5. **Standing rule (10:18):** questions go to the user first; the Claude Code paste that carries their answers comes
   after, checked against them, never in the same post. Recorded in step 2 of the decision-surface rule. Run 8's paste
   was withheld until these answers and is checked against them.

**Algorithm:** none ruled.

## 2026-12-23, 17:52: the surface after run 8 (project chat)

**The question.** `records/cowork/fix_plan/surface_run8_rulings_2026_12_23.md` (three fresh readers, then a corrections
reader), relayed in the project chat at 17:46 with the same question numbers and letters.

**The user's words:** 17:52 *"all as recommended"*.

**Ruled.**
1. **Q1 (a):** the decoder's parallel scoring (P5, `38e4a290b0`, OI-426) is removed, with its thread-count setting
   and its tests. Judged on the end user only: run 8 measured its part at 0.4 to 1.9 % of the decode, about 1 s of
   100 on Brandenburg 4 III; the analysis is bit-identical either way.
2. **Q2 (a):** D-011's whole-score and no-caching halves are retired; "the analysis is deterministic" is kept as its
   own entry. D-031 covers an explicit whole-score request (select all, the batch tool, the gate); D-030 and the
   ruling of 2026-12-21 11:45 (the record cache) cover storing results (OI-430).
3. **Q3 (a):** in the bounded-span build, Tune selection and the chord track (implode) are greyed out unless a passage
   or a single note is selected (OI-437). Not built before the span study's figures (rulings of 2026-12-22 18:21 and
   21:24 to 22:28).
4. **Q4, no objection (Part B):** run 9 runs the span study first, with its tool's test corrected in two lines and the
   correction proved (fails on the code before, passes after) and confirmed by both reviewers before commit; the
   instruction's own rule for a mistake in a piece's own new test (a bar this side wrote for itself); run 7's
   appended-dump proofs re-proved on the legacy path, and the proof scheme corrected (OI-432); the 52 empty DCML
   movements diagnosed against OI-215's and OI-227's causes; two test-only savings; the register lines of run 8 and
   the candidate songs with two analyses each (OI-441), candidates only.

**Algorithm:** none ruled.

## 2026-12-24, 09:28: the surface after run 9 (project chat)

**The question.** `records/cowork/fix_plan/surface_run9_rulings_2026_12_24.md` (three fresh readers, then a corrections
reader), relayed in the project chat at 09:15 with the same question numbers and letters.

**The user's words:** 09:28 *"agree on all as recommended"*.

**Ruled.**
1. **Q1 (a):** run 10 grades every alternative of the bounded span's four settings (the stop test, the growth step, an
   empty step, the safety limit) against the human analyses and the whole-score reading, and builds the bounded span
   with the settings adjustable (D-035). Nothing a user would notice is committed until the user chooses the settings
   from those figures; a short run then commits the choice (OI-210, OI-212, OI-442).
2. **Q2 (a):** D-020's "no cache of its own" part is marked superseded by the ruling of 2026-12-21 11:45 (the record
   cache), as D-011's no-caching half was; the decisions register only.
3. **Q3 (a):** the code run 7 changed behind ten developer-only diagnostic flags (B2, most of B5) gets a
   before-and-after check on the 20 chorales, old build against current (OI-432).
4. **Q4, no objection (Part B):** the D-011 register change lands with `retired_subject_moves.json` regenerated; D-030's
   stale note removed; ARCHITECTURE.md's D-011 paragraph reworded as the surface quotes (the whole score is still
   decoded until the build lands); the DCML grader reads `It`, `It/ii` and `N` and its key column is established
   (OI-438); run 9's register lines and OI-442.

**Algorithm:** none ruled. The four settings come back to the user with run 10's figures. How chords are admitted where
fewer than two pitch classes begin (OI-215, OI-226, OI-227) comes to the user as its own decision surface.

## 2026-12-24, 19:11 to 20:16: the growth step, the click start, the score's ends, two eradications, idioms, the click measurement, and a standing rule (project chat)

**The questions.** `records/cowork/fix_plan/surface_run10_rulings_2026_12_24.md` (fact-checked at the sources by three
fresh readers, then a corrections reader), and the coordinator's posts in the project chat between them.

**The user's words, and what each rules:**
1. **19:11** *"Let us stay with bars for now - BUT make sure we can do expansion by any "size" (step-by-step where each
   step is where we see that the set of sounding notes changes is the smallest meaningful step-size)."* Growth steps by
   whole bars for now; the growth can be set to any step size, down to one change of the sounding notes (D-035).
2. **19:51** *"Q1a - as recommended."* A click starts from the notes sounding at the clicked note (design §2), then
   grows by whole bars. The rest of that post was objections, not answers: known errors are fixed, not asked; questions
   that are not about the inference are kept off the surface; no added storing of answers. On the grader question the
   user wrote *"Q6: your suggestion says "Correct how...". Fixing errors - why are they brought for decision? We have
   decided that errors should be fixed?"*: the grader's reading of `N`, `It` and `It/ii` (run 10's held G-1) is fixed
   as an error. At 19:54 the user was told that the gate's Roman-numeral agreement then goes from 72.546 to 72.516 %,
   and did not object; run 11 re-baselines that column.
3. **19:59** *"Q5 unison: If it is an error do not ask, fix it."* The arbitrary order of unison notes is fixed as an
   error. Collecting every note of the score at each growth step is a defect against the whole-score rule, not a speed
   option.
4. **20:02** *"If inference changes between almost at end of score and at end of score - keep it internal - otherwise we
   would ALWAYS show inference at start and end of scores as "unsure"?"* Reaching a score end never shows an answer as
   unsure; any record of it stays internal. Settles design §3 item 10 against its §6 example. The code stays as it is
   (cut off only at the safety limit or an empty step).
5. **20:03, 20:04** *"That a score starts or ends is totally natural and should be considered as a fact when
   inferrring."* / *"At least they are phrase starts / ends - also atart /ends of chord sequences."* A principle for the
   inference: input to the group 3 recount and refit (OI-443). The opening key-signature prior applied at every span's
   first event breaks D-450 and is fixed in run 11 as an error.
6. **20:08** *"(At least) two necessary total eradications: inference on entire scores / jazz"*. Whole-score work
   (decode, note collection, facts, meter grid, bar search) only on an explicit whole-score request (2026-12-22);
   Jazz removed totally (OI-444, OI-445).
7. **20:10, 20:11** *"Jazz: we should NOT test / measure / evaluate against JAZZ / BAROQUE - we should instead base our
   work around the (at the moment) five identified idioms. ..."* / *"If we have based work on "jazz" or whatever - if
   possible (maybe not) - translate that to specific idiom-settings."* Presets stop being test and measurement axes;
   work is grouped by idiom; preset-based values are translated to idiom settings where the evidence allows, the rest
   listed, unvalidated values kept marked. Nothing useful is deleted before it is translated or listed for the user.
   Which idioms the inference should know goes to its own proposal.
8. **20:14** *"Q1b: as recommended."* Run 11 measures the growth settings on clicked single notes; the user then
   chooses the settings.
9. **20:16** *"yes. And if you want to fix anything that is not related to abstract inference (like presentation to
   end user in a non abstract way, or anything that is not inference at all like tuning) - stop and ask."* Run 11 may
   commit and push directly to `master`. **Standing rule:** before changing code that is not about the abstract
   inference (presentation to the user, menus, preferences) or not inference at all (tuning), stop and ask the user.

**Withdrawn from the surface:** the old Q5 to Q11 and Q12's caching item; the preset question (already decided:
`cowork_style_taxonomy_proposal.md` §4, §6, §6a; ARCHITECTURE.md §6.7, §6.8; D-542).

**Algorithm:** the step setting of any size (item 1) and the click start (item 2) are rules of the bounded design's
build; no fitted value changes. The growth settings come back to the user with run 11's figures.

## 2026-12-25, 00:41 to 10:44: the idiom plan, spelling, the older analysis, and a review of the whole plan (project chat)

**The questions.** The coordinator's two posts of 2026-12-25 00:36 (from
`records/cowork/fix_plan/idioms_combined_account_2026_12_25.md`): Q1 the removal list (Jazz, and Baroque and Default as
test axes) with three additions; Q2 the four steps for finding which knowledge about a piece helps the inference.

**The user's words, and what each rules or asks:**
1. **00:41** *"sounds reasonable. question 1 - do we have enough variation and number of scores? question 2 - when in
   plan this fits."* The coordinator read it as (a) on both and said so; the user did not object. Q1 (a): the removal
   list with the three additions (the musical ideas behind the Jazz values written down first; the scores labelled jazz
   kept without the label; no idiom name for the Baroque and Default values), carried out with the gate rewrite after
   run 11 (OI-444). Q2 (a): the four steps as a plan only (OI-453); exact settings and scores to the user before
   measuring; the user asked before any trial version is built. Placement: step 1 after the group 3 refit, steps 2 to 4
   after group 4.
2. **09:05, 09:06** *"What all of that is to say is we sooner or later need to be able to identify misspelled notes, and
   if a chord inferences with different spellings give very different inference confidence - that is a clue to what has
   been misspellt. ..."* / *"If we mark notes possibly misspelled - the Chinese dataset could be actually useful?"* Not a
   ruling. The user was told (09:13) that a cost for "sounds right, spelled differently" was declined on 2026-10-07 (L2
   sitting, Ruling 1, Alternative C) and is only a candidate method (FRAMEWORK §8.7; ruling of 2026-12-10 16:47 (B)), and
   that the measurement of MuseScore's own spelling guess comes first, with OQ-L2-1 (OI-452).
3. **09:11** *"Ok, if it is persisted in the plan we will not forget it when we get there. And, somewhere in the plan I
   also assume we will tackle the "idioms" and what and where in the inference algorithms we have meaningful
   switches/tuners - maybe at some point "try what matters" or how you put it."* The spelling items, the pop collection
   POP909-CL (our own testing only, OI-271) and the four steps are kept in the plan:
   `records/cowork/fix_plan/fix_plan_additions_2026_12_25.md` §4 to §6.
4. **09:16** *"What is the "old analysis"? Remember, parallell paths (where we do not know anymore how inference was done
   and we compare two different things without knowing we are not comparing apples to apples, and we have duplicated
   logic) has been forbidden for a very long time.,"* The older analysis (OI-180) is deleted directly before B3 or as its
   first piece (`records/cowork/fix_plan/legacy_arm_deletion_plan_2026_12_25.md`). The cadence, pivot and key-area
   producers are the decided interim (the notation output contract, D-009) and stay until the L3 build. The preset
   buttons are asked separately before they are touched (the rule of 2026-12-24 20:16).
5. **09:17** *"So, we have two VERY important eradications to do. I wonder if there are any more important fixes
   forgotten."* A sweep found that the adopted L2 adjudication (2026-12-17 22:49) calls for rebuilding the estimator to
   L2's reading, and older open items the plan does not name; drafted as group 3's opening block
   (`records/cowork/fix_plan/fix_plan_additions_2026_12_25.md` §7).
6. **10:44** *"Sounds like you need to do a thorough, comprehensive, ambituous, holistic, serious, complete review of the
   plan?"* A separate thread reviews the whole fix plan, read only, and proposes a revised version; the plan's groups are
   rewritten once, from that proposal.

**Algorithm:** none of these changes a fitted value or the analysis. The settings plan (item 1) and the spelling
measurement (item 2) come back to the user before anything is measured.

## 2026-12-25, 11:58: the growth settings after run 11, question 1 (project chat)

**The question.** `records/cowork/fix_plan/surface_run11_rulings_2026_12_25.md` (three fresh readers, two corrections readers), Q1: how the growth goes around a click. The coordinator explained at 11:57, after the user's question of 11:56 about a click on the last sixteenth of a 4/4 bar, that the first reading hears only what sounds during the note, and every later reading adds whole bars on both sides (bars 9 to 11, then 8 to 12); not a sliding window. A bar's worth before and after the note itself was never measured.

**The user's words:** 11:58 *"4a on those conditions ok. write a reminder that a "window" now always is entire bars (and we do not know if that is good or bad)."*

**Ruled.** Q1 (a), provisionally: stop after two equal answers in a row, add one bar on each side per step. On the conditions of 11:57: where the growth settings are measured again (after the rebuild), the measurement compares whole bars with a bar's worth before and after the clicked note itself, and the answers for notes early and late in the bar; if the lopsided view hurts, it is changed. The reminder is OI-454. Q2 and Q3 of the same surface are not yet answered.

## 2026-12-25, 12:09: the 12-step plan, learning once, the empty reading, upbeats (project chat)

**The questions.** The plan review's three questions (posted 11:12; `/mnt/project-files/ms_plan_review_2026_12_25/summary_and_questions_2026_12_25.md`) and questions 5 and 6 of the run 11 surface (`records/cowork/fix_plan/surface_run11_rulings_2026_12_25.md`, posted 11:45 as chat questions 4 to 6).

**The user's words:** 12:09 *"1: a / 2: depends on what "non commercial use" is. Remember - we are not using the music itself to rearrange, compose or (re)distribute. We are also not training AI on it. We are comparing our own inference with what is publicly available which is ok. Comparing against when in rome does not entail we using it in our software. Also - musescore is non-commercial. / 3: a / 5: if expanding means we are expanding into silence - that IS a clue for inference (phrases, cadences, chord progression likely end when it is followed by "enough" silence (or the piece ends)? / 6.4 - are you syaing this is a bug and will be fixed? Upbeat bars - why should they not be considered whein infering? / Rest of 6: ok"*

**Ruled.**
1. **The plan:** (a), the 12 steps are adopted (`records/cowork/fix_plan/fix_plan_2026_12_25.md`), with Cowork's installed corrections: OI-206 diagnosed in step 1 before the deletion; the whole-bars reminder (OI-454) in step 7; upbeats named in step 4; silence as evidence in step 5.
2. **Permission:** not answered; the coordinator answers the question about non-commercial use. Nothing is sent to anyone.
3. **Learning the values:** (a), once, after the rebuild. This replaces the 2026-12-22 00:33 placement of the recount and refit right after L1's check (L2-S38 "counted once, and frozen" stands).
4. **The empty reading (run 11 surface Q2):** no letter; the coordinator takes (a), keep growing, for the provisional setting (an empty reading is a failure of the analysis, not a silence). The user's point that silence is itself evidence goes into step 5's design (OI-443, beside L2-S13 and L2-S44).
5. **Run 11 surface Q3:** items 1, 2, 3 and 5 no objection (safety limit 16 bars; the last whole-score place, `analyzeSectionFromRecord`, removed first; the silence read-through fixed with a test; records). Item 4: yes, a bug: `jointdecoder.cpp:104` drops every bar-0 note (a stopgap from OI-184 (a)); step 4 of 12 fixes it; OI-184 no longer counts as resolved for that part.

## 2026-12-25, 12:16 to 12:26: "no chord", few notes, the pruning limits as bugs, the presets, commits to master (project chat)

**The user's words:** 12:16 *"There might always be passages where we cannot infer with any reliability, within the actual user-selected area, or outside. Suggestion: why do we not consider "no chord inference possible due to no or too few sounding notes - with high confidence" more or the less the same as "chord infered with high confidence"? Is not the answer "no chords here" a result as valid as "here is cm7 followed by Adim"?"* 12:21 *""few notes doesn't mean no chord." Yes - VERY important - but is not our inference algorithms celever enough to infer chords even if notes are few (vertically, sounding at the same time, and horizontally - no arpeggios or similar to take hints from)?"* 12:23 *"Fault = bug = should be fixed without needing a decision surface. Do we still maintain a list of known bugs? ..."* 12:26, to the coordinator's two questions (preset choice; commits to master): *"1: a / 2: a"*.

**Recorded.**
1. **Correction to the 12:09 entry, item 4:** silence as evidence is already decided (2026-10-05, L2 silence-and-no-chord sitting, Ruling 2, beside L2-S44). The plan carries it as a requirement of step 6 (facts in step 4); step 5 designs only its form, its weights and the piece's end (OI-443).
2. **"No chord" over sounding music:** Ruling 1 of 2026-10-05 stands until the user changes it (a chord is always inferred over sounding music; DP-Q open; D-498). Step 5 tries and measures "no chord" as a rival with its own weight for every span, never a rule on the number of notes, after checking whether any graded collection writes a no-chord label.
3. **Few notes:** step 5 grades passages with few notes, together and in succession, as their own group, with the limits lifted.
4. **The limits that throw chords out before they are weighed** (six keys, four moments, struck root; OI-215, OI-226, OI-227) are bugs, fixed in step 6 without a question (D-329). A question only if step 5's time trial shows a limit must stay at the highest effort setting. One unreadable stretch never empties the readings around it. A thread "List all known bugs" builds the bug list from the register (read only); Cowork lands what it proposes.
5. **Presets (a):** the whole preset choice leaves the preferences; anyone who had chosen one gets the default. Done in step 1 with the old analysis, its only reader.
6. **Commits (a):** runs in this plan save finished, tested work directly to `master`, for all runs from now on. Everything the user has been promised to see still comes to them first: the deletion list, changed readings, the design and the new analysis.

## 2026-12-25, 12:54 to 13:06: the deletion list's first answers, one note source, the sustain pedal, the loss check

Times are Stockholm time; the user's words verbatim, relayed by the coordinator.
1. **Deletion list Q1 (a), with a condition** (12:54): *"1a: delete still means YOU know that this existed and can be retrieved in git-rep?"* Before the deletion: a named git tag on the last commit that holds everything, pushed, and a record of each deleted part in plain words with its files and the tag, named in the plan, the register (OI-180) and CLAUDE.md's reading table.
2. **One source of notes for the chord track** (12:54): *"[...] smells VERY badly of duplicated paths / duplicated logic that should be eradicated."* Both collections (`analyzeSectionFromRecord`'s and the overwrite through `collectRegionTones` at `notationimplodebridge.cpp:642`) are replaced by the present analysis's own notes in step 1. Step 2 *replaces* the commands' whole-score request; it adds nothing beside it. A search of the surviving code for other duplicated logic placed 12 finds by step (plan §9).
3. **Deletion list Q3 (a)** (12:56): *"3a: can pedal points be inferred / be presented in user interface based on inference-results we already do?"* The dead "X ped." code goes. Pedal points are inferred as a note's role in step 6 (OI-194) and shown as decided with the user in step 11; no rule on top of today's results.
4. **Sounding notes and decay** (12:58): *"The program should look at "SOUNDING notes" at each specific point in time, more or less regardsless of when they were struck (we HAVE discussed that some intruments decay so there is no sound after a while - like piano as opposed to organ)?"* Restates 28 July, Ruling 63 of 11 August and OI-228. Step 5 designs decay (OQ-L2-19): full weight as the start, decay by instrument and tempo as the measured alternative, with the damper pedal (L2-S47); piano music is needed (step 3).
5. **The sustain pedal is a fact** (12:59): *"I REALLY hope this is a fact that is input to inference algorithms in order to decide what is actually sounding."* Run 12's new mark reader publishes pedal spans and PEDAL-HELD notes (S-41, S-54); step 4 builds the facts, step 5 designs their use, step 6 uses them. The old pedal tail is saved before the deletion.
6. **The loss check** (13:00): *"What else are we losing? Have you REALLY done a check so we do not lose anything useful? Appears like we have not."* A separate thread reads everything on the deletion list; the deletion becomes a later run, after its result, the user's view of it and the saving of its finds. A first re-reading found seven missed mechanisms (`records/cowork/fix_plan/musical_mechanisms_reread_2026_12_25.md`).
7. **Texture** (13:03): *"Do your homework: [...] I suspect this IS useful analysis that helps inference."* Q4 is withdrawn; the texture classifier is off the deletion list until "Find whether texture helps inference" reports.
8. **Good and bad ideas** (13:06): the user asks whether all good ideas from the Antigravity research, the specifications and the code are kept and the bad ones discarded. The 175 candidates of FRAMEWORK §8.7 must be weighed in step 5's design, before the rebuild; "Keep good ideas, discard bad ones" proposes placements, landed once the user has seen them.
Q2 (the "infer key and mode" checkbox) is open.

## 2026-12-25, 13:11: the 175 candidates are weighed in step 5, before the rebuild

The user, on the coordinator's 13:07 post (*"Step 5 of 12 designs the new analysis, so they must be weighed there, before we build."*): *"Make sure this is persisted in plan."* Written into the plan's step 5 "Done when": all 175 candidates of FRAMEWORK §8.7 (114 methods, 61 building blocks), plus what "Keep good ideas, discard bad ones" adds, are weighed in the design, each with an outcome and a reason; step 6 does not start before that. Weighing does not admit a candidate: admission stays the user's ruling after measurement.

## 2026-12-25, 13:18 — the "infer key and mode" checkbox (deletion list Q2)

Asked (project chat, 13:18): what happens to the preferences checkbox "infer key and mode", which no analysis reads and which only greys out other controls: (a) remove it, (b) make it turn off the display of keys, (c) leave it until step 11. Recommended (a).

The user, 13:18: "yes"

Ruled: (a). The checkbox is removed; the separate controls for showing keys ("Write key/mode annotations", status-bar "Key/mode") stay and are always available. Done in run 13 with the deletion (step 1 of 12, part 2), not in run 12. Approved under the 2026-12-24 20:16 rule (presentation changes are asked first).

## 2026-12-25, 13:57 — the texture classifier

Asked (project chat, 13:57): what happens to the code that sorts passages into four kinds of writing (textureclassifier), which nothing uses and nobody sees: (a) remove it now, save how it works, rebuild it for the trial in step 5; (b) leave it unused until the trial; (c) remove it and do not try it. Recommended (a). The voice-following code beneath it stays in all three.

The user, 13:57: "A - IFF it is persisted in plan that this is to be done."

Ruled: (a), conditional. Written into the plan (fix_plan_2026_12_25.md): step 5's "Done when" requires the classifier rebuilt from its saved description and tried in the real program, with and without it, on chords, keys and where chords change, with the result recorded, before step 6 starts; step 1 item 5a lets run 13 delete it only when that text is committed on master and its description, the values for the four kinds, its study and a named git place are saved. Each voice's movement is collected in step 4 and tried in step 5; voicelinearview/voiceleadingprofiles stay until step 4 has taken over their content.

## 2026-12-25, 16:42 — asking DCML about the v1.0 piano licence

Asked (project chat, 16:40): add to the open DCML question whether the v1.0 release of their nine piano corpora (December 2022, CC BY-SA 4.0; later releases NonCommercial) was meant to be CC BY-SA and covers the scores; (a) yes, add it; (b) wait for the first answer. Recommended (a).

The user, 16:42: "a"

Ruled: (a). The user posts the comment themselves. Nothing is learned from those pieces before DCML says yes (D-292, OI-271). Recorded in the plan, step 3 item 2, and OI-38/OI-39/OI-271.

## 2026-12-25, 16:57 — which notes count: an instrument's part, and x note heads

Asked (project chat, 16:56), from the preparation of steps 3 and 4: (1) working in a single instrument's part, which music should the analysis hear: (a) the full score at that place, answer shown in the part; (b) the part only, as today; (c) the part only, said beside the answer; (d) the full score with a switch to "this part only". (2) Notes with an x head on an ordinary staff: (a) left out of the harmony; (b) read as ordinary notes, as today; (c) only those marked dead notes left out. Recommended (a) and (a). Seven notices shown with them (% bars as written out; two-note tremolo as both sounding; G♯ tied to A♭ one held note; 6/4, 9/4, 12/4 in threes; written groupings followed; an alternative staff counted if set to sound; an unexplained short bar starts on a strong beat).

The user, 16:57: "a"

Ruled, reading stated by the coordinator to the user: (a) on both. In a part the analysis listens to the full score at that place (plan step 2); x-head notes are left out of the harmony, with the reason recorded (plan step 4). The notices drew no objection.

## 2026-12-25, 19:19 — no inference while the score is being changed

Asked (project chat, 18:59, with the run 13 draft): while a note is dragged, should the status bar (A) analyze only when the drag ends and show nothing meanwhile, or (B) analyze at every move, now from the passage only?

The user, 19:19: "So, by dragging you are suggesting that one would like to see the different chords inferred - because that is what decides where the user wànts to drop a note? Not very likely. My instinct says NO inference while dragging (or any other ongoing score change)"

Ruled, reading stated by the coordinator to the user: (A), widened. While any change of the score is in progress (dragging, note input, text or value editing, grip editing), the status bar infers nothing and shows no chord or key; when the change has ended, the one selected note is read once with the bounded reading. Where the code cannot tell a change's end safely (holding an arrow key: each press is a finished command), nothing is guessed and the user is told. Carried out for the status bar in run 13 (piece S, item 4); the same rule is written into the plan's step 2 for the right-click menu and the commands.

## 2026-12-26, 10:23 — run 14 released; the OI-397 crash fixed if it is the suspected kind

Asked (project chat, 07:20, by the coordinator, after run 13): (1) may run 14 start with the deletion list as it now stands (what goes, what stays or is moved first, what is saved first, the separate repairs: the held arrow key, the stale status-bar text, the 13 settings-dependent tests), saving directly to `master`; (2) the crash when the analysis's chord symbols are added to a selection that already has some (OI-397): (a) fix it in run 14 if the cause proves to be the suspected kind, symbols removed from a list while the program still goes through it, otherwise come back to the user; (b) only find the cause now and fix it in step 11. Recommended: yes; (a).

The user, 10:23: "yes and a"

Ruled: (1) yes; (2) (a). Run 14's piece O finds the cause first and fixes it only if it is that kind; otherwise the user is asked again.
