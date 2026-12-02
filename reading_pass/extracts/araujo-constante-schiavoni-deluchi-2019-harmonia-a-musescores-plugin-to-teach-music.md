# EXTRACT — Araújo, Constante, Schiavoni & Deluchi, "Harmonia: a MuseScore's plugin to teach music" — the voice-leading axis's slice, row 15, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ AT THE OBJECT (2026-12-02), IN THE LEAN FORM.** For the voice-leading axis's
> reading slice (`cowork_axis_slice_derivation_2026_12_01.md`, row 15, read at its row in this sitting), in the order
> recorded in `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6. **The lean form** as that section records
> the user's direction of 2026-12-01: the method, its inputs and outputs, its measured results with their test sets,
> quotations checked at the page, no bibliographic forensics unless a specification claim rests on them. Section form
> as row 23's extract. Row 15 is in the order's group 2 (part-writing), one of the axis's own named objects, so the full
> lean reading applies.
>
> **The grade.** `docs/research_papers/10447-1742-8409-1-10-20200408.pdf`, 3 PDF pages (`pdfinfo`); the running footer
> reads "17th Brazilian Symposium on Computer Music - SBCM 2019", printed page numbers 201–203. A short paper of two
> pages of text and one of references. **Read at the text layer:** pp. 1–3 whole, the references included. **Not
> viewed:** Figure 1 (a screenshot of the plugin's settings); the text describes its three areas, and nothing below
> rests on the image.

## Identity

João Teixeira Araújo, Rogério Tavares Constante, Flávio Luiz Schiavoni and Octávio Deluchi, Arts Lab in Interfaces,
Computers, and Everything Else (ALICE), Federal University of São João del-Rei (UFSJ), Brazil (p. 1).

## Claims, labeled

**Goal** [FACT, p. 1]: an open-source MuseScore plugin "focused on teaching musical analysis and automatic
verification of scores based in harmony predefined rules" (abstract).

**What it checks** [FACT, pp. 1–2]: five categories, taken from the authors' criteria for a harmony-checking tool
(p. 1) — voice leading (parallel octaves and fifths, other parallel intervals, all voices in the same direction, hidden
octaves and fifths, overlapping, cross relation, unison, tendency tones); dissonance treatment (suspension and passing
note patterns, the bass in second-inversion chords); melodic construction (augmented and diminished intervals, leaps,
contour by focal point, variety, range); texture (spacing, vocal range); and chord structure ("folding and omission of
notes", p. 1; "folding" read as doubling [reading]).

**Configuration and output** [FACT, p. 2]: the user picks the category and the parameters to check, and global
parameters "such as the key to be checked"; the configuration can be saved to a file. After parsing, the plugin lists
the issues by type with bar and voice; clicking one turns the notes concerned red, and the list updates as the score is
corrected.

**Method** [FACT, by absence, pp. 1–3]: not described. How voices are taken from the score, how chords and their
doublings are identified, and how a dissonance is found and matched to a pattern are not stated on these pages.

**Survey of existing tools** [FACT, pp. 1–2]: no Moodle plugin fitted the criteria; of more than 70 MuseScore plugins,
two did, among them "Check Harmony Rules", which checks three voice-leading and two melodic aspects; of eight music
programs, Pizzicato Composition Pro fitted, with nine aspects across four categories.

## Measured results, as the paper states them

- **None.** No evaluation, test set, user study or error count is reported on these pages.

## Coupling facts (mandatory)

- **Assumes upstream** [FACT, p. 2]: part-writing exercises written in MuseScore, and a key given by the user as a
  global parameter. How voices and chords are obtained is not stated (the Method claim above).
- **Hands downstream** [FACT, p. 2]: a list of rule violations located by bar and voice, shown on the score.
- **Stated limits** [FACT, p. 2]: the authors say a tool fixed to one standard "can be useful in a limited field of
  pedagogical approaches", and it is made configurable to fit various approaches; and the software "verifies only a portion of the issues dealt
  with in the study of harmony".

## Whether the method belongs to the axis — and what its specification could adopt or must argue against

[reading, open to the user]

- **The axis's object, read in reverse, as with row 14:** it checks student part-writing against configurable rules;
  the analyzer infers from finished scores.
- **On these pages, nothing adoptable beyond a criteria list.** The five categories and their items are a checklist of part-writing
  rules; the pages tie them to no source, naming Schoenberg's *Harmonia* and Kostka & Payne's *Tonal Harmony* only as
  examples of authors whose approaches differ (p. 2). No method, parameter or result is given that a specification could take.
- **The host application is ours.** It runs inside MuseScore, and it names a second MuseScore plugin of the same kind
  (Check Harmony Rules). Recorded as a lead, not followed.

## ★ Findings, routed and not applied

- **Routed to the part-writing object:** a five-category checklist of part-writing rules (above). Not applied.
- **A lead, not followed:** the MuseScore plugin "Check Harmony Rules" (p. 1) and Pizzicato Composition Pro (p. 2), as
  existing rule checkers.
- **No falsifier, so no STOP.**

## Centrality

**NOT CENTRAL** [reading, open to the user]. A three-page tool presentation with no method described and no
measurement. **The doubt, stated:** none of substance; it is the weaker of the two rule-checker rows (14 and 15) read
in this group. No second extraction is owed while NOT CENTRAL.

## What this extract does NOT do

It derives no specification statement, amends no document, opens no code, corpus or golden, writes no open-items row,
allocates no decisions-register identity, and does not follow the paper's references or the plugins it names. Nothing
was taken from the compilation's first-pass assessment of this paper, which was not opened.
