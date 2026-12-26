# Known bugs

> Generated from the open-items register by `tools/audit/gen_known_bugs.py`. Do not edit: change the item's own file in `open_items/` and run the tool.

85 known bugs. A bug is something the program does other than what the music, a decision or the specification asks for. "Step" is the step of the 12-step plan that fixes it.

## A. How chords and keys are found (39)

The most harmful first, by judgment.

**A1. Only struck notes count, not sounding ones.** The analysis goes through the score from one change of notes to the next; each such point is called a moment here. At each moment, only the notes struck there count as evidence. A held bass or chord note is noticed only when the program checks whether a chord note is missing. The bass it uses is the lowest struck note, so a held C under a new E and G gives E as the bass.

*Known:* Read in the code, and counted. *Effect:* The bass has another name than the true one at 21 % of the moments in the chorales (15 % of the time). In 38 % of the seventh chords that human analysts name, the root is not struck within the chord; that was counted before the labels were moved to their right places, so it may shift. What it costs in right answers is not measured. *Step:* 4 and 6. *Item:* OI-228.

**A2. Chords are thrown out before they are weighed.** A chord may only be considered if its root is struck, if at least two of its notes are struck, and if few foreign notes are struck. A chord that fails is gone, however well it fits its surroundings. Where nothing passes for long enough, the whole piece gets no analysis.

*Known:* Seen in runs. *Effect:* 52 of 586 classical movements and 13 of 23 large scores get no analysis at all. The cost elsewhere is not measured. *Step:* 6. *Item:* OI-215, OI-188, OI-227.

**A3. Only six keys are considered at a time, and ties favor keys near C.** For each stretch of notes, only the six keys that share the most notes with it are kept. A plain triad fits eight keys equally well, and the tie is settled by counting upward from C, not by music. So a C minor chord alone can be the tonic of C minor, but an A minor chord alone can never be the tonic of A minor. The same holds for the tonic chords of A, B flat, B and A flat, major and minor. The only exception is the major key of the key signature, which is always kept.

*Known:* Read in the code, and seen in the program's own stored results. *Effect:* In the stored results for the 326 chorales, the bare tonic chord is read as the tonic 201 times in G minor and 142 times in D minor, but 0 times in A minor and B minor, although both keys are common there. In a trial on 12 chorales, loosening this limit and the limit of four moments together gave +2.2 points on the local key and -0.6 on roots. *Step:* 6. *Item:* OI-244.

**A4. The file's major/minor tag is read, and has the largest weight.** Many score files say, invisibly, whether the piece is major or minor. The analysis uses it once, at the opening, and gives it more weight than any other single piece of evidence. A file without it, or with a wrong one, gets a different analysis. The specification says the tag must not be read.

*Known:* Read in the code. *Effect:* 325 of the 326 chorales carry the tag, so our figures may be too good. Not measured yet; step 3 measures it. *Step:* 3, 4 and 6. *Item:* OI-247, OI-94, OI-357, OI-363.

**A5. The key signature itself is almost ignored.** Without the tag, the key signature hardly matters. It is read once, from the top staff at the start, and a later change of signature is never seen. The specification wants a gentle lean, at the start and at every change.

*Known:* Read in the code. *Effect:* Not measured. *Step:* 4 and 6. *Item:* OI-247, OI-94, OI-357, OI-363.

**A6. Beats are wrong in many meters.** The meter at the start is used for the whole piece when beat strength is worked out. In 6/8 the second main beat counts as weak, and 3/8 and 7/8 bars are cut to a wrong length. When a bar is written in two parts, for example around a repeat or a fermata, its real first beat is read as weak and the start of its second part as strong. One irregular bar shifts every later downbeat until the meter changes.

*Known:* Read in the code. *Effect:* 208 of the 326 chorales contain a bar in two parts. Irregular bars occur in 18 of 186 extra scores. The effect on the answers is not measured. *Step:* 4. *Item:* OI-248, OI-249, OI-408.

**A7. The learned habit "V goes to V7" is never found.** The program has learned how often V is followed by V7. It removes the 7 before it looks the move up, so it finds nothing. The same happens with every move to a seventh chord, and when a piece or a new key opens on one. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Read in the code. *Effect:* 0 matching entries. The table has a low weight, so this is a handicap, not a ban. Cost not measured. *Step:* 5 and 6. *Item:* OI-455.

