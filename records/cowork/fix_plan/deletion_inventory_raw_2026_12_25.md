# Step 1 of 12: what would be deleted. Raw inventory for approval (2026-12-25)

Read only, at `origin/master` = `c737f8e795` (2026-12-25 10:55). Nothing was changed.
**[read]** means read in the code with `git show` / `git grep`. **[inferred]** means concluded from what was read, not built or run.
Line counts are whole-file `wc -l`. Where only part of a file goes, the count is an **estimate** from function boundaries, marked "≈".

How the callers were checked: for each module, every `#include` of its header and every use of its public functions
across `src/` and `tools/batch_analyze.cpp` (the audit inventories under `tools/audit/` and the `records/` folder only
mention names; they are history, not callers, and are left out). "Callers outside" means outside everything this
inventory deletes.

## 0. What matters most (read this first)

1. **Nothing a user sees changes from the deletion itself**, with the switch at its default. The four bridges already take
   the new analysis and return before any old code runs [read: `notationcomposingbridge.cpp:858`, `:1635`,
   `notationimplodebridge.cpp:1417`, `notationtuningbridge.cpp:825`]. Two things can change and go to you first:
   the chord track's notes when step 1.3 replaces where they come from (section B.6), and every snapshot golden file (G.3).
2. **Corrections to the earlier lists, from the code:**
   - `analyzeForChordSymbols` and `analyzeForChordFunction` are **not** old-path-only (L3.md 2b says they are). The status bar
     (`notationcomposingbridge.cpp:964-967`) and the right-click menu (`notationcontextmenumodel.cpp:59-61`) read them on the
     new path. They stay [read].
   - `inferKeyMode` is read by **nothing in the analysis**, old or new: only by the preferences page, where it greys out other
     controls [read: `ComposingAnalysisSection.qml:130-140, 349, 377...`; `ComposingChordStaffSection.qml:135`;
     `ComposingStatusBarSection.qml:93`]. It is a visible checkbox, so it goes to "asked separately" (J), not here.
   - `sparsechordrefinement` cannot go whole: `diatonicDegreeForRootPc` in it is used by the pivot detectors that stay
     (`sectioncadencedetection.cpp:242,251`; chord track `notationimplodebridge.cpp:1035`) [read]. Only the rest goes.
   - `chordanalyzer` and `keymodeanalyzer` cannot go whole: their headers carry the result types and the key helpers the new
     path uses (`ChordAnalysisResult`, `KeySigMode`, `keyModeScaleIntervals`, `keyModeTonicName`, the chord-symbol
     formatter declarations). Their analysers go; the types stay [read].
   - `chordvoicing` stays: the chord track uses `closePositionVoicing` and `chordTonePitchClasses`
     (`notationimplodebridge.cpp:1109, 1244`) [read].
   - Not on the earlier lists but deleted by the same logic: `regiontoneprimitives.cpp` (all its functions are old-path
     only), `decode/chordpathdecoder.h`, `notationharmonicrhythmbridge.cpp`, `comparison_utils` (test helper used only by
     a deleted test), most of `types/analysistypes.h`, the old functions in `notationcomposingbridgehelpers`.
   - Of the "six batch-tool tests that run the old analysis": two do not. `test_batch_analyze_reference_writers.py` runs
     the joint parity modes and `test_batch_analyze_span_product.py` runs `--span-study`; neither needs `--joint-inference`
     to be on the new analysis [read: their flags].
   - Many measuring scripts (`tools/run_*_validation.py`, `tools/run_validation.py`) call the batch tool **without**
     `--joint-inference`, so today they measure the **old** analysis. They are not deleted; the default flip silently
     changes what they measure (E.3).
3. **Totals** (section K): about **120 whole files and ≈52,000 lines** deleted in step 1 proper, plus 3 files / 953 lines
   that go later in step 1 after the new boundary reader exists (phrase-boundary view and its test).

---

## A. The old analysis modules

All callers listed are at `origin/master`. "Deleted set" = A + B + C + E + F + G of this inventory.

### A.1 Whole files that go

