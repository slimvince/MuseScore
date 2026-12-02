# EXTRACT — Sears, "The Classical Cadence as a Closing Schema: Learning, Memory, & Perception" — the voice-leading axis's slice, row 163, first pass, AT THE OBJECT, PARTIAL (lean parts only)

> **STATUS: FIRST-PASS EXTRACT, READ AT THE OBJECT (2026-12-02), IN THE LEAN FORM, PARTIAL BY DESIGN.** For the
> voice-leading axis's reading slice (`cowork_axis_slice_derivation_2026_12_01.md`, row 163), in the order recorded in
> `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6, as narrowed by the user's ruling "c" of 2026-12-02.
> Row 163 is in group 3 (the stock outer-voice patterns), admitted on the doubt default; the derivation left one
> question open: whether chapter 4's discovery of scale-degree schemas is a method for the axis's stock outer-voice
> patterns, as row 32's is, or bears only on the cadence. This reading answers that question and nothing wider.
>
> **The grade.** `docs/research_papers/sears_2016_mcgill_phd_thesis_classical_cadence_closing_schema.pdf`, 539 PDF
> pages (`pdfinfo`); printed page = PDF page − 26 in chapter 4. **Read at the text layer:** the abstract (PDF pp. 5–6),
> the contents page for Part II (p. 16), and chapter 4 — PDF pp. 172–182 (the chapter's opening, §4.1.1 up to the
> entropy confidence intervals), 190–191 (§4.1.2's opening), 197–211 (§4.2 whole and §4.3), with chapter 3's definition
> of the chord-event viewpoints searched at pp. 166–170 and 192–196. **Not read:** Parts I and III (chapters 1–2 and
> 7–8: theory and the five listening experiments), chapters 3, 5 and 6 beyond the searched definitions, §4.1.1's
> remainder (pp. 183–189: per-part contour and interval statistics), and the figures, which were not viewed.

## Identity

David R. W. Sears, PhD thesis, Music Theory Area, Schulich School of Music, McGill University, September 2016 (p. 1).

## Claims, labeled

**Corpus** [FACT, p. 6]: 50 sonata-form expositions from Haydn's string quartets (Opp. 17–76), with 245 annotated
cadences of five categories (perfect authentic, imperfect authentic, half, deceptive, evaded). Key, mode, modulations
and pivot boundaries were annotated by hand for every note event (p. 174, printed 148).

**Chapter 4's aim** [FACT, p. 174, printed 148]: distributional evidence that stable events at cadential arrival are
frequent, and the statistics that distinguish *"each voice of the two-voice framework"*. The author names the gap in
corpus research: the cadence's framework *"consists of at least two independent voices serving quite distinct roles"*.

**§4.1, voice by instrumental part** [FACT, pp. 175–180, printed 149–154]: chromatic scale-degree distributions per
part, weighted by durational salience, with notes inside a modulatory pivot excluded. The cello's distribution differs
(1̂, 5̂, 4̂ most stable; the upper parts 1̂, 5̂, 3̂). Shannon entropy per part, major mode: cello 2.78, viola 3.00,
second violin 3.06, first violin 3.09 bits (p. 180, printed 154), with 95 % bootstrap intervals in Table 4.1 (p. 181).
The author says he does not identify a part with a voice: the cadential bass can sit in an inner part, and *voice* is
taken as Bregman's auditory stream (p. 176, printed 150). **No procedure for finding the stream or the bass is given in
the pages read; the analysis is by instrumental part.**

**§4.2, the discovery method** [FACT, pp. 197–210, printed 171–184]: n-grams over the chord-event viewpoint `csdc`
(chromatic scale-degree combinations) — the lowest instrumental part's scale degree with the upper parts' scale degrees
as an unordered set, doublings of the bass excluded (pp. 166–170 and 197, by search). 17,277 combinations of 688 types
(p. 198, printed 172). Adjacent events must lie within 2 s inter-onset interval; each n-gram is weighted by an
exponential decay of the offset-to-onset gaps with a one-second half-life (equation 4.2, p. 201, printed 175). Four
exclusion criteria keep only n-grams with a harmonic change (p. 202, printed 176). Contiguous n-grams fail beyond n = 2
— the author writes that the standard method *"has effectively tied our hands"* (p. 204, printed 178) — so
non-contiguous n-grams are admitted (all combinations of n events within a 6 s total span, one instance per distinct
pattern, the closest kept; pp. 205–208).

## Measured results, as the thesis states them

- **Frequency rankings only** [FACT, pp. 203–210]: Tables 4.4 and 4.5. Top 2-gram V7–I(no 5th): 146 contiguous, 397 with
  non-contiguous, weight 312.7 (p. 208, printed 182); the combined pattern Pre-Dom–V6/4–V7–I(no 5th) weight 67.43, *"the
  most common 4-gram"* by the author's merging of two rows (p. 210, printed 184).
- **Not measured in chapter 4** [FACT, by absence in the pages read]: no recognition or detection test, no comparison
  with the annotated cadences, no held-out data. The chapter's claim is that the most frequent patterns are cadential.

## Coupling facts (mandatory)

- **Assumes upstream** [FACT]: hand-annotated key, mode and modulation per note; instrumental parts given; the lowest
  sounding part taken as the bass of each combination.
- **Hands downstream** [FACT]: ranked lists of harmonic progressions (Roman numerals with missing-member marks).
- **Upper voices are not kept** [FACT, by the definition of `csdc`]: the upper parts enter as a set, so an n-gram
  records the bass line and the harmonies, not the soprano or any inner voice's line.

## Whether the method belongs to the axis — and what its specification could adopt or must argue against

[reading, open to the user]

- **The discovery method is not the axis's.** It finds recurring harmonic progressions; the only voice it keeps
  distinct is the bass. Stock outer-voice patterns need the top voice too (row 32, Sears & Widmer, is where the same
  author adds voice structure to skip-grams). What it discovers — the cadential progression — is the spine's (§1 of
  the derivation).
- **What could be adopted:** the non-contiguous n-gram with a temporal-distance weight and a span limit, as a way of
  finding patterns that skip ornamental events — a technique row 32 already carries. The per-part entropy finding (the
  bass part's scale-degree hierarchy differs from the upper parts') is a fact about Haydn's quartets, not a method.
- **What must be argued against before use:** the bass is the lowest instrumental part, which the author himself says
  is not always the voice; key annotation is by hand.

## ★ Findings, routed and not applied

- **Routed to the stock outer-voice patterns:** the non-contiguous weighting (equation 4.2 and the 6 s span) as a
  candidate detail for whatever row-32-type pattern discovery the axis adopts. Not applied.
- **Routed to the spine (cadence):** chapter 4's ranking, as corpus evidence for the cadential progression's
  frequency in Haydn. Not applied.
- **No falsifier, so no STOP.**

## Centrality

**NOT CENTRAL** [reading, open to the user]. Chapter 4 discovers harmonic progressions with only the bass kept as a
line; it gives no method for outer-voice patterns and no recognition measurement.
**The doubt, stated:** chapters 5 and 6 (cadence classification and prediction with IDyOM) were not read, and
chapter 5 does use the outer parts as features: Figure 5.5's caption (p. 247, read at the page) names its top model
combination as viewpoints of the cello's contour and scale degree, the first violin's scale degree, metric strength
and the vertical interval classes. So the classification of annotated cadences describes each cadence by its bass and
top part — a descriptor of a stock outer-voice pattern, applied to cadences already found by hand. If the axis needs to
name which cadential outer-voice formula a found cadence carries, chapter 5 is the place to read; it was not followed,
by the ruling's lean form.
No second extraction is owed while NOT CENTRAL.

## What this extract does NOT do

It derives no specification statement, amends no document, opens no code, corpus or golden, writes no open-items row,
allocates no decisions-register identity, and does not follow the thesis's references. Nothing was taken from the
compilation's first-pass assessment of this thesis, which was not opened.
