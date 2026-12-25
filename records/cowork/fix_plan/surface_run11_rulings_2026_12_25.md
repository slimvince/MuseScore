# After run 11: how a click reads around the note, and the unison fix (fix plan, phase 5 of 5)

**Waiting on you: 3 answers.** No run 12 is written until you have answered.

## What run 11 did

- **A click's reading now uses only the music near the note.** When the program is asked about a passage, each step
  of its reading takes that step's music plus one bar on each side, and the tied notes that sound into it. It no longer
  goes through the rest of the score's notes. The reading still grows outward as far as it needs, as always. A test
  watches this; it failed on the old code and passes now.
- **Three errors are fixed.** Notes held into a passage are now heard. The opening key signature no longer pulls on
  passages in the middle of a piece. Our grading tool now reads the Neapolitan and the Italian sixth in the human
  analyses correctly, which moved our overall Roman-numeral score from 72.55 % to 72.52 %; you were told this beforehand
  and did not object.
- **The growth step can now be any size**, from whole bars down to one change in the sounding notes.
- **You will not notice any of this in MuseScore yet.** MuseScore's own commands still analyze the whole score until
  the change that connects them to this reading is taken in (it is held for now). One more place that still reads the
  whole score for a passage was found: the plan gave it to run 11, but the instructions for that part left it out. It goes first in
  the next run. Nobody calls the whole-score ban done until the test passes for every command.

## How the reading around a click was measured

When you click a note, the program first reads what sounds during that note. Then it reads again with more music on
each side, step by step, until the answer stops changing. It was tried on single clicked notes and compared with
human analyses. All of it was measured with the unison fix (below) in place:
- 2,528 clicks in 316 Bach chorales;
- 4,684 clicks in 586 classical movements (piano sonatas, quartets, suites and others) that have published human
  analyses. 20 clicks per movement were planned; the 8-hour time limit stopped the run after 8 per movement (in the
  chorales, 8 of the planned 10). That makes the figures less sure, but each is shown only where chance can't explain
  it;
- 184 clicks in 23 large scores, which have no human analysis, so they show only speed and how the growth ends.

The waiting times come from 35 clicks on 7 scores, without the time to load the score.

**How to read the numbers.** "Points" are percentage points of agreement with the human analyses. A difference is only
counted when chance can't explain it. In the chorales a Roman numeral counts as agreeing when it matches fully or
partly (the same root, but another inversion, seventh or key); in the classical movements only a full match counts.
So those two columns can't be compared with each other.

**These settings are for now.** They were measured on today's analysis. The plan review proposes to rebuild how the
analysis reads the score and chooses chords and keys, and then to learn its values again. If you adopt it, these
settings are measured again in its step 7 of 12, after that rebuild, and settled then.

**One thing the measurements show about the design.** The design you signed assumed that the size of the step only
changes how fast the answer comes, never the answer itself, because the growth goes on until the answer is settled.
The clicks show that the step size and the stopping rule do change some answers. So the growth sometimes stops before
the answer is really settled. This is one reason these settings are only for now: how the growth decides it is
settled is part of what is looked at again after the rebuild. Your ruling to grow by bars stands; the figures support
it (the smallest step reads keys 6.5 and 7.9 points worse).

## Q1. How should the growth go: when to stop, and how much to add each step?

What the clicks showed, compared with stopping after 2 equal answers in a row and adding 1 bar each step:
- **Stopping after 3 instead of 2:** in the chorales, Roman numerals 0.6 points worse; roots and keys no different. In
  the classical movements, roots 0.3 points worse and local keys 0.8 points better; Roman numerals (full matches only) no different.
- **Adding 2 bars instead of 1:** in the chorales, Roman numerals 0.6 points worse; nothing else different.
- **Speed:** the typical click takes 1.8 s with "after 2, 1 bar", 3.1 s with 2 bars, and 4.0 s with "after 3".
- **Compared with analyzing the whole score:** "after 2, 1 bar" agrees with the human analyses as well as the whole
  score does on roots and keys, and slightly better on Roman numerals in the chorales (0.6 points). It was never slower
  on the 30 clicks where both could be timed. On the longest score whose whole analysis could be timed, it took 2.7 to
  6.5 s against 15 minutes.

