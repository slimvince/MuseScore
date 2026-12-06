# Ratification surface 3 of the voice-leading axis act — the stock outer-voice patterns (§7 and §8 of the axis file), 2026-12-06

> **STATUS: DECISION SURFACE, CHECKED BY ITS WRITER (§8), NOT YET RULED.** Cowork, 2026-12-06 (Stockholm), the sitting
> booted on `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_twenty_eight.md`. It asks nothing;
> the questions are put one per turn after it has been delivered. **No act of this sitting is a commit.**

---

## 1. What this surface covers, and what was read for it

**The file.** `cowork_derived_specification_voice_leading_axis_2026_12_02.md`, at the repository root, called *the axis
file* below: the detail specification of the voice-leading axis, the part of the analysis that runs beside the harmonic
layers L0 to L3. Its shape (§2) was ratified on surface 1 and its accepted melodic phrase (§5 with §6) on surface 2,
both earlier today.

**This surface: the stock outer-voice patterns**, the object that finds the eighteenth-century bass-and-melody formulas
(the Prinner and the Romanesca are examples) in the music. In the axis file it is §7 (six statements, SP-1 to SP-6, and
a closing part *What this section leaves open*) with §8 (its comparison with the outgoing design documents, C-11 to
C-19).

**What each statement does, in one line each** (the full text is in the axis file at the statement):
- **SP-1** — the two outer lines are taken from L1's highest and lowest sounding pitch in each slice, not from two
  notated voices; the notated voice of each note is carried beside it. The two notated voices are a recorded rival.
- **SP-2** — each outer line is reduced to one structural tone per window. A note earns 1 point if its onset is at the
  bar level or the level next below it, and 1 point for each step-neighbour (1 or 2 semitones away) in the window just
  before or after that already holds an onset point (the method of row 18, Carter-Ényì and Rabinovitch 2021). The note
  with the most points in a window is its structural tone. The windows are the spans of L2's principal reading; fixed
  windows (one per metric class-1 unit, and one per bar) are published as rival reductions. Every value is provisional.
- **SP-3** — each structural tone gets its scale degree from its spelled pitch and L2's tonality for its span, under
  L2's principal reading and each rival reading; the axis infers no tonality.
- **SP-4** — a pattern is found where, over consecutive windows, both lines' structural tones have exactly the degrees a
  declared catalogue entry gives, stage by stage. A match in one line only, and a match over every second window, are
  published as rivals. Overlapping matches are all published. Tolerant matching is a bounded gap.
- **SP-5** — each match carries, as its mass, an equal share among the matches overlapping it, marked as a stand-in
  and not a probability. Row 17's trained classifier (Finkensiep 2023) and the proto-voice parser are recorded rivals.
- **SP-6** — nothing else enters the baseline (the melodic phrase's facts, L3's phrase ends, cadences and catalog
  matches, L2's chord-tone assignment, row 18's two contour features, the notated-voice rival); each may enter only if a
  held-out measurement repays it, and a term from L3 only if it closes no cycle. A held expert annotation (the DCML
  schema annotations of the Mozart sonatas) is named for the measurement.
- **The closing part** — open question 5 (the axis's catalogue and L3's catalog of named progressions) and open
  question 3 (which lines are the outer lines).

**What this sitting read** [checked]: the axis file's banner, §0, §1, shape statement 5, §3, §4, §7 and §8; the ruling
record its part cites, the outer-lines record (`records/cowork/rulings/cowork_rulings_2026_12_02_outer_lines_surface_sitting.md`,
Ruling 1 "A"); and, at the lines this surface quotes: the catalog-key record
(`records/cowork/rulings/cowork_rulings_2026_11_06_l3_catalog_key_sitting.md`, Ruling 1), `FRAMEWORK.md` (L3's
*Consumes* and *Publishes*; the second-axis section), `DECISIONS.md` (D-389, D-406, D-408, D-410, D-507),
`cowork_progression_schema_dictionary.md` (§2, D-408's home) and `cowork_progression_schema_design.md` (§6, D7, D-507's
home) by search, the L3 specification by search for *catalog* and *named progression*, and row 18's paper at [3.1] to
[3.5] and [5.3] (text layer). The other papers were not re-read: their claims were read at the page at the derivation,
and §4 of the axis file records those comparisons.

