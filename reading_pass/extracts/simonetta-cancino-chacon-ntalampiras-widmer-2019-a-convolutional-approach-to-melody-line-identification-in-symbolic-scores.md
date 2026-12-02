# EXTRACT — Simonetta, Cancino-Chacón, Ntalampiras & Widmer, "A Convolutional Approach to Melody Line Identification in Symbolic Scores" — the voice-leading axis's slice, row 21, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ AT THE OBJECT (2026-12-02), IN THE LEAN FORM.** For the voice-leading axis's
> reading slice (`cowork_axis_slice_derivation_2026_12_01.md`, row 21), in the order recorded in
> `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6, as narrowed by the user's ruling "c" of 2026-12-02.
> Row 21 is the third of group 6 (texture), carried only by the doubt default as a topic; the reading first records
> whether the method is the axis's at all.
>
> **The grade.** `docs/research_papers/1906.10547v1.pdf`, 8 PDF pages (`pdfinfo`), arXiv 1906.10547v1, 24 June 2019;
> the copyright line names ISMIR 2019, Delft (p. 1). **Read at the text layer:** pp. 1–6 whole (abstract to the
> conclusion), Algorithm 1 included. **Viewed:** p. 5 rendered, for Figures 5 and 6, whose violin plots carry the only
> results. **Not read:** the references (pp. 7–8). **Not viewed:** Figures 1–4, 7, 8 (their captions only).

## Identity

Federico Simonetta, Carlos Cancino-Chacón, Stavros Ntalampiras, Gerhard Widmer; University of Milano, OFAI Vienna,
JKU Linz (p. 1). A companion website is named for kernels, saliency maps and per-piece plots (pp. 1, 5).

## Claims, labeled

**Task and definition** [FACT, pp. 1–2]: identify "the most salient melody line" in a symbolic score; of Cambouropoulos'
three senses of voice the authors take the perceptual-stream one and define the melody as the most salient voice. The
stated focus is melody-plus-accompaniment textures of the common-practice period, not equal-voice polyphony.

**Method** [FACT, pp. 2–4]: a fully convolutional network on piano-roll windows (8 pixels per beat, 64-pixel windows)
outputs a per-pixel melody probability; a note's probability is the median of its pixels; a per-piece threshold comes
from two-cluster single-linkage clustering of note probabilities. A strictly monophonic line ("cnn mono") is then the
shortest path through a directed acyclic graph whose edges join each note to the earliest notes starting at or after
its end, weighted by negative probability, solved by Bellman-Ford (Algorithm 1, p. 4). Training: mean squared error,
melody transposed copies as augmentation. Architecture chosen by hyper-parameter search: 2 layers, 21 kernels of
32 × 16 (p. 4).

**Data** [FACT, p. 4]: "Mozart", 38 sonata movements with the melody annotated by one professional pianist; "Pop", 83
songs with the vocal part as melody (not distributable); "Web", 169 crawled MIDI files of art music with a solo
instrument, test only, the solo part as melody.

## Measured results, as the paper states them

- **Protocol** [FACT, p. 4]: F-measure; 10-fold cross-validation on Mozart and on Pop; models trained on each tested
  on Web. Baselines: skyline (highest note), and VoSA with the best-scoring voice chosen as melody (a best case).
- **No result value is given in the text**; results are violin plots only. Read from Figures 5 and 6 [read from the rendered
  plots, approximate]: on Mozart the CNN variants and skyline lie mostly above 0.8 F-measure and VoSA near 0.45; on
  Pop every model's F-measure median is at or below about 0.35; on Web the two monophonic CNN models have medians
  near 0.7–0.75, spread across nearly the whole 0–1 range, against about 0.3–0.4 for the others, skyline and VoSA included.
- **Significance** [FACT, p. 5, captions]: Wilcoxon tests; cnn mono differs significantly from VoSA and from cnn, and
  from skyline on Mozart but not on Pop; on Web the monophonic models differ from skyline and VoSA.
- **Stated failures** [FACT, pp. 5–6]: melody in middle voices (Liszt), entries and exits of a solo part when the
  accompaniment plays similar notes (Schubert); no long-range context, windows computed in any order.
- **Not measured** [FACT, by absence]: no annotator agreement (one pianist on Mozart; Pop and Web take a part as truth);
  no per-note error analysis in the text.

## Coupling facts (mandatory)

- **Assumes upstream** [FACT, p. 2]: a score flattened to one piano roll; no voices, no instrument tracks.
- **Hands downstream** [FACT, pp. 3–4]: per-note melody probabilities and one monophonic melody line through the piece.

## Whether the method belongs to the axis — and what its specification could adopt or must argue against

[reading, open to the user]

- **Not texture in the axis's sense, and not one of its four objects directly.** It answers which notes carry the
  melody — a question upstream of the accepted melodic phrase, which reads a melody, and close to the stream-separation
  group, whose voice-separation papers §3 records as L0's by the charter's placement. Whether melody identification is
  placed there too was not checked at the charter.
- **What could be adopted:** the monophonic-path step (earliest-successor graph, shortest path on per-note scores) is a
  method-independent way to turn any per-note melody evidence into one line.
- **What must be argued against before use:** results close to skyline on the one annotated set; weak on pop and on mixed
  textures; truth from one annotator or from a designated part; the Web results possibly not held-out (below).

## ★ Findings, routed and not applied

- **The window overlap is stated inconsistently** [checked at p. 2]: "50% (i.e., 2 beats)" on a window of 8 beats;
  half of 8 beats is 4. Recorded; nothing above rests on it.
- **Fit and test may share pieces** [checked at p. 4; the consequence is a reading]: the architecture was selected on
  "the test set" of 100 pieces drawn "from across the three datasets", which include Web, the generalisation test set;
  whether those pieces were excluded from the later tests is not stated. Under principle #20 the Web results would then
  not be held-out.
- **Routed to the accepted melodic phrase and to stream separation:** the monophonic-path step. Not applied.
- **No falsifier, so no STOP.**

## Centrality

**NOT CENTRAL** [reading, open to the user]. A learned melody-versus-accompaniment detector, ahead of skyline on the
crawled solo-plus-accompaniment set, slightly ahead of it on the one human-annotated set (significant by the
authors' test, small by the plot), and weak on pop.
**The doubt, stated:** if the axis must choose which line carries the melodic phrase in an accompanied texture, this
is a measured baseline for that choice, and its path step is reusable.
No second extraction is owed while NOT CENTRAL.

## What this extract does NOT do

It derives no specification statement, amends no document, opens no code, corpus or golden, writes no open-items row,
allocates no decisions-register identity, and does not follow the paper's references or its companion website. Nothing
was taken from the compilation's first-pass assessment of this paper, which was not opened.