| Path | .cpp | .h | What it does | Callers outside the deleted set | User-visible change? |
|---|---|---|---|---|---|
| `src/composing/analysis/region/regionanalyzer` | 1517 | 199 | The old "Pass 0" that cuts the music into harmonic regions and analyses each one. | `notationcomposingbridge.h:42` includes it only for `HarmonicRegionGranularity`, used only by the old `analyzeHarmonicRhythm` declaration (goes in B) [read] | No [inferred] |
| `harmony/harmonicsegmenter` | 953 | 113 | The old splitter/merger of regions, called by the region analyser. | none (regionanalyzer + tests only) [read] | No |
| `key/keyresolver` | 372 | 141 | The old key finder with mode priors (`resolveKeyAndMode`, `resolveKeySignatureContext`). | none outside: `notationcomposingbridgehelpers.cpp` (old `resolveKeyAndMode`, goes in B); batch tool old modes [read] | No |
| `key/keymodesequence` | 457 | 265 | The old key-sequence decoder (Layer 3 of the old stack). | none outside (regionanalyzer, tests, batch old modes) [read] | No |
| `chord/chordanalyzer.cpp` | 1678 | – | The old rule-based chord analyser (`analyzeChord`, `buildChordResult`, the factory). The header is partial, A.2. | old note seam `notationcomposingbridge.cpp:781` (B); `regiontoneprimitives.cpp:465` (goes); `sectionanalyzer.cpp:248` (old `analyzeSection`); batch old modes [read] | No |
| `chord/postscoringgates.cpp` | 618 | – | The old after-scoring correction gates for chords. | `notationcomposingbridge.cpp:795` (old path, B); otherwise only deleted files [read] | No |
| `chord/chordpostpasses.cpp` | 284 | – | Old chord post-passes (`cptIsBassChordTone`), used by the old analyser. | none [read] | No |
| `chord/chorddiagnose.cpp` | 188 | – | Old chord diagnosis (`diagnoseChord`) for `--diagnose-measures`. | batch tool only [read] | No |
| `chord/keycollectionprobe` | 102 | 181 | Old counters probe inside the chord analyser. | none outside [read] | No |
| `function/harmonicfunctionlayer` | 579 | 337 | Old function-layer bonuses inside chord scoring (`kWStepIn` etc.). | none outside (chordanalyzer, chorddiagnose, chordslicedecoder, regionanalyzer, tests; batch reads `kWStepIn` through paramoverride) [read] | No |
| `param/paramoverride` | 409 | 149 | Lets the fitting scripts override the old analysis's constants (`--param-override`). | none outside: its only registrants are chordanalyzer, postscoringgates, harmonicfunctionlayer, sectionanalyzer; the joint path does not use it [read: no `params::` in `joint/` or the record adapter] | No |
| `section/jointkeydecision` | 399 | 228 | An old experimental key decision behind a wiring flag (`--joint-key-wiring`); despite its name it is not the joint estimator. | none outside (regionanalyzer, sectionanalyzer, tests, batch) [read] | No |
| `decode/chordpathdecoder.h` | – | 136 | Old chord-path decoder used inside the region analyser. | none (regionanalyzer, decode_tests) [read] | No |
| `engravingbridge/regiontoneprimitives.cpp` | 594 | – | Old note readers: `soundingAt`, `collectSoundingAt`, `buildTones`, `collectPitchContext`, `pitchContextOverSpan`, the onset/bass sub-boundary detectors, `findTemporalContext`. | none outside: callers are regionanalyzer, keymodesequence, keyresolver, the old note seam (B) and pass-through wrappers in the helpers (B) [read] | No |
| `src/notation/internal/notationharmonicrhythmbridge.cpp` | 136 | – | The notation-side `analyzeHarmonicRhythm`: reads the 21 mode priors and the onset threshold, then runs the old region analyser. | old branches of all four bridges (B); snapshot P1 layer and implode tests (G); batch `--dump-regions notation` [read] | No |

Subtotal A.1: **23 files, 10,035 lines** [read].

### A.2 Files that stay, with their old parts removed (estimates)

| Path (whole size) | What goes | ≈ lines | Why the file stays |
|---|---|---|---|
| `section/sectionanalyzer.cpp` (822) | `analyzeSection` and its helpers (≈64-766: legacy exposure bucket 0.5/0.8, display stabilisation, gap fill, key stabilisation), the paramoverride registration (:66-73) and include (:31) | ≈705 | `groupKeyAreas` (:768-820) is used by the new path (`sectionrecordadapter.cpp:361`); it is **moved** out, not deleted (rule) [read] |
| `section/sectionanalyzer.h` (167) | `analyzeSection` declaration (≈56-75); `kAnnotateKeyConfidenceThreshold` (:110) and `hasAssertiveKeyConfidence` (:130) | ≈30 | Declares `groupKeyAreas`, `CadenceMarker`, `PivotLabel`, `detectCadences`, `detectPivotChords`, `kMaxPivotLookaheadRegions`, all used by the new path [read] |
| `section/sectioncadencedetection.cpp` (271) | `hasAssertiveKeyConfidence` (:49-57) only: its one caller is old `analyzeSection` (`sectionanalyzer.cpp:755`); the detectors read the stored `hasAssertiveExposure` instead (:90, :142, :187, :215) | ≈10 | The cadence and pivot detectors stay until step 9 (rule) [read] |
| `key/keymodeanalyzer.cpp` (844) | `KeyModeAnalyzer::analyzeKeyMode` and its scoring helpers; `ionianTonicPcForMode`, `keySignatureFifthsForKey`, `keyModeSignatureFifths` (callers only keymodesequence, regionanalyzer) | ≈775 | `keyModeScaleIntervals` (:838) and the mode table it reads (≈43-68) are used by the bridges and the chord track [read] |
| `key/keymodeanalyzer.h` (222) | `normalizedConfidenceSigmoid`, `KeyCandidateScore`, `class KeyModeAnalyzer`, the three helpers above | ≈90 | `KeySigMode` helpers, `KeyModeAnalysisResult`, `keyModeTonicName`/`keyModeSuffix` (defined in `keymodeformatting.cpp`, stays) are used live [read] |
| `chord/chordanalyzer.h` (869) | template tables and tone-merging helpers (≈63-212), `RawCandidate`, `PostScoringGateContext`, the diagnostic structs, `IChordAnalyzer`, `RuleBasedChordAnalyzer`, `ChordAnalyzerFactory`, `buildChordResult`, `promoteToWinner`, `deriveChordExtensions`, `applyPostScoringGates`, `advanceTemporalContext`, `inferNextRootPc` (≈316-800) | ≈630 | Keeps `Extension`, `ChordIdentity`, `ChordFunction`, `ChordAnalysisResult`, the `ChordSymbolFormatter` declarations and `closePositionVoicing` (all read by live code; checked: none of the removed names appears in the joint code, the record adapter, the detectors, the chord track, tuning or the formatter) [read] |
| `types/analysistypes.h` (937) | `ChordAnalyzerPreferences` (191-488), `ChordTemporalContext` (489-564), `KeyModeAnalyzerPreferences` (600-929), and probably `ScoringPhase`/`ParameterBound`/`DecodeQualityLevel` | ≈720 | `ChordQuality`, `ChordAnalysisTone`, `KeySigMode` are live [read for the struct positions; inferred that nothing live reads the removed ones: none of them appears in the live files] |
| `region/sparsechordrefinement.cpp` (242) / `.h` (75) | `refineSparseChordQualityFromKeyContext`, `applyTonicPriorToSparseChord`, `forceChordTrackQualityFromKeyContext` and their private helpers | ≈190 / ≈40 | `diatonicDegreeForRootPc` (:109-120) stays for the pivot detectors and the chord track (correction 0.2) [read] |
| `engravingbridge/regiontonecollector.h` (278) | declarations of the A.1 primitives (≈108-134, ≈182-278) | ≈124 | `weightedPcView`, `collectRegionTones`, `isChordTrackStaff`, `staffIsEligible` stay: `collectRegionTones` is still called by the chord track (`notationimplodebridge.cpp:642`, removed in step 2) [read] |
| `src/notation/internal/notationanalysisinternal.h` (129) | `HarmonicRegionDebugCapture` and its scoped setter (101-126) | ≈26 | used only by the old harmonic-rhythm bridge and batch `--dump-regions notation-premerge` [read] |

