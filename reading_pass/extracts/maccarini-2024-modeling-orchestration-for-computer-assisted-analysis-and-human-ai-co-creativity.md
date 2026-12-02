# EXTRACT — Maccarini, "Modeling Orchestration for Computer Assisted Analysis and Human-AI Co-creativity" — the voice-leading axis's slice, row 13, first pass, AT THE OBJECT, PARTIAL

> **STATUS: FIRST-PASS EXTRACT, READ AT THE OBJECT (2026-12-02), IN THE LEAN FORM, PARTIAL.** For the voice-leading
> axis's reading slice (`cowork_axis_slice_derivation_2026_12_01.md`, row 13, read at its row in this sitting), in the
> order recorded in `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6, in the lean form that section
> records (the method, its inputs and outputs, its measured results with their test sets, quotations checked at the
> page, no bibliographic forensics unless a specification claim rests on them). Row 13 is in the order's group 4 (chord
> voicing and arrangement); the derivation admitted it by the doubt default, asking whether the thesis's blend detection
> or its layer models are a method for the arrangement side of the axis. **Its lean parts only**, chosen from its
> contents and that question.
>
> **The grade.** `docs/research_papers/2024ULILB047.pdf`, 209 PDF pages (`pdfinfo`); doctoral thesis, Université de
> Lille, *Informatique et Applications* (p. 1). Printed page numbers run 14 behind the PDF's (printed 33 = PDF 47).
> **Read at the text layer:** the contents (PDF 5–8); the abstract (PDF 9); chapter 3's opening and §§3.1–3.1.2 to
> Definition 3.3 (PDF 47–51); §3.1.3 to the start of the Melody role (PDF 55–56); chapter 6's §6.1, §6.2's first
> paragraph, §§6.3–6.4.1's opening (PDF 108–109, 111–112); §6.4.4's test-set paragraph and §6.5 with Tables 6.2–6.3 in
> layout order (PDF 123–130). **Not read:** everything else — chapters 1–2, §§3.1.2 (from Definition 3.4) to 3.1.5,
> 3.2–3.3, chapters 4–5, §§6.4.2–6.4.3 (the features and models), Table 6.4 and 6.5's later pages, chapters 7–9, the
> appendices. **Not viewed:** all figures.

## Identity

Francesco Maccarini, doctoral thesis, Université de Lille, 2024 (p. 1; the year is the derivation's row).

## Claims, labeled

**Aim** [FACT, PDF 9]: to formalise orchestration — "the art of composing for an ensemble of instruments" — through
three abstract models (a layer taxonomy, the layer score, the orchestration plan), a multi-modal annotated corpus, and
a framework for computer-assisted orchestration. The central concept is orchestral texture: the roles, functions and
combinations of the instrumental parts.

**The layer taxonomy** [FACT, PDF 48–49, 55–56]: at every measure the ensemble of instrumental parts is grouped into
layers by perceptual grouping and by playing "the same part"; an instrument is in at most one layer at a time (divisi
excepted), so a valid collection of layers is a set of pairwise disjoint subsets of measures × instruments (Definition
3.7). Each layer is given zero, one or several roles from {melody, rhythm, harmony} (after Benward & Saker), with
sub-roles, and relations inside and between layers (doublings, for example "-u" for unison or octave doubling).

**The corpus behind it** [FACT, PDF 49, Table 3.1]: 24 first movements of Haydn, Mozart and Beethoven symphonies
(1779–1824), 8,528 bars, 7,941 annotated layers, average layer length 3.14 bars, 2.63 parts per layer. The columns sum
to the printed totals [checked arithmetic]. The annotations are the authors'; who annotated and with what agreement is
not in the pages read.

**Blend detection (chapter 6)** [FACT, PDF 108–112]: an orchestral blend is a group of instruments whose sounds fuse
into one timbre; the thesis treats a blend as having "the same formal description of a layer" (PDF 112). Detection is
framed as binary classification of every pair of instruments at every measure (blend or not); the measure is the unit,
matching the OrchARD annotations' granularity. Ground truth: a subset of the OrchARD expert annotations — 27 extracts,
1,255 measures, composers from Mozart to Vaughan Williams — matched to OrchPlayMusic MusicXML scores, 5 extracts
excluded for processing issues (PDF 111–112). Features come from the MusicXML scores, plus spectral descriptors of
instrument samples and instrument names (PDF 112; the features section was not read). The comparison is the
rule-based algorithm of Antoine et al., which filters by onset synchrony, then harmonicity, then parallel motion
(PDF 109).

## Measured results, as the paper states them

- **Protocol** [FACT, PDF 123]: leave-one-piece-out on the training-and-validation extracts; a held-out test set of
  three extracts (Borodin, *In the Steppes of Central Asia*, mm. 40–71; Schubert, Symphony 9/iv, mm. 543–564; Vaughan
  Williams, Symphony 8/ii, mm. 71–107), chosen "among the ones for which Antoine et al.'s model performed best and
  worst" — not at random.
- **Pairwise, Table 6.2** [FACT, PDF 129, layout order]: validation F1 0.471 for the best model (logistic regression
  on all features with spectral descriptors and instrument names) against 0.498 for Antoine et al.; on the test set
  0.307 against 0.271. Accuracy is uninformative: 94.0 % of pairs are non-blends, and 84.2 % are excluded as containing
  a silent instrument (PDF 127).
- **Groupwise, Table 6.3** [FACT, PDF 130]: validation F1 0.698 against 0.691; test 0.400 against 0.331. The author
  reads the two as comparable, and the drop on the test set, shared by both, as due to those extracts' difficulty
  rather than overfitting (PDF 128). The results are called "preliminary" (PDF 127).
- **No uncertainty is reported** on any figure in the pages read (principle #24).

## Coupling facts (mandatory)

- **Assumes upstream** [FACT, PDF 112]: a score with named instrumental parts and barlines; the measure as the time
  unit; for the spectral features, sample-based timbre descriptors per instrument. No key or voice separation is used in
  the pages read; the baseline's harmonicity filter tests notes against tonal chord templates (PDF 109), and whether the
  thesis's own features do is in the features section, not read.
- **Hands downstream** [FACT, PDF 112]: per measure, a collection of disjoint instrument groups (blends); the taxonomy
  hands per-measure layers with roles and relations.
- **Stated limits** [FACT, PDF 128]: incomplete spectral data for some instruments; two groups of pieces on which the
  two methods behave oppositely, uninvestigated.

## Whether the method belongs to the axis — and what its specification could adopt or must argue against

[reading, open to the user]

- **Partly the axis's, on its arrangement half.** The layer taxonomy describes how an ensemble's parts are grouped and
  what role each group plays at each measure — an account of arrangement, though at the level of instrument groups
  per measure, not of the pitches inside a chord. Blend detection is about timbre, which a symbolic-score analysis of
  voice leading does not otherwise model.
- **What could be adopted:** the formal shape of a layer (disjoint sets of measures × parts, with roles drawn from
  melody, rhythm, harmony) as one candidate description of arrangement; and the taxonomy's annotated corpus as
  possible ground truth, which the derivation already noted for row 12 and is for the measurement-design phase.
  **What must be argued against before use:** the corpus annotations' agreement is unknown in the pages read
  (principle #21); the blend classifier is a near-tie with a rule-based baseline on a test set chosen by that
  baseline's extremes, with no uncertainty; the repertoire is orchestral, and the gate repertoire is Bach's four-part
  chorales, where every part is one instrument and layering reduces to which voices double or move together.

## ★ Findings, routed and not applied

- **Routed to group 6 (texture):** the layer taxonomy is a texture model as much as an arrangement one; that group's
  rows 19–21 should be read against it. Not applied.
- **Routed to the measurement-design phase:** the taxonomy's corpus of 24 annotated symphony movements. Not applied.
- **No falsifier, so no STOP.**

## Centrality

**NOT CENTRAL** for the axis's chord voicing [reading, open to the user]. The thesis models arrangement at the level of
instrument groups and roles per measure, and its one measured method detects timbral blends, near-tied with a
rule-based baseline on a small, non-random test set.
**The doubt, stated:** its layer model is the most formal description of arrangement met in group 4 so far, and if
the axis's arrangement half or the texture topic adopts layers with roles, this thesis (with row 12's corpus) is where
that definition is worked out; the chapters on it not read here (§§3.1.3–3.3, chapter 5) would then be owed.
No second extraction is owed while NOT CENTRAL.

## What this extract does NOT do

It derives no specification statement, amends no document, opens no code, corpus or golden, writes no open-items row,
allocates no decisions-register identity, and does not follow the thesis's references. Nothing was taken from the
compilation's first-pass assessment of this thesis, which was not opened.
