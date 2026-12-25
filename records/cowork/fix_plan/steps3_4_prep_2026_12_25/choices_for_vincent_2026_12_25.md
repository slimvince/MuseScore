# Choices for Vincent from the preparation of steps 3 and 4 (25 December 2026)

**Result: of the 17 questions the first readers proposed, two are truly open now: working inside one instrument's part, and notes with an x as note head.** Part 1 holds those two, written for Vincent. Part 2 is a short notice about what is being fixed or read in a stated way without a question. Part 3 gives the ground for every one of the 17 and is not for the chat. *(An earlier version of this file had four questions. The last section says why two were moved to the notice.)*

---

# Part 1. Two questions for Vincent

Both are about which notes count when the program looks for chords and keys. We searched the rulings and specifications and found no answer to either. In every alternative the notes that do not count stay recorded, with the reason, so that nothing is lost and each choice can be changed later.

For both, the effect on the precision of chords and keys is **unmeasured**. The 1,687 classical scores we have contain no separate parts and no visible note with an x, so our tables cannot show a difference. The choice has to rest on what is musically right for a person working in MuseScore.

## Question 1. You work in a single instrument's part: which music should the analysis hear?

**What it is about.** You have a full score and open the flute's own part in its tab. You click the note G in the flute and ask for the chord. In the full score the other instruments play E-flat, B-flat and D at that moment, so the chord is E-flat major seventh. Today the program looks only at the part you have open. It hears a flute line with one note at a time and has to guess the chord from that, although the full music is in the same file. If you click the very same G in the full score, the program already listens to all the instruments. We hold 186 scores outside the classical collections, mostly jazz, pop and orchestral music, and 56 of them have parts saved in them.

**A. Listen to the full score at that place, and show the answer in the part.**
- *Objective:* the chord is judged on all the notes that really sound, instead of on one line. I expect this to be by far the most precise, both in the final program and from the day it is built. Unmeasured.
- *Principles:* there is one analysis, and one bar gets one answer in whichever tab you ask. The same bars are read as when you ask in the full score, and no more bars than that. More staves are read than the ones you see, which is what already happens when you click one instrument in the full score.
- *Meta:* moderate work: the place you clicked must be found in the full score. The same rule would hold when you let the program write chord symbols into the part or tune it. It is best decided before the commands are connected to the new passage reading in step 2, because the same code is touched there. It is easy to undo.

**B. Listen only to the part, as today.**
- *Objective:* the answer is a guess from one line, often a wrong or a missing chord. It is right only for someone who wants to know what harmony a single line suggests by itself. Unmeasured.
- *Principles:* the same bar can get two different answers in two tabs of the same file. Strictly speaking, nothing is read beyond the staff in view.
- *Meta:* no work.

**C. Listen only to the part, and say so beside the answer.**
- *Objective:* no more precise than B, but you are warned. Unmeasured.
- *Principles:* honest, but there are still two answers for one bar.
- *Meta:* little work, plus a text in the program that has to be designed.

**D. Listen to the full score, and let you switch to "this part only".**
- *Objective:* the same as A unless you switch. The switch answers the other question, what the single line suggests by itself. Unmeasured.
- *Principles:* there can be two answers for one bar, but only when you ask for the second one yourself, and it is clear which one you see.
- *Meta:* the work of A, plus a control in the program that has to be designed. It can be added to A later without redoing anything.

**I recommend A.** D can follow if you ever miss it. A musician who asks for the chord while reading the flute part wants the chord the ensemble plays. A part that was saved as a file of its own contains no other instruments, so there the program can only use what it has.

## Question 2. Notes with an x as note head on an ordinary staff: do they have a pitch?

**What it is about.** An x is used for a muted string, a spoken syllable, a slap or a "ghost" note. Take a bass line in C major with C, an x written at the height of F-sharp, and then G. The x may be only a muted click between two real notes. Today the program reads it as a real F-sharp. They are not common: we counted 411 such notes on ordinary staves, in 19 of the 186 scores outside the classical collections, nearly all jazz and pop, most of them for guitar, trombone, piano and bass. In 203 of them somebody has also set the note not to play, and such notes will be left out whatever you answer. The question is therefore about the other 208, in 17 scores. Percussion staves are not part of this question: notes without pitch are left out by a rule you have already approved.

