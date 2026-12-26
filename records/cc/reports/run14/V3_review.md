<!-- Reviewer V3 of run 14, report as returned; model output, read at 1a3ad01a5e before the final proof ended -->

V3 review of the run 14 deletion record. I changed nothing in the repository. My scripts are in `C:/Users/vince/AppData/Local/Temp/claude/s/821969348164/scratchpad/V3/`.

**Verdict.** Every deleted file is in the record and readable under the tag, and no deleted C++ test name is missing. The record is not ready to commit. Its claim that every deleted function, type, flag and setting is listed by name is false, and several plain-word descriptions are wrong.

## A. Must fix

**A1. `deleted_names.txt` is not complete, but record.md line 21 says it is ("Every deleted file, function, type, flag and setting key by name").**

I parsed declarations on both sides of the diff. "Gone" means gone with that scope and name from the changed files. Counts are for `src/` without tests:

| Kind | Gone | Not in the list |
|---|---|---|
| Types | 169 | 11 |
| Functions | 615 | 59 |
| Fields, variables, constants | 1083 | 462 |
| Enum values | 88 | 88 (all) |

- My parser makes a few false entries (such as `static_cast`, `bool`, `vector`, `staff2track`, `staff_idx_t`), so treat these as close estimates.
- Many of the 462 are fields whose word lives on elsewhere, such as `rootPc`.
- `batch_analyze.cpp` lacks 18 more variables and fields and 3 enum values.
- Full list: `C:/Users/vince/AppData/Local/Temp/claude/s/821969348164/scratchpad/V3/missing_names.txt`.

The missing names include the main entry points of the old analysis:
- **Regions and key:** `analyzeRegions`, `analyzeSection`, `resolveKeyAndModeRanked`, `greedyExpandSegmentation`, `placedRegionsToTicks`, `collectNoteChangeTicks`, `decideJointKey`
- **Cadences and modulation:** `detectAuthenticCadences`, `aggregateGlobalAnchor`, `detectLocalModulations`, `detectFunctionalCadences`, `detectAndDecideModulations`, `decideTonicizationVsModulation`, `modulationRecompute`, `labelTonicizations`
- **Unused chain:** `recognizeProgressions`, `overrideContributionFor`, `resolveCarriedReadings`, `resolveCarriedReadingsExtending`, `assembleFunctionOutput`, `assembleGrouping`
- **Notes and context:** `findTemporalContext`, `detectOnsetSubBoundaries`, `detectBassMovementSubBoundaries`, `buildTones`. `weightedPcView`, `collectRegionTones`, `buildPedalWindowIndex` and `NoteModel::extend` are missing here too, but the record names them.
- **Types:** `Admitted`, `Constants`, `Counters`, `Cut`, `KeyState`, `Lattice`, `KeyModeSequenceDecoder::State`, `NoteModel::Direction`, `WindowDecodeCache::Entry`, `Progression` (functionprogression.h)
- **Old scoring constants:**
  - chordanalyzer.cpp: `kWComplete`, `kWCompletePresenceThreshold`, `kContradictionPenalty`, `kForeignPenalty`, `kNonBassPenalty`, `kRootToneFactor`, `kSecondToneFactor`, `kOtherToneFactor`, `kExtensionThreshold`, `kSeventhThreshold`, the `kSus4*`, `kDom7FlatFive*` and `kExtensionFactor*` constants, and others
  - postscoringgates.cpp: `kGateIMargin`, `kGateLMargin`, `kHalfDimFirstInversionBonus`
  - harmonicfunctionlayer.h: `kWSeq`, `kWDim`, `kWStepIn`, `kWStepOut`, `kStepBudget`
  - sectionanalyzer.h: `kAnnotateKeyConfidenceThreshold`
- **Fields removed from structures that stay:** in `HarmonicRegion`, `alternatives`, `hasAnalyzedChord`, `tones`, `temporalExtensions`, `keyConfidence`, `fanout`; also `KeyModeAnalysisResult::normalizedConfidence`
- **Enum values:** the names of the correction rules (`GateE`, `GateGD`, `GateGE`, `GateH`, `GateI`, `GateJ`, `GateL`, `FM2`, `BiasCorrection`) and of the texture classes

