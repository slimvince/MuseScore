# EXTRACT — Trajano de Lima, Madsen, Dahia, Widmer & Ramalho, "Extracting Patterns from Brazilian Guitar Accompaniment Data" — the voice-leading axis's slice, row 89, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ AT THE OBJECT (2026-12-02), IN THE LEAN FORM.** For the voice-leading axis's
> reading slice (`cowork_axis_slice_derivation_2026_12_01.md`, row 89, read at its row in this sitting), in the order
> recorded in `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6, in the lean form that section records
> (the method, its inputs and outputs, its measured results with their test sets, quotations checked at the page, no
> bibliographic forensics unless a specification claim rests on them). Row 89 is in the order's group 4 (chord voicing
> and arrangement); the derivation admitted it by the doubt default, the question being whether an accompaniment's
> rhythmic pattern falls under that object at all.
>
> **The grade.** `docs/research_papers/Extracting Patterns from Brazilian Guitar Trajano_ECAI_2006.pdf`, 5 PDF pages
> (`pdfinfo`). The venue and year are not printed on the pages read; "ECAI 2006" is the file name's. **Read at the text
> layer:** pp. 1–5 whole, Tables 1–3 in text order. **Not viewed:** Figures 1–4 (fingering grids and notated patterns);
> the text gives the string encoding and the claims, and nothing below rests on the images.

## Identity

Ernesto Trajano de Lima, Søren Tjagvad Madsen, Márcio Dahia, Gerhard Widmer, Geber Ramalho; UFPE (Brazil), ÖFAI and
the University of Linz (p. 1).

## Claims, labeled

**Task** [FACT, pp. 1–2]: find out how much of a hand-made catalogue of 21 Bossa Nova guitar rhythmic patterns (João
Gilberto's, from Dahia et al. 2004) can be found automatically in recorded accompaniments. The paper places itself in
expressive-performance research (p. 1).

**Data** [FACT, p. 1]: two players recorded Bossa Nova songs on a MIDI guitar from Chediak's chord grids — 16
recordings, "ca. 30 minutes of music"; extra events removed by hand; beat-tracked at the eighth-note level with BeatRoot.

**Representation** [FACT, p. 2]: pitch is discarded — "the exact pitches played ... are not that relevant" — and each
event is labelled by the right-hand finger(s) that pluck it (from the authors' earlier fingering algorithm), then
reduced to a one-dimensional string over {b, B, p, P, l, a, A, s, S, −, +, |}: thumb-only "bass", two or more fingers
"chord" (with a separate letter for a chord held over the barline), both together "all", one finger "single note";
upper case on the beat, lower case off it; a beat is four characters. Onsets only: the actual durations are "not
represented at all" (p. 4).

**Matching** [FACT, pp. 2–3]: Boyer–Moore exact matching of the catalogue patterns; then two inexact pattern-induction
algorithms, FlExPat (pattern length 17–34 characters, similarity threshold 0.75) and SimilaritySegmenter (at most 2
mismatches per measure, patterns constrained to start at a barline or at a held chord just before one), whose induced
patterns are then compared with the catalogue.

## Measured results, as the paper states them

- **Exact matching** [FACT, pp. 2–3, Table 1]: one of 21 catalogue patterns (P1) found, in three songs (occurrences
  0/0/4 for Player 1, 1/6/29 for Player 2 in *Desafinado*, *Garota de Ipanema*, *Insensatez*).
- **FlExPat** [FACT, p. 3, Table 2]: catalogue patterns judged present — Player 1: P1, P2, P4, P9, P10, P15; Player 2:
  P1, P9, P10. Many induced patterns start mid-measure, which made validation hard (p. 3).
- **SimilaritySegmenter** [FACT, p. 3, Table 3]: Player 1: P1, P9, P14; Player 2: P1, P9, P10, P15. It also found long
  repeated patterns (one of 136 characters, eight measures, in *Insensatez*) and "some garbage" (pp. 3–4). Being
  evolutionary, it is not exhaustive, so an unfound pattern may be one it did not run long enough to find (p. 4).
- **Not measured** [FACT, by absence]: how "present" was judged against the catalogue is not given as a rule; no counts
  of false patterns, no precision or recall, no ground-truth annotation of the recordings.

## Coupling facts (mandatory)

- **Assumes upstream** [FACT, pp. 1–2]: a cleaned performance, beat tracking, a fingering per note; no harmony — the
  chord grid is what the players read, not an input to the method.
- **Hands downstream** [FACT, pp. 3–4]: rhythmic patterns as strings and their occurrences.
- **Stated limits** [FACT, p. 4]: no tempo, structural or harmonic information; no durations; a small data set.

## Whether the method belongs to the axis — and what its specification could adopt or must argue against

[reading, open to the user]

- **It is not the axis's chord voicing.** The axis's object concerns which pitches are placed where in a chord; this
  method discards pitch by design and keeps only which fingers strike when. What it finds is the rhythm of an
  accompaniment, closer to texture (the order's group 6) than to voicing.
- **What could be adopted:** nothing for voicing. The bass-versus-chord split of an accompaniment, which the authors
  note players themselves use ("baixos" and "puxadas", p. 2), is a texture description, not one this axis has asked for.
  **What must be argued against:** performance data from one instrument and genre, no ground truth, results by
  inspection.

## ★ Findings, routed and not applied

- **Routed to group 6 (texture), as a pointer only:** an accompaniment described as a string of bass and chord strokes.
  Not applied.
- **No falsifier, so no STOP.**

## Centrality

**NOT CENTRAL** [reading, open to the user]. The derivation's doubt is settled against admission to the voicing object:
the representation removes the pitches a voicing is made of, and the results are presence judgements with no stated
rule or ground truth.
No second extraction is owed while NOT CENTRAL.

## What this extract does NOT do

It derives no specification statement, amends no document, opens no code, corpus or golden, writes no open-items row,
allocates no decisions-register identity, and does not follow the paper's references. Nothing was taken from the
compilation's first-pass assessment of this paper, which was not opened.
