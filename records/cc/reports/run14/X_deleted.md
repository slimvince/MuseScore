# What the deletion of the old analysis removed (fix plan run 14, piece X)

Base 17c8c41e3a5f5b03bb259a7e969e77a8f6345b34, last state 1a3ad01a5e7ffd8ec54281dd2ddf93fe02de04e0.
272 files changed, 156 files deleted, 1,409 lines added, 77,908 lines removed (git diff --shortstat).
Every deleted file, flag, setting key and name: `deleted_names.txt`. Every deleted test: `tests_gone.txt`.
All paths are under `src/composing/analysis/` unless they start with `src/`, `tools/` or a file name at the root.

## By patch, in the order they apply

### X-1 (12a6e07e96): the batch tool's old modes
- The batch tool's old way to analyze a score (`analyzeScore`, `inferLocalKey`, `writeJson` and helpers) and the choice between the batch's
  and MuseScore's version of it (`--dump-regions`, `--section-level`).
- Its diagnosis of one bar (`--diagnose-measures`), and its dumps of the old key candidates, cadence anchors, modulations, the old
  experimental key decision, tonicizations, the unused function chain, key margins and alternative chords.
- The old key and chord decoders' modes, the "full spine" modes, the grouping and progression dumps, the old joint probe.
- Overriding the old analysis's constants from the command line (`--param-override`, `--dump-param-defaults`, `--chord-*`, `--seq-*`, `--key-in-*`).
- 58 files of `tools/`: the scripts and tests that only fitted or measured the old analysis (list in `deleted_names.txt`).
- Three fields of the dump manifest (`fineGrainOverride`, `paramOverride`, `paramOverrideSha256`). The tool no longer links `notation`.

### X-2 (5ce21a89b6): the snapshot goldens
- From 11 goldens: the layers written by the old analysis (`implode`, `keyAreas`, `tickLocal`, and the `key` of each annotation entry), with
  the test code that wrote them. A script proved that every other part is byte-identical to S/F/goldens_start (11 of 11).

### X-3 (f64722d0c0): the switch and the old branches
- The setting `composing/useJointNotationRecord`, and the old branch behind it in the status bar's and annotation's code
  (`notationcomposingbridge.cpp`), the chord track (`notationimplodebridge.cpp`) and the tuning (`notationtuningbridge.cpp`).
- `src/notation/internal/notationharmonicrhythmbridge.cpp`: the entry of the old analysis for MuseScore.
- The old window by window analysis around a clicked note with its cache; the older analysis of one tick alone; the debugging capture.
- The pass-throughs in `notationcomposingbridgehelpers`, and the tests that compared the two analyses or timed the old one.

### X-5 (ea07b1fa1a, applies BEFORE X-4): the function chain that nothing called
- `chord/chordslicedecoder` (a chord decoder slice by slice); `function/` (forward override, a third cadence detector, a modulation layer, output,
  progression scoring, labels of the V/V kind, the resolver, a third Roman numeral writer, tonicization labels); `grouping/groupinglayer`;
  `progression/progressionrecognizer`; `engravingbridge/spellingview`; their tests.

### X-4 (7f2a34a002, holds X-8): the old analysis and the chord track's old note collection
- `region/regionanalyzer` (found the regions), `harmony/harmonicsegmenter`, `key/keyresolver` and `key/keymodesequence` (the old key),
  `chord/chordanalyzer.cpp`, `postscoringgates.cpp`, `chordpostpasses.cpp`, `chorddiagnose.cpp`, `keycollectionprobe` (chords by templates and correction rules),
  `function/harmonicfunctionlayer` (its function bonuses), `param/paramoverride`, `section/jointkeydecision` (an old experiment, not the joint
  estimator), `section/cadencekeyanchor`, `section/localmodulationdetector`, `section/sectionanalyzer`, `decode/chordpathdecoder.h`,
  `engravingbridge/regiontoneprimitives.cpp` (old readers of the notes); their tests.
- The old parts of files that stay: `chord/chordanalyzer.h`, `types/analysistypes.h` (the settings and context structures of the old
  chord and key analysis), `key/keymodeanalyzer`, `region/sparsechordrefinement` (only `diatonicDegreeForRootPc` stays), `region/harmonicrhythm.h`,
  `src/composing/analyzed_section.h`, `types/analysisutils.h` (three pitch-class mask helpers), `scoreharvest/metricweights`.
- X-8: `weightedPcView`, `collectRegionTones` and `soundingAt` in `engravingbridge/regiontonecollector`, and `buildPedalWindowIndex` with the staff
  filter type in `metricweights`: the note collection the chord track used before W2.
- Added: `chord/chordsymbolformatter.h`, `section/sectioncadencedetection.h` (declarations that stood in deleted or trimmed headers).

### X-6 (bb941737f3): settings
- `composing/useRegionalAccumulation`, `composing/onsetBoundaryThreshold`, `composing/inferKeyMode`, the 21 `composing/modePrior*`;
  the preset buttons, the 21 sliders and the "infer key and mode" checkbox; `key/modepriorpresets` with its test. A saved value is ignored.
