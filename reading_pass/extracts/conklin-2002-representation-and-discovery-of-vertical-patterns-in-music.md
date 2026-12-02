# EXTRACT — Conklin, "Representation and Discovery of Vertical Patterns in Music" — the voice-leading axis's slice, row 77, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ AT THE OBJECT (2026-12-02), IN THE LEAN FORM.** For the voice-leading axis's
> reading slice (`cowork_axis_slice_derivation_2026_12_01.md`, row 77, read at its row in this sitting), in the order
> recorded in `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6. **The lean form** as that section records
> the user's direction of 2026-12-01: the method, its inputs and outputs, its measured results with their test sets,
> quotations checked at the page, no bibliographic forensics unless a specification claim rests on them. Section form
> as row 23's extract. Row 77 is in the order's group 2 (part-writing); the derivation admitted it for part-writing and
> the stock outer-voice patterns, so the full lean reading applies.
>
> **The grade.** `docs/research_papers/conklin_2002_icmai_vertical_patterns_music.pdf`, 11 PDF pages (`pdfinfo`),
> numbered 1–11 on the page. Page 1's footnote gives the publication: *Music and Artificial Intelligence: Proc. ICMAI
> 2002*, LNAI 2445, pp. 32–42, Springer-Verlag, 2002. **Read at the text layer:** pp. 1–10 whole up to the references,
> Table 1 in layout order. **Not read:** the references (pp. 10–11). **Not viewed:** Figures 1–4 (score excerpts); the
> text gives the encodings and the claims made about them, and nothing below rests on the images.

## Identity

Darrell Conklin, Computational Biology, ZymoGenetics, Inc., Seattle (p. 1).

## Claims, labeled

**Task** [FACT, pp. 1–2]: discover recurrent patterns across many pieces in both the vertical and horizontal dimensions
of polyphonic music, keeping only statistically significant ones, invariant to transposition.

**Representation** [FACT, pp. 2–4]: notes, simultaneities (objects with one onset) and sequences (objects that do not
overlap), nested recursively. A piece is encoded as simultaneous voice sequences (p. 3), then restructured into a
sequence of simultaneities. Two ways are given: the natural partition (a new object whenever all voices share an onset),
which "will under-partition more complex polyphony" (p. 4); and full expansion (every pitch repeated at every new onset),
which "might over-partition" (p. 4). The method uses expansion, modelled directly or sampled at regular metric points.

**Viewpoints** [FACT, pp. 4–7]: a viewpoint maps an object, in the context of the objects before it, to a feature value;
it cannot look ahead (p. 5). A viewpoint of a note type can be **lifted** to a simultaneity type. The prose says the
lifted viewpoint "represents relations between all objects in a simultaneity and preceding objects in the same voice"
(p. 7); Fig. 3's caption says it "returns a tuple of intervals between all voices" (p. 7). Recorded as worded; the
example of eq. (6) fits the prose (one interval per voice from the preceding beat).

**Discovery** [FACT, p. 6]: a suffix tree enumerates recurrent viewpoint patterns over the corpus; each gets a p-value
(the chance of n or more occurrences in a random corpus of the same size, computed as in the author's earlier work);
"say, < 0.01" is given as the example of significance (p. 6). A *shortest* significant pattern contains no other
significant pattern in the set; shortest ones are the most general and are what Results reports.

## Measured results, as the paper states them

- **Data and setting** [FACT, p. 8]: 185 Bach four-part chorales, expanded, pitch-class interval viewpoint, sampled at
  every quarter-note beat and lifted; "approximately 9000 vertical structures". The quarter note is chosen because for
  the chorales it "corresponds to harmonic rhythm" (p. 7).
- **Counts** [FACT, p. 8]: 32 shortest significant patterns; the set covers 142 of the 185 pieces.
- **Table 1** [FACT, p. 8, layout order]: the top 10, each two lifted four-voice tuples long, with p-value, coverage and
  a harmonic function. Pattern 1 (ii65 − V − I) has p ≈ 0, coverage 36; patterns 1–4 and 7 are ii65 − V − I or its minor
  form; pattern 6 (V45 − V35 − I) has coverage 20; the lowest coverage is 6 (pattern 10). The text calls patterns 1, 2
  and 4 voicings of one formula and 3 and 7 its minor versions (p. 9).
- **What it claims to show** [FACT, p. 8]: instances of pattern 1 carry varied diminution (passing tones, escape tones,
  anticipations, consonant skips), so the method "has succeeded in identifying a deeper structure than is evident in the
  musical surface alone"; expansion and the pitch-class viewpoint were both needed to find it.
- **Not measured** [FACT, by absence, pp. 8–9]: no test of recognising instances in unseen pieces, no comparison with
  another method, no ground truth. Who made the harmonic analysis of the instances in Table 1 is not stated.

## Coupling facts (mandatory)

- **Assumes upstream** [FACT, pp. 3, 9–10]: voices already separated into monophonic lines — named by the author as "a
  shortcoming" of lifted viewpoints, which rules out free-form MIDI (pp. 9–10); a metre to sample on, with the time span
  chosen to match harmonic rhythm (p. 7). Transposition invariance means the discovery itself takes no key [reading];
  the function labels in Table 1 are key-relative and their source is not given.
- **Hands downstream** [FACT, pp. 6, 8]: a set of significant interval patterns, each with p-value and coverage; a
  pattern occurs in a piece if it is contained in the piece's viewpoint sequence (p. 6).
- **Stated limits** [FACT, p. 10]: expansion and sampling "will unavoidably sample accented non-harmonic tones" (a
  suspended note becomes a non-harmonic tone after expansion); the author proposes resolving such tones first, for
  instance by a limited Schenkerian-style reduction that yields one deterministic reduction. Stated as a property, not a limit: the pitch-class
  interval viewpoint "is invariant to interval direction", so a rising and a falling bass match (p. 8).

## Whether the method belongs to the axis — and what its specification could adopt or must argue against

[reading, open to the user]

- **It is the axis's, on two objects:** it encodes part-writing as each voice's motion between successive sampled
  simultaneities, and what it finds in the chorales are, by its abstract, mostly cadential voice-leading formulae (p. 1), the stock patterns of
  the order's group 3. Where a cadence falls stays the spine's (the derivation's row text, §1).
- **Against row 32's encoding** (as row 32's line in the progress file records it: bass-and-top-voice interval types,
  with skips): this one keeps all four voices' motion but has no skips, so it needs expansion and beat sampling to see
  through diminution, and it samples accented non-harmonic tones, which row 18's reduction to core tones is aimed at removing;
  whether row 32's skips do the same is not settled here [reading, from those rows' one-line accounts, their extracts
  not reopened].
- **What could be adopted:** the lifted per-voice interval as one candidate encoding of a voice-leading formula, and
  significance-with-coverage as a way to admit a corpus-found pattern. **What must be argued against before use:** the
  dependence on separated voices, direction-blind intervals, and sampled accented dissonances.

## ★ Findings, routed and not applied

- **Routed to group 3 (stock patterns) and to the part-writing object:** a corpus-discovered list of significant
  four-voice interval patterns in 185 chorales, mostly cadential formulae by the author's abstract; discovery only, no recognition test. Not
  applied.
- **Table 1's order is not by p-value** [checked at the page, layout order]: pattern 7 (4e-05) is listed above patterns
  8–10 (2e-05 each); the other rows follow p-value order; the criterion for "top 10" is not stated.
  Recorded; it changes nothing above.
- **Prose and caption differ on the lifted viewpoint** (p. 7), as recorded under *Viewpoints*. Recorded.
- **No falsifier, so no STOP.**

## Centrality

**NOT CENTRAL** [reading, open to the user]. A discovery method measured by counts and p-values only, with no test of
finding the patterns in new pieces and harmonic labels of unstated origin; close to the grounds recorded for row 32
(measured by one pattern's rank, no instance recognition).
**The doubt, stated:** its encoding keeps all four voices' motion, which row 32's does not, and its result points
at the axis's stock cadential formulae; if the axis comes to need an all-voice encoding of such formulae, this is the
source read so far for it. With rows 14 and 15 also NOT CENTRAL, the part-writing group's three rows yield no central method.
No second extraction is owed while NOT CENTRAL.

## What this extract does NOT do

It derives no specification statement, amends no document, opens no code, corpus or golden, writes no open-items row,
allocates no decisions-register identity, and does not follow the paper's references. Nothing was taken from the
compilation's first-pass assessment of this paper, which was not opened.
