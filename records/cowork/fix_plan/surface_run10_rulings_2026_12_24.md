# Questions after run 10 of the fix plan (phase 5 of 5), fact-checked

Written 2026-12-24 by Cowork. Every claim was checked at its primary source: the code and held patches at
`origin/master` `348b9482ba`, run 9's and run 10's evidence files, `DECISIONS.md`, the signed bounded-context design
(`cowork_bounded_context_design.md`) and the rulings log. Run 10's report is not used as a source.

> **Numbering.** These are the numbers in the project chat: Q1 replaces the earlier Q1 to Q4 (now in two parts, Q1a
> and Q1b); Q5 to Q12 keep their numbers. **Your decision of 24 December 19:11** is taken in: "stay with bars for
> now", and the growth must be able to step by any size, down to each change in the sounding notes.

**Nothing below changes what MuseScore does until a later commit run, written from your answers.**

**Words used below.** *Selection*: the notes or bars you pick, or the note you click. *Growth*: the analysis reads the
selection, then more on each side, until its answer stops changing (*settled*). *Cut off*: the growth stopped without
settling. *Whole-score reading*: what the analysis gives today. *Points*: percentage points of agreement with the human
analyses. *Interval*: the 95 % range of a difference; if it includes 0, no difference is shown. *DCML pieces*: 295
annotated classical pieces. *The gate*: our pass/fail measurement on the Bach chorales. *Golden file*: a stored
expected result a test compares against. *#4, #14 …*: the project's numbered principles (#4: the most precise
inference; #14: you approve what changes for you; #17: measure before acting).

## A correction to what you were told today

**The figures of runs 9 and 10 are not touched by the "held notes" fault.** I said they were; that was wrong. The
analysis reads a tied note as separate notes, the continuation starting at the bar line, and a written note never
crosses a bar line. Every measured span started on a bar line, so nothing sounding in it began before it. The fault
matters only for a span that starts in the middle of a bar: a click starting from its note, or a range selection that
starts mid-bar. It is still a defect, to be fixed (Q12 item 1).

What does differ between a span and the whole score, by the design itself: at the span's first event there is no
cadence factor, the starting assumption about the key is applied there, and the four-beat look back for cadences and
fermatas stops at the span (the design forbids reading outside the loaded span, §3 item 1). Both readings use the
score's opening key signature; the analysis never reads a later key signature, in spans or in the whole score.

## What run 10 did

- **Committed:** the register changes you ruled (D-011 and D-020 superseded in part, ARCHITECTURE wording); the
  analysis takes a stated span; the growth loop with its four settings, used by nothing in MuseScore yet. No analysis
  result, gate figure or golden file moved.
- **Held:** MuseScore's nine analyzing actions on the bounded span ("B3"); a faster note reading for a span ("B1-2");
  the grader fix ("G-1").
- **Graded:** the settings on 11,786 selections of whole bars (the analysis's own bars: in 209 of 326 chorales a bar
  split by a phrase mark is counted differently from the printed one): 4,394 from 316 Bach chorales, 7,162 from the DCML
  pieces, 230 from 23 large scores (no human analysis). Waiting times on 35 selections.
- **Run 7's diagnostic flags:** eight write what they wrote before, two write more, as intended; changes to which
  staves are left out could not be tested on these chorales. Nothing needs you.

## What the measurements can and cannot say

- **Against the human analyses, no setting made a difference that could be shown** in roots or Roman numerals.
- **One hint:** on the DCML pieces, stopping after three equal answers (B) gave a local key 0.24 points better than
  after two (A). With the agreed random draw its interval just includes 0 (−0.003 to +0.48), so it is not shown, and
  the reviewer disputes it; with 39 of 40 other draws it lies above 0. On chorales +0.17 (−0.07 to +0.42).
- **Coming closer to the whole-score reading is not precision.** B and 2-bar steps resemble today's reading more often
  (by 1.4 to 2.4 points), which says nothing about being right.
- **The step size does change answers.** The design assumed it never would (§3 item 8). In run 10, growing by 2 bars
  instead of 1 gave another settled answer for 3.4 % of chorale, 6.8 % of DCML and 9.4 % of large-score selections, of
  those run with both step sizes (879, 1,431 and 223).
  The same span gives the same answer whichever way it was reached, so the difference comes from where the stop rule
  fires.
- **Every selection was a whole bar or four bars.** Nothing was measured for a click on one note.

## Q1a. Where does a click start?

You asked at 19:03 why a bar is read first, and at 19:11 said "stay with bars for now". Our run 10 instruction told
Claude Code to start from the note's bar, gave no reason, and marked it as not ruled. The signed design says the span
read "starts equal to the selection" (§2), and a layer "never guesses how much" context it needs (§3 item 5). Your
19:11 words can be read as settling the step only, or the start as well, so the choice is yours.