Subtotal A.2: **≈3,340 lines in 11 files that stay** [inferred estimates].

Possibly trimmed but not settled here: `scoreharvest/metricweights` (its `distinctPitchClasses` is read only by keyresolver, and it names
`KeyModeAnalyzer::PitchContext`, which goes; the rest is used by `weightedPcView`) [read: callers; trim size not settled].

### A.3 Goes later in step 1, only after its replacement exists

| Path | .cpp | .h | What it does | Callers outside | Visible? |
|---|---|---|---|---|---|
| `engravingbridge/phraseboundaryview` | 466 | 177 | Guesses phrase boundaries from how much the music changes. | only regionanalyzer (deleted) and batch tool old writer [read] | No |

Ruled 2026-12-16: it is deleted **only after** the new reader of fermatas, breaths, bar lines, tempo marks and key-signature
changes (step 1.2) is built. Until then it stays compiled with no caller in the app [inferred]. 643 lines, 2 files; its test, 310 lines, 14 tests (G.1).

### A.4 Orphaned, owner/engineer choice (not counted)

- `slicing/slicer` (109 + 107): after A and C its only callers are the batch tool's `--validate-slices` and its tests
  [read]. L3.md 2f says that flag is a check, not a second analysis. Keep with the flag, or drop both. Open (L.4).

---

## B. The switch and the old branches in the four bridges

### B.1 The switch `composing/useJointNotationRecord`
- `composingconfiguration.cpp:57` (key), `:183-191` (default and notifier), `:624-639` (getter, setter, notification); `composingconfiguration.h:97-99, 261`;
  `icomposinganalysisconfiguration.h:140-153` (documented as an internal migration switch that retires at the OI-180 map) [read]. ≈44 lines.
- No settings UI reads it [read]. A user's saved settings file may keep the stale key; harmless [inferred].
- Read at the four branch points: `notationcomposingbridge.cpp:858` (note seam), `:1635` (annotation), `notationimplodebridge.cpp:1417` (chord track), `notationtuningbridge.cpp:825` (tuning) [read].

### B.2 Note seam and annotation, `src/notation/internal/notationcomposingbridge.cpp` (1666 lines)
| Lines | What goes | Callers outside |
|---|---|---|
| 80-580 | The old regional machinery: sparse-chord key context, `resolveAnalysisReferenceStaff`, `buildRegionalContextFromSection`, `buildWindowSection`, the bounded-window decode cache (`g_windowCache`), the expanding-window orchestrator | none [read] |
| 744-817 | `analyzeHarmonicContextLocallyAtTick` (the old tick-local "P4" path) | snapshot P4 layer `pipeline_snapshot_tests.cpp:570` (G) [read] |
| 855-884 | switch test and old tail of `analyzeHarmonicContextAtTick` (keeps only the record arm) | – |
| 887-921 | `analyzeHarmonicContextAtTickUncachedForTesting` | `notationdecodecache_tests.cpp:122`, snapshot `:2666, :2742` (G) [read] |
| 929-933, 940, 944-947 | window-cache lines in `clearHarmonicDecodeCache*`, and `harmonicDecodeCacheBuildCountForTesting` (the record-cache drop stays) | decodecache tests (G) [read] |
| 1373-1414 | old emitter branch (key-area re-contextualisation of Romans, forced chord-track quality) | – |
| 1635, 1651-1663 | switch and old tail of `addHarmonicAnnotationsToSelection` | – |

≈700 lines [inferred estimate]. Header `notationcomposingbridge.h` (218): include of regionanalyzer.h (:42), `HarmonicRegionGranularity` alias (:61),
declarations of the P4 path (:123-135), the uncached and build-count test hooks (:147-160, :165-167), `analyzeHarmonicRhythm` (:177-185): ≈42 lines.

Also dead on the new path, **not** behind the switch (listed for your yes/no, not counted): the pedal-bass "X ped." block
`:1447-1475`. The record path sets `isPedalPoint = false`, so it never fires (comment at :1453 and `sectionrecordadapter.cpp`); OI-194 replaces it [read].

### B.3 Helpers, `notationcomposingbridgehelpers.cpp` (245) / `.h` (189)
Go: `refineSparseChordQualityFromKeyContext`, `applyTonicPriorToSparseChord`, `forceChordTrackQualityFromKeyContext` (:105-128),
`resolveKeyAndMode` (:140-196; reads the mode priors at :162), `detectOnsetSubBoundaries`, `detectBassMovementSubBoundaries`, `findTemporalContext` (:209-243),
the `collectSoundingAt`/`buildTones` aliases (.h :59-67) [read]. Callers outside: none in the app; batch tool old modes use `resolveKeyAndMode`
(:497, :710, :912, :3478); one implode test uses the bass detector (`notationimplode_tests.cpp:1711-1721`) [read]. ≈120 + ≈94 lines.
Stay: `scoreNoteSpelling` (status bar, chord track), `diatonicDegreeForRootPc` (chord-track pivot search), `collectRegionTones` (chord track `:642`, until step 2) [read].

### B.4 Chord track, `notationimplodebridge.cpp` (1447)
- `:1200-1214` old Roman branch (formatter + forced quality); `:1435-1444` old tail; `:1417` switch; simplify `:1168` (`!recordArm ||`) and `:1265` (the
  two-mode restriction becomes unconditional); `using hasAssertiveKeyConfidence` `:76` (unused) [read]. ≈30 lines.
