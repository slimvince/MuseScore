# EXTRACT — Melkonian, "Music as Language: Putting Probabilistic Temporal Graph Grammars to Good Use" — the voice-leading axis's slice, row 128, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ AT THE OBJECT (2026-12-02), IN THE LEAN FORM.** For the voice-leading axis's
> reading slice (`cowork_axis_slice_derivation_2026_12_01.md`, row 128, read at its row in this sitting), in the order
> recorded in `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6, in the lean form that section records
> (the method, its inputs and outputs, its measured results with their test sets, quotations checked at the page, no
> bibliographic forensics unless a specification claim rests on them). Row 128 is in the order's group 4 (chord voicing
> and arrangement); the derivation admitted it by the doubt default, asking whether its melody grammar decides the
> axis's melodic phrase. Its harmony grammar is the spine's.
>
> **The grade.** `docs/research_papers/melkonian_2019_music_as_language_probabilistic_temporal_graph_grammars.pdf`,
> 10 PDF pages (`pdfinfo`); the author's version of a paper in *Proceedings of FARM '19*, Berlin, 2019 (p. 1).
> **Read at the text layer:** pp. 1–2 and 4–9 (§§1, 2.1, 3–8). **Not read:** p. 3 (§§2.2–2.3, the Haskell typeclasses
> and the rewriting machinery) beyond what p. 4 restates, the configurations of §§6.2–6.4 beyond their headings, and the
> references.

## Identity

Orestis Melkonian, Information and Computing Sciences, Utrecht University (p. 1).

## Claims, labeled

**Aim** [FACT, p. 1]: algorithmic composition — a source of "copious amounts of musical ideas" for a composer, not
complete pieces — using probabilistic temporal graph grammars (weighted rewrite rules parametrised by duration, with a
Let construct for repetition), embedded in Haskell over the Euterpea library.

**Harmony** [FACT, pp. 4–5]: a transcription of Rohrmeier's 2011 grammar of diatonic progressions (phrase, functional
and scale-degree levels, with modulations to the fifth and fourth and secondary dominants), extended to any
user-supplied scale. This is the spine's object, not the axis's.

**Voicing — "Interpretation" of the harmony** [FACT, p. 5]: the abstract chord sequence is turned into concrete chords
by choosing, for each chord, among its inversions weighted by a distance to the previous chord (`chooseBy
(chordDistance m) (inversions sc)`); the text names this step voice leading. The distance is not defined in the pages
read. The author calls the interpretation step "an ad-hoc mixture of brittle heuristics" (p. 9) and points to Quick &
Hudak 2012 (chord spaces) for a principled one.

**Melody** [FACT, pp. 5–6]: a transcription of the jazz-solo grammar of the Impro-Visor tool (Keller & Morrison 2007),
whose weights the author reports were derived from corpora of jazz solos: rhythm first (non-terminals P, Q), then
melodic non-terminals rewritten to note functions relative to the current chord — chord tone, approach tone, tension,
scale tone, rest. Interpretation picks concrete pitches for those functions against a given chord progression
(pp. 6–7).

**Rhythm** [FACT, p. 7]: a context-free tabla qa'ida grammar from Bel's Bol Processor, mapped to MIDI percussion.

## Measured results, as the paper states them

- **None** [FACT, pp. 7–9]: §6 generates variations of four configurations and publishes them; there is no
  evaluation, listening test or comparison. The outputs are "demonstrations" of variability (p. 8).

## Coupling facts (mandatory)

- **Assumes upstream** [FACT, pp. 5–6]: for voicing, an abstract chord sequence (scale degrees resolved to chords in a
  key); for melody, that chord sequence as harmonic background.
- **Hands downstream** [FACT, p. 8]: MIDI files per part.
- **Stated limits** [FACT, p. 9]: the interpretation step is heuristic and informal; grammars can be ill-formed;
  rule weights are assigned by hand, and inferring them from a corpus is named future work.

## Whether the method belongs to the axis — and what its specification could adopt or must argue against

[reading, open to the user]

- **The melody grammar does not decide the axis's melodic phrase.** It generates a solo's rhythm and the harmonic
  function of each note; it has no notion of a phrase boundary, and it parses nothing.
- **The voicing step touches the axis's object** but only as a generator's heuristic: nearest inversion to the previous
  chord, undefined distance, no measurement.
- **What could be adopted:** the labelling of melody notes by their relation to the current chord (chord, approach,
  tension, scale tone) is a vocabulary the axis may meet again; here it is an input to generation, not an analysis.
  **What must be argued against:** no measurement of any kind; hand-set weights; generation, not analysis.

## ★ Findings, routed and not applied

- **Routed, as a pointer only:** Quick & Hudak 2012 (chord spaces) is named by the author as the principled method for
  turning chord progressions into voiced chords. Not followed; not in the slice by this sitting's act.
- **No falsifier, so no STOP.**

## Centrality

**NOT CENTRAL** [reading, open to the user]. A grammar-based generator with no measured result; its voicing step is a
heuristic its own author calls brittle, and its melody grammar does not address phrase.
No second extraction is owed while NOT CENTRAL.

## What this extract does NOT do

It derives no specification statement, amends no document, opens no code, corpus or golden, writes no open-items row,
allocates no decisions-register identity, and does not follow the paper's references. Nothing was taken from the
compilation's first-pass assessment of this paper, which was not opened.
