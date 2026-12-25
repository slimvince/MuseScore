# Step 4, "read the score right": the one consolidated worklist (25 December 2026)

This file replaces the nine first readings and their checks as the source for step 4's run instructions. Where the two readers disagreed, the code was opened again and the matter is settled here. Code was read at `/tmp/ms` commit `a8d1e704`; nothing was built or run. **Run 12 was still landing: check its mark reader (R), its chord-track change (W) and all line numbers against the landed tree first.**

Short names: **adapter** = `src/composing/analysis/joint/jointfactadapter.cpp`; **decoder** = `.../joint/jointdecoder.cpp`; **record** = `.../joint/jointnotationrecord.cpp`; **growth** = `.../joint/jointboundedspan.cpp`; **note model** = `.../notemodel/note_model.cpp`; **slicer** = `.../slicing/slicer.cpp`; **L01** and **L2** = the two specifications; **log** = `/tmp/rulings_log.md`; **plan** = `/tmp/plan.md`; **A** to **I** = the readings in `first/`, always as corrected by `second/`; **choices** = `choices_for_vincent_2026_12_25.md`. `rf_*` are the draft scores in `draft_scores/`. Ticks: 480 to a quarter note.

## 0. Summary in musical language

Today the program misreads the page before it begins to think about harmony. It takes a drum stroke, a hidden note or the slashes of a rhythm chart for real notes. It hears a tied note as struck again. It throws away the notes of an upbeat. It reads only the first key signature. It counts bars in equal steps from the beginning, so that a single bar of odd length moves the strong beats of the music after it, often to the end of the piece. It calls the lowest *newly struck* note the bass, although a held note may lie below it. That happens at about one moment in four in the core collections (27.1 %).

After step 4 the program has one description of the score, and everything else reads it: which notes sound and from when to when; where each bar begins and how strong each beat is in every meter; which notes are held; the lowest and highest sounding note; which voice falls silent; how each voice moves within itself; and where fermatas, breaths, pedal marks, key changes and repeats stand. Step 4 only describes the page. It does not decide what is a chord note, what the bass *means*, or how much a pedal or a key signature weighs. That is steps 5 and 6.

Two kinds of work follow. Some repairs help users at once, because today's learned values still fit: drums, hidden and silent notes, slashes, guitar tablature, our own chord track, uneven tuplets, capo spelling, % bars, and tremolos. The rest changes what the learned values were counted on. It is built and proved on the rebuild's branch and reaches users in step 7. Upbeats stand between the two, and one measurement decides.

**The four commonest faults:** the held bass; lone odd bars (3.6 % of the notes in the core collections, 16.0 % in the other open ones); two or more voices on one staff (17.0 % of staff-bars in the core); upbeats (43 % of the core scores). The classical collections contain no drums, no tablature and no %, so those repairs can only be proved with written test scores.

**Still waiting for Vincent** (choices, part 1): analysis inside a single part's tab, and notes with x heads. Two-note tremolos (both notes sound for the whole printed length, the approved interim of S-21) and small alternative staves (counted while set to sound, S-19) are read in a stated way and only announced to him. Everything else here is decided or is a fault to be repaired.

## 1. Corrections needed in the plan's text of step 4

| No. | Plan line | What it says | What is true, and what to write | Source |
|---|---|---|---|---|
| 1 | 154, item 1 | "drums, hidden and silent notes left out, and our own chord track" | Add **slash notation** (a slash head has no pitch, also when it is still marked to play), **all linked staves** (not only tablature) and **capo spelling**. None has a line today. | G2 no. 1, 2, 5; S-20; choices no. 10 |
| 2 | 154, item 1 | "two-note tremolos given a rule (asked if no source settles it)" | No source settles it. The approved interim rule of S-21 is therefore built: both notes sound for the whole printed length. It is announced, not asked. "As today" is not an option, since it already breaks the interim rule of S-21. | A_check 2.7; choices no. 1 |
| 3 | 155, item 2 | "the analysis drops every note of bar 0, `jointdecoder.cpp:104`"; line 345 says "two places" | **Five places drop upbeat notes**: decoder :103, :126, :136; adapter :662; record :132. Two more treat bar 0 as no bar: adapter :424 and growth :238. The Python counters have the same rule. Name all of them. | D §2, D_check, H_check; opened again |
| 4 | 155, item 2 | Lists "real lengths ... split bars, short bars after a repeat" | Missing: **one lone short or long bar shifts the notes' beats and the bar numbers after it.** A meter change usually does not repair this (still wrong at 114 of 118 such changes). The shift ends only if later odd bars happen to restore the sum. | I_check; adapter :200-202 |
| 5 | 155, item 2 | Treats the bar map as one fault | The adapter holds **two** maps that fail on different music. Notes go wrong after a lone odd bar. Moments of possible chord change go wrong at split bars and upbeats. A moment and a note on it can have different strengths (246 of 326 chorales). | D §1, I_check |
| 6 | 155, item 2 | "beats that fall off the grid (OQ-11)", as if a rule were missing | S-35 already gives the rule: a class of its own, below every level. Close OQ-11 on the record. | D_check |
| 7 | 155, item 2 | "short bars after a repeat (OQ-8)" | The marked cases are settled by S-36. The unmarked one starts on a strong beat. 6/4, 9/4 and 12/4 are read like 6/8, 9/8 and 12/8. A written grouping such as 3+2/8 is followed. No question is left; Vincent gets a notice. | choices no. 4 to 6 |
| 8 | 155, item 2 | "repeats and endings" without a rule; line 322 cites OI-250 ("no rule") | The rule exists: written order, plus a list of which place follows which on some pass. | S-27, S-42, L2-S46 |
| 9 | 156, item 3 | The pedal "decides what is sounding, built here and designed in step 5"; line 401 orders S-54 "amended" for this | Step 4 publishes written releases, pedal spans and PEDAL-HELD. The extended set of sounding notes is **designed in step 5 and built in step 6**. OQ-3 was already answered by Ruling 59. S-54's rule stands; its amendment concerns only the kinds of pedal and their scope. | Ruling 59; L2-S47; C §8; B_check no. 5 |
| 10 | 156, item 3 | Does not say what a pedal acts on | **A pedal acts on the whole instrument, both hands.** Of 5,874 pedal marks in the DCML files, 5,181 stand on the lower staff of two. The old code gave the right hand nothing. | C §1.2, C_check no. 7 |
| 11 | 156, item 3 | "the note filters made one ... `jointfactadapter.cpp:544-555`" | This is item 1's work and is done once, there. The same test stands a second time in growth :159-163, and both must go together. | A §9, H §7 |
| 12 | 156, item 3 | "how each voice moves (steps, leaps, repeated notes, and motion between voices; L2-S24 uses it ...)" | Publish the **spelled interval**, the silence before the note and the time since the last attack. "Step" or "leap" is the reader's judgment. L2-S24 reads movement within a voice only. Motion *between* voices is a fact of the voice-leading axis and is measured in step 5.5 (line 401). | F §1, §8; F_check no. 2 |
| 13 | 156, item 3 | In a voice with several notes "only the count of notes is published" | Silence and time are published there too. Only the interval is left out. | Rulings 49 and 61 |
| 14 | 156, item 3 | "every sounding note" and "grace notes" side by side | Grace notes are never in the sounding set. They are attached to their main note. | S-16, Ruling 34 |
| 15 | 156, item 3 | "the key signature in force", a signature change | Missing: the opening signature also **names** every key in the piece and keeps a place for its own major key among the candidates of every passage; the four states (standard, none written, "no key", custom); staves that differ. | E1 to E3, E_check 3.1 |
| 16 | 156-157 | "The major/minor tag is not read" | Absent from the new facts on the branch. **The program goes on reading it until step 7**, or no evidence from the signature is left (M025, line 397). | E5 |
| 17 | 156 | "the score's true start and end" | Missing: silent bars before the first note and after the last. Also, the present flags decide which notes are kept (adapter :657-663), so a replacement for that trimming must be stated. | C §7, C_check 2.1 |
| 18 | 156 | "fermatas and other written boundaries" | Missing: fermatas stored as articulations (all 361 DCML chorale files; ruled 17 December), on bar lines and on rests. | C §5 |
| 19 | 156 | Nothing on instruments or tempo | Step 5.5 needs, per part and place, whether the instrument decays or sustains, and the tempo with "stated" or "not stated". Let-ring lines are also missing. | C §3, §4 |
| 20 | 158, item 4 | % bars: "no ruling yet, so you are asked" | There is only one thing the sign can mean, so it is a fault. Vincent gets a notice instead of the question. It is done **with item 1**, in the same function. | choices no. 9; G |
| 21 | 160-161 | May enter today's program: "drums, hidden and silent notes, tuplets, chord track" | Add slashes, linked staves, capo spelling, % bars, "no key", the key-name repair, and tremolos, and (after the answer) x heads. Upbeats: one measurement decides. | Part 2 |
| 22 | 163 | "Done when: the facts agree exactly ... in a set of test scores" | Add: every block of the expected files is compared, for the whole score and for passages; the "not built yet" list is empty; every test score has been opened in MuseScore. | H §3.2 |
| 23 | step 2, "Done when" | Nothing outside the passage and its neighboring bars is read | Three named exceptions beside ties: the source bar of a %, the lookup of a pedal span, and the walk through empty bars to the true start. | H §5.4, G1, C §7 |
| 24 | not mentioned | | The comparison with the independent music21 reader must be remade **in step 4**, or it fails on every corrected fact and defends the faults. | H §4 |
| 25 | 342, 392 | "three readers, none sees a change"; the struck bass as a "possible" fault | Two of the readers do see changes; the present analysis does not. The bass fault is certain and counted. | E §8, B §11 |

