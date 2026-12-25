# V1, review of D (with D2's verdict) and of R's comparison. Run 12, 2026-12-25

Code is quoted at `500b33c5b1` unless said otherwise. Nothing was built, and no analysis was started. My recount is `V1/recount.py`; it reads D's and R's result files only.

**In short.** D2's main verdict holds: hypothesis (a) is established with its stated limits, and (b) is not supported. R's main result holds: no mark missed on 43 scores, and all 854 pedal windows found. There is one first-kind point, in D's and D2's advice to the user. It does not change the verdict.

## FIRST-KIND POINTS

### F1. "The only existing way" to avoid the wait is false

- **Where:** `D/established.md:83` ("deleting the old analysis removes the only existing way to shorten the wait (the switch)") and `D/findings.md:83-84` ("the only existing way to avoid the wait (switch off)").
- **What the code does:** `harmonicAnnotation` (`notationcomposingbridge.cpp:957-972`) reads the status bar's display settings first. If neither the key nor any chord line is to be shown, it returns an empty text before any analysis. The code comment calls this OI-387, remedy 2.
- **The user can reach these settings:** Preferences has check boxes for chord symbols, Roman numerals, Nashville numbers and key/mode in the status bar (`ComposingStatusBarSection.qml:52-97`). By default chord symbols and key/mode are on (`composingconfiguration.cpp:215-230`).
- **The switch is not there:** `useJointNotationRecord` occurs nowhere under `src/preferences`, so it is the less reachable of the two ways.
- **Why it matters:** the sentence is meant for the user, as the cost of the deletion. The true cost is smaller. After the deletion the user can still avoid the wait by turning off the status bar's chord and key display, and loses that display.
- **What stands:** the old analysis is the only way to keep a chord in the status bar *with* a shorter wait. The July code had no such skip (`2a81af273e`, same file, `:817-828`), so the July diagnosis is untouched.
- **To do:** correct both sentences, and do not carry them into the report's section 4 or 9. That the skip removes the wait is read in the code, not measured.

No first-kind point was found in R's comparison. O1 below concerns the committed reader; the session should decide how to treat it.

## OTHER POINTS

### R

**O1. The reader records "senza rallentare" ("without slowing") as a slowing.**
- `notatedmarks.cpp`, `tempoWords`: any word that begins with "rall" gives `Rallentando`, and a negation is not looked at.
- `probe_all.json` has two cases, both with change 6 (Rallentando): Liszt, tick 486400, and Ravel, Jeux d'eau, tick 157560. That is 2 of the 60 marks found by words.
- `comparison.md` lists both texts but not that the published kind is the opposite of the text. Its cause line ("ritard.", "a tempo" and the like) hides it.
- Nothing reads the field yet and the text is kept, so I suggest a fix or an open-items row before step 4, not a revert.

**O2. Half of the pedal marks are invisible, and the comparison does not explain it.**
- `comparison.md:66` gives "invisible marks: 605" without a cause. By my count: 449 pedal marks (of 894), 150 tempo marks, 4 breath marks, 1 bar line, 1 fermata.
- The invisible pedals are in three scores: Beethoven 13-1 (139 of 140), Liszt (168 of 184), Ravel, Une barque (142 of 144).
- `readChangePoints` marks change points as PEDAL-HELD from invisible pedals too. The old helper also does not filter, so the two agree. The header describes the marks as "the marks on the page". Whether an invisible one counts should be stated before anything reads it.

**O3. "Nothing missed" does not test every kind.** On all 43 scores the old reader finds no breath mark and no written slowing line (neither kind appears under `old` in either probe file). For these two kinds the comparison shows nothing; only the fixture tests cover the new reader. The report should say so.

**O4. Not every extra item is listed.** The brief asks for each extra item with its kind. The section "Extra items, each" leaves out the 894 pedal marks, the 108 short silent points and the 363 "another ... at a tick the old one has". `compare.py:35, 42, 45` only counts them.

**O5. A difference that follows from a statement is not in the list of causes.** S-39 places a fermata's boundary at the release; the old reader uses the written tick. The new reader gives both. `R/prediction.md` says this, `comparison.md` does not. The comparison matches the written tick only, so `endTick` of the fermatas is not compared with anything.

**O6. "Written twice" is wrong for one score** (`comparison.md:221`). In Grieg op38n03 the same zero-length pedal is there three times (staff 1, tick 76800). In Une barque there are three pairs. The total of 9 is right.

**O7. One dotted bar line of the Liszt score becomes two marks after layout** (whole texture, and staff 2). R says openly that the cause was not checked. The application always lays out, so this is the case that matters. It stays open.

### D and D2