- The two checkboxes that were grayed out when "infer key and mode" was off are now always enabled.
- The "X ped." text block of the annotation: it could not fire.
- The texts of BUILD_AND_TEST.md that named the switch.

### X-7 (ca72d3c3aa): the texture classifier
- `voiceleading/textureclassifier.{h,cpp}`, `textureclassifierreference.h`, their tests, the `textureClass` block of `--dump-vl`, its print in `tools/compare_vl_parity.py`.
- `NoteModel::extend` (only the classifier called it) with `Direction`, `boundaryReached()`, and the readers of the selection span and the score span
  (`selectionStart/End()`, `scoreStart/End()`), which nothing else called. `NoteModel::build` is unchanged.

### X-9 (1a3ad01a5e): the old boundary reader
- `engravingbridge/phraseboundaryview` with its test: guessed phrase ends. `notemodel/notatedmarks` (piece R) reads the notated marks.
- `ChordIdentity::tiePriority` (no reader, no writer left), and comments that named deleted functions.

### X-10 (0a1bce39ac): remnants the reviews found
- `hasAnyNinth`, `hasAnyThirteenth`, `AnalyzedRegion::temporalExtensions` and `hasAnalyzedChord`, three fields of `ChordTemporalExtensions`,
  `ChordAnalysisTone::distinctMetricPositions`, `KeyModeAnalysisResult::score` and `isMajor()`, and `src/composing/tests/chord_mismatch_report.txt`.

## What stayed on purpose
- `slicing/slicer`, `--validate-slices`, `slicer_tests`, the checks of `test_batch_analyze_B2_2.py` and `_B3.py`, `tools/validate_slices_corpus.py`:
  the new reader of the marks calls the slicer (`notemodel/notatedmarks.cpp:419`, `slicing::changePointSlices`).
