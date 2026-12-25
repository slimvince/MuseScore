# V3: second paths and whole-score work in what run 12 touched

Master read at `500b33c5b1` (HEAD; the four commits 831842380e, a8d1e7047b, 494176145a, 500b33c5b1 on base 66aa303c01).
W-2 read as a patch only (`W/W-2.patch`); it is not on master. Everything here comes from reading. Nothing was built or run.

## The four questions, answered

| Question | Master now | If W-2 landed |
|---|---|---|
| Does the chord track get its notes from one source? | **No.** Two collections, neither of them the notes the decode read: `sectionrecordadapter.cpp:327,355` and `notationimplodebridge.cpp:642` | **Yes for the notes' pitches** (`recordTones` at both sites). The places where the track is cut still come from a separate walk of the score (B3) |
| Does a passage request walk the whole score? | **Decoding: no. Building the section from the passage's record: yes** (`sectionrecordadapter.cpp:327`). R's reader: no | No: the adapter no longer reads the score |
| Does the guard test cover W's sites? | **No.** No commit of this run changes `joint_passage_guard_tests.cpp`, and no test in it calls `analyzeSectionFromRecord` | The adapter: yes. The chord track's own stretches: no (A2) |
| Does the batch output come from the record the app reads? | **Yes**, the same record type from the same producer (`batch_analyze.cpp:5365-5380`), with two limits (B1, B2) | Unchanged |

## FIRST-KIND POINTS

**None.** No commit adds a second path that anything reads, and none adds whole-score work on a passage request.

The closest call, so the session can disagree: **R's reader (500b33c5b1) works out facts that other code also works out** (list in A1).
I do not count it as first-kind, for three reasons: the run's brief orders the reader; the plan's step 1 item 2 orders it as the
replacement of the old marker reader; and nothing in `src/` calls it, so no output is worked out by two paths today. It becomes
a real second path on the day step 4 connects it, unless the copies in A1 go in the same change.

## A. Points on this run's work, not first-kind

### A1. R (committed): facts now read in two places

1. **Fermatas. The two readers can disagree, and the other one is live.** The joint analysis reads `NotatedNote::hasFermata`, set by
   `chordHasFermata` (`note_model.cpp:168-181`), which needs the fermata on the chord's own track (`:176`). R's `attachFermata`
   (`notatedmarks.cpp:296-327`) falls back to any voice of the staff (`:307-309`). So a fermata written in a voice that is empty at
   that place stands on a note for R and on none for the decode. Step 4 must keep one rule.
2. **The end of a tied note, inside one R request.** `attachFermata` follows `lastTiedNote()` (`notatedmarks.cpp:320-325`); the note model
   R builds in the same request (`:398`) has the tie-resolved release from `playTicksFraction()` (`note_model.cpp:156`).
3. **Which notes count.** The test "plays, visible, eligible staff" is written again at `notatedmarks.cpp:402`. It already stands in
   `slicer.cpp:40`, `phraseboundaryview.cpp:63` and `voicelinearview.cpp:37`, and with extra conditions in `regiontonecollector.cpp:82-83`,
   `regiontoneprimitives.cpp:56,233` and `chordslicedecoder.cpp:151`.
4. **Sostenuto or damper.** The same two symbol strings are compared at `notatedmarks.cpp:371` and `metricweights.cpp:152`.
5. **The marks themselves,** beside the old `collectMarkerTicks` (`phraseboundaryview.cpp:98`) and `buildPedalWindowIndex`
   (`metricweights.cpp:131`). Known: both belong to the old analysis and go with it. On master today `buildPedalWindowIndex` is also reached
   by the present analysis through `weightedPcView` (`regiontonecollector.cpp:107-110`), so it can go only after W-2 or its like.

R's reading is bounded: measures of the range (`notatedmarks.cpp:138-141`), a note model of the range (`:398`), ties followed by the ties.
Its own test checks the mark walk and the note walk (`notated_marks_tests.cpp:300-313`), not the tie reads or the single lookups. Two remarks:
- `ReadPlace::MarkWalk` is not in the guard's list (`joint_passage_guard_tests.cpp:122-132`). The guard checks only listed places, so a
  new place passes unseen. When step 4 connects R, add it there; better, make the guard fail on any place it does not list.
