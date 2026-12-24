# Piece R, run 9: what R's legacy dump command reaches of run 7's nine commits (item 3)

**The command:** `R_legacy_dump.py`: `batch_analyze <chorale>.xml <out>/<stem>.ours.json --preset Baroque
--dump-cadence-anchor --dump-tonicization --dump-l5 --dump-modulation --dump-joint-key`, no `--joint-inference`, on
the 20 chorales of `F/sample20.txt`.

**Method:** reading each commit's diff (`git show <commit>`, saved in `R/diffs/`) against the control flow of `main`
in `tools/batch_analyze.cpp` at the landing c38c69fcb2 (option loop ~5700-5990; refusal checks; the parameter
block; score load 6237; `--validate-slices` 6250; the staff-exclusion set 6261-6266; the early diagnostic returns
6268-6443; the `--joint-inference` return 6449-6470; `analyzeScore` 6479; the phrase/notated-signature block 6508;
`writeJson` 6568). Nothing here is measured; "executed" means the control flow reaches the line for this command on
an SATB chorale, read from the code. Comment-only and help-text hunks are counted as not executed code.

**Labels used:** **RUNS** = executed by R's command and able to reach its output; **RUNS, no output** = executed but
cannot reach the `.ours.json` (a test that is false here, a registration nothing on this path reads, a stderr line);
**NOT RUN** = runs only under the flags named.

**What the joint pass did reach (OI-432, for contrast):** under `--joint-inference`, `main` returns at 6449-6470
before `analyzeScore`, the phrase block and `writeJson`. Of the nine commits' changed lines, the joint pass executes
only the option-loop branches, the refusal checks, `registerFullSpineOverrideBar()` and the staff-exclusion set
(built at 6261 before the joint branch, but `runJointInference(score, jiStem, jiSource, presetName, outputPath)` takes
no exclusion set, so it reaches no output). So run 7's joint-pass proofs reached **none** of the nine commits'
output-bearing lines.

## Per commit

### 1. f12bf6efc3 (B1): comments and help text
- Comments above `writeCadenceAnchorJson`, `writeModulationJson`, `writeJointKeyJson`: not code.
- Help text in `printHelp` (`--dump-regions`, `--dump-cadence-anchor`, `--dump-modulation`, `--dump-joint-key`):
  **NOT RUN** (only `--help`, or no input path). **Proof that reaches it:** none existing (no test reads
  `batch_analyze --help`). A flag that does: `batch_analyze --help` on the old-state build against
  `<scratchpad>/bin/help.txt` (act 2's start-binary help); the expected difference is exactly the help lines of the
  nine commits (and of the other list commits that edit help). No score, no analysis.

### 2. c882f2a785 (B1): one copy each
- `kBatchAlternativesCap` (= 3) passed to `appendCappedAlternatives` in `analyzeScore`'s default path: **RUNS** (also
  run by the Baroque legacy pass). The `--section-level` branch's twin: **NOT RUN** (`--section-level`).
- `cadenceRegionInputs` (new) and its three callers `writeCadenceAnchorJson`, `writeModulationJson`,
  `writeJointKeyJson` (the joint-key writer now copies the six fields from it): **RUNS**, and **only** R's command
  among this run's proofs reaches it (the legacy pass without the five flags does not call these writers).
- `writeL5Json`'s inline-numeral baseline now read from `deriveBaseRomanNumeral` (`inlineRomanNumeral` field):
  **RUNS**, only under `--dump-l5`, so only R's command reaches it. (Read: `deriveBaseRomanNumeral` at bb9bb1dae7,
  `functionromannumeral.cpp:28-46`, sets exactly the fields the removed code set.)
- Include line for `functionromannumeral.h` comment; removed `sparsechordrefinement.h` include: compile only.
- `diagPcName` moved and used by `writeKeyCandidateDump` in place of its local `PCNAME` (same flat table):
  **NOT RUN** (`--dump-key-candidates`). `diagQualityName` replaced by `qualityToString` in `writeDiagnosticJson`
  (the two switches are identical at bb9bb1dae7, `batch_analyze.cpp:813-826`): **NOT RUN** (`--diagnose-measures`).
  `kRegionKeyUncertainBar` (= `kDefaultKeyModeSequencePreferences.uncertainThreshold`, 1.0 at bb9bb1dae7,
  `keymodesequence.h:147`, the old literal) in `writeRegionKeyMarginJson`: **NOT RUN** (`--dump-region-keymargin`).
  **Proof that reaches them:** `tools/test_batch_analyze_B1.py` runs `--diagnose-measures` and
  `--dump-key-candidates` (checks occurrences/symbols and the stub, not the quality or pitch-class strings);
  `tools/test_batch_analyze_B5.py` runs `--dump-region-keymargin` (checks the manifest adds only itself). No
  before/after proof exists; the flags that give one: `--diagnose-measures <measures>`, `--dump-key-candidates
  <ticks>`, `--dump-region-keymargin`, old-state build against start build (none of the three writes a timing field).

