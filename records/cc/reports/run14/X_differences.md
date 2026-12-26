# Where the code differed from the inventory or the brief

1. Order: X-5 before X-4. The third body included old modules. `cadencekeyanchor` and `localmodulationdetector` (inventory C) went in X-4: `jointkeydecision` included them.
2. X-8 is inside X-4: `weightedPcView`/`collectRegionTones` were called by the old modules only and read `ChordAnalyzerPreferences`, which X-4 deletes. There is no X-8.patch.
3. The weight of a note held by the pedal (0.3) was read by the present record's tones from `ChordAnalyzerPreferences` (inventory: the whole struct goes). The value stays as the constant
   `kPedalTailWeight` in `regiontonecollector`; the function `pedalTails` lost its settings parameter. Same value, same output.
4. `metricweights` is listed as staying whole. `buildPedalWindowIndex`, the staff filter type, `beatTypeToWeight`, `timeDecay`, `distinctPitchClasses`, `safeBeatType` and the look-back, decay and region-length constants had no caller left: gone.
5. `analysisutils.h`: `pcInMask`, `diatonicMaskFromFifths`, `collectionMask` are not in the inventory and had no caller left: gone. Likewise fields of `harmonicrhythm.h`, `appendCappedAlternatives`, `ChordIdentity::tiePriority`.
6. The slicer stays: `notatedmarks.cpp:419` (piece R, after the inventory) calls it. `phraseboundaryview` had no caller left and went.
7. With `NoteModel::extend` went `Direction`, `boundaryReached`, and the selection-span and score-span readers: their only callers were the classifier and tests of `extend`.
8. `--dump-vl` stays, but its `textureClass` block was the classifier's output and went. `tools/compare_vl_parity.py` (not marked by P) read it for a printed note only; that print went.
9. `tools/test_batch_analyze_B1.py` went (inventory G.5), beyond the files P listed.
10. `NoteHarmonicContext::temporalExtensions` and `wasRegional` have one possible value now; the goldens hold them, so they stay.
11. `src/notationscene/.../notationcontextmenumodel.cpp` is outside the allowed folders: one include and its comment changed, because the formatter's declarations moved.
12. CLAUDE.md has no block (A) and does not name the switch: unchanged. The blocks are in docs/rules/gate_and_preset_policy.md (closed; for the gate rewrite).
13. Two checkboxes ("Key/mode" in the status bar, "Write key/mode annotations") were enabled only while "infer key and mode" was on. That setting is gone, so they are always enabled.
14. The inventory counts 34 tests files and 606 tests; 801 test names are gone in all, 17 are new (12 of them renamed only).
15. The inventory's "check 4 waits for step 3" (test_batch_analyze_regressions.py) was already out of date at the base.

# For others (outside X's files, or closed)
- `idiom_discovery/run_vl_feature_space.py` writes `textureclassifierreference.h` into src/: a run would create the deleted file again.
- CLAUDE.md:126 names `chordanalyzer.cpp` (deleted; `chordanalyzer.h` stays).
- BUILD_AND_TEST.md:121 (`analyzeChord`), 156 (`notationharmonicrhythmbridge.cpp`), 158 (`chordanalyzer.cpp`), 300-303 and 357 (old gates and presets): only the texts on the switch were in the brief.
- ARCHITECTURE.md:1983-2020 and 4748 name old parts. docs/ was not searched line by line: it is closed.
- Old evidence, stays: tools/param_manifest.json, tools/term_inventory/, tools/fit_ledgers/, tools/calibration_maps/, tools/robust_stop/, tools/refresh_divergence_20260424/, tools/notation_seams/ (its two gen_*.py name the switch),
  tools/corpus_registry.json, tools/stage5_split_registry.json, tools/coverage/run_branch_coverage.ps1:13 (names sectionanalyzer).
- Three audit scripts hold names of deleted scripts as data: tools/audit/gen_inventory.py, gen_pass2_sample_l5.py, l5/gen_grading_fitting_dispositions.py, and specaudit/bundle47_pass2_sweep.py.
- Not marked, stay: tools/diag_iter8_gates_detailed.py, tools/stage5_2_2b_analyze.py (they read old output only).
- No test uses these scores any more; they stay: implode_pedal_tail_support.mscx, bass_movement_boundary.mscx, jazz_smoke_test.mscx.
- jointnotationrecord.h:46 and 110, sectionrecordadapter.cpp:62-80, section_record_adapter_tests.cpp:404: comments on where a value or rule comes from; they name old things on purpose.