Causes in `names.py`:
- It wants the return type and the function name on one line.
- Its constant pattern matches only `const`/`constexpr`, not `static double` or `inline double`.
- It never reads enum values.
- It drops any name that is still a word anywhere else.
- Its file column is also partial: `kTemplateIntervals` omits `chordanalyzer.h`.

**Correction:** regenerate per file and scope. Otherwise change line 21 to "Every deleted file, flag and setting key, and most functions and types, by name; anything else is found by reading the file under the tag".

**A2. `deleted_names.txt` lists 155 files; 156 were deleted.** Add `tools/audit/l3/measure_l3_firerate.py` and change "Files (155)" to 156. `names.py` skips `tools/audit/`. The record itself does name this file.

**A3. A large partial deletion is named nowhere.** `tools/cc_layer3_keymode_baseline.py` had about 960 changed lines, nearly all removed:
- the options `--characterize`, `--decompose`, `--decode-dir`, `--corpus-xml-dir`
- about 33 functions and tables, among them `characterize_main`, `decompose_main`, `modal_audit`, `per_beat_grade`, `bucket_misses`, `_classify`, `_decompose_signals`

Add under "Deleted parts of files that stay": "`tools/cc_layer3_keymode_baseline.py`: the parts that sorted the old key decoder's errors by cause".

Also add these smaller ones:
- `tools/run_bach_preset.py` lost `--legacy-analysis`, `--param-override`, `--ignore-declared-mode`, `--joint-key-wiring`, `--fullspine-no-override` and the old `--dump-*` options.
- `tools/run_dlc_baseline.py` lost `--legacy-analysis` and `--param-override`.
- The snapshot test program lost its six opt-in measurement sweeps. `deleted.md` names them; the record does not.

**A4. Wrong descriptions in the record**

| Row | Problem | Replace with |
|---|---|---|
| Old reader of phrase ends | "slurs" is false: neither the header nor the .cpp reads slurs | "guessed phrase ends from gaps, longer notes and leaps in each voice, and from fermatas, breath marks, double and repeat bar lines, changes of key signature or tempo, and rests in all voices" |
| `function/harmonicfunctionlayer` | "bonuses for a chord's function in the key" is wrong: its header says no key enters its context | "the choice of the winning chord: bonuses for how it follows the chord before (same root, resolution, root moving in sequence, bass moving by step), then the comparison of the candidates" |
| `section/sectionanalyzer` | "ran all of the above" is false: it receives the regions ready-made | "the pass after the regions were found: filled gaps, steadied the key for display, grouped the key areas" |
| `section/cadencekeyanchor`, `section/localmodulationdetector` | "the key held fast by cadences", and the intro's "with corrections at cadences", read as if they acted in MuseScore. They ran only in the batch tool's dumps, the unused chain and the off-by-default `jointkeydecision` | "finding V–I cadences and the home key they point to (measured only, never used by MuseScore)" and "finding passages in another key confirmed by a cadence (likewise)". Drop "with corrections at cadences" |
| `function/functionprogression`, `functionresolver` | "scores for successions" is wrong: it is a yes/no rule | "whether one chord may normally follow another, and the choice among readings left open" |
| `function/functionrelationallabel` | incomplete | "labels for augmented sixths, Neapolitan chords, applied chords (V/V) and chords borrowed from the parallel mode" |
| Texture recognizer | "block chords, melody with accompaniment" are not its classes | "told contrapuntal, classical homophonic, pianistic homophonic and mixed textures apart" |
| `param/paramoverride` | incomplete | add "and switching single correction rules off" |
| Preferences | the control is not called "Infer key and mode" | its label was "Analyse for key/mode"; the sliders stood under "Mode detection priors" |

**A5. Wrong script rows**
- `tools/l15_split.py`: it did not split the old key decoder's readings. It split the old phrase-end reader's places into those from written marks and those from the notes, and compared their reliability.
- `tools/run_diag20_targeted.py`: its list holds 21 chorales, not 19. The script's own docstring says 19.
- `tools/stage5_2_2b_surface.py` and `stage5_2_2d_surface.py`: not sweeps. They measured the full effect of already chosen candidate values.

## B. Tests

**Names:** 801 gone and 17 new, matching my own extraction exactly. `tests_gone.txt` holds C++ tests only. The checks inside the deleted Python tests are not listed by name, so record line 22 should say "Every deleted C++ test". The files are named in the scripts table.

