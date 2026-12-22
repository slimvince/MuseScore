# Piece L — prediction (#17b), written before any change

Base: the W tree `639d8502619140a1343006438cfbe5c8d59cc875` (run 4's `W.patch` applied with `git apply --3way` on the
landing `38ffc3b57799fa996ba97183bae2bbb2de1a96aa` in the worktree).

## Item 1 — `tools/cc_layer3_keymode_baseline.py`, the skip said aloud

- Change: `b_score_corpus`'s `except Exception: continue` (near line 535) writes one stderr line per skipped chorale naming
  the stem, the folder, the exception's type and message; `increment_b_main` writes one stderr line at the end of the run
  with the number of chorales skipped this way. `b_score_corpus`'s return value and `meta` (and so the `--json` dump) are
  unchanged; stdout is unchanged.
- The default run in the main tree (`python tools/cc_layer3_keymode_baseline.py`, presets baroque and jazz, no decoder
  folder), before (at T's commit) and after (with L applied):
  - **stdout: byte-identical** (after CRLF→LF), apart from the `[wrote] <path>` line when `--json` is given to two
    different paths (that line differs only by the folder name); the JSON files are identical.
  - **stderr: after = before + exactly one line**, the end-of-run count, reading **0** chorales skipped. **No per-stem
    skip line** (0 fire): every one of the 316 placed stems loads without raising (run 4's a8 placed all of them and ran
    to exit 0 on the same scores folder), the ten left-out stems return `[]` without raising, and the stems with no When
    in Rome file are skipped earlier by `find_wir_file` (not by the `except`). The existing `dcml_parser` atexit line
    naming the left-out stems appears in both runs, unchanged.
- If the run raises for any chorale the per-stem lines name it and the count is > 0: that would be a surprise (STOP for L).

## Item 2 — the new tests that reach the three calls (new file `tools/tests/test_layer3_layer4_wir_calls.py`)

Fixture made in the test (temporary When in Rome tree; the committed one-bar score fixture
`tools/tests/fixtures/wir_placement/probe_one_bar_4_4.xml` given to W's loader through `find_score_file`, as
`test_metric_scripts.py` does); stem `bwv115.6` (committed offset +4: Eb in the file, G in our score) and `bwv66.6`
(offset 0) as the control.

- On the W state every new test passes.
- Mutant at layer 3 line 534 (`load_wir_regions` → `parse_rntxt_file(wir_path)`, the raw parse): the layer 3 test
  FAILS (the local key read Eb major against music21's moved G major: concurrence 0, unambiguous 0, where 1 is expected).
- Mutant at layer 3 line 540 (back to `m21_local_index(wir_path)`, the pre-D call): the test ERRORS (`TypeError`,
  missing `stem`); and a call that reads the file untransposed (stem not passed through) FAILS (concurrence 0).
- Mutant at layer 4 line 239 (back to `m21_chordtone_index(wir_path)`): the test ERRORS (`TypeError`); an untransposed
  read FAILS (root match 0 of 1; chord tones 1 of 3 instead of 3 of 3).
- Item 1's tests: a raising loader makes stderr name the stem and the exception type and message, the chorale is not
  covered, and the end-of-run line counts 1.

## Item 3 — `tools/joint_estimator/gen_fold_assignment.py`

- A stem on `dcml_parser.wir_left_out_stems()` with a When in Rome file is counted in its own `wir_left_out` count with
  the stems listed (`wir_left_out_stems`), not in `wir_parse_fail`; the coverage stop compares covered + left out with
  `EXPECTED_COVERAGE` (326, unchanged). The committed `fold_assignment.json` is NOT regenerated.
- On the real corpus (read-only check from the worktree with the paths pointed at the main tree's data, output only in my
  scratch folder, `enumerate_coverage` only): covered **316**, left out **10**, sum 326 → no STOP; `wir_parse_fail`
  **0**. Before the change (W state) the same check STOPs (covered 316 ≠ 326, the ten counted as `wir_parse_fail` 10).
- New test file `tools/tests/test_gen_fold_assignment_left_out.py`, stubbed loader: passes on the change; on the W state
  (without item 3) it fails.

## Suite

- `python -m unittest discover -s tools/tests -p "test_*.py"`: the W-state count + 9 new tests (6 in the calls file, 3 in
  the fold file), all passing; no existing test changes.
- No a8 code path is touched: `a8_rebaseline_measure.py`, `dcml_parser.py`, `compare_analyses.py`,
  `robust_stop_diff.py` are not in L's patch.