**A8. Learned from labels in the wrong place.** The program's values were learned when many human chord labels were lined up with the wrong beat. The grader has been corrected since, but the learned values have not.

*Known:* Seen in runs. *Effect:* Moving the labels to their right places raised the measured root figure by more than 6 points. What learning again gives is not measured. *Step:* 7. *Item:* OI-422.

**A9. Learning looks at root and key only.** The values were tuned to get root and key right. Whether the chord is a seventh chord or inverted did not count, although the ruled goal is the whole chord label. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Read in the code. *Effect:* Not measured. *Step:* 7. *Item:* OI-456.

**A10. The learning gives a different answer each time.** Learning was started from 21 different points and ended in 21 different sets of values. Which one ships was partly luck.

*Known:* Seen in runs. *Effect:* 21 starts, 21 results. *Step:* 7. *Item:* OI-191.

**A11. 42 % of human chord moves have no learned value of their own.** When the program has too few examples of a move from one chord to another, it falls back on one value shared by all rare moves. That happens for 42 % of the moves in the human analyses.

*Known:* Counted. *Effect:* 42 %. Its effect on the answers is not measured. *Step:* 7. *Item:* OI-189.

**A12. The program does not decide what is a chord note and what is a passing note.** It counts how many notes are foreign to a chord, but never says "this is a suspension" or "this is a passing note" while it chooses. So a suspended fourth can pull the reading to another chord, and a ninth cannot be told from a passing note.

*Known:* Read in the code. *Effect:* Not measured. A sign of it: in 27 % of the time with wrong roots, the root is a fourth too high. *Step:* 6. *Item:* OI-55, OI-194.

**A13. Steps are judged against the wrong voice.** Whether a note moves by step is judged against the nearest note anywhere in the part. In a piano part the two hands are mixed. A repeated note also counts as a step.

*Known:* Read in the code. *Effect:* Not measured. *Step:* 4 and 6. *Item:* OI-74, OI-72.

**A14. The inversion is never decided.** The program chooses a chord without its inversion and afterwards reads the bass from the chord's first moment. If the bass moves within the chord, or is held from before, the figure is wrong.

*Known:* Read in the code. *Effect:* Exact Roman numerals, figure included, are right for about 53.5 % of the time in the chorales. The share caused by this is not measured. *Step:* 6. *Item:* OI-77.

**A15. Doubled notes count twice.** If the same note sounds in three octaves, it counts three times. An orchestral doubling can therefore change the chord.

*Known:* Measured on 12 pieces. *Effect:* Doubling notes in octaves changed the reading in 13.2 % of the stretches tested. The way to count them is designed in step 5. *Step:* 5 and 6. *Item:* OI-277.

**A16. A held arrow key still gives one reading per step.** The ruling of 2026-12-25 19:19 says no inference while the score is being changed. Run 13 stops readings during a drag, note input, text editing and a grip, but a held arrow key still gives a reading at each step, since arrow keys reach the program as shortcuts the gate does not see. A number held down in the Properties panel also reads at each step; it is left for step 2. Planned: Run 14, piece Q, item 3: an automatic key repeat (key press or shortcut) marks a change in progress; the release, focus loss or window deactivation ends it with one reading; no timer. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Seen in run 13 (its report §4) and read in the code. *Effect:* Readings during a held key; slowness, no wrong answer once released. *Step:* 1. *Item:* OI-495.

**A17. The length of a note does not count.** A sixteenth note on a beat weighs as much as a whole note there. The beat does count, but only as one of four rough classes, and those are wrong in many meters (see "Beats are wrong in many meters").

*Known:* Read in the code. *Effect:* Not measured. *Step:* 6. *Item:* OI-58, OI-82.

**A18. Same music, other key, other answer.** The program keeps one fixed spelling for each key and does not see F sharp and G flat as different. Music moved to another key, or respelled, gets a different analysis.

*Known:* Measured on 12 pieces. *Effect:* Only 66 % of the 1,224 stretches tested kept their reading. *Step:* 6. *Item:* OI-243, OI-15.

**A19. A chord can be at most four moments long.** A chord may cover no more than four changes of notes. A longer chord must be cut, and then the same chord follows itself as if it were two.