- `spannerMap().findOverlapping` (`notatedmarks.cpp:354`) rebuilds MuseScore's index over all the score's spanners if it is stale
  (`SpannerMap::update`, called when `m_dirty`). That is MuseScore's own index, not a walk per request, and the guard cannot see it.

### A2. W-2 (held): what it would do

- It removes both collections on the present analysis's path: `NoteModel::build(sc)` and `weightedPcView` leave the adapter, and
  the chord track's stretches call `recordTones`. The old path (`record == nullptr`) keeps `collectRegionTones`, as ordered (known).
- **The guard case is a real one.** On the code before it fails for all six passages with the note walk touching bars far outside the
  passage, 78 entries in one pass (`W/guard_before_final.txt`), and the other nine tests pass.
- **What that guard does not see:** the chord track's stretch site, which lives in `mu::notation` (the brief leaves it to step 2), and any
  walk over the record's notes, because `recordTones` reports no read.
- **Work that grows with the score remains.** `recordTones` starts at the first note of the record for every stretch and only skips what
  ended earlier. The chord track always asks for the whole-score record (`notationimplodebridge.cpp:1421-1422`), so 4 bars near the end pass
  every earlier note once per stretch. This is far cheaper than today's whole-score note model per stretch, and it is bounded once step 2 gives a
  passage record. Starting from the first note that can still sound would remove it now.
- **The upbeat is filled from the next region, not from a source of its own.** The decode drops an upbeat's notes, so `recordTones` is
  empty there, and the code then keeps the tones copied from the chosen region (`notationimplodebridge.cpp:638,644`), which for an upbeat is the
  following one. `W/changed_written_notes.tsv` fits this: in chorale 001 the bass at tick 0 changes from 43 to 55. The fallback is old; W-2
  makes it fire. The user should be told that the upbeat then shows the next region's notes, not just "changed".
- **One more small copy.** The rule "leave out bar 0" would stand once more, in `assembleNotationRecord`, beside
  `jointdecoder.cpp:103,126,136`, `jointnotationrecord.cpp:132` and `jointfactadapter.cpp:662`. Step 4.2 has to change all of them.
- `excludeStaves` becomes an unread parameter. It is right only while each caller passes the set the record was made with; all three do today.

### A3. T (committed)

`runJointInference` no longer loads, decodes or renders on its own, and `writeJointInferenceJson` takes record segments only. It builds the
facts itself and hands them to the producer, which uses the same two functions as the app's call; that is not a second path.

### A4. W-1 (committed)

A pure move: one definition of `groupKeyAreas`, two callers (`sectionanalyzer.cpp:764`, `sectionrecordadapter.cpp:361`).

## B. Known, as the brief lists them

- The old analysis behind the switch, `--legacy-analysis`, and its dumps.
- The whole-score record MuseScore's commands request: `notationcomposingbridge.cpp:702-703` (status bar, one per edit through a cache) and
  `:1639-1640`, `notationimplodebridge.cpp:1421-1422`, `notationtuningbridge.cpp:828-829`.

## C. There before this run and still on master

### Whole-score work

**C1. The most important: the chord track builds the whole score's note model once per stretch.** `notationimplodebridge.cpp:624-646` loops
over every chord attack of the selection and calls `collectRegionTones`, which runs `NoteModel::build(sc)` each time
(`regiontonecollector.cpp:407`). The cost is attacks times score length. The helper's own comment says it "serves cold/test callers" (`:404-406`).
W-2 removes it on the present path. While W-2 is held, this stands.

**C2. All three commands build a whole-score note model in the adapter, and two never use it.** `sectionrecordadapter.cpp:327` runs for the
annotation (`notationcomposingbridge.cpp:1644`), tuning (`notationtuningbridge.cpp:833`) and the chord track (`notationimplodebridge.cpp:1426`).
In `src/notation/internal`, only the chord track reads `.tones` (`notationimplodebridge.cpp:680,1083,1105,1116`). For annotation and tuning the walk is
wasted, and removing it there would change no written note. **A part of W-2 could therefore land without waiting for the user**, for
example by filling the tones only for the chord track. `weightedPcView` also walks all the score's spanners for every region
(`metricweights.cpp:141`).

