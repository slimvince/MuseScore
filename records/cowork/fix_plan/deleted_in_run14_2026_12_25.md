# What run 14 of the fix plan deleted, and how to get it back (2026-12-25; carried out 2026-12-26)

The old harmonic analysis is gone: the one MuseScore used before the joint estimator, with its switch, its settings and
everything that only served it. This is the record the user asked for (ruling of 2026-12-25, 12:54): what each deleted
part did, its files, and the name under which all of it is kept.

## How to get a deleted part back

The last commit that holds everything is **`2c4a93dc01387244cd1428beabdffd259711153a`**, under the permanent name
(annotated git tag) **`pre-deletion-2026-12-25`**, pushed to GitHub. To read one file as it was:

```
git show pre-deletion-2026-12-25:src/composing/analysis/chord/chordanalyzer.cpp
```

To bring one back into the working tree: `git checkout pre-deletion-2026-12-25 -- <path>`. One file alone will not build: its
neighbors and its line in the build files went too. Written after the name was given, and so kept only in commit
`17c8c41e3a`: a small test helper (`TestOnOldAnalysis` in `src/notation/tests/test_helpers.h`).

- The old analysis's musical ideas and values, saved with their quotes, and the places where it was right and the present
  analysis was not: `records/cc/reports/run14/saved/`.
- Its last run over the chorales: `records/cc/reports/run14/legacy_pass/`.
- Every deleted file, flag and setting key, and the functions, types, constants and fields, by name: `records/cc/reports/run14/X_deleted_names.txt`.
- Every deleted C++ test by name: `records/cc/reports/run14/X_tests_gone.txt`; where its assertion lives now, or why it needs
  none: `records/cc/reports/run14/X_deleted.md`.

The deletion is eight commits, `12a6e07e96` to `1a3ad01a5e`: 272 files changed, 1409 insertions(+), 77908 deletions(-), of them 156 files deleted whole. A ninth, `0a1bce39ac`, removes a few remnants.

## The program

Paths without a folder in front are under `src/composing/analysis/`.

### The old chord analysis (X-4)

It scored every root and chord type for a region against fixed chord templates, added bonuses for the bass, the previous root and the key, and then corrected the winner with a row of hand-made rules.

| What it did | Files |
|---|---|
| chord templates, scores and bonuses; `analyzeChord` | `chord/chordanalyzer.cpp` |
| the correction rules applied after scoring (the lettered gates) | `chord/postscoringgates.cpp` |
| later passes over the chosen chord, among them the one for a held bass note under changing chords | `chord/chordpostpasses.cpp` |
| the printed diagnosis of one decision | `chord/chorddiagnose.cpp` |
| counters of how often the key's collection decided (off by default) | `chord/keycollectionprobe.cpp`<br>`chord/keycollectionprobe.h` |
| the choice of the winning chord: bonuses for how it follows the chord before (same root, resolution, root moving in sequence, bass moving by step), then the comparison of the candidates | `function/harmonicfunctionlayer.cpp`<br>`function/harmonicfunctionlayer.h` |
| following one chord to the next from left to right, one candidate kept at each step | `decode/chordpathdecoder.h` |
| changing the old constants from a file, for fitting them without building the program again, and switching single correction rules off | `param/paramoverride.cpp`<br>`param/paramoverride.h` |

### The old regions and the old key (X-4)

They cut the score into regions where the notes changed enough, and gave each a key from a window of notes around it.

| What it did | Files |
|---|---|
| finding the regions | `region/regionanalyzer.cpp`<br>`region/regionanalyzer.h` |
| the segmenter and the readers of the notes it used | `harmony/harmonicsegmenter.cpp`<br>`harmony/harmonicsegmenter.h`<br>`engravingbridge/regiontoneprimitives.cpp` |
| the key of a region from its window, with its fallbacks | `key/keyresolver.cpp`<br>`key/keyresolver.h` |
| the old key path over the whole piece | `key/keymodesequence.cpp`<br>`key/keymodesequence.h` |
| the pass after the regions were found: it filled gaps, steadied the key for display and grouped the areas of one key | `section/sectionanalyzer.cpp`<br>`section/sectionanalyzer.h` |
| finding V–I cadences and the home key they point to (measured only, never used by MuseScore) | `section/cadencekeyanchor.cpp`<br>`section/cadencekeyanchor.h` |
| finding passages in another key that a cadence confirms (measured only, never used by MuseScore) | `section/localmodulationdetector.cpp`<br>`section/localmodulationdetector.h` |
| an old trial of deciding key and chord together (not the present joint estimator) | `section/jointkeydecision.cpp`<br>`section/jointkeydecision.h` |

### The chain that nothing called (X-5)

