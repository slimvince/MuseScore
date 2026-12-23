# V2 — prediction (written before reading any commit, patch or line file)

Reviewer V2 of run 8: the commits T-1 `8e909cdca4`, T-2 `98612d62b1`, B-1 `2efc3a0315`, D-1 `f63b6de37a`, and the
held S-1 (`<scratchpad>/S/S-1.patch`, `<scratchpad>/held/S-1.md`).

## What I will check (act 8: "does each change what it should not, does each behavior test fail on the code before,
is S's flag off by default and its tool output unchanged without it")

1. For each commit: `git show --stat` and the whole diff; every path against its piece's heading in §4 and rule 1
   (no `src/` beyond T's two comment lines in `jointrender.h`; nothing of B's or S's in `src/`; no golden, pinned test
   value, `docs/`, register file). Commit subject prefix as act 4 step 4 names it.
2. For each: the proof lines in `<scratchpad>/C/<patch>/` — suite counts equal the previous state's plus the patch's
   new tests; a8 byte-identical (`a8_cmp.txt`); for B-1 the joint, legacy and dump passes equal (`cmp_*.txt`).
3. Behavior tests: B-1's `test_batch_analyze_B2_2.py` and D-1's `test_dcml_joint_grade.py` — `test_before.txt`
   shows a failure on the code before; `test_after` passes. For T-2 (imports, not behavior) no behavior test is due.
4. B-1 and S-1: no new read of `presetName`, `keyPrefs`, `chordPrefs`, `kWStepIn` or another preset-set global on
   the joint path (D-003).
5. S-1: the flag is off unless given (no other flag's code path changes); what the hold record says against the
   line files; whether holding was right under rule 5 / act 4 / the commit rule.
6. Self-check items: stale or false statements in changed texts (T-1/T-2 docstrings vs code), #6 (D-1 reuses
   `dcml_parser` and the committed matcher instead of copying), the restore after S-1's hold (rule 5: paths restored,
   suite equal to the last committed lines in `S-1_restore`).

## Premises (unverified at the time of writing)

- P1: T-1 touches only `jointrender.h` (comment lines), `tools/theta_fit.py` (docstring), `BUILD_AND_TEST.md`. Unverified.
- P2: T-2 touches only the import lines of the files its heading lists; a8 byte-identical. Unverified.
- P3: B-1 touches `tools/batch_analyze.cpp` and adds `tools/test_batch_analyze_B2_2.py`; diagnostic-only flags
  (`--validate-slices`, `--dump-vl`), so all analysis outputs unchanged. Unverified.
- P4: D-1 adds only `tools/dcml_joint_grade.py` and `tools/tests/test_dcml_joint_grade.py`. Unverified.
- P5: S-1 was held for a STOP under rule 5 (a test failing, an output moving, or a file outside its list). Unknown
  which; I expect a suite or test-before issue, since a new flag off by default should not move the Baroque pass.

## What I expect to find

- T-1, T-2, D-1: no first-kind point (probability ~0.75 each). Most likely second-kind points: wording in T-1's
  corrected texts not quite matching what B5 / H-7.1-14 actually did; D-1's test "fails before" only because the
  module is absent (an ImportError), which is a weak but admissible "fails on the code before" for a new tool.
- B-1: ~0.6 no first-kind point; a risk that the test's failing-before is not about all fixed rows (e.g. passes one
  of its assertions on HEAD), or that `--dump-vl`'s staff exclusion changes a dump output compared in act 4 (it was
  compared: expect equal).
- S-1: ~0.7 the hold was right; ~0.4 the hold record misstates some figure or cause in a small way.
- Overall: 0 or 1 first-kind points across the four commits.
