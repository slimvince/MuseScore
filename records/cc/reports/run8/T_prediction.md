# T prediction (written before any change; #17b)

Base: the landing `bc23390e63731bb56ef4b878a25749a26bb5fe1f`, worktree `C:/w8/T`. Two patches, text only and
import only; no build, no analysis process.

## T-1 (texts)

| Item | File | What changes |
|---|---|---|
| 1, H-7.1-14's header twin (run 7 B3 note, review_V2 2.5) | `src/composing/analysis/joint/jointrender.h:49-50` | The two doc-comment lines that say the quality string is what "a8/compare_rn grades" are replaced by two lines (no line added or removed in `src/`) naming compare_analyses as its grader and saying compare_rn and a8 do not grade it, as `jointrender.cpp:33-37` already says since B3-1 (`c40f5a4e65`). |
| 2, run 7 report §9 / OI-424's docstring half | `tools/theta_fit.py` | The three statements B5 made false: (a) "θ … is NOT exposed to --param-override" (module docstring l.5-7, and its echo at l.27-29); (b) "The dump does not mark the re-resolved slices" (l.38-39); (c) "confidenceScale term unavailable — … not in the modulations[] dump" (`fit_fa`'s docstring, l.304-306). Each is rewritten to say what B5 publishes (the four `--param-override` names; `--fullspine-fire-trace`'s `l5ReresolvedAfterFire`/`l5ChangedByFire`/`l5NoOverride*`/`l5OverrideBar` per region and `overrideTested`/`overrideFired`/`overrideContradiction`/`overrideIncumbentConfidence`/`overrideBar`/`overrideSlicesReread` per modulation) and that this tool does not yet read them (OI-424). No code line changes. |
| 3, R-2 (run 7 review_V1) | `BUILD_AND_TEST.md` l.250-253 | "CLAUDE.md gate block (C) carries the same two pairs" is corrected: the block now lives in `docs/rules/gate_and_preset_policy.md` §(C) and carries the two pairs without `--expect-arm legacy`; they run the same because the tool's default is `legacy`. |

## T-2 (imports, OI-409's remainder)

Files that read the manifest's names (`ARM_*`, `MANIFEST_*`) through `characterise_bir_false`, by `git grep -nE
"cbf\.(ARM_|MANIFEST_)|characterise_bir_false import .*(ARM_|MANIFEST_)|getattr\(cbf"` over all of `tools/`:
`a8_rebaseline_measure.py` (2), `audit/corpus_arm_stamp.py` (22), `c1_reliability.py` (1), `calibration_fit.py` (1),
`cc_eg2_probe.py` (2), `mode_grading_adjudication_probe.py` (2), `tests/test_calibration_family_reads.py` (2),
`tests/test_eg2_oi125_probe_inputs.py` (1), `tests/test_mode_grading_probe_inputs.py` (1), and
`tests/test_run_bach_preset_report.py` (1: the `getattr(cbf, name) is getattr(rbp, name)` identity test of the
re-export, not a reader; not in T's files, left as is). The first nine are exactly the heading's T-2 files.

Change: each reads them from `run_bach_preset` (as `rbp`; corpus_arm_stamp and mode_grading already import it as
`rbp`); every other use of `cbf` (validate_corpus_dir, CorpusValidationError, corpus_arm, bir_false_gate) stays.
The tests' expressions change to the new import; no pinned value changes.

## Premises

- P1 (verified): `characterise_bir_false.py:47-49` imports `MANIFEST_NAME, ARM_JOINT, ARM_LEGACY, ARM_MIXED,
  ARM_UNKNOWN` from `run_bach_preset`, so `cbf.X is rbp.X` for each (also asserted by
  `test_run_bach_preset_report.py:122-124`). Hence T-2 changes no value anywhere.
- P2 (verified): every T-2 file already imports `characterise_bir_false`, which imports `run_bach_preset`; adding
  `import run_bach_preset as rbp` loads no new module and adds no side effect.
- P3 (verified): compare_rn never reads the `.ours.json` `quality` field (`git grep` finds no `.quality` read nor
  `_quality_matches` in `tools/compare_rn.py`); a8 only copies `our_r.quality` into `our_q`
  (`a8_rebaseline_measure.py:219`); `compare_analyses._quality_matches` (l.391) grades it.
- P4 (verified): B5's published names are as listed above (`tools/batch_analyze.cpp:2076-2081, 2288-2299,
  3362-3365, 3859-3864, 3952-3963`).
- P5 (verified): `characterise_bir_false.py:432-433` defaults `--expect-arm` to `legacy`; gate block (C)'s pairs are
  at `docs/rules/gate_and_preset_policy.md:479-482`, without `--expect-arm`.

## Expected

- T-1: neutral (comments and docs only; one `src/` header, two comment lines, no code token).
- T-2: neutral. The touched tests pass before and after (`python -m unittest` on the three test files, plus
  `test_run_bach_preset_report.py`, `test_x3_wir_source_stamp.py`, `test_a8_wir_fingerprint_read.py`); the whole
  `tools/tests` discover gives the same counts as on the base. a8 byte-identical (by P1; the session's a8 run proves
  it, I run no a8: the worktree holds no `tools/dcml/`). After T-2, the grep above finds only the identity test.
