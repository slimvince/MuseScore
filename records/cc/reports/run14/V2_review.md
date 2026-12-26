<!-- Reviewer V2 of run 14, report as returned; model output, read at 1a3ad01a5e before the final proof ended -->

# V2 review of run 14 at 1a3ad01a5e

**Result: no blocking finding.**
- (1) I found no second production path to a chord, key, note collection or boundary beyond what the instruction keeps.
- (2) I found no leftover fallback to the old analysis.
- (4) I found no whole-score work that step 2 of the plan does not already list.
- (3) Small dead remnants are left, and three statements in `deleted.md` / `differences.md` are wrong or incomplete.

This was static reading only: nothing was built or run, and no repository file was changed. "No behavior change" below means "by reading". Caller searches are `git grep <name> 1a3ad01a5e -- src tools`, excluding `tools/audit`. Paths are under `src/composing/analysis/` unless they start with `src/` or `tools/`, or say otherwise.

## A. Wrong or incomplete descriptions

**A1. `kPedalTailWeight` is not "a value the present analysis reads". Low to medium, a wrong description.**
- The claim is in `deleted.md:75`; `differences.md` item 3 says "read by the present record's tones".
- The chain is `engravingbridge/regiontonecollector.h:107` → `PedalTail::weight` → `ChordAnalysisTone::weight` (written in `section/sectionrecordadapter.cpp:358-368`). It ends there.
- The only production read of a tone's content is `.pitch` (`src/notation/internal/notationimplodebridge.cpp`, about :1071). The other `.tones` uses there (:632-634, :669-670, :1093, :1104) copy the list or test it for empty. Only tests read `weight`.
- So the 0.3 changes nothing that is written or shown.
- Correct wording: "the value is still computed into the record's tones, but only tests read it".

**A2. Unused test scores: `differences.md:29` names 3, but at least 13 more have no reader. Low.**
- In `src/composing/tests/data/`, searching `s1c_` in `src` and in `tools/*.py` gives only two audit scripts that hold names as data. The unread files are:
  - 11 `.mscx`: `s1c_{a_minor_amb, c_major, c_minor, g_dom7, g_minor, modulation_cg, partial_cm, seg_absorb, seg_changes, seg_merge, unison_c}`
  - `s1c_modulation_cg.musicxml`, the source of one of them
- Their readers at the base were four deleted tests: `decode_chord`, `decode_keymode`, `l3_coverage`, `regionanalysis`.
- `chordanalyzer_context.musicxml` was read only by the deleted `chordanalyzer_musicxml_tests.cpp`.
- `src/notation/tests/notationtuning_data/jaccard_pedal_support_same_harmony.mscx` has no reader either, and had none at the base.
- The instruction keeps "the shared test scores", so whether they go is your or the user's call. The list is what is incomplete.

**A3. `src/composing/tests/chord_mismatch_report.txt` is an orphan that is not listed. Low.**
- It was the output of the deleted `chordanalyzer_musicxml_tests.cpp`, its only reference in `src` or `tools` at the base. Nothing writes it now.
- `BUILD_AND_TEST.md:122` still says to read it after each run. `differences.md:23` lists line 121 but not 122. `ARCHITECTURE.md:1384` also says a test run writes it.
- The file can go together with those two lines.

## B. Dead code that can go with no change of behavior (all low)

| # | Where | Proof |
|---|---|---|
| B1 | `chord/chordanalyzer.h:66` `hasAnyNinth`, `:73` `hasAnyThirteenth` | Only the definitions match. Already dead at 17c8c41e3a. |
| B2 | `src/composing/analyzed_section.h:94` `AnalyzedRegion::temporalExtensions` | No writer and no reader. The field the goldens hold is a different one, `NoteHarmonicContext::temporalExtensions` (`notationcomposingbridge.h:63`), which must stay. |
| B3 | `region/harmonicrhythm.h:41-43` `consecutiveBassStepwiseCount`, `recentRootPcs`, `regionMetricWeight` | In `src`, only the declarations match. The snapshot writer does not read them. The `tools` hits are JSON keys of old corpus files. |
| B4 | `src/composing/analyzed_section.h:64` `hasAnalyzedChord` | Written only at `sectionrecordadapter.cpp:284`, always true. The one reader is a test (`section_record_adapter_tests.cpp:160`), which must go with it. |
| B5 | `types/analysistypes.h:63` `ChordAnalysisTone::distinctMetricPositions` | Written at `sectionrecordadapter.cpp:364`, read by nothing, not even a test. |
| B6 | `types/analysistypes.h:48-70`: `tpc`, `weight`, `isBass`, `durationInRegion`, `simultaneousVoiceCount`, `onsetAtRegionStart` | These were inputs of the old chord analyzer. Now only tests read them (`record_tones_tests`, `section_record_adapter_tests`). With them, `WeighedNote::attackWeight` and the metric-weight call at `joint/jointfactadapter.cpp:398` feed nothing visible. Step 2 item 3 of the plan already covers `metricweights` and the collector, so I suggest adding these fields there rather than removing them now. |
| B7 | `key/keymodeanalyzer.h:~95` `KeyModeAnalysisResult::score`, `:99` `isMajor()` | `.isMajor()` has no call in `src/composing` or `src/notation`. `.score` on a key result (`keyModeResult`, `kmr`, `km`, `keyMode`) has no hit in `src`. |
| B8 | `KeyArea::confidence` (`analyzed_section.h`; written in `section/keyareagrouping.cpp`) | No reader in `src` or `tools`. `groupKeyAreas` itself stays by instruction. |
| B9 | `sectionrecordadapter.cpp:377`, parameter `excludeStaves` of `analyzeSectionFromRecord` | The name is commented out and the header (:96, :108) says it is not read. All three bridges and the tests still pass it. It looks like a leftover of run 13's W2 (156dba4134), not of piece X. |
| B10 | `tools/run_bach_preset.py:211`, `:648`: the `ARM_LEGACY` half of the `requested_arm` tests | `requested_arm` is only ever `None` or `ARM_JOINT` (:618-620). The constant must stay, because old files can still report the legacy arm. |