A second design, layer upon layer, that was built and tested but never wired into MuseScore.

| What it did | Files |
|---|---|
| a chord for each slice of time | `chord/chordslicedecoder.cpp`<br>`chord/chordslicedecoder.h` |
| overriding a chord by what follows | `function/forwardoverride.cpp`<br>`function/forwardoverride.h` |
| a third cadence finder | `function/functioncadence.cpp`<br>`function/functioncadence.h` |
| changes of key and brief tonicizations | `function/functionmodulation.cpp`<br>`function/functionmodulation.h`<br>`function/tonicizationlabeler.cpp`<br>`function/tonicizationlabeler.h` |
| whether one chord may normally follow another, and the choice among readings left open | `function/functionprogression.cpp`<br>`function/functionprogression.h`<br>`function/functionresolver.cpp`<br>`function/functionresolver.h` |
| Roman numerals, with labels for augmented sixths, Neapolitan chords, applied chords (V/V) and chords borrowed from the parallel mode | `function/functionromannumeral.cpp`<br>`function/functionromannumeral.h`<br>`function/functionrelationallabel.cpp`<br>`function/functionrelationallabel.h` |
| the assembled output | `function/functionoutput.cpp`<br>`function/functionoutput.h` |
| phrases and groups | `grouping/groupinglayer.cpp`<br>`grouping/groupinglayer.h` |
| recognizing named progressions (the catalogue of progressions, `harmonicvocabulary`, stays) | `progression/progressionrecognizer.cpp`<br>`progression/progressionrecognizer.h` |
| a view of the notes' spelling | `engravingbridge/spellingview.cpp`<br>`engravingbridge/spellingview.h` |

### The preset table (X-6)

Five named presets (Standard, Jazz, Modal, Baroque, Contemporary) and the program's default, each with 21 weights, one per mode.

| What it did | Files |
|---|---|
| the table | `key/modepriorpresets.cpp`<br>`key/modepriorpresets.h` |

### The texture recognizer (X-7)

It told contrapuntal, classical homophonic, pianistic homophonic and mixed textures apart. Nothing in the program used its answer. The trial whether texture helps the inference is in the plan for step 5.

| What it did | Files |
|---|---|
| the classifier and its reference values | `voiceleading/textureclassifier.cpp`<br>`voiceleading/textureclassifier.h`<br>`voiceleading/textureclassifierreference.h` |

### The old reader of phrase ends (X-9)

It guessed phrase ends from gaps, longer notes and leaps in each voice, and from fermatas, breath marks, double and repeat bar
lines, changes of key signature or tempo, and rests in all voices. The reader of the notated marks, `notemodel/notatedmarks`, replaces it.

| What it did | Files |
|---|---|
| the reader | `engravingbridge/phraseboundaryview.cpp`<br>`engravingbridge/phraseboundaryview.h` |

### Deleted parts of files that stay

- **The switch (X-3).** The setting `composing/useJointNotationRecord`, and behind it the old branch of the status bar and
  the written labels (`src/notation/internal/notationcomposingbridge.cpp`, `notationcomposingbridgehelpers.*`), of the chord
  track (`notationimplodebridge.*`) and of tuning (`notationtuningbridge.cpp`). With it went the whole file
  `src/notation/internal/notationharmonicrhythmbridge.cpp`, MuseScore's entry to the old analysis; the analysis of growing windows around a clicked
  note with its store; and the older reading of one moment alone.
- **The chord track's old way of collecting notes (inside X-4).** `weightedPcView`, `collectRegionTones` and `soundingAt` in
  `engravingbridge/regiontonecollector.*`; `buildPedalWindowIndex` and other uncalled helpers in `scoreharvest/metricweights.*`.
- **Settings and structures of the old chord and key analysis (X-4, X-6).** In `chord/chordanalyzer.h`,
  `types/analysistypes.h`, `types/analysisutils.h`, `key/keymodeanalyzer.*`, `region/sparsechordrefinement.*`,
  `region/harmonicrhythm.h`, `src/composing/analyzed_section.h`.
- **Preferences (X-6).** The five preset buttons, the 21 mode sliders and the checkbox for inferring key and mode
  (its label was "Analyse for key/mode"; the sliders stood under "Mode detection priors"), with the stored
  keys `composing/inferKeyMode`, `composing/useRegionalAccumulation`, `composing/onsetBoundaryThreshold` and the 21
  `composing/modePrior*`. A stored value is ignored; who had chosen a preset gets the default.
- **The "X ped." label (X-6)** in `notationcomposingbridge.cpp`: it could never appear.
- **`NoteModel::extend` (X-7)** and the readers of the selection's and the score's span in `notemodel/note_model.*`: only the
  texture recognizer called them.
