# EXTRACT — Madsen & Widmer, "Separating voices in MIDI" — the voice-leading axis's slice, row 23, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ AT THE OBJECT (2026-12-02), IN THE LEAN FORM.** For the voice-leading axis's
> reading slice (`cowork_axis_slice_derivation_2026_12_01.md`, row 23, read at its row in this sitting), in the order
> recorded in `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6. **The lean form** as that section records
> the user's direction of 2026-12-01: the method, its inputs and outputs, its measured results with their test sets,
> quotations checked at the page, no bibliographic forensics unless a specification claim rests on them. Section form
> as row 32's extract. Row 23 is in the order's group 7 (stream separation, admitted by the doubt default), so this
> reading **first records whether the method belongs to the axis at all**.
>
> **The grade.** `docs/research_papers/000163.pdf`, 4 PDF pages (`pdfinfo`). Page 1 carries title, authors and the
> notice "© 2006 University of Victoria"; the venue is not named on the page. ISMIR 2006 is the record's attribution
> (the standing file §6, from `docs/research_papers/README.md`) [relayed]. **Read at the text layer:** pp. 1–4 whole up
> to the references, Table 1 included. **Not read:** the references (p. 4). No page images were needed.

## Identity

Søren Tjagvad Madsen (Austrian Research Institute for Artificial Intelligence) and Gerhard Widmer (Johannes Kepler
University Linz).

## Claims, labeled

**Task and purpose** [FACT, p. 1]: convert MIDI events into "logical voices", left to right, so that it can run on
real-time input; intended "for online analysis of performed music" (p. 1).

**Input** [FACT, pp. 1–2]: MIDI note events. Notes whose onsets lie within 35 ms form one onset group; a sounding note
counts as occupying its voice at a group if it has not ended 80 ms after the group's start.

**Method** [FACT, p. 2]: two hard requirements — each note in exactly one voice; no overlapping notes in a voice — and
three preferences, after Temperley's rules: minimise leaps, minimise the number of voices, minimise rests within a voice
(end a voice rather than rest long). Voice crossing is allowed but costs more than the shortest path. For each group,
every way of opening and closing voices and assigning notes is costed (open, close, rest per second, and a leap
function), with a lookahead of the next groups (three in the experiments) and branch-and-bound pruning; the cheapest
choice for the current group is applied. The number of voices is decided as it goes.

**Added heuristics** [FACT, pp. 3–4]: recombining ended voices with later-starting ones (a post-process; the authors
doubt it holds outside this data, p. 3); a leap cost with a small squared term, d + 0.05d²; adding 1/20 of the leap from
the note before last, so voices that meet in unison part again without crossing; a pattern-matching preference for a
choice whose last five intervals already occur in an existing voice, exact pitch, no duration (p. 3); and, briefly,
preferring voices that cross an even number of times (p. 4).

## Measured results, as the paper states them

- **Data** [FACT, p. 2]: the 15 two-part and 15 three-part inventions and the 48 fugues of the Well-Tempered Clavier
  (the "chewBach" set used by Chew and Wu), MIDI with one voice per track as the ground truth. Separation stops where a
  ground-truth voice becomes non-monophonic, as in Chew and Wu (p. 3).
- **Measures** [FACT, pp. 2–3]: soundness, the share of adjacent ground-truth note pairs put in the same voice; and
  completeness, said to be comparable to Chew and Wu's average voice consistency. 70,874 transitions were scored
  (p. 3).
- **Results** [FACT, Table 1, p. 3]: six experiments, each adding one change, on the same data. Soundness rises from
  94.25 % to 97.58 %; completeness ranges 66.70 % to 73.76 %, highest in experiment 3. The voices found per file run from
  2 to 24 against 2 to 5 true voices (p. 3, experiment 1). Pattern matching gives "only a small improvement" (p. 3).
- **Parameter search on the same data** [FACT, p. 4]: an evolutionary search gives soundness 97.60 % with completeness
  71.13 %, or completeness at least 79.68 % with soundness 94.62 %; the even-crossing preference reaches completeness
  81.70 % at soundness 94.73 %. The authors name "the danger of overfitting" (p. 3).
- **Their own comparison** [FACT, p. 4]: on completeness, Chew and Wu's reported 88.98 % is "clearly ahead".

## Coupling facts (mandatory)

- **Assumes upstream** [FACT]: MIDI note events with onset, offset and pitch; nothing from harmony or metre. The
  authors name beat tracking as a possible aid to grouping onsets in performed input (p. 4).
- **Hands downstream** [FACT]: a partition of the notes into monophonic voices, produced left to right.
- **Stated limits** [FACT, pp. 3–4]: notes of equal pitch and duration in one group cannot be told apart (78 cases);
  a voice ending while another leaps to its pitch makes the algorithm end the wrong one; pitch proximity "is not
  enough"; no systematic error categorisation yet (p. 4).

## Whether the method belongs to the axis — and what its specification could adopt or must argue against

[reading, open to the user]

- **Not the axis's.** It separates voices from MIDI notes, the task `FRAMEWORK.md` §5's *NOT A LAYER* list places at L0
  for a notated score [relayed, as quoted in the derivation; `FRAMEWORK.md` not opened by this sitting]. It decides none
  of the axis's four named objects.
- **Implied polyphony, as far as the pages go:** the paper states the pitch-proximity principle that makes one line of
  alternating notes heard as two (p. 1, Figure 1) and says the algorithm can show "the border between single melody and
  pseudo-polyphony" (p. 4). **No measurement of that is given**, and the data's ground truth is the notated voices, so
  the pages offer no tested method for recovering several lines from one notated line.
- **The error analysis points the same way as row 26's:** pattern repetition and "good continuation" are named as what
  pitch proximity lacks (pp. 3–4). Recorded, not developed.

## ★ Findings, routed and not applied

- **Routed to L0's reading:** an early cost-based voice-separation method. On the same 78 Bach pieces, row 26
  reports average voice consistency of 91.53 % overall against this paper's best completeness of 81.70 %, measures
  the authors of both papers call comparable; row 30's test sets only overlap this data. So it reads as a historical
  reference rather than a candidate [reading]. Not applied.
- **Selection and test on the same data** [FACT, pp. 3–4]: every experiment and the parameter search are tuned and
  reported on the one data set; there is no held-out test. Its figures are not to be read as generalisation.
- **Row 26's remark checked** [checked at both]: row 26 says this paper's completeness is "substantially lower" than
  Chew and Wu's voice consistency on the same data and that the authors call the two measures comparable (row 26's
  paper, pp. 3–4). This paper's p. 3 and p. 4 bear that out.
- **No falsifier, so no STOP.**

## Centrality

**NOT CENTRAL** [reading, open to the user]. A voice-separation method placed at L0 by the charter, measured only on the
data it was tuned on, and below row 26 on the comparable measure. **The doubt, stated:** of the three group-7 rows read so far (30, 26, 23)
it is the only one that names pseudo-polyphony, but it measures nothing about it; if no later row in the group gives a tested method for
implied polyphony, that topic is left without a method from this slice. No second extraction is owed while NOT CENTRAL.

## What this extract does NOT do

It derives no specification statement, amends no document, opens no code, corpus or golden, writes no open-items row,
allocates no decisions-register identity, and does not follow the paper's references. Nothing was taken from the
compilation's first-pass assessment of this paper, which was not opened.