- Inert on the new path but presentation code (not counted, see L.5): `fallbackModeSuffix` and the mode-suffix gate (`:101-125`), commented "legacy-arm-only behaviour" [read].

### B.5 Tuning, `notationtuningbridge.cpp` (1355)
- Null-record fallback in `computeTieChainOffset`: `:206-207` comment, `:234-239` `else` branch that asks the note seam per chain [read].
  After step 1 the record is always held, so the parameter can become required [inferred].
- `:825` switch; `:845-847` `else regions = analyzeHarmonicRhythm(...)` [read]. ≈15 lines.
- Single-note tuning (`applyTuningAtNote`, `:592`) asks the note seam, which is already the record; it stays [read].

### B.6 `sectionrecordadapter.cpp` `analyzeSectionFromRecord` (:310-364): step 1.3
What it does today: builds a **whole-score** note model (`NoteModel::build(sc)`, :327) and gives every region its sounding tones with the old
tone view (`weightedPcView`, :355), then groups key areas (:361) [read]. The plan replaces the tones with the joint analysis's own notes and moves
`groupKeyAreas` out. That removes: the whole-score walk (OI-445), the include of `regiontonecollector.h` (:41) and of `note_model.h` (:42, if nothing else needs it),
≈10 lines [read]. `weightedPcView` itself stays (still used by the chord track via `collectRegionTones`) [read].
**Visible:** `region.tones` feeds the chord track's notes (`notationimplodebridge.cpp:1083, 1105-1116`) [read], so any difference in the tones can change the
notes written on the chord track. The plan says this goes to you first. `section_record_adapter_tests.cpp:208-210` (tones present) changes with it [read].

Subtotal B: **≈1,060 lines** in 8 files that stay [inferred estimate].

---

## C. The third body (unused June/July layers)

D2.md's figure (5,136 .cpp lines for chordslicedecoder + function/ + grouping/ + progression/ + vocabulary/) checks out exactly with the nine
function files below plus vocabulary [read: sum]. Without the kept catalogue, and with the headers and the two key/cadence pieces L3.md 2c adds:

| Path | .cpp | .h | What it does | Callers outside the deleted set |
|---|---|---|---|---|
| `chord/chordslicedecoder` | 1429 | 715 | Unwired per-slice chord decoder. | batch `--decode-chords`, `--dump-joint-probe`, `--dump-fullspine` (E) [read] |
| `function/forwardoverride` | 102 | 156 | Unwired forward override of chords (contract records net harm). | batch (E) |
| `function/functioncadence` | 529 | 264 | A third cadence detector. | batch (E); `grouping` (C) |
| `function/functionmodulation` | 161 | 219 | Unwired modulation layer. | batch (E) |
| `function/functionoutput` | 140 | 187 | Output assembly of the function chain. | batch (E) |
| `function/functionprogression` | 190 | 244 | Progression scoring for the chain. | batch (E); progressionrecognizer (C) |
| `function/functionrelationallabel` | 345 | 169 | Relational labels (V/V etc.). | batch (E) |
| `function/functionresolver` | 675 | 310 | Chain resolver. | batch (E) |
| `function/functionromannumeral` | 48 | 92 | A third Roman-numeral producer. | batch (E) |
| `function/tonicizationlabeler` | 179 | 156 | Tonicisation labels. | batch (E) |
| `grouping/groupinglayer` | 277 | 257 | Unwired grouping layer. | batch `--dump-l6` (E) |
| `progression/progressionrecognizer` | 427 | 330 | Recognises catalogue progressions. | batch `--dump-progressions` (E) |
| `section/cadencekeyanchor` | 207 | 158 | A fourth cadence logic. | `localmodulationdetector.h` (C), batch [read] |
| `section/localmodulationdetector` | 210 | 118 | Local modulation detector. | `jointkeydecision.h` (A), `functionmodulation.h` (C), batch [read] |
| `engravingbridge/spellingview` | 78 | 110 | Note-spelling view used only by the chain. | chordslicedecoder, functionrelationallabel (both C) [read] |

Subtotal C: **30 files, 8,482 lines** [read]. Nothing in the app calls any of them [read: no includes outside this set except the batch tool].
Kept, not counted (rules): `vocabulary/harmonicvocabulary` (634 + 365) as data for step 9; `voiceleading/voiceleadingprofiles` and `voicelinearview`.
Neither kept item includes anything deleted [read: their includes are note_model, analysistypes, chordanalyzer.h].
**Open:** `voiceleading/textureclassifier` (229 + 180 + 40 = 449 lines) is in L3.md's unwired list with no named future reader; not ruled (L.3).

Register conflict to close with your yes: D-611 (2026-06-26) calls removing these a STOP; OI-284 (2026-08-03) rules that the retirement map deletes
them; D-417, D-279, D-416 speak of engaging them (from D2.md section C) [read in D2.md, not re-checked in the register].

---

## D. Preferences only the old path reads

| Preference (settings key) | Read where today | UI? | Goes in step 1? |
|---|---|---|---|
| `composing/useJointNotationRecord` | the four switch points (B.1) | none | yes (B.1) [read] |
| `composing/onsetBoundaryThreshold` | `notationharmonicrhythmbridge.cpp:85` (A.1), batch `:610` | none (no QML) | yes: config getter/setter/notifier + interface (≈25 lines) [read] |
| `composing/useRegionalAccumulation` | **nothing in the analysis**; only `composingpreferencesmodel.cpp:72-73, 191-193, 385-389` and `.h:51, 112, 214`; tests call its setter | none (no QML binds it) | yes (≈45 lines with the model property) [read] |
| 21 `composing/modePrior*` + `applyModePriorPreset`/`currentModePriorPreset` | old code only: `notationcomposingbridgehelpers.cpp:162`, `notationharmonicrhythmbridge.cpp:92-112` (both go), `keymodeanalyzer.cpp:378-382` (goes), batch `:194` | yes (preset buttons, 21 sliders) | **no**: the reads vanish with A/B, the settings and buttons wait for your separate answer (J) [read] |
| `composing/inferKeyMode` | nothing in the analysis; UI enable states only | yes (checkbox) | **no**: J [read] |

