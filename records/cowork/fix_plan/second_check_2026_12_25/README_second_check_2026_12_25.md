# The second check of five areas, 25 December 2026

Read only. Program and records at `master` c737f8e795; plan as of 25 December, 13:53 UTC (`land7`). Nothing was written to the
repository or run on Vincent's computer. Twenty fresh readers worked without seeing the earlier results; seven others compared
afterwards. All placements are proposals.

## Answer
Yes, second checks were missing, and they paid off. Nothing has been lost so far, because nothing has been replaced yet. But some
things would have been lost or repeated in steps 5 to 7. No decided wish was unrecorded; 91 of the 1,273 noted lines have no work attached.

| Area | Read | Main result |
|---|---|---|
| 1. The present analysis: what is good | 302 finds, 100 separate parts | 40 carried over, 22 only vaguely, 13 lost unless written down, 16 replaced on purpose, 9 should go |
| 2. Rejected ideas | 274 records and the earlier 129, together 239 ideas | 47 rejections stand, 89 only for the version tried, 17 have lost their evidence, 86 were never measured |
| 3. Vincent's words | 1,273 lines (with repeats) | 91 lines recorded without a step, 44 where plan, specification or register differs from their word or falls short of it |
| 4. Academia's reports | 145 finds in 19 original packages | 114 noted before, 27 overlooked, 4 lines where the first assessment was wrong |
| 5. Faults in the present analysis | 375 finds, 127 faults | 42 known, 26 known but larger or with a new consequence, 59 new |

## Area 5 and 1: the present analysis
Three faults in how chord succession is looked up belong together. I recomputed the sums myself on the shipped tables.
1. **All seventh chords are nearly shut out, not only V7** (bug A7 is larger than recorded). 5.9 % of our chords are sevenths; in the human
   analyses about 24.5 %. The bug list calls it "a handicap, not a ban". (M001)
2. **An inverted triad gets only the count of its root position.** After I the chances of all next chords add up to 0.51 instead of 1, after V to 0.35. (M002, new)
3. **After V of IV and similar triads almost any chord is nearly free.** There the chances add up to 24.5 instead of 1. The program finds V of IV in
   major 281 times; the human analyses have 6. (M003, new)

A simple test catches all three: after every chord, the chances of all next chords must add up to 1.

Others of weight: C sharp minor is never found in 326 chorales, G sharp minor twice, because their notes are compared with flat spellings (M020). A key's "certainty" compares the same
numeral in other keys, that is other chords; so V passes the limit in 3 % of cases and vi in 93.5 % (M084). Therefore only 24 of 2,471 V to I successions are
marked as cadences, although the bug list warns of too many (M087). Using the label command twice writes every label twice (M098; read in the code, not tried on screen).

**What step 7 would repeat if nobody says so:** the counting scripts carry faults of their own (M011 to M013, M015, M017, M018), and the lookup rule behind M001 to M003 stands in both the
scripts and the program. **An order trap:** if the major/minor mark is removed before the key signature has its new weight, no signature evidence at all is left (M025).

**Good parts that need writing down** (`2_good_parts_to_write_down.csv`): our own trial showing that weights found on the graded result beat the two other ways on chorales not learned from (local key
77.6 against 74.7 and 70.2 %, old label places); the second independent program that checks the first; exact summing, so that equal readings really tie; how the chance of a chord change is counted; 19 test files that should move to the new analysis.

## Area 2: rejected ideas
33 ideas deserve a fair trial (`3_...csv`, each with one sentence on how). 32 already have a place in the plan or the ideas list. **One is new:** trusting the bass, the signs of a new chord and chord succession more. They were
given very low weights (0.03, 0.05 and 0.10, where the major/minor mark has 1.0), learned from labels often a beat off. Today's analysis changes chord too seldom.

Rejections in our own records rest on claims the sources do not support, 15 in all (`details/cmp_rejected_record_errors.csv`). Examples: gathering the notes of broken chords "made both settings worse on the whole corpus" (never measured on it);
"no case anywhere in the corpus" where the right key came second (one piece was examined); re-ranking keys "adds nothing" (it gained 3.5 to 12.2 points in the old analysis).