### 3. 7adf257ca0 (B1): template labels by interval content
- `kDiagTemplateWords`, `diagTemplateWordIndex`, the `static_assert`, `diagTemplateName`: **NOT RUN**
  (`--diagnose-measures`). (Read: the old `NAMES` order and labels equal the new label for each index of
  `kTemplateIntervals` at bb9bb1dae7, `chordanalyzer.h:80-98`.) **Proof:** `test_batch_analyze_B1.py` runs
  `--diagnose-measures` but does not read `template_name`; a before/after proof: `--diagnose-measures` on the
  chorales, old against start build.

### 4. bc2f85900b (B1): the analysis' own staff-eligibility rule
- `staffIsEligible` now calls `engravingbridge::staffIsEligible(score, staffIdx, Fraction(0, 1))`: **RUNS** (the
  exclusion set at 6261, read by `analyzeScore`, `referenceStaffForAnalysis` and the phrase block), and run by the
  Baroque legacy pass too. On the 20 chorales it cannot show the change: their 80 parts are Soprano, Alto, Tenor, Bass
  (Grep of `<part-name>`), none containing "chord", so old and new rules agree unless visibility
  (`Staff::visible` old, `Staff::show` new) differs on a chorale, which is not read. **Proof that reaches the
  changed behavior:** `tools/test_batch_analyze_B1.py` (a "Harpsichord" part analyzed, a "Chord Track" part
  excluded).

### 5. 28b050e76d (B1): never drop data silently
- `regionsInNoMeasure` counter in `analyzeScore`: declaration and final test **RUN, no output**; the increment and
  the stderr line run only for a region in no measure (none known; comment in the diff). R's command keeps each
  run's stderr in `<out>/_stderr/<stem>.txt`, where that line would show; the comparison script does not compare
  stderr.
- `writeKeyCandidateDump` stub: **NOT RUN** (`--dump-key-candidates`). `writeDiagnosticJson` per-occurrence blocks:
  **NOT RUN** (`--diagnose-measures`). Help text: **NOT RUN**. **Proof:** `test_batch_analyze_B1.py`
  (`check_repeated_measure_number`, `check_single_measure_number`, `check_key_candidates_missing_tick`).

### 6. 19bc455a36 (B2): shared helpers in the per-slice dumps
- Every changed line: **NOT RUN**. `sliceStartPosition` in `runKeyModeDecode` (`--decode-keymode`),
  `runChordDecode` (`--decode-chords`) and `runFullSpine` (`--dump-fullspine`); `candidateChordSymbol` in
  `runChordDecode` and `runFullSpine`; the reach-back settings left to `ReachBackOptions`' defaults in
  `runReachBackAB` (`--reachback-ab`; the defaults at bb9bb1dae7 are `maxReachSteps = 8`, `incrementTicks = 0`,
  `minOpeningConfidence = 0.0`, `regionanalyzer.h:102,108,119`, the values the removed lines typed); the phrase
  profile read once and the score reads moved before the legacy wall-time call in `runFullSpine`.
- **Proof that reaches them:** `tools/test_batch_analyze_B3.py` runs `--decode-keymode` and
  `tools/test_batch_analyze_B5.py` runs `--dump-fullspine` (relations between dumps of one binary, not
  before/after); nothing runs `--decode-chords` or `--reachback-ab` in a test. The flags that give a before/after
  proof on the 20 chorales: `--decode-keymode`, `--decode-chords` (no timing field), `--dump-fullspine` (remove
  `wallTimeLegacyMs`, `wallTimeDecodeMs`; `run_bach_preset.py --dump-fullspine` drives it), `--reachback-ab` (remove
  its `offMs`, `onMs`).

### 7. 54cdc0575d (B5): `--dump-param-defaults`, θ through `--param-override`
- The option-loop branch, the `--dump-param-defaults` refusal block (false), `inputPath.empty() &&
  !dumpParamDefaults`, the final `if (dumpParamDefaults)` (false): **RUN, no output**.
- `registerFullSpineOverrideBar()` (registers four doubles) and the four static initializers: **RUN, no output**:
  the registry is enumerated only by `registeredGlobalNames()`, whose one caller is `paramDefaultsJson`
  (`git grep` at bb9bb1dae7 finds no caller under `src/` outside tests), and written only by `--param-override`.