**B1. One assertion of code that stays has no home.** `KeepsFlatBassSpellingInFlatKey` expected "Eb/Bb" in three flats with unknown spellings. `deleted.md` counts it among "only the old chord analysis", but it tests the chord-name writer. I found no equal check at the last commit; `NoChordNameInTheBass` would also accept "A#". Either add `name({ 3, -1, Q::Major, {}, 10, -1 }, -3) == "Eb/Bb"` to `chordsymbol_names_tests.cpp`, or record it as lost.

**B2. `deleted.md` line 87 overstates.** `WeightedPcView` (6) and T9–T14 are said to live in `record_tones_tests`.
- These do live there: silent and hidden notes, held notes, the lowest pitch, and the pedal tail.
- These do not:
  - leaving out later notes at a dense start (`EB_..DenseStartTallyAndDedup`, `EB_..PedalPassDenseStartLookAhead`, T10)
  - the 1.0 : 0.85 beat-weight ratio applied to notes
  - the pedal multiplier set to zero
  - the bass fallback (T14)
- Say "the rest tested only the old collection".

The same line sends `BuildPedalWindowIndex` to the new tests. The soft pedal, a zero-length pedal and two pedals with the same start sorted by end are not asserted there.

**B3. Record line 191 is false: "every check of code that stays was moved (commit `72427a4c28`)".** Some moved inside the deletion commits, for example `IonianTonicPcFromFifths_FullTable`, EXT6, CP5 and CP6. Write "before or during the deletion".

**B4. `CorelliCadences`** exists where stated but is a skipped known failure. It is missing from `deleted.md`'s "Known failures" list.

**Sample:** I read about 40 old tests against their named replacement, and the assertion is there in each except as noted above:
- the 6 FlatRoot, 4 NonStdToken and 13 EnharmonicSpelling tests
- the NoteSpelling names, plus the bass-name and Nashville diminished-seventh tests
- the catalogue-pair and Ionian-table tests
- chord tones and voicing (by name and expected value)
- the store tests, K279, and the Roman and Nashville harmony tests

## C. The tag
- All 156 files are readable under `pre-deletion-2026-12-25`. It is an annotated tag at `2c4a93dc01` and is on GitHub.
- Only one deleted file changed after the tag: `notationdecodecache_tests.cpp`, by one line.
- Deleted content that existed only after the tag is trivial: the test helper `TestOnOldAnalysis` in `src/notation/tests/test_helpers.h` and its uses, a few lines in `notation_human_answers_tests.cpp` that set the switch, and comments.
- "The last commit that holds everything" is therefore not exact. Add: "a small test helper written after the tag is in `17c8c41e3a`".

## D. Clarity and small errors
- The scripts table keeps working notes the user cannot read: "L.6, decided: goes", "named in the brief", "(inventory F)", "(inventory F; K)", "M takes over its content: X deletes this file only after M's patch", "K's test of the old flag", "the old full-spine". Replace each with what the script did. `cc_layer3_sweep_grade.py` should read "graded the old key decoder's output against the human analyses".
- `deleted.md` line 44: `section/analyzed_section.h` should be `src/composing/analyzed_section.h`. The record has it right.
- "How to get a deleted part back": add that one restored file will not build alone, because its neighbors and build entries went too.
- `records/cc/reports/run14/X/` is not in git at `1a3ad01a5e`; it must be committed together with the record.
- Nothing is named as deleted that still exists. Files that stay are named correctly as files that stay.

## Verified correct
- The commit range and its totals: 272 files, 1409 insertions, 77908 deletions, 156 deleted, 36 test files.
- The setting keys (25) and command flags. `--chord-`, `--key-` and `--seq-` in the flag list are only prefixes, not flags.
- The removed preference controls are named. The preset row's own section heading aside, I found none missing.

## Not checked
- I built and ran nothing.
- The remaining roughly 760 deleted tests were checked by name only.
- Script rows were checked against docstrings, not full code. Three program rows (`chordpostpasses`, `chorddiagnose`, `regiontoneprimitives`) were checked against the .cpp, since they have no header.
- I did not check the contents of `saved/` and `legacy_pass/`, or the "known failures" results.