### Second paths

- **B1. The symbol the tool writes is not the symbol MuseScore shows.** The tool writes the record's `chordSymbol` ("GDom7"). MuseScore formats its
  own from the chord result (`notationcomposingbridge.cpp:1362`, `notationimplodebridge.cpp:1170`), by a recorded decision (comment at
  `notationcomposingbridge.cpp:1353-1361`). The Roman numeral is the record's in the annotation and the chord track. Listed in the
  duplicated-logic record, item 5; step 9.1.
- **B2. The tool excludes no staves; MuseScore excludes chord-track staves** (`batch_analyze.cpp:5365` passes no set). The records are equal only for
  a score without a chord track. Same record, item 1.
- **B3. A separate reader of attacks in the chord track:** `collectSourceInferenceTicks` (`notationimplodebridge.cpp:268-302`) walks the
  score's segments with its own filter. It stays inside the selection. Same record, item 9; step 2.3.
- **B4. The span study still has its own copy of the producer:** `spanStudyDecode` (`batch_analyze.cpp:5796-5822`) loads, decodes and assembles by
  itself, for separate timings, and leaves `atScoreStart` at its default, true (`:5815`). T-2 made its output come from the record but kept the
  copy. The commit's sentence "not worked out a second time from the raw decode" holds for the writer, not for this decode. Same
  record, items 4 and 7; step 2.5.
- The parity drivers' own `decodePiece` calls (`batch_analyze.cpp:4572, 4751, 4901, 5175`) compare against Python references.

## D. What was checked, and how

- The full diffs of W-1 (section files), T-1 (`batch_analyze.cpp`), T-2 and R (sources, tests, CMake), and W-2.
- Whole or in the relevant parts at HEAD: the producer, the record's assembly, the fact adapter from line 360, `Piece::prepare`, the note model,
  the section adapter, the guard test, the old marker reader, the pedal index, `SpannerMap::findOverlapping`, the chord track's emitter and
  wrapper, tuning's and annotation's record arms, and the status bar's cache.
- Searches limited to `src/composing`, `src/notation/internal` and `tools/batch_analyze.cpp`, for note-model builds, tone collectors, producers,
  decode calls, readers of `.tones`, fermata, tie and pedal reads, and eligibility tests.
- Evidence files: W's prediction, summary, guard run, the start of its comparison and parts of its changed notes; R's prediction and the first 150
  lines of its comparison; the duplicated-logic record.

**Not checked:** any claim that needs a run (the 705-of-705 and suite results are the commits' own words); T-1's Python files; the old
analysis's internals; the correctness of W-2's changed notes.

## E. To run later (after the timing measurement)

1. Does W-2 still apply? It was made on the state after W-1, and T-2 and R have since changed four of its files (`jointnotationrecord.h/.cpp`, both `CMakeLists.txt`). In a new worktree at HEAD
   (`git -C C:/s/MS worktree add --detach C:/w12/V3 500b33c5b1b0cd745fbc1eae3efc0337ab18f204`):
   `git -C C:/w12/V3 apply --check C:/Users/vince/AppData/Local/Temp/claude/s/470883766499/scratchpad/W/W-2.patch; echo "exit:$?"`
2. With W-2 applied and built there: `composing_tests.exe --gtest_filter="JointPassageGuardTests.*:RecordTonesTests.*:SectionRecordAdapterTests.*"`
3. The guard and R's reader on master as it is: `composing_tests.exe --gtest_filter="JointPassageGuardTests.*:Composing_NotatedMarksTests.*"`
4. A1 item 1 needs a new fixture: a fermata in voice 2 of a staff whose voice 2 is empty there. Compare `readNotatedMarks` (stands on
   notes) with `NoteModel::notatedNotes()[..].hasFermata` (expected false). No existing command settles it.
