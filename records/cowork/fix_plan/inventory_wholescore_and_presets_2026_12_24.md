# Inventory: whole-score work, and Jazz / Baroque / Default as presets (read only, origin/master 348b9482ba)

Written 2026-12-24 by Cowork from two read-only sweeps of the repository (`git show` / `git grep` at origin/master),
checked against the code at the lines cited. Nothing was changed or deleted. "(inferred)" = read from the code, not run.

## Part 1. Whole-score work

**Rule (Vincent, 22 Dec and 24 Dec 20:08 "total eradication"):** no decode, note collection, fact building, meter grid or
bar search over the whole score unless the whole score is explicitly asked for (select-all, the batch tool's corpus run,
the gate).

**Two building blocks walk the whole score even when given a span** — these are the root of it:
- `NoteModel::rebuildForLoadedSpan` (`notemodel/note_model.cpp:163-217`, walk at :215-217) walks every segment from the
  first measure, then keeps the span ("Interim Phase-1a: re-walk the whole score"). So `NoteModel::build(sc)`,
  `build(sc, a, b)` and `extend()` all walk the whole score.
- `buildAdapterFacts` (`joint/jointfactadapter.cpp:338`) has no span: whole-score notes (:403), meter scan of every
  measure (`buildGrid` :130-182; `buildEventMeasMap` :239-252), tick-0 key signature.

