# V3: whole-score work, run 11, at HEAD 79938d7c9ee5cf43f4f4312ce54e5c7e585db8a1

Method: the code was read at HEAD. I ran 24 composing tests (all pass, `tests.txt`) and passage growths on five crafted
scores with the read record on (`exp/make.py`, `exp/out.txt`, `ninja_build_rel/batch_analyze.exe`).

**Verdict.** The bounded path (`produceNotationRecord` with ticks, `growBoundedSpan`, `produceBoundedNotationRecord`, the
tool's product mode) does no whole-score note walk, fact building, bar map, bar search or decode, and has no whole-score
fallback. Measured: the same click on a 200-bar and a 1,600-bar score makes the same number of reads at every place, and
takes 738 ms and 740 ms (bar step). One whole-score walk in the new analysis is still there and is named nowhere (F1).

## First-kind points

### F1. `analyzeSectionFromRecord` takes a passage and walks the whole score; the run missed it and no list names it
- **Code:** `src/composing/analysis/section/sectionrecordadapter.cpp:310-327`. The function takes `from` and `to`, then
  calls `NoteModel::build(sc)`, the whole-score build. It needs notes only for the segments that overlap `[from, to)`
  (`:355`).
- **Callers:** `notationcomposingbridge.cpp:1644`, `notationimplodebridge.cpp:1426`, `notationtuningbridge.cpp:833`.
- **It was run 11's work.** Inventory Part 1A, headed "all → run 11, first piece", lists it in its last row. P's brief
  leaves it out of item 1's list and of the files P may change. P's findings do not mention it.
- **No list of what remains has it.** Report section 3 names MuseScore's own actions, "the older analysis's shared helpers"
  and the seam tests. OI-445 names the same. This function is none of them: it is a helper of the **new** analysis, in the
  composing library. If B3 only swaps the producer call, each of these actions still walks the whole score.
- **How strong:** it meets the first limb of the definition (a passage request doing whole-score work unasked). It is not a
  regression: run 11 did not touch the file. **Reverting a commit would not help.** The report does say that MuseScore's
  actions still do whole-score work, so its headline is not false; its list is incomplete.
- **Needed:** name it in report sections 3 and 9.6 and propose it for OI-445. The code fix (build over the range) is for
  B3 or a later run.

No other first-kind point. I found no statement that calls whole-score work removed where the bounded path still does it.

## Second-kind points: the code

### S1. A sounding-set step reads up to the limit into a silence, outside the step's allowed set
- `BoundarySide::toNext` (`jointboundedspan.cpp:102-130`) reads measure after measure until it finds a boundary. If none
  comes before the limit, the side does not move (`:118-120`), so the measures it read are not in the step's span.
- **Measured** (music to bar 101, then silence for bars 102 to 180, click on the last note): limit 8 walks bars 103 to 109
  outside the allowed set, limit 32 walks bars 103 to 133. The last step's span ends in bar 101.
- It is bounded by the limit, not by the score's length, so it is not whole-score work. It does break P's item 5 ("the
  allowed set of each step is that of the step's span"), and report section 3's "every step of a growth ... read the
  measures of their own span, one measure on each side" is not true here.
- No test has a silence that outlasts the limit. Z's findings say the limit was tested on fixtures only.
- Bar steps are not affected.

### S2. The list of meter changes is walked whole, many times in one growth
- `buildGrid` (`jointfactadapter.cpp:162`) and `scoreFactsOf` (`:372`) read every entry of the time-signature map.
  `buildGrid` runs in every fact build, in `scoreBars` and in every `barStartTick` call (`:423`, `:435`, `:499`).
- **The brief allows it** (item 2's closed list). It scales with the number of changes, not of bars. In a score that
  changes meter in every bar the two are the same: measured, 200 bars gave 2,225 and 3,246 lookups in one growth, touching
  every bar.

### S3. A tied chain is followed to both its ends, and the facts do not use the result
- `NoteModel` resolves each chain with `firstTiedNote` and `playTicksFraction` (`note_model.cpp:155`, `:316`, `:441`).
  `buildAdapterFacts` reads only `notatedNotes()` and never the resolved events.
- **The brief allows it** (tie pointers). For a drone tied through the whole score it reaches the score's first bar:
  measured, 97 bars outside the allowed set, 1,466 and 2,943 reads in one growth.

### S4. One point lookup can lie two measures before the span
- For the later half of a split bar, `eventMeasureOf` looks up the measure before the bar's first half
  (`jointfactadapter.cpp:286`). It is a lookup by tick, which the brief allows.

## Second-kind points: the guard

### G1. The guard passes at six of its twelve C++ places because nothing records there any more
- After P-1 no code records at "meter changes", "meter fields", "span cut" or "selection search". "Bar list" and "bar range
  search" are recorded only in `eventBars` and `eventRangeOfBars`, which no passage request calls with events. The two tool
  places (bar table, key list) are not reached in product mode either.
- The old code is gone, so this is a true pass, but it is not a check. Report section 3's "after P-1 it passes at every one"
  should say so.

### G2. Point lookups are hardly guarded
- `expectInside` skips `PointLookup`, and so does the Python guard (`test_batch_analyze_span_product.py:164`, `:200`).
- Only two tests look at them: at most 60 for one tick range (`joint_passage_guard_tests.cpp:335`), and their bars for one
  fact build (`:354`). None looks at a growth or at the product mode. The test's header says their number "may not grow with
  the score"; no test compares two score lengths. My 200 and 1,600-bar runs do, and it holds (49 and 69 lookups on both).

### G3. Reads that the recorder does not see
| Read | Where | Risk |
|---|---|---|
| any new walk whose author adds no `recordRead` call | everywhere: the record is placed by hand | the main gap: such a walk passes the guard |
| the forward half of a chain that begins before the walk | `note_model.cpp:338` through `playTicksFraction`; only the backward half is recorded (`:322-329`) | the drone runs to bar 200, and the record names nothing past the step's own bars |
| `firstTiedNote` in phase 2 | `note_model.cpp:441` | the same chains again |
| first and last measure, score end | `note_model.cpp:218-222`, `jointfactadapter.cpp:174`, `:496-497` | single lookups, allowed |
| key signature and mode at tick 0 | `jointfactadapter.cpp:392` | single lookup, allowed |
| one measure back | `jointfactadapter.cpp:535` | allowed |
| loops over staves and parts | `jointfactadapter.cpp:516-529`, `note_model.cpp:366` | scale with the staves, not the length |
| the decoder, the posterior slice, the record's own modal reading | `jointnotationproducer.cpp:60-61` | they read only the recorded input |
| work on another thread | the recorder is `thread_local` (`note_model.cpp:48`) | none today |

### G4. Paths the guard does not cover
- `analyzeSectionFromRecord` (F1), and every MuseScore action (known, OI-445).
- A silence that outlasts the limit (S1).
- A chain that runs on past the span (G3).

## Every path followed

| Path | Scales with the score's length? | Verdict |
|---|---|---|
| `NoteModel::build(sc, a, b)`, `extend` | no; measures of the loaded span | clean (S3 for ties) |
| `NoteModel::build(sc)` | yes, by its name | explicit whole score; not on the bounded path |
| `buildAdapterFacts` with ticks: notes, sorts, events | no; the span, one measure before, the downbeat after | clean |
| `buildScoreFacts`, `buildGrid` | with the meter changes | allowed by the brief (S2) |
| grid look-ups, `eventMeasures` | no; made for the span only | clean (S4) |
| `scoreBars`, `barStartTick` | no; look-ups, at most a few rounds | clean (S2) |
| staff-to-part map, staff loops | with the staves only | allowed |
| `staffIsEligible`, `ppitch`, `tpc1`, instrument, capo, ottava offset | no; look-ups by tick | clean |
| spanners | no loop over them; an ottava's offset is a look-up by tick | clean |
| key signature | one look-up at tick 0; no key-list walk | clean |
| `tick2measure`, `nextMeasure`, `prevMeasure`, `firstMeasure`, `lastMeasure`, `endTick` | an index or one step, past any frames | clean |
| `produceNotationRecord` with ticks, `produceSpanRecord` | no | clean |
| `decodePiece`, `assembleNotationRecord`, `computeModalReading` | they see only the span's facts | clean |
| the opening prior's test (O) | one comparison with the first measure | clean |
| `growBoundedSpan`, bar steps, any count | no; each step its own span | clean |
| `growBoundedSpan`, sounding-set steps | no; up to the limit | S1 |
| a growth that reaches both ends | its own steps get there, reported as `WholeScore` | as D-262 |
| `recordOfSelection` | step 0's notes | clean |
| `--span-study` product mode, header and end | `buildScoreFacts` only; the bar table is built from no events | clean |
| product mode with `reuseAnalyses` | keeps the run's own span analyses | clean |
| `--span-study` growth, facts, fixed-window, measures | yes | explicit reference modes |
| excluded staves: the product mode passes none; `chordTrackExcludeStaves` loops over staves | with the staves only | clean |
| `analyzeSectionFromRecord` with a range | **yes** | **F1** |
| MuseScore's four calls of `produceNotationRecord` | yes, `wholeScore()` | known, OI-445 |
| older analysis: `analyzeRegions` (`regionanalyzer.cpp:593`), `sectionanalyzer.cpp:218`, `phraseboundaryview.cpp:293`, `regiontoneprimitives.cpp:98`, `regiontonecollector.cpp:407`, `notationcomposingbridgehelpers.cpp:241` | yes | known, inventory 1B and 1C, OI-445 |

## The instruction and the report
- **Instruction:** P's item 1 omits the inventory's row for `sectionrecordadapter.cpp:327` (F1).
- **Report section 3:** F1 is missing from "What remains whole-score"; S1 is an exception to "every step"; G1 belongs beside
  "passes at every one".
- **Report section 9.4**, "a passage is now read without touching the rest of the score": true of the notes, except S1. The
  meter changes, the first and last measure and the opening key are still looked up. The next sentences rightly say that
  MuseScore does not use this path yet.
- **Report section 9.6:** the proposed OI-445 line should add F1; S1 has no line.
- **Right as written:** "Whole-score work is not removed" (top of the report), and OI-445 staying open.

## Whole-score analysis I ran
- The composing tests above include whole-score reads and decodes of their small fixtures; about 15 s for all 24 tests.
- The crafted scores: passage requests only, six runs of 3.4 to 4.4 s each with loading. No whole-score decode.
- Not checked: that the two executables were built from exactly this HEAD. They do contain Z-1's tests and step unit.
