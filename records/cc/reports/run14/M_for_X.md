# For piece X: what M's patches now cover, by original test

M removed nothing. Each original below can go; its assertion lives at the new home. All line numbers are at 2c4a93dc01.

## src/composing/tests/chordanalyzer_tests.cpp (new home: chordsymbol_names_tests.cpp, suite Composing_ChordSymbolNamesTests)

The originals also asserted the root the old analyzer found; that part tests the old analyzer and is not moved.

| original | new test |
|---|---|
| FlatRoot_AbMajorTriad .. FlatRoot_AbMaj7 (6 tests, 1358-1430) | FlatRootsInTheirOwnFlatKeys |
| FullyDiminishedSeventh_NashvilleHasExactlyOneDegreeSymbol (1432) | was already covered: nashville_tests.cpp, Sevenths_DominantMajorAndFullyDiminished |
| NonStdToken_* (4 tests, 1461-1496) | EndingsOfLessCommonChords |
| NoteSpelling_* (8 tests, 1686-1772) | GermanNames |
| ChordNameInBassField_Suppressed (1774) | NoChordNameInTheBass |
| Composing_EnharmonicSpellingTests: BbRoot, EbRoot, AbRoot, BbSus4 (2281-2329) | FlatRootsInCMajorStayFlat |
| .. GsharpRootInSharpKeyStaysGsharp (2349) | SharpRootInASharpKeyStaysSharp |
| .. NoTpcFallsBackToKeySignatureFlat (2366) | UnknownSpellingFollowsTheKeySignature |
| .. SharpTpcInFlatKeyUsesKeySignature (2385) | DSharpInAFlatKeyIsEFlat |
| .. BNaturalIn5FlatKey, ENaturalIn6FlatKey, BNaturalIn3FlatKey (2418-2455) | BAndEInKeysOfManyFlats |
| .. DSharpBassInNeutralKey, DSharpRootInNeutralKey (2487, 2508) | DSharpWithoutSharpsInTheKeyIsEFlat |
| .. DSharpSurvivesInEMajorKey (2525) | DSharpInEMajorStaysDSharp |

## src/composing/tests/chordanalyzer_musicxml_tests.cpp (new home: chord_endings_tests.cpp, suite Composing_ChordEndingsTests)

| original | new test |
|---|---|
| CatalogMusicXmlCoversMuseScoreChordSuffixes (1125) | CatalogueCoversMuseScoresEndings |
| DetectsExpectedAbstractHarmonyFromCatalog (601): only its check of the written name | TheWriterWritesTheCataloguesNames (exceptions narrowed from six to two; C5 added) |
| CatalogMusicXmlHasRomanNumeralPerChord (1213) | not moved: it checks only that the data file has a numeral per chord, which no staying code reads |

STAY: data/chordanalyzer_catalog_jazz.musicxml, data/chordanalyzer_catalog_standard.musicxml, data/chord_catalog_identities.tsv.

## src/composing/tests/chord_branch_tests.cpp (new home: chordvoicing_tests.cpp)

| original | covered by |
|---|---|
| ChordTonePitchClasses_TriadShapesPerQuality | existing ToneSet_MajorTriad .. ToneSet_Unknown_RootOnly (one per quality) |
| .._FlatFifthFlagInertOnDiminished, .._SharpFifthFlagInertOnAugmented | new ToneSet_AlteredFifthFlagOnAQualityThatHasItAlready_AddsNothing |
| .._HalfDimWithMajorSeventhSkipsStructuralM7 | new ToneSet_HalfDiminishedWithMajorSeventh_HasNoMinorSeventh |
| .._AddedSixthSkippedWithMajorSeventh, .._AddedSixthSkippedWithDiminishedSeventh | new ToneSet_AddedSixthBesideASeventh_IsNotAdded |
| ClosePositionVoicing_UnknownEmpty_TriadVoiced | existing Voicing_UnknownQuality_IsEmptyWithBassMinusOne, Voicing_CMajor_.., Voicing_OctaveWrap_.. |

## src/composing/tests/progressionrecognizer_tests.cpp

ProgressionRecognizerD5Consistency.EveryCatalogPairIsLicensed (405) -> harmonicvocabulary_tests.cpp,
HarmonicVocabulary.EveryPairOfNeighboringChordsMovesByAnAllowedRootMotion. The rule list is written out in the test.

harmonicvocabulary.h names functionprogression and progressionrecognizer_tests.cpp in its header comment (PAIRWISE MOTION,
and the D5 DEPENDENCY MAP). When functionprogression goes, that comment must change (M may not edit the header). Proposed
for the last sentence of the third point: "The ONLY coupling is the consistency test, and it runs ONE WAY:
tests/harmonicvocabulary_tests.cpp asserts that every pair of neighboring chords of every catalog entry moves by an
allowed root motion; the list of allowed motions is in that test." The points that say "change functionprogression" then
name the list in that test.

## tools

| original | new home |
|---|---|
| test_batch_analyze_B1.py check_harpsichord_is_analyzed, check_chord_track_is_excluded | test_batch_analyze_input_and_notes.py |
| test_batch_analyze_B3.py check_quality_map | same file. B3's unknown-argument check and --validate-slices part are not of the old analysis and are NOT covered elsewhere: keep them |
| test_batch_analyze_B5.py check_joint_key_menu | src/composing/tests/joint_producer_tests.cpp, JointProducerTests.TheKeyMenuAgreesWithTheReading |
| BWV 227.7 bar 9 (removed from test_batch_analyze_regressions.py in run 12) | test_batch_analyze_input_and_notes.py |

jointrender.cpp:36 names tools/test_batch_analyze_B3.py as the check of its quality map: point it at
tools/test_batch_analyze_input_and_notes.py when B3's copy goes.

## src/notation/tests (new home: notation_human_answers_tests.cpp, suite NotationHumanAnswers)

| original (all skipped today) | new test |
|---|---|
| notationimplode_tests.cpp:765 MozartK279OpeningPrefersCMajorOverFLydian | MozartK279OpensInCMajor |
| notationimplode_tests.cpp:1742 PopulateChordTrackEmitsCadenceMarkersOnCorelli | CorelliCadences (known failure), CorelliHasNoPlagalCadenceInBar38 |
| notationinteraction_harmony_pinning_tests.cpp:209 BehaviorSnapshot_RomanNumeral | FourChordsInCMajorAsRomanNumerals |
| notationinteraction_harmony_pinning_tests.cpp:263 BehaviorSnapshot_Nashville | FourChordsInCMajorAsNashvilleNumbers |

When the switch useJointNotationRecord goes, take out of HumanAnswersConfig: the two setUseJointNotationRecord lines, the
line that reads it, and m_record. If clearHarmonicDecodeCacheForTesting is renamed, it is called twice there.