**A. Leave them out of the harmony.**
- *Objective:* false notes disappear from bass lines and voices, and those are the notes that disturb the chord the most. Something real is lost where a player "ghosts" a note that still has a clear pitch, but the other instruments usually carry the chord. The risk is greatest in a solo piano or solo guitar score. Unmeasured.
- *Principles:* it follows the rule you have already approved, that a sound without pitch is no evidence for a chord. What is new is only the statement that an x means "without pitch".
- *Meta:* little work, in the same place where hidden and silent notes are left out. Nothing has to be learned again. A user who does mean a pitch can write an ordinary note head, for instance in brackets.

**B. Read them as ordinary notes, as today.**
- *Objective:* keeps the ghosted notes that do have a pitch, and also every false one. Unmeasured.
- *Principles:* true to the height at which the note is written, but not to what the x tells the player.
- *Meta:* no work. A user can still remove a false note from the analysis by setting it not to play.

**C. Leave them out only where the user has marked them as dead notes.**
- *Objective:* between A and B. MuseScore has a separate mark for a dead note. Of the 411 notes, 156 carry it and 255 do not. Unmeasured.
- *Principles:* the same printed x would be read in two ways, depending on how the note was entered and in which version of MuseScore. You cannot see the difference on the page.
- *Meta:* little work.

Counting them for less than an ordinary note is not offered as an alternative now. The music with human analyses that we learn from contains no such notes, so the amount would have to be set by hand, and that is not allowed.

**I recommend A.** The most common meanings of the x are "muted" and "spoken", and a false bass note does more harm than a missing ghost note. MuseScore itself points both ways: when you give a note an x head it now marks the note as a dead note at the same time, but in playback it still gives the note its written pitch, with a special sound.

## The questions together
1. In a single instrument's part: **A** full score (recommended), B the part alone, C the part alone with a notice, D full score with a switch to the part alone.
2. Notes with an x: **A** leave out (recommended), B read as ordinary notes, C leave out only those marked as dead notes.

---

# Part 2. Notice to Vincent: how these will be read, no answer is needed

Say so if you disagree with any of them. The effect of each on the precision of chords and keys is unmeasured.

- **A tremolo between two notes,** for instance between C and G in the left hand, is read as both notes sounding together for the whole printed length. Today the program hears first C and then G, each for half the time, and believes that the bass moves. That is a fault. The specification you approved already says that each printed note is one note of its full length, until something better is known. The sign is recorded, so when we decide how broken chords are read (step 5) tremolos are tried together with them. If writing them out note by note measures better, you will see the figures.
- **A small extra staff with an alternative version (ossia)** is counted as long as its notes are set to sound, as today. The program cannot know that a staff is an alternative, and the approved rule says that small notes are never left out for their size alone. Setting the notes not to play removes them. It is rare: we found two such staves, in two movements of Dvořák's cello concerto, in 14 of 354 bars and 6 of 516.
- **Bars with the repeat sign %** are read as if the repeated bar were written out again. Today they are read as silence. The plan said you would be asked. The sign can only mean one thing, so today's reading is a fault. One consequence: if a jazz chart has a % with a new chord symbol above it, the program still hears the old notes, because written chord symbols are never used as evidence.
- **A G-sharp tied to an A-flat** is one held note. The written specification would make it two, with a new attack that nobody plays, often just where the key changes. Both spellings are kept.
- **6/4, 9/4 and 12/4** get the same strong beats as 6/8, 9/8 and 12/8, that is, groups of three. Some modern music counts 6/4 as 4+2 instead. The program follows that only where the grouping is written, as in the next point.
- **A written grouping such as 3+2/8** is followed, because the composer wrote it. Where nothing is written, nothing is guessed.
- **A short bar in the middle of a piece, with nothing to explain it,** starts on a strong beat, as its bar line says. Upbeats at the start of a piece, bars split by a repeat sign and similar cases are recognized separately.

---

# Part 3. The ground for each of the 17 (for the coordinator)

Short names: **L01** = `cowork_derived_specification_l0_l1_2026_09_03.md`, **L2** = `cowork_derived_specification_l2_2026_10_10.md`, **MD** = `cowork_derived_specification_measurement_design_2026_12_09.md`, all in `/tmp/ms`; **log** = `/tmp/rulings_log.md`; **plan** = `/tmp/plan.md`. "Second readers" means the files in `second/`.

