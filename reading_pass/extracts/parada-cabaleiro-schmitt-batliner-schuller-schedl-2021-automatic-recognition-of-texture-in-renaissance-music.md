# EXTRACT — Parada-Cabaleiro, Schmitt, Batliner, Schuller & Schedl, "Automatic Recognition of Texture in Renaissance Music" — the voice-leading axis's slice, row 20, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ AT THE OBJECT (2026-12-02), IN THE LEAN FORM.** For the voice-leading axis's
> reading slice (`cowork_axis_slice_derivation_2026_12_01.md`, row 20), in the order recorded in
> `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6, as narrowed by the user's ruling "c" of 2026-12-02.
> Row 20 is the second of group 6 (texture), carried only by the doubt default as a topic; the reading first records
> whether the method is the axis's at all.
>
> **The grade.** `docs/research_papers/104343.pdf`, 9 PDF pages (`pdfinfo`): a repository cover page (p. 1) and the
> paper, ISMIR 2021, pp. 509–516 (folios). **Read at the text layer:** PDF pp. 2–7 whole (abstract to the conclusion),
> Tables 1–6, Table 5 also in layout order. **Not read:** the references (pp. 7–9). **Not viewed:** Figures 1 and 2
> (their text layer only).

## Identity

Emilia Parada-Cabaleiro, Maximilian Schmitt, Anton Batliner, Björn Schuller, Markus Schedl; JKU Linz, LIT Linz,
University of Augsburg, Imperial College London (PDF p. 2). Code stated as released (p. 2, footnote 2).

## Claims, labeled

**Task** [FACT, PDF pp. 2–3]: classify annotated sections ("madrigalisms") of 16th-century Italian madrigals into three
textures — antiphonal (ANT, a pattern alternated between two parts), contrapuntal (CON, a pattern staggered across the
parts), homorhythmic (HOM, the pattern simultaneous in the parts). A fourth annotated class, COMB (combined), was
discarded "due to its ambiguity" (p. 3).

**Data** [FACT, PDF p. 3]: the SEILS dataset, 30 five-part madrigals of the *Il Lauro Secco* anthology, in **kern, parts
given (Canto, Alto, Quinto, Tenor, Basso). Who annotated the sections, and how, is referred to the dataset papers and
not stated here.

**Features** [FACT, PDF pp. 3–4]: six note-level descriptors extracted with music21 — beat, offset in the bar, duration,
pitch, melodic interval in semitones, syllabic/melismatic — plus five deltas; per part, re-sampled to a semiquaver grid
and stacked (time × part × descriptor); and 195 statistical functionals over all parts flattened.

**Feature evaluation** [FACT, PDF pp. 4–5, Tables 3–4]: Welch-ANOVA on principal components per feature group; the
effect sizes are small (ε² = .02, .01, .03 for time, frequency, time-frequency); HOM differs from the other two,
ANT and CON barely differ (g ≤ 0.04). The syllabic-note count separates the classes most (η² = .18).

**Classifiers and protocol** [FACT, PDF pp. 6–7]: SVM and MLP on functionals; CNN and BLSTM on the stacked descriptors;
a fusion of CNN and functionals. Composer-independent 3-fold partitioning, repeated over 4 splits with 6 permutations
(24 experiments per set-up); minority classes up-sampled in training; unweighted average recall (UAR).

## Measured results, as the paper states them

- **Class counts** [checked arithmetic, Table 5]: every split sums to 64 ANT, 201 CON, 148 HOM, 413 sections; consistent
  with the ANOVA's 410 residual degrees of freedom (Table 3).
- **Table 6** [FACT, PDF p. 7]: three classes, best UAR CNN 51.0 ± 4.6 % (all features) / 50.8 ± 4.4 % (selected),
  fusion 48.5 ± 3.9 %; two classes (ANT excluded), best CNN 75.9 ± 4.4 % (selected), fusion 74.2 ± 5.0 %. ANT recall
  8.2–24.0 % across models.
- **Not measured** [FACT, by absence in the pages read]: no annotator agreement; no localisation — sections are given,
  not found; no texture per beat or per voice; no comparison with a rule-based method.

## Coupling facts (mandatory)

- **Assumes upstream** [FACT, PDF pp. 3–4]: notes already separated into the five vocal parts, lyrics underlaid, and the
  section boundaries.
- **Hands downstream** [FACT]: one texture label per given section.

## Whether the method belongs to the axis — and what its specification could adopt or must argue against

[reading, open to the user]

- **Not the axis's method.** It assumes the voices this axis would produce, and labels a whole section's texture; none
  of the axis's four objects is computed. Unlike row 19, it finds no parallel or doubled motion that part-writing or
  chord voicing could read.
- **What could be adopted:** nothing as a method. As a fact: the measured near-indistinguishability of antiphonal and
  contrapuntal sections from these low-level descriptors is a caution for any texture feature the axis might publish.
- **What must be argued against before use:** small effect sizes; three-class accuracy near 50 %; given sections; one
  genre; an unreported annotation procedure.

## ★ Findings, routed and not applied

- **"Chance level" is not defined** [checked at PDF p. 7]: the text calls ANT recall "at chance level" while the values
  are 8.2–24.0 %, below a uniform three-way 33.3 %; which chance is meant is not stated. Recorded; nothing above rests
  on it.
- **No falsifier, so no STOP.**

## Centrality

**NOT CENTRAL** [reading, open to the user]. A section-level texture classifier for Renaissance madrigals that takes
voices and boundaries as given.
**The doubt, stated:** of the texture papers read so far (rows 19 and 20), it alone measures learned texture classes
against an annotation by composer-independent folds; if the axis later publishes a texture label, this is a baseline to compare
with, not a method to adopt.
No second extraction is owed while NOT CENTRAL.

## What this extract does NOT do

It derives no specification statement, amends no document, opens no code, corpus or golden, writes no open-items row,
allocates no decisions-register identity, and does not follow the paper's references. Nothing was taken from the
compilation's first-pass assessment of this paper, which was not opened.
