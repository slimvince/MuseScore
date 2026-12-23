# P2 — prediction (written before any change; not edited afterwards)

Piece P2 of run 7: OI-387's remedy 2, "skip the decode when nothing is shown". Landing `002bda6af78dccbe13925a6bc26494ca8c3daff2`.
No worklist rows (the worklist has no `P2` piece); the item is OI-387 remedy 2.

## What the reading of the callers found (at the landing)

Callers of the whole-score record produce (`joint::produceNotationRecord(const Score*, ...)`):
1. `noteSeamRecord` (notationcomposingbridge.cpp), reached through `analyzeHarmonicContextAtTick` from
   - `harmonicAnnotation` (status bar; `notationaccessibility.cpp:204`): **decodes before it reads any display
     preference** (`analyzeNoteHarmonicContextDetails(note)` at line 956, preferences at 963, 970, 983-990). When the
     key is not shown and no chord line can be shown (`showKeyModeInStatusBar` off and, for chord lines, none of
     symbol/Roman/Nashville both analyzed and shown, or `analysisAlternatives() < 1`), the function returns `""`
     whatever the reading is. **This is the path P2 changes.**
   - the context menu (`notationcontextmenumodel.cpp`, `src/notationscene/`): `makeNoteItems` already returns before the
     decode when both `analyzeForChordSymbols` and `analyzeForChordFunction` are off; but `makeMeasureItems` (line 327-334)
     decodes for the first selected note with no such gate, and both paths decode when `analysisAlternatives() < 1`.
     **Outside P2's files** (`src/notation/internal/` only): held, with where the fix lies.
   - `applyTuningAtNote` ("Tune as") and `computeTieChainOffset` (legacy arm only): the result is used for tuning; the
     selected note is checked visible first; no path found where the decode runs and nothing is tuned that can be told
     without repeating the tuning loops. Not changed.
   - `addAnalyzedHarmonyToSelection`: chord-track staves are skipped before the decode; every `HarmonyType` value
     (STANDARD, ROMAN, NASHVILLE) uses the result. Not changed.
2. `addHarmonicAnnotationsToSelection` (notationcomposingbridge.cpp): returns before the decode when no write flag is
   set and when no staff is written. Not changed.
3. `populateChordTrack` (notationimplodebridge.cpp): always emits. Not changed.
4. `applyRegionTuning` (notationtuningbridge.cpp): the result is the tuning input. Not changed.

## What P2 will change

- `src/notation/internal/notationcomposingbridge.cpp`, `harmonicAnnotation`: read the display preferences first; when
  nothing can be shown, return `""` without calling `analyzeNoteHarmonicContextDetails` (no decode, no produce).
  Every other case runs exactly the code it ran before (the preference reads only move ahead of the decode; the decode
  changes no preference).
- `src/notation/internal/notationcomposingbridge.h`: the comment on `harmonicAnnotation` says so.
- New test file `src/notation/tests/notationnoteseam_skipdecode_tests.cpp` and its line in
  `src/notation/tests/CMakeLists.txt` after `notationnoteseam_recordcache_tests.cpp`:
  - nothing shown (three preference sets): `harmonicAnnotation` returns `""` and `notationRecordProduceCount()` does not
    rise. **On the code before: FAILS** (each call raises the count by 1).
  - something shown (key only; chord symbols only; Roman numerals only; Nashville numbers only): the count rises by
    exactly 1 on a cold cache, and the text is not empty. Passes before and after.
  - a shown result is unchanged by a skipped call: the status-bar text and the tuning of one note ("Tune as" path,
    `applyTuningAtNote`, just intonation) after a nothing-shown call equal those with no such call; both are printed
    (`[ NOTE     ]` lines, the tuning with 17 significant digits) so the session can compare the lines of the build
    before (act 7 step 2) with those after. Passes before and after.
  - a DISABLED timing test on a large score whose path is given by the environment variable `MS_P2_TIMING_SCORE`
    (skipped when unset).

## Expected effect on figures

- a8: **no figure moves** (no Python file is touched; a8 reads the committed corpus).
- Analysis outputs (`*.ours.json`, `corpus_manifest.json` less its run fields): **unchanged** (`batch_analyze` does not
  link or call `harmonicAnnotation`; the change is in the notation module's status-bar function only).
- Goldens (pipeline snapshots): **unchanged** (no snapshot test calls `harmonicAnnotation`).
- No other tool's recorded figure moves.
- Suite counts: `notation_tests` gains the new file's tests (3 enabled tests + 1 DISABLED); `composing_tests`,
  `pipeline_snapshot_tests` and the Python runs unchanged.
- Every status-bar text shown, every context-menu item, every tuning and every annotation: unchanged (byte-identical).
- Timing: the status bar with nothing shown goes from one whole-score decode on a cold cache (on Brandenburg 4 III,
  paste 2's 141.7 s; on K279-1 some seconds) to no decode (well under 1 ms). With something shown: unchanged.
