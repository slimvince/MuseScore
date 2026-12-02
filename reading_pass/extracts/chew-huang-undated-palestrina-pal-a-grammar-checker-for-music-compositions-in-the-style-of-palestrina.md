# EXTRACT — Chew (project leader), with Huang, "Palestrina Pal: A Grammar Checker for Music Compositions in the Style of Palestrina" — the voice-leading axis's slice, row 14, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ AT THE OBJECT (2026-12-02), IN THE LEAN FORM.** For the voice-leading axis's
> reading slice (`cowork_axis_slice_derivation_2026_12_01.md`, row 14, read at its row in this sitting), in the order
> recorded in `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6. **The lean form** as that section records
> the user's direction of 2026-12-01: the method, its inputs and outputs, its measured results with their test sets,
> quotations checked at the page, no bibliographic forensics unless a specification claim rests on them. Section form
> as row 23's extract. Row 14 is in the order's group 2 (part-writing), one of the axis's own named objects, so the full
> lean reading applies, not the L0 check used for the stream-separation comparators.
>
> **The grade.** `docs/research_papers/palestrina_nsf8.pdf`, 6 PDF pages (`pdfinfo`), printed page numbers 341–346, so
> it is part of a larger compiled volume; the volume, its year and the venue are not printed on these pages. A project
> report of the Integrated Media Systems Center (IMSC), USC, as the record names it. Written after 20 November 2003 (the
> demonstration date it reports, p. 4) and before ICMC 2004 (a paper "in preparation" for it, p. 5) [reading]. **Read
> at the text layer:** pp. 1–6 whole, the references included. **Not viewed:** Figures 1–4 (a score, two screenshots of
> the program, and a hand analysis); the text states what Figures 2 and 4 show, and nothing below rests on the images.

## Identity

Project leader Prof. Elaine Chew (Industrial Systems Engineering); undergraduate students printed as "Anna Huang, Cheng
Zhi" (p. 1). The planned conference paper names its authors as Huang, Cheng-Zhi Anna and Chew, Elaine (p. 5).

## Claims, labeled

**Goal** [FACT, p. 1]: algorithms and a user interface for "an automatic grammar checker" for compositions in the
Palestrina style, so that rule checking, "a tedious task", is automated and composers can attend to aesthetics.

**Input** [FACT, pp. 1, 4]: the score in GUIDO notation, one bracketed note sequence per voice (the example of p. 1 is
four sequences for measure 47 of *Sicut Cervus*), imported from a text file or entered on an on-screen keyboard. The
user assigns each voice a range (soprano, alto, tenor or bass) and picks which rules to check (pp. 4–5).

**Method** [FACT, pp. 2–3]: one algorithm per rule; the checking "mimics how composers might actually proofread their
work, scanning it for rule violations" (p. 2). The rules are taken from Benjamin, *The Craft of Modal Counterpoint*
(1979) (reference [1], p. 6) and grouped as:
- **Harmonic:** perfect parallels (fifths, octaves, unisons); fifths and octaves approached by leaps in the same
  direction or by contrary motion; and four dissonance treatments, each defined by note value, metric position and
  approach and resolution — the suspension (consonant preparation, a half-note dissonance on the same pitch on a strong
  beat, resolution down by step to a consonance), the neighbour note, the passing tone and the anticipation (p. 2).
- **Melodic:** voice ranges; the permitted leaps (m2, M2, m3, M3, P4, P5, m6 ascending only, P8 rare); leaps to be
  compensated by motion in the opposite direction (p. 2).
- **Rhythmic:** permitted note values, which values may be dotted, and where dotted values may begin (p. 3).

On these six pages no algorithm is given beyond the rule statements: how a dissonance is found, how strong and weak beats are fixed, and
how a dissonance is matched to one of the four treatments are not described.

**Output** [FACT, p. 5]: "All errors are highlighted and color-coded", by group (pink harmonic, yellow melodic, green
rhythmic); the user edits notes in text fields to correct them.

## Measured results, as the paper states them

- **None.** One demonstration is reported: *Sicut Cervus* given as input yields no errors, "As expected", agreeing with
  a hand analysis of its dissonance treatments (p. 3). A modified *Sicut Cervus* is shown with a hand analysis
  (Figures 3–4, p. 5); the text gives no count of errors found or missed. A working prototype was demonstrated on
  20 November 2003 (p. 4).
- **Authors' own claims** [FACT, pp. 5–6]: "As far as we know, this is the first such system" for evaluating Palestrina-
  style compositions (p. 5); planned work is secondary rules, suggested corrections and user studies, and early contact
  with music faculty "has met with some resistance" (p. 6).

## Coupling facts (mandatory)

- **Assumes upstream** [FACT, pp. 1–3]: voices already separated (one sequence per voice), notated note values, and a
  metre in which strong and weak beats are known (the dissonance and dotted-value rules are stated by beat position).
  On these pages, nothing from harmony or key is named as input.
- **Hands downstream** [FACT, p. 5]: a set of flagged notes, each tagged with the rule group it violates. The pages describe
  output for violations only; whether the program records which treatment a passing dissonance matched is not stated.
- **Stated limits** [FACT]: none stated beyond the plans of p. 6.

## Whether the method belongs to the axis — and what its specification could adopt or must argue against

[reading, open to the user]

- **It is the axis's object, read in reverse.** The rules are part-writing rules for one style; the program checks a
  composition against them. The analyzer's task is inference on finished scores, where such a rule set could serve as
  a style-fit cue or as the definitions by which a dissonance is classed (suspension, neighbour, passing tone,
  anticipation), not as an error report.
- **What could be adopted is the rule catalogue, and its source is the textbook,** Benjamin (1979), not this report;
  the report adds no measured method for applying it.

## ★ Findings, routed and not applied

- **Routed to the part-writing object:** a rule list for Palestrina-style counterpoint in three groups, with
  dissonance treatments defined by note value, metric position and stepwise approach and resolution; the primary
  source is Benjamin (1979). Not applied.
- **No measurement** [FACT]: one positive example and one shown but uncounted modified example; these pages carry no
  figure a specification could take.
- **No falsifier, so no STOP.**

## Centrality

**NOT CENTRAL** [reading, open to the user]. A project report of a rule checker with its rules taken from a textbook,
no algorithm beyond the rule statements, and no measured result. **The doubt, stated:** it is the first of the
part-writing group's three rows to be read, and it gives that group's rules for one style as an operational list; if the axis's part-writing object is
to rest on a rule catalogue, the catalogue's source (Benjamin 1979, not held) is what would be read, not this report.
No second extraction is owed while NOT CENTRAL.

## What this extract does NOT do

It derives no specification statement, amends no document, opens no code, corpus or golden, writes no open-items row,
allocates no decisions-register identity, and does not follow the paper's references. Nothing was taken from the
compilation's first-pass assessment of this paper, which was not opened.
