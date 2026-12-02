# EXTRACT — McLeod & Steedman, "HMM-Based Voice Separation of MIDI Performance" — the voice-leading axis's slice, row 26, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ AT THE OBJECT (2026-12-02), IN THE LEAN FORM.** For the voice-leading axis's
> reading slice (`cowork_axis_slice_derivation_2026_12_01.md`, row 26, read at its row in this sitting), in the order
> recorded in `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6. **The lean form** as that section records
> the user's direction of 2026-12-01: the method, its inputs and outputs, its measured results with their test sets,
> quotations checked at the page, no bibliographic forensics unless a specification claim rests on them. Section form
> as row 32's extract. Row 26 is in the order's group 7 (stream separation, admitted by the doubt default), so this
> reading **first records whether the method belongs to the axis at all**.
>
> **The grade.** `docs/research_papers/VoiceSeparation.pdf`, 21 PDF pages (`pdfinfo`). Page 1 gives title, authors
> (University of Edinburgh), abstract and keywords; **no venue and no year are printed on the pages read**. Row 30's paper
> cites it as McLeod and Steedman [2016] (row 30's extract, p. 2) [relayed from that paper; not established here]. Page
> numbers below are the PDF's. **Read at the text layer:** pp. 1–19 up to the references, Tables 1–4 included. **Not
> read:** the references (pp. 19–21); the worked example's state diagram (Figure 3, p. 10) was not traced beyond its
> caption and the prose on pp. 8–9. No page images were needed.

## Identity

Andrew McLeod and Mark Steedman, University of Edinburgh; an author copy. Code announced at a GitHub repository (p. 1);
not opened.

## Claims, labeled

**Task** [FACT, pp. 1–2]: separate MIDI data — including live performance — into strictly monophonic voices, as a
preprocessing step for other retrieval tasks. The authors note that a perceived voice may be polyphonic, and restrict
the definition to monophonic streams for computational use (p. 1).

**Input** [FACT, p. 5]: MIDI notes with pitch number, onset and offset in microseconds. Consecutive notes in one voice
may overlap if the overlap is at most half the first note and ends before the second (eqs. 2–3, p. 5), so no
quantization is needed. The model's equations (pp. 5–7) use no metre, key, spelling or notated voice information.

**Method** [FACT, pp. 5–8]: a hidden Markov model whose state is an ordered list of monophonic voices; notes with equal
onset are observed as one set. A voice's pitch is a weighted average of its last *l* notes (eq. 4, p. 6). A note
added to an existing voice scores by a Gaussian of its distance from that pitch (σp) times a logarithmic gap score with
floor gmin (σg); a note opening a new voice scores a constant snew (eq. 7, p. 7). An order factor halves the score for
each pitch-order crossing against neighbouring voices, so crossings are penalised but allowed (p. 7). Inference is a
Viterbi search with beam *b* and with new voices tried only at pitch-order positions (p. 8); it runs left to right, so
the authors state it can run incrementally (p. 5, p. 18). The number of voices is not fixed in advance (p. 5).

## Measured results, as the paper states them

- **Corpora** [FACT, pp. 9–11]: 15 inventions, 15 sinfonias, the 24 fugues of WTC I and the 24 of WTC II (computer-made
  MIDI, one track per voice "as suggested by the original scores"); the 28 movements of Haydn's String Quartets Op. 1,
  tracks by instrument; 19 live performances of Bach (CrestMusePEDB), separated by hand into voices. Where a gold voice
  held a chord, all but the lowest note were removed by hand (p. 11). The Haydn gold standard "may not be entirely
  correct" because melody moves between instruments (p. 11).
- **Training** [FACT, pp. 13–14]: grid search over five parameters (Table 1); beam 10 in training, 25 in testing. Held
  out by corpus: inventions tested after training on sinfonias and fugues; sinfonias after inventions and fugues; fugues
  after inventions and sinfonias; Haydn by leave-one-quartet-out; live data after training on the computer-made Bach.
  Chosen settings per test set are in Table 2.
- **Measures** [FACT, p. 13]: average voice consistency (Chew & Wu's measure: per hypothesised voice, the share of its
  notes from its majority true voice, averaged) and F-measure on "consecutive in one voice" note-pair links.
- **Results** [FACT, Tables 3–4, pp. 15–16]: average voice consistency against Chew & Wu's reported figures — inventions
  99.30 (99.29), sinfonias 94.30 (93.35), WTC I & II 88.23 (84.39), overall 91.53 (88.98); the fugue and overall gains
  stated significant at the 0.05 level (p. 15), the test not named in the pages read. F-measure against Duane & Pardo's
  program, run by the authors — inventions .99 (.98), sinfonias .97 (.91), WTC I .97 (.92), WTC II .96 (.91), Haydn .79
  (.80), live inventions .97 (.91), live WTC .91 (.82). Chew & Wu treated final chords differently, so the first
  comparison is called "comparable" rather than identical in conditions (pp. 14–15).
- **Errors, by example** [FACT, pp. 17–19]: a voice ending exactly where another begins makes the model shift existing
  voices instead of opening a new one (BWV 886, bar 8); a crossing of two voices that differ clearly in rhythm is missed
  (BWV 849, bar 73); long rests confuse it. The authors propose rhythmic, melodic and harmonic pattern knowledge as the
  remedy (p. 19).

## Coupling facts (mandatory)

- **Assumes upstream** [FACT]: a note list with pitch, onset and offset; nothing from harmony or metre.
- **Hands downstream** [FACT]: a partition of the notes into monophonic voices; the authors say it can "in principle"
  run in real time (p. 5).
- **Stated limits** [FACT, pp. 17–19]: long-range dependencies; crossings; voices that hand over at one instant;
  hand-set probability functions rather than learned ones, for want of data (p. 19).

## Whether the method belongs to the axis — and what its specification could adopt or must argue against

[reading, open to the user]

- **Not the axis's.** It separates voices from a note list; `FRAMEWORK.md` §5's *NOT A LAYER* list places "voice
  separation, for a notated score" at L0 [relayed, as quoted in the derivation; `FRAMEWORK.md` not opened by this
  sitting]. Its distinctive features — tolerance of overlaps and gaps in performed timing, incremental running — serve
  performance input, which a notated score does not present. It decides none of the axis's four named objects.
- **What bears on the axis nonetheless:** its error analysis names rhythm and repeated patterns as what a pitch-and-gap
  model lacks (pp. 17–19). That is the reverse direction of the axis's own concern: voice-leading facts helping to find
  voices. Recorded, not developed.

## ★ Findings, routed and not applied

- **Routed to L0's reading:** an established, held-out-measured voice-separation baseline with public code. Not applied.
- **Cross-paper: row 30's comparison does not rest on matching test sets** [checked at both papers' pages]. Row 30
  states its five test sets "correspond" with this paper's data (row 30's paper, p. 5) and lists 12 fugues of each WTC
  book and 210 Haydn quartet movements; this paper uses all 24 fugues of each book and the 28 movements of Op. 1
  (pp. 9–11). Row 30's "McLeod" column also gives F1 to three decimals (e.g. Haydn .781) where this paper prints two
  (.79). Whether row 30 re-ran this model on its own sets is not stated in either paper's pages read. Routed to row 30's
  extract, as a bound on its headline comparison.
- **Opposite chord reductions in the gold standards:** this paper keeps the lowest note of a chord within a voice
  (p. 11); row 30 keeps the highest (row 30's paper, p. 5). Recorded; no claim of ours rests on it.
- **No falsifier, so no STOP.**

## Centrality

**NOT CENTRAL** [reading, open to the user]. Its method is a voice-separation method for performed or plain note lists,
placed at L0 by the charter for notated scores, and it decides none of the axis's four objects. **The doubt, stated:**
as for row 30 — if the axis ends up producing its own voices, this becomes a baseline the axis must argue against.
No second extraction is owed while NOT CENTRAL.

## What this extract does NOT do

It derives no specification statement, amends no document, opens no code, corpus or golden, writes no open-items row,
allocates no decisions-register identity, and does not follow the paper's references. Nothing was taken from the
compilation's first-pass assessment of this paper, which was not opened.
