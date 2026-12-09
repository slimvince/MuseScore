# Ratification surface — chapter 3 of the measurement-design specification (chord root, Roman numeral, local key and its mode), 2026-12-09

> **STATUS: RATIFICATION SURFACE; RULED "A" on all three questions by the user, 2026-12-09, 21:55, 21:58 and 21:59
> (`records/cowork/rulings/cowork_rulings_log.md`, the entries of those times); chapter 3 is ratified.**
> *Former wording, kept:* "RATIFICATION SURFACE, delivered for reading. Nothing is asked in the turn that delivers it;
> NOT RULED."
> Cowork, 2026-12-09 (Stockholm), model `claude-opus-5-5`, the deriving sitting started on `records/cowork/progress.md`
> ("Next", item 1). The chapter ruled on is chapter 3 of
> `cowork_derived_specification_measurement_design_2026_12_09.md`, as corrected after its fresh-reader check (its
> §C3.6), on disk and not yet in git.
>
> **The form.** Question 1 bears on what L2's combination weights will be fitted towards at one kind of chord, which
> the L2 specification left to this phase, so it gets the full form; questions 2 and 3 get it too, for one surface in one
> form. The questions come in later turns, one per turn.
>
> **Labels**, only on claims that carry a decision: [checked] read at the object by this sitting; [relayed] taken from a
> record this sitting did not re-read at its own home; [reading] this sitting's inference, yours to overrule.

## 0. What is being decided, from the beginning

**The phase and the chapter.** The measurement-design phase writes down how the output of the harmonic analysis is
compared with human analyses: one file in six chapters, each ratified before the chapters resting on it are derived
(your ruling of 2026-12-09, 09:53). Chapter 1 (the ground truth) and chapter 2 (the common rules of every measurement)
are ratified. Chapter 2 said that each component of a label is graded separately and that chapter 3 defines the
components. Chapter 3 does that for the chord root, the Roman numeral and the local key.

**What chapter 3 says, in eight plain sentences** (its statements M-S23 to M-S30):
1. Before anything is compared, every human label is turned into the musical values it states (pitches, keys,
   intervals, chord qualities) by the rules of its own annotation standard. Numerals are never compared as text. This
   matters most for the sixth and seventh degrees in minor: in C minor, `vi` is A♭ minor in a DCML annotation and A minor
   in a *When in Rome* annotation. A program is used for that reading only once it is shown to give the standard's
   values.
2. A label has six components: local key, applied target (the chain of keys an applied chord points to, or none),
   degree, quality, inversion, and root. The whole Roman numeral agrees where the first five agree. The chord alone
   (root, quality, inversion, which is our chord symbol) is graded beside it and does not depend on the key.
3. The root is compared spelled (C♯ is not D♭), with the pitch-class comparison beside it. A moment the human labels as
   an augmented sixth is left out of the root comparison, because our analysis, following the theory of those chords,
   gives them no root (question 2 below).
4. The cadential six-four, which the DCML standard writes as a dominant (`V(64)`) and *When in Rome* as a tonic six-four
   (`I64` or `Cad64`), is graded as written in the strict share, and either of our two readings of it is credited in the
   acceptable share (question 1 below).
5. The local key is graded on tonic and mode together, spelled; tonic alone, mode alone and enharmonic keys counted as
   one are published beside it; on DCML annotations it is also graded against the human's global key (your convention
   3); and the share that simply holding the human's most-used key would reach is published as a reference.
6. Where the key changes is graded as you ruled in convention 9: each of our key changes is matched to one of the
   human's within a tolerance in notated time (exactly, within one beat, within one bar, all three published), giving
   precision and recall; a change to the wrong key at the right place is counted apart; whether ours come earlier or
   later is published; where the human writes a pivot chord in two keys, our change counts at either of its edges.
7. Where the human changes key and we write applied chords, or the reverse, nothing is credited as agreement (your
   convention 10), unless the human analysis itself records both readings. Three diagnostic values are published
   beside: the chord alone, the key each chord is read in, and the length of such passages in each direction.
8. Two questions the L2 specification left to this phase are answered: a human label that changes where only a
   suspension resolves does not count as a chord boundary, and a human label that starts where our analysis has no
   boundary needs no rule of its own.

### First: what ratifying chapter 3 files as documentation only

Ratifying chapter 3 adds rules for the **measurement**, not for the analysis. As documentation it files:
- the eight statements, one new open question (OQ-M5, for chapter 4: how far two human analysts differ in placing a key
  change, and how often one writes a tonicization where the other writes a modulation) and ten new terms;
- eight findings comparing chapter 3 with today's measurement (§C3.4) and three audit questions (A9 to A11), each for
  the audit phase; none changes a running measurement tool, gate or committed reference now (the phase's constraint,
  §3.5 of `ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md`);
- the record of the fresh-reader check (§C3.6).

A finding about Academia's answers: its row MD3-Q1-C38 says music21's two usual readings of the minor sixth and
seventh degrees differ only for doubled or unusual accidentals; the *When in Rome* guide's own tables show they already
differ for a single sharp or flat (`#vii` in A minor is G𝄪 minor under one and G♯ minor under the other) [checked]. This
is the case of the standing file's Owed item 7, and M-S23 now requires any reading program to be checked against those
tables.

