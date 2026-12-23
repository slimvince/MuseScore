# B1 prediction (#17b) — written before any change, not edited afterwards

Piece B1, run 7. Base: the landing `002bda6af78dccbe13925a6bc26494ca8c3daff2`. Files: `tools/batch_analyze.cpp`
(lines up to about the audit's 2200) and a new `tools/test_batch_analyze_B1.py`. The shared regression script is
not edited.

## Facts gathered before writing (read-only probes with `<scratchpad>/bin/batch_analyze.exe`)

- Corpus scan (`scan_parts.py`): 352 `.xml` scores under `tools/corpus/`; part and instrument names are Soprano / Alto /
  Tenor / Bass, Instrument 1-4, MusicXML Default 1-4. No name contains "chord" in any case; no `staff-details
  print-object="no"`. So the tool's eligibility copy and the analysis' predicate agree on every corpus score.
- Fixtures (`probe_fixtures.py`, `probe_before/`): a one-part score named "Harpsichord" gives **0 regions** on the
  start binary (the tool's substring rule excludes its only staff); a Piano + "Chord Track" score gives 2 regions,
  roots 0 and 5, pitch-class sets 145 and 545 (the chord track excluded); a score numbered 1, 2, 1 gives three regions
  with measureNumber 1, 2, 1, and `--diagnose-measures 1` gives **one** block (the first measure);
  `--dump-key-candidates 0,99999` gives **one** entry and nothing for 99999.
- `--diagnose-measures 1..120` over all 352 scores (Baroque, `scan_oracle.py`, `scan_oracle2.py`): 4,940 blocks; 54
  blocks in 42 scores have an empty `oracle_top`, and **every one has no oracle cell at all** (no final winner, empty
  competition). No block has its oracle list emptied by a negative top cell (H-7.3-37's case is not observed).
- Pickups: a chorale with an anacrusis numbers the pickup and the first full bar both 1 in the tool's numbering (bwv227.7
  measure 1 diagnoses the one-note pickup region), so H-7.3-36's repeated number is live on the corpus.

## Per row: what changes, and what moves

Default output (`.ours.json`, legacy and joint arms) and every dump `run_bach_preset.py` can pass are predicted
**unchanged** for every patch below. a8 cannot move (it reads the committed corpus). No golden moves (no `src/`
change). No other tool's recorded figure moves.

| Row | Planned change | Moves |
|---|---|---|
| H-7.3-18 | comments and help text of the cadence-anchor, modulation and joint-key dumps name the path by which the detectors do feed the key: `--joint-key-wiring` → `applyJointKeyWiring` → `decideJointKey` → `detectLocalModulations` → `detectAuthenticCadences` | nothing (text) |
| H-7.3-13 | help text of `--dump-regions notation` states the tool registers no composing configuration, so the bridge uses its fallback priors and onset threshold and `--preset` does not reach it; the row stays `held` (the fix lies in registering the configuration, which moves the notation dump, or in the bridge API, `src/notation/`) | nothing (text) |
| H-7.2-39, H-7.3-25 | the inline-numeral baseline in `writeL5Json` calls the published `deriveBaseRomanNumeral` instead of retyping the context; the now unused `sparsechordrefinement.h` include goes | `--dump-l5` legacy output byte-identical (same computation) |
| H-7.3-10 (+ H-7.3-9, H-7.3-12 noted) | the two literal caps 3 become one named constant whose comment says the value is carried verbatim, unestablished, and changes the standard output's alternatives where the carry holds more; H-7.3-9 and H-7.3-12 stay `held` (establishing or changing the cap moves the standard output) | nothing |
| H-7.3-14 | `diagQualityName` removed; its uses read `qualityToString` (same table). `harmonicsegmenter.cpp`'s copy (anonymous namespace, `src/`) stays: `held` for that part | `--diagnose-measures` byte-identical |
| H-7.3-16 | `writeKeyCandidateDump`'s `PCNAME` table removed; it reads `diagPcName(pc, -1)` (the identical flat table), moved up to the formatting helpers. The formatter's own tables are in an anonymous namespace in `src/`: `held` for that part | `--dump-key-candidates` byte-identical |
| H-7.3-19 | the three tool copies of the "ends a phrase" test become one helper; the copy in `regionanalyzer.cpp` (`src/`) stays: `held` for that part | the three dumps byte-identical |
| H-7.3-29 | the dump's `uncertain` bar reads `keymodeseq::kDefaultKeyModeSequencePreferences.uncertainThreshold` (the decoder instance the region analyzer runs) instead of the literal 1.0; the Python copies are other files: `held` for that part | `--dump-region-keymargin` byte-identical (1.0) |
| H-7.3-33 | template labels keyed by interval content against `analysis::kTemplateIntervals`, with a compile-time check that every analyzer template has a word; the interval part of each label derived from the table | `--diagnose-measures` byte-identical (all 17 labels equal) |
| F-7.2-12, F-7.3-1 | the tool's `isChordTrackStaff` / `staffIsEligible` copies replaced by the analysis' `engravingbridge::staffIsEligible` at tick 0; the stale anchor comment corrected | corpus outputs unchanged (no corpus score differs under the two rules); **behavior change**: "Harpsichord" fixture 0 → 2 regions (test fails on the start binary, passes after) |
| H-7.3-11 | a count of regions that start in no measure, written to stderr when non-zero; the branch is unreachable for regions `analyzeRegions` returns (measures tile the timeline; `locateMeasureByTick` maps `endTick` to the last measure) | nothing on any input known |
| H-7.3-17 | a requested tick no region contains gets a stub entry (`tick`, `error`), as `--diagnose-measures` does for a missing measure | `--dump-key-candidates`: only where a tick is unmatched (fixture: 1 → 2 entries) |
| H-7.3-36 | every measure bearing the requested number is diagnosed, in score order; when more than one does, each block carries `occurrence` and `occurrences` | `--diagnose-measures`: only for repeated numbers (fixture: 1 → 2 blocks; corpus chorales with a pickup, measure 1) |
| H-7.3-37 | not changed: `held` — no input with a negative top oracle cell is known (0 of 4,940 corpus blocks), so no test can fail before | nothing |
| H-7.3-6 | `held`: the runner-up from the region analyzer's own ranking moves `keyModeRunnerUp` in the standard (legacy) output | nothing |
| H-7.3-20 | `held`: changing the "ends a phrase" premise moves the cadence, modulation and joint-key dumps and the wired pass, and belongs to L3's phrase reading (`src/`) | nothing |
| H-7.3-28 | `held`: the fix lies in the readers (`c1_reliability.py`, `calibration_fit.py`, `measure_joint_probe.py`) reading the published flag | nothing |
| H-7.3-31 | `held`: one bass-is-root rule moves the standard output's alternative `bassIsRoot` where an alternative has no identity bass | nothing |
| H-7.3-32 | `held`: the rule is `csfPitchClassName` in an anonymous namespace of `chordsymbolformatter.cpp`; the fix lies in `src/` (publishing it) | nothing |
| H-7.2-42 | `held`: the tool still needs the debug capture from `notationanalysisinternal.h`; the fix lies in that header's scope policy or a public seam (`src/notation/internal/`) | nothing |

## Quantitative predictions

- Act 7 step 4: Baroque, Jazz, Default joint passes, the legacy Baroque pass and every dump pass: **0 files differ**.
- `legacy_diag_compare.py` (before = start binary, after = the build of the stacked patches), Baroque, on 20 scores:
  `standard`, `section`, `notation`, `extras`, `keymargin`: **0 different**; `keycand`: **every score different** (the
  stub for tick 99999999); `diagnose`: different **exactly** on the scores with an anacrusis (repeated measure 1),
  equal on the others.
- `tools/test_batch_analyze_B1.py` on the start binary: **fails** (Harpsichord 0 regions; repeated-number 1 block;
  missing-tick 0 stubs); on the patched build: passes.
- Build: compiles with no new warning class (not verifiable here: pieces do not build).
