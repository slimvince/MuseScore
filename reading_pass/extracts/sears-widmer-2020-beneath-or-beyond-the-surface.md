# EXTRACT — Sears & Widmer, "Beneath (or beyond) the surface: Discovering voice-leading patterns with skip-grams" — the voice-leading axis's slice, row 32, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ AT THE OBJECT (2026-12-02), IN THE LEAN FORM.** For the voice-leading axis's
> reading slice (`cowork_axis_slice_derivation_2026_12_01.md`, row 32, read at its row in this sitting), in the order
> recorded in `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6. **The lean form** as that section records
> the user's direction of 2026-12-01: the method, its inputs and outputs, its measured results with their test sets,
> quotations checked at the page, no bibliographic forensics unless a specification claim rests on them. Section form
> as row 16's extract.
>
> **The grade.** `docs/research_papers/sears_widmer_2021_jmm_voice_leading_skipgrams.pdf`, 26 PDF pages (`pdfinfo`).
> Page 1 confirms it is the authors' preprint, arXiv 2006.15399v1, running head dated June 30, 2020, naming the journal
> DOI 10.1080/17459737.2020.1785568; the journal year is **not established** here (as the derivation's row 32 records).
> Page numbers below are the PDF's. **Read at the text layer:** the abstract (p. 1) and §§2–9 whole (pp. 4–23: the
> representation, skip-gram definition, counting, filtering, ranking, methods, results, conclusion), with Tables 1–2
> also read in the layout text. **Not read:** the introduction (pp. 1–4, except its figure captions) and the references
> (pp. 24–26). No page images were needed.

## Identity

David R. W. Sears and Gerhard Widmer; *Journal of Mathematics and Music* (Taylor & Francis); held as the preprint above.

## Claims, labeled

**Purpose** [FACT, p. 1]: find recurrent voice-leading patterns that "rarely appear on the musical surface" in
polyphony — the test case is the Mi-Re-Do compound cadence (MRDCC: cadential 6-4, V7, I under 3̂–2̂–1̂) — by extending
n-grams to skip-grams and building a pipeline that defines, counts, filters and ranks them.

**Input representation** [FACT, pp. 4–6]: the score is salami-sliced ("full expansion": one slice per distinct onset,
all sounding notes). Each slice becomes a voice-leading type (VLT) `(S, T, I)`: S = up to three interval classes above
the bass (doublings removed, order ignored), T = the interval class of "the highest instrumental part" above the bass (p. 5), I = the bass's
melodic interval class from the previous slice. Key-invariant; no chord-tone / non-chord-tone distinction. Slices with
more than three interval classes are replaced by the most common closest subset (5,545 slices, under 2%, p. 16).

**Skip-grams** [FACT, pp. 6–7]: an n-gram token may take its members up to *t* slices apart (fixed: 0–8 skips) or
within a time window between adjacent members (variable: 0.5–2 s, measured in recorded performances).

**Pipeline levels** [FACT, pp. 7–15]: *count* (plain, or weighted by four performance-timing functions: periodicity,
resonance, proximity, resonant periodicity); *filter* (none; frequency f ≥ 10; a "harmony" filter dropping types with a
monophonic slice, with no slice of three or more pitch classes, with one bass pitch throughout, or with adjacent slices
sharing bass and an upper interval; both); *rank* (count, or association measures: pMI, pMI-local, pMI-coverage, Dice,
χ², G²). 9 + 4 skip levels × 5 × 4 × 7 = 1,820 configurations (p. 15).

## Measured results, as the paper states them

- **Corpus** [FACT, pp. 15–16]: 275 pieces — 50 Haydn quartet movements, 39 Mozart sonata movements, 30 Beethoven sonata
  movements, 156 Chopin works — each with an aligned recorded performance.
- **Measure** [FACT, p. 16]: the rank of **one pattern** (one MRDCC variant: complete V7 to a tonic without fifth) in
  each configuration's ranked list, summarised as mean reciprocal rank (MRR) over the configurations sharing a level;
  best level against baseline by t-test, Bonferroni-corrected.
- **Results** [FACT, Table 2, p. 18; pp. 17–21]: on all data, 5 fixed skips beat no skips (ΔMRR .033, d = .54); fixed
  beat variable skips; the harmony filter helped most (ΔMRR .037); pMI-coverage ranked best (ΔMRR .072). **No
  performance-timing weighting significantly improved the rank** (p. 22). Best skip count differs by data set (2 to 8).
  In Mozart the variable-skip method found no MRDCC instance at all, and all MRR changes there are of order 10⁻⁴ or smaller
  (Table 2). The chosen configuration (fixed, 5 skips, plain count, harmony filter, pMI-coverage; p. 20) puts MRDCC
  variants at ranks 2, 3 and 10 of its trigram list, a simple V7–I under a Mi-Re-Do descent at rank 1; five of the top
  ten are cadential (Table 3, p. 21; text p. 20).

## Coupling facts (mandatory)

- **Assumes upstream** [FACT]: notes with pitch and onset; slicing by onset; bass and highest part read off each slice
  (how "highest instrumental part" is decided in piano textures is not stated in the pages read). For the variable windows and the weights, a performance's onset times.
- **Hands downstream** [FACT]: a ranked list of VLT n-gram **types** over a corpus. It does **not** label instances in
  a given piece, and no instance-level precision or recall is measured.
- **Stated limits** [FACT, pp. 21–23]: slicing misses chord members that do not sound together (an Alberti bass); the
  configuration was chosen to optimise one pattern; every variant of a pattern is a separate type (p. 6).

## What the voice-leading axis's detail specification could adopt, adapt, or must argue against

[reading, open to the user]

- **Could adopt, for the stock outer-voice patterns:** the VLT's bass–top-voice encoding as a key-free description of
  an outer-voice pattern, and fixed skips as the tolerance that lets a pattern's members lie apart with diminutions in
  between. Score-only input suffices: the paper finds performance timing adds nothing significant.
- **Must argue against, or bound:** it is a corpus discovery method, not a recogniser. Choosing which skip-gram tokens
  in a piece *are* the pattern — rather than passing notes that happen to match — is not measured, and the harmony
  filter works on types, not instances. Salami slices with the bass and top read off each slice presuppose the voices
  the axis is trying to find.

## ★ Findings, routed and not applied

- **Selection and test on the same data** [reading, from pp. 16–20]: the "optimal" configuration is picked by the
  MRDCC's rank on the corpus it is then reported on; no held-out test. Routed to measurement design, as the kind of
  figure not to be taken as a generalisation.
- **Printed inconsistency** [checked at p. 16]: the text gives 179,279 distinct onsets after expansion; Table 1 on the
  same page totals 327,150 chords. Not followed further (no claim of ours rests on it).
- **Named, not held:** the two-stage extension for non-coincident chord members (Finkensiep, Neuwirth & Rohrmeier 2018,
  p. 22) is the slice's row 41, recorded there as not held.
- **No falsifier, so no STOP.**

## Centrality

**NOT CENTRAL** [reading, open to the user]. It contributes an encoding and a tolerance mechanism (skips) that the axis
may adopt for the stock patterns, but no means of recognising instances in a piece and no instance-level measurement;
its one figure is the corpus rank of one pattern, chosen and reported on the same data. **The doubt, stated:** if no
later row gives an instance recogniser for the stock patterns, this encoding with skips becomes the best available
stand-in and would carry load; then the grade should be revisited. No second extraction is owed while NOT CENTRAL.

## What this extract does NOT do

It derives no specification statement, amends no document, opens no code, corpus or golden, writes no open-items row,
allocates no decisions-register identity, and does not follow the paper's references. Nothing was taken from the
compilation's first-pass assessment of this paper, which was not opened.
