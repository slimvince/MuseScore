# EXTRACT — Gray & Bunescu, "From Note-Level to Chord-Level Neural Network Models for Voice Separation in Symbolic Music" — the voice-leading axis's slice, row 27, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ AT THE OBJECT (2026-12-02), IN THE LEAN FORM.** For the voice-leading axis's
> reading slice (`cowork_axis_slice_derivation_2026_12_01.md`, row 27; the derivation was not opened by this sitting,
> the row and its path are taken from the standing file §6's Next line), in the order recorded in
> `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6. **The lean form** as that section records it. Row 27 is
> in the order's group 7 (stream separation, admitted by the doubt default), read as a comparator, so this reading
> **first checks whether the L0 ground that graded rows 30, 26 and 23 decides it**, and reads only as far as that and
> the carried pseudo-polyphony question need.
>
> **The grade.** `docs/research_papers/2011.03028v1.pdf`, 58 PDF pages (`pdfinfo`); page 1 carries "arXiv:2011.03028v1
> [cs.SD] 5 Nov 2020" and "Compiled November 6, 2020"; no journal is named on the pages read. **Read at the text layer:**
> pp. 1–3 (abstract, §1, §2 to Definition 1), pp. 8–10 (§2.4's end, §3 with Table 1, §4's opening), p. 18 (§6's
> opening), p. 25 (§7's opening), pp. 30–35 (§7.1, §8 with Tables 2–8, §9, footnotes 3–4); Appendix A at its notation
> table and its pseudo-polyphony passage (pp. 37–40) and its tonal features (pp. 41–42). Tables 6–8 checked again in the
> layout text. **Not read:** §2.1–2.3, §§4.1–7 beyond their openings, the rest of the appendices, the references. No page
> images were needed.

## Identity

Patrick Gray and Razvan Bunescu, School of Electrical Engineering and Computer Science, Ohio University (p. 1).

## Claims, labeled

**Task** [FACT, p. 3, Definition 1]: decompose music "into monophonic sequences of notes (voices)" with high external
perceptual separation and high internal consistency, "to the maximum degree that is possible". Unlike rows 30, 26 and 23
as their extracts record them, **one note may belong to several voices**: voices may converge on a note and diverge from it (pp. 1–2). Stated aim behind
the monophonic choice: "musical critics" that check whether an input "obeys traditional voice-leading rules" (p. 3).

**Input** [FACT, pp. 8–10, 37, 41–42]: MusicXML scores; notes grouped into chords by equal onset and processed left to
right. Features include pitch and metrical ones, and tonal ones: diatonic scale degree and "chord step", the interval
from a note to "the root of its chord" (pp. 37, 41). **How key and chord root are obtained is not stated in the pages
read.**

**Method** [FACT, pp. 10, 18, 25, 30]: three greedy left-to-right assignment models over a set of active voices — an
envelope-extraction baseline, a note-level neural network scoring each note against each voice, and a chord-level
network scoring a whole chord's assignment (convergence, divergence and crossing features). Data-driven limits (§8.1,
pp. 31–32): a 4-beat horizon; at most 2 voices converging on or diverging from one note; no crossing at synchronous
onsets.

**Pseudo-polyphony** [FACT, pp. 32–33, 37–39]: handled not by learning but by a **hard-coded pre-processing rule**,
applied to all three models: notes of a "pseudo-polyphonic repeat chain" — k or more notes of the same pitch and beat
duration, each two of their beat durations apart — are put in one voice. The authors give data scarcity as the reason
(p. 32). The value of k was not found in the pages read.

## Measured results, as the paper states them

- **Data** [FACT, pp. 8–9, Table 1]: 20 piano arrangements of popular songs from musescore.com, 16,798 notes, annotated
  by the authors (inter-annotator agreement 96.08 % on an earlier one-to-one version; experiments use the first author's
  annotation alone, p. 8); and the first 50 four-part Bach chorales of the Music21 corpus, unisons rewritten as
  convergence and divergence (p. 9).
- **Protocol** [FACT, p. 30]: 10-fold cross-validation by song, results pooled. Measure: consecutive within-voice note
  pairs against the annotation; precision and recall said equivalent to soundness and completeness (p. 33).
- **Results, all within-voice pairs, F-measure** [FACT, Tables 6–7, p. 33]: popular music — baseline 72.63, note-level
  85.61, chord-level 88.26; Bach chorales — 92.94, 96.88, 97.30. In chords with convergence or divergence on the popular
  set, the note-level model is ahead (80.34 against 76.30).
- **Against earlier work** [FACT, Table 8, p. 34]: on 10 Bach fugues, de Valk et al. 93.74, note-level 94.77,
  chord-level 95.65; on "30 Inversions & 48 Fugues", Madsen & Widmer 81.01, note-level 95.69, chord-level 95.81. How the
  models were trained for Table 8 is not stated in the pages read.

## Coupling facts (mandatory)

- **Assumes upstream** [FACT]: a notated score (MusicXML) with metre; scale degree and chord root as features, source
  not stated in the pages read.
- **Hands downstream** [FACT]: within-voice note pairs forming monophonic voices that may share notes.
- **Stated limits** [FACT]: the convergence, divergence, horizon and crossing caps (pp. 31–32); too few examples to learn
  pseudo-polyphony (pp. 9, 32); code and annotations "will be made publicly available" (p. 9, p. 35 footnote 4) —
  whether they were is not established here.

## Whether the method belongs to the axis — and what its specification could adopt or must argue against

[reading, open to the user]

- **Not the axis's.** It separates a notated score into monophonic voices — the task `FRAMEWORK.md` §5's *NOT A LAYER*
  list places at L0 for a notated score [relayed, as quoted in the derivation; neither file opened by this sitting]. The
  shared-note voices do not change that. It decides none of the axis's four named objects; its stated aim, a voice-leading
  critic, is not built or measured in the pages read.
- **Bears on the axis through its input:** the convergence and divergence representation is one way to keep
  doublings and unisons when the axis consumes voices. Recorded, not developed.

## ★ Findings, routed and not applied

- **Routed to L0's reading:** a measured, data-driven separator allowing shared notes, and, of the four group-7 rows read, the
  one with figures on popular piano music. Not applied.
- **The carried pseudo-polyphony question** (entry 1396 §3 (b)): this paper gives a **stated rule** for one kind of
  pseudo-polyphony — a repeated-pitch chain — but **no measurement of it**; the baseline's rise when rest-separated pairs
  are excluded is put down to pseudo-polyphony as "likely" (p. 34), not measured. So the four group-7 rows read give no
  tested method for implied polyphony, and none for compound melody without a repeated pitch [reading].
- **Table 8's Madsen & Widmer row does not trace to that paper's pages** [checked at both]: row 27 prints P 95.94,
  R 70.11, F 81.01 and says it presents the metrics "exactly as in" Madsen & Widmer (p. 35, footnote 3); row 23's Table 1
  (p. 3) and its p. 4 print no 95.94 or 70.11. Its source is not stated in the pages read. Recorded in this extract only.
- **Printed F-measures checked** [checked]: the twelve F-measures of Table 8 and of the
  "all within-voice pairs" rows of Tables 6–7 each agree, to 0.01, with the harmonic mean of their P and R; the other
  rows were not computed.
- **No falsifier, so no STOP.**

## Centrality

**NOT CENTRAL** [reading, open to the user], on the L0 ground that graded rows 30, 26 and 23. **The doubt, stated:** of the
four group-7 rows read, this is the one with a stated rule for pseudo-polyphony, but none of the four measures it. No second
extraction is owed while NOT CENTRAL.

## What this extract does NOT do

It derives no specification statement, amends no document, opens no code, corpus or golden, writes no open-items row,
allocates no decisions-register identity, and does not follow the paper's references. Nothing was taken from the
compilation's assessments, which were not opened.