- **The batch tool's old modes (X-1)** in `tools/batch_analyze.cpp`: `--legacy-analysis`, the dumps and diagnoses of the old
  analysis, the old decoders, and the flags that changed its constants. `--dump-vl` lost its texture block (X-7).
- **The old analysis's layers of the 11 snapshot files (X-2):** `implode`, `keyAreas`, `tickLocal` and the `key` of each label.
- **Scripts that stay but lost a part (X-1):** `tools/cc_layer3_keymode_baseline.py` (the parts that sorted the old key decoder's
  errors by cause: `--characterize`, `--decompose`, `--decode-dir`, `--corpus-xml-dir`), `tools/run_bach_preset.py` and
  `tools/run_dlc_baseline.py` (`--legacy-analysis` and the options that only the old analysis had).
- **The snapshot test program** lost six measurements, run only on request, that compared or timed the old analysis (X-3).
- **Left over and found by the review (X-10):** a few fields and helpers that nothing read, and
  `src/composing/tests/chord_mismatch_report.txt`, the output of a deleted test.

## The scripts

Each fitted, measured or compared the old analysis, or tested a script that did.

| Script | What it did, and why it went |
|---|---|
| `tools/analyze_diag20.py` | read the output of `run_diag20_targeted.py` |
| `tools/audit/l3/measure_l3_firerate.py` | counted how often the old key decoder's rules acted |
| `tools/c1_gen_devbed.py` | made the unused chain's output for the development scores |
| `tools/c1_gen_substrate.py` | made the old analysis's output for measuring its confidences |
| `tools/c1_reliability.py` | measured how far the old analysis's confidences could be trusted |
| `tools/calibration_fit.py` | fitted maps from the old confidences to how often they were right |
| `tools/cc_e0_fullspine_measure.py` | graded the unused chain against the human analyses and the old analysis |
| `tools/cc_eg2_probe.py` | compared the unused chain with the old analysis |
| `tools/cc_layer3_sweep_grade.py` | graded the old key decoder's output against the human analyses |
| `tools/cc_layer4_chord_baseline.py` | graded the old chord-per-slice decoder against the human analyses |
| `tools/cc_oi168_probe_report.py` | reported on the old key-collection counters |
| `tools/cc_oi170_measure_artifact.sh` | remade the figures of the old key-collection measurement |
| `tools/cc_stepM_l5_measure.py` | graded the unused chain's Roman numerals against the human analyses |
| `tools/check_parity.py` | compared the batch tool's version of the old analysis with MuseScore's |
| `tools/classify_key_disagreement.py` | sorted the old analysis's key errors by cause |
| `tools/compare_l6_oracle.py` | graded the unused chain's phrases and cadences against the human analyses |
| `tools/compare_progressions_oracle.py` | graded the unused recognizer of progressions against the human analyses |
| `tools/conformal_check.py` | compared two ways to choose when the old analysis should abstain |
| `tools/decode_chord_corpus.py` | ran the old chord-per-slice decoder over the chorales |
| `tools/decode_keymode_corpus.py` | ran the old key decoder over the chorales |
| `tools/diag_iter8_bir_false.py` | looked for the old correction rules that could mend its inversion errors |
| `tools/l15_split.py` | split the old phrase-end reader's places into those from written marks and those from the notes, and compared how reliable they were |
| `tools/measure_fanout.py` | counted how many old chord candidates came close to the winner |
| `tools/measure_joint_probe.py` | measured whether re-deciding the chord under another key would have helped the old analysis |
| `tools/notation_seams/classify_dualarm.py` | sorted the differences between the old and the present analysis's labels |
| `tools/notation_seams/reconcile_switch_goldens.py` | compared the snapshot files before and after the switch to the present analysis, once |
| `tools/refresh_divergence_20260424/corpus_sweep.py` | compared two versions of the old analysis over all scores |
| `tools/run_diag20_targeted.py` | ran the old analysis's one-bar diagnosis on 21 chorales |
| `tools/stage5_15_13_population.py` | counted the cases where the unused chain had two allowed readings |
| `tools/stage5_2_2b_dlc_probe.py` | measured old correction rules on other composers' scores |
| `tools/stage5_2_2b_evidence.py` | gathered evidence on the old correction rules |
| `tools/stage5_2_2b_jointfit.py` | fitted several old constants together |
| `tools/stage5_2_2b_snapshot_preview.py` | showed which snapshot files new old-analysis constants would change |
| `tools/stage5_2_2b_surface.py` | measured the full effect of chosen values of the old constants |
| `tools/stage5_2_2c_byteproof.py` | proved that removing old constants changed no output |
| `tools/stage5_2_2c_sweep.py` | tried a row of values of one old constant |
| `tools/stage5_2_2d_surface.py` | measured the full effect of chosen values of the old constants |
| `tools/stage5_2_2d_sweep.py` | tried a row of values of one old constant |
| `tools/stage5_2_2e_liveness.py` | counted how often four old correction rules still acted |
| `tools/stage5_fit_driver.py` | fitted the constants of the old chord scores |
| `tools/survey_1pc_dominant_slices.py` | surveyed one-note slices on the dominant, for an old correction rule |
| `tools/term_inventory/gen_term_inventory.py` | listed the terms of the old chord score; its lists stay |
| `tools/test_batch_analyze_B1.py` | tests of the old analysis's output; its checks of code that stays moved to `tools/test_batch_analyze_input_and_notes.py` |
| `tools/test_batch_analyze_B5.py` | tests of the old analysis's output; its two checks of code that stays live in `joint_producer_tests.cpp` and `tools/test_batch_analyze_B2_2.py` |
| `tools/tests/test_c1_phrase_end_targets.py` | tests c1_reliability.py |
| `tools/tests/test_calibration_family_reads.py` | tests calibration_fit.py and its family |
| `tools/tests/test_check_parity_launcher.py` | tests of `check_parity.py`; its checks of code that stays live in `tools/tests/test_run_bach_preset_launcher.py` |
| `tools/tests/test_compare_progressions_oracle_matcher.py` | tests compare_progressions_oracle.py; its matching cases are now in tests/test_key_change_matcher.py, on the matcher itself |
| `tools/tests/test_legacy_callers_give_the_flag.py` | tested that scripts asked for the old analysis by its flag; its checks of code that stays live in `tools/tests/test_run_dlc_baseline.py` |
| `tools/tests/test_measure_fanout_cap.py` | tests measure_fanout.py |
| `tools/tests/test_measure_joint_probe_pedal.py` | tests measure_joint_probe.py |
| `tools/tests/test_measure_joint_probe_summary.py` | tests measure_joint_probe.py |
| `tools/tests/test_reliability_direction.py` | tests c1_reliability.py |
| `tools/tests/test_stage5_fit_driver_guards.py` | tests stage5_fit_driver.py |
| `tools/tests/test_theta_fit_admissibility.py` | tests theta_fit.py |
| `tools/tests/test_theta_fit_reads.py` | tests theta_fit.py |
| `tools/tests/test_theta_fit_squash_note.py` | tests theta_fit.py |
| `tools/theta_fit.py` | fitted the thresholds of the unused chain's overrides |

