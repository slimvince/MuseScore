# EXTRACT — Sears, Arzt, Frostel, Sonnleitner & Widmer, "Modeling Harmony with Skip-Grams" — the voice-leading axis's slice, row 164, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ WHOLE AT THE OBJECT (2026-12-02), IN THE LEAN FORM** (as defined in
> `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6; section form as row 16's extract). Row 164 of
> `cowork_axis_slice_derivation_2026_12_01.md`, read at its row in this sitting.
>
> **The grade.** `docs/research_papers/sears_arzt_frostel_sonnleitner_widmer_2017_ismir_skipgrams.pdf`, 7 PDF pages
> (`pdfinfo`). Page 1 identifies it as arXiv 1707.04457v2 (18 July 2017) of the paper at the 18th ISMIR Conference,
> Suzhou, 2017; proceedings page numbers are not printed, so pages below are the PDF's. **Read whole at the text layer**,
> references excepted (pp. 6–7). It was read in the same sitting as row 32, which extends it; what row 32's extract
> already records about the shared method is not repeated here.

## Identity

Sears, Arzt, Frostel, Sonnleitner, Widmer (JKU Linz); ISMIR 2017; CC BY 4.0.

## Claims, labeled

**Purpose** [FACT, p. 1]: test whether skip-grams reduce data sparsity in n-gram distributions of chords, and whether
they find conventional cadences that contiguous n-grams miss.

**Method** [FACT, pp. 1–3]: the same salami slicing and voice-leading types as row 32, but without the top-voice
interval T: `(S, I)` only, 233 types when I is undefined (p. 2). Fixed skips (up to 4) and variable skips (inter-onset
window up to 2 s, from aligned performances) for 2-, 3- and 4-grams.

## Measured results, as the paper states them

- **Corpus** [FACT, Table 1, p. 3]: the same four performance-aligned data sets as row 32 (275 pieces, 327,150 chords).
- **Sparsity** [FACT, Table 2 and Fig. 4, p. 4]: with skips, 4-gram counts return to a power-law shape and fewer types
  have negligible counts.
- **Coverage** [FACT, Table 3, p. 5]: 10-fold cross-validation stratified by composer; measure = share of the test
  fold's contiguous n-grams already seen in training. Contiguous → best skip level: 2-grams .959 → .993; 3-grams .707
  → .943; 4-grams .365 → .824 (variable 2 s; fixed 4 skips .711). Welch t-tests, Bonferroni-corrected.
- **Cadences** [FACT, Table 4, p. 6]: pieces containing two four-chord cadence progressions — the semplice
  (I6–ii6–V7–I) in 0 pieces without skips, 32 with a 2 s window; the composta (ii6–"I64"–V7–I) in 7 and 77.
- **Runtime** [FACT, p. 6]: all 4-grams of a 1,000-chord sequence in under 100 ms (4 fixed skips) or under 3 s (2 s
  window) on commodity hardware.

## Coupling facts (mandatory)

- **Assumes upstream** [FACT]: as row 32 — slices by onset, bass interval to the previous slice; performance onsets for
  the variable window.
- **Hands downstream** [FACT]: n-gram count distributions over a corpus; no instance labelling in a piece.

## What the voice-leading axis's detail specification could adopt, adapt, or must argue against

[reading, open to the user]

- Nothing beyond row 32, which carries the same method further and adds the top voice the axis needs for outer-voice
  patterns. The one addition here: skips raise the coverage of higher-order patterns (coverage of 4-grams from about
  a third to over two thirds), which bears on any n-gram model of progressions — more the harmony axis's concern than
  this one's.

## ★ Findings, routed and not applied

- **A claim wider than its test** [checked at pp. 1 and 6]: the abstract says skip-grams "significantly outperformed"
  contiguous n-grams in discovering cadences; the only cadence evidence is Table 4's piece counts, with no test.
- **Printed inconsistency** [checked at p. 6]: the text says "32 and 77 of the 245 pieces"; Table 1 totals 275. Not
  followed further.
- **No falsifier, so no STOP.**

## Centrality

**NOT CENTRAL** [reading, open to the user]: its method is row 32's in an earlier form without the top voice, and its
measurements concern sparsity and coverage, not voice-leading patterns. No second extraction owed.

## What this extract does NOT do

It derives no specification statement, amends no document, opens no code, corpus or golden, writes no open-items row,
allocates no decisions-register identity, and does not follow the paper's references.