**Texts outside the plan to correct in the same commits:** D-040 is superseded by Ruling 45 but reads LIVE. `ARCHITECTURE.md:1676-1680` (grace notes open a boundary) is overruled by Ruling 34, and so is OI-245's sentence on grace notes. OI-251 has the tremolo mechanism the wrong way round: the written *type* is doubled, and the ticks are already halved. OI-250 says there is no rule. OI-253 overstates the loss.

## 2. Work items, in building order

"Program" means today's program on `master`; "branch" means the rebuild's branch, reaching users in step 7. Every program change is proved in the same way: the 326 chorales stay byte-identical, every other changed piece is listed with the notes that caused it, and changed readings are shown to Vincent before commit (log, 25 December, 12:16 to 12:26, item 6). "Core" is the 948 core scores; "extra" is the 186 mostly jazz and pop scores in `tools/extra scores`.

### 4-01. The frame: one facts format, one dump, one comparing test
- **Wrong musically:** nothing yet, but no test today can show that a score was read right. Our 50 test scores contain no drums, tuplets, tremolos, repeats, endings, %, transposing instruments or tablature.
- **Required:** S-50 (the published list), S-52 (status and origin of each fact).
- **Today:** `--joint-adapter-facts` (`tools/batch_analyze.cpp:5018-5088`) writes the chorales only, with today's fields.
- **Change:** create the fact types and empty files, added to both CMake lists, so that later work does not collide there. One writer `factsToJson` with exact fractions. One option `batch_analyze --score-facts <score> [--from --to]`, which replaces `--joint-adapter-facts` when the branch lands. One test `score_facts_tests.cpp` over all pairs of score and expected file, comparing by content and with an explicit "not built yet" list.
- **Proof:** the 18 draft scores, after these repairs: (a) open and save each in MuseScore; (b) complete the `marks` blocks (17 files lack marks, for instance the final bar line) or compare marks only where the file says "complete"; (c) add `<irregular>` to the upbeat in `rf_upbeat_split_repeat` and keep a copy without it; (d) take the "rings under the pedal" list out of the compared blocks of `rf_pedal`; (e) add REST-BEGINS in `rf_marks` (at 1), `rf_pedal` (at 1/2 and 3/2) and `rf_upbeat_split_repeat` (lower staff, at 2); (f) in `rf_chord_track` rename the instrument's long name and track name; (g) in `rf_voice_motion` the `today` text lacks the fourth false step (C5 to G4). `verify.py` has the same author as `gen.py` and is no independent check. Break each reader once on purpose and see a named score fail. Expected files are never written by our program.
- **How often:** not applicable.
- **Where:** branch. The scores for 4-02 to 4-09 go to `master` with those items.
- **Depends on:** run 12 landed. **Beside:** nothing on the branch; it comes first and alone there.