## The tests

36 test files went with the code they tested. Every check of code that stays was moved, before the deletion (commit `72427a4c28`) or within it.

`analyzechord_robustness_tests.cpp`, `cadencekeyanchor_tests.cpp`, `chord_branch_tests.cpp`, `chordanalyzer_musicxml_tests.cpp`, `comparison_utils.h`, `comparison_utils_tests.cpp`, `decode_chord_tests.cpp`, `decode_keymode_tests.cpp`, `decode_tests.cpp`, `diagnose_tests.cpp`, `forwardoverride_tests.cpp`, `functioncadence_tests.cpp`, `functionlayer_tests.cpp`, `functionmodulation_tests.cpp`, `functionoutput_tests.cpp`, `functionprogression_tests.cpp`, `functionrelationallabel_tests.cpp`, `functionresolver_tests.cpp`, `functionromannumeral_tests.cpp`, `gater_tests.cpp`, `grouping_tests.cpp`, `jointkeydecision_tests.cpp`, `keymodeanalyzer_tests.cpp`, `l3_coverage_tests.cpp`, `localmodulationdetector_tests.cpp`, `modepriorpresets_tests.cpp`, `paramoverride_tests.cpp`, `phraseboundaryview_tests.cpp`, `postscoringgates_tests.cpp`, `progressionrecognizer_tests.cpp`, `reachback_tests.cpp`, `regionanalysis_tests.cpp`, `spellingview_tests.cpp`, `synthetic_tests.cpp`, `tonicizationlabeler_tests.cpp` (all in `src/composing/tests/`); `src/notation/tests/notationdecodecache_tests.cpp`.

## What stayed on purpose

The slicer with `--validate-slices` (the reader of the notated marks calls it); the interim finders of cadences and pivots and
`groupKeyAreas` (until step 9); the code that follows each voice (until step 4); the catalogue of progressions; the writers of
chord symbols, Roman numerals and Nashville numbers; the mode and scale tables; the store of the status bar's reading (until
step 2); `kPedalTailWeight = 0.3`, a value of the old settings that is still computed
into the record of the present analysis, though only tests read it. The full list, with every
difference from the inventory: `records/cc/reports/run14/X_differences.md`.
