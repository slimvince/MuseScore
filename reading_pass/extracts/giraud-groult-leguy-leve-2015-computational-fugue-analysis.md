# EXTRACT — Giraud, Groult, Leguy & Levé, "Computational Fugue Analysis" — the voice-leading axis's slice, row 55, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ AT THE OBJECT (2026-12-02), IN THE LEAN FORM.** For the voice-leading axis's
> reading slice (`cowork_axis_slice_derivation_2026_12_01.md`, row 55), in the order recorded in
> `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6, as narrowed by the user's ruling "c" of 2026-12-02.
> Row 55 is in group 3 (the stock outer-voice patterns), admitted on the doubt default; the derivation left open
> whether finding a recurring melodic pattern inside separated voices is the axis's (the melodic phrase) or the spine's
> thematic parallelism (L3). This reading first records that.
>
> **The grade.** `docs/research_papers/2015-cmj-fugues.pdf`, the HAL copy, 21 PDF pages (`pdfinfo`); the article is
> *Computer Music Journal* 39(2), pp. 77–96 (p. 2). **Read at the text layer:** PDF pp. 1–4 (abstract, introduction,
> elements of fugues), 7–12 (ground truth, representation, the matching algorithm, subject and countersubject
> identification, scale degrees, harmonic sequences, the opening of cadences and pedals), 15–16 (evaluation, Table 1 in
> layout order), 17's opening (Table 2's header), 19 (conclusion). **Not read:** pp. 5–6 (related work's remainder,
> the corpus description), 12–14's cadence, pedal and Markov-model segmentation sections, Table 2's per-fugue rows,
> pp. 18 and 20–21; no figure viewed.

## Identity

Mathieu Giraud, Emmanuel Leguy (CRIStAL, Lille), Richard Groult, Florence Levé (MIS, Amiens) (p. 2).

## Claims, labeled

**Task and input** [FACT, p. 2]: analysis of a fugue *"starting from a score in which all the voices are separated"*:
subjects (S), countersubjects (CS1, CS2), inverted and augmented subjects, partial harmonic sequences in episodes,
subject scale degrees, cadences, pedals, and a segmentation into exposition and episodic parts. The authors aim at
high precision rather than high recall (p. 2).

**Representation and matching** [FACT, pp. 8–9]: each voice is a sequence of (pitch, onset, duration) triplets,
compared by pitch intervals. An adapted Mongeau–Sankoff dynamic programme scores a pattern against a voice: +1 per
matched interval with equal duration, 0 for a matched interval with a different duration, −∞ otherwise; the last note's
duration is ignored and the first note's is not checked, because those are the notes most often altered (equations
1–3, p. 9). The interval similarity is diatonic when pitch names are available (p. 9). Only substitutions are allowed;
the authors say that relaxing the constraints makes almost any part match some base pattern (p. 9).

**Subject end** [FACT, pp. 10–11]: candidates in the first voice ending between 8 notes before and 6 notes after the
second voice's entry are each matched against all voices; the candidate with the highest summed score over its
occurrences above a length-dependent threshold is chosen. In the corpus the true end lies between −8 and +6 notes of the
second entry except one Shostakovich fugue (−18). Metric position and tonic-chord membership of the last note are named
as possible extra scores, not used (p. 11).

**Countersubject and harmonic sequence** [FACT, pp. 11–12]: CS1 is sought starting after the subject and ending near the
end of the second subject entry; CS2 is harder and its presence is not always agreed by musicologists. A partial
harmonic sequence is reported *"when patterns in at least two different voices are repeated consecutively with the same
transposition"* (p. 12), testing periods of one and two beats and one and two measures.

## Measured results, as the paper states them

- **Test set** [FACT, pp. 2, 15]: 24 fugues of Bach's Well-Tempered Clavier book I (Humdrum kern) and 12 of
  Shostakovich's Op. 87 (MIDI); the authors' own ground truth, version 2015.01, more than 1,000 annotations, built from
  musicological sources and their own analysis, one reading per element with alternative subject definitions only
  (pp. 7–8).
- **Table 1, Bach** [FACT, p. 16, layout read]: S recall 91.4 %, precision 89.6 % (266 of 291, 31 false); CS1 50.5 /
  93.1; CS2 27.2 / 90.0; inverted subject 87.5 / 91.3; PAC 82.6 / 81.4; root-position IAC 66.7 / 27.1; pedal 75.0 /
  60.0. Correct subject length 18 of 24. Bach's S and CS1 precisions re-derived from TP and FP [checked arithmetic].
- **Table 1, Shostakovich** [FACT, p. 16]: S 66.9 / 89.1; CS1 42.4 / 97.7; CS2 37.3 / 100.0; correct subject length
  5 of 12.
- **Voice dependence, stated** [FACT, p. 16]: a missed Shostakovich subject is *"an entry split between several voices
  (in this encoding)"*; in Bach No. 2 a CS1 with a change of voice is a case *"we did not include"*.
- **Not measured** [FACT, by absence]: no inter-annotator agreement; no held-out tuning of the thresholds; no
  comparison with another method. The overall verdict, "acceptable or good" for about half the fugues, is the authors'
  subjective grade (pp. 2, 19).

## Coupling facts (mandatory)

- **Assumes upstream** [FACT, pp. 2, 19]: voices separated; pitch names where diatonic matching is used. The authors
  name voice separation of plain MIDI as future work (p. 19).
- **Hands downstream** [FACT, p. 10]: occurrences of S, CS1, CS2 per voice with start and end, harmonic sequences,
  subject scale degrees, cadences, pedals, and a section segmentation.

## Whether the method belongs to the axis — and what its specification could adopt or must argue against

[reading, open to the user]

- **The core method is thematic recurrence, so the spine's L3 (thematic parallelism), not the axis.** It finds where a
  given theme recurs and, from the recurrences, where the theme ends; the subject's end is a melodic boundary in one
  voice, but it is found only because the fugue's form fixes where to look (the second voice's entry) and because the
  theme repeats. It is not a general phrase-boundary method for a line.
- **What could be adopted:** the alignment rule that ignores the first and last notes' durations, as a description of
  how recurring melodic units vary at their edges — a candidate detail for parallelism-based phrase boundaries (rows 1–3
  of the slice). The harmonic-sequence test needs patterns in at least two voices, which makes it a fact that uses
  voices; whether a sequence is the axis's or the spine's is not settled here.
- **What must be argued against before use:** separated voices are given; thresholds are set by hand on the test set;
  the ground truth is the authors' own.

## ★ Findings, routed and not applied

- **Routed to the spine (L3, thematic parallelism):** subject and countersubject detection, and the corpus as ground
  truth for thematic recurrence. Not applied.
- **Routed to the accepted melodic phrase:** the edge-lenient alignment as a candidate similarity for parallelism.
  Not applied.
- **No falsifier, so no STOP.**

## Centrality

**NOT CENTRAL** [reading, open to the user]. A form-specific detector of thematic recurrence on voice-separated fugues;
it gives no method for the axis's four objects.
**The doubt, stated:** its recorded failures are failures of voice continuity — a subject split across voices, a
countersubject changing voice — which is evidence, at small scale, that thematic recurrence downstream depends on the
axis's voice facts. That is a coupling fact for the axis to deliver, not a method for it.
No second extraction is owed while NOT CENTRAL.

## What this extract does NOT do

It derives no specification statement, amends no document, opens no code, corpus or golden, writes no open-items row,
allocates no decisions-register identity, and does not follow the paper's references. Nothing was taken from the
compilation's first-pass assessment of this paper, which was not opened.
