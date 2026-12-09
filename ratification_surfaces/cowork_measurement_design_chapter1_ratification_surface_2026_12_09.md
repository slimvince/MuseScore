# Ratification surface — chapter 1 of the measurement-design specification (the ground truth), 2026-12-09

> **STATUS: RATIFICATION SURFACE; RULED "A" on all four questions by the user, 2026-12-09, 15:31, 15:33, 15:36 and
> 15:37 (`records/cowork/rulings/cowork_rulings_log.md`, the entries of those times); chapter 1 is ratified.**
> *Former wording, kept:* "RATIFICATION SURFACE, delivered for reading. Nothing is asked in the turn that delivers it;
> NOT RULED."
> Cowork, 2026-12-09 (Stockholm), model `claude-opus-5-5`, the sitting started on `records/cowork/progress.md`
> ("Next", item 1) at `refs/heads/master` = `604c172476…` [checked]. The chapter ruled on is
> `cowork_derived_specification_measurement_design_2026_12_09.md`, as corrected after its fresh-reader check (its
> §C1.6), on disk at sha256 `a201597c…` and not yet in git [checked by staging it back].
>
> **The form.** None of the four questions below changes an algorithm of the analysis. Your rule of 2026-12-09, 08:10
> would therefore allow the short form. I use the fuller form, every alternative with its reasoning on each ground and
> its cost, because questions 1 and 4 fix what today's governing measurement may call ground truth [reading: you may
> say the short form would have done]. The questions come in later turns, one per turn.
>
> **Labels**, only on claims that carry a decision: [checked] read at the object by this sitting; [relayed] taken from a
> record this sitting did not re-read at its own home; [reading] this sitting's inference, yours to overrule.

## 0. What is being decided, from the beginning

**The phase and the chapter.** The measurement-design phase writes down, as a specification, how the output of the
harmonic analysis is compared with human analyses, which human analyses count as the standard, and how good that
standard itself is. You ruled on 2026-12-09, 09:53 that it is one file in six chapters, each chapter ratified before the
chapters that rest on it are derived. Chapter 1 is *the ground truth*: what counts as the standard a measurement grades
against, and how an annotation's labels are read before anything is compared with them.

**What chapter 1 says, in ten plain sentences** (its statements M-S1 to M-S10):
1. Only a published human analysis is ground truth. No computer analysis is, whether music21's, ours, or an automatic
   analysis a corpus ships beside its human ones. Our own stored outputs are only checks against change.
2. A human analysis is a reading made under its own rules, so a difference between it and ours can be a difference
   between two readings, not only an error of ours.
3. Each analysis is read under the written rules of its own standard and the version its corpus declares: how long a
   label holds, what "no harmony" means, what a missing inversion means, and alternative readings, which are kept.
4. Both annotation standards write a key as major or minor only. The DCML standard says that Dorian and Phrygian music
   is written as a minor key, and Lydian and Mixolydian music as a major key. RomanText says nothing about modes.
5. Only the DCML standard writes one key for the whole piece (the *global key*). A RomanText analysis has no such key,
   so it cannot be graded on the global key (question 1 below).
6. Whether a passage changes key or only touches on another key is left to the analyst's judgment by both standards.
   Academia found no length rule in either.
7. How each mode our analysis can produce is graded against the two modes an analysis can write (question 2 below
   concerns one part of this).
8. A disagreement on a passage that our analysis reads in a mode the human analysis cannot write is kept in every count
   and reported as a class of its own.
9. A human analysis serves as ground truth only if its source is recorded. It must also be pinned to a version, paired
   with the score it was made on by content (never by catalogue number), and recorded as written or converted; where
   the original of a converted analysis exists, the original counts.
10. How accurate the human analyses themselves are is a quantity still to be measured (chapter 4). Until it is, every
    agreement figure we report says so.

### Part 1: what ratifying chapter 1 files as documentation only