Not old-path-only (stay): `analyzeForChordSymbols`, `analyzeForChordFunction`, `analysisAlternatives` (status bar, context menu), `minimumDisplayDurationBeats`,
`minKeyStabilityBeats`, tuning settings, status-bar and chord-staff toggles, the four bounded-span settings [read].
`modeNameConfidenceThreshold` is read by the chord track (`notationimplodebridge.cpp:844`) but inert there: the new path only has major/minor (L.5) [read].

Subtotal D: **≈70 lines** (the switch is counted in B) [inferred estimate].

---

## E. Batch tool (`tools/batch_analyze.cpp`, 7963 lines)

### E.1 The default flips to the joint analysis
Today a flag-less run is the old analysis: `jointInferenceDir` starts empty (`:6968`), the joint path runs only under `if (!jointInferenceDir.empty())` (`:7791`),
otherwise `analyzeScore` + `writeJson` (`:7810-7925`) write `"analysisPath":"batch"` [read]. After the flip a flag-less run writes the joint
`.ours.json` (`"analysisPath":"joint"`). `--joint-inference <dir>` becomes the default or a no-op; scripts that pass it keep working if it is still accepted [inferred].
`--preset` is passed to `runJointInference` (`:7799`) only as a label in the output [inferred from the signature]; the label stays until step 3 removes presets from the gate.

### E.2 Flags and code that go (from L3.md 2f, checked against `main`)
| Flags | Code they reach | ≈ lines |
|---|---|---|
| (no flag) old path; `--dump-regions batch|notation|notation-premerge`; `--section-level` | `inferLocalKey` 489-550, `regionDumpModeName` 551-567, `analyzeScore` 580-751, `convertNotationRegion(s)` 752-799, `analyzeScoreNotation` 800-842, standard `writeJson` 1491-1700, main 7810-7925 | ≈700 |
| `--dump-key-candidates`, `--diagnose-measures` | `writeKeyCandidateDump` 892-994; `diag*` + `writeDiagnosticJson` 1701-2046 | ≈450 |
| `--dump-cadence-anchor`, `--dump-modulation`, `--dump-joint-key`, `--joint-key-wiring`, `--dump-tonicization`, `--dump-l5` | 995-1420 (C modules, jointkeydecision) | ≈426 |
| `--dump-region-keymargin`, `--dump-fanout` | 1421-1490 | ≈70 |
| `--decode-keymode`, `--reachback-ab`, `--decode-chords` | 2752-3116 | ≈365 |
| `--dump-fullspine`, `--fullspine-no-override`, `--fullspine-fire-trace`, `--dump-l6`, `--dump-progressions` | 3295-4189 | ≈895 |
| `--dump-joint-probe`, `--joint-probe-key-menu` | `runJointProbe` 4190-4427 | ≈238 |
| `--param-override`, `--dump-param-defaults`, 12 `--chord-*`, 7 `--seq-*`, 5 `--key-in-*`/`--key-leading-tone`, `--ignore-declared-mode`, `--chord-no-membership`, `--chord-no-two-pass` | `paramDefaultsJson` 6759-6806; parsing 7133-7230; override/preset-to-chordPrefs block 7440-7540 (incl. the Jazz chord-preference branch 7455-7464) | ≈250 |
| help text and dispatch for all of the above | `printHelp` 2047-2444 (part), main 7600-7790 (part) | ≈300 |

Total E: **≈3,500 of 7,963 lines** [inferred estimate from function boundaries]. Nothing here is seen by a MuseScore user; the corpus figures change (E.3).

Stay: `--joint-inference`, the five joint parity modes and `--update-reference`, `--span-study` (L3.md 2f), `--dump-manifest`, `--validate-slices` (with slicer, A.4),
`--dump-vl` (reads voiceleadingprofiles, which stays; `test_batch_analyze_B2_2.py` uses it) [read]. `applyPreset`/`applyModePriors`/`validPresetNames` (200-274): they now only
validate the preset name; they go with presets in step 3 (J) [inferred].

### E.3 What changes without being deleted
- `tools/run_validation.py` and the per-composer `tools/run_{beethoven,chopin,corelli,cpe_bach,dvorak,grieg,mozart,schumann,tchaikovsky,bach_suites}_validation.py`
  call the batch tool without `--joint-inference` [read: no occurrence], so today they measure the old analysis; after the flip they measure the new one [inferred].
- `tools/run_bach_preset.py` records the arm (`requested`/`observed`, `ARM_LEGACY`), and has legacy-only append flags (:489-525) [read]; those parts go or simplify.
- `BUILD_AND_TEST.md` and the CLAUDE.md gate block (A) say which invocations may omit the flag (`batch_analyze.cpp:6966` comment) [read the comment; docs not opened].

---

## F. Tools and scripts that fit or measure only the old analysis

All in `tools/`, all call the batch tool with old-only flags and never `--joint-inference` [read: flag grep per file; that each measures only the old analysis is inferred from its flags].