**O8. "The user's 3 to 4 seconds lies inside this range" (`established.md:40`) is weak evidence.** The table runs from 2.2 to 35.5 s, so almost any wait of some seconds would fit. The weight rests on the match of slow and instant cases, and on highlight and space bar recovering together. D2 does say that the score is unknown.

**O9. The hidden-part finding rests on the code, not on the runs** (`findings.md:96-97`).
- The claim is right: `jointfactadapter.cpp:542-554` leaves out only grace notes, notes without duration and excluded staves.
- "The readings are the same with the part hidden and shown" does not show it. The runs with the switch off also give the same text in both states (`hidden_off1.tsv`, lines 2-3, 6-7, 13-14, 20-21), although the old analysis does leave out hidden staves (`regiontonecollector.h:92-99`, `staff.cpp:1459-1462`). So the test cannot tell the two cases apart.

**O10. A failed timing run is not mentioned.** `timing/log.tsv`: `bach_chorale_137` ended with exit 1 after 1 s at 17:38:08, and was run again at 18:37:27, complete. The table's footer counts it ("not complete: 1"); D2 does not mention it. The first log was overwritten, so I could not find the cause. The figures used are from the complete run.

**O11. The first-click times are for one note a score,** the middle one, through `harmonicAnnotation`, not through a real click. For the present analysis the place hardly matters. The old analysis reads a window around the note and builds one again for another note (`select_chorale001.tsv`, line 24), so "46 to 2,242 ms" is one place a score, not a range over the score.

**O12. "Now" in D2's table is the landing's code.** The timing program was built from `66aa303c01`, not `500b33c5b1`. `src/notation` is the same in both; `jointnotationrecord.cpp/.h` changed (17 lines). I expect no effect on the times, but it was not measured.

**O13. An exception ending the program** is given as a fact in `findings.md:51-53`; D2 correctly calls it likely and not tested. D2's wording should be used.

**O14. "The only one near 60 bars with a hidden piano"** (`findings.md:89-90`) holds. The nearest other is Black Cow, 72 bars, with a hidden electric piano.

## WHAT WAS CHECKED, AND HOW

- **Timings:** medians, minima and maxima of all 16 scores recomputed from `timing/*.tsv`; all agree with `table.md`, and D2's figures agree with it.
- **Exceptions:** 23 produce lines, 0 exceptions, 13 empty results; 352 chorale runs, all exit 0, nothing on stderr; 352 of 352 in the joint log.
- **Counts per user step:** `findings.md` section 2 compared with both `select_*.tsv` files; all rows agree. The July column is read from code, as D says.
- **The path:** read at the code: both subscriptions, the single-note condition, the cache and its bypass with an open command, delivery on the sender's thread (`channelimpl.h:480-487`), the 4-pixel limit, a note being movable, the repaint request, the status bar model. No `catch` in `src/notation/internal` or `analysis/joint`.
- **July:** `git diff 2a81af273e 500b33c5b1` is empty for the files and folders D2 names. The July bridge analyzes the whole score at each request. `noteseam_latency.json` at `073da34bd8` holds D2's two figures, and `src` there differs from the switch only in one test file.
- **OI-206:** D2's account of the three reports agrees with the file.
- **OI-211:** six runs, all exit 0, each ending "closed, no crash". 161 scores listed.
- **R:** recounted from `probe_all.json` and `probe_laid.json`: 43 scores, 0 missed, the old reader's kinds add up to its own result, 854 windows, 2003 bars, no partition error. The probe's copy of the old reader was compared with `phraseboundaryview.cpp`. The claimed defect of the old reader (its walk starts only from measure 1) is right (`segmentlist.cpp:251-259`).
- **The compared reader is the committed one:** `notatedmarks.cpp` and `.h` in `R-1.patch` have the commit's blob hashes. The last edit after the first probe (`edit4.py`) changed comments only.

## WHAT WAS NOT CHECKED

- The real window: painting, the space bar, a slipped click. Nobody in this run has seen the fault.
- The score files themselves: that the repeated pedals are repeated in the file, and the Liszt bar line.
- That the 43 scores hold no mark that both readers miss. The comparison cannot show this.
- The names of the scores behind run 11's 3.3 s and 35.4 s. Run 11's report supports the figures and the 904 s.
- R's proof runs (test counts, 705 outputs); they belong to V2.

## TO RUN LATER

1. In the window, on a score of about 20 bars: one click on a note, filmed, as D2 proposes. Then the same with the status bar's chord and key display off; by the code the wait should be gone (F1).
2. The hidden-part test on a note where the hidden piano sounds and changes the chord (O9).
3. A fixture with "senza rallentare", and one with an invisible pedal (O1, O2).
4. The segments at tick 344160 of the Liszt score after layout (O7).