---

## 2. What your rulings already fixed — confirmed against their words

### SP-1 and open question 3 — your ruling "A"

**The ruling.** Ruling 1 ("A") of the outer-lines record: at the baseline the two outer lines are built *"from L1's
highest and lowest sounding pitch per slice, as SP-1 states"*; the two notated voices are the recorded rival, *"admitted
only by a held-out measurement (SP-6)"*; shape statement 3 reworded to admit such a line.

**Confirmed** [checked at each place]. SP-1 states exactly this, carries the notated voice of each note beside it as a
fact, and names the rival as admitted only by SP-6's measurement; SP-6 lists the notated-voice rival among its candidate
terms; shape statement 5 as ratified on surface 1 already receives these lines; open question 3 and §7's closing part
record the ruling; §8 C-12 records the conflict and how it was resolved.

### §8, the comparison — a record, not statements

§8 compares §7 with the outgoing design documents (C-11 to C-19). It states no rule of its own: what it found to add was
written into §7 (C-13 and C-14 into SP-6, C-17 into SP-4 and §3) and is ratified with those statements, or is carried for
you (C-11, C-18; §4 below). So §8 is confirmed as the record of the comparison, with one staleness fix below, and is not
put as a question [reading, yours to correct].

### Fixes, shown and not asked (your rule of 2026-09-22)

Each keeps the former wording beside it.

*Staleness.*
1. §7's closing part, first bullet, says the catalogue question *"is not settled by the record read [UNSETTLED]"*. It
   gains: *"(since answered from the record at §8 C-17, subject to the user; put on surface 3 of the ratification
   act)"*.
2. §8's closing paragraph begins *"What the comparison leaves for the user: open question 3, with the conflict of C-12
   inside it."* It gains: *"(answered by Ruling 1 ("A") of the outer-lines record)"*.

*Words the file's own reserved-word rule forbids* (its §0: the rule *"binds the whole file"*; `CLAUDE.md`'s convention
reserves bare *tie* for the notated tie, *rest* for the silence, *part* for a musical part). Meaning unchanged.
3. SP-1, *Premise*: *"absorbs part of the first"* becomes *"absorbs some of the first"*.
4. SP-2, *Statement*: *"notes tied at the most points"* becomes *"notes sharing the most points"*; *"and the rest as
   rival structural tones"* becomes *"and the others as rival structural tones"*; *"the tie rule;"* becomes *"the
   tie-break rule;"*.
5. SP-2, *Defense*: *"The tie: row 18 names a case where two notes would tie and gives no rule"* becomes *"The
   tie-break: row 18 names a case where two notes would reach the same points and gives no rule"* (the page says the
   notes *"would have tied"*, [5.3]; the sense is kept).
6. SP-6, *Premise*: *"helps only in a part of the repertoire"* becomes *"helps only in a portion of the repertoire"*.

---

## 3. What no ruling has fixed — put with its defense

The defense of each statement is in the axis file at the statement, every load-bearing claim labelled (FACT read at the
paper's page, FACT from the first extract, RULED, or CONJECTURE for the file's own reasoning). Here: the substance, what
this surface found at the objects, and what ratifying would settle.

### Open question 5 — one catalogue or two (§3 item 5; SP-4's addition from §8 C-17)

**What the file says.** Two catalogues: the catalog of named progressions, which L3 reads, keeps each pattern's chord
half, as it does now; the axis's declared catalogue holds the pattern's outer-line half; a pattern held by both carries
one entry identity in both, so its two halves can be combined. The file wrote this as answered from the record, subject
to you saying otherwise, and the outer-lines record carried it the same way; it has not been ruled.

