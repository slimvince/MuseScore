# Six draft designs for the new analysis, compared (25 December 2026)

Drafts for step 5 of 12. Nothing is adopted, and nothing was changed or run on Vincent's computer. The small trials ran in a separate environment.

## Answer
1. **The strongest is F, the repaired draft.** It joins the parts of five independent designs that survived their critics. None of the five can be built as written; each has serious faults.
2. **The skeleton all designs share has been tried in a small program of its own, and it did much better on Bach chorales than ours.** On 104 chorales that it had not learned from, with the same grader:

| Share of the time right | Small trial program | Ours (master c737f8e795) | Difference, 95 % margin |
|---|---|---|---|
| key | 87.4 % | 82.3 % | +5.1 (3.3 to 7.0) |
| root | 93.4 % | 86.6 % | +6.8 (5.9 to 7.7) |
| root, type and inversion | 86.9 % | 68.0 % | +19.0 (17.5 to 20.4) |
| all of these together | 77.3 % | 56.1 % | +21.2 (18.9 to 23.5) |

   Ours had learned from these very chorales and read the file's major/minor mark; the small program did neither. A fresh checker looked for leaks, wrote the search a second time and found the comparison sound.
3. **Outside the chorales it is also better at chords, but not clearly at keys.** Both programs were run on the same 55 songs, Bach preludes and Mozart movements, about 40 bars of each; nothing was learned from them. A fresh reader then looked for anything that favors either side and corrected the figures (`trial/program_on_55/check_favoring_either.md`). Small program / ours, lead, 95 % margin:

| Share of the time right | Key | Root | All together, as printed | All together, if our bass were read better |
|---|---|---|---|---|
| All 55 | 75 / 72, +4 (-1 to 8), unproven | 80 / 70, +10 (8 to 12) | 47 / 29, +18 (14 to 22) | +11 (7 to 15) |
| Mozart, 15 | 77 / 70, +7 (1 to 14), barely | 80 / 68, +12 (9 to 15) | 45 / 29, +16 (11 to 21) | +10 (5 to 16) |
| Preludes, 15 | 80 / 70, +10 (4 to 17) | 76 / 62, +13 (10 to 16) | 43 / 20, +23 (14 to 31) | +15 (9 to 22) |
| Songs, 25 | 70 / 75, -6 (-13 to 1), ours ahead, unproven | 84 / 79, +5 (3 to 8) | 52 / 37, +15 (8 to 21) | +6 (0 to 13), unproven |

   The last column leaves out Mozart K. 333, first movement. Both programs change key far too often: about 610 and 640 times against the humans' 230.
   On the chorales, with our program not allowed to have learned the chorale it is graded on: key +4.8, root +7.6, all together +21.5.
4. **Two disputed ideas made no measurable difference in the trials:** adding up all explanations of the passing notes, and giving keys a usual length. So there is no reason to ask for an exception from L2-S31 now.

The small program is not design F. It is the shared skeleton: chord, inversion and key decided together; every key weighed; sounding notes; proper chances for which chord follows which; few weights, tuned on how much comes out right.

## The designs in plain musical language

| Design | The idea | Best part | Worst fault its critic found |
|---|---|---|---|
| **A. Our specification** | One best reading of the whole passage; key, chord, bass and passing notes decided together | A complete search that throws nothing away; every fact has one owner | Still holds chords across quick changes; hears a waltz bass as inversions |
| **B. All explanations** | A chord is supported by every way of explaining its passing notes | Yes-or-no chance of a new chord at every point | Leans to too few chords and sevenths; foreign bass counted three times |
| **C. Usual lengths** | Keys and chords have usual lengths, with a "pace" of harmony | A passage cut by the click is not punished at its edges; phrase starts as a sign of a new key | A held chord gets cheaper the longer it lasts: I and V7 on every beat become one long I |
| **D. Best combination** | Tuned directly to correct answers; answer chosen for each moment | Missing chord notes are paid once per chord | Its everyday setting is not faster; long suspensions nearly free |
| **E. Few values** | 53 values, theory instead of large tables, meant to travel outside Bach | Broken chords "echo": a note counts on while its chord lasts | Long chords swallow short notes; its time estimate was ten times too low |
| **F. Repaired draft** | A's search, E's and D's weighing of notes, C's edges and phrase starts, B's chance of a new chord | Gives the right answer in the seven cases the critics used, but its values were chosen knowing them | Quick changes over a still bass are still missed |

## What the small trials say

