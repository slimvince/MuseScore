# The hunt for unnoticed faults, 25 December 2026

Read only: public master a8d1e7047b (during run 12). Nothing was written to the repository or run on Vincent's computer. No correctness in MuseScore itself was tested on screen; examples ran in the project's Python copy of the decoder, partly in the compiled C++ decoder.

## Answer
63 faults or new sides of faults were not on the lists: 23 wholly new, 40 whose cause or neighbour was noted but not this consequence. 6 weigh heavily, 28 medium, 29 little.
19 concern finding chord and key, 18 the learning, 17 what is written and shown, 9 tuning.
All 63 were checked by a second reader in the code or the stored data; some hold only in part (column `verdict`).

## The six heaviest
| | What goes wrong | Size | Step |
|---|---|---|---|
| N001 | A minor piece ending on a major chord: the home key is thrown out before it is weighed, and the last chord becomes V of another key. | 108 of 326 chorales; home key not tried in 105. With all 24 keys weighed, 83 became I in the home key. Not compared with the human labels; some may be real half closes. | 6 |
| N003 | The July weight search moved the human labels with every trial, so its gain on roots is not real. | On chorales not learned from: roots -0.6 points [-1.1, -0.2] against equal weights, not +1.5; local key +2.4 stays. | 7 (3 states the rule) |
| N004 | The shipped weights were best of 21 on misplaced labels; on corrected ones they are tenth. | Set random02: roots +1.0, key +1.0. Same chorales as learned from, so flattering. | 7 |
| N002 | An opened single part is analysed alone, without the other parts. | 24 chorales: same root as the full score 23 to 40 % of the time. | 4 or 2 |
| N005 | Chord symbols on transposing staves in written pitch carry the sounding name. | not measured | 11 |
| N006 | Nashville digits count from the found key, MuseScore from the signature's major key: another chord is stored and played. | 53 % of digits in the chorales, if that command is used | 11 |

## Clues for the rebuild
- N001: whatever limit replaces the six keys must keep the key of the chord before and the home key.
- N008 becomes live when step 2 puts the growing passage into the commands: silence must not count as a repeated answer.
- N024: the single note source of step 1.3 must keep all octaves.
- N016 to N023: counting rules for step 7. The key-change count (candidate C09) and M008 partly cancel each other; mend them together.
- N003, N023: cadence evidence was not shown to be harmful in July; on corrected labels it is about neutral.
- Correction to the second check's "good part" about weights found on the graded result: the key gain holds, the root gain does not.
- H11-34's stated cause and H06-19's size are corrected (2_checked_but_already_noted.csv: R1-03, R5-06).

## How many are still unseen
- The 11 blind readers found 24 of 33 bugs of list A and 58 of 81 of the second check that lay in their part: about 72 %.
- 46 of their 111 faults were seen by one reader only. The usual formula then gives dozens unseen, but it rests on few overlaps; pooled 69, by parts 117, including 32 that are on the older lists.
- Six further readers, who knew every noted fault, still found 40 distinct candidates, mostly in tuning, writing and learning, where few had looked; in choosing chord and key they found few.
- So: at least ten, perhaps some dozens. Each of the six heaviest was seen by one to three of 17 readers, so a heavy one may still be missing.

## Limits
No effect on right answers was measured for most. Most figures come from chorales. Severity is judgement. Grouping for the estimate was one reader's work in one pass.
Tuning and display items need Vincent's yes before anything is changed (rule of 24 December).

## Files
`1_faults_new_or_larger.csv` (63), `2_checked_but_already_noted.csv` (12), `overlap.csv` and `overlap_summary.md` (the estimate), `readers/` (raw notes of 17 readers), `confirm/` (second readers), `scripts_recount/` (their scripts), `ALL_NOTED.md` (what round two was given).
