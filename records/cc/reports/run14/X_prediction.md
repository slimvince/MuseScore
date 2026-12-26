# X: prediction, written before any change

## What I will change
The old analysis leaves the tree in up to nine patches (X-1 to X-9), order of the brief: batch tool and scripts; goldens' old layers;
the switch and the old branches of the four bridges; old modules with their tests; the unused third body; settings, preset choice,
checkbox and "X ped."; the texture classifier; the chord track's old note collection; the old boundary reader with the slicer
if no staying code calls it.

## Premises
Verified (read at 17c8c41e3a):
1. All four bridges take the record arm when a configuration exists and `useJointNotationRecord` is true, and return before old code:
   notationcomposingbridge.cpp:862, :1007, :1671; notationimplodebridge.cpp:1419; notationtuningbridge.cpp:825.
2. On the record arm the note context's `enclosingKeyArea`, `temporalExtensions` keep their defaults and `wasRegional` is always true
   (notationcomposingbridge.cpp:597-625), so the "(in area: ...)" text of the status bar has had one writer only, the old analysis (:296).
3. In the chord-track emitter every `recordArm` test is true when a record is given; the exotic modes are skipped (:1267).
4. The batch tool's default output reads the preset for its name only (runJointInference gets `presetName`; read at the call, :7786).
5. The two sides of every deleted branch do not share state the kept side reads, except the window cache's flush, which is beside the
   record cache's drop (:931-946).

Unverified, to be settled while working:
- (a) No staying code calls `phraseboundaryview`, and `slicer` has no caller besides it and the batch tool's `--validate-slices`.
- (b) `NoteModel::extend` has no caller once the region analyzer is gone.
- (c) The declarations kept in chordanalyzer.h, keymodeanalyzer.h, analysistypes.h compile without the removed ones.
- (d) Nothing on the present path reads KeyModeAnalyzerPreferences or ChordAnalyzerPreferences.
- (e) `metricweights` keeps a caller once the old note collection is gone.
- (f) A program without a registered configuration (the batch tool, some tests) reached the OLD analysis through the null test of
  `prefs && prefs->use...`; after X-3 it reaches the present one. In the application a configuration is always registered.

## What I expect
- batch_analyze's default and `--joint-inference` outputs: 0 bytes different on every piece.
- Written chord-track notes, annotations, tuning, status-bar text: 0 differences with a configuration registered and the switch at its default.
- Goldens: 11 files change, only by removed parts ("implode", "keyAreas", "tickLocal", "annotation[].key"); 0 other bytes.
- Deleted: about 170 whole files and 60,000 to 75,000 lines, of which goldens about half of theirs (the inventory's 120 files plus P's 24
  further scripts and tests, plus texture classifier, slicer and boundary reader if item 3 allows).
- Tests: composing suite loses about 600 to 650 tests, notation suite between 5 and 15; no assertion loosened; between 0 and 10 new known failures
  among tests that move to the present analysis.
- If a deleted item turns out to be reached by the present analysis: STOP for that item.
