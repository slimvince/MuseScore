# Why the present analysis goes wrong: first version, 25 December 2026

Preparation for step 5 of 12. Nothing in the program was changed; all was run in a separate environment, program at master c737f8e795.

## Answer
1. **It holds chords too long.** In the chorales this is the main cause in 29 % (24 to 35) of the wrong time: half a new bass under the same chord, half a real change of chord. In the classical pieces 20 % (15 to 26), and another 13.5 % (9 to 18) because the change comes at the wrong moment, often too early, on an upbeat or passing note.
2. **It gets the key wrong.** The key is wrong in 37 % of the wrong time in the chorales and 44 % in the classical pieces. In the classical pieces the usual fault is one: it leaves the key for a passing V of V or the like (26 %, 20 to 32). In the chorales it leaves too easily, comes too late or early, and stays too long, about equally.
3. **It drops sevenths.** 19 % (15 to 24) in the chorales, 10 % (6 to 14) in the classical pieces. In only 13 of the readers' 108 judgments of this kind was a held note named as a contributing cause.
4. **In classical textures it takes passing notes for chord notes** (12.5 %, 9 to 16) **and fails to gather broken or thin chords** (13 %, 8 to 18). In chorales 4 % and 1 %.
5. **It ignores held notes.** Main cause in 6 % in both; main or contributing cause in 15 % (11 to 19) and 12 % (9 to 16).

About a fifth of the "errors" in the chorales (21 %, 17 to 26) and 15 % (11 to 20) in the classical pieces are not clearly the program's: both readings are fair, the human label slipped, or only the notation differs.

## Counted: what is wrong, before any judgment
| Share of the music's time | Chorales (316) | Classical (90 of 100 drawn movements that got an analysis) |
|---|---|---|
| exact numeral and key both right | 52 % | 19 % |
| root right | 86 % | 61 % |
| key right | 82 % | 64 % |
| inversion right | 73 % | 42 % |

- 10 of the 100 classical movements got no analysis at all. Weighted by length and collection size: 15 % of the time. They are not in the shares above or below.
- In 62 % (chorales) and 56 % (classical) of the wrong time, the program's chord covers a moment where the human changes label.
- "Exact numeral" is strict: a missing figure 7 counts as wrong, and so does a cadential 6/4 named I instead of V.

## Judged: the main chord cause of 520 wrong places
Percent of the wrong time, 95 % margin in brackets. Average of two readers. The key causes in the next table overlap with these.

| Main chord cause | Chorales | Classical |
|---|---|---|
| new bass under the same chord missed | 16 (12-20) | 3 (1-6) |
| real change of chord missed | 14 (10-18) | 17 (12-23) |
| change at the wrong moment, or one too many | 4 (2-6) | 14 (9-18) |
| seventh dropped | 15 (11-20) | 6 (3-9) |
| seventh chord named as another chord (V6/5 as vii) | 4 (2-7) | 4 (2-7) |
| held note ignored | 6 (4-9) | 6 (3-10) |
| passing note taken as chord note | 4 (2-6) | 12 (9-16) |
| thin or broken chord not gathered | 1 (0-3) | 13 (8-18) |
| plain I written as V/IV, or the like | 5 (3-8) | 2 (0-4) |
| bass wrong for another reason | 2 (0-4) | 2 (1-4) |
| notation or grading | 1 (0-3) | 7 (3-10) |
| human label debatable or a slip | 2 (1-4) | 2 (1-3) |
| others together | 1 | 3 |
| the chord is right, only the key is wrong | 25 (20-31) | 10 (6-13) |

| Main key cause | Chorales | Classical |
|---|---|---|
| leaves the key without need | 10 (6-14) | 26 (20-32) |
| changes too late or too early | 8 (5-12) | 2 (0-4) |
| misses a change of key | 7 (4-11) | 2 (1-4) |
| a wrong key over a long passage | 2 (1-5) | 8 (4-11) |
| both keys are fair | 5 (2-8) | 3 (1-5) |
| others (major/minor, opening, human slip, grading) | 5 | 3 |

**How well the readers agree** (second reader blind, all 520): chord cause 87 % and 85 %, key cause 96 % and 94 %, who is right 89 % and 94 %. Both are Claude models with the same brief, so they can share a mistake. No human musician has checked them.

