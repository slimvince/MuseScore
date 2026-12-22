# Piece D, run 4: prediction (#17b), written before any change or measurement, 2026-12-22

The landing (`9f66c4c228`) has no change under `tools/` or `src/` since run 3's D base (`58412e001f`):
`git diff --stat 58412e001f 9f66c4c228 -- tools src` prints nothing. Run 3's held patch therefore applies as it
was measured, and the data it reads is the same unless the main tree's corpus changed (first check 8 settles that).

## What D changes (planned)

1. Apply `records/cc/reports/run3_wir/D_held.patch` unchanged: `tools/dcml_parser.py` (`wir_transposed_pc`),
   `tools/cc_layer3_keymode_baseline.py`, `tools/cc_layer4_chord_baseline.py`, `tools/compare_when_in_rome.py`,
   `tools/compare_bach_wir.py` (the one line, `parse_analysis(analysis_path, stem)`), the new
   `tools/tests/test_wir_transposed_pc.py` (10 tests).
2. A new test file `tools/tests/test_compare_bach_wir_stem.py`: a temporary When in Rome folder
   (`Corpus/Early_Choral/Bach,_Johann_Sebastian/Chorales/<folder>/{remote.json, analysis.txt}`) mapped to
   `bwv115.6` (committed offset +4) and to `bwv66.6` (no offset), with a one-region `*.ours.json` each, run through
   `compare_bach_wir.compare_file`. Expected: with the line as patched, the transposed stem's root agrees (our root is
   the When in Rome root moved by +4) and the untransposed control agrees; with the line reverted to
   `parse_analysis(analysis_path)`, the transposed stem's test fails (agree 0, disagree 1) and the control still passes.

## Expected effect (quantitative)

- **a8:** no output file changes (every a8 output byte-identical to `G0/a8_start`): D touches nothing a8 reads.
- **Python suite:** `tools/tests` start count (184) + 10 (`test_wir_transposed_pc`) + the new call test file's tests
  (planned 3); `test_dcml_parser.py` 4, unchanged. In the worktree only, the known
  `test_metric_scripts…test_main_validates_manifest_then_runs` error (CRLF fixture), not in the main tree.
- **Only the 12 transposed chorales move**, in each of the three side reports; every other stem's figures identical,
  key counts unchanged (layer 3 652, layer 4 652, `compare_bach_wir` 352, as run 3).
- **Magnitudes: exactly run 3's figures** (same code, same data):
  - `compare_bach_wir.py`: root agree 9,596 → 9,965 of 18,356 (+369); total, matched, no-match unchanged.
  - `cc_layer3_keymode_baseline.py` (Increment B, baroque and jazz, with the decoder): `all` split unambiguous full
    match 6,022 → 6,248 of 7,486; `unamb_full + amb_top1` +405 per preset on the per-region baseline; decoder lines
    +606 (baroque), +594 (jazz); `stable`, `concur`, `unamb` unchanged.
  - `cc_layer4_chord_baseline.py`: test split per-region baseline root 2,305 → 2,373 of 3,056; per-stem root matches
    on the 12 stems as run 3's `D_per_stem_cmp.txt` (sum +433 per preset on all stems); membership `nct_tp` and
    `ct_fn` move on the test split as run 3 saw (1,565 → 1,542 and 1,538 → 1,561).
  - Per stem: the moved keys and deltas equal `records/cc/reports/run3_wir/D_per_stem_cmp.txt` line for line.
- **`compare_when_in_rome.py`'s own full run, alone:** byte-identical before and after (no Bach chorale is in its
  index; the parameter defaults to no stem).
