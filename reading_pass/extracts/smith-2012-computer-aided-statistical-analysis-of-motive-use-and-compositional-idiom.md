# EXTRACT — Smith, "Computer Aided Statistical Analysis of Motive Use and Compositional Idiom" — the voice-leading axis's slice, row 76, first pass, AT THE OBJECT, PARTIAL (lean parts only)

> **STATUS: FIRST-PASS EXTRACT, READ AT THE OBJECT (2026-12-02), IN THE LEAN FORM, PARTIAL BY DESIGN.** For the
> voice-leading axis's reading slice (`cowork_axis_slice_derivation_2026_12_01.md`, row 76), in the order recorded in
> `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6, as narrowed by the user's ruling "c" of 2026-12-02.
> Row 76 is in group 3, admitted on the doubt default; the derivation left open, as for row 55, whether finding
> recurring melodic motives is the axis's (the melodic phrase) or the spine's thematic parallelism (L3). This reading
> first records that.
>
> **The grade.** `docs/research_papers/Computer aided statistical analysis of motive use and compositional idiom.pdf`,
> 88 PDF pages (`pdfinfo`); printed page = PDF page − 5 in the body. **Read at the text layer:** PDF pp. 3 (abstract),
> 5 (contents), 6–8 (§1.1's opening), 12–21 (§1.2, §2.1 melodic line reduction, §2.1.1, §2.2 and §2.2.1's opening),
> 32–35's opening (§3.1 choice of repertoire, §3.1.1 melody or figuration). **Not read:** the rest of §1.1, §2.3's four
> applications, all of §3.2's results, §3.3, chapter 4, the appendix; no figure viewed.

## Identity

Peter Anthony Smith, Master of Music (Performance) thesis, Sydney Conservatorium of Music, University of Sydney, 2012
(p. 1).

## Claims, labeled

**Aim** [FACT, p. 3]: a pitch-based data format for logging melodic motives, in which motivically related material is
treated as equivalent, and four statistics over it: the most common motives, an interval transition matrix, a measure
of disjunct against conjunct writing, and a measure of how much motives are reused.

**The input line is reduced by hand** [FACT, pp. 15–16, printed 10–11]: homophonic textures are first reduced to one
melodic line. The author names identifying the melody as *"non-trivial"*, cites Madsen & Widmer's entropy criterion,
and states that the research *"makes no attempt to establish strict guidelines for identifying melodic lines"*,
relying on an educated listener's judgment (p. 16). Every contentious reduction is listed in the appendix (p. 15).

**The reduction's working rules** [FACT, pp. 33–34, printed 28–29]: the pieces were chosen so that the melody sits
mostly in the highest voice, and the top voice is taken as the principal line; a lower voice moving in parallel thirds
or sixths is excluded as harmonic; where two upper voices are both continuous and melodic (an invention-like bar), the
top voice alone is kept and the lower ignored, which the author calls *"an unfortunate concession"* (p. 34); figuration
in the top voice (an inverted pedal) is raised as a problem for what counts as melody (pp. 34–35).

**Representation** [FACT, pp. 17–20, printed 12–15]: rhythm ignored entirely; pitches as staff-position classes
(letter name and octave, accidentals discarded), so a motive keeps its identity under diatonic transposition and mode
change; chromatic passing notes marked by ±0.25 where needed, judged case by case. Motives are interval sequences of up
to six pitches; the author says this length is *"not enough to examine most full themes or phrases"* (p. 17).

**Corpus** [FACT, pp. 32–33, printed 27–28]: the first-movement expositions of twelve major-key piano sonatas, four
each by Mozart, Clementi and Haydn.

## Measured results

- **Not read**, by the lean form: §3.2's frequency tables, transition matrices and the two measures. Whatever they are,
  they describe twelve hand-reduced expositions and compare composers; no result in the pages read is a measurement
  against an annotation or a recognition test [FACT, by the aim and method read].

## Coupling facts (mandatory)

- **Assumes upstream** [FACT]: one melodic line, chosen and reduced by hand; spelled pitches.
- **Hands downstream** [FACT]: counts of short interval patterns and statistics over them.

## Whether the method belongs to the axis — and what its specification could adopt or must argue against

[reading, open to the user]

- **The motive statistics are neither the axis's nor a thematic-parallelism method.** They count short interval
  patterns for style comparison, ignore rhythm, and do not segment or relate themes; the author excludes structural
  division by motives from scope (p. 13).
- **What bears on the axis is the hand reduction**, not the method: §2.1 and §3.1.1 state, for Classical keyboard
  textures, the decisions a melodic-line extraction has to make — the top voice as default, parallel thirds and sixths
  below as harmonic doubling, two continuous upper lines in limited polyphony, figuration in the top voice — and the
  author makes each by judgment, with no algorithm and no measure of agreement.
- **What must be argued against before use:** the top-voice default is a selection criterion for the corpus, stated
  as such, not a finding.

## ★ Findings, routed and not applied

- **Routed to texture / the melodic line (group 6's question, row 21 next):** the list of reduction decisions in §3.1.1
  as a checklist of cases a melody-line rule must decide. Not applied.
- **No falsifier, so no STOP.**

## Centrality

**NOT CENTRAL** [reading, open to the user]. Style statistics over hand-reduced melodies; no method for the axis's
four objects and no measurement against ground truth.
**The doubt, stated:** the appendix lists every contentious reduction in the twelve expositions; if the axis needs
worked cases of melody-versus-figuration decisions in Classical keyboard music, that appendix is a source of examples,
not of a rule. Not read.
No second extraction is owed while NOT CENTRAL.

## What this extract does NOT do

It derives no specification statement, amends no document, opens no code, corpus or golden, writes no open-items row,
allocates no decisions-register identity, and does not follow the thesis's references. Nothing was taken from the
compilation's first-pass assessment of this thesis, which was not opened.
