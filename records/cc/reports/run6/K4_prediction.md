# K4 — prediction (written before any change; #17b)

Piece K4 of run 6; landing f2a87b67e19bff8a4795b5654c365bb6e9a02bae. Files: `tools/calibration_fit.py`,
`tools/c1_reliability.py`, `tools/stage5_fit_driver.py`, `tools/theta_fit.py`, `tools/conformal_check.py`,
`tools/measure_fanout.py`, and new test files under `tools/tests/`.

## a8 and the analysis

No file of mine is imported by `tools/a8_rebaseline_measure.py` or by anything a8 imports (git grep at the landing:
the readers of these six files are each other, `stage5_2_2*` and `c1_gen_*`). **Prediction: a8 is byte-identical to
the start a8 after every K4 patch; no `.ours.json`, no ignored folder and no committed output changes.** No fit is run
into a committed path; no committed map, registry, ledger or report is regenerated.

## Planned patches (order; each stacked on the one before where said)

- **K4-1** `stage5_fit_driver.py` (+ a new test): the destructive default (brief; OI-391's rule): a run refuses to remove,
  truncate, overwrite or append to an existing tracked file (`split --out`, `fit --out`, `audit --out`, `screen --out`)
  without `--update-reference`; H-7.15-6 (the rule list equals the loader's table, pinned by a test reading
  `paramoverride.cpp`); H-7.15-8 (fixture writes its stem list through `split_scores_file`); H-7.15-3 (ledger rows and
  the compact records stamped: run-time HEAD, tree clean, UTC time, run id, batch_analyze binary hash, input scores
  hash). Figures: none move (the driver's figures are a8's, which it calls unchanged; records gain stamp keys).
- **K4-2** `c1_reliability.py`, `calibration_fit.py`, `conformal_check.py` (+ a new test): one dump reader (refuses a
  dump of another preset or analysis path; a confidence field that is absent is an error, never 0.0), one per-piece
  loop shared by c1 and calibration_fit (#6), load failures counted and printed, the corpus guard demanding the joint
  arm, provenance stamped in the maps and the conformal result, `_corpus_git_hash` refusing `?`, one isotonic map
  evaluator, named constants, wording. Figures: **none move** on the current substrate (every dump carries its preset,
  its analysis path and every confidence field — checked at `C:/tmp/c1` before the change: 352 + 352 km, 352 + 352 fs
  dumps, no field absent; the corpus arm is `joint`). Every number of c1's report, of calibration_fit's maps (fitted to
  scratch) and of conformal_check's rows is expected identical before and after; the map artifact and the conformal
  JSON gain provenance keys only.
- **K4-3** `theta_fit.py` (+ test; stacked on K4-2): one per-piece loader for F-B and F-A with counted skips
  (H-7.18-13), the dump check (H-7.18-9), SQUASH_K_FA by reference (H-7.18-5 / H-7.6-35), per-piece counts beside the
  pooled ones (H-7.18-28), docstring corrections (H-7.18-31, -32, -33, and the declared proxy of H-7.18-8). Figures:
  the F-B and F-A counts and the chosen candidates are expected **unchanged** (the two populations are expected to be
  the same piece set today: F-B never stopped on an exception at the last run); new keys only.
- **K4-4** `c1_reliability.py`, `calibration_fit.py` (stacked on K4-2): F-7.6-5, the direction of M-S55 (d) = mean
  confidence less agreement share; a zero value labeled neither. **Moves:** c1_reliability's `signed_gap` (every
  table: L3 margin and sigmoid, L4 composite, L5 combinedBoundary per preset; cadence and L1.5 rows if dev-bed dumps
  existed) — same magnitude, opposite sign, renamed `direction`; calibration_fit's `signed_gap_pre` (fitting and
  held_out, four maps) likewise, renamed `direction_pre`. The printed over/under label is expected unchanged for every
  non-zero value. Committed outputs that would then differ from the code: `tools/calibration_maps/*.json`
  (`signed_gap_pre`), `records/cc/reports/cc_c1_reliability_report.md` (the signed gap figures).
