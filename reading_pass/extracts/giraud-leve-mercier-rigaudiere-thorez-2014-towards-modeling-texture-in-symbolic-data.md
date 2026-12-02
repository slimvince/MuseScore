# EXTRACT — Giraud, Levé, Mercier, Rigaudière & Thorez, "Towards Modeling Texture in Symbolic Data" — the voice-leading axis's slice, row 19, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ AT THE OBJECT (2026-12-02), IN THE LEAN FORM.** For the voice-leading axis's
> reading slice (`cowork_axis_slice_derivation_2026_12_01.md`, row 19), in the order recorded in
> `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6, as narrowed by the user's ruling "c" of 2026-12-02.
> Row 19 is the first of group 6 (texture), carried only by the doubt default as a topic; the reading first records
> whether the method is the axis's at all.
>
> **The grade.** `docs/research_papers/000143.pdf`, 6 PDF pages (`pdfinfo`), ISMIR 2014, pp. 59–64 (page headers and
> folios). **Read at the text layer:** pp. 1–2, 4–6 whole (the references only where they fell between the conclusion's
> columns), Tables 1 and 2 in text order; p. 3 (the ground-truth example and §2.2's corpus description) only where its
> text layer was legible past the notation glyphs. **Not viewed:** Figures 1–3.

## Identity

Mathieu Giraud, Florence Levé, Florent Mercier, Marc Rigaudière, Donatien Thorez; LIFL / CNRS / Université Lille 1,
MIS / UPJV Amiens, Université de Lorraine (p. 1).

## Claims, labeled

**Model** [FACT, p. 2]: texture as sets of *layers* (streams): each layer is melodic (mel) or accompaniment (acc), and
a layer of several voices is described by a relation — homorhythmy (h), parallel motion (p), octave doubling (o),
unison (u); the relations *"do not need to be exact"* (p. 2). Textures are then mel/acc, mel/mel, mel, acc and longer
combinations. The authors list the model's limits: the melody/accompaniment distinction is questionable, scales and
interleaved "complex textures" are not modelled (p. 2).

**Ground truth** [FACT, pp. 3–4]: the first movements of ten string quartets (Haydn Op. 33 nos. 1–6; Mozart K. 80,
K. 155, K. 157; Schubert Op. 125 no. 1), 1,488 measures, segmented by the authors into 691 segments aligned to bar
lines; Table 1 gives 512 mel/acc segments and 295 h, 272 p, 63 o and 5 u labels (p. 4).

**Algorithm** [FACT, pp. 4–5]: on notes *not* separated into voices, a *synchronized layer* is two or more note chains
whose notes start and end together, each chain contiguous; the relation can be restricted to a constant interval (a
parallel motion, the interval diatonic or in semitones), octaves or unison. A one-dimensional interval-chaining dynamic
programme outputs only the start and end positions of the maximal such layers, in O(n²) time; it does not output which
voices move (p. 5).

## Measured results, as the paper states them

- **Test** [FACT, p. 5]: the ten quartets given as one note set each; the constant-interval relation searched; 434
  layers found, covering 797 measures (53.6 %).
- **Table 2** [FACT, p. 6]: a computed layer is a true positive if it overlaps any p/o/u truth layer: 356 of 434
  (82.0 %), 78 false; truth layers overlapped 194 of 340 (57.1 %); with borders within two quarters, 111 of 340. Worst
  piece Op. 33 no. 4: 17 true, 30 false, attributed to repeated notes in homorhythm (p. 5). Column sums of Table 2
  re-derived [checked arithmetic].
- **Stated cause of misses** [FACT, p. 5]: consecutive parallel moves are merged, for example a melody in imitation
  passed between voices becomes one layer.
- **Not measured** [FACT, by absence]: no annotator agreement (one analysis); no comparison with another method; no
  accuracy for the melody/accompaniment roles, which no algorithm here assigns.

## Coupling facts (mandatory)

- **Assumes upstream** [FACT, p. 5]: notes with onset, duration and pitch, no voice separation.
- **Hands downstream** [FACT]: spans where two or more note chains move together at a constant interval (or octave,
  unison), without voice identities.

## Whether the method belongs to the axis — and what its specification could adopt or must argue against

[reading, open to the user]

- **Texture as a whole is not one of the axis's four objects**, and the melody/accompaniment roles are modelled but not
  computed. **The detector does touch two of them:** a parallel motion at a constant interval and an octave doubling
  are facts that part-writing (parallels, doublings) and chord voicing (doubled members) read; this detector finds
  them without voice separation. So the method is the axis's in part, as a fact-finder, not as an analysis.
- **What could be adopted:** the synchronized-layer definition (contiguous chains, common onsets and ends, a relation
  on pitch) and its quadratic chaining, as a candidate way to publish "these notes move in parallel" before or without
  voices.
- **What must be argued against before use:** spans only, no voice identities; the overlap criterion is lenient
  (exact-border matches are 111 of 340); repeated notes produce spurious parallels; ground truth is one annotation.

## ★ Findings, routed and not applied

- **The text and Table 2 disagree** [checked at pp. 5–6; the arithmetic is a check]: the text gives *"354 layers with
  p/o/u relations"* in the truth, while Table 1's p, o and u labels (272 + 63 + 5) and Table 2's denominators both give
  340; the text's sensitivity *"58.0%"* against Table 2's 194/340 = 57.1 %; and the text's border-exact count 117
  against Table 2's column sum of 111. Recorded; the extract uses the table values; nothing above rests on which is
  right.
- **Routed to part-writing and chord voicing:** the synchronized-layer detector as a fact-finder for parallels and
  doublings. Not applied.
- **No falsifier, so no STOP.**

## Centrality

**NOT CENTRAL** [reading, open to the user]. A texture model with one detector for parallel and doubled motion, judged
by lenient overlap against the authors' single analysis.
**The doubt, stated:** it finds parallel motion without voices and measures it against an annotation, which no
extract this sitting wrote does, and the slice's other extracts were not re-searched for it; if the axis decides to publish parallels before voice assignment, this is the starting method.
No second extraction is owed while NOT CENTRAL.

## What this extract does NOT do

It derives no specification statement, amends no document, opens no code, corpus or golden, writes no open-items row,
allocates no decisions-register identity, and does not follow the paper's references. Nothing was taken from the
compilation's first-pass assessment of this paper, which was not opened.