*Known:* Read in the code, and counted in the stored results. *Effect:* 353 of 12,737 neighboring pairs are the same chord twice. Cost not measured. *Step:* 6. *Item:* OI-226.

**A20. Notes in the upbeat bar are thrown away.** The analysis drops every note before the first full bar. A click on such a note gets an answer only from the bars after it.

*Known:* Seen in a run. *Effect:* All 45 clicks in upbeat bars began empty. Reading them can give at most about 0.75 points on roots in the chorales. *Step:* 4. *Item:* OI-447.

**A21. Drums, hidden and silent notes are analyzed.** Percussion, notes on hidden staves and notes set not to play count as harmony.

*Known:* Read in the code. *Effect:* Not measured. *Step:* 4. *Item:* OI-245.

**A22. The new mark reader takes "senza rallentare" for a slowing.** Run 12's new reader of marks lists "senza rallentare" (without slowing) as a slowing, so a later phrase-end clue would fire where the composer says the opposite. Also needed before the analysis uses the reader in step 4: one rule for how fermatas are counted, since the old and new readers differ in form. Planned: Run 13, piece K, item 2, fixes the denied slowing with a test; the fermata rule is step 4. *Resolution belongs in the INDEX row; dated notes may be appended here.* **2026-12-26 (Cowork, run 13's report §9):** the denied slowing is fixed in run 13 with a test; the fermata rule stays with step 4.