## Tried: what each cause costs in the chorales
Each trial changes one thing in a copy of the program's search (315 chorales; the copy gives the program's own answer in 313). Nothing was learned again. "All right" = exact numeral and key; today 52.6 %.

| Trial | All right, points | Root |
|---|---|---|
| given the human key | +13.2 (12.2 to 14.1) | +1.8 |
| given the human chord changes | -2.4 (-3.6 to -1.2) | +4.6 |
| given the human chord changes, all 24 keys weighed | +11.6 (10.6 to 12.6) | +5.2 |
| given both | +21.7 (20.5 to 22.8) | +5.3 |
| **all 24 keys weighed, not only six** | **+5.3 (4.5 to 6.1)** | +1.7 |
| **sounding notes instead of struck ones** | **+2.2 (1.5 to 2.8)** | +2.7 |
| both of these | +8.4 (7.5 to 9.4) | +4.2 |
| root need not be struck, foreign notes free, and the like | +0.2 (0.0 to 0.5) | +0.2 |
| major/minor mark in the file hidden | -0.3 (-0.4 to -0.1) | 0.0 |
| seventh chords found in the succession table, not learned again | -1.3 (-2.0 to -0.6) | -1.1 |

- **The six-key rule is the most costly single fault tried.** When more than six keys fit equally well, ties are settled by counting up from C. The human key is thrown out for 57 % of the time in B minor and 44 % in A minor, but 0.4 % in C major.
- **The major/minor mark hardly helps on the chorales**, so the worry that it makes our figures much too good is not confirmed there.
- **With the human key and changes given, about a quarter of the time is still wrong.** There the seventh repair does help (26.4 against 21.7), so it belongs with new learning, not before it.
- **The bass is read only at the first moment of a chord.** Taking the lowest note of the whole stretch is no cure (+1.6 points on inversion). The cure is to change chord when the bass changes its role.

## What this means for the design (step 5) and rebuild (step 6)
1. Weigh every key. This was ranked third in the plan with sounding notes second; in the chorales the trials turn the two around.
2. Decide the chord with its inversion, so that a new bass can begin a new label (already point 3 of step 6). Judge changes of chord on their own in the yardstick.
3. Judge chord notes against passing notes while choosing (point 4 of step 6). The plan calls the evidence weak; for classical music it is now clearly stronger.
4. Make leaving the key dearer when an applied chord explains it. Classical music needs this most.
5. Sevenths: repair the lookup and learn again together, never the repair alone.
6. A missing item: how a broken chord is gathered, and a bass that enters after the melody.

## Limits
- The trials are chorales only, on the music the values were learned from. They show causes, not the gain to expect. No trial was made on classical music.
- The human labels are one analyst's answer. Shares are of time, not of number of chords.
- Classical shares are weighted to all 586 movements in ten collections, but rest on 67 movements; string quartets and long movements weigh most.
- Causes overlap when one voice moves over a held chord; the brief fixes an order, so the split between "new bass", "seventh dropped" and "held note" is partly convention.
- One chorale (bwv194.6) has its human labels in another key than the notes. It is in the counts and the sample (2 places), not in the trials.
- Trials with whole pieces were needed because the errors were counted over whole pieces; they ran outside the program.

## Found on the way
- The comparison script of "Prove nothing worthy is lost" misreads figures written 6/5, 4/3 and 6/4, so its inversion figures are slightly off (73.8 % there, 72.9 % here). The first readers saw wrong marks for sevenths and inversions; the sample and the shares do not depend on them, and the second readers saw the corrected marks.
- The human labels of Beethoven op. 18 no. 3, fourth movement, overlap and are out of step at one place read (DC104). Chorale bwv317 has "d" for a passage in D major. bwv194.6 as above. To be checked in step 3.
- The movements in `classical_movements_used.csv` have now been looked at and must belong to the open part when step 3 divides the music.

## Files
`every_place_two_readers.csv` (520 places, both answers with reasons), `shares.csv`, `trials.md`, `trials.csv`, `trials_check.md`, `dossiers2/` (the notes of every place), `BRIEF.md`, `classical_movements_used.csv`, `tools/`.
