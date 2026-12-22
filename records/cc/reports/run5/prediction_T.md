# Piece T (fix plan run 5) — prediction, written before any change (#17b)

Base: the W tree `639d8502619140a1343006438cfbe5c8d59cc875` (run 4's W.patch applied with `--3way` on the landing
`38ffc3b577`), then run 3's T.patch applied on it (exit 0, its two files).

## Expected effect of my changes (beyond T.patch)

1. **Offsets file, bwv226.2's entry:** a new field `verification_on_new_placement_2026_12_22` beside
   `verification_by_preset` (which stays 0.792 on 77, the old placement, #12), per preset `Baroque`/`Jazz`/`Default`:
   `modal_offset` 3, `coverage_frac` 0.923, `n_aligned_regions` 78, and a `source` naming
   `records/cc/reports/run4_wir/T_coverage.json` (fix plan run 4).
   **Effect on grading: none.** `dcml_parser._load_transposition_offsets` reads only `offsets[stem]["offset"]`; the
   offset of bwv226.2 stays 3. No a8 figure, tick or `.ours.json` moves; a8 at T's state equals run 4's `a8_WT/`.
2. **Texts that still say 12:** `tools/dcml_parser.py` (the comment "12 of 326" → 13, "the 314 untouched pieces" →
   313, `load_wir_regions` docstring "the 12 transposed editions" → 13); `tools/robust_stop/README.md` line 42 only
   ("the 12 transposed stems" → 13; lines 13 and 58–59 stay as the 2026-07-12 record); the offsets file's `artifact`
   (T.patch already reads 13 — expected no further change there) and `independent_reverification` (T.patch's added
   sentence stays; at most a clause so the total reads 13, the 2026-07 "All 12 re-verified" kept as verified);
   `tools/tests/test_wir_transposed_pc.py` line 6 ("the 12 transposed" → 13). Comments, docstrings and JSON text only:
   **no behavior change**, no test outcome changes.
3. **`tools/robust_stop/manifest.json` `generated_by.offsets_file_sha256`:** `f1bc3e37…` → the sha256 of the new
   offsets file with CRLF→LF (the git blob content). Not equal to run 4's `9056ea…` (that was T.patch's file without
   item 1's field). Nothing else in the manifest changes; no tool reads this field for a decision
   (`git grep` finds it only in manifests), so `robust_stop_diff.py` (no flag) on `run4_wir/a8_P/` gives the same exit
   and verdict as before the change (expected exit 0, `OVERALL: PASS`, since a8_P is the reference state).

## Tests expected

- `tools/tests/test_wir_transposition_bwv226_2.py` (T's): 3 tests OK.
- W's tests (`test_wir_placement*.py`): OK, as in run 4 (29 at WT, with T's 3 counted there or apart).
- `tools/tests/test_wir_transposed_pc.py`: OK (only its docstring changes).
- Patch `--numstat` names: the offsets file, `dcml_parser.py`, `README.md`, `manifest.json`,
  `test_wir_transposed_pc.py`, and `test_wir_transposition_bwv226_2.py` (new) — six files, nothing else.

## Surprises that would be a STOP

- T.patch not applying on W; any test failing; the offsets loader reading a field other than `offset`;
  `robust_stop_diff.py` reading `offsets_file_sha256` for a verdict; a fourth place that says 12 in code that a test
  checks.