- The interim cadence and pivot detectors, `groupKeyAreas`, the chord track's key logic, the chord-symbol, Roman and Nashville writers,
  `chordvoicing`, `harmonicvocabulary`, `voiceleadingprofiles`, `voicelinearview` with `--dump-vl`, `metricweights` (trimmed), the note model,
  `notatedmarks`, the record adapter with its two exposure constants, `jointboundedspan`, the record cache of the status bar, the mode and
  scale tables, the staff rule, `modeNameConfidenceThreshold`, `fallbackModeSuffix`, `minimumDisplayDurationBeats`, `minKeyStabilityBeats`,
  the display settings, the batch tool's `--preset` (a name only), the shared test scores, docs/scoring_model.md, all 12 Tonicization tests' subject
  (the formatter), the two loops of `notationinteraction.cpp` (O's finding).
- `ChordIdentity::isPedalPoint`/`pedalBassPc` (a test pins that the record leaves them unset), `NoteHarmonicContext::temporalExtensions`/`wasRegional` (the goldens hold them).
- `kPedalTailWeight = 0.3` in `regiontonecollector`: still computed into the record's tones; only tests read it (see differences.md 3).

## Deleted tests: where the assertion lives, or why it needs none
801 test names are gone, 17 are new (`tests_gone.txt`). Tests in deleted files tested only deleted code, except:
- `chordanalyzer_tests.cpp`: FlatRoot_* -> chordsymbol_names_tests FlatRootsInTheirOwnFlatKeys; NonStdToken_* -> EndingsOfLessCommonChords; NoteSpelling_* -> GermanNames;
  ChordNameInBassField_Suppressed -> NoChordNameInTheBass; EnharmonicSpelling (13) -> FlatRootsInCMajorStayFlat, SharpRootInASharpKeyStaysSharp,
  UnknownSpellingFollowsTheKeySignature, DSharpInAFlatKeyIsEFlat, BAndEInKeysOfManyFlats, DSharpWithoutSharpsInTheKeyIsEFlat, DSharpInEMajorStaysDSharp;
  FullyDiminishedSeventh_Nashville -> nashville_tests Sevenths_DominantMajorAndFullyDiminished. KeepsFlatBassSpellingInFlatKey -> UnknownSpellingFollowsTheKeySignature (added after the review, X-10). The rest: only the old chord analysis.
- `chordanalyzer_musicxml_tests.cpp` -> chord_endings_tests (two checks). CatalogMusicXmlHasRomanNumeralPerChord checked a data file only.
- `chord_branch_tests.cpp` ChordTonePitchClasses/ClosePositionVoicing -> chordvoicing_tests.
- `progressionrecognizer_tests` EveryCatalogPairIsLicensed -> HarmonicVocabulary.EveryPairOfNeighboringChordsMovesByAnAllowedRootMotion.
- `keymode_branch_tests` IonianTonicPcFromFifths_FullTable -> same assertions, suite Composing_KeySignatures.
- `engravingbridge_branch_tests` BuildPedalWindowIndex (3) -> notated_marks_tests (kinds, order), RecordTonesTests (the two pedal tests); WeightedPcView (6), note_model T9-T14 and
  implode CollectRegionTonesAddsPedalTail: silent and hidden notes, held notes, the lowest pitch and the pedal tail -> record_tones_tests; the rest (later notes at a dense start,
  the beat-weight ratio on notes, a pedal weight of zero, the bass fallback, the soft and the empty pedal, two pedals with one start) tested only the old collection. The onset, bass and context detectors: only old code. EB_MetricWeights_CompoundStressedDirect stays; its
  one assertion on the deleted `beatTypeToWeight` went, two on the kept function came.
- `notationdecodecache_tests` (5) -> notationnoteseam_recordcache_tests: CachedContextEqualsFreshProduce, TwoTicksOfOneScoreProduceOnce, EditBetweenQueriesProducesAgain, DeletedScoreNeverServesItsRecord.
- `notationimplode_tests`: MozartK279 -> NotationHumanAnswers.MozartK279OpensInCMajor; NoteContextMatchesRegionalChord -> NotationNoteSeamRecord.CarriageEqualsRecordCommittedFacts;
  CadenceMarkersOnCorelli -> NotationHumanAnswers.CorelliCadences and CorelliHasNoPlagalCadenceInBar38; CorelliKeepsLaterDominantEntries -> in PopulateChordTrackPreservesCorelliOp01n08dCarryInAndLateDominant
  (saved, B1); KeyExposureBucket, ChopinBI16Opening, BassMovementSubBoundary: only old code (saved, A12 and F).
- Harmony pinning BehaviorSnapshot_RomanNumeral/_Nashville -> FourChordsInCMajorAsRomanNumerals / AsNashvilleNumbers.
- Tests renamed because they named the "record arm": NotationNoteSeamRecord.*, TuningProduceCount*, AppliesTuningFromRecordFacts, ImplodeRecord.*, SectionRecordAdapterAnnotation.*.
- Snapshot sweeps SeamsGapMeasurement, P3PerfBaseline, Stage31bAnswerDelta, Stage31bPerf, PipelineDivergenceCObservation, DualArmClassifiedCapture: compared or timed the old analysis.
- modepriorpresets_tests (7): the deleted preset table. phraseboundaryview_tests (14): the deleted reader.
- voiceleading_tests: classifier (7) and requester (6): the deleted classifier; ChoraleEndToEnd -> VoiceLeadingProfilesB.ChoraleEndToEnd.
- note_model_tests EXT2, EXT3, EXT4, EXT7, EXT8: `extend` only (EXT7's empty model: IDX4). EXT6 -> EXT6_IndexedEqualsLinear_PartOfTheScore (same check, model built directly). EXT1 lost its two lines on the selection span.
- slicer_tests CP5, CP6 -> CP5_LargerSpan_*, CP6_LargerSpan_* (same assertions, second model built instead of extended). CP7: with two direct builds it would compare a thing with itself.
- joint_passage_guard TheNoteModelReadsItsLoadedSpanOnly: same three assertions, with direct builds.
- tools: B1 -> test_batch_analyze_input_and_notes.py; B3's quality map -> the same; B5's key menu -> JointProducerTests.TheKeyMenuAgreesWithTheReading.

`CorelliCadences` (NotationHumanAnswers) was already a skipped known failure before X.

## Known failures (skipped with "xfail"; every assertion that holds still runs)
1. ImplodeChordTrackKeepsSustainedSupportAcrossBeatBoundaries: 4 chords and symbols written, 3 expected, none on beat 4.
2. CorelliOp01n08dOpeningNoteContextMatchesPopulateInCMinor: key confidence 0.543, bound below 0.5 (the old scale).
3. CorelliOp01n08dOpeningBarsStatusContextMatchPopulateWithoutForcedKeySignature: no chord symbol at tick 1440.
4. PopulateChordTrackPreservesCorelliOp01n08dCarryInAndLateDominant: none at 1440 and 3840; Cm/F at 2880 (Cm, G, Cm expected).
5. CorelliOp01n08dOpeningAndSparseLateBeatsDoNotSmearPreviousChord: Cm/G (bar 1), Gm/C (bar 10), Gm/Bb (bar 11) where G, Gm, Gm are expected.
6. PopulateChordTrackHandlesTupletedDvorakOp08n06: in bars 7 and 24 of both chord-track staves a chord and a rest overlap in one voice.
   This is a fault in the notes the present analysis writes. It was there before this run.
7. CorelliOp01n08dUserReportedChordTrackAudit: nothing written at 2:3, 14:3, 18:1, 18:3, 21:1, 24:1, 24:3, 26:3.
8. FreeDriftSplitsTieChainAtExistingBoundaryWhenSplitPreferenceEnabled: the tied chords keep the tie, no slur, tuned alike. The X-2 binary fails the same way
   with fresh settings; it passed before only because the settings file held the switch at false.