Two findings from the comparison you may want to see now: today's root comparison is by pitch class and is the value
the hard stop is governed by (§C3.4 items 1 and 3), while chapter 3 compares spelled roots and makes no component the
governing one; and the draft metric design believes the DCML standard writes the cadential six-four as `I64`, which the
DCML reference contradicts (§C3.4 item 5) [checked].

### Second: what bears on the algorithm

**Nothing in chapter 3 changes a ratified statement of the analysis's algorithm.** The currently decided method is the
one the standing file `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §3 states [checked]: the five
specification files (`FRAMEWORK.md`, the L0/L1, L2 and L3 specifications, and the voice-leading axis file) at the blobs
of the second coherence-review edit list, commit `f1787735cb…`. What chapter 3 grades is what that method publishes:
per span a tonality and a chord decided as degree, quality, figure and applied target (L2-S27); in minor, degrees
counted on the natural-minor collection (L3-S2); the chord symbol with a spelled root, and no root for an augmented
sixth (L3-S2, L3-S5); applied and diatonic-in-a-new-key readings both carried as rivals (L2-S18); the cadential
six-four under two readings, carried as rivals, no theory principal (L2-S29) [checked at the specifications].

**One statement of chapter 3 fills in what that method left open.** The ruling beside L2-S29 leaves to this phase
*"whether the grading accepts either rival"* at a cadential six-four [checked]. Because chapter 2 aims the fit of L2's
combination weights at the acceptable share (M-S20, ratified), the answer decides which way the fit is pushed at those
chords. That is question 1. Everything else in chapter 3 decides how the analysis is graded, not what it is fitted
towards beyond what M-S20 already set.

## 1. Question 1: the cadential six-four (M-S26)

**The passage ruled on**, M-S26 (d): *"The strict share grades the label as written. The acceptable share (M-S15 (b))
also credits, as a named widening of M-S15 (b), which otherwise credits only readings the annotation records, at such a
moment, the analysis's chord if it is either of L2-S29's two readings of that cadential
six-four: the tonic in second inversion, or the dominant in root position over the same bass. The duration of such
moments is published as a class, with its strict and acceptable shares."*

**Documentation or algorithm.** It changes no ratified wording of the analysis. Through M-S20 it decides what the fitted
weights are pushed towards at these chords, so it bears on the algorithm as the specification defines it.

**The facts.**
- The DCML standard writes the cadential six-four *"as V(64) to distinguish it from a passing I64"*, a dominant with the
  sixth and fourth as suspensions [checked: `dcml-standards-7b85a06-reference.html`]. The *When in Rome* guide writes it
  `I64` or `Cad64`, *"the resolution to V is required"* [checked: `when-in-rome-1c61fe4-syntax.md` line 119]. Read under
  each standard, the same passage has a different root, degree and inversion; the bass note is the same.
- Our analysis admits both readings and carries them as rivals; no theory is principal; the charter's DP-N is open
  (L2-S29 and its ruling of 2026-10-05) [checked].
- No published source was found that credits an alternative root (MD3-Q1-C30, relayed).

### A — strict as written; the acceptable share credits either of our two readings (as derived)
- *Towards the ultimate objective (#4):* the fit is not pushed towards whichever six-four theory the fit pieces' corpus
  happens to be written in; the analysis's choice between the two readings stays a matter of the music's evidence, as
  L2-S29 intends. The strict share still shows the as-written comparison.
- *Towards the guiding principles:* keeps DP-N open as ruled; #12 (both shares, and the class, published). It widens
  chapter 2's M-S15 (b), which otherwise credits only readings the human analysis records, for this one named case;
  ratifying A ratifies that widening. Crediting
  either reading credits no chord the human did not identify, so it is not the crediting convention 10 forbids, which is
  about tonicization against modulation [reading].
- *Meta level:* acts on the analysis's measurement and, through M-S20, on its fit.
- *Cost:* one rule to find cadential six-fours in RomanText (`Cad64`, or `I64` followed by a dominant over the same
  bass); its misses are counted when first run.

### B — graded as written only, in both shares
- *Towards the ultimate objective (#4):* the fit learns each corpus's convention; on a corpus written in one theory the
  analysis is pushed towards that theory. Mixed fit pieces push both ways.
- *Towards the guiding principles:* the simplest reading of M-S15 (only recorded readings are credited); DP-N is then
  decided in practice by the fit pieces' notation, not ruled.
- *Meta level:* acts on the analysis's measurement and its fit.
- *Cost:* none in the measurement.

### C — every cadential six-four converted to one theory before grading
- *Towards the ultimate objective (#4):* consistent across corpora; but the converted label is ours, not the human's.
- *Towards the guiding principles:* the measurement would decide DP-N, which the charter keeps open; a converted label is
  not the published annotation (M-S1).
- *Meta level:* acts on the analysis's measurement; decides an open charter question indirectly.
- *Cost:* a ruling on which theory, outside this phase.

### Recommendation: A

## 2. Question 2: augmented sixths and the root (M-S25 (c))

**The passage ruled on**, M-S25 (c): on the root share, a moment the human labels as an augmented sixth is left out of
the graded duration, its duration published as a class; its quality, its bass note and its whole label are graded as
M-S24 defines them for an augmented sixth (the degree and inversion replaced by the interval from the tonic to the bass
note).

**Documentation or algorithm.** Documentation of the measurement only. It changes nothing the analysis publishes; the
root share is reported, not the fit objective (which is the whole label, where the root is not a condition).

**The facts.**
- The DCML standard gives each augmented sixth a root by an applied-chord reading (Italian and German `vii/V`, French
  `V/V`) [checked]; the *When in Rome* guide names none [checked: lines 104 to 105].
- Our analysis publishes no root for an augmented sixth, a named reason instead (L3-S5 (i), ratified).
- One published evaluation leaves augmented sixths out of its root accuracies, *"as augmented 6th chords technically do
  not contain a root note"* [checked: Masada and Bunescu 2019, p. 9].

### A — left out of the root share, published as a class (as derived)
- *Towards the ultimate objective (#4):* the root share measures roots where both the standard and the chord's theory
  name one; augmented sixths are still graded on quality, inversion and the whole label.
- *Towards the guiding principles:* M-S16 (d)'s treatment of a value the comparison cannot map; #12 by the class.
- *Meta level:* acts on the analysis's measurement.
- *Cost:* none.

### B — counted as root disagreements, published as a class
- *Towards the ultimate objective (#4):* the root share falls by the augmented sixths' duration whatever the analysis
  does; the class shows how much.
- *Towards the guiding principles:* the treatment M-S16 (a) gives a sounding passage the human marks as having no
  harmony.
- *Meta level:* acts on the analysis's measurement.
- *Cost:* none.

### Recommendation: A

## 3. Question 3: ratify chapter 3

**What is ratified:** statements M-S23 to M-S30, with the results of questions 1 and 2; the new open question OQ-M5;
the ten new terms; the eight findings of §C3.4 and audit questions A9 to A11, for the audit; and the check record of
§C3.6. It answers, for grading, OQ-L2-7 and L2's finding 13 entry (M-S30) and the ruling beside L2-S29 (M-S26).

**Readings inside the statements that are yours to correct, and are ratified with them unless you say otherwise:**
- M-S24 (a) 3: the degree is measured from the innermost key the chord is read in, so that it does not restate the
  root.
- M-S27 (c): your convention 3 is read as our analysis's local key graded against each of the human's two keys, since
  our analysis publishes no global key of its own.
- M-S27 (d): the constant-key reference uses the human's own most-used local key, not an algorithm's estimate.
- M-S28 (d): the three tolerances (exact, one beat, one bar) are this file's choice; no published value exists for this
  task.
- M-S28 (f): where a corpus's pinned reading of `||` is a pivot, the strict share grades against the new key, so that
  both standards place a change alike; the prevailing key, which RomanText writes first, is the alternative. The pivot
  is added to chapter 2's contested moments (M-S15 (a)), a named widening.
- M-S24 (a): for an augmented sixth, the degree and inversion are replaced by the interval from the tonic to its bass
  note; `Cad64` is read as `I64` (M-S26 (a)), the guide naming no root for it.
- M-S30 (a): the merging of equal-valued edges applies to both sides and refines chapter 2's M-S13.
- M-S29 (b): crediting either reading where the human analysis itself records both is not the amendment convention 10
  forbids.
- M-S30 (a): a human label that changes where only a suspension resolves is not a chord boundary on a share where
  nothing graded changes.

### A — ratify chapter 3 as corrected, with questions 1 and 2 as ruled
- *Towards the ultimate objective (#4):* chapter 4 (the ceiling) can be designed on fixed rules for the axes it bounds.
- *Towards the guiding principles:* #18 (each chapter ratified before the next rests on it), as your ruling of 09:53
  set.
- *Meta level:* acts on the analysis's measurement.
- *Cost:* none beyond the landing run.

### B — ratify with named statements held back
- *Towards the ultimate objective (#4):* chapter 4 can be designed only where it does not rest on a held statement
  [reading: M-S27 and M-S28 are the ones the ceiling rests on most].
- *Towards the guiding principles:* as A, for what is ratified.
- *Meta level:* acts on the analysis's measurement.
- *Cost:* a further sitting for the held statements.

### C — do not ratify; chapter 3 goes back for re-derivation
- *Towards the ultimate objective (#4):* delays chapters 4 to 6.
- *Towards the guiding principles:* right only if a statement is wrong in substance.
- *Meta level:* acts on the analysis's measurement.
- *Cost:* a deriving sitting.

### Recommendation: A

## 4. What this surface does NOT do

It changes no algorithm text, no running measurement tool, gate or committed reference, and no ruled convention. It
writes no dispatch and allocates no decisions-register identity. The landing of chapter 3, this surface and the
progress file is the standing landing run's, by Claude Code, after the ruling.

*Provenance: Cowork, 2026-12-09 (Stockholm), from the objects named at each label, read through the file tools on staged
copies. No device-shell call was made.*
