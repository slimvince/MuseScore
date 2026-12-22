# Reviewer 1, run 4: piece D (commit `9f4f6d5dac`, parent `9f66c4c228`), 2026-12-22T12:30+01:00

**What I read:**
- the commit (`show.txt`, `stat.txt`);
- the brief (`cc_instruction_fix_plan_run4_2026_12_22.md` §4, lines 320–333) and rules §1;
- run 3's `D_held.patch` and run 3's reviewer 1 (`run3_wir/review_V1_D.md`);
- the committed `compare_bach_wir.py` and `compare_when_in_rome.py` (`cbw.py`, `cwr.py`, taken from the commit), and `dcml_parser.py` lines 627–762;
- the session's evidence in `records/cc/reports/run4_wir/` (`prediction_D.md`, `D_test_mutant_line_reverted.txt`, `D_per_stem_cmp.txt`, `D_per_stem_cmp_vs_run3.txt`, `D_session/*_diff*.txt`, `tests_*_D.txt`).

**My own checks (all under `V1\`):**
- `cmp_patch.py D_held.patch d_minus_calltest.patch` → `cmp_out.txt`: `IDENTICAL`. This compares the commit minus the new call test with run 3's held patch, ignoring `index` lines and hunk line numbers.
- `extract.py` takes the `tools/` tree of a commit with `git archive`: `tree_D` (the commit), `tree_mut` (the commit with `compare_bach_wir.py:60` reverted by `mutate.py`), `tree_P` (the parent with the new call test copied in).
  - `run_D.txt`: 14/14 pass.
  - `run_mut.txt`: 2 of 14 fail, both in the new test.
  - `run_P.txt`: 2 of 4 fail.
- `git grep` over `src` and `tools` at the commit (outside `tools/audit`) → `callers.txt`.
- `hash.py` on `D_session/cwr_before|after.{txt,err}`: equal pairs. The `.txt` files have sha256 `ef29df5e…`, 3,812 bytes.

"Decides" below means a grading outcome: which regions match, which figures a script prints, which stems are graded.

## A. Does each change do what its brief says, and only that?

**A1. The six files of run 3's held patch are run 3's patch unchanged** (`tools/dcml_parser.py:714-721`,
`cc_layer3_keymode_baseline.py:37-41, 78, 322-347, 534, 540`, `cc_layer4_chord_baseline.py:46, 61-85, 239`,
`compare_when_in_rome.py:19, 87-118`, `compare_bach_wir.py:60`, `tools/tests/test_wir_transposed_pc.py`).
`cmp_out.txt` shows the commit, without the new call test, matches `D_held.patch` line for line. `prediction_D.md`
lines 3-5 record that `tools/` and `src/` did not change between run 3's base `58412e001f` and the landing. So run 3's
reviewer-1 reading of A1–A6 carries over unchanged. **Changes what the change decides, as the brief intends:** on the
12 transposed stems only, in layer 3, layer 4 and `compare_bach_wir`.

**A2. `compare_bach_wir.py:60`, `parse_analysis(analysis_path, stem)`: the one line the brief now allows (Q5 (a)).**
- The `stem` is the one line 42 derives for `find_wir_file` (line 43), so it is the offsets file's key.
- `callers.txt` shows that `compare_bach_wir.py:22` is the only importer of `parse_analysis` besides its own module, and
  the module's own call (`compare_when_in_rome.py:189`) still passes no stem.

**Changes what the change decides, as intended:** root agreement goes from 9,596 to 9,965 of 18,356
(`D_session/cbw_diff.txt` lines 5-10). Total, matched and no-match are unchanged.

**A3. `tools/tests/test_compare_bach_wir_stem.py` (new, 116 lines): what the brief asks, in a new file under `tools/tests/`.**
- It goes through `compare_bach_wir.compare_file` (line 341), the call site itself, not the reader.
- The fixture follows the layout `_build_wir_index` reads (`dcml_parser.py:634-653`): `remote.json` → `"music21"` list
  → the stem with `.mxl` dropped. That is test lines 304-308.
- Our side uses the fields `load_our_regions` reads (`compare_when_in_rome.py:126-137`): `rootPitchClass`,
  `measureNumber`, `beat`, `startTick`, `endTick`, `quality`. That is test lines 314-315.
- The annotation tick of "m1 Eb: I" is 0. It falls in [0, 1920), so `find_matching_region` matches by containment,
  and `_compare` asserts 1/1/0 (line 344), so a no-match cannot pass for a match.
- No change outside the brief. **Does not change what is decided.**

**A4. Nothing else changed.** The stat lists 7 files: the 5 code files and the 1 test file the brief names, and the new
call test. No hunk touches anything outside the brief. **No unnamed behavior.**

## B. Is the test a real check (would it fail on the code before)?

**B1. Yes. The new call test fails on the reverted line and on the parent.**
- With line 60 reverted to `parse_analysis(analysis_path)` (`run_mut.txt`), two tests fail:
  - `test_transposed_stem_agrees_with_our_edition` (line 102): got (0, 1), expected (1, 0); the annotation's root_pc is 3, ours is 7.
  - `test_transposed_stem_disagrees_with_the_written_root` (line 106): got (1, 0), expected (0, 1).
- The control `test_untransposed_stem_is_unchanged` (line 361) and `test_the_fixture_offset` (line 347) still pass, as
  they should.
- At the parent (`run_P.txt`) the same two tests fail in the same way.
- The session's own mutant record (`run4_wir/D_test_mutant_line_reverted.txt`) shows the same result. I reproduced it independently.

Each test guards a different defect:
- The pair of opposite-direction tests (lines 351-359) catches both "no shift" and "shift applied twice or to the
  wrong side". A shifted root agrees with our edition and disagrees with the written root.
- Line 359 pins the shifted annotation root (7) in the disagreement record.
- A stem taken from the wrong variable (for example `json_file.name`, which is not an offsets key) would give offset 0
  and fail lines 102 and 106 the same way.

**Does not change what is decided.**

**B2. Minor: the test depends on the committed offsets file, and it pins that dependency (lines 290, 347-349, 359).**
`bwv115.6` = +4 is read from `tools/robust_stop/corpus_transposition_offsets.json`, which is tracked and located
relative to `dcml_parser.py` (`dcml_parser.py:685-687`). If that entry ever changes, `test_the_fixture_offset` fails
and names the cause; line 359 hard-codes `+ 4`, consistent with the pin. **Does not change what is decided.**

**B3. Run 3's C2, the part outside this brief: the layer-3 and layer-4 call sites are still untested at the call.**
`cc_layer3_keymode_baseline.py:534` (`load_wir_regions` rather than `parse_rntxt_file`), `:540`, and
`cc_layer4_chord_baseline.py:239` are reached by no test; `test_wir_transposed_pc.py` calls the readers directly. The
brief asked only for `compare_bach_wir`'s call (and a dropped stem at 540 or 239 would raise `TypeError` at run
time, since the argument is positional). Line 534 going back to `parse_rntxt_file` would still be silent. Noted for
the record, not a defect of D. **Does not change what is decided.**

## C. Is any behavior changed that the brief does not name?

**C1. `compare_when_in_rome.py`'s own run: byte-identical (closes run 3's B2).**
`D_session/cwr_before.txt` and `cwr_after.txt` have the same sha256 (`ef29df5e…`, 3,812 bytes), and so do the two
`.err` files. Both runs show 334 files compared and 1 parse failure, so the transient second failure of run 3 is
absent. The new module-level import (`compare_when_in_rome.py:19`) has no other importer that could lack `tools/` on
its path: `callers.txt` shows only `compare_bach_wir.py:22` and `test_wir_transposed_pc.py:39`, and both put `tools/`
on `sys.path`. **No unnamed behavior.**

**C2. Movement is confined to the 12 transposed stems in each side report.**
`D_per_stem_cmp.txt`:
- layer 3 and layer 4 have 652 keys before and after, and `compare_bach_wir` has 352;
- "moved stems outside the offsets file: []" and "offset stems not moved: []" hold in all three;
- the per-stem deltas match run 3's.

`D_per_stem_cmp_vs_run3.txt` reads `BYTE-IDENTICAL`. `cbw_diff_vs_D.txt` differs from D's own run only in the two
file-path header lines (lines 5-8). **No unnamed behavior.**

**C3. Carried over from run 3, unchanged and outside "nothing else changes":**
- `dcml_parser.py:718` says the readers "take only pitch classes from the parse". `parse_analysis` also carries
  `figure` and `key` as display text.
- `compare_bach_wir.py:186-191` prints a transposed stem's disagreement with When in Rome's key text beside our
  edition's `ann_pc`. You can see this in `run_mut.txt` line 30 (`key='E- major'`), and after the fix a line reads
  "I in E- major ann_pc=7".
- `parse_analysis`'s `stem` is optional (`compare_when_in_rome.py:87`). The new call test now guards the one caller
  that must pass it.

All three are display or docstring matters. **None changes what is decided.**

## D. The prediction (#17b)

**D1. Every quantitative claim in `prediction_D.md` holds at the object, except a count that is off by one (line 24).**
The prediction planned 3 tests in the call-test file. There are 4, because `test_the_fixture_offset` was added. The
suite ran 198 = 184 + 10 + 4 (`tests_suite_D.txt` line 5), against the predicted 197. The magnitudes hold:
- `compare_bach_wir` 9,596 → 9,965;
- layer 3 and layer 4 per stem, as in run 3;
- `compare_when_in_rome` byte-identical.

The report should state the 198 against the prediction of 197. **Does not change what is decided.**

## Verdict

D does what its brief says and nothing else. The six files are run 3's held patch, verified line for line. The one
new file is a real test of the call: it fails with `compare_bach_wir.py:60` reverted and at the parent, it passes at
the commit, and its control passes in every state. `compare_when_in_rome`'s own run is byte-identical. Only the 12
transposed chorales move in the three side reports. No point found changes what the change decides beyond the
intended correction.