- **K4-5** `theta_fit.py` (stacked on K4-3): F-7.18-11 and H-7.18-20: admissibility = the candidate's bar is at or
  above the current bar at every C in [0, 1] (exact: baseBar >= 1 and baseBar + confidenceScale >= 2), read on no
  piece; the cascade path declared. **May move** theta_fit's F-B best candidate (baroque, default): candidates with
  baseBar + confidenceScale < 2 that the old test admitted are now refused; expected to move only if one of them was
  the best (unknown before measuring; direction: the best's fit-split corrections-minus-harm can only stay or fall).
  Committed output that may then differ: `tools/fit_ledgers/stage5_theta_candidates.jsonl`.
- **K4-6** `measure_fanout.py` (+ test): H-7.12-2 (label of the cap), H-7.12-3 (named cap pinned by a test reading
  `harmonicfunctionlayer.cpp`), H-7.12-5 (stamps: head at run, binary hash, scores hash; the misleading
  `corpus_git_hash` dropped), H-7.12-6 (docstring). Figures: none move (fractions unchanged; report keys change).
- **K4-7** `c1_reliability.py` (+ test; stacked on K4-2): H-7.6-53, the L1.5 row's target set is phrase ends only
  (`}`, `}{`, the backslash mark; M-S47 (b)). **Moves** c1's L1.5 table (dev beds) — not measurable now: the
  dev-bed dumps `tools/corpus_l6_oracle/<corpus>/*.fullspine.json` are absent; direction: correctness can only fall
  (fewer targets). Committed record then differing: `records/cc/reports/cc_c1_reliability_report.md` (the L1.5 table).

## Per worklist row (57)

| id | planned verdict | change | figure |
|---|---|---|---|
| F-7.6-1 | waits (L3 principal value masses, portion 3 group B) | the 0.0 fill half fixed in K4-2 | none |
| F-7.6-2 | held (fix lies in `tools/batch_analyze.cpp`'s key-margin dump / L3 masses) | none beyond the arm demand | none |
| F-7.6-5 | fixed (K4-4) | sign + name | c1 signed gap, cf signed_gap_pre |
| F-7.6-7 | waits (L3 phrase reading) | none | none |
| F-7.6-8 | waits (group 3 test pieces) | none | none |
| F-7.7-1 | waits (group 3 registry) | none | none |
| F-7.7-2 | waits (group 3 development pieces) | none | none |
| F-7.7-3 | waits (group 3 budget) | piece counts recorded (K4-2) | none |
| F-7.11-11 | waits (group 3 development pieces) | none | none |
| F-7.14-12 | waits (group 3; committed census registry) | none | none |
| F-7.15-1 | waits (group 3) | none | none |
| F-7.15-2 | waits (group 3) | none | none |
| F-7.15-3 | held (N's D3, the hard stop's form) | none | none |
| F-7.18-11 | fixed (K4-5) | exact admissibility, cascade declared | theta best candidate may move |
| F-7.S-21 | waits (group 3) | none | none |
| F-7.S-22 | waits (B-alt alternatives; anchor outside the run's files) | none | none |
| F-7.S-56 | waits (group 3 test pieces) | none | none |
| H-7.11-2, -4, -6, -9, -11, -12 | fixed (K4-2) | wording, #6, constants, provenance | none |
| H-7.12-2, -3, -5, -6 | fixed (K4-6) | label, cap pin, stamps, docstring | none |
| H-7.12-4 | held (fix in `run_bach_preset.py`, K7's) | none | none |
| H-7.15-3, -6, -8 | fixed (K4-1) | stamps, rule list, #6 | none |
| H-7.15-5 | held (by-reference source is the C++ registration) | none | none |
| H-7.15-18 | waits (group 3 budget against works) | none | none |
| H-7.18-5, H-7.6-35 | fixed (K4-3) | by reference | none |
| H-7.18-8 | held (producer does not mark re-resolved slices; C++) | proxy declared | none |
| H-7.18-9 | held in part (manifest/flag stamp lies with the producer, OI-129); checks added | dump checks | none |
| H-7.18-13, -28, -31, -32, -33 | fixed (K4-3) | loader, per-piece counts, docstring | none |
| H-7.18-16 | held (the rule lives in `forwardoverride.cpp`; θ not exposed) | none | none |
| H-7.18-20 | fixed (K4-5) | admissibility reads no piece | theta may move (as F-7.18-11) |
| H-7.6-36, -54, -57 | fixed (K4-2) | comment, warning, dead list | none |
| H-7.6-51 | held, D2 (counting unplaceable labels is N's) | none | none |
| H-7.6-53 | fixed (K4-7) | ends only | c1 L1.5 table (not measurable now) |
| H-7.7-3, -5, -6, -7, -11, -15, -16 | fixed (K4-2) | note, refusal, #6, counts, no fill, provenance, arm | none |
| H-7.7-17 | held (count of left-out cells is D2's C5; stale-dump half lies with the producer, OI-129) | none | none |