| Script | Lines | Old-only flags it uses |
|---|---|---|
| `stage5_fit_driver.py` | 819 | `--param-override`, `--preset` (fits the old constants) |
| `theta_fit.py` | 437 | `--dump-fullspine`, `--fullspine-fire-trace`, `--param-override` |
| `run_dlc_baseline.py` | 223 | `--param-override` |
| `stage5_2_2b_dlc_probe.py` | 79 | `--param-override` |
| `stage5_2_2b_snapshot_preview.py` | 70 | `--dump-regions`, `--param-override` |
| `stage5_2_2c_byteproof.py` | 92 | default arm + `--preset` (old byte proof) |
| `stage5_2_2d_surface.py` | 259 | `--dump-regions`, `--param-override` |
| `stage5_15_13_population.py` | 176 | `--dump-fullspine` |
| `c1_gen_devbed.py`, `c1_gen_substrate.py`, `c1_reliability.py` | 81, 149, 542 | `--dump-fullspine`, `--dump-region-keymargin` |
| `cc_e0_fullspine_measure.py`, `cc_eg2_probe.py` | 472, 533 | `--dump-fullspine` |
| `cc_stepM_l5_measure.py` | 244 | `--dump-l5` |
| `cc_layer4_chord_baseline.py`, `decode_chord_corpus.py` | 375, 169 | `--decode-chords` |
| `decode_keymode_corpus.py` | 168 | `--decode-keymode`, `--seq-*` |
| `check_parity.py` | 504 | `--dump-regions` (old batch vs old notation parity) |
| `survey_1pc_dominant_slices.py` | 296 | `--dump-regions` |
| `refresh_divergence_20260424/corpus_sweep.py` | 300 | `--dump-regions` |
| `classify_key_disagreement.py`, `measure_joint_probe.py` | 893, 609 | `--dump-joint-probe` |
| `measure_fanout.py` | 226 | `--dump-fanout` |
| `compare_l6_oracle.py`, `compare_progressions_oracle.py` | 618, 245 | `--dump-l6`, `--dump-progressions` |
| `run_diag20_targeted.py` | 129 | default arm + `--preset` |
| `notation_seams/classify_dualarm.py`, `notation_seams/reconcile_switch_goldens.py` | 489, 412 | compare old vs new arm; cannot be re-run without the old arm |
| tests of these: `tools/tests/test_check_parity_launcher.py`, `test_measure_joint_probe_pedal.py`, `test_measure_joint_probe_summary.py`, `test_measure_fanout_cap.py` (reads the cap from harmonicfunctionlayer.cpp), `test_stage5_fit_driver_guards.py` | 94, 80, 66, 78, 161 | – |

Subtotal F: **33 files, 10,088 lines** [read]. Not counted: `term_inventory/gen_term_inventory.py` only lists flag names (an inventory, not a measurer) [inferred];
`analyze_diag20.py`, `diag_iter8_bir_false.py` read old outputs, purpose not checked (L.6). The run 9/10 legacy dump scripts (`records/cc/reports/run9/R_legacy_dump.py`, etc.)
live under `records/` and are history: they stay as records but can no longer be re-run [read: paths].
The `tools/notation_seams/*.json` data (dual-arm capture, gap measurement, switch reconciliation) are records of finished work; they stay [inferred].

---

## G. Tests that go or change

### G.1 Test files that go (test only deleted code)
Composing suite (`src/composing/tests/`), files, lines, tests:
`analyzechord_robustness` (179, 10), `chord_branch` (540, 22), `chordanalyzer_musicxml` (1284, 7), `comparison_utils_tests` + `comparison_utils.h` (410 + 235, 31; the helper is used only by the musicxml test),
`decode_tests` (242, 4), `decode_keymode` (461, 20), `diagnose` (155, 2), `functionlayer` (508, 23), `gater` (235, 9), `jointkeydecision` (176, 7), `keymodeanalyzer` (985, 57; one
formatting check may be kept), `l3_coverage` (276, 7), `paramoverride` (351, 19), `postscoringgates` (1766, 88), `reachback` (255, 6), `regionanalysis` (557, 12), `synthetic` (622, 23).
Notation suite: `notationdecodecache_tests.cpp` (254, 5): all five tests exercise the old window cache, and only pass because the suite's ambient switch is off (OI-451) [read].
**Subtotal: 19 files, 9,491 lines, 352 tests** [read].
Third body (C): `cadencekeyanchor` (305, 17), `decode_chord` (1718, 67), `forwardoverride` (175, 11), `functioncadence` (443, 18), `functionmodulation` (295, 6), `functionoutput` (287, 9),
`functionprogression` (271, 13), `functionrelationallabel` (412, 22), `functionresolver` (771, 26), `functionromannumeral` (162, 7), `grouping` (355, 18), `localmodulationdetector` (183, 7),
`progressionrecognizer` (442, 16), `spellingview` (181, 8), `tonicizationlabeler` (204, 9). **15 files, 6,204 lines, 254 tests** [read].
Later in step 1: `phraseboundaryview_tests.cpp` (310, 14).

