# EXTRACT — Karystinaios, Foscarin & Widmer, "Musical Voice Separation as Link Prediction" — the voice-leading axis's slice, row 30, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ AT THE OBJECT (2026-12-02), IN THE LEAN FORM.** For the voice-leading axis's
> reading slice (`cowork_axis_slice_derivation_2026_12_01.md`, row 30, read at its row in this sitting), in the order
> recorded in `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6. **The lean form** as that section records
> the user's direction of 2026-12-01: the method, its inputs and outputs, its measured results with their test sets,
> quotations checked at the page, no bibliographic forensics unless a specification claim rests on them. Section form
> as row 32's extract. Row 30 is in the order's group 7 (stream separation, admitted by the doubt default), so this
> reading **first records whether the method belongs to the axis at all** (the derivation, *Two things the test's words
> settle*).
>
> **The grade.** `docs/research_papers/karystinaios_2023_musical_voice_separation_link_prediction.pdf`, 9 PDF pages
> (`pdfinfo`). Page 1 confirms arXiv 2304.14848v1, 28 April 2023; no venue is printed on the pages read (the derivation's
> row records IJCAI 2023 "by the record"; not established here). **Read at the text layer:** pp. 1–7 whole and p. 8 to
> the start of the references. Of §3.2–§3.4 (pp. 3–5) the equations were read only as far as the prose states what they
> do; the two-column text layer interleaves them. **Not read:** the references (pp. 8–9). No page images were needed.

## Identity

Emmanouil Karystinaios, Francesco Foscarin (equal contribution) and Gerhard Widmer, Johannes Kepler University Linz;
arXiv preprint. Code, data and models are announced at a GitHub repository (p. 1, footnote 1); not opened.

## Claims, labeled

**Task** [FACT, p. 1, p. 3]: separating a polyphonic piece into voices, defined as "monophonic melodic streams" (p. 1).
Voices are a partition of the notes; each voice is a strictly ordered sequence, so the ground truth is the set of
links between consecutive notes of the same voice (p. 3, eq. 1). Chords within one voice are explicitly out of scope
(p. 3), as is separation from performance data (p. 3).

**Input** [FACT, p. 2 footnote 3; p. 5 footnote 4]: quantized notes with pitch, onset and offset (footnote 3), plus the bar's duration for one feature (p. 4). Rests, slurs and
stem directions in a score "could help" but are discarded (p. 5). The source of the notes is said to be irrelevant
(score, transcription or generation).

**Method** [FACT, pp. 3–5]: one graph node per note; typed edges for *onset* (same onset), *during*, *follow* (onset at
the other's offset) and *silence* (next onset after a gap with nothing sounding), plus inverses of the three directed
types — seven relation types. Node features: pitch class and octave (one-hot), duration normalised by bar duration
through tanh, and a Laplacian positional encoding. A heterogeneous graph neural network makes note embeddings; a
multilayer perceptron predicts, for each pair (u, v) with v starting at or after u's end and within two bars, whether
v follows u in the same voice (pp. 4, 6). A regularisation loss pushes each note toward at most one incoming and one
outgoing link (pp. 4–5); optionally the Hungarian algorithm then enforces that constraint ("+LA", p. 5). The authors
state that the approach uses no domain-specific heuristic (p. 1, p. 7); the monophonic-voice premise and the
keep-the-highest-note preprocessing are nonetheless musical assumptions.

## Measured results, as the paper states them

- **Data** [FACT, p. 5]: 1,136 pieces (474 from the Symbolic Multitrack Contrapuntal Music Archive, 662 from KernScores:
  Bach chorales, Haydn and Mozart quartets). Extra simultaneous notes in a voice are removed, keeping the highest
  (0.72 % of notes, p. 5). Two-bar link window loses 2,264 of 863,277 true links (p. 6).
- **Test sets** [FACT, p. 5]: five experiments, each with a fixed test set — 15 Bach inventions, 15 sinfonias, 12 fugues
  of WTC I, 12 of WTC II, 210 Haydn quartet movements — training on 90 % of the remaining pieces, 10 % validation. Said
  to correspond with McLeod & Steedman's data.
- **Measure** [FACT, p. 6]: precision, recall and F1 of predicted links against true links (positive class only).
- **Results** [FACT, Table 1, p. 6]: F1 with linear assignment, against McLeod & Steedman's figures — inventions .997
  (.992), sinfonias .985 (.982), WTC I .976 (.964), WTC II .972 (.964), Haydn .872 (.781). Without linear assignment the
  model is "roughly on par" except on Haydn (p. 6). Whether the comparison figures were re-run or copied from the earlier
  paper is not stated in the pages read. **Bound, found at row 26's reading:** the test sets do not match that paper's
  as printed (it used all 24 fugues of each WTC book and the 28 movements of Haydn's Op. 1; see row 26's extract,
  *Findings*), so the comparison column is not shown to be like for like.
- **Ablation** [FACT, Table 2, p. 6]: F1 without linear assignment, mean ± deviation across runs — removing heterogeneous
  edges, changing the convolution block, or dropping the regularisation each lowers F1 on Haydn and WTC II.
- **Errors, by one example** [FACT, p. 7]: in a Haydn quartet excerpt, a rhythmically identical voice crossing, a second
  crossing that opens a new voice, and a broken voice after a rest. The authors ask whether a human could assign these
  from the bare representation without timbre.

## Coupling facts (mandatory)

- **Assumes upstream** [FACT]: a quantized note list (pitch, onset, offset) and bar durations; nothing from harmony.
- **Hands downstream** [FACT]: a partition of the notes into monophonic voices (as links between consecutive notes).
- **Stated limits** [FACT, pp. 3, 6, 7]: monophonic voices only; quantized input only; a voice broken by a rest longer
  than two bars is split; voice crossings in identical rhythm are not reliably resolved.

## Whether the method belongs to the axis — and what its specification could adopt or must argue against

[reading, open to the user]

- **Not the axis's, by the charter's own placement.** `FRAMEWORK.md` §5's *NOT A LAYER* list places "voice separation,
  for a notated score" at L0 [relayed, as quoted in the derivation's *Two things the test's words settle*; `FRAMEWORK.md`
  not opened by this sitting]. This method takes notes from a notated score and returns voices; it does not decide any
  of the axis's four named objects. It is an **L0 candidate**, upstream of the axis, not a method the axis specification
  adopts.
- **What it means for the axis nonetheless:** the axis consumes voices, and row 18's method (CENTRAL) needs voices as
  input. This paper gives a measured figure for how reliable such voices are when the score's own voice information is
  thrown away — F1 .972 to .997 on the four Bach sets, .872 on the Haydn quartets. That bears on the axis's establishment status for any
  fact computed per voice, not on its methods.
- **Must be bounded, if ever used:** it deliberately discards the notated voice, stem and rest information a score
  carries (p. 5, footnote 4). Its figures are therefore figures for note lists, not for scores with that information
  kept; how much the discarded information would add is not measured.

## ★ Findings, routed and not applied

- **Routed to L0's reading:** a measured, heuristic-free voice-separation method with public code, as an L0 candidate for
  "voice separation, for a notated score". Not applied.
- **Printed figure that does not compute** [checked at Table 1, p. 6]: for the sinfonias without linear assignment,
  P .987 and R .989 give F1 .978, which is below both; a harmonic mean of the two would be about .988. Either the F1 is
  averaged per piece (not stated in the pages read) or the entry is a misprint. Not followed further (no claim of ours
  rests on it).
- **Test-set use, as far as the pages show:** the test sets are fixed per experiment and excluded from training, and the
  hyper-parameters are stated (pp. 5–6); how the validation split was used, and how the hyper-parameters were chosen,
  is not stated.
- **No falsifier, so no STOP.**

## Centrality

**NOT CENTRAL** [reading, open to the user]. Its method belongs to L0 by the charter's placement, not to the voice-leading
axis; it decides none of the axis's four objects. **The doubt, stated:** if the axis's specification ends up having to
produce its own voices (for instance if L0 is not given that job in fact), this would become a candidate the axis
must argue for or against, and the grade should be revisited. No second extraction is owed while NOT CENTRAL.

## What this extract does NOT do

It derives no specification statement, amends no document, opens no code, corpus or golden, writes no open-items row,
allocates no decisions-register identity, and does not follow the paper's references. Nothing was taken from the
compilation's first-pass assessment of this paper, which was not opened.