**Tested against the record first** [checked at each object]:
- **D-408**, LIVE, ratified by you 2026-08-03: *"Voice-leading is a DIFFERENT DIMENSION and is not held in the harmonic
  vocabulary"* (its `DECISIONS.md` row); at its home the voice-leading is *"held elsewhere (a future voice-leading layer,
  or a separate voice-leading vocabulary)"* and the two are *"combined when the complete schema is recognised"*
  (`cowork_progression_schema_dictionary.md` §2). One catalogue holding both halves would reverse it.
- **D-507**, LIVE: an entry defined by its lines is recognised by its chords alone with a *chords-only* mark; at its
  home, D7, the mark *"retires per entry when the voice-leading layer supplies the other half"*
  (`cowork_progression_schema_design.md` §6). Two catalogues with no link between their entries would leave the mark
  nothing to retire against, and give one pattern two independent names (#6).
- `FRAMEWORK.md`: L3 reads *"the catalog of named progressions"* and the axis reads *"a declared catalogue of the stock
  outer-voice patterns"*, each *"as fixed reference knowledge"* — two named catalogues already.

So the record leaves no real choice: the answer is the derivation, and what is asked is whether you ratify it.

**Found while testing, not asked:** the L3 specification carries no statement of its own for the catalog matches. A
search of `cowork_derived_specification_l3_2026_11_08.md` for *catalog* and for *named progression* finds only the
chord-suggestion tool's boundary statement and a list of notes; the matches are stated in `FRAMEWORK.md`'s L3
*Publishes* line [checked by those two searches]. It does not change the derivation above. Recorded in §4.

**What ratifying it settles.** The axis's catalogue holds outer lines only, and every pattern both sides know shares one
entry identity. It settles nothing about which entries the catalogue holds (§4).

### SP-2 and SP-3 — the reduction and the scale degrees

**Their defense, in short.** Row 18's method reduces a line by points for metric position and stepwise neighbours, and
its authors found onset and contiguity *"most effective for common-practice music"* [3.1]. Its stated failure is
uniformly sized windows, and its authors' own remedy is a reduction that follows the harmonic rhythm of other voices
[6.3]–[6.4]; L2 publishes that segmentation, so the windows are L2's spans, the fixed windows kept as rivals because the
authors let recurrence choose among several reductions. The points are salience, not chord-tone status, so this is not
L2's chord-tone assignment computed again. SP-3 reads L2's tonality instead of running a key-finder, because L2
publishes tonality per span and the axis re-derives none of the spine's facts; the degree comes from the spelling, not
from an integer pitch. Every value is provisional and unestablished until fitted under the fit gates on this project's
material (#19, #20, #9).

**Found at the statement: SP-2 does not say which window a held note belongs to.** The windows are L2's spans, and a
note of an outer line often begins in one span and is still sounding in the next: a line that holds its tone while the
other line moves to the next chord. SP-2 chooses the most-pointed note *"in each window"* and says *"A window in which
the line sounds no note has no structural tone"*, but never says whether a held note is in the window it sounds into, nor
which windows are *"immediately before or after"* it for its contiguity point. Row 18's page does not settle it: it
speaks of notes that *"occur within the window"* and does not say how a held note is placed [checked: [3.4], [5.3], text
layer]. So as written the reduction cannot be computed at such a window, and SP-2's falsifier, a CODE falsifier, has
nothing to test there.

The alternatives:
- **(a) A held note belongs to every window it sounds in.** Completing sentence, added after *"A window in which the line
  sounds no note has no structural tone."*: *"A note belongs to every window in which it sounds and carries the same
  points in each; for its own contiguity point, the windows adjacent to it are the one before the first window it
  belongs to and the one after the last (a provisional rule) [CONJECTURE — row 18, [3.4] and [5.3], does not say how a
  held note is placed]."*
- **(b) A note belongs only to the window its onset falls in.** The sentence on an empty window would then read *"A
  window in which no note of the line begins has no structural tone."*
- **(c) Leave it unsaid.** The statement stays incomplete.

**Recommended: (a).** Towards the objective: holding a tone while the other line moves is one of the commonest ways a
stock pattern's line keeps its degree across a chord change; under (b) that window has no structural tone, so SP-4's
exact match fails at that stage and the pattern is missed — the false-negative path SP-4 already names (*"a stage
spread over two of L2's spans"*), made certain where it need not be. (a) can also choose a held tone where an analyst
would choose a later one; that is a precision question measurement design can test, and (b) would make it untestable.
Towards the principles: (a) keeps evidence that exists (#12), agrees with SP-2's own word *"sounds"*, and (c) leaves a
specification that cannot be compared with code (#10). Meta level: it acts on the analysis's specification, one
sentence. It is the file's own reasoning [CONJECTURE]; the paper does not settle it.

**What ratifying them settles.** How each outer line is reduced at the baseline, and that scale degrees are read off
L2's tonality under every reading L2 publishes, every value provisional and unestablished until fitted.

### SP-4, SP-5, SP-6 and the closing part — matching, mass and the candidate terms

**Their defense, in short.** Row 18 reduces and then matches scale-degree skeletons but stays single-voice, and says
stock patterns are contrapuntal and need vertical considerations; row 17's prototypes are two voices, one note per
voice per stage, and its study is restricted to two-voiced variants. Matching both lines, one window per stage, is this
file's extension of the two [CONJECTURE]. A one-line match is evidence (row 18 found all eight K. 545 Prinners from the
top line alone), so it is kept as a rival (#12); the every-second-window rival comes from row 18's nested Prinner, found
only on beat 3. Overlapping matches are all published, as L3 publishes its catalog matches (Ruling 1 of the catalog-key
record) [checked at that record]. Exact matching involves no choice; tolerant matching would need a threshold of its
own and is declared as a bounded gap with exact matching as its stand-in. For SP-5, every published fact carries its own
mass; the scoring of instances the read rows offer, row 17's classifier, is off repertoire and fitted on its own data,
its precision at the real proportion of candidates 0.227 even after correction (0.010 before), so it is a recorded
rival and the mass is a declared stand-in.
SP-6: what is not in the baseline enters only by a held-out measurement, as MP-6 does, and a term taken from L3 only if
it closes no cycle (C-13).

**Found at SP-5's wording: the equal share leaves out the instance itself.** SP-5 gives each match *"an equal share of
one among all matches that overlap it in time"*. Read literally, a match that overlaps nothing has a share of one among no
matches, which is undefined, and a match that overlaps one other would get the whole of one rather than a half. The
intended reading must count the match itself [reading]. The correction, ratified with the statement: *"an equal share of
one among itself and all matches that overlap it in time"*, and in its falsifier *"is not the equal share among the
matches overlapping it"* becomes *"is not the equal share among itself and the matches overlapping it"*. It is a
correction of wording, not a new choice. (Because overlap does not chain — A may overlap B and B overlap C while A and C
do not — the shares do not add up to one over a group; the statement already says the mass is not a probability.)

**What ratifying them settles.** What the axis publishes for the stock patterns at the baseline: exact two-line
matches with their one-line and every-second-window rivals, all overlapping matches, each with a declared stand-in mass;
and that nothing else enters until a held-out measurement admits it.

---

## 4. Carried points this surface meets and does not settle

Each tested against the record; none is asked here.
- **The declared catalogue's content** (§8 C-18): D-408's home writes some entries by both lines while saying it holds
  the harmonic pattern only; some line-defined entries are given by one line only, which SP-4's two-line entry cannot
  hold. Settled when the catalogue's content is written (outer-lines record §3).
- **The line cliché** (§8 C-11): a chromatic line usually in an inner voice, claimed by the outgoing design; no outer
  line carries it and no object of the charter names it. Its home is unsettled (outer-lines record §3).
- **The L3 specification states no catalog-matching statement of its own** (found while testing open question 5; §3
  above). The fact is stated in `FRAMEWORK.md`, and the catalog-key record lists what L3's detail design must settle
  (exact or tolerant matching, non-tiling matches, the chords-only mark, which old register decisions carry). A finding
  against a ratified specification, recorded for you, not acted on; whether those points are settled elsewhere was not
  examined.
- **Whether the spine may read any other fact of the axis** — UNSETTLED, the whole-architecture coherence review's (open
  question 4). L3 reading this object's instances to retire its chords-only mark would be such a reading.
- **Ground truth for the stock patterns.** The DCML schema annotations cover one repertoire, and their annotators'
  agreement is not known to the file; both are measurement design's (#9, #21; SP-6).

---

## 5. The questions, one per turn

**Question 1.** Confirm SP-1 and open question 3 as fixed by your ruling "A", and §8 as the record of the comparison,
with the six fixes of §2?

**Question 2.** Ratify the answer to open question 5 as the record leaves it — two catalogues, the axis's holding outer
lines only, a pattern known to both carrying one entry identity in both?

**Question 3.** Ratify SP-2, with the held-note rule (a) added (or (b), or neither), and SP-3 as written?

**Question 4.** Ratify SP-4 as written, SP-5 with the equal-share wording corrected, SP-6 as written, and §7's closing
part?

**Documentation and algorithm.**
- **Question 1 only files documentation.** It confirms text already ruled and fixes stale and forbidden wording. No
  algorithm changes.
- **Questions 2 to 4 decide the axis's own algorithm as its specification defines it**, for the first time for this
  object: nothing about the stock patterns is decided on the axis until this act ratifies it. The added and corrected
  sentences in questions 3 and 4 are part of that method. Question 2 also asks that a pattern held by both catalogues
  carry one entry identity in L3's catalog too — a requirement on the catalogue's content, not on L3's method [reading].
- **No algorithm already decided changes.** The decided method is the harmonic layers', as the standing file §4 gives
  it: L3 as `FRAMEWORK.md` §5's L3 block, amended by the 55 L3 family rulings and ratified on 2026-11-29 (one Defense
  sentence of L3-S30 held out), with L3 reading the axis's three per-voice profiles under your ruling "D", and L3's
  catalog matches as Ruling 1 of the catalog-key record states them, chords-only per D-507. None of the four questions
  touches them.

---

## 6. How the rulings will be written

Each ruling is written in place in the axis file by Cowork, former wording kept (#12), each statement's *Status* marked
ratified, and a line added to the banner; landed through the commit tool and proved. The file is not yet a ratified
file, so no applier run is owed (Ruling 1 ("B") of 2026-12-02, step 4).

## 7. What this surface does not do

It ratifies nothing, writes nothing into the axis file, writes no edit list or dispatch, and allocates no
decisions-register identity.

## 8. The check of this surface, run after writing as a pass of its own

Run by the writing sitting before landing, for correctness at the objects, coherence, completeness and absolutes.
- **Correctness.** Every passage of the axis file this surface quotes for a fix, a correction or a completion was found
  exactly once in the staged copy, whitespace normalised [checked by script]: the closing part's *"is not settled by the
  record read [UNSETTLED]"*, §8's closing sentence, *"absorbs part of the first"*, *"notes tied at the most points"*,
  *"and the rest as rival structural tones"*, *"the tie rule;"*, *"The tie: row 18 names a case where two notes would tie
  and gives no rule"*, *"helps only in a part of the repertoire"*, *"an equal share of one among all matches that overlap
  it in time"*, *"is not the equal share among the matches overlapping it"* and *"A window in which the line sounds no
  note has no structural tone."* D-389, D-406, D-408, D-410 and D-507 were read at their `DECISIONS.md` rows; D-408's and
  D-507's home quotations were found at their homes; L3's *Consumes* and *Publishes* lines and the second-axis section at
  `FRAMEWORK.md`; row 18's [3.4] and [5.3] at the text layer.
- **Absolutes swept.** *"carries no statement of its own for the catalog matches"* is limited to two searches of the L3
  file, said where it is used; *"no real choice"* for open question 5 rests on the three objects listed; *"does not
  settle it"* for row 18 is limited to [3.4] and [5.3], the places read; *"one of the commonest ways"* in the
  recommendation for (a) is this sitting's musical reading, not a measured figure [reading].
- **Coherence and completeness.** All six SP statements, the closing part, open questions 3 and 5 and §8 are placed: the
  ruled parts in §2, the rest in §3, under four questions. Not checked here: whether the catalog-key record's list for
  L3's detail design is settled in some record other than the L3 file.