### 4-02. One test for which notes count, with the reason for each note left out
- **Wrong:** a drum stroke is read as a pitch and can become the bass. Hidden notes, silent notes and the slashes of rhythm notation (four repeated B4) are read as real notes. A guitar staff with linked tablature counts every note twice.
- **Required:** S-15, S-18, S-19, S-20, S-22; Rulings 34 to 37 and 77. Ruling 35: no reader may define the test for itself.
- **Today:** adapter :542-555 and growth :159-163 read none of the three flags the note model supplies. Three staff tests exist (`regiontonecollector.h:92`, `notationanalysisinternal.h:71`, the lambda at `notationtuningbridge.cpp:626`) and a wrapper in the tool (`batch_analyze.cpp:394`) that looks only at the start of the score. Tuning has private note tests as well (:652-656, :679-684, :914-918, :950-960, :1028-1035, :1090-1097).
- **Change:** one function in the note model gives each note `excludedBecause`: none, grace, zero length, not played, hidden note, hidden staff, unpitched, slash head, own chord track, linked copy, shared part (and x head or alternative staff, if Vincent says so). Excluded notes stay in the list. All readers ask one question, `counts(event)`. **Removed:** the three booleans, all staff tests named above, the copy in growth, the tuning copies. **Linked staves:** among the linked staves *of this score that are shown*, keep the main one if it is shown, else the first shown. MuseScore's `isPrimaryStaff()` alone would lose all the music when only the tablature is shown (`staff.cpp:1236-1268`). **Drums** are judged at the note's own position. Slash heads (`HEAD_SLASH`) are out whatever their play flag; `HEAD_SLASHED1/2` stay. **Do not** read `isVoiceVisible` or `playbackVoice`: they do not silence a voice in the main score (A_check 2.1). If all notes are excluded, the answer is empty and not an error.
- **Proof:** `rf_note_filters` (11 written, 3 sound, 8 silent with reasons); `rf_tab_linked` (3 notes, not 6; still 3 with the ordinary staff hidden; 0 with both hidden). Piano C4-E4-G4 whole with drum note 38 or 42 on each beat gives one event and bass C4 (*not* note 36, which is a C and hides the fault). A flute changing to drums at bar 2: bar 1 counts, bar 2 does not. C-E-G with a slash-filled guitar staff: C, E, G only, also with play switched on. A guard test: no other source file decides this. **Tests that change:** `note_model_tests` T7, T8; `engravingbridge_branch_tests.cpp:180-246`; `slicer_tests` S8a-c (new field).
- **How often:** hidden notes in 19 and silent notes in 16 of the core scores. In extra: 9,315 silent slash notes in 13 scores, 1,267 slash heads still marked to play in 7. No drums or tablature in the collections.
- **Where:** program. Notes only leave, and no learned value depends on them.
- **Depends on:** run 12 (W) and the deletion run, so that it is not written into code about to go; questions 2 and 4 to Vincent only for the last two reasons. **Beside:** 4-09, 4-10, 4-16 to 4-19.

### 4-03. Our own chord track is known by a mark, not by its name
- **Wrong:** once the user renames the chord track, the program hears its own answer as music. Filling a second chord track also reads the first (M115). The batch tool reads it in its joint runs even with its own name.
- **Required:** no sentence in the specification. It is a plain fault (OI-48, OI-61); S-15 gets the condition.
- **Today:** recognition by name (`regiontonecollector.h:73`, `notationanalysisinternal.h:50`); callers pass `excludeStaves` (`notationcomposingbridge.cpp:1105, 1121, 1580`; `notationtuningbridge.cpp:806`); the tool passes none (`batch_analyze.cpp:4232, 5060, 5152, 5416, 6439, 6619`).
- **Change:** a stored staff property, set through undo by `populateChordTrack` *before* the first reading. Recognition is the mark, or the name in older files. **Removed:** both `isChordTrackStaff`, and the parameter `excludeStaves` everywhere. In the tool that parameter also carries hidden and drum staves; 4-02 covers those.
- **Proof:** `rf_chord_track`: 3 notes, the same after renaming, saving and reloading. A second filled track equals the first. **Tests that change:** "AnExcludedStaffStaysOut" in `joint_passage_facts_tests`; `notationnoteseam_record_tests.cpp:147`.
- **How often:** only in users' files. A track already renamed in an old file is not recognized until it is filled again.
- **Where:** program. **Depends on:** 4-02, same files, directly after it.

### 4-04. Uneven tuplets: one rounding instead of two
- **Wrong:** in groups of 7, 9, 11 or 13, false moments of one tick appear between the notes, and a stepwise run is read as unconnected notes.
- **Required:** S-3, S-28, Ruling 52: exact positions and no tolerance. "Merge if one tick apart" is forbidden.
- **Today:** note model :149-156 and :195 round start and length separately. Adapter :357-361 needs exact contact.
- **Change (program):** release = the rounded exact end (`endTick().ticks()`), in both lists. Exact fractions come with 4-13.
- **Proof:** `rf_tuplets`: 16 moments, none at 1098, 1235 or 1372. Seven sixteenths over a held C3: D to A approached and left by step. 7 against 5: 11 different starts.
- **How often:** 11,531 tuplets in 209 core scores, but 11,096 are ordinary triplets, which are exact. The affected ratios are few (7:4 44 times, 9:4 23). None in the chorales.
- **Where:** program. **Depends on:** 4-02 first (same file). A file that already rounded the tuplet on import keeps that error.

### 4-05. The held note that enters a second ending, and other ties without a normal beginning
- **Wrong:** such a note is missing from the list of joined notes. The present analysis does not lose it, because it reads the unjoined list. It would be lost the moment ties are joined.
- **Required:** S-25, S-27.
- **Today:** note model :316-321 and :405-410. For a linked tie, `firstTiedNote()` goes back to the bar before the *first* ending (`partialtie.cpp:95-101`). A tie with playback switched off is lost by the same route.
- **Change:** a "continuation" is a note tied (`tieBackNonPartial()`) to an earlier, adjacent note of the same *sounding* pitch in the same part. Anything else starts an event, marked "sounding, not struck". **Trap:** the release must come from this note's own forward chain. `playTicksFraction()` counts from before the first ending and gives a note far too long.
- **Proof:** `rf_volta`: E5 at 2 is its own event, and it ends with the second-ending bar. A tie with playback off; a tie to nothing.
- **How often:** 1 extra score, none in the collections (partial ties). Ties whose other end is not beside them: 76 in Beethoven `17-3`.
- **Where:** program (no learned value reads that list). **Depends on:** 4-04. **Needed by:** 4-13.