**Rulings whose evidence is weak or gone; none reopened:** D-287 (carry several keys; the present analysis already weighs them), D-114 (always name a key; no reason on record), D-450 (the signature acts only at the start and at changes; two passages),
D-532 (secondary dominants; three passages), OQ-1 of 14 June (no trained model, for Bach; 44 cases, labels then misplaced), 2 July (no backward reading; correctness never graded, since replaced by the growing passage).
None needs an answer now: step 5's trials can show whether any matters.

## Area 3: Vincent's words
Recorded but without a step, the weightiest (`4_...csv` has all):
- **Doubling and spacing** (drop two and the like) as evidence for the chord (8 October). -> 5, 3.9
- **Pairs of chords against longer sequences** to be measured (7 October). -> 5
- **Score starts and ends are facts** to use when inferring (24 December). The plan says only "if the design admits it". -> 4.3, 6.6
- **Voice leading:** whether it helps chords and keys is to be measured (7 December). The plan has it in step 12, after the learning. -> 5.5
- **Grading as ruled on 9 to 20 December:** key changes; quality, inversion and degree apart; either reading of the cadential 6/4; either key at a pivot chord. -> 3
- **The ruled stop rule** for new values (11 December) is not named. -> 3.7, 7.4
- **Two Schulhoff inputs**, ruled on 19 and 21 December, fell out when the 12 steps came. -> 3.8, 9
- **One effort setting**; the plan relies on it but no step builds it. -> 5.7, 6

Where plan, specification or register goes against their word:
- Step 10c lets modes and extended chords wait for annotated music. On 4 October they called exactly that reason "not ok".
- In minor, degrees count on the natural minor scale, the raised seventh as #vii (7 December). The program and one idea placed in step 6 do otherwise.
- D-450 and D-528 still say the file's major/minor mark counts; ruled out on 5 October.
- 2 December: several methods inside the one analysis are wanted. The plan holds the rival methods in reserve until the design stalls. The placements were shown on 25 December; no answer was found.
- Step 5.3 speaks of a limit at the highest setting; ruled out on 7 December.
- The misspelled-note measurement stands in step 10; they were told it comes first. -> 5.4
- Step 4.3 infers voices inside chords; allowed only as a measured candidate (5 October, 7 December).

Promises not kept yet: explaining the stored whole-score result (24 December); the question about background analysis after the passage measurement.

## Area 4: Academia's reports
First assessments that were wrong: "only 35 of 78 roots are supported" does not show that the Schulhoff labels are at fault; 23 more chords are complete a moment later. And the three-note example has eleven different chords, it is not one sonority.
An earlier note that no test music leaked into learning is wrong for one public collection: five works did. That does not touch our own figures.
Overlooked and useful: a chord over a held bass (Clara Schumann), of which our specification says no example is known; a tonic under almost only foreign notes; Beethoven op. 13, bar 142 (key change through a diminished seventh; the score must be checked first);
learning from two styles of analysis mixed made one of them worse in a published program (.563 to .516).
One risk in our own label readers: a key name they cannot read is skipped in silence. Whether any of our files has one is not known here. -> 3

## How sure this is
- **Faults:** two readers read each part. One of them misses about 30 % of what is there. Of 55 bugs on the known list in this part, the readers found 41; 14 were missed by both, though some of these were described without being called faults.
  So the new list is certainly not complete either; a rough estimate is that one fault in ten to one in four is still unseen. The 85 new or larger ones were each looked up in the code: 79 confirmed, 6 partly.
- **No effect on precision is measured** for any new fault or idea. The present weights were tuned on top of the faults, so repairing one alone may even lower a figure. That is step 5's work.
- Most figures come from chorales, many from before the labels were moved.
- **Read in part only:** long decision groups (headings and relevant entries), about 200 of 634 work reports beyond the title, some of November's ratification files, the batch tool. Chat read to 25 December, 13:23 UTC.
- Wishes are counted per line, so one wish can appear several times. "Done" often rests on the plan review's trace. Classing is a judgment.

## Files
`1_faults_new_or_larger.csv` (85), `2_good_parts_to_write_down.csv` (35), `3_rejected_ideas_for_a_fair_trial.csv` (33), `4_wishes_without_a_step_or_contradicted.csv` (125),
`5_academia_overlooked.csv` (31), `details/` (every find compared), `readers/` (the raw notes of the 20 readers).