| Question | Result | How sure |
|---|---|---|
| Best explanation, or the sum of all? | No difference: 0.0 points (-0.1 to +0.1) on 122 chorales; at most 0.3 on other music | Sound for chorales |
| An ornament must be shorter than its chord | Root +0.4 to +0.6 on chorales, little elsewhere | Fairly sure |
| A price for chord notes that never sound | Root about +0.2 on chorales, but +1.5 in songs, +4.7 in preludes, +5.6 in Mozart | Clear outside chorales |
| Echo in broken chords | Mozart root +6.3, whole chord +14.8; chorales root -1.4, whole chord -5.3 | Its strength was a guess; must be learned together with the rest |
| A key change is likelier at a phrase start | Everything right: +0.8 to +1.0 | Fairly sure in chorales, where fermatas show phrases; most other music has none |
| Usual length of keys, beside phrase starts | 0.0 (-0.5 to +0.5) | Chorales only |
| Secondary dominants allowed as chords of the key | Key +2.5 to +3.1 | Clear on chorales |
| Which part makes the small program better? | No single one. The balance of the weights is the largest, then many small faults together. Made like ours in every tried part, it loses 72 % (61 to 85) of its lead | An imitation of our program, not the program itself |

Lesson: chorales alone cannot show which parts matter. The price for unheard chord notes looked worthless there and mattered most elsewhere.

## Against the counted causes of errors
From `designs_against_causes.md`; "cures" means that the rule behind the fault is gone, not that every error is.
- **Every design cures** keys thrown out before weighing, held notes ignored, and chords barred unless their root is struck.
- **F helps, on paper,** with a new bass under the same chord, dropped sevenths, passing notes, and keys left without need.
- **No design is shown to cure** the largest cause, chords held too long. F still misses quick changes over a still bass.
- Of twelve real error places drawn by lot, F would give the human answer at eight. That is an illustration, partly worked by hand.
- **To add to F and try:** how many voices take a new note; a cheap change when only the bass is new; long prepared suspensions; the echo; a bass that enters after the melody.

## The 223 ideas
Each has an outcome and a reason in `ideas/ideas_weighed_all_223.csv`: 82 are in a design, 61 are covered by another idea, 39 need a trial (described there; 4 of them partly tried today), 37 not now, 4 belong to a later step. These are judgments from reading.

## What must be measured to choose, cheapest first
1. ~~Run our program on the same 55 outside pieces.~~ Done, see point 3 of the answer.
2. **Grow the small program into F one part at a time.** Keep a part only if it helps on music not learned from, counted separately for chorales and other music.
3. **Quick chord changes over a still bass,** with as many true passing notes beside them.
4. **The echo with a learned strength,** on chorales rewritten as broken chords, then on Mozart.
5. **The key outside chorales:** what stops a key change for a passing V of V.
6. **Time.** For 300 bars F's paper bound is about 19 seconds for the best answer, but 6 to 19 minutes with a measure of sureness. Not timed.
7. **Only then, the untouched music,** once.

## Where F strains a ruling
Nothing needs an answer now; each comes with figures if its trial helps.
- **L2-S28, the bass is the lowest sounding note:** in a waltz or Alberti bass, the low note should go on counting after it stops.
- **L2-S38, values are learned:** a few are set by hand, because chorales cannot teach them.
- Smaller strains (L2-S20, S31, S32, S33, S36) are in section 9 of F.

## How sure this is
- One split of the chorales and rough tuning. The human labels are one analyst's.
- 37 of 371 chorales were dropped because score and labels did not fit. On 18 of them that could be compared, the small program led as well (root 93.9 against 86.4 %).
- The small program has known gaps: 9 chord types, sound instead of spelling, no augmented sixths, no written names such as V/V.
- Designers, critics and checkers are all Claude and can share a mistake. No musician has checked the examples.
- "All of these together" is not our usual "exact numeral" (52.6 %), which is stricter about written names.
- The 55 outside pieces no longer count as unseen. One was closed test music (Schubert, Gute Nacht); so was Das Wirthshaus, of which the designers saw 16 bars. List: `trial/program_on_55/pieces_no_longer_unseen.csv`.

## Files
`design_A` to `design_F`, `critiques/`, `designs_against_causes.md`, `ideas/`, `passages.md`, and `trial/`: `trial_best_vs_sum.md` with `check_of_trial.md`, `trial_outside_chorales.md`, `trial_which_part.md`, `trial_keys.md` with `check_of_keys.md`. Where a check corrects its report, the check holds.