With 1-bar steps the difference is only the first reading: from the note, the next step already reads its bar and one
bar on each side.

- **(a) From the notes sounding at the clicked note, then by whole bars (recommended).**
  - Objective: unmeasured. The two differ only in the first reading, so (a) may stop one step earlier or later than
    (b). With whole-bar steps neither settles on less than the note's bar plus one bar on each side.
  - Principles: follows the design's start (§2, §3 item 5).
  - Meta: needs the held-note fix (Q12 item 1); one more, very short, reading per click.
- **(b) From the note's whole bar, as B3 is built.**
  - Objective: closest to what was measured (one-bar selections), but those were graded over the whole bar, not at
    the clicked note; at the note itself unmeasured.
  - Principles: the bar is a fixed amount chosen in advance, which the design's start rule does not foresee.
  - Meta: as built.

## Q1b. Choose the settings now, or measure clicks first?

The four settings: when to stop (two or three equal answers), the step (1 or 2 bars), what to do after an empty
reading, and the safety limit (8, 16 or 32 bars).

- **(a) Measure clicks first, then the settings come back to you (recommended).** After the fixes in Q12, run 11
  clicks single notes in the chorales, the DCML pieces and the large scores, starting as you choose in Q1a, growing
  by 1 and 2 bars. Every stop rule, empty-reading rule and limit is graded against the human analyses at the clicked
  note, and the wait is timed alone. Steps of one change in the sounding notes are compared too, but the stop rules
  count steps, not music, so such tiny steps may stop very early (unmeasured); they are compared by how much music
  each growth read, not only under the same stop rule. It also reports how much music a settled answer needed (less than a
  bar, one bar, more).
  - Objective: you choose on precision measured for clicks.
  - Principles: measure before acting (#17).
  - Meta: MuseScore keeps analyzing the whole score on a click one run longer.
- **(b) Choose now from the whole-bar figures.**
  - Objective: precision on clicks unmeasured.
  - Principles: acts on evidence for a different kind of selection (against #17).
  - Meta: the change could reach MuseScore one run sooner.

## Q5. B1-2: reading only the span's own notes

Today each growth step reads every note of the score and cuts the span out. B1-2 reads only the bars that hold the
span, the bar before and the next tick. Timed on one selection per score (median of three runs, setting A, 1 bar): one growth went from
9.8 to 3.0 s on Holst's Planets, 10.8 to 8.0 s on part 1 of the B minor Mass, 1.6 to 1.4 s on Dvořák's cello concerto
III, and 2.6 to 2.6 s on Holst's Mercury. With B1-2 the loop still reads the whole score once per growth.

B1-2 also gives some notes different facts: two voices of one part in unison have no fixed order today (the sort can
put them either way, depending on how many notes were read). That happened in 25 of 792 growths on eight DCML movements
picked because they differ most. A fixed ("stable") order cures it: then no value differs on 613 chorales and DCML
movements (large scores not run). The fixed order also changes the whole-score facts of 19 of 636 scores (17 DCML
movements, 2 large scores, no chorale, so the gate cannot move); the effect on their readings is unmeasured.

B1-2 was proved only on spans starting on bar lines, before the held-note fix. B3 was built on top of it.

- **(a) Take the fixed order and B1-2, proved again after the fixes in Q12 on spans starting mid-bar, with its
  timing measured again (recommended).**
  - Objective: both ways of reading give the same facts, so precision as the committed loop; the 19 scores' change
    unmeasured, measured before commit.
  - Principles: one way of reading the notes, and a fixed order where today's is arbitrary.
  - Meta: faster on some large scores, little or no gain on others.
- **(b) Take the fixed order only, without B1-2.**
  - Objective: as (a) for the facts.
  - Principles: cures the arbitrary order everywhere.
  - Meta: the slower growth stays; B3 is measured again without B1-2 (it does not depend on it).
- **(c) Take B1-2 as it is, without the fixed order.**
  - Objective: on a few unison passages the facts depend on how many notes were read; whether answers get better or
    worse is unmeasured (4 answers differed on the eight worst movements).
  - Principles: the arbitrary order stays.
  - Meta: faster, no change to whole-score facts.
- **(d) Neither.**
  - Objective: as today.
  - Principles: the arbitrary order stays as an open defect.
  - Meta: slower; B3 measured again without B1-2.

## Q6. G-1: the grader's reading of Neapolitan and augmented-sixth labels

**Correction:** on 24 December at 09:28 you approved that "the DCML grader reads It, It/ii and N", on my statement
that these were measurement tools only and the gate was not affected. That was wrong: the same grading function serves
the gate. So this needs your fresh yes.

What it does: both sides' labels are read the same way (the human `N`/`N6` as the Neapolitan, our `N`, `It`, `It/ii`,
and the German and French sixths as one spelling each). Effect on the gate: Roman-numeral agreement 72.546 % to
72.516 % (five places where the humans wrote a Neapolitan and we a IV or VI lose a "partial" agreement; two places
become exact). On the DCML pieces: exact 20.422 % to 20.426 %, exact and partial 42.400 % to 42.388 %. Roots, keys and
our analysis do not change.

- **(a) Take it now and ratify the moved gate figure (recommended).**
  - Objective: the measurement of precision gets more accurate on both sides; the analysis is unchanged.
  - Principles: a known grading error is corrected (#21); you ratify the figure (#14).
  - Meta: one reference change.
- **(b) Take it with the second re-baseline (the planned rewrite of the gate's rules).**
  - Objective: the gate keeps a 0.03-point grading error until then.
  - Principles: fewer reference changes.
  - Meta: none now.
- **(c) For the DCML grader only, the gate unchanged.**
  - Objective: two graders read the same labels differently.
  - Principles: against one way of grading (#6).
  - Meta: the shared code must be split.
- **(d) Not at all.**
  - Objective: the errors stay on both sides.
  - Principles: against #21.
  - Meta: none.

## Q7. When to measure the joint analysis once instead of three times

You asked whether the long jobs come partly from analyzing whole scores. Partly, yes: proofs run the new (joint)
analysis over the chorales once per style preset, and its results are identical in all three (352 of 352 again in run
10). On 23 December you approved measuring the joint analysis once, done with the gate-rule rewrite of the second
re-baseline, with the new reference approved by you then. The older analysis keeps its three (it does use the preset).
The rewrite also holds your 22 December rulings: no overall key for When in Rome files, the five counting rules,
intervals beside the hard stop, and the gate's Roman-numeral column in its new form. No ruling fixes when.

- **(a) In run 11 (recommended).**
  - Objective: no effect on the analysis; the gate's approved corrections arrive one run sooner, their figures
    measured apart from everything else in the run and brought to you before commit.
  - Principles: as ruled; the gate's rules are written and checked before the run (#22).
  - Meta: the Jazz and Default joint passes took 443.6 and 371.8 s in run 10, measured once under load (the same pass
    ranged from 348 to 833 s across builds), so roughly 10 to 15 minutes saved in each later run that makes them;
    run 11 grows.
- **(b) After the click measurement and the commit run.**
  - Objective: the same, later.
  - Principles: one step at a time.
  - Meta: later runs keep the extra passes until then.

## Q8 to Q11. Details of B3, MuseScore's change

### Q8. How many answers to keep for instant re-use

Today, the status bar and the right-click menu share one whole-score result per edit, so after the first click later
clicks are free. Tune as, Tune selection and the chord track analyze the whole score every time (they run inside an
edit, where the stored result is skipped), and so do the three writing commands. With B3, each newly clicked bar costs
its own growth. That wait is short on long scores (Brandenburg 4 III with stop rule B, 1 bar: 1.9 to 4.2 s against
103 s), but on a chorale it can be longer than today's one whole-score analysis (bwv438, bar 5: 6.5 s with B and 1 bar,
10.4 s with B and 2 bars, against 3.8 s). B3 keeps only the last
answer; Tune as, Tune selection and the chord track still re-analyze every time under either option.

- **(a) Keep the last answer only, as built.** Objective: none (re-use never changes an answer). Principles: the
  smallest store. Meta: going back to an earlier bar waits again.
- **(b) Keep every answer since the last edit (recommended).** Objective: none. Principles: matches today's "free
  after the first click" for the status bar and menu as far as possible. Meta: going back is instant; a little more
  memory (unmeasured).

### Q9. Several separate notes, for the three commands that write chord symbols and numerals

Today and in B3 these commands analyze from the first selected note to the last and **write a symbol at every chord in
between, on every staff between the highest and lowest selected staff**. That writes outside the selection, which
D-260 rules out ("analysis output covers exactly the selection"), so it is not offered.

- **(a) Grey them out for separate notes, as you ruled for Tune selection and the chord track on 23 December
  (recommended).** Objective: none. Principles: consistent with that ruling, given on D-260 ("never acts on more than
  the user selected"). Meta: you select a passage or a single note instead.
- **(b) Analyze from the first to the last note, write only at the selected notes.** Objective: unmeasured; the music
  between is evidence. Principles: meets D-260. Meta: new code.
- **(c) Analyze and write each note on its own.** Objective: unmeasured. Principles: meets D-260. Meta: one growth per
  note; new code.

### Q10. Tuning a tied note that began before the selected range

In the tuning mode anchored to the tonic, with "split and slur" off (or when the chain carries an anchor), the whole tie
chain is retuned today and in B3, its notes before and after the range included, by one reading: the one at its
authority note (an anchored note if there is one, otherwise the first). With tuning texts on, a text is written at
the chain's first note, outside the range. B3 takes that reading from the authority note's bar. In the free-drift mode
such a chain is skipped.

- **(a) Retune the whole chain by the reading at its authority note, as today, grown from that note (recommended).**
  Objective: unmeasured; the held note keeps one pitch. Principles: a tied note sounds as one note; a retuning that
  stops at the range would make its pitch jump mid-note. Meta: one growth per such chain.
- **(b) Retune only the part inside the range, by the same reading.** Objective: unmeasured. Principles: writes only
  inside the selection. Meta: the pitch jumps where the range starts.
- **(c) Turn "split and slur" on for this case, so the part inside the range is split off and tuned by the range's
  own reading.** Objective: unmeasured. Principles: an existing option. Meta: changes the notation (the tie becomes a
  slur).

### Q11. Try B3 by hand before it is committed?

No person has used B3 in MuseScore, and the whole program was not built with it. Claude Code can build the program;
that it can drive MuseScore's menus has not been shown.

- **(a) Yes, the commit waits until you have tried it (recommended).** Objective: no effect on the analysis; catches
  what tests miss in real use.
  Principles: you approve what changes for you (#14). Meta: waits for your time at the computer.
- **(b) No, commit after the automated tests; you try it afterwards.** Objective: no effect on the analysis; problems
  in real use found later.
  Principles: it can be reverted. Meta: faster.

## Q12. Any objection to these? They follow from earlier decisions, the design or your words today (Recommended: none)

1. **Held notes:** a span also takes every note that began before it and still sounds in it, counted exactly where
   and how the whole-score reading counts it; the whole-score analysis does not change (checked in the code: such
   notes reach only the sounding-notes overlap, the look back and the fermata context, as in the whole score). The
   design says a span loads a time range (§3 item 9). Precision: changes readings only for spans starting mid-bar,
   unmeasured; measured in run 11.
2. **Any step size (your 19:11 decision):** the growth gets a step setting that can also step by each change in the
   sounding notes; the default stays with bars (D-035: every cost-driving choice is a setting). Precision: none until
   it is used.
3. **A growth that reaches both ends of the score with its stop rule unmet is marked cut off** (§3 item 10: "score
   boundary at a selection edge with the stop condition unmet"; D-263). One whose stop rule held on that step is not
   marked. Precision: none (a mark only).
4. **Output covers only the selection** (D-260). This corrects B3 in two places: the chord track on a single note
   fills that note's length, not its bar. A chord begun before the selection is written at its start. (Tune selection
   on a single note retunes its whole bar, today and in B3; that is unchanged and not asked here.) With several separate notes, Tune selection and the chord track are
   greyed out (today they act on the whole score; your 23 December ruling).
5. **A cut-off answer is marked and logged, but not shown on screen yet:** showing it waits for Layer 6 (the planned
   top layer), which itself waits for this build (§3 item 10, D-266).
6. **Where there is no reading, nothing is shown** (B3 does this in the status bar; today it can show a "C major" no
   analysis gave). B3 creates some new places with no reading, for example a rest at the edge of a bar; they are listed
   in run 11.
7. **B3's failing tests:** the 7 notation tests count whole-score analyses through the stored result; B3 leaves them
   unchanged, so they still have to be rewritten. The 8 changed snapshots (3 only in alternative scores; written
   symbols at 6 places in 3 scores; chord-track notes at 4 places; readings at single moments, for example a key D
   becoming F in chorale 137) were measured with B1-2 under it, at placeholder settings and from the bar start,
   so their causes are not separated and whether each is better is unmeasured. They are
   measured again after the fixes; each place with a human analysis is graded, and every moved golden file comes to you
   before B3 is committed (ruling of 21 December 11:45).
8. **The register of open items** is updated to match (#10).

## Questions

1. **Q1a** where a click starts: (a) the notes sounding at it, or (b) its bar? *Recommended: (a).*
2. **Q1b** settings: (a) measure clicks first, or (b) choose now? *Recommended: (a).*
3. **Q5** note reading: (a), (b), (c) or (d)? *Recommended: (a).*
4. **Q6** grader fix: (a), (b), (c) or (d)? *Recommended: (a).*
5. **Q7** joint analysis measured once: (a) in run 11 or (b) later? *Recommended: (a).*
6. **Q8** answers kept: (a) last only or (b) all since the last edit? *Recommended: (b).*
7. **Q9** separate notes: (a), (b) or (c)? *Recommended: (a).*
8. **Q10** tied note: (a), (b) or (c)? *Recommended: (a).*
9. **Q11** try by hand first: (a) yes or (b) no? *Recommended: (a).*
10. **Q12** any objection? *Recommended: none.*

---
Readers' check: three fresh readers checked every claim at its primary source, then a corrections reader did the
same; every first-kind point is corrected.