| No. | Matter | Class |
|---|---|---|
| 1 | Two-note tremolo | STATED DEFAULT: the ratified interim (both sound); final form in step 5 |
| 2 | Ossia | STATED DEFAULT: count if set to sound (S-15, S-19) |
| 3 | G-sharp tied to A-flat | FAULT IN THE SPECIFICATION: stated default, S-24 must be amended |
| 4 | 3+2/8 | STATED DEFAULT: follows from S-34's reason, but S-34's statement must be amended |
| 5 | 6/4, 9/4, 12/4 | STATED DEFAULT: fills a gap in S-34 |
| 6 | Unmarked short bar | STATED DEFAULT: S-35 and S-36 disagree by the letter |
| 7 | Time signature on one staff | LATER, step 5 (recorded in step 4) |
| 8 | Section break | As boundary evidence ALREADY DECIDED; as the end of a movement LATER, step 5 |
| 9 | Bars with % | FAULT, fixed without a question (rule of 25 December, 12:23) |
| 10 | x heads, dead notes | **TRULY OPEN** (question 2) |
| 11 | Work inside one part | **TRULY OPEN** (question 1) |
| 12 | A closed fifth of the chorales | ALREADY DECIDED (as things stand: no) |
| 13 | Two closed parts | ALREADY DECIDED (once each); the number is TECHNICAL |
| 14 | Removing the major/minor mark | Removal ALREADY DECIDED; the reference is LATER (after step 3's figures) |
| 15 | Rank relative to the beat | TECHNICAL, in step 5's design |
| 16 | Hands with different signatures | LATER, step 5 |
| 17 | Octave copies as evidence | LATER, step 5 |

**Where I differ from the second readers:** they call 3, 4, 5, 6, 8 and 9 truly open, because the open questions OQ-7 and OQ-8 were never formally closed, Ruling 50 does not clearly cover movements, and the plan promises a question on %. My ground is Vincent's rule of 25 December, 12:23: *"Fault = bug = should be fixed without needing a decision surface"* (log:4936), and of 24 December, 19:59: *"If it is an error do not ask, fix it"* (log:4838). That ground is strongest for 3 and 9, where today's rule or reading states something false about the score. For 4, 5 and 6 it is weaker: there the specification has a gap or two statements that disagree, and the answer is a reading of its reasons, not a ruling. They are therefore called stated defaults. The open questions OQ-2, OQ-5, OQ-7 and OQ-8 stay formally open until the text is amended on the record. The specification marks the questions it would put to the user with a star (L01, section 4), and none of these four has one. Part 2 tells him about all of them, so he can object.

**1. Tremolo: STATED DEFAULT.** The plan asks him only *"if no source settles it"* (plan:154). A source settles what to build now: S-21, ratified by Ruling 69, *"treats the notated note as one event until ruled"* (L01:713-716), and its premise says what that means for this very case: the interim *"renders as a dyad"*. OI-251 says the same: *"Musically the tremolo IS one sustained sound"*. Today's reading breaks that interim, because each chord gets half its printed length. So building "both sound" needs no ruling. The final form stays open (OQ-2; Ruling 69: *"OQ-2, OQ-5 and OQ-13 stay open"*) and goes to step 5 with broken chords. *What speaks against the default, for step 5:* S-7's reason (L01:379-381) calls a measured tremolo *"a written abbreviation for repeated notes"*, S-21's premise concedes that the two notes never sound at the same instant, and one in five of the classical ones is between two single notes a step or less apart. The alternatives to try there are writing it out, and writing out only slow ones by the number of strokes.

**2. Ossia: STATED DEFAULT, count it if it is set to sound.** OQ-5 (L01:1741) is open, but the ratified statements already give a rule to build on. A visible, played, pitched note counts (S-15), and S-19 is *falsified* *"if a small note meeting S-15's six conditions"* is excluded. S-19's reason adds that L1 may not read context to decide. Leaving out staves that are both small and shown only where they have notes, which this file recommended before, would break that, for a gain in two movements. Record both signs as facts, so that step 5 can use them. Asking him is not worth his time unless a trial shows a gain.

**3. Tie between two spellings: FAULT IN THE SPECIFICATION.** S-24 as ratified says the opposite of the default: a link between two spellings *"is not a tie: the two notes are two events"*, with OQ-7 left open. So this is an amendment of S-24, not a consequence of it. The ground is S-23: a group of tied notes *"is one event"* (L01:742), because *"a tied continuation neither begins nor ends a sound"* (L01:749). S-24's own premise calls the split *"a release and an onset the music does not have"* (L01:772-773). The research note beside OQ-7, "Candidate answer: T3 (b)", is about weighing several spellings and does not settle the tie. The split states a false fact about the score. Publish one event with both spellings, each from its own position (spelling is read as written, S-14).

**4. 3+2/8: STATED DEFAULT.** The statement of S-34 itself says that additive signatures get only the bar and the denominator level, and OQ-8 names them as open, so the text must be amended. The ground is S-34's own reason. It gives irregular meters only two levels because they have *"no standard grouping without a grouping annotation, which the notation may not supply"*, and *"nothing not on the page"* may be added (L01:1002-1004). Where the signature itself writes 3+2, the grouping is on the page. Beams are not used for guessing. The second reader of D is right that the uneven period must be published with it (S-35). The case exists in our files: `mrcc-hiromi-uehara` has 4+9+4 over 8 in a bar of 17/8. The written grouping may be used only when its numbers add up to the real meter: `caravan-piano-arrangement` shows "2+4 over 3" as text over a real 4/2.

**5. 6/4, 9/4, 12/4: STATED DEFAULT.** S-34 defines the compound meters as 6, 9 and 12 *"over 8 or 16"* and is silent on 4; its remainder clause names only 5, 7 and additive meters (L01:986-992). Two texts settle the gap. S-34 itself names *"3/2 written for a passage in 6/4 feel"* as a conflict of meter (L01:1009), which only makes sense if 6/4 is two groups of three. And the plan requires the same analysis when note values are doubled (plan:148), so 6/4 must equal 6/8. A written grouping (item 4) goes before this default, since modern music also uses 6/4 as 4+2. Core collections: 302 bars of 6/4, 44 of 9/4 (`first/I_how_often.md`).

**6. Unmarked short bar: STATED DEFAULT,** from S-35, which is falsified *"if a change point at a bar start in a metered score receives any class but 0"* (L01:1043-1044). S-36 makes an exception for an upbeat, and extends it only to a bar *"after a repeat sign or a double bar"* (L01:1069). To be stated in the report: S-36's first sentence, read by the letter, would align any short bar marked irregular by its end. Record such bars as "short, unmarked" so they can be counted later. The next bar is right either way.

**7. A time signature on one staff: LATER, step 5.** Step 4 records each staff's own signature, so nothing is lost, and publishes beat strength from the common one, since S-35 has one class per moment. Whether a staff's own meter should weigh its notes is a matter of how metric evidence is used (OQ-L2-27, plan step 5 item 5). It occurs in 5 of 948 core scores, mostly 12/8 against 2/2 in Corelli.

**8. Section break: as boundary evidence ALREADY DECIDED, 3 September 2026, Ruling 50:** *"a section break as a system or page break is layout and stays out"* (L01:1755-1756). The ruling answers OQ-9, which asked only whether the sign is boundary evidence. Whether it marks the end of one movement and the start of the next was not asked, so that half is LATER and not decided. Reader C is right that the words fit MuseScore badly: a section break there also makes a pause in playback and can restart the bar numbers. But the proposed answer, "it always ends one piece and starts the next", is not safe either. I counted today: in the 1,687 classical scores, 137 breaks, of which only 11 stand inside the music, in 8 scores. Most of those are at a new section or trio of one and the same piece (Chopin mazurkas, the minuet in K. 331), 7 of the 11 with a new key signature. In the other 186 scores, 16 have breaks inside the music, among them full symphonies and other works in several movements, where they may well mark movements (not checked one by one). Much of the harm is already prevented, because the key signature leans at every written change (L2-S17) and double bars are evidence. *Action:* no question now. Give these counts to step 5, whose item 5 already designs "the start and end of the piece (OI-443)". If its trial shows a gain, Ruling 50 is brought back with a figure.

**9. Bars with %: FAULT.** The plan with its promise was adopted at 12:09 on 25 December; the rule that faults are not asked came at 12:23 and is later. S-1 admits what two copyists would agree on (L01:157), and all copyists agree on what % stands for. S-7 already reads a measured tremolo as *"a written abbreviation for repeated notes"* (L01:380). The bug list has it as fault A27. **Note:** plan:158 says *"This has no ruling yet, so you are asked at this step"*, so the promise must be answered by the notice in part 2, not passed over. The two other readings fail by themselves: "mark as unread" gives no chords in music that has them, and "copy the chords" is a second path. S-11's premise, which puts such shorthand *"outside scope"* (L01:473-474), needs amending.

**10. x heads: TRULY OPEN.** S-20 leaves out *"an unpitched note (percussion, a rhythm-only staff)"* (L01:695), but no ruling says that an x means unpitched. Reader G's alternative "leave out only the notes with the dead-note mark" is back as C, because he rejects missing alternatives. Its weakness: MuseScore now sets that mark together with the x (`src/engraving/dom/note.cpp:1078, 1796-1802, 3065-3069`), older files do not have it. The 203 x notes set not to play fall under S-18 in any case. The only x heads in the classical scores, 16 in one harpsichord piece, are hidden and fall under Ruling 77. **Slash heads** still marked to play are treated as decided: a slash states rhythm only, which is S-20's "rhythm-only staff".

**11. Work inside one part: TRULY OPEN.** No ruling found on parts, excerpts or linked parts in the log, DECISIONS.md, FRAMEWORK.md, OPEN_ITEMS.md or the specifications; the second reader of G found none either. The one trace is B-15 in `cowork_candidate_open_items_2026_08_02.md:147`: *"A part excerpt analyzed through the same seam as a full score carries no marker of being a single-part analysis"*, filed as a *"future input-scoping question"*; it became no item of its own. D-260 (the answer covers exactly the selection, and what is read beyond it is evidence) speaks of time and not of instruments. It is compatible with A and does not decide it. The part's own score is what is read today (`src/notation/internal/notationcomposingbridge.cpp`, `analyzeNoteHarmonicContextDetails`: `note->score()`). It matters for plan step 2 item 2 (connecting the commands), which comes before step 4.

**12. A closed fifth of the chorales, also out of the hard stop: ALREADY DECIDED, as things stand no.** D-270 (19 July 2026, ratified; `decisions/group_A.md:190-212`) tests the 326 chorales in five parts, each graded once by values learned without it. The adopted plan repeats it for step 7: *"The test in five parts follows D-270"* (plan:211). The hard stop stays *"on the gate's fixed chorales"* (22 December, 17:28, log:4654-4655). Reader J's proposal would change both. What does follow, from M-S19 (c), ratified 9 December (log:329-344), is that the five parts are remade by work, since 46 related chorales now lie across them. That is done and reported. **Counter-argument, stated openly:** M-S19 (b) wants test pieces on which *"no choice is made"* (MD:900-901), and the chorales have been used for choices all along. The closed classical collections meet that need. The chorale figure must carry the remark that it is somewhat flattering. If the coordinator reads M-S19 (b) as binding for the chorales too, this is the one item that would come back as a question.

**13. Closed music opened once: ALREADY DECIDED** by M-S19 (b), *"graded once"* (MD:901; log:329-344). The plan's "opened only at milestones" (plan:134) must be read that way. Having two closed parts, one for step 7 and one before shipping, is the technical way to meet both, and not his question.

**14. The major/minor mark.** *That it goes is ALREADY DECIDED:* L2-S17, *"A tonality or mode tag the record file declares is not read at all"* (L2:736-741), ruled 5 October 2026. *Which reference the hard stop then uses is LATER:* plan step 3 item 7 (plan:144) brings it to him with the figures from step 3, and only if hiding the mark raises wrong roots. **Something reader O missed and that belongs in that surface:** there is already a ratified variant of the hard stop for replacing the whole analysis, D-273 (`cowork_prefit_gates.md:98-145`, LIVE). It demands a net *decrease* in wrong-root time, with every newly wrong place explained one by one, and allows single new errors inside that. It was written for the adoption of July. Whether it also governs step 7 must be settled from the record before he is asked anything.

*Settled afterwards from the record (`step3_worklist_2026_12_25.md`, part 7):* D-273 was written for July's landing, which has taken place, and does not by its own force govern step 7. It is stricter on wrong roots than today's stop, so it gives no relief for the mark. A successor text is owed before the rebuild is first measured.

**15. Rank relative to the beat (4/8 against 4/4): TECHNICAL, in step 5's design.** S-35 publishes both the rank and the period, and L2-S12 reads both (L2:589-591). The plan's requirement that halved note values give the same analysis (plan:148) decides the outcome; expressing the period relative to the beat is how to reach it. L2-S12 may need a clarifying note, reported and not asked. The cadence window is "four beats" in S-48 (L01:1421-1426); by reader N, today's code counts four quarter notes, which is a fault and is fixed.

**16. Two hands with different key signatures: LATER, step 5** (form of the lean; carried out in step 6 item 6, plan:197). Step 4 records the signature per staff. Reader E proposes a question only if the trial does not settle it. "Use the top staff" is out in any case, because reordering the staves may not change the answer (plan:148).

**17. Octave copies: LATER, step 5.** It is named there word for word: *"what may count twice (a held note in two chords, octave doublings, repeated notes …; OQ-L2-19, 20, 21, 27, 30, OI-277)"* (plan:172). Until then the octave test in step 3 is run and reported, not used as a pass mark.

## Counts made for this file
Made today with throwaway scripts over the raw score files: 1,687 classical scores in `/tmp/I/*/MS3` (1,691 files, less four duplicates named "ambiguous_measure_numbers"), and 186 others in `/tmp/ms/tools/extra scores`, where a few works occur twice. MuseScore was not run. The fresh reader counted all of these again with separate scripts; the figures below are the corrected ones.
- Two-note tremolos, classical: 458 in 25 scores. One stroke 53, two 259, three 131, four 15. The lowest note differs in every one, and has another letter name in 368 (the rest are octaves). Two single notes a step or less apart: 100. Other scores: 603 in 12.
- x heads on pitched staves: 411 in 19 of the 186; 203 of them set not to play; 208 left, in 17 scores; 156 carry the dead-note mark. By instrument: guitar 223, bass 74, trombone 48, piano 46, trumpet 13, tenor saxophone 7. Classical: 16 in 1 score, all hidden.
- Scores with separate parts saved in the file: 56 of 186, none of 1,687.
- Staves that are both small and "visible only where they have notes": 3 of 186 (two Dvořák movements, plus one staff that is hidden and so already left out), none of 1,687. That the Dvořák staves hold another version of the solo line was compared by the first author and not checked again.
- Section breaks: as given under 8, confirmed.
- Bars with %: 554 signs on pitched staves in 15 of the 186 scores, and 849 on drum staves. None in the classical scores.

**Warning about older counts.** Newer files do not number the staves inside a part, so a script that finds the drum staves by that number takes drum staves for pitched ones. That is how 2,588 x heads "on pitched staves" (second reader of G) and 739 pitched % signs (same) came about. The totals over all staves agree.

## Fresh reader: what I changed and why
1. **Four questions became two.** The tremolo went to the notice, because the ratified interim already says what to build, the plan asks only if no source settles it, and the recommendation was the same. The ossia went to the notice, because the earlier recommendation would have broken a ratified statement (S-19) for a gain in two movements. Its default is now the opposite of the earlier recommendation.
2. **The x figure was about six times too high.** It said about 2,590 notes in 25 scores. Most of those stand on drum staves. The right figure is 411 in 19, of which 208 are still in question.
3. **Alternatives.** Question 1 gained D, a switch to "this part only". In question 2, "count for less" was not a real choice, since it is not allowed, and it was replaced by "only those marked as dead notes".
4. **Facts added that speak against the recommendation or were missing.** MuseScore plays an x note at its written pitch. A click in the full score already hears all the instruments.
5. **Other figures corrected.** Tremolos in the other scores are 603 in 12 and not 489 in 10. The example for a written grouping was wrong: Caravan shows "2+4 over 3" over a real 4/2.
6. **The "not open" items.** I agree that none of 3, 4, 5, 6, 8, 9 and 12 should be asked now. But "follows" said too much for 3 to 6: 3 and 4 go against the letter of ratified statements, 5 fills a gap, and 6 chooses between two statements. They are now called defaults that must be written into the specification. Item 8 was only half decided. Item 9 is sound by the later rule. Item 12 is sound: D-270 grades every chorale with values learned without it, and M-S19 (b) does not say that it withdraws D-270. If the five parts are made again by work, that is a change to D-270, which says that the division never changes, and must be recorded as one.
7. **Searched again** for parts, excerpts, linked parts, tremolo, ossia, and x and ghost notes in the rulings log, DECISIONS.md, FRAMEWORK.md, ARCHITECTURE.md, OPEN_ITEMS.md, `docs/`, `records/` and the specifications. The only new finds were B-15 (item 11) and the sentence in OI-251 (item 1).
