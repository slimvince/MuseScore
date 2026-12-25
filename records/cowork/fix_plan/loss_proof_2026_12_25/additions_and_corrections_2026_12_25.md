# Additions and corrections to the saved list (25 December 2026)

For the thread that owns the fix plan. The saved list is `ms_deletion_loss_check_2026_12_25/what_would_be_lost_2026_12_25.md` (ids R..). Ids P.. are in `additions_from_second_reading.csv`, ids H.. in `history_every_find.csv`, both here, with rebuild details and code places. Old code: master c737f8e795. "Old analysis" = the rules to be deleted; "present analysis" = the one in use.

## 1. What to add before the deletion

These go away with the deletion and are not (or not fully) in the saved list. None is of high worth.

1. **Repeated notes in passing motion** (P01-74, medium; step 6.4). C-D-D-E over a C chord: both D's are passing. The old rule counted a neighbour on the same pitch as a leap, so the middle one of three was always taken as a chord note. The present analysis does the opposite: it counts a repeat as a step (`jointfactadapter.cpp:362`), so every repeated chord note looks like it moves by step. Wanted: look through the repeats to the first different pitch on each side, or keep "same pitch" as a class of its own. The specification leaves it open (OQ-L2-21).
2. **Closes whose leading tone does not rise** (P02-68, medium; steps 5, 9). In V-I closes of chorales the leading tone of an inner voice often falls to the fifth of the tonic chord, or another voice takes the tonic. The old rule then heard no cadence at all, even with bass 5-1, a seventh and a fermata. A rising leading tone may be evidence that adds; it must not be a condition. Test: G-B-D to C-G-E-C with the B falling to G, bass G-C, fermata: a full close.
3. **Exact note sets for major against relative minor** (P09-46, P09-24, P07-08; low, but R12-01 points only to lines in a file that is deleted). Equal lengths, first note is the bass:
   - no sharps or flats: C E G B, C E G, C E G D give C major; A C E G, A C E, A E give A minor. One sharp: G B D gives G; E G B gives E minor; a half-note G in the bass with E and B gives E minor. Two sharps: D F# A gives D; B D F# gives B minor; a half-note D in the bass with B and F# gives B minor. One flat: F A C gives F; D F A gives D minor. Two flats: B♭ D F gives B♭; G B♭ D gives G minor. Three flats: E♭ G B♭ gives E♭; C E♭ G gives C minor.
   - Am Dm E Am Dm E Am gives A minor. C F G C F C gives C major and never leaves C major/A minor. Am Dm F G C gives C major. Am Dm F E Am gives A minor.
   - three inner closes G-C, then one close E-Am (with G#) that ends the phrase, gives A minor.
4. **C E♭ G# against C E♭ A♭** (P07-27, low). Spelled with G# the hand-checked lists expect C minor with raised fifth; spelled with A♭ it is A♭ major over C. Places: jazz list bars 30 and 44, standard list bars 8 and 10.
5. **Taking the lowest note of a whole joined stretch as its bass made the old analysis worse**, compared with keeping the bass of the stretch's first part. Measured here (mechanism 163 in `old_parts_switched_off.csv`). Evidence for the structural bass in L2-S28; the reverse was also measured as harmful earlier (bass struck at the start rewarded: +7, +4, +3 wrong inversions). So neither rule works alone.
6. **Test places for thin passages** (from a deleted comment): only root and fifth sound and the human reads a tonic triad: bwv20.7 bar 16 beat 1, bwv227.1 bar 11 beat 3, bwv245.40 bar 27 beat 3, bwv384 bar 4 beat 3, bwv422 bar 14 beat 1.
7. **Textbook inversion examples** (score deleted earlier; notes and expected numerals in `branches_and_earlier_deletions.csv`), including the cadential 6/4 after IV, ii, vi and I. Compare with the book before use.
8. The other low items: every row of `additions_from_second_reading.csv` with `goes_with_the_deletion` = yes.

## 2. Corrections to the saved list

1. **R02-22, moves to the subdominant.** The entry says the guard mended Mozart K. 279 and BWV 806. That was the forecast. When it was built it mended 0 of the 3 named openings, because the home key it relied on was itself unsteady (`cc_b2_subdominant_guard_report.md`). With a sure home key required: 47.0 to 48.8 % of the claimed key changes right, 33.4 to 33.0 % found. The entry also proposes a test never made: ask for a seventh (C7 before F). It was made and rejected: 48.6 % right, 33.3 % found.
2. **Secondary dominants (A1).** The old labels' gain was all half-credit: fully right numerals went from 4,132 to 4,133. Most wrong labels stood where the human wrote a new key. So the trial in step 5 must weigh "secondary dominant" against "new key", and count fully right numerals.
3. **R04-06, no chord from fewer than three of its own notes.** 58.4 to 77.0 % came from leaving 53 % of the music unnamed. At equal coverage 66.9 %; over all the music 68.0 against 73.8 %.
4. **R17-13 and R08-16, keeping the seventh to the numeral.** +7.8 and +7.9 were forecasts. When built, fully right numerals fell from 21.0 to 19.1 %, because a bare V had matched by accident. The repair is still right; a drop there is no argument against it.
5. **R02-10, foreign notes against a key.** Better keys (+57, +73 passages), but not one more chord root right, and K. 279 stayed in F. It was built in and taken out again.
6. **R03-18, R03-35, the reward for the previous root.** It was in use while boundaries were searched; bwv355 bar 15 went wrong when it was refused.
7. **R01-01, pedals.** `keyboardPedalS` is the letter S of the sostenuto pedal. The old code has no test for the soft pedal; only a comment in a test says so.
8. **R03-33**: the fourth plays no part in the "third omitted" repair. **R12-15**: the second key decision uses a fresh reading of the notes, not the earlier final key. **R04-20**: "planned, not built" is wrong; a spelled key fit was built and gained about half a point.
9. **R10-24**: how sure we were of the previous chord was studied; no limit separated good cases from bad.
10. Entries that only say "see the lines cited" in a file to be deleted need the content itself. R12-01 is the worst; it is written out above.

## 3. Measured results the plan does not hold (records stay; only the pointer is missing)

- **Bass moving by step** as evidence for an inversion: 46 to 33 wrong roots of that kind.
- **Bass and chord chosen together, with credit for a complete triad:** 188 to 46, the largest single gain of the old analysis on chorales.
- **Next root a fifth below:** 33 to 27 wrong roots on the chorales (117 to 68 with the jazz settings of that time, on the same chorales). It worked only when at least four different notes sound.
- **Thin moments may be chords, together with stricter rules for diminished sevenths:** roots 46.8 to 53.8 % on ten collections other than chorales. The share of each is unknown.
- **The bonus for a chord on its own bass** threw out the right inversion before it could be compared. Without that, and with a strong fourth required for suspended chords: wrong inversions 12.1 to 8.1 %, wrong suspended chords 5.2 to 2.2 % of the places compared.
- **Inversion evidence also for augmented and half-diminished chords:** 177 to 128 and 32 to 21.
- **Long notes for the key:** letting them count more removed 504 of 2,070 wrong keys when the file's major/minor tag was hidden, and added 435 when it was read. It was refused because the tag was read. The rebuild will not read the tag, so it deserves a new trial.
- **A gentle lean on the key signature** instead of a fixed frame cost 1.0 to 1.4 points. Noted then and never tried: ask whether the written key has cadences of its own (bwv265, bwv176.6).
- **Old scores with one accidental too few:** the right tonic in 57 of 78 with the special correction, 62 of 78 in the present analysis without it. The correction helps in major (36 against 28 of 42) and harms in minor (21 against 34 of 36).
- **Rules that never act in chorales can still be right elsewhere** (Mozart K. 310, Chopin). Don't discard a rule on chorales alone.
- **Counts such as "this rule cost 3 places"** in the old notes missed 15 to 56 times as many true errors. Don't use them as sizes.

All 803 finds, with sources, are in `history_every_find.csv`.

## 4. What the music shows about the present analysis (step 5)

On all 316 chorales with a human analysis (old and present, same build, same grader), shares of the music's length:

| | old right | present right | old right and present wrong |
|---|---|---|---|
| root | 72.5 % | 86.3 % | 6.3 % |
| triad | 72.0 % | 86.0 % | 6.2 % |
| inversion | 62.2 % | 73.8 % | 10.6 % |
| local key | 67.4 % | 82.2 % | 7.8 % |
| numeral, at least half right | 50.9 % | 72.2 % | 9.9 % |

- **Roots.** At 88 % of these places (925 of 1,057 beats) the triad the human wrote sounds complete in that short stretch. No special rule of the old analysis is needed to hear it. In 883 of the 1,057 beats the present analysis holds one chord across a change that the human hears. Nearly all of these chords last an eighth or a quarter. The commonest single case is the human's ii6/5 read as IV (A17).
- **Inversions.** In 958 of 1,757 beats the present root is right but the bass's role is wrong: mostly I and I6, V and V6, or V2 and V in succession, read as one chord with one bass.
- **Keys.** The present key is then the relative (520 of 1,310 beats), the key a fifth below (408) or a fifth above (211). The old analysis was right there mostly through notes nearby: a window of a bar on each side.

**One part held the old analysis back more than all others: joining every chord shorter than a quarter to the one before.** Measured on 90 of the chorales (drawn at random), with that part switched off and nothing else changed:

| | old as it was | old without that part | present |
|---|---|---|---|
| root right | 73.0 % | 84.2 % | 85.4 % |
| inversion right | 62.1 % | 71.8 % | 72.8 % |
| numeral at least half right | 52.5 % | 60.1 % | 71.8 % |
| root right where the present is wrong | 6.3 % | 9.4 % | |

At seven eighths of those last places the human's triad sounds complete, and most last a quarter or less. Two cautions: the old analysis then makes 1.8 times as many chords (4,911 against 2,756), and shares of length don't punish needless changes. And the present analysis learned its values from chorales. So this is a reason to try the present analysis with freer chord changes, not a reason to keep the old one. A minimum chord length must not come back in any form (it was also harmful on the present analysis: numerals 62.25 to 61.17 %).

The first two points and this one say the same thing: the present analysis changes chord too seldom. The trial in step 5.1 with the human's chord boundaries will show how much this costs. Every place is in `old_right_present_wrong_places.csv`.

## 5. Possible faults in code that stays (found by reading, not run)

- A note that enters a second ending through a tie may be lost (`note_model.cpp:405`, P06-60).
- One moment that no short stretch can cover leaves the whole piece without any analysis (P11-31; known as OI-215, OI-227; here is the cause).
- The opening key is never written beside the numerals (P06-16).
- The present analysis takes the lowest STRUCK note as bass, not the lowest sounding one (`jointdecoder.cpp:74-117`; specification S-50 is right).
- A test expects the Nashville number "1/5" for C over E (P10-34).
- Tuning: single-note tuning ignores reference marks, ties and the no-split setting (P06-69). Not about the inference: ask Vincent before touching it.