### 4-06. Spelling that agrees with the sounding pitch: capo and enharmonic parts
- **Wrong:** with a playback capo on fret 3 a written C sounds E-flat and is handed on as "E-flat, spelled C". A clarinet part whose sounding key would pass seven flats or sharps gets a signature in one spelling and notes in the other.
- **Required:** S-3: sounding pitch in its concert spelling.
- **Today:** note model :145-148 and :191 combine `ppitch()` (with capo) and `tpc1()` (without). On import, `clampKey` allows -7 to 7.
- **Change:** take the spelling from `playingTpc()`, in both functions. The signature moves by the same interval, folded into -7 to 7, and then the notes move by the same 12 fifths. If a capo leaves some strings out (`ignoredStrings`), no single signature shift is right for the staff: shift the notes and state that the signature does not apply. Where a transposing staff's key and notes disagree by 12 fifths, the notes follow the key. Add a general check that pitch and spelling agree on every note.
- **Proof:** capo 3, C-E-G gives E-flat, G, B-flat; capo 2 gives D, F sharp, A. B-flat clarinet in written D: signature 0, the same with Concert Pitch on and off. For the disagreement use a clarinet written in **G-flat** beside strings in E: signature 4, tonic spelled E. (Written D-flat, as in E's test T17, agrees on C-flat and tests nothing here.) `rf_transposing_key_change`.
- **How often:** no capo in either collection of scores; enharmonic disagreement not counted.
- **Where:** program; changed readings are shown, as for OI-389. **Depends on:** 4-05 (same file); the signature part on 4-09.

### 4-07. Tremolo between two notes (both notes sound throughout; announced, not asked)
- **Wrong:** C and G alternating under a held E is read as C for a quarter, then G for a quarter: a false step in the bass.
- **Required:** S-21 (one event per written note, until ruled); OQ-2 is open.
- **Today:** each chord lasts half the time, and nothing under `src/composing` reads tremolos.
- **Change:** the notes of both chords last from the start of the first to the end of the second. A pitch in both chords is one event. The mark and the number of strokes stay recorded. A tie out of chord 2 extends from the end. If one of the two chords is missing, read ordinary notes and flag it. One-note tremolos are already right; only their mark is added.
- **Proof:** `rf_tremolo`: C5 and E5 both from 0 to 1/2. C3+E3 against G3+C4 as a half-note figure: one event [0,960), bass C3.
- **How often:** 458 signs in 25 of 1,687 classical scores (2 in the core), 603 in 12 extra scores. Step 3's table can show it on the wider collections.
- **Where:** program. **Depends on:** 4-05. The order can be exchanged with 4-08.

### 4-08. Bars written with %
- **Wrong:** a bar with % is read as silence, so its bass or its chords are missing.
- **Required:** the notes of the repeated bar (choices no. 9; S-1; S-7's reasoning). S-11's premise is amended.
- **Today:** note model :375 skips everything that is not a chord. Two faults lie behind it: a chord symbol in the middle of such a bar is dropped (`notationcomposingbridge.cpp:1326-1329`), and clicking the sign gives no analysis (`notationcontextmenumodel.cpp:215, 267-270`).
- **Change:** in the note model, take each bar's notes per staff from its source bar. Test the **counter** `measureRepeatCount`, not the sign, because in a group of two or four bars only one bar carries the sign. Follow chains back to a written-out bar. Copied notes carry a mark and their source position. Key `tieStartIdx` by note *and* shift. A tie into the source is struck anew in the copy; a tie out ends with the group. Never use `playTicksFraction()` for a copy. A longer source is cut at the bar line. With no bar before, mark the bar "unread" and not silent. While both note lists exist, the copies enter **both**. In the bridge use `undoGetSegment` and check the lookups at :1309, :1492 and :1506. In the menu add cases for MEASURE_REPEAT and MMREST **and** use `isRestFamily()`; either one alone is not enough.
- **Proof:** the governing test: a score with % gives the same facts as the same score written out. `rf_percent` (13 written, 20 with copies) and G's T1 to T11, among them the two-bar sign, the mixed chain, 4/4 repeated in 3/4, % in bar 1, and a passage whose source lies 14 bars back. The guard test gets the named place `RepeatedBar`.
- **How often:** 554 signs on pitched staves in 15 extra scores (fresh reader's count; 739 in 18 took drum staves for pitched ones); none in the collections.
- **Where:** program. If a jazz chart has % with a *new* chord symbol, the old notes are heard, since typed symbols are never evidence (D-501). **Depends on:** 4-02, 4-05; for the length cut only the engine's own bar length.

### 4-09. The key signature in force at every point
- **Wrong:** only the opening signature of the top staff is read, even if that staff is a drum staff or our chord track. After a change from five flats to five sharps, B major is named C-flat major. "No key signature" is read as C major.
- **Required:** S-6, S-43, L2-S17.
- **Today:** adapter :391-393. The opening value also chooses key names (record :201, :225; `jointprimitives.cpp:391-397`) and always keeps its major key among the candidates (decoder :636-643), also for a late passage in another signature.
- **Change:** one track per staff that counts, from `Staff::keySigEvent`, with position, state (standard, none written, "no key", custom) and sounding fifths. Test "no key" *before* reading the number. An equal value is no change, so an instrument change is none. Signatures 12 fifths apart (B and C-flat) agree. A staff that has not yet sounded does not vote. Where staves differ, say "differ" with the values, and take no majority. Record the read. **Removed:** the reads in the adapter, in `phraseboundaryview.cpp:130-157` and in the chord-track writer (`notationimplodebridge.cpp:747, 888-890`). **Keep two uses apart:** naming keys from the signature in force goes into the program; feeding it to the candidate list changes choices and waits.
- **Proof:** `rf_transposing_key_change` (0, -3, 0); `rf_no_key_signature`; E's T1 to T15, with `<fifths>2</fifths>` in T15; T3 with the note B as degree 1 (today it is counted as degree **7**, not 3). **Tests that change:** the fixtures of `joint_opening_prior_tests` must set every staff that counts.
- **How often:** 237 changes in 93 core scores; differing staves in none of the core and in 3 of 159 other open scores.
- **Where:** program: single reader, eligible staff instead of staff 0 (the top eligible one where they differ), "no key", key names. Branch: the lean at changes, the candidate, no tag. **Depends on:** 4-02's staff test. **Beside:** all else, except that its few adapter lines are landed by the owner of the adapter.

### 4-10. One record of the bars
- **Wrong:** see part 1, nos. 4 and 5. Example: 4/4 with one bar of 5 quarters; from the next bar on, a note on the first beat counts as an ordinary beat.
- **Required:** S-5, S-6, S-12, S-36, S-37.
- **Today:** adapter :107-316 (`buildGrid` to `eventMeasureBeat`) and :384 (one `nQuarter` for the whole piece).
- **Change:** a written bar has start, real length, signature, bar lines, ending, displayed number and MuseScore's "not numbered" mark. A *notional* bar is one or more written bars, with the offset of each part. For a bar shorter than its signature: (1) neighboring short bars that add up to exactly one full bar are one bar, **but never the last bar of one ending with the first bar of another**, which no pass plays in succession; (2) otherwise, directly after a repeat sign, a double bar or the piece's start: an upbeat, measured from its end; (3) otherwise, directly before one of these, a new signature or the final bar: measured from its start; (4) otherwise from its start, recorded as "short, unmarked". **Added here, missed by both readers:** rule 2 must not apply to the first bar of an *ending*. A short second ending also stands directly after an end-repeat, but it continues the bar before the first ending, so it is measured from its start. A bar longer than its signature keeps its length, and the next bar starts afresh. Bars are found locally (previous, next), so the passage rule holds. **Removed:** `Grid`, `GridStretch`, `gridMeasure*`, `notePaddedBeat`, `eventMeasure*`, `beatDurTicks`, `nQuarter`. **Keep** ticks unchanged and the output field `beat` in quarters, or the grader's anchors break (`compare_analyses.py:634-659`); add rank and period as new fields. The grader's own bar reader (`dcml_parser.load_wir_regions`) stays separate by ruling.
- **Proof:** 4, 4, 5, 4, 4 quarters: starts 0, 1920, 3840, 6240, 8160. A lone 2-quarter bar followed by a change to 3/4: that bar starts at 6720. 3+1 split: the second part is a fourth beat. Two endings of 2 quarters each: the second ending's start is rank 0. `rf_upbeat_split_repeat`, `rf_short_bar_open`, `jp_irregular`. Real: Beethoven `02-1`, `29-4`. Prove also that a run in which only bar numbers change gives identical grades. **Tests that change:** `joint_passage_facts_tests.cpp:213`, `joint_boundedspan_tests.cpp:236-258`.
- **How often:** lone odd bars: 98 in 49 core scores, 253 in 34 other open ones. Split bars: 328 groups in 229 core scores, and in 206 of the 326 chorales. Wrongly read bar starts over 1,687 scores: 6,328 for notes (115 scores), 651 for moments (402 scores).
- **Where:** branch, since beat strengths feed learned values. **Depends on:** 4-01. **Beside:** 4-02 to 4-09.

### 4-11. How strong each beat is, in every meter
- **Wrong:** in 6/8 the second main beat counts as the weakest. After a change from 4/4 to 3/4, beat 3 is still "half strong". In cut time, notes and moments disagree.
- **Required:** S-34, S-35, S-37, L2-S12.
- **Today:** adapter :68-84: four classes, "half strong" only in four-quarter meters. 1/8 and 3/16 have no downbeat at all.
- **Change:** one function from position to (rank, period), the same for notes and moments. The levels are in D §4's table, which was checked row by row. 6/4, 9/4 and 12/4 are compound. A written grouping (3+2/8) gives an uneven level, and the period *in force at the position* is published. Halvings continue under 5/4 and 7/8. "Off-grid" and "unmetered" are classes of their own, without rank or period; never number them "one below the deepest". MuseScore's `rtick2beatType` is not used, because it guesses groupings. No weights here (Ruling 47).
- **Proof:** `rf_meters` (68 strengths). Add 6/4, 9/4, 3+2/8, 1/8, 3/16 and a bar without a meter. Triplet positions 2/3 and 4/3 are off-grid; a duplet in 6/8 (3/4) is rank 3. Every note and moment at one tick has one class.
- **How often:** core bars: 3/8 3,193; 6/8 4,749; 2/2 5,894; 6/4 302; 9/4 44. The learning chorales have no compound meter, so chorale figures cannot show the gain.
- **Where:** branch. **Depends on:** 4-10. A staff with its own meter (5 core scores): record its signature, take the common one for strength, step 5 decides.

### 4-12. The notes of the upbeat are read
- **Wrong:** the opening notes of a piece with an upbeat count for nothing: not as chord notes, not as bass, not as sounding notes, not in the scale count. The upbeat's moment is called a downbeat.
- **Required:** S-36; Vincent, 25 December, 12:09. This replaces OI-184 (a).
- **Today:** decoder :103, :126, :136; adapter :662; record :132; also adapter :424 and growth :238. Of a fermata on an upbeat note, only the effect on the *neighboring* moment is lost.
- **Change:** remove all of these conditions. "0" stays a displayed bar number and never a reason to drop. The upbeat's moment gets its true strength in the same change. The trimming at adapter :657-663 keeps its other half (notes outside the passage).
- **Proof:** `rf_upbeat_split_repeat` (G4 sounds, rank 2). 6/8 with one eighth: rank 2; 3/4 with two quarters: 1, 1; 4/4 with half a bar: 1. An upbeat note held into bar 1 sounds there. **Tests that change:** `joint_passage_facts_tests.cpp:82, 262-265`; `joint_span_tests.cpp:160`; `joint_boundedspan_tests.cpp:322`; `joint_modal_tests.cpp:169`; `joint_decoder_tests.cpp:63` and `joint_producer_tests.cpp:157` (stored results of the pieces with upbeats).
- **How often:** 409 of 948 core scores; 220 of 326 chorales, 1,055 notes by our reader. (H's 217 pieces and 1,035 notes are music21's numbering of the same chorales; both counts are right.) Of the classical movements that now get no analysis at all, 14 of 52 are empty only because of the upbeat; H cites 17 of 52 from another record, and the difference is not settled.
- **Where:** **one measurement decides.** No learned value changes meaning for the notes, but up to 220 chorales may be read differently. Run it on the chorale gate and the open collections. If nothing falls, it goes into the program with a correct strength for the upbeat's moment; otherwise it stays on the branch.
- **Depends on:** 4-10, 4-11 on the branch. The trial needs only the seven lines and the upbeat's offset.

### 4-13. Ties joined, exact positions, one list
- **Wrong:** a tied note counts as struck again, also at a bar line that all voices tie over.
- **Required:** S-23, S-24, S-26, S-28, S-32; Ruling 45 (the second list goes). A G-sharp tied to an A-flat is one held note and keeps both spellings (choices no. 3).
- **Today:** adapter :542-571 reads the unjoined `notatedNotes()`; `tied` is a learned condition (decoder :314-320, `gen_note_tables.py:409`). The scale count takes every tied part (record :132-142).
- **Change:** all readers use the joined list. Each event keeps its written parts, each with position, length and spelling. Positions are exact fractions, rounded once for output. `NoteRec` carries staff, voice and event identity. The order is fixed by position, staff, voice and place in the chord (OI-448; its patch is held for step 2). **Removed:** `NotatedNote`, `notatedNotes()`, `resolvedIndex`, and every later sort by pitch alone. `subPieceOfEvents` (adapter :458) must keep held notes. The independent music21 extraction is rewritten from the specification in the same landing, not copied from our code.
- **Proof:** `rf_ties_voices` (8 notes, 5 moments, none at bar 2); C4 tied, then D4: moments at 0, 960 and 1920 only; G-sharp tied to A-flat is one event. **Tests that change:** `note_notated_tests` (all), `joint_passage_facts_tests`, `gen_input_parity.py`. `note_model_tests` T1, T2 and EXT5 stay.
- **How often:** 2.9 % of written notes in the core, 1.0 % in the chorales.
- **Where:** branch. **Depends on:** 4-02 to 4-05.

### 4-14. Grace notes belong to their main note
- **Wrong:** the present analysis drops them without trace. The slicer lets a grace note open a moment of its own.
- **Required:** S-16, Ruling 34.
- **Today:** adapter :544; note model :379-398; slicer :39-51.
- **Change:** graces leave the event list and become attachments of the main note, with spelling, form and "before" or "after". They keep their order.
- **Proof:** `rf_grace` (4 notes, 3 ornaments, no extra moment); a trill ending after D5 belongs to D5. **Tests that change:** `slicer_tests` S5 is reversed; `note_model_tests` T4; `note_notated_tests`.
- **How often:** 7,221 in 305 core scores.
- **Where:** branch, with the slices. Their use as evidence is step 6. **Depends on:** 4-13.

### 4-15. What sounds at each moment, the lowest and highest note, and silence
- **Wrong:** under a held bass, the lowest *newly struck* note is taken for the bass. Silent moments vanish, so the chords on both sides become neighbors.
- **Required:** S-29, S-31, S-32, S-33, S-39 (REST-BEGINS, ALL-SILENT), S-50; Ruling 62 (no minimum length for a silence).
- **Today:** three separate builders of moments: the slicer, adapter :608-653, and growth :153-172. The decoder gives each moment only the notes that begin in it (:101-123); the silent ones are skipped at adapter :635.
- **Change:** the slicer is the one builder. It must survive the deletion run although plan line 107 ties it to `phraseboundaryview.cpp`. Each slice has references to its sounding notes, which of them entered before or go on after the passage, the lowest and highest (all notes at that pitch), the spelled intervals above the lowest, and flags. Silent slices also stand at the beginning and end. A voice "falls silent" when its last note ends and no other note of it sounds or begins; rests need not be written. "Struck here" is derived, not stored. **Never** use `NoteModel::overlapping` as it stands: it also returns hidden, silent and grace notes. Name nothing "bass". **Removed:** the two other builders, `evBass`, `evOnsetPcs`, `notesByEvent`, `liveNotes`, `overlapPcs`, together with their readers in step 6.
- **Proof:** `rf_silence_edges`, `rf_voice_motion` (lowest C2 through bar 2). B's tests 1 to 15, with a second note E4 at 960 in test 14; test 8 is a 3/4 bar. **Tests that change:** `slicer_tests.cpp:302-311` and CP1 to CP7; `joint_passage_facts_tests.cpp:187-203` (asserts E over a held C2) and :266 onward; `joint_boundedspan_step_tests.cpp:122-162, 209`; `joint_record_tests.cpp:264, 324-327`; `joint_emission_inputs_tests.cpp:97`; `pipeline_snapshot_tests.cpp:2107, 2295`.
- **How often:** the lowest note differs at 27.1 % of core onsets. In the chorales it is 21.2 % by our facts and 21.7 % by a second reader who joins ties and includes upbeats. Complete silences in 43 % of core scores.
- **Where:** branch. **Depends on:** 4-13, 4-14; 4-11 for strength.

### 4-16. How each voice moves
- **Wrong:** a note is compared with the nearest pitch in the whole instrument. A soprano that steps from C5 to D5 over moving eighths is called a leap.
- **Required:** S-39 with Rulings 49 and 61; L2-S24; S-13.
- **Today:** `melodic()` at adapter :322-363 with grouping by part (:574-595).
- **Change:** one builder from the grouping by (part, staff, voice) in `voicelinearview.*`, moved beside the note model. Per voice and onset: silence before, time since the last attack, how many pitches the voice sounds (**held ones included**), and the spelled interval only where the voice has one pitch both here and before; otherwise a reason. A tie across the staves of one part stays in the first note's line. At the start of a passage, publish the true relation if the note before was read and mark it "crosses the edge", else "not read"; look back one bar at most. This settles F's test T16. The first note of a second ending is marked with its junction. **Removed:** `melodic()`; `collectVoiceLines` and its three measures in `phraseboundaryview.cpp`, if still there; `reducedPitch`, `TopNote`, and the histograms and limits in `voiceleadingprofiles.*`. Their definitions are saved with the texture classifier's description, since step 5's trial rebuilds them, and they can go only after the classifier. `--dump-vl` is replaced by 4-01's dump. **Do not** copy `StepwiseSignals` from the old analysis: it compares the voice number without the staff, so voice 1 of every staff counts as one voice.
- **Proof:** `rf_voice_motion`; F's T1 to T15. On the chorales, step and leap derived from the new facts equal the old values for all 76,107 notes. **Tests that change:** in `voiceleading_tests.cpp`, `TopNoteReductionAndEligibility`, `ChordalReducedToTopNote` and the interval profiles go; `HoldSampling` gains a rest.
- **How often:** two or more voices in 17.0 % of core staff-bars, several notes in one voice at 9.0 % of entries. The chorales have neither.
- **Where:** branch. For connected single-note voices today's values survive, so version 1 of step 5's texture trial measures an earlier move. Isolated notes are counted apart.
- **Depends on:** 4-13. **Beside:** 4-15.

### 4-17. Movement between two voices
- **Wrong:** nothing in today's chords, since they do not read it. The saved code holds a resting voice's last pitch through its rest and reduces chords to their top note.
- **Required:** PW-2 of the voice-leading axis, not L1.
- **Today:** `classifyMotion` and the pair loop in `voiceleadingprofiles.*`.
- **Change:** keep `classifyMotion`; no item where a voice is silent or has several notes; spelled vertical intervals.
- **Proof:** F's M1 to M4. **How often:** as 4-16.
- **Where:** branch, needed for the measurement in step 5.5. **Depends on:** 4-15, 4-16.

### 4-18. Fermatas and all other written boundaries
- **Wrong:** fermatas stored as articulations, on bar lines or on rests are not seen. The present analysis reads no breath, caesura, double bar, tempo change or rehearsal mark.
- **Required:** S-39 to S-43; Rulings 48, 50, 51, 54; the ruling of 17 December.
- **Today:** `chordHasFermata` (note model :167-179). Run 12's reader R brings a part of this.
- **Change:** extend R's reader and add no second one. Each mark once, with position, kind, scope, witnesses and strength. The flag stands where the bearing note *ends*. All bar-line kinds, plain ones included; every bar start carries BAR-LINE beside its other flags. Time-signature changes, endings, rehearsal letters. Slurs and dynamics are not admitted (Ruling 50). A section break is recorded as a mark in the list and gets no effect. **Removed:** `chordHasFermata`, `hasFermata`, `collectMarkerTicks`.
- **Proof:** `rf_marks` once completed. The same fermata as annotation and as articulation gives identical facts. A meter and key change at one bar gives three flags, BAR-LINE among them. A slur gives nothing. **Tests that change:** `note_notated_tests.cpp:112`; `phraseboundaryview_tests.cpp:182, 204, 275`.
- **How often:** fermata moments in 613 of 948 core scores. The 361 DCML chorale files store all fermatas in the form we do not read.
- **Where:** branch. Reading articulation fermatas could enter the program, since the fact has the same meaning; held and shown if tried. **Depends on:** R; strength from 4-11. **Beside:** the notes and the bars.

### 4-19. The pedal, let-ring lines, the instrument and the tempo
- **Wrong:** the present analysis knows no pedal. The old one gave the right hand none.
- **Required:** S-54, Ruling 59, L2-S47; OQ-L2-19; Vincent, 25 December, 12:58 and 12:59.
- **Today:** old tail in `regiontonecollector.cpp:113-341`, scoped to one staff (`metricweights.cpp:162-167`).
- **Change:** (a) spans with kind (damper, sostenuto, una corda, half), **the part they act on**, visible and playing flags. A text naming damper *and* soft pedal ("2 Ped.") is a damper. A pedal on one of two one-staff keyboard parts is flagged. PEDAL-HELD from the press up to, but not at, the lift. `findOverlapping` includes both ends and returns a shared list: filter it and copy it. (b) Pairs of (note, pedal mark that catches it), never a changed release. Save the old rules "released inside the span" and "earliest lift". Do **not** save the staff scope, the four-whole-note limit or the weight 0.3. (c) Let-ring lines the same way, on their own staff. *Laissez vibrer* is only a mark, because the importer makes one from every unmatched tie. (d) Per part and place: instrument identity and decaying, sustaining or unknown, from one table; pizzicato and arco as marks; tempo with "stated" or "not stated". No numbers for decay.
- **Proof:** `rf_pedal` without its second list; C §1.4 and §2.4 (staff scope, change of pedal, request edges, sostenuto, two pianos); `eb_pedal`; flute changing to piano at bar 3. **Tests that change:** `engravingbridge_branch_tests.cpp:362-503`; `notationimplode_tests.cpp:634-656`.
- **How often:** 3,063 marks in 105 core scores; 4.1 % of core onsets lie under one. Material: Chopin mazurkas, Beethoven sonatas, Grieg, Liszt.
- **Where:** branch. **Depends on:** R; the pairs on 4-13. **Beside:** all others. Needed by step 5.5.

### 4-20. Repeats and endings: what follows what
- **Wrong:** the first ending is read as leading into the second. The jump back is never read.
- **Required:** S-27, S-42, L2-S46 (5 October and 7 December); Ruling 50 for segno and coda.
- **Today:** nothing under `src/composing` uses MuseScore's repeat list.
- **Change:** repeat flags plus a list of junctions (from, to, pass), taken from `score->repeatList(true)`. Do not write a second unfolder and do not unfold the notes. A written neighborhood that no pass plays is marked so. Fine is a mark. A return that is not written is never invented.
- **Proof:** `rf_volta`, `rf_upbeat_split_repeat`; Minuet, Trio, D.C. al Fine; segno and coda; a tie and a pedal across an ending (no draft has these).
- **How often:** repeat bars in 500, endings in 84, jumps in 16 of 948 core scores.
- **Where:** branch; used in step 6. **Depends on:** 4-10, which itself needs only the ending each bar belongs to, not this list. So the circle D's checker feared does not arise.

### 4-21. The true start and end of the music
- **Wrong:** if empty bars precede the music, a fixed passage beginning at the first sounding bar does not get the opening's key signature lean. With empty bars at the end, the end of the music is never known.
- **Required:** Rulings 40 and 46 (vi); D-450; Vincent, 24 December, 20:03 and 20:04.
- **Today:** `startsInFirstMeasure`, `reachesStart`, `reachesEnd` (adapter :511, :655-656). The last two also decide whether held notes and bar 0 are trimmed (:657-663) and end the growth (`jointboundedspan.h:146`).
- **Change:** four facts (record start, record end, first onset, last release) plus the edges of the request as marks of their own. State the trimming rule on its own: keep every note that sounds in the passage. Walk outward only through silent bars. Only notes that count can set the start.
- **Proof:** a **fixed** passage on bars 3-6 after two empty bars has the same opening as one from bar 1 (a growing request often passes today). `rf_silence_edges`; drums in bars 1-2, piano from 3; a score without notes. **Tests that change:** `joint_passage_facts_tests.cpp:144, 260-292`; `joint_passage_guard_tests.cpp:350`.
- **How often:** empty bars at the edges not counted; every piece has a start and an end.
- **Where:** branch. The opening lean after empty bars could enter the program, held and shown. A section break does not restart the piece (Ruling 50 stands). **Depends on:** 4-02, 4-12, 4-15.

### 4-22. Joining, and the removal of the old parts
- **Change:** the adapter, the decoder's preparation, the record's count and the growth read the new facts; everything named "Removed" above goes in the same landing. The new facts have no major/minor tag; the program keeps it until step 7. Labels without an absolute tick are counted before the bar numbers change (`compare_analyses.py:751`).
- **Required:** the plan's "no second reader of the score". **Today:** as in the items above.
- **Proof:** 4-01's list of unbuilt blocks is empty. A passage's facts equal the whole score's facts cut to it, on all new scores. Transposing the score and reordering its staves change only what they must. The new independent reader agrees on the open classical collections, not only the chorales. `joint_passage_guard_tests` has its three named exceptions.
- **How often:** every score. **Where:** branch. **Depends on:** all others on the branch.

### 4-23. The bass that is *shown* (held, not recommended early)
- **Wrong:** about 1 chord in 21 in the chorales shows an inversion taken from the lowest struck note, although another note is held below.
- **Required:** L2-S28: the inversion is a decision over the whole chord. **Today:** record :248-251; `sectionrecordadapter.cpp:193-194, 244-252`; `batch_analyze.cpp:5316-5324`.
- **Settled between the readers:** no learned value stands in the way, as B says. But the simple swap is not shown to be a gain, as B's checker found: of 617 changed chords, 126 clearly gain a usable bass and 184 lose one, often through a passing or suspended bass note. **Do not make the swap in step 4** unless a measurement against the human inversions is positive. The real cure is step 6 item 3.
- **Change if it is measured as a gain:** show the lowest sounding note at the chord's first moment, but keep today's note where the new one is foreign to the chord. **Proof:** bwv10.7 bar 21 beat 3 (V6 shown, G held below). **How often:** 617 of 13,063 chords. **Depends on:** 4-15 or the note model; step 3's inversion figure.

### 4-24. The specification and the register say what was built
Amend on the record, reported to Vincent and not asked: S-3 (instrument facts); S-11 (premise on %); S-15 (linked staves, chord track, slashes); S-24 and OQ-7 (tie between two spellings); S-25 (*l.v.* as an import artifact); S-34 (6/4, 9/4, 12/4; halvings under irregular meters; written groupings); S-35 (falsifier: "at a *notional* bar's start"; uneven periods); S-36 (unmarked short bar; second endings); S-41 (let ring); S-54 (kinds and part scope only); OQ-8 and OQ-11 closed. After Vincent's answers: S-20 (x heads), S-21 and OQ-2, OQ-5. Also the register and `ARCHITECTURE.md` lines at the end of part 1. **Where:** with the item each belongs to.

## 3. The split into parallel worktrees

**Rule: only the joiner edits the shared files.** On `master` the joiner is worktree P1; on the branch it is R7. Shared files: the adapter, the decoder, the record, growth, `batch_analyze.cpp`, both `CMakeLists.txt`.

**On `master`, before the branch starts** (the branch builds on the same files, and `master` is frozen after step 4):

| Worktree | Items | Files | Runs beside |
|---|---|---|---|
| P1 notes (one thread, in this order) | 4-02, 4-03, 4-04, 4-05, 4-06, 4-08, 4-07 when answered | `note_model.{h,cpp}`; `regiontonecollector.h`; `notationanalysisinternal.h`; `notationtuningbridge.cpp`; `notationcomposingbridge.cpp`; `notationimplodebridge.cpp`; `notationinteraction.cpp`; `notationcontextmenumodel.cpp`; the staff property in `src/engraving`; and alone all shared files | P2, P3 |
| P2 key signature | 4-09, program part | new `keysignaturetrack.{h,cpp}` and its test. Its few lines in the adapter, the record and `notationimplodebridge.cpp` are landed by P1 | P1 |
| P3 upbeat measurement | 4-12, trial only, in a copy that is thrown away | none kept | P1, P2 |

The items inside P1 cannot be split: they change the same functions of `note_model.cpp`. The full chorale pass is run once per landed item.

**On the branch:**

| Stage | Worktree | Items | Files it alone edits |
|---|---|---|---|
| 1, alone | R0 frame | 4-01 | new fact types, all empty files, both CMake lists, the option in `batch_analyze.cpp`, the comparing test, `rf_*` |
| 2, together | R1 notes | 4-13, 4-14 | `note_model.*`; the independent extraction in `tools/joint_estimator` |
| | R2 bars | 4-10, 4-11, 4-20, bar side of 4-12 | new bar files. It **copies nothing** from the adapter and only names what R7 deletes |
| | R3 marks and pedal | 4-18, 4-19 without the pairs | R's reader files in `notemodel/`; the instrument table |
| | R4 signature | 4-09, branch part | `keysignaturetrack.*` |
| 3, together, after R1 | R5 moments | 4-15, 4-14's slicer part, 4-21, the pairs of 4-19 | `slicer.*` |
| | R6 voices | 4-16, then 4-17 after R5 | `voicelinearview.*`, `voiceleadingprofiles.*` |
| 4, alone | R7 joining | 4-12, 4-22 | the adapter, the decoder, the record, growth, `batch_analyze.cpp`, both CMake lists, all changed old tests |

R1 reaches a small conflict: deleting `notatedNotes()` breaks the adapter. R1 therefore builds the joined list completely and leaves the old one standing; R7 deletes it in the final landing. The same holds for `melodic()` and the grid. Until R7 lands, no old and new path is released together.

## 4. Facts for step 5's design list

1. **The signature's tag trap in numbers.** The tag's weight of 1.0 carries the *signature* too, since the "no tag" row is the same for all keys. Hiding the tag therefore measures the loss of both. Two arms are needed: tag hidden, and tag hidden with the major and minor rows merged. The table is also counted over every key stretch but used only for the first, and its shares add up to 1.146 and 1.176 instead of 1 (E5).
2. **Late passages** always keep the opening signature's major key as a candidate, and never the one in force (decoder :636-643). Candidate keys are chosen from *struck* notes only (:476-499).
3. **Differing signatures in two hands** (Bartók op. 6 no. 1): trial of how they lean; "top staff" is excluded, because reordering staves may not change the answer.
4. **The pedal set** needs the pairs, not only the spans. Declared instruments can be false: a chorale on two piano staves says "piano", and decay would weaken notes a choir sustains.
5. **The bass** is foreign to the chosen chord at many first moments (4-23). When the bass part rests, the lowest note may be an upper voice, as in Corelli op. 1 no. 8, movement d, bar 2 beat 3.
6. **What counts twice:** a note name is doubled at 69.5 % of chorale moments, and the tables were counted that way. OI-277's scripts are missing and the test must be repeated.
7. **Beat strength:** one weight per class *and period*. Moments and notes need separately learned weights. A chord change off the grid must stay possible (L2-S12). 4/8 and 4/4 must give the same analysis, so the period is read relative to the beat. The cadence window counts four quarters today and should count four beats.
8. **Repeated notes** count as steps today: 10,915 of 74,140 touching pairs in the chorales (OQ-L2-21). "No neighbor on either side" was learned from a single note.
9. **Repeats:** a passage that ends at an end-repeat has two musical neighbors after it. Growth and the search must know this (step 6).
10. **Section breaks:** 137 in the 1,687 classical scores, 11 of them inside the music, most at a trio or new section of one piece. In the 186 others, 16 scores have them inside. Ruling 50 stands until a trial argues otherwise.
11. **Silence:** 159 inner silences in 63 chorales, 4,039 in 411 core scores. Until now no chord decision has seen one.
12. **Tremolo signs stay recorded**, so tremolos can be tried together with broken chords.
13. **A staff with its own meter** (5 core scores, mostly 12/8 against 2/2): its signature is recorded; whether it weighs its notes is step 5's.
14. **The three limits of the yardstick:** the chorales have no compound meter, no second voice on a staff and no uneven tuplet; the classical collections have no %, drums or tablature; the values were learned with upbeats left out.

## 5. Not checked, or uncertain

1. Nothing was built or run. No draft score has been opened in MuseScore. First to be tried: the partial tie, the linked tablature, the two-bar %, the pedal ending inside a bar and the open signature.
2. No effect on the precision of chords or keys has been measured for any item.
3. What run 12's reader R and its chord-track change deliver. The tables here state only what they were told to do.
4. Whether the gate's chorale files contain hidden or silent notes, a second voice or a %. They are not in the public repository. The byte-identity proof will show it.
5. The number of two-note tremolos in the extra scores: recounted here as 603 signs in 12 files, all on pitched staves. The choices file now says the same. Its classical figure, 458 in 25, was confirmed.
6. Empty movements caused only by the upbeat: 14 of 52 (D) or 17 of 52 (H), from two records.
7. The rule for short *second endings* in 4-10 was reasoned out here and has no second reader. It needs its own test score.
8. How MuseScore stores a tie between two voices, how a chord behaves when only some of its notes are on capo strings, and whether pizzicato reaches us reliably from imported files.
9. A tuplet rounded by an import keeps its error.
10. How often a file holds the two hands of one piano as two parts, and how often music has empty bars before it. Neither was counted.
11. The jazz collections, PDMX and OpenScore were not counted. Those are the likeliest places for drums, transposing instruments and %.
12. The bodies of several existing tests were not read; the lists of "tests that change" come from names, line searches and the readers' extracts.
