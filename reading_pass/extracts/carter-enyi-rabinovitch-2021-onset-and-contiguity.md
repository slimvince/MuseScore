# EXTRACT — Carter-Ényì & Rabinovitch, "Onset and Contiguity: Melodic Feature Reduction and Pattern Discovery" — the voice-leading axis's slice, row 18, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ AT THE OBJECT (2026-12-02), IN THE LEAN FORM** (as defined in
> `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6; section form as row 16's extract). Row 18 of
> `cowork_axis_slice_derivation_2026_12_01.md`, read at its row in this sitting.
>
> **The grade.** `docs/research_papers/mto.21.27.4.carterenyi-rabinovitch.pdf`, 21 PDF pages (`pdfinfo`), the *Music
> Theory Online* web article printed to PDF; page 1 gives Volume 27, Number 4, December 2021, DOI 10.30535/mto.27.4.2.
> Citations below are the article's paragraph numbers. **Read at the text layer:** the abstract, [1.1]–[3.5] (method),
> [4.7]–[4.11] (the Bach result only), [5.1]–[5.12] (the Mozart test), [6.1]–[6.4] and [7.1]–[7.4] (limits and
> conclusion). **Not read:** the rest of §4's Bach walk-through, the notes and the references; the music examples were
> not viewed (captions only), as no claim below rests on reading the notation.

## Identity

Aaron Carter-Ényì and Gilad Rabinovitch; *Music Theory Online* 27(4), 2021. Software: ATAVizM (www.atavizm.org), MATLAB.

## Claims, labeled

**Purpose** [FACT, abstract, [1.1]–[2.3]]: reduce a single voice to "core tones" by melodic salience, then find
recurring scale-degree skeletons (n-grams of core tones) that turn out to match galant schemata — without telling the
algorithm which schemata to look for.

**Method** [FACT, [3.1]–[3.4]]: each note earns points for features: onset (metric position, e.g. beats 1 and 3 in
4/4), pitch contour (local maximum/minimum), durational contour, and contiguity — a step (1–2 semitones) away from an
already-scored note in the adjacent window, so stepwise lines "infect" each other with points. Core tones are then
chosen as the highest-scoring note per n-beat window, or by a points threshold, or by a harmonic rhythm implied by
another voice. Patterns: generic interval n-grams (mostly 4-grams) within one piece ranked by prevalence, searched
across several reductions (window sizes; every-other-window skipgrams *of the reduction*); key-finding on candidate
segments then turns interval grams into scale-degree skeletons and removes non-matching ones ([5.9]).

## Measured results, as the paper states them

The parts read give no counts of precision or recall. The tests reproduce three hand analyses, the authors' own selection:
- **Bach, Fugue in C minor BWV 847** [FACT, [4.7], [4.10]]: strong-beat onset alone gives a segmentation that includes
  all eight of Bruhn's (1993) subject statements. Of the key-finders in the MIDI Toolbox, Temperley's was "the only one"
  that found the right key for every statement ([4.8]). Not all eight statements coincide with a Prinner ([4.10]).
- **Mozart, K. 545/i** [FACT, [5.3]–[5.11]]: with onset and contiguity, two-beat and four-beat windows, a skipgram of
  the four-beat reduction, and segment key-finding, the soprano skeleton 6̂–5̂–4̂–3̂ is found eight times, matching
  Gjerdingen's (2007) eight Prinners in number and location; a separate interval gram finds only the two Meyers. The
  accompaniment was not analysed (so the Prinner's bass 4̂–3̂–2̂–1̂ is not used). The window sizes and features were
  set per passage as the text describes.
- **Kirnberger, flute sonata** [FACT, [6.1]–[6.3]]: one of two Prinners found; the second, whose harmonic rhythm
  changes inside the schema, is not, because the windows are uniform.

## Coupling facts (mandatory)

- **Assumes upstream** [FACT, [3.5]]: symbolic data **already separated into voices**; known meter (at least duple vs
  triple); key, found per segment by a key-finder.
- **Hands downstream** [FACT]: per voice, a core-tone reduction and located instances of recurring scale-degree
  skeletons (intra-piece).
- **Stated limits** [FACT, [5.9], [6.3]–[6.4]]: single-voice only — schemata are contrapuntal, and adding the bass or
  harmonic rhythm is proposed, not built; uniform windows miss patterns with uneven harmonic rhythm; skipping between
  window sizes is untested for false positives.

## What the voice-leading axis's detail specification could adopt, adapt, or must argue against

[reading, open to the user]

- **Could adopt, for the stock patterns:** the two-step shape — reduce each voice to core tones by metric position and
  stepwise contiguity, then match scale-degree skeletons — and the use of recurrence within the piece to choose between
  rival reductions ([7.2]). Like row 17's chapter 3 schema classifier, it outputs instances located in a piece; unlike
  it, it reports no precision, only agreement with an expert's locations on chosen pieces.
- **Must argue against, or bound:** the parameters were fitted passage by passage to reproduce known analyses, so the
  results show the method *can* reproduce them, not how often it would without the answer in hand. It needs voices as
  input (the axis's own problem) and uses only the top voice; the outer-voice pairing that defines most stock patterns
  is left to future work.

## ★ Findings, routed and not applied

- **Selection on the answer** [reading, from [4.8], [5.3]–[5.9]]: window sizes, features and the key-finder were
  chosen per case so as to reproduce the expert analyses; no held-out piece. Routed to measurement design.
- **Relation to rows 32 and 164** [reading]: the paper ([2.3]) contrasts its skip-grams over a reduction with
  surface skip-grams sampled at regular intervals — the latter is the Sears skip-gram line (rows 32, 164).
- **No falsifier, so no STOP.**

## Centrality

**CENTRAL** [reading, open to the user]. Of the rows read so far, it and row 17's chapter 3 are the two that locate
stock-pattern instances in a piece, and this one's two steps could carry load for the stock patterns. **The doubt, stated:** its evidence is
replication of three chosen analyses with per-case settings and no error counts, and it handles one voice. A second
independent extraction is owed under the commission's §4 — or the user may judge it unnecessary under the lean
direction.

## What this extract does NOT do

It derives no specification statement, amends no document, opens no code (ATAVizM included), corpus or golden, writes
no open-items row, allocates no decisions-register identity, and does not follow the paper's references.