Ratifying chapter 1 adds a specification of the **measurement**, not of the analysis. As documentation it:
- files the ten statements, three open questions (OQ-M1 to OQ-M3) and the terms table into the new file;
- files nine findings comparing chapter 1 with today's measurement (§C1.4). Each is a finding for the audit phase, and
  none changes a running measurement tool, gate or committed reference now (the phase's own constraint, §3.5 of
  `ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md`) [checked: the chapter's banner];
- files the record of the fresh-reader check (§C1.6).

Already done this sitting, as a documentation-only correction and not a question: Batch 29's summary in
`reading_pass/research_sorting.md` said the DCML standard writes Lydian and Mixolydian as major keys, and left out that
it writes Dorian and Phrygian as minor keys. It now says both, and its former wording is kept at the end of that file
[checked by staging the file back].

### Part 2: what changes the algorithm

**Nothing in chapter 1 changes the analysis's algorithm**, and none of the four questions does. The currently decided
method is the one the standing file `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §3 states [checked]: the
five specification files (`FRAMEWORK.md`, the L0/L1, L2 and L3 specifications, and the voice-leading axis file) at the
blobs of the second coherence-review edit list, commit `f1787735cb…`. That is: L3's method as ratified on 2026-11-29,
plus the coherence review's additions of 2026-12-07 (the rule turning candidate scores into masses with one fitted
divisor; L2's rule combining pair terms at a repeat junction; L3's continuo-grain figure under a held bass note; L2's
degree counts on the natural-minor collection in minor; L3's three declared cadence vocabularies). On tonality it is
L2-S6: spelled tonics in two modes, major and composite minor (one minor whose sixth and seventh degrees vary)
[checked].

What chapter 1 does change, once the audit applies it, is what today's measurement may **report as ground truth**
(question 1). That is a change of the measurement's rules, not of the analysis.

## 1. Question 1: where the global key has a ground truth (M-S5)

**The passage ruled on**, M-S5's headline: *"Of the two standards, only the DCML standard writes a global key. For a
RomanText annotation the global-key column has no ground truth, and a comparison of global keys counts such a piece as
not covered."*

**The facts.**
- The DCML standard writes one key for the whole piece at its first label, as a note name (for example `Ab.I`), and
  every local key as a Roman numeral relative to it (MD1-Q1-C12, C14; the quotations established in Batch 29).
- RomanText writes a sequence of absolute keys. The *When in Rome* syntax guide calls each one the start of *"a new key
  area (including, necessarily, the start of the piece)"*. The first key is not described as the key of the whole piece
  [checked: `wir-syntax.md`, *New key*].
- The DCML tutorial's own example of why the two differ: a C major piece opening with a slow introduction in A minor is
  written `C.vi.i`, so its global key is C major while its opening key is A minor [checked: `dcml-tutorial-key.html`].
- You ruled (convention 3, 2026-07-12) that key agreement is reported against both the global key and the local key
  [checked: `docs/rules/gate_and_preset_policy.md` line 203].
- Today's governing measurement grades the Bach chorales against *When in Rome* analyses, all of which are RomanText
  (MD1-Q1-C30), and reports key agreement *"vs HOME/global"* [checked: lines 60 to 61 and 320 of the same file]. What
  supplies that global key was not read; it is an audit question (§C1.4 item 1).

### A — adopt M-S5 as derived: no global key is taken from a RomanText analysis

The global-key comparison runs only on DCML analyses. A RomanText piece is counted as not covered in that comparison.
- *Towards the ultimate objective (#4):* the global-key figure measures agreement with a key an analyst actually
  wrote. It loses the chorales as global-key evidence until a DCML-annotated corpus carries that column.
- *Towards the guiding principles:* convention 1 (only the human analysis is ground truth) and #18 (no load on an
  unverified premise) hold without exception; convention 3's two columns stay, and the global one says where it has a
  ground truth at all.
- *Meta level:* acts on the analysis's measurement.
- *Cost:* today's global-key column on the chorales loses its standing as a ground-truth figure when the audit applies
  this. Nothing changes in any running tool now.

### B — overrule: the first key of a RomanText analysis is taken as its global key, as a declared ASSUMPTION

- *Towards the ultimate objective (#4):* keeps the chorales in the global-key comparison. On every piece that opens
  outside its home key (the tutorial's case), the figure grades against a key the analyst never wrote as the home key.
- *Towards the guiding principles:* the rule is ours, so it must be carried as an ASSUMPTION under #18 with a
  falsifier and validated before the figure carries load (#19). Until then convention 1 is bent: part of the "ground
  truth" is our reading.
- *Meta level:* acts on the analysis's measurement.
- *Cost:* an assumption to validate, plus a premise ledger entry. How often the first key differs from the home key on
  the chorales is not known [reading].

### C — overrule: a global key derived from the whole RomanText key sequence by a stated rule (for example the key holding the most duration, or the closing key), as a declared ASSUMPTION

- *Towards the ultimate objective (#4):* likely closer to the analyst's sense of the home key than B on pieces with
  introductions [reading], but still a rule of ours, not something the analyst wrote.
- *Towards the guiding principles:* as B. It also needs a choice among rules, each of which needs validating (#19).
- *Meta level:* acts on the analysis's measurement.
- *Cost:* as B, plus choosing and establishing the rule.

### Recommendation: A

Only A keeps "ground truth" meaning what an analyst wrote. B and C keep a number on the chorales by putting our own
rule in the analyst's place, which convention 1's clause (iii) forbids (*"no self-annotation ever enters a
measurement"*). What A loses is the chorales as global-key evidence; the local-key column, which RomanText does write,
stays on the chorales.

## 2. Question 2: convention 2's rule or its explanation, for three of the five exotic modes (OQ-M3)

**The passage ruled on**, convention 2 as you ruled it on 2026-07-13: *"grading reduces it to the minor key of the
collection it belongs to — an emitted C♯ Phrygian dominant grades as F♯ minor, the key it is the dominant of"*
[checked: `docs/rules/gate_and_preset_policy.md` lines 193 to 197]. The five modes are named at lines 129 to 130:
*"Phrygian dominant, altered, Lydian dominant, Lydian augmented, Mixolydian ♭6"* [checked].

**The facts.**
- The convention contains a rule, *the minor key of the collection the mode belongs to*, and an explanation, *the key
  it is the dominant of*. For two of the five modes they give the same key: on G, the Phrygian dominant belongs to C
  harmonic minor and the Mixolydian ♭6 to C melodic minor, and G is the dominant of C. For the other three they differ
  [reading: the parent collections are standard music theory; the file does not state them]: on G, the altered scale
  belongs to A♭ melodic minor, the Lydian dominant to D melodic minor, and the Lydian augmented to E melodic minor. The
  rule therefore gives A♭ minor, D minor and E minor, while the explanation would point to C for the first two.
- The decided method produces none of the five modes: L2-S6 admits major and composite minor only, and the increment
  named beside it lists only the church modes [checked]. So the question bears on today's measuring tool, and on any
  future analysis that produces these modes, not on the decided method.
- Whether the measurement you ruled convention 2 on covered all five modes, or mainly the two where rule and
  explanation agree, is in its report, which chapter 1 set aside as audit question A3 and did not read.

### A — leave OQ-M3 open; chapter 1 is ratified without settling it, and it goes to the audit with A3

- *Towards the ultimate objective (#4):* no effect on the decided method, which produces none of the five. The
  answer is decided on the measured evidence once the audit has read the report.
- *Towards the guiding principles:* #18 and #19: no decision rests on a measurement not yet read.
- *Meta level:* acts on the analysis's measurement, later.
- *Cost:* a convention that is internally ambiguous for three modes stays in force for today's tool until the audit.

### B — the rule governs now (the parent collection's minor key); the explanation is corrected to apply to two of the five only

- *Towards the ultimate objective (#4):* takes the convention's operative words as written. For the altered scale
  it grades a G dominant sound against A♭ minor, which may disagree with how an analyst hears it [reading].
- *Towards the guiding principles:* decided before the measurement behind it is read (#18).
- *Meta level:* acts on the analysis's measurement.
- *Cost:* a correction to a ruled convention, later possibly reversed by the audit.

### C — the explanation governs now (the key the mode's tonic is the dominant of); the rule is corrected

- *Towards the ultimate objective (#4):* closer to how a dominant-function passage is usually heard [reading]. It
  gives no clear answer for the Lydian augmented, whose seventh is major, so that chord is not a dominant seventh.
- *Towards the guiding principles:* as B.
- *Meta level:* acts on the analysis's measurement.
- *Cost:* as B, plus a rule still to be written for the Lydian augmented.

### Recommendation: A

The decided method does not produce these modes, the measurement that grounds convention 2 is unread, and the audit is
where it is read. Deciding now gains nothing for the analysis and risks being undone.

## 3. Question 3: the file's form

**The passage ruled on**, from the chapter's banner: *"One file … named like the other derived specifications; a §0
terms table; the six chapters in order; statements numbered M-S1, M-S2 and onward across all chapters … each statement
with Defense, Source class, Status and, where it carries load, Premise and Falsifier … A specification is bound by the
fourteen sections of `cowork_design_doc_template.md`; how the chapters sit in them is not settled here."*

**The facts.**
- The template's kind list says the fourteen sections (introduction and purpose, constraints, context, solution
  strategy, building blocks, runtime view, data design, crosscutting concepts, decisions, quality and testing, risks,
  glossary, background, related work) bind every specification *"in full"* [checked: its lines 77 to 85].
- The ratified L2 and L3 specifications do not use those sections. Their structure is terms, subject, how to read a
  statement, the statements, open questions, and the derivation's own record. A search of both files for "template" and
  "fourteen" finds nothing [checked by search]. Where, if anywhere, the record reconciles them with the template was not
  found by this sitting.

### A — the L2 and L3 form, as the chapter proposes; the fourteen-section question stays open for all the derived specifications together

- *Towards the ultimate objective (#4):* none either way; form does not move inference.
- *Towards the guiding principles:* one form for all the derived specifications (#6). The template's rule is neither
  met nor waived, and it is recorded as open, not silently passed.
- *Meta level:* about the documentation's form.
- *Cost:* one open point carried, which already exists for L2 and L3.

### B — this file follows the fourteen sections, with the six chapters inside them

- *Towards the ultimate objective (#4):* none either way.
- *Towards the guiding principles:* meets the template for this file. It makes this file's form differ from the
  ratified L2 and L3 files.
- *Meta level:* about the documentation's form.
- *Cost:* a restructuring of chapter 1 now, and a mapping decided for chapters 2 to 6 before they are derived.

### C — the L2 and L3 form, plus one closing section that says, for each of the fourteen, where the file answers it or why it does not apply

- *Towards the ultimate objective (#4):* none either way.
- *Towards the guiding principles:* keeps one form for the derived specifications and makes this file checkable
  against the template.
- *Meta level:* about the documentation's form.
- *Cost:* one short section, written when the last chapter is ratified.

### Recommendation: A

The question is the same for every derived specification, so it is best answered once for all of them. Answering it
for this file alone would split the form. If you want the template met now, C is the cheaper way.

## 4. Question 4: ratify chapter 1

**What is ratified:** statements M-S1 to M-S10, with the results of questions 1 to 3; open questions OQ-M1 (how agreement
is credited against an analysis that carries an alternative reading, to chapter 2), OQ-M2 (the test that makes a modal
reading "defensible" under convention 8, for when the church modes are admitted) and OQ-M3 (as question 2 rules); the
nine findings of §C1.4, for the audit; and the check record of §C1.6.

**Two readings inside the statements that are yours to correct, and are ratified with them unless you say otherwise:**
- M-S4 (b) and M-S7 (b): the DCML standard writes Dorian and Phrygian music as minor keys but does not say on which
  tonic. The chapter reads it as the same tonic, because the reference's next sentence measures degrees "from the
  tonic". That reading decides how a Dorian or Phrygian reading would be graded once the church modes are admitted.
- M-S1: that principle #21 (the ground truth's accuracy is itself measured) presupposes a human analysis is the
  chapter's reading beside convention 1, not #21's words.

### A — ratify chapter 1 as corrected, with questions 1 to 3 as ruled

- *Towards the ultimate objective (#4):* chapters 2 and 3, on which the grading of root, Roman numeral and key rests,
  can be derived on a fixed ground truth.
- *Towards the guiding principles:* #18 (each chapter ratified before the next rests on it), as your ruling of 09:53
  set.
- *Meta level:* acts on the analysis's measurement.
- *Cost:* none beyond the landing run.

### B — ratify with named statements held back

- *Towards the ultimate objective (#4):* chapters 2 and 3 can be derived only where they do not rest on a held
  statement [reading: M-S3 and M-S5 are the ones chapter 3 rests on most].
- *Towards the guiding principles:* as A, for the part ratified.
- *Meta level:* acts on the analysis's measurement.
- *Cost:* a further sitting for the held statements.

### C — do not ratify; chapter 1 goes back for re-derivation

- *Towards the ultimate objective (#4):* delays chapters 2 to 6.
- *Towards the guiding principles:* right only if a statement is wrong in substance; the fresh-reader check found
  wording to narrow, and no statement wrong in substance [reading: of §C1.6].
- *Meta level:* acts on the analysis's measurement.
- *Cost:* a deriving sitting.

### Recommendation: A

## 5. What this surface does NOT do

It changes no algorithm, no running measurement tool, gate or committed reference, and no ruled convention. It writes
no dispatch and allocates no decisions-register identity. The landing of chapter 1, this surface, the corrected
`reading_pass/research_sorting.md` and the progress file is the standing landing run's, by Claude Code, after the
ruling.

*Provenance: Cowork, 2026-12-09 (Stockholm), from the objects named at each label, read through the file tools on staged
copies. No device-shell call was made.*