**(a) Stop after 2 equal answers, add 1 bar each step (recommended).**
- Objective: better than (b) on two of the three measured differences (chorale Roman numerals, classical roots) and
  worse on one (classical local keys, 0.8 points); better than (c) on chorale Roman numerals. As precise as reading
  the whole score, or slightly better.
- Principles: follows your rulings (grow by bars; the amount of music is found by the growth, not fixed).
- Meta: the typical click 1.8 s. Measured again after the rebuild.

**(b) Stop after 3 equal answers, add 1 bar each step.**
- Objective: 0.8 points better on classical local keys, 0.6 worse on chorale Roman numerals, 0.3 worse on classical
  roots.
- Principles: as (a). It lets the growth go on longer, closer to the design's idea of a settled answer, but that showed
  up as better on only one of the three measures.
- Meta: the typical click more than twice as slow (4.0 s).

**(c) Stop after 2 equal answers, add 2 bars each step.**
- Objective: 0.6 points worse on chorale Roman numerals; nothing else different.
- Principles: as (a).
- Meta: the typical click 3.1 s.

**(d) Choose nothing now; decide after the rebuild, when it is measured again.**
- Objective: no effect on precision now.
- Principles: nothing is chosen on figures that will be measured again.
- Meta: you ruled on 24 December (09:28) that nothing a user would notice is committed until you have chosen the settings, so the
  change that connects MuseScore's commands to this reading waits for this choice. Until then every click in MuseScore
  keeps analyzing the whole score.

Not offered: growing by the smallest step (your ruling keeps bars, and the figures support it); growing keys by bars
and chords by the smallest step, as the design describes for separate layers (our analysis finds key and chord
together, so this would first need its own design; not measured).

**Why (a):** it is the best of the alternatives on most of the measured differences, the fastest, and it lets MuseScore
stop analyzing whole scores sooner.

## Q2. When a wider reading gives no answer at all, what should the growth do?

Sometimes, after more bars are added, the analysis names no chord or key for the note at all, for example when the added
music is mostly rests. With "after 2, 1 bar", keeping on growing and the two other choices gave almost the same answers:
comparing across the gap changed 1 answer of 7,396, stopping there changed 4. With the other settings it was at most 4
and 21. No difference in agreement with the human analyses was found ("after 2, 1 bar"; the others were not checked
separately). Stopping there used about 12 % less computing in the classical movements (measured on a shared machine; the waiting time for a click with this rule was not measured, and in the large scores the saving could be chance).

**(a) Keep growing (the trial setting today; recommended).**
- Objective: no measured difference from the others.
- Principles: a rest in the music doesn't end the search for the answer; the growth goes on until the answer is settled.
- Meta: as now.

**(b) Skip the empty reading and compare with the one before it.**
- Objective: no measured difference (1 answer of 7,396 changed).
- Principles: as (a), but treats the empty reading as if it weren't there.
- Meta: as (a).

**(c) Stop at the empty reading and keep the last answer.**
- Objective: no measured difference (4 answers of 7,396 changed; whether better or worse was not graded).
- Principles: a stretch of rests ends the search, which can cut off music the answer needs.
- Meta: about 12 % less computing in the classical movements; the waiting time was not measured.

**Why (a):** no choice was measurably more precise, and a rest shouldn't stop the reading from finding the music it needs.

## For your information: the unison fix changes five passages

When two voices of the same instrument share a note at the same moment, the program had no fixed rule for which of the
two it treats as the line that continues. Depending on which it takes, the next note can count as reached by step or
not, so it can be heard as a passing note or as a chord note, and the chord named can differ. You ruled this an error to
fix (24 December, 19:59). The fix keeps the two notes in the order the score gives them. It goes into the next run. Here
is what it changes when a whole piece is analyzed.