## C. Redundant code or stale text (very low)

- **C1.** `HarmonicRegion` (`region/harmonicrhythm.h:53`), the old region type, has one user: `notationtuningbridge.cpp:819-822`, which copies four `AnalyzedRegion` fields into it. The loop could read `section.regions` directly. It belongs in step 2, since tuning is not to change here.
- **C2.** The borrowed-key search (`notationimplodebridge.cpp:1230-1250`) loops over 21 modes, skips all but 0 and 5, then tests `mi == 0 || mi == 5` again, which is always true there. The chord-track key logic stays until step 9, so this is only a note for then.
- **C3.** `internal::diatonicDegreeForRootPc` (`notationcomposingbridgehelpers.h:46`, `.cpp:56`) only passes through to `region::diatonicDegreeForRootPc` and has one caller (`notationimplodebridge.cpp:1023`).
- **C4.** `ChordIdentity::naturalFifthPresent` (`chord/chordanalyzer.h:98`) and `ChordFunction::nextRootPc` (`:127`) have no production writer left.
  - Only tests set them, so the formatter branches at `chordsymbolformatter.cpp:894` and `:910-914` are reached from tests only.
  - The formatter and the Tonicization tests stay by instruction, so nothing should go. The comment "Populated by the harmonic rhythm bridge" names deleted code.
- **C5.** Stale comments:
  - `notationimplodebridge.cpp:25` says `populateChordTrack` is declared in `harmonicrhythm.h`; it is in `notationimplodebridge.h`.
  - `src/composing/analysis/CMakeLists.txt` calls `jointfactadapter` and `jointnotationproducer` "DORMANT", though they are the live path.
  - `tools/batch_analyze.cpp` still says "VL-A/B/C" about `--dump-vl`, but C was the deleted classifier.
  - `eb_compound.musicxml:9`, `eb_dense.musicxml:4`, `eb_pedal.musicxml:5` and `nm_dense_start.musicxml:5` describe the deleted `weightedPcView` / `buildPedalWindowIndex`.
- **C6.** `tools/diag_iter47_gate_m.py`, `diag_iter47_gate_q.py` and `iter45_cluster_a_diagnostic.py` ask for temporal fields that the batch output no longer writes. They are one-off scripts of old iterations, like the two at `differences.md:28`, but not listed there.

## What I checked for (1), (2) and (4)

- **Record path:** the annotation, chord-track and tuning bridges take the joint record. When it fails, the chord track writes nothing; the tuning bridge's null-record fallback is gone.
- **Old names in `src` code:** no hit for `inferKeyMode`, `modePrior`, `onsetBoundaryThreshold`, `resolveKeyAndMode`, `decodeKeyMode`, `keyresolver`, `regionanalyzer`, `phraseboundary`, `textureclassifier` or `paramoverride`. `useJointNotationRecord` remains only in `tools/notation_seams/`, which `differences.md` lists.
- **Second readings that remain** are all kept by instruction: the cadence and pivot detectors, the chord track's own pivot and key logic, `groupKeyAreas`, and the staff-rule copies in step 2 item 3.
- **Whole-score requests** in touched code (annotation, chord track, tuning, the note record cache) are all in step 2.

## Coverage

- **Read whole or nearly whole:** the touched composing headers and small `.cpp` files, the record adapter, the notation bridges and helpers, the preferences page and model header, and the CMake lists of composing, its tests, the notation tests, the snapshot tests and tools.
- **Read in part:** `batch_analyze.cpp` (help, main, joint writer), `run_bach_preset.py`, and the QML sections.
- **Scripted:** a use count of every identifier in the touched production files; a search for the names of deleted files; a reader search for test fixtures.
- **Not covered:**
  - The bodies of most test files. I looked at declarations and at the greps above.
  - Most unmarked scripts in `tools/`. I checked only that none names a deleted script or passes a deleted flag; `tools/audit` was excluded.
  - `docs/` and `records/`, except where a grep hit them.
  - `note_model.cpp` and `composingconfiguration.cpp`, which I read only in part or by identifier scan.
