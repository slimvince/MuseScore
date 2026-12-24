# B3 prediction (written before any change to code and before any test or measurement run)

Base: local commit f4bc3b53a6 (HEAD 5cda119f32 plus B1-2's held patch). At this point B3 has only built the
unmodified base (BUILD_EXIT 0). No test, no analysis process has been run and no source file changed.

## What will be built

- One request function in the notation bridges, used by all nine actions. Input: score, tick range, excluded staves.
  A range that starts at or before tick 0 and ends at or after `Score::endTick()` is asked as
  `AnalysisSpan::wholeScore()`. Any other range goes through B2's loop with the four settings read from
  `IComposingAnalysisConfiguration`. A failure is logged and returns nothing; there is no fallback.
- Status bar, context menu on a note, context menu on a rest, Tune as: the range is the bar that holds the tick.
- Add chord symbols, Add Roman numerals, Add Nashville numbers, Tune selection, chord track: the selected range; with
  a single note, the analysis covers its bar.
- The two whole-score fallbacks in `notationinteraction.cpp` are removed; the two commands are greyed out unless a
  range or a single note is selected.
- The fixed look-ahead is replaced by what the loop's last analysis read after the selection.
- The record cache's key: score state (score, changes channel, Concert Pitch), excluded staves, range, settings.

## Premises

| # | Premise | Status | Evidence |
|---|---|---|---|
| 1 | All record-arm requests of the notation module are the four calls to `produceNotationRecord(..., wholeScore(), ...)` in notationcomposingbridge.cpp (2), notationtuningbridge.cpp (1), notationimplodebridge.cpp (1) | verified | git grep over src/ and tools/ |
| 2 | Each growth step raises `notationRecordSpanProduceCount` by 1 and `notationRecordProduceCount` by 0 | verified by reading | jointboundedspan.cpp 317-326, jointnotationproducer.cpp |
| 3 | `detectCadences` and `detectPivotChords` read regions after the selection only as evidence | verified by reading | sectioncadencedetection.cpp 59-269 |
| 4 | With no region after the selection, a dominant at the selection's end is labelled "HC" where today it can be "PAC" (label written at the dominant) | verified by reading | same file, 129-151 |
| 5 | A tie chain's authority note lies before the tuned range only when split-and-slur is off, and then the call has edited no note structure | verified by reading | notationtuningbridge.cpp 1100-1145, 1239 |
| 6 | A real `MasterNotation` with its interaction and accessibility can be built in notation_tests with only `INotationConfiguration` mocked | unverified | constructors read: only `canvasOrientation()` is called |
| 7 | `NotationActionController` can be compiled into notation_tests | unverified | it needs one static function of the QML library |
| 8 | A submenu that shows one action code twice updates only its first item when the action is enabled or disabled | verified by reading | comment and code in appmenumodel.cpp (onActionsStateChanges) |

## Figures

- Per action, single note in the middle of a fixture of at least 8 bars, cache empty: whole-score count +0, span count
  between +2 and +34 (stop test A needs two equal readings; limit 32 at 1 bar per step). Expected on a short test
  score: +2 to +8.
- Second query of the same kind in the same bar, no edit between: +0 and +0 (cache).
- Select all, per range action: whole-score count +1, span count +0. (Tune selection may add span requests only for a
  tie chain that begins before the range: none with select all.)
- Nothing selected, Tune selection and the chord track: +0, +0, no undo step.
- On the base the same test gives whole-score +1 and span +0 for each of the nine actions, for both selections, and the
  two commands report enabled with nothing selected. So all nine action checks and the greyed-out check fail there; the
  select-all check passes there.
- `batch_analyze` output: 0 differences on the compared chorales, joint and legacy (no file it links is changed).

## Existing tests expected to change

notation_tests:
- `notationnoteseam_recordcache_tests.cpp`: all its tests count whole-score requests for note queries. Expected to
  fail with whole-score count 0 where they pin 1 or more. Tests that pin only "no further request" may pass.
- `notationnoteseam_skipdecode_tests.cpp`, `SomethingShownDecodesAsBefore`: pins 1 whole-score request; becomes 0.
  `NothingShownDoesNotDecode` keeps passing.
- `notationnoteseam_record_tests.cpp`: compares the note's reading with the whole-score record. Pins 1, 2, 4, 5 may fail
  where the bounded reading, the content score or the key differs; if the loop reaches both ends of these short
  fixtures the values are the same and they pass. Expectation: at least the exact content score of pin 1 or 5 fails on
  one fixture, probability about 50 %.
- `notationtuning_producecount_tests.cpp`: the two count tests keep passing (range = whole score, 1 whole-score
  request). `RecordArmTieChainOffsetsEqualNoteSeamAnswer` compares a whole-score tuning with the bar's reading: may
  fail, about 40 %.
- `notationtuning_tests.cpp` record-arm test, `notationimplode_tests.cpp`, `notationannotate_tests.cpp`,
  `notationinteraction_harmony_pinning_tests.cpp`: run on the legacy arm or on whole ranges; expected unchanged.

pipeline_snapshot_tests (they need scores under tools/dcml, so the session's main tree shows them):
- `MatchesGoldenSnapshot` (11 scores): the record arm is on; each downbeat query now reads its bar and the annotation
  reads its 16 bars. Expected to differ on most of the scores longer than 16 bars and on some shorter ones.
- `SectionRecordAdapterAnnotation.RecordArmEmitsRecordDerivedStrings` and
  `ImplodeRecordArm.RecordArmEmitsRecordDerivedChordTrack`: compare written Romans with the whole-score record on
  chorales 001 and 003, 16 bars selected; may fail where a reading near bar 16 differs, about 50 % each.

composing_tests: 0 changes.
