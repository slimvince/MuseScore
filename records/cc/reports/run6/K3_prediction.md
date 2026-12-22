# K3 prediction (#17b), written before any change

Piece K3, run 6. Landing f2a87b67e19bff8a4795b5654c365bb6e9a02bae. Files: `tools/characterise_bir_false.py`,
`tools/compare_gatej.py`, `tools/analyze_inversion_errors.py`, `tools/music21_batch.py`, and new test files under
`tools/tests/`.

**a8 in general.** a8 (`tools/a8_rebaseline_measure.py`) imports only `characterise_bir_false` of these files, and
reads from it `validate_corpus_dir`, `CorpusValidationError`, `ARM_JOINT` and `ARM_LEGACY` (git grep `cbf\.`). None of
the four changes what `validate_corpus_dir` accepts or refuses, nor the value of those names. **Expected: a8
byte-identical, the diff `(+0 / -0)` on every preset, for every K3 patch.** No `.ours.json`, no `.music21.json`, no
committed record is written by any K3 command.

## Planned patches

- **K3-1 `tools/music21_batch.py`** (+ new test file). Expected figure effect: none. The file writes `.music21.json`
  (music21's analysis); no K3 command runs it on the corpus. On a successful run under the pinned music21 9.9.1 the
  bytes it would write are unchanged (the removed `_QUALITY_MAP` entries are never reached under 9.9.1: `Chord.quality`
  returns only major/minor/diminished/augmented/other, read in the installed source). Only a failure path adds a field
  (`keyError`, `romanNumeralErrors`) or removes a stale file.
- **K3-2 `tools/characterise_bir_false.py`** (+ new test file). Expected figure effect: none on a8. The tool's own
  counts (cases, delta histogram) unchanged: the annotation root now taken from When in Rome is equal to music21's
  under the filter (`music21_dcml_agree`). What changes: wording; music21's label printed as music21's and the
  annotation's label as the annotation's; `main` refuses a corpus whose recorded arm is not `--expect-arm` (default
  `legacy`), so `characterise_bir_false.py --corpus-dir tools/corpus/baroque` (joint arm) is now refused unless
  `--expect-arm joint|any` is passed. No recorded figure moves (the batch stop is retired; its frozen history is in
  `tools/robust_stop/`, not regenerated).
- **K3-3 `tools/analyze_inversion_errors.py`** (+ new test file). Expected figure effect: none on a8. The three-way
  counts ("Three-way music21_dcml_agree ...", the BIR=true / BIR=false split, BUILD_AND_TEST.md's headline pair) are
  unchanged on every corpus. What moves, in this tool's own printed sections only: on a joint-arm corpus (no
  `chordScoreMargin`, empty alternatives) the margin distribution, fix-design summary and blocker analysis now say the
  margin is absent instead of printing every case as margin 0.0 (today: 100 % under 0.25, Blocker C = all); on a
  legacy-arm corpus whose alternatives carry symbols `_infer_quality` misread (mMaj7, sus, +/#5, 9/11/13, m9b5), the
  "Has clean triad/7th alt" count, the top alternative qualities and Blockers A/C may move (direction: clean-alt count
  down or equal, since misread non-clean symbols stop counting as clean; seventh-family extended chords (9/11/13) that
  fell to Major now count as their seventh family, still clean). With no three-way case the tool no longer analyzes
  the two-way set as errors. I will measure the tool before and after on `tools/corpus/baroque` (joint) and one legacy
  corpus, read-only.
- **K3-4 delete `tools/compare_gatej.py`** (last). Expected figure effect: none (no reader; it globs the empty flat
  `tools/corpus/*.ours.json`, so it measures nothing at HEAD).

## Per row

| id | what I will do | a8 / other figure |
|---|---|---|
| F-7.2-8 | aie: remove the fallback that analyzes the two-way set (disagreement with music21 alone) as errors; with no three-way case, say so and stop | aie's detailed sections only when no WiR coverage; a8 none |
| F-7.2-9 | already fixed at HEAD (load_wir_regions, run 2 G1a 3746d648e7): `already-fixed` | none |
| F-7.2-11 | aie: `_infer_quality` read to the formatter's vocabulary (mMaj7, sus, +/#5, half-diminished 9/11, 9/11/13 families) | aie Q2/blocker on legacy corpora with alternatives; a8 none |
| F-7.6-9 | retire `compare_gatej.py` (K3-4); its two baselines stay (committed records) | none |
| F-7.7-10 | cbf: lower-bound wording for the music21-filtered count; the pinned word "genuine" in `TOTAL genuine BIR=false` stays (test_metric_scripts.py:519,545 pins it, rule 1) -> `held` for that word | none |
| F-7.7-11 | cbf: the two error messages name the `.music21.json` as music21's analysis, not ground truth | none |
| F-7.7-12 | cbf: print music21's label as music21's and the When in Rome label as the annotation's; annotation root from WiR | none (values equal under the filter) |
| F-7.13-1 | m21b: wording (music21's analysis, not ground truth); the version-pin claim made true at the library entry points run_validation calls (`process_chorale`, `run_batch`) | none |
| F-7.13-2 | fix lies in `oracle_root_metric.py` (K7's): `held` | none |
| F-7.14-6 | fix lies in `run_bach_preset.py` / `run_validation.py` (K7's): `held` | none |
| F-7.14-8 | fix lies in `run_validation.py` (K7's): `held` | none |
| F-7.17-2 | parts in `compare_analyses.py` (K2's) and the pinned test string: `held`; cbf's unpinned wording done in K3-2 | none |
| F-7.17-3 | fix lies in `oracle_root_metric.py` (K7's): `held` | none |
| F-7.S-1 | aie and cbf wording done (K3-3, K3-2); rest in compare_analyses (K2), oracle_root_metric / run_validation (K7), a8 (K8): `held` | none |
| H-7.13-4 | m21b: the failure branch removes a stale `.music21.json` left by an earlier run, and the comment names both false-negative paths (the consumer-side silent skip in oracle_root_metric is K7's) | none |
| H-7.13-5 | m21b: key-analysis and per-chord Roman-numeral failures printed and counted (fields only on failure) | none |
| H-7.13-6 | m21b: `_QUALITY_MAP` states music21 9.9.1's real vocabulary; dead entries removed (byte-neutral). Writing a half-diminished seventh as HalfDiminished would change music21's files on regeneration (a re-baseline, OI-130): `held` for that | none |
| H-7.13-8 | m21b: one reject-reason function; `_is_bach_chorale` reads it (#6) | none |
| H-7.13-9 | m21b: the extension lists named once | none |
| H-7.2-11 | the copy lies in `analyze_bir_true_iter19.py` (no piece's file): `held` | none |
| H-7.2-13 | aie: a missing chordScoreMargin is counted and reported, not folded into 0.0; the arm recorded is printed | aie Q1/summary/blocker on joint corpora |
| H-7.2-15 | aie: a WiR load failure is printed and counted | none (no failure on the corpus expected) |
| H-7.2-16 | aie: skipped counts printed; a load failure counted apart from an empty piece | none |
| H-7.2-17 | aie: a normal parser (help, unknown option refused) | none |
| H-7.2-19 | aie: noteCount groups labeled by what they count (pitch classes), not "arpeggio artifact" / "genuine chord" | none (counts unchanged) |
| H-7.2-20 | aie: the comment names that the cut-points count the "margin < x and noteCount >= 3" lines; the lines say what they count, not "Targetable" | none |
| H-7.2-23..32, H-7.C1-2 | aie: the stamp "ESTABLISHED (OI-133(c), #19)" removed from report bucket edges; edges named once, labeled as a presentation choice, derivation not recorded | none (same edges, same output numbers) |
| H-7.6-58 | `tools/bir_false_baseline.json` is a committed record: `held` (record) | none |
| H-7.7-33 | cbf: MANIFEST_NAME and the ARM_ names imported from run_bach_preset; MANIFEST_SCHEMA_WITH_ARM kept as the historical first arm schema (2), its "kept in sync" comment corrected | none |
| H-7.7-36 | the copy lies in `a8_rebaseline_measure.batch_gate_cases` (K8's): `held` | none |
| H-7.7-38 | cbf: `main` passes `--expect-arm` (default legacy, the arm of the case-identity sets per BUILD_AND_TEST.md) | none recorded; the documented command on the joint corpus is now refused |
