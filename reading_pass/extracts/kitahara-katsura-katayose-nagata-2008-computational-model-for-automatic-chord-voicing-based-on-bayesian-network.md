# EXTRACT — Kitahara, Katsura, Katayose & Nagata, "Computational Model for Automatic Chord Voicing based on Bayesian Network" — the voice-leading axis's slice, row 10, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ AT THE OBJECT (2026-12-02), IN THE LEAN FORM.** For the voice-leading axis's
> reading slice (`cowork_axis_slice_derivation_2026_12_01.md`, row 10, read at its row in this sitting), in the order
> recorded in `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6. **The lean form** as that section records
> the user's direction of 2026-12-01: the method, its inputs and outputs, its measured results with their test sets,
> quotations checked at the page, no bibliographic forensics unless a specification claim rests on them. Row 10 is in
> the order's group 4 (chord voicing and arrangement), the axis's own object, so the full lean reading applies.
>
> **The grade.** `docs/research_papers/2008_kitahara_ICMPC2008.pdf`, 4 PDF pages (`pdfinfo`), numbered 395–398 on the
> page. Page 1's header gives the publication: *Proceedings of the 10th International Conference on Music Perception and
> Cognition (ICMPC 10)*, Sapporo, 2008. **Read at the text layer:** pp. 395–398 whole, Tables 1 and 2 in text order.
> **Not viewed:** Figures 1–3 (the two network diagrams and a score example); the text describes the networks' nodes
> and arcs, and nothing below rests on the images.

## Identity

Tetsuro Kitahara, Makiko Katsura, Haruhiro Katayose, Noriko Nagata; CrestMuse Project (CREST, JST) and Kwansei Gakuin
University (p. 395).

## Claims, labeled

**Task** [FACT, p. 395]: given a lead sheet (melody and chord symbols), choose for each chord a left-hand voicing and a
bass note, for jazz played on an electronic organ (melody right hand, voicing left hand, bass on the pedals). The free
choices named are which inversion, whether extended notes are added, and whether notes are omitted (p. 395).

**The two aspects** [FACT, p. 396]: *simultaneity*, the fit of the voicing to the melody, which the authors say roughly
corresponds to extended and omitted notes; *sequentiality*, the smooth connection to the previous and the following
voicing, roughly corresponding to inversions. They cite Conklin 2002 (this slice's row 77) for the two terms.

**Left-hand voicing model** [FACT, pp. 396–397]: a Bayesian network of three layers — chord name (current and
following chord), chord voicing (previous, current, following), melody. Each voicing is split into three nodes, top,
middle and bottom (CM7 voiced C-E-G-B gives top "B", middle "EG", bottom "C"), because the top and bottom notes'
continuity is "particularly important" (p. 396). Top nodes of successive chords are linked, and so are middle and
bottom. The melody layer has twelve nodes, one per pitch class, each holding the relative length that pitch class
sounds in the melody, discretised to {0.0, 0.2, …, 1.0}; every current-voicing node is linked to every melody node
(p. 397).

**Bass model** [FACT, p. 397]: the same three-layer shape with bass nodes in place of voicing nodes. The two models are
kept separate "to reduce the computational cost"; integrating them is named future work (p. 396).

**Decoding** [FACT, p. 397]: chord by chord, left to right: set chord-name and melody nodes from the lead sheet,
compute the conditional probabilities of the other nodes, choose the current voicing from them, fix it as the next
step's previous voicing. Pitch ranges are fixed (voicing C3–A#4, bass C2–G3). The probabilities are learned from
"performance examples" — the training data are 30 jazz pieces arranged for electronic organ (p. 397). How the
conditional probability tables are estimated, and how the following chord's voicing enters a greedy left-to-right
choice, are not stated.

## Measured results, as the paper states them

- **Test set** [FACT, p. 397]: five jazz standards (*As Time Goes By*, *I Left My Heart In San Francisco*, *My One And
  Only Love*, *Misty*, *Satin Doll*), 304 chords, 299 chord changes. No overlap check with the 30 training pieces is
  reported.
- **Simultaneity, Table 1** [FACT, p. 397]: three jazz experts rated each chord beautiful / good / acceptable /
  unacceptable: 82 / 719 / 63 / 48 (9.0 / 78.8 / 6.9 / 5.3 %); "94.7% of chords" at least acceptable. The counts sum to
  912 = 304 × 3 [checked arithmetic].
- **Sequentiality, Table 2** [FACT, p. 398]: two experts rated each chord change good / acceptable / unacceptable:
  180 / 407 / 111 (25.8 / 58.3 / 15.9 %); 84.1 % at least acceptable. The authors attribute the unacceptable share to
  the uniform pitch-range restriction (p. 398).
- **Not measured** [FACT, by absence]: no comparison with another method or with the arrangers' own voicings, no
  agreement between the raters, no likelihood or accuracy against held-out voicings.

## Coupling facts (mandatory)

- **Assumes upstream** [FACT, p. 395]: the chord symbol of every chord (the spine's chord, given, not inferred), the
  chord's span, and the melody separated as the right-hand part. No key is used.
- **Hands downstream** [FACT, p. 397]: one concrete voicing (top, middle, bottom notes) and one bass note per chord.
- **Stated limits** [FACT, pp. 395–398]: generation only; no passing chords or passing bass notes; separate voicing and
  bass models; fixed pitch ranges.

## Whether the method belongs to the axis — and what its specification could adopt or must argue against

[reading, open to the user]

- **It is about the axis's object** (chord voicing), but in the generative direction: it chooses a voicing for a given
  chord. The axis analyses voicings that are already in the score. The network does define a probability of a voicing
  given its chord, its melody and its neighbouring voicings, and such a score could in principle rate an observed
  voicing; the paper never uses it that way and gives no measure of how well it would.
- **What could be adopted:** the factorisation of a voicing into outer voices and inner remainder, with the outer
  voices' continuity modelled separately — a candidate shape for describing a voicing on the axis. **What must be argued
  against before use:** the chord symbol is taken as given (on the axis it comes from the spine, so the coupling would
  run spine to axis only); the evaluation is expert rating with no ground truth, so the model is not established
  (principle #19); jazz organ is outside the gate repertoire.

## ★ Findings, routed and not applied

- **Table 2's counts do not match the stated design** [checked at the page; the arithmetic is a check]: 180 + 407 + 111
  = 698, while 299 chord changes rated by two subjects give 598; the printed percentages are computed on 698
  (180/698 = 25.8 %). Table 1's total does match its design (912 = 304 × 3). Recorded; it changes nothing above.
- **Routed to the chord-voicing object:** the outer-voice / inner-remainder split as a description of a voicing.
  Not applied.
- **No falsifier, so no STOP.**

## Centrality

**NOT CENTRAL** [reading, open to the user]. A generator of voicings from chord symbols, judged by expert ratings with
no ground truth and no comparison; it does not analyse voicings in a score.
**The doubt, stated:** it is the first row of group 4 read, and its outer-voice split is a usable description of a
voicing; if the axis comes to need a probabilistic model of how voicings connect, this paper is a source for the shape
of one, not for an established model.
No second extraction is owed while NOT CENTRAL.

## What this extract does NOT do

It derives no specification statement, amends no document, opens no code, corpus or golden, writes no open-items row,
allocates no decisions-register identity, and does not follow the paper's references. Nothing was taken from the
compilation's first-pass assessment of this paper, which was not opened.