It changes 5 places in 4 of the 544 classical movements and large scores checked. Where a human analysis exists, I
compared it myself (this grading is mine; run 11 did not grade these passages):
- **Bach, English Suite 4, Prelude, bar 54, third quarter** (local key A minor): the old reading was E major (V), the
  new one A minor with C in the bass (i6). The human analysis says A minor with C in the bass. **Better.**
- **The same prelude, bar 64, second quarter** (local key G minor): the old reading was a diminished seventh on A, the
  new one E-flat minor. The human analysis has C minor seventh for one eighth note, then a diminished seventh on
  F-sharp, which has the same notes as the old reading. Neither reading has the right root, so by the grading's count
  there is **no difference**; by the notes, the old reading was closer for half the quarter.
- **Grieg, op. 43 no. 5, bars 31 and 32:** the same F major chords as before, with two borders moved by a
  thirty-second note. Roots and keys are unchanged. The first border now ends F major with A in the bass (I6) a
  thirty-second earlier, where the human analysis still has I6. **Very slightly worse.**
- **Grieg, op. 65 no. 6, bars 67 to 69** (local key G major): the old reading was C major seventh, E minor, B minor
  seventh; the new one is C major seventh, then B minor seventh and D major, each starting an eighth note later than
  before. The human analysis has C major seventh for two bars, then B minor seventh. The old reading matched more of it
  (the right root on about two-thirds of the passage, against under half). **Worse.**
- **Bach, Art of Fugue, bar 975 as numbered in our file of the whole work:** E major becomes E dominant seventh,
  starting half a beat earlier. All four notes of that seventh chord sound there. There is no human analysis.
  **Not graded.**

So one passage is better, two worse (one very slightly), one no different by the grading, and one can't be graded. That
is too few to say whether the fix helps or hurts. What it does do: on two pieces where a click and the whole piece read
these notes differently (2 of 21 and 4 of 32 growth steps), they no longer do. On a third piece, 6 of 33 steps still
differ for another reason, not yet found.

For 65 more pieces the check says nothing: the analysis finds no reading that runs through the whole piece, with or
without the fix. This is known; for the classical movements, run 9 found that each has some stretch where the notes
starting there are all one pitch class, which the analysis can't start a chord from. They will be checked once that is
fixed.

## Q3. These follow from earlier rulings and are done unless you object

1. **The safety limit is set to 16 bars on each side** (it was 32). Under your rule of 22 December its size comes to you
   only if it matters. With "after 2, 1 bar" no limit changed any answer, not even 8 bars; with "after 3", 8 bars changed
   1 of 7,396. 16 bars changed none with any setting, and it used less computing than 32: 14 % less in the classical
   movements and 35 % less in the large scores (measured on a shared machine; the waiting time with 16 was not measured). A few clicks (0.06 % of the classical ones) then end at the limit instead
   of at the ends of the piece; that is marked as cut off inside the program, and not shown on screen for now.
2. The place that still reads the whole score for a passage goes first in the next run, with the test extended to it.
3. When growing by the smallest step, the search for the next change in the notes can read on through a long rest, up
   to the limit, past its own step. That isn't whole-score work, but it breaks the rule for a step's music, so it is
   fixed and a test is added.
4. A click on a note in a pickup bar gets nothing from the note itself, because the analysis drops pickup bars; the
   answer comes only from the bars around it (45 of the clicks). This belongs with the pickup-bar fix in the plan's rebuild of what the analysis reads.
5. Your rulings and notes of 24 and 25 December are recorded in the rulings log, the open items and an addition to the
   plan.

## Questions

1. **Q1.** The growth: (a) after 2, 1 bar; (b) after 3, 1 bar; (c) after 2, 2 bars; or (d) decide later?
   *Recommended: (a).*
2. **Q2.** After an empty reading: (a) keep growing, (b) compare across it, or (c) stop there? *Recommended: (a).*
3. **Q3.** Any objection to the five items? *Recommended: none.*