- `getPrefsField`, `paramDefaultsJson`: **NOT RUN** (`--dump-param-defaults`). θ read in `runFullSpine`
  (`modulationParams`, `resolverParams`, `kImpassableOverrideBar`): **NOT RUN** (`--dump-fullspine`, with or without
  `--param-override`/`--fullspine-no-override`). **Proof:** `test_batch_analyze_B5.py` `check_param_defaults`,
  `check_theta_override` (θ at its reported defaults gives the plain fullspine dump; same binary). A before/after
  proof of the default fullspine dump: `--dump-fullspine` old against start build, wall times removed.

### 8. 480ea71a76 (B5): fire trace and dump manifest
- The two option-loop branches, the refusal checks for `--fullspine-fire-trace` and `--dump-manifest` (false), the
  `stampedDump` lambda's definition: **RUN, no output**.
- `runFullSpine`'s refactor of `finalReadingOf` / `unitHasChord` / `unitOpenMark` into `readingIn` / `hasChordIn` /
  `openMarkIn`, and the per-modulation loop now indexed: **NOT RUN** here, but run by **every** `--dump-fullspine`,
  trace or not. The trace itself: `--dump-fullspine --fullspine-fire-trace`. `dumpManifestJson`,
  `withDumpManifest` and the `stampedDump` calls (identity without `--dump-manifest`): `--dump-param-defaults`,
  `--dump-vl`, `--dump-fullspine`, `--dump-region-keymargin`, `--dump-fanout`, `--dump-joint-probe`.
  **Proof:** `test_batch_analyze_B5.py` `check_fire_trace`, `check_modulation_override_decision`,
  `check_dump_manifest` (same-binary relations). Before/after: `--dump-fullspine` (wall times removed),
  `--dump-vl`, `--dump-region-keymargin`, `--dump-fanout`, `--dump-joint-probe`, old against start build.

### 9. a83614ca86 (B5): the joint arm's key menu in `--dump-joint-probe`
- The option-loop branch and the refusal check (false): **RUN, no output**. The new include: compile only.
- `runJointProbe`'s `emitJointKeyMenu` (default false: `produceNotationRecord` not called; the closing bytes are
  written in two pieces that equal the old `"\n  ]" + "\n}\n"`): **NOT RUN** (`--dump-joint-probe`, menu with
  `--joint-probe-key-menu`). **Proof:** `test_batch_analyze_B5.py` `check_joint_key_menu` (plain vs menu, same
  binary). Before/after: `--dump-joint-probe` old against start build.

## Summary

| Commit | RUNS (reaches R's output) | RUN, no output | NOT RUN: reached by |
|---|---|---|---|
| f12bf6efc3 B1 | - | - | `--help` (no test) |
| c882f2a785 B1 | cap 3; `cadenceRegionInputs` + the 3 writers; L5 inline numeral | - | `--dump-key-candidates`, `--diagnose-measures` (B1 test), `--dump-region-keymargin` (B5 test), `--section-level` |
| 7adf257ca0 B1 | - | - | `--diagnose-measures` (B1 test runs it, does not read the labels) |
| bc2f85900b B1 | staff rule (no change possible on SATB parts) | - | B1 test (Harpsichord, Chord Track) |
| 28b050e76d B1 | - | no-measure counter (stderr only) | `--dump-key-candidates`, `--diagnose-measures` (B1 test) |
| 19bc455a36 B2 | - | - | `--decode-keymode` (B3 test), `--decode-chords` (none), `--reachback-ab` (none), `--dump-fullspine` (B5 test) |
| 54cdc0575d B5 | - | option branch, guards, θ registration | `--dump-param-defaults`, `--dump-fullspine` [+ `--param-override`] (B5 test) |
| 480ea71a76 B5 | - | option branches, refusals, lambda definition | `--dump-fullspine` [+ `--fullspine-fire-trace`], `--dump-manifest` with the six dumps (B5 test) |
| a83614ca86 B5 | - | option branch, refusal | `--dump-joint-probe` [+ `--joint-probe-key-menu`] (B5 test) |

**What R's command adds to rule 13's other passes:** of the nine commits' lines, the only output-bearing lines that
the Baroque legacy pass does not already run are c882f2a785's `cadenceRegionInputs` with its three callers and its
L5 inline-numeral change. Everything B2 changed, and every output-bearing line of B5, is outside R's command; the
B1/B5 tests check behavior within one binary, and **no existing proof compares the old and the new outputs of
`--dump-fullspine`, `--decode-keymode`, `--decode-chords`, `--reachback-ab`, `--diagnose-measures`,
`--dump-key-candidates`, `--dump-region-keymargin`, `--dump-vl`, `--dump-fanout` or `--dump-joint-probe`**. Rule 12
already names `--dump-fullspine`'s removals; act 5's two builds could run those flags on the 20 chorales at no
extra build cost (the old-state and start builds exist), if the session chooses.

Name correction against my prediction: the reach-back flag is `--reachback-ab` (`batch_analyze.cpp:5796`), not
`--reach-back-ab`.
