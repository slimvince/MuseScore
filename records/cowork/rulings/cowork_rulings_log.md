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