### G.2 Test files that change
| File | What changes |
|---|---|
| `chordanalyzer_tests.cpp` (2631, 199 tests) | Suites calling the analyser go: ChordAnalyzerTests 61, PedalPoint 8, EnharmonicSpelling 13, Sus4 2, ExtensionThreshold 2, DeriveChordExtensions 2, one Tonicization test (≈89). Formatter suites stay: ChordRomanNumeral 86, ChordSymbolFormatter 4, AugmentedSixth 9, Tonicization 11 [read: per-suite call counts; inferred: the kept suites don't need the analyser] |
| `keymode_branch_tests.cpp` (382, 16) | keeps KeyModeFormatting (4) and ScaleIntervals_Contract (1); the analyser/sequence branches go (≈11) [read] |
| `engravingbridge_branch_tests.cpp` (780, 20), `note_model_tests.cpp` (1122, 27) | lose their checks of the A.1 primitives (26 and 5 references) [read] |
| `test_helpers.h` (composing) | `analyzeWithGates`, `makePitch`/`flatPitches` (old types) go [read] |
| `section_record_adapter_tests.cpp` | tones expectation (:208-210) follows step 1.3 [read] |
| `voiceleading_tests.cpp` | only if textureclassifier goes (L.3) |
| `notationimplode_tests.cpp` (1818, 23) | 8 tests call the old analysis directly (`:674, :724-727, :750, :780, :805, :842, :914`; bass detector `:1711-1721`) and go or move to the record; `CollectRegionTones…` (:632) stays until step 2 [read] |
| `notationtuning_tests.cpp`, `notationnoteseam_record_tests.cpp`, `…_recordcache_tests.cpp`, `…_skipdecode_tests.cpp`, `notationtuning_producecount_tests.cpp`, `…_splitcapture_tests.cpp` | every `setUseJointNotationRecord(...)` goes (see G.4) [read] |
| `pipeline_snapshot_tests.cpp` (3529, 12 tests) | see G.3; DISABLED sweeps that compare arms or time the old path go: `SeamsGapMeasurement` (:1040), `Stage31bAnswerDelta` (:2711), `Stage31bPerf` (:2812), `DualArmClassifiedCapture` (:3483); `P3PerfBaseline` (:1502) and `PipelineDivergenceCObservation` (:2967) call the old analysis and go or move [read] |

Stay unchanged in substance: `notationannotate_tests.cpp` (13 tests of the cadence and pivot detectors, which stay) [read]; all `joint_*` tests; `tuning_tests`, `chordvoicing_tests`,
`chordsymbolformatter_branch_tests`, `nashville_tests`, `harmonicvocabulary_tests`, `inference_presentation_boundary_tests` [read: includes].
Subtotal G.2: 14 files changed (12,919 + 382 lines touched in part; not counted as deleted).

### G.3 The snapshot goldens
`src/notation/tests/pipeline_snapshot_tests/snapshots/*.json`: **11 golden files, every one changes content** [read: 11 files]. In `buildSnapshot` (:766-805) these layers come
from the old analysis whatever the switch says [read]:
- `"implode"` and `"keyAreas"`: old `analyzeHarmonicRhythm` + `analyzeSection` (:771-786; also `buildImplodeArray` :370-375) (the "P1" layer);
- `"tickLocal"`: `analyzeHarmonicContextLocallyAtTick` (:570) (the "P4" layer);
- **also** the `"key"` field of every `"annotation"` entry: it is looked up in the old section's regions (`buildAnnotationArray` :478-481). Earlier notes named only P1/P4 [read].
`"tickRegional"` and `"implodedChordTrack"` and the annotation text are already the record arm (switch set on at :939) [read]. Removing or re-sourcing the old layers changes
all 11 files; under "a golden that moves goes to the user" this comes to you with the deletion.

### G.4 Fixtures that reset the switch (OI-451)
Set it to `false` when they finish, so later tests in the same process run the old analysis: `notationnoteseam_record_tests.cpp:99`, `notationnoteseam_recordcache_tests.cpp:93`,
`notationtuning_tests.cpp:203`, `pipeline_snapshot_tests.cpp:1046` (on purpose, legacy arm), `:1280`, `:1378`, `:1876`, `:2471`, `:2658`, `:3120`, `:3489`, `:3525` [read].
Restore the value they found (correct pattern): `notationnoteseam_skipdecode_tests.cpp:149`, `notationtuning_producecount_tests.cpp:259`, `notationtuning_splitcapture_tests.cpp:157` [read].
With the switch gone, all of these lines go, and tests that never set it (annotate, implode, harmony_pinning, decodecache) can no longer silently run the old analysis [inferred].

### G.5 Batch-tool tests (`tools/test_batch_analyze_*.py`)
| Test | Flags | Fate |
|---|---|---|
| `B1.py` (211) | `--diagnose-measures`, `--dump-key-candidates`, `--preset` | goes [read] |
| `B3.py` (219) | `--decode-keymode` (old), `--validate-slices` | old part goes; validate-slices part follows A.4 [read] |
| `B2_2.py` (232) | `--dump-vl`, `--validate-slices` | stays (neither is the old analysis) [read] |
| `B5.py` (381) | fullspine, joint-probe, region-keymargin, param-override, dump-param-defaults; one `--joint-inference` check (`check_joint_key_menu`, :313) | mostly goes [read] |
| `regressions.py` (157) | default arm + `--preset` | checks 1-3 (file loading, BWV 227.7 bar 9 keeps E) move to the joint default; check 4 (Jazz ii-V-I) goes with presets in step 3 [read: docstring] |
| `reference_writers.py`, `span_product.py`, `span_study.py`, `joint_empty_analysis.py` | joint modes | stay (span_study uses `--dump-fullspine` once: that call goes) [read] |

---

## H. Values that outlive the code

- `sectionrecordadapter.cpp:61-80`: `kAssertiveKeyExposureGap = 1.055757` and `kTentativeKeyExposureGap = 0.975911` were chosen so the new arm fires as often as the old
  0.8 / 0.5 gates did (from `tools/notation_seams/exposure_constants.json`). **They are read by the joint path today**: `regionFromRecordSegment` sets
  `hasAssertiveExposure` and the exposure bucket from them (:295, :301-303), which drive key-area grouping, the cadence/pivot gates and the chord-track coalescing [read].
  So they **stay until step 7**, though their reason (match the old firing rate) dies with the old code. The JSON file is not read at run time [read: only comments refer to it];
  it and `choose_exposure_constants.py` + `gap_measurement.json` stay as their provenance [inferred].
- The third constant (0.35 mode suffix, also in the JSON) is not wired on the new path; the preference `modeNameConfidenceThreshold` is compared against the new arm's gap in
  the chord track but cannot change anything with only major/minor (L.5) [read: `notationimplodebridge.cpp:101-125`].
- Go with the code (no new-path reader after step 1): `kAnnotateKeyConfidenceThreshold = 0.8` (`sectionanalyzer.h:110`), the legacy 0.5/0.8 literals
  (`sectionanalyzer.cpp:84-85`) [read].

---

## I. Stays, and why

| Item | Why |
|---|---|
| `section/sectioncadencedetection.cpp` (`detectCadences`, `detectPivotChords`) | called by the new path (`notationcomposingbridge.cpp:1253, :1489`; chord track `:1318`); interim producer until step 9 (rule) [read] |
| `groupKeyAreas` | **moved** out of sectionanalyzer, not deleted; used by `sectionrecordadapter.cpp:361` (rule) [read] |
| Chord-track key logic in `notationimplodebridge.cpp`: `collectStableKeyAnnotationCandidates` (:154-266), pivot search 2 (~:1001), borrowed-key search (~:1226), span re-cutting (~:581) | run on the record's output; step 9 (rule; L3.md 2a) [read] |
| `chord/chordsymbolformatter.cpp` (1054) and the formatter declarations in `chordanalyzer.h` | the new path's display symbol, Nashville number, status bar and context menu use it (`notationcomposingbridge.cpp:1361-1372`, `notationcontextmenumodel.cpp:86-88`) (rule) [read] |
| `chord/chordvoicing.cpp` (233) | chord track voicing (`notationimplodebridge.cpp:1109, 1244`) [read] |
| `key/keymodeformatting.cpp`, the kept parts of `keymodeanalyzer`, `chordanalyzer.h`, `analysistypes.h`, `sparsechordrefinement` (`diatonicDegreeForRootPc`) | types and helpers used by the new path (A.2) [read] |
| `region/harmonicrhythm.h` (133), `analyzed_section.h` (187) | `HarmonicRegion` is what tuning builds from the record (`notationtuningbridge.cpp:837-843`); `AnalyzedRegion/Section/KeyArea` are the record adapter's output. The contract says the old result types retire later; no step-1 work [read] |
| `engravingbridge/regiontonecollector.cpp` (`weightedPcView`, `collectRegionTones`), `scoreharvest/metricweights`, `notemodel/note_model` | chord track `:642` until step 2; note model is the joint path's input [read] |
| `vocabulary/harmonicvocabulary` (634 + 365) and its test | progression catalogue for step 9 (rule) [read] |
| `voiceleading/voiceleadingprofiles`, `voicelinearview` and `--dump-vl` | named future readers in the L3 spec (rule) [read] |
| `sectionrecordadapter.cpp` except B.6, incl. the two exposure constants | the new path (H) [read] |
| The bounded-span settings and code (`jointboundedspan`) | B3/step 2 [read] |
| `phraseboundaryview` until the new boundary reader exists | ruling of 2026-12-16 (A.3) |
| `scoreNoteSpelling`, `diatonicDegreeForRootPc`, `collectRegionTones` in the helpers | live callers (B.3) [read] |
| The record cache of the note seam (`noteSeamRecord`, :627-742) and `buildNoteContextFromRecord` (:595-623) | the new note seam [read] |

## J. Asked separately (not deleted in step 1)

- **Preset buttons and the 21 mode-prior sliders** in Preferences > Composing (`ComposingAnalysisSection.qml` properties :44-67, signals :80-101, buttons :346-357,
  sliders :372-614; `ComposingPreferencesPage.qml:59-119`; `composingpreferencesmodel.cpp/.h` mode-prior and preset parts), the 21 `composing/modePrior*` keys and
  `applyModePriorPreset`/`currentModePriorPreset` in the configuration, and `key/modepriorpresets` (172 + 92) with `modepriorpresets_tests.cpp` (218, 7) [read].
  After step 1 nothing in the analysis reads them: they change nothing a user sees today either [read: the only readers go in A/B]. Saved Jazz settings would be
  mapped to the default if you say yes (from the 25 Dec note).
- **The "infer key and mode" checkbox** (`inferKeyMode`): visible, read by no analysis, only greys out other controls [read].
- **Presets in the batch tool and the gate** (`--preset`, `applyPreset`/`applyModePriors`/`validPresetNames` 200-274, `run_bach_preset.py` `PRESET_CHOICES`,
  `tools/tests/test_metric_scripts.py` reading them, the Jazz case of `test_batch_analyze_regressions.py`): go with step 3 (ruled 24 Dec) [read: locations].
- The pedal-bass "X ped." block (`notationcomposingbridge.cpp:1447-1475`), dead on the new path (B.2): display code, so a yes/no.

## K. Totals

| Group | Whole files deleted | Lines deleted |
|---|---|---|
| A.1 old modules | 23 | 10,035 [read] |
| A.2 old parts of kept files | 0 (11 files trimmed) | ≈3,340 [estimate] |
| B switch and bridge branches | 0 (8 files trimmed) | ≈1,060 [estimate] |
| C third body | 30 | 8,482 [read] |
| D preferences | 0 | ≈70 [estimate] |
| E batch tool | 0 | ≈3,500 [estimate] |
| F scripts | 33 | 10,088 [read] |
| G tests (G.1) | 34 | 15,695 (606 tests) [read] |
| **Step 1 proper** | **120** | **≈52,270** |
| Later in step 1 (after the new reader): phraseboundaryview + its test | 3 | 953 [read] |
| Not counted, open: textureclassifier (3 files, 449), slicer (2 files, 216) + slicer_tests (703, 20), pedal block (29), partial test edits (G.2), 11 goldens re-written (G.3) | | |

## L. Not settled

1. **Exact line counts of partial edits** (A.2, B, D, E) are estimates from function boundaries; only a real patch gives them.
2. **Build check**: header trimming (chordanalyzer.h, keymodeanalyzer.h, analysistypes.h, metricweights.h's use of `KeyModeAnalyzer::PitchContext`) was checked by name search, not by compiling.
   Something may still need a moved type [inferred].
3. **textureclassifier**: in L3.md's unwired list, no future reader named, not covered by a ruling.
4. **slicer and `--validate-slices`**: keep together or drop together.
5. **`modeNameConfidenceThreshold`** and `fallbackModeSuffix`: inert on the new path; delete now (no visible change) or leave for step 11 (display). No UI found for the preference [read].
6. Purpose of `tools/analyze_diag20.py` and `tools/diag_iter8_bir_false.py` not checked.
7. Whether any **user's saved settings** hold `useJointNotationRecord = false` (only possible by hand-editing; tests write it through `setSharedValue`) [inferred].
8. The ambient switch state in the notation test binary (OI-451) was not proved by running; the decodecache tests' dependence on it is read from the code.
9. Register entries D-611 / OI-284 / D-417 / D-279 / D-416 were taken from D2.md, not re-read in the register.