### 1A. Bounded path of the new analysis (all → run 11, first piece)
| Place | Whole-score work | Fix |
|---|---|---|
| `jointfactadapter.cpp:338-500` buildAdapterFacts; :130-182 buildGrid; :239-252 buildEventMeasMap | facts, grid, bar map over the whole score | take a span (+ the bar before); grid by the meter in force at the span; bar map over the span's bars |
| `note_model.cpp:163-217` | note walk from the first measure | walk only the span's measures |
| `jointnotationproducer.cpp:94-119` produceNotationRecord(span) | whole facts, then cut out the span | facts of the span only |
| `jointboundedspan.cpp:317-326` produceBoundedNotationRecord | whole facts once per call, and again at every growth step | per step, facts of that step's span only |
| `jointboundedspan.cpp:85-164` eventBars / eventRangeOfBars / growthSpan | bar search over every event; fallback at :133-135 returns ALL events (inferred: silent whole score) | search outward from the selection; no all-events fallback |
| `jointboundedspan.cpp:37-63` recordOfSelection → computeModalReading(whole) | scans all notes | use the analyzed span |
| `sectionrecordadapter.cpp:327` | NoteModel::build(sc) whole on every record-arm range action | build over the range (needed by B3's callers) |
Note: produceBoundedNotationRecord has no caller in MuseScore yet (only the batch tool's `--span-study` and tests).

### 1B. MuseScore's own actions (→ with the held MuseScore change B3, after the click measurement)
All still decode the whole score: status bar and context menu (`notationcomposingbridge.cpp:695-745`, cached until an
edit, fresh during an open command), Tune as, chord-symbol / Roman / Nashville annotation (:1639-1640, plus a fixed
look-ahead), Tune selection (`notationtuningbridge.cpp:828`), chord track (`notationimplodebridge.cpp:1421`), and the
whole-score fallback when nothing is selected (`notationinteraction.cpp:8769-8772`, :8806-8809; greying ruled 23 Dec).
Also on both arms: the chord track builds a whole-score note model once per chord onset
(`regiontonecollector.cpp:396-409` via `implodebridge.cpp:642`, inferred N walks per action).

### 1C. Older analysis (reached when the new analysis is switched off, and in shared helpers) (→ with B3, or retired)
`regionanalyzer.cpp:591-638` (whole note model + whole key decode for any window), `keyresolver.cpp:107-190`
(pitch histogram over every segment when the key signature declares a mode), `sectionanalyzer.cpp:217`,
`phraseboundaryview.cpp:98-293` (default off), `regiontoneprimitives.cpp:91-99`, `bridgehelpers.cpp:231-243`,
the legacy note-seam window loop (`notationcomposingbridge.cpp:530-575`, each step whole). Test-only: `chordslicedecoder.cpp:1319`,
`textureclassifier.cpp:140`.

### 1D. Tests
Explicit whole-score by construction (the score is a small fixture, or the test is a whole-piece parity oracle): decoder,
emission, modal, note-model, slicer tests — allowed. Tests of MuseScore's seams that decode the whole score but check
only 16 measures (`pipeline_snapshot_tests.cpp`), tuning and chord-track tests over `[0, endTick)`, and the tests that
pin the whole-score cache — rewritten to passages with B3. The span tests that assert "0 whole produces" count only
decodes, not collection (that is how this got through): the run 11 guard test counts measures touched.

### 1E. Tools and measurements
Explicit whole-score corpus runs (allowed): `batch_analyze --joint-inference` (the gate), the legacy default mode, the
dump and probe modes, and the Python launchers and whole-piece decoders. Not allowed and fixed by 1A: `--span-study`
"product" mode re-reads whole facts per step. `--span-study` "growth" decodes the whole score as its reference by
design (a measurement asking for it explicitly).

## Part 2. Jazz, Baroque and Default

**Order (Vincent 24 Dec 20:08, 20:10, 20:11):** remove Jazz totally; no testing, measuring or evaluating against Jazz or
Baroque presets — work by idiom; translate preset-based work to idiom settings where possible, keep unvalidated values
marked unvalidated, delete nothing useful before it is translated or listed for Vincent.

**What a user sees:** only the "Jazz" button among the key/mode preferences (Standard, Jazz, Modal, Baroque,
Contemporary: `ComposingAnalysisSection.qml:352`). These priors feed the older analysis's key/mode reading
(D-345, legacy); whether they reach any reading shown today with the new analysis on is unverified. Chord-symbol
spelling has no Jazz branch. The new analysis ignores presets (D-003).

**The "Jazz corpus" is not jazz:** it is the 352 Bach chorales run with `--preset Jazz` into the git-ignored
`tools/corpus/jazz/`. The gate's Jazz, Baroque and Default columns are identical (86.61 / 72.55 / 56.44 / 82.56,
1,007,640, 3,100 runs) because the new analysis ignores the preset.

| Item | Where | Removed / replaced | Depends on it | User sees a change? | Decision | Idiom translation |
|---|---|---|---|---|---|---|
| Jazz key/mode priors (21 values) | `modepriorpresets.cpp:41-63,137`; button `ComposingAnalysisSection.qml:352` | Jazz entry and button | settings, batch `applyPreset`, `run_bach_preset.PRESET_CHOICES` (test compares them), `modepriorpresets_tests` | yes, the button; settings already holding Jazz values need a migration | D-345 (legacy), D-497, OI-346 | Not translatable as established: hand-set, never validated (D-497). In kind they point at idioms 4 (triadic modal) and 5 (chromatic coloristic); list as unvalidated |
| Standard, Modal, Baroque, Contemporary priors | same file | not ordered removed; they are user settings of the older analysis | as above | no | D-345 | Baroque (major/minor favoured) fits idioms 1–2 in kind; all hand-set, unvalidated; list for the idiom thread |
| Jazz chord settings in the batch tool (extension threshold 0.12, inversion bonuses, kWStepIn 0.10) | `batch_analyze.cpp:7330-7339` | the branch | `param_manifest.json`, `stage5_fit_driver.py` per-preset values, docs | no (tool only, never in MuseScore) | D-497, OI-346 | Not translatable: unvalidated; list |
| Baroque / Default chord settings in the batch tool | `batch_analyze.cpp:7340-7347` | the preset keys become one idiom setting | gate, fitter fixtures | no | D-293 ("the Bach fit is an idiom fit delivered through two carriers") | Translatable: the Bach-fitted values are the common-practice idiom's (evidence: fitted on the chorales, D-293, D-422); which of idioms 1–2 exactly is for the idiom thread |
| Gate preset axis | `a8_rebaseline_measure.py:77` PRESETS; imported by `robust_stop_diff`, `robust_stop_restamp`, `classify_key_disagreement`, `measure_joint_probe`; `tools/robust_stop/` jazz files, summary and manifest blocks; their tests | one preset-free measurement; summary/manifest re-stamped (derived, never hand-edited); tests updated | block (A) of the gate policy (pinned instrument: change recorded) | no figure changes | D-003; 23 Dec Q3 (measure once with the gate rewrite) | Joint arm: no translation needed (preset-independent) |
| Corpus folders `tools/corpus/{baroque,jazz,default}` | git-ignored, on Vincent's PC | one folder | `run_bach_preset.py` | no | — | — |
| Jazz smoke test, catalog test under Jazz settings | `test_batch_analyze_regressions.py` regression 4 + `jazz_smoke_test.mscx`; `chordanalyzer_musicxml_tests.cpp` (`kJazzPrefs`, baseline 4) and `chord_mismatch_report.txt` | smoke test removed; catalog test kept under default settings and re-pinned (the catalog is shared chord vocabulary) | golden report changes | no | — | catalog: shared vocabulary, keep |
| Legacy tests that use Jazz as a label only | launcher, calibration, theta, oracle tests | label swapped | — | no | — | — |
| Measurement and one-shot scripts listing Jazz | ~30 under `tools/` (list in the sweep) | Jazz entries removed or scripts archived; some read Jazz baselines and would fail (inferred) | — | no | — | historical figures: keep as records |
| Older analysis's preset reads | mode priors and chord settings | stays until that analysis is retired (retirement map); tested under one fixed setting | — | no | D-345, D-324 (some post-scoring rules kept only for Jazz firings become retirement candidates, inferred) | — |
| Documents | gate policy blocks (A)–(C), BUILD_AND_TEST.md, ARCHITECTURE.md (§4.6 Jazz row, which does not match the code; §6.6), docs/*, cowork_* design docs, D-003/D-345/D-497 wording, OI-7 (de-scope branch), OI-20 (retires with the Jazz pass), OI-346 (Jazz half moot), OI-174/152/112/312 notes | amend; history kept as history | — | no | D-497 amendment needs Vincent | — |
| KEEP (outside the order) | progression vocabulary (`harmonicvocabulary.cpp` jazz reharmonisation entries, idiom 5), "jazz minor" scale name, upstream MuseScore chord-symbol appearance and MuseJazz font, research and corpus records, D-422/D-500 deferred jazz-idiom plan, the ~47 real jazz scores in `tools/extra scores/` (their `"preset": "Jazz"` field goes; whether the scores stay is Vincent's call) | — | — | — | D-422, D-500 | — |

## Where each removal goes
- **Run 11:** Part 1A, with the guard test (no measure touched beyond the span plus one bar before), shown to fail on
  today's code. Run 11's own proofs use **one preset-free measurement** of the new analysis (one `--joint-inference`
  pass; the preset label is irrelevant to it, D-003). No preset file, folder or column is deleted.
- **After Vincent has seen Part 2 (proposed: the gate rewrite / second re-baseline):** the gate's preset axis, corpus
  folders, Jazz entry and button (with settings migration), the batch tool's Jazz branch, tests and scripts, documents,
  and the open-items changes; untranslatable values listed as unvalidated, translatable ones moved to idiom settings.
- **With B3 (after the click measurement):** Part 1B, 1C's shared helpers, 1D's seam tests.
- **Older analysis:** at its retirement.

## Uncertainties
1. Whether the key/mode priors (and so the Jazz button) reach any reading MuseScore shows today with the new analysis on.
2. How MuseScore treats stored Jazz priors once the button is gone.
3. Which post-scoring rules of the older analysis are kept only because they fire under Jazz.
4. Whether music21's split-bar bar numbering (OI-408) lets a bounded read give identical facts (run 11 stops and reports if not).
5. The idiom mapping of Baroque/Default values (idiom 1, 2 or both) belongs to the idiom thread.