*Known:* Seen in run 12 (R's comparison on 43 scores). *Effect:* None yet: the analysis does not read the new reader before step 4. *Step:* 1 and 4. *Item:* OI-489.

**A23. A tied note counts as struck again.** Each part of a tied note is read as a new note. A long held note therefore votes again at every tie.

*Known:* Read in the code. *Effect:* Not measured. *Step:* 4. *Item:* OI-239.

**A24. After a change of key, the chord before is forgotten.** V of G followed by G as the new tonic is a strong link. At a key change the program weighs almost only the change itself and what the new key usually opens with. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Read in the code. *Effect:* Not measured. *Step:* 6. *Item:* OI-457.

**A25. All distant key changes cost the same.** Beyond two steps on the circle of fifths, every change of key has the same price. From C, moving to A major is as cheap as moving to F sharp major. The specification wants the price to rise with the distance. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Read in the code. *Effect:* Not measured. *Step:* 6. *Item:* OI-458.

**A26. Some chords are missing or incomplete.** German and French sixths are scored with only the three notes of the Italian one, so their fourth note counts as foreign. The Neapolitan and the augmented sixths are weighed without their bass or missing notes, and an augmented sixth gets the tonic as its root. A ninth is never a chord note. V of V of V cannot be expressed.

*Known:* Read in the code. *Effect:* Not measured. *Step:* 6. *Item:* OI-201, OI-267.

**A27. A silence does not exist.** Rests are skipped, so a chord before a long rest and the one after it count as direct neighbors. The user ruled on 5 October (Ruling 2) that a rest in any voice is evidence and that a complete silence is weighed too. Step 5 designs only the form and the weights.

*Known:* Read in the code. *Effect:* Not measured. *Step:* 5 and 6. *Item:* OI-239.

**A28. Repeats and endings are read straight through.** The first ending is followed by the second as if they were played one after the other. The specification wants each to follow from the bar that really precedes it.

*Known:* Read in the code. *Effect:* Not measured. *Step:* 4 and 6. *Item:* OI-250.

**A29. Bars with a repeat sign (%) are read as empty.** The music that the sign stands for is missing from the analysis. How to read it is not ruled yet; you are asked in step 4.

*Known:* Read in the code. *Effect:* Not measured. *Step:* 4. *Item:* OI-252.

**A30. A tremolo between two notes is read as two chords.** Two notes that alternate fast sound together. The program reads one after the other, each at half length. How to read it is not ruled yet; the plan asks you only if no source settles it.

*Known:* Read in the code. *Effect:* Not measured. *Step:* 4. *Item:* OI-251.

**A31. Phrase signs are hardly read.** Breath marks, double bar lines and the final bar are not read at all. A fermata is attached only to the voice it is written over, although the program partly makes up for that by looking at all voices at the moment. The specification wants every such sign to count for everyone.

*Known:* Read in the code. *Effect:* For fermatas probably small. Not measured. *Step:* 4. *Item:* OI-253.

**A32. Equally good readings are decided by rounding.** When two readings get the same score, the tiny rounding of the computer picks one. This was seen in pieces without the major/minor tag.

*Known:* Seen in a run. *Effect:* Not measured. *Step:* 5 and 6. *Item:* OI-450.

**A33. Grace notes are not used as evidence.** The specification lets them count. The program skips them. **2026-12-25 (Cowork, run 12's report §9 item 8):** run 12's D read in the code that the analysis also reads the notes of a hidden part. Not measured.

*Known:* Read in the code. *Effect:* Not measured. *Step:* 4 and 6. *Item:* OI-245.

**A34. Uneven tuplets create false moments.** Groups of 7, 9, 11 or 13 notes do not divide evenly, and the rounding leaves tiny extra moments that are read as chord changes. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Read in the code. *Effect:* The pattern occurs in 23 of 186 extra scores. Its effect is not measured. *Step:* 4. *Item:* OI-459.

**A35. Guitar tablature linked to a staff counts twice.** If a score shows the same music as notes and as tablature, every note is read twice. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Read in the code. *Effect:* 6 of 186 extra scores have tablature, 5 of them beside the same music in notes. *Step:* 4. *Item:* OI-460.

**A36. Our own chord track is read as music if it has been renamed.** The program recognizes the chord track it wrote only by its name. After renaming, it analyzes its own answer.

*Known:* Read in the code. *Effect:* Not measured. *Step:* 4. *Item:* OI-48, OI-61.

**A37. Some values were set by hand.** Three lowest probabilities (0.02, 0.01 and 0.05) were picked, not learned. The rule is that such values are learned. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Read in the code. *Effect:* Not measured. *Step:* 7. *Item:* OI-461.

**A38. Notes in unison have no fixed order.** When two voices have the same note, their order can differ between a passage and the whole score, and so can the answer. The fix is built and held until step 2.

*Known:* Seen in a run. *Effect:* 4 of 544 scores change; 65 more could not be checked. *Step:* 2. *Item:* OI-448.

**A39. How sure the program is, is not a real certainty.** The program publishes the bare difference between its two best scores where a number from 0 to 1 is promised. Nobody can read it as "80 % sure".

*Known:* Read in the code. *Effect:* Not measured. *Step:* 8. *Item:* OI-231.

## B. Too much read, too slow, or silently failed (4)

**B1. Commands still read the whole score.** Clicking, the menu, the chord track and tuning still analyze more than was asked for. The chord track also collects all notes of the score, and the menu numerals always look a fixed distance ahead. **2026-12-25 (Cowork, run 12's report §9 item 6):** annotation and tuning build a whole-score note model whose tones they never read (run 12, reviewer V3). Run 13's piece W2 leaves annotation's out; tuning's is not touched, because tuning is not inference and the user is asked first (rule of 2026-12-24 20:16); it goes with step 2. Run 13's piece S moves the status bar's one-note request to the passage reading. **2026-12-26 (Cowork, run 13's report §9):** the chord track's and the regions' own whole-score note collections are gone from the present path (run 13, W2). Annotation, chord track and tuning commands still ask for the whole score until step 2.

*Known:* Seen in runs. *Effect:* A condition you have set; it does not change the answers by itself. *Step:* 1 and 2. *Item:* OI-445, OI-203, OI-212, OI-387, OI-401, OI-437.

**B2. A failed analysis is reported as success.** When the analysis finds nothing, the program says it went well, and MuseScore shows nothing. You cannot tell a failure from an empty passage. *Resolution belongs in the INDEX row; dated notes may be appended here.* **2026-12-25 (Cowork, run 12's report §9 item 8):** 13 of 23 large scores give an empty analysis without an error (run 12's D).

*Known:* Read in the code. *Effect:* It hides every empty piece above. *Step:* 2. *Item:* OI-462.

**B3. Growing by note changes reads on through a silence.** With that kind of step, the search for the next change goes on through a rest, up to the safety limit. The step now chosen, one bar at a time, is not touched by it.

*Known:* Seen in a run. *Effect:* No effect with the present setting. *Step:* 2. *Item:* OI-446.

**B4. Slow parts.** The learned tables are read from text again for every request, preparing the notes slows down sharply with length, and the search itself compares texts instead of numbers.

*Known:* Read in the code and timed. *Effect:* About 10 ms per request for the tables; the others matter on long passages. *Step:* 2 and 6. *Item:* OI-214, OI-216, OI-217.

## C. Cadences, key areas and pivots (6)

They come from old rules that stay until step 9.

**C1. Every V to I is called a perfect cadence.** Where the key is certain enough, every V to I is called a perfect cadence, even when a chord is inverted or it happens in the middle of a phrase. So is every plain diminished chord on the leading tone that goes to I. In the same way every IV to I is called plagal. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Read in the code. *Effect:* Not measured. *Step:* 9. *Item:* OI-463.

**C2. Deceptive cadences are never marked in minor.** The rule demands a minor chord on the sixth degree. In minor that chord is major, so V to VI in A minor (E to F) gets no mark. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Read in the code. *Effect:* Not measured. *Step:* 9. *Item:* OI-464.

**C3. Half cadences only at the end of the selection.** A half cadence in the middle is never marked, and a selection that happens to end on V gets one if the key is certain enough. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Read in the code. *Effect:* Not measured. *Step:* 9. *Item:* OI-465.

**C4. A half-diminished seventh on the leading tone never makes a cadence.** Only the plain or fully diminished chord counts. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Read in the code. *Effect:* Not measured. *Step:* 9. *Item:* OI-466.

**C5. Key areas are shown by limits copied from the old analysis.** Which key areas and cadences are shown depends on two fixed limits, chosen so that they appear as often as in the old analysis. A key change below the limit has no mark. When you add Roman numerals, the opening key is never marked. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Read in the code. *Effect:* Not measured. *Step:* 7 and 9. *Item:* OI-467.

**C6. Pivot chords are searched twice, by different rules.** The two searches can disagree, and a pivot label hides the mark of the key change. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Read in the code. *Effect:* Not measured. *Step:* 9. *Item:* OI-468.

## D. Display, menus and commands (16)

Nothing here is fixed before the user says yes, item by item.

**D1. Two writers of Roman numerals disagree.** The menu and the score can show different numerals for the same chord. V of V comes out empty in the menu, and V7 of IV as a kind of VII. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Read in the code. *Effect:* Not measured. *Step:* 9. *Item:* OI-469.

**D2. Augmented sixths are shown as a plain major chord.** Because the program takes the tonic as their root, an augmented sixth in C major gets the symbol of a C major chord over a foreign bass.

*Known:* Read in the code. *Effect:* Not measured. *Step:* 9 and 11. *Item:* OI-201, OI-267.

**D3. Some roots are spelled wrong.** In E minor the chord on the leading tone is shown as E flat diminished instead of D sharp. Known spellings are sometimes overwritten.

*Known:* Read in the code. *Effect:* Not measured. *Step:* 9 and 11. *Item:* OI-114.

**D4. The chord track labels E minor as the dominant key of C major.** It compares only key signatures, and E minor has the signature of G major. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Read in the code. *Effect:* Not measured. *Step:* 11. *Item:* OI-470.

**D5. The chord track goes its own way after the analysis.** It writes an unchanged chord again after two quarter notes or more, and it searches for borrowed keys by itself, so it can differ from the analysis. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Read in the code. *Effect:* Not measured. *Step:* 11. *Item:* OI-471.

**D6. Nashville numbers show "?" or a wrong bass.** Every chord outside the key becomes "?", and almost every bass number is wrong: C over E in C major is written 1/5 instead of 1/3.

*Known:* Read in the code. *Effect:* Not measured. *Step:* 9 and 11. *Item:* OI-113.

**D7. In German spelling a flat bass disappears.** C over C flat is written "C" instead of "C/Ces".

*Known:* Read in the code and confirmed by an existing test. *Effect:* Not measured. *Step:* 11. *Item:* OI-149.

**D8. "Tune as" ignores the reading you pick.** The menu offers one entry per reading, but the choice is thrown away and the first reading is used. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Read in the code. *Effect:* Tuning. *Step:* 11. *Item:* OI-472.

**D9. The checkbox "Analyse for key/mode" does nothing.** No code reads it. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Read in the code. *Step:* 11. *Item:* OI-473.

**D10. Selection is not highlighted and the spacebar does not play.** You reported it on 27 July after the switch to the present analysis. The cause is not known. **2026-12-25 (Cowork, run 12's report §4 and §9 item 7):** run 12's D found the cause of the July fault: selecting one note makes the status bar analyze the whole score on the main thread before the screen can update, 2 to 35 seconds on ordinary scores, at the first note after opening or editing and again at every mouse move while a note is dragged. Run 13's piece S reads the passage instead; how it behaves during a drag is the user's choice. **2026-12-26 (Cowork, run 13's report §4 and §9):** the status bar now reads a passage around the selected note (run 13, piece S): first click 0.3 to 3.5 s on 14 ordinary scores (was 2.1 to 33.9 s), 3.8 s on the Mass (was 888.5 s). The commands still ask for the whole score until step 2. A held arrow key still reads at each step: OI-495.

*Known:* Reported by you. *Step:* 1. *Item:* OI-206.

**D11. Replacing a chord symbol changes a list while it is being read.** This can crash. It happens when a symbol is added over an existing one. **2026-12-26 (Cowork, run 13's report §9):** now seen: writing a chord symbol where the score already has one crashed on Grieg op. 12 no. 1 and op. 43 no. 5. Run 13's crash came through `addHarmonicAnnotationsToSelection` (`notationcomposingbridge.cpp:1563`), the command that writes the analysis's symbols into a selection, where symbols already existed; its cause is not yet found, and the two loops this item names (`notationinteraction.cpp:8234`, `:8345`) are only the place read in the code. Run 14's piece O finds the cause without changing anything; the fix is annotation, not inference, so it waits for the user's yes (rule of 2026-12-24 20:16).

*Known:* Read in the code. *Effect:* No crash seen. *Step:* 11. *Item:* OI-397.

**D12. A crash when a hidden piano part was made visible.** Seen once, in a 60-bar arrangement, and parked until it comes back. The test that would settle it needs the old analysis, which step 1 deletes.

*Known:* Seen once. *Step:* no step. *Item:* OI-211.

**D13. The status bar keeps old text after a display setting changes.** Since run 13, after a status-bar display setting is changed, the selected note keeps its old text until another note is selected or the score is edited. Run 13 caused it; before, the text was redone at once. Planned: Run 14, piece Q, item 1: restore what the program did before run 13 and change nothing else. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Seen in run 13 (its report §7). *Effect:* Out-of-date text; the analysis is not affected. *Step:* 1. *Item:* OI-493.

**D14. Some texts are in English only.** The status bar text and the cadence labels cannot be translated, and the status bar text is not read aloud by a screen reader. That goes against the decision on language and accessibility.

*Known:* Read in the code. *Step:* 11. *Item:* OI-254.

**D15. MuseScore's framework can abort when a program closes.** Our batch tool goes around it.

*Known:* Seen in a run. *Effect:* No effect known in MuseScore itself. *Step:* 12. *Item:* OI-398.

**D16. The chord track cuts a chord on the last triplet eighth.** In Chopin op. 59 no. 1, bars 72 and 74, a chord that starts on the last eighth of a triplet is cut at the bar line in the chord track. It happens before and after run 12's changes, so it is not caused by them. It is how the chord track writes, not inference, so the user is asked before it is changed (rule of 2026-12-24 20:16). *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Seen in run 12 (W's comparison). *Effect:* Written notes only; the analysis is not affected. *Step:* 11. *Item:* OI-491.

## E. Our own graders, tools and tests (20)

They do not change an answer in MuseScore. They can make us believe a wrong figure.

**E1. Tests can run on the wrong analysis.** Several tests switch the present analysis off when they finish, so the next one may test the old.

*Known:* Found in earlier runs and reviews. *Step:* 1. *Item:* OI-436, OI-451.

**E2. The batch tool's normal mode is the old analysis.** The batch tool is the program that analyzes many scores at once for our measurements. Its output can land in the folder that the grader reads, and one check compares old with new and can never pass.

*Known:* Found in earlier runs and reviews. *Step:* 1. *Item:* OI-307, OI-308, OI-312, OI-313, OI-433.

**E3. The passage guard checks only the places it lists.** The guard test that proves a passage request reads nothing outside the passage and one bar before checks a list of known places. A new place that reads the whole score would pass unseen. It must record every read of the score and fail on any read outside, wherever it comes from, and cover the new mark reader too. Planned: Run 13, piece G. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Seen in run 12 (reviewer V2). *Effect:* None on the answers; it is the proof of the ban on whole-score work. *Step:* 1. *Item:* OI-490.

**E4. Half-right numerals count as right.** The main table says 72.5 %; exactly right is about 53.5 %. Correcting it is already ruled. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Found in earlier runs and reviews. *Step:* 3. *Item:* OI-474.

**E5. Labels the grader cannot read are merged into the one before.** German and French sixths, no-chord labels and some repeat signs.

*Known:* Found in earlier runs and reviews. *Step:* 3. *Item:* OI-411, OI-412.

**E6. 13 notation tests depend on the settings stored on the computer.** Without the stored settings file, 13 tests in `notation_tests` fail (5 of the decode-cache tests, 8 of the implode tests), on run 13's start state too: the key mode and key certainty come out differently. So their result depends on what the computer has stored. A test can pass on stored values that differ from the program's defaults, and so hide a failure, or fail for a reason that has nothing to do with the change. Planned: Run 14, piece Q, item 4: the tests set what they depend on and pass without a stored file; the deletion of the preset and mode-prior settings removes most of the cause. *Resolution belongs in the INDEX row; dated notes may be appended here.*

*Known:* Seen in run 13 (`records/cc/reports/run13/S_base_no_settings_file.txt`). *Effect:* None on the answers; it makes the proofs depend on the computer. *Step:* 1. *Item:* OI-494.

**E7. The hard stop looks at struck notes, not sounding ones.** The hard stop is the check that refuses a change if wrong roots increase. It can sort a wrong root into the wrong group.

*Known:* Found in earlier runs and reviews. *Step:* 3. *Item:* OI-420, OI-32.

**E8. Silence and undecided keys are counted against the rule.** Correcting both is already ruled.

*Known:* Found in earlier runs and reviews. *Step:* 3. *Item:* OI-421.

**E9. Classical labels without a position are placed too early.** They land at a quarter of their real distance.

*Known:* Found in earlier runs and reviews. *Step:* 3. *Item:* OI-415.

**E10. Minor-key roots from converted files follow another convention.** The sixth and seventh degrees can be one semitone off.

*Known:* Found in earlier runs and reviews. *Step:* 3. *Item:* OI-399.

**E11. A score that cannot be read is graded as empty.** It should stop the run instead.

*Known:* Found in earlier runs and reviews. *Step:* 3. *Item:* OI-413.

**E12. Result files do not say which program made them.** And they can be overwritten without a check.

*Known:* Found in earlier runs and reviews. *Step:* 3. *Item:* OI-391.

**E13. Four tools can read the wrong test files.** They skip the check that all files come from the same analysis.

*Known:* Found in earlier runs and reviews. *Step:* 3. *Item:* OI-314.

**E14. One test passes although its checks were skipped.** It reports success without having tested anything.

*Known:* Found in earlier runs and reviews. *Step:* 3. *Item:* OI-428.

**E15. Two outputs differ from run to run.** The same input can give a different file, so a comparison can raise a false alarm.

*Known:* Found in earlier runs and reviews. *Step:* 3. *Item:* OI-425.

**E16. One error report misses inversion cases.** Its filter almost never catches anything.

*Known:* Found in earlier runs and reviews. *Step:* 3. *Item:* OI-414.

**E17. Seventh and triad are told apart too coarsely in one grading tool.** It matters when chords are counted again.

*Known:* Found in earlier runs and reviews. *Step:* 3 and 7. *Item:* OI-186, OI-31.

**E18. Some limits in the measuring tools have no reason on record.** Nobody can say why they are what they are, so a pass means less than it seems.

*Known:* Found in earlier runs and reviews. *Step:* 3. *Item:* OI-125.

**E19. The click study can give a false alarm.** When the outer bars are silent.

*Known:* Found in earlier runs and reviews. *Step:* 2. *Item:* OI-449.

**E20. The key figure for the classical collections is not secured.** How the graded key is read from the human labels was never fully established. The 63.0 % is therefore less certain than the root figure.

*Known:* Found in earlier runs and reviews. *Step:* 3. *Item:* OI-438.
