# X3 — prediction (written before any change; #17b)

Base: the landing `002bda6af78dccbe13925a6bc26494ca8c3daff2` with S-1, S-2 and X1-1 … X1-7 applied and
committed in `C:/w7/X3` (X1-5 publishes `compare_rn.union_of_boundaries_cells`; X1-6 publishes
`characterise_bir_false.bir_false_gate`). Patches stacked, each on the previous one.

## Per row

- **H-7.7-36** (a8 `batch_gate_cases` re-types characterise_bir_false's gate). Change: `batch_gate_cases`
  calls `cbf.bir_false_gate` (X1-6's one home) and only builds its case dicts. Expected: a8
  byte-identical (same conditions, same order, `dcml_root` = the annotation region's root_pc, which is
  the `wir_pc` used before). No analysis output, golden or other tool's figure moves. Verdict: fixed.

- **H-7.7-21** (`cc_eg2_probe.merge_runs` is a verbatim copy of a8's nested `merge_runs`). Change: a8's
  `merge_runs` moves to module level unchanged; `measure_preset` calls it; `cc_eg2_probe` drops its copy
  and calls `a8.merge_runs`. Expected: a8 byte-identical; cc_eg2_probe's runs unchanged (identical code
  on identical cell dicts). Nothing else moves. Verdict: fixed.

- **H-7.8-11** (classify_key_disagreement stamps one corpus hash, from the Baroque manifest under
  --corpus-dir, for three presets, and no When in Rome fingerprint). Change: a8 exposes the per-stem
  fold of the When in Rome fingerprint (`fold_wir_source`) and the whole fingerprint over ordered
  (stem, path) pairs (`wir_source_sha256`); `measure_preset` calls the fold in place of its inline
  lines (the `wir_source_hasher.hexdigest()` line, inside F-7.5-6's N span, stays verbatim);
  classify_key_disagreement stamps per preset the git_hash of the manifest of the folder that preset's
  regions are read from and the When in Rome fingerprint over the stems it graded. Expected: a8
  byte-identical; classify_key_disagreement's report GAINS two fields per preset
  (`presets.<P>.corpus_git_hash`, `presets.<P>.wir_source_sha256`) — no figure in it moves, the
  top-level `corpus_git_hash` is kept as it is. No analysis output or golden moves. Verdict: fixed.

- **H-7.10-41** (the union-of-boundaries loop re-typed in a8.build_piece_grid and
  mode_grading_adjudication_probe.build_cells). The a8 copy sits on lines 245-258 of the freeze, the
  place of F-7.2-5, marked N in run 6's worklist: rewriting it is held for the second re-baseline
  (brief). The mode probe's copy can call `compare_rn.union_of_boundaries_cells` keeping its line
  `if oi is None or di is None:` (the place of H-7.12-28, N) verbatim. Change: that one copy only.
  Expected: the mode probe's output unchanged (same cells, same order); a8 untouched by this patch.
  Verdict: held (the a8 half), with the mode probe half done.

## Figures

No a8 figure or file moves (all four patches). No analysis output, no golden. One other tool's
recorded output changes shape without a figure moving: classify_key_disagreement's report (two added
stamps per preset). New tests: one new test file under `tools/tests/`, its count stated with the
patches.
