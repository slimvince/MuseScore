# EXTRACT — McLeod & Rohrmeier 2024, "Detecting chord tone alterations and suspensions" (JNMR 52(5)) — population row 2, CENTRAL, first pass

> **Establishment bound:** read 2026-08-30 via three prompted extraction calls over the full text
> at the author's open copy (retrieval method and limits in the fetched content record beside
> this file). Locations at section granularity as relayed. CENTRAL: second independent pass was
> owed and HAS BEEN PERFORMED.
>
> *(★ CORRECTED 2026-09-26 under the user's standing licence of 2026-09-22 that staleness is fixed
> without asking. FORMER WORDING, PRESERVED (#12): "CENTRAL: second independent pass owed." That
> sentence was true when written and was overtaken by one object, read at its directory listing on
> 2026-09-26: the second-pass file
> `reading_pass/extracts_second_pass/mcleod-rohrmeier-2024-chord-tone-alterations-suspensions.md`,
> on disk at 9,446 bytes. Whether the two extracts have been cross-checked is not established by
> that listing and is not claimed here. Nothing else in this extract is touched.)*

## Claims, labeled

- **[FACT — §method]** The method takes the chord label AS GIVEN — "takes as input a chord label
  (and the notes present in the score for the duration of that label)" — with boundaries, root,
  quality, inversion and a local-key major/minor flag all upstream inputs; it is offered as "a
  post-processing step given the output of any harmonic analysis model."
- **[FACT — §method]** Its stated ground for deriving alterations AFTER a base chord rather than
  enlarging the label space: an alteration feature multiplies vocabulary size and "reduces the
  possible training data per label and weakens predictive power."
- **[FACT — §results]** With ground-truth chords, per-note chord-tone detection reaches 89.2%
  overall (full vocabulary) vs 76.1% for a heuristic baseline (p < .001); under NOISY upstream
  chords (the 2021 system's classification module) it holds 73.2% vs 61.1%.
- **[FACT — §results]** Accuracy on the NON-DEFAULT pitch classes — the alterations themselves —
  is low in absolute terms in every condition (28.8–39.2% for the method; the baseline is
  sometimes higher on that column while far lower overall).
- **[FACT — §results]** Vocabulary reduction costs the method only ~4% under noisy input against
  ~11% under ground-truth input — the stated robustness result.
- **[FACT — §positioning]** Differences from Ju et al. 2017 as the paper states them: Ju et al.
  need four-part chorales, use 12 unspelled pitch classes (vs 35 spelled), and take no hypothesis
  chord label as input.
- **[CONJECTURE — §future]** That explicit search for suspension resolutions would improve
  performance; that reduced-vocabulary labeling plus inferred alterations may improve overall
  label accuracy — both stated as intent/possibility, not measured.

## Coupling facts (mandatory)

- **Assumes upstream:** a completed harmonic analysis — segmentation, chord root/quality/
  inversion, and local-key mode — plus the spelled score for the label's duration. This is the
  load-bearing coupling fact: **the method cannot run before the chord decision and does not
  revise it.**
- **Hands downstream:** per-note chord-tone/non-chord-tone decisions, merged pitch-class vectors,
  and an enriched chord label carrying added/replaced tones and suspensions.
- **Stated scope:** Western tonal repertoire of the 924-piece corpus (Beethoven, Mozart, Corelli,
  internal); alterations defined by example rather than formally; failure under substantially
  wrong chord labels not deeply analyzed; joint-versus-sequential deciding of chord and tones not
  taken up beyond a practical justification of the sequential shape.

## Measured results (corpus, metric, value)

924 pieces (ABC + Mozart Sonatas + 36 Corelli trio sonatas + internal), 80/10/10; per-note
accuracy split default/non-default/overall; six conditions (3 vocabularies × ground-truth/noisy);
full table in the fetched content record.

## Bearing on the framework (first pass; verdicts belong to the findings surface)

- **DP-D — the one rival-shaped item.** The disposition surface's defusing reading is CONFIRMED
  AT THE PRIMARY: the method's own stated scope assumes segmentation and basic chord already
  known (AS010's relay was accurate), so it does not answer the framework's ground for deciding
  chord-tone assignment inside the one entangled decision (ledger C27; the analyst's note). What
  it IS: measured evidence that the TYPE of an elaboration is derivable after the decision — the
  place the framework's R-4 already assigns it — and a measured base-vocabulary-plus-derived-
  alterations route for the L2 detail specification's label-space design.
- **A finding the surface did not carry:** the absolute accuracy on the alterations themselves is
  low (~29–39% non-default), so as a candidate mechanism it is currently strong on confirming
  default chord tones and weak on the alterations proper — a bound any detail specification
  citing it must carry.
- **DP-A direction:** consistent — the flat-multiplied label space is rejected by measurement of
  data sparsity, the same direction as the framework's holistic-but-compact publication design.

## Verification targets touched

- None of V1–V13 originates here. No divergence to report.

## ★ The voice-leading axis's slice, row 186 — an axis section added 2026-12-02, AT THE OBJECT, in the lean form

> **Why a section here, not a new extract** [checked]: the commission requires *"Per paper, one extraction file"*
> (`cowork_reading_pass_commission_2026_08_30.md` §4), and the axis progress file §2 left the form to be settled when
> this row was reached. Everything above this heading is the first pass of 2026-08-30, read through prompted extraction
> calls, and is untouched. **Grade of this section: AT THE OBJECT**, at the text layer, the manuscript held as
> `docs/research_papers/reading_pass_2026_08/chord-sus-jnmr.pdf` (14 PDF pages; page 1's footnote gives the version of
> record, *Journal of New Music Research*, 11 October 2024, DOI 10.1080/09298215.2024.2412595): pp. 1–4 (abstract,
> introduction, §2.1 with the input features), the data paragraph (§3.1.1, p. 5), the Figure 4 paragraph (p. 8), the discussion
> and the conclusion (pp. 10–12). **Not read here:** §2.2–§2.3's post-processing in detail, the results tables, the
> references. **Not viewed:** the figures. The derivation admitted the row on the doubt default: whether a suspension
> the method adds *"is a fact the spine publishes as part of the label, or a fact of the axis's part-writing"*.

**What the method decides, and from what** [checked at pp. 2–4, 12]:
- **Its output is part of the chord label.** It *"adds chord tone alterations such as suspensions"* to given labels
  (abstract); a note-level model marks each note in a chord's span as chord tone or not, then a pitch-class vector per
  window is turned into *"a specific alteration"* (p. 2), as in Figure 1's G64 (p. 3).
- **Its input carries no voices** [checked at pp. 3–4]: notes in order of onset, lower pitch first; per note, its pitch
  class in fifths from the root, octave, metrical levels, onset and offset as proportions of the chord, duration, and
  distances to the previous and next onsets; plus the previous, current and next chords. No voice, stream or
  part feature is listed. So a suspension here is found without its preparation or resolution in a voice.
- **The authors name that as a gap** [checked at p. 8]: one error was a note read as *"a suspension of a C rather than
  as an added tone"*, and *"explicitly searching for a resolution for such 'suspensions' might lead to improved
  performance"*. The first pass above records this as a CONJECTURE; it is located here at the page.
- **Its own words** [checked at p. 1]: suspensions are *"voice-leading transformations"*, the cadential 64 its example.

**What it settles for the derivation's question** [reading, open to the user]: **in this paper, the suspension is a
fact of the chord label**, decided after the label from pitch content and timing, with no voice representation. That
places it with the spine's publication under the boundary row: the axis would consume it, not re-derive it. What it
does **not** settle is whether a suspension, checked as prepared and resolved in one voice, should be a fact the axis
publishes instead; the paper's own future-work sentence points at that check and does not make it.

**Coupling facts for the axis** [reading]: needs the spine's labels (root, quality, inversion, local-key mode) as
input; hands back altered labels. Nothing in it needs or produces a voice.

**Centrality for the axis: NOT CENTRAL** [reading, open to the user]. Its method is a spine-side label refinement. **The
doubt, stated:** if the coupling design makes a prepared-and-resolved suspension an axis fact, this paper is the
measured comparator for the label-side reading, and its non-default accuracy (first pass above) is the bound it would
carry. Its earlier CENTRAL grading for the spine is untouched. **No falsifier, so no STOP.** No second extraction is
owed for the axis while NOT CENTRAL.
