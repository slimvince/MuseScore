# T: prediction (written 2026-12-25, before any change or measurement)

## What changes
T-1: `batch_analyze` without a mode flag writes the joint output (what `--joint-inference <dir>` writes; the dir is
not read). `--joint-inference <dir>` stays accepted. New `--legacy-analysis` selects today's default path. A flag that
only the old analysis reads (deletion inventory E.2's table) is REFUSED without `--legacy-analysis`, and
`--joint-inference` with `--legacy-analysis` is refused, because otherwise the flag would be dropped unseen (the
tool's own rule for span-study and param-defaults) or the old analysis would stay reachable without the flag.
`run_bach_preset.py`: same flag, same refusals before the clean-slate; requested arm = legacy iff the flag.
Tests that run old modes pass the flag; regressions checks 3 and 4 removed; a new test pins the default.
T-2: the joint output is written from the NotationRecord; fields added to the record.

## Premises
- P1 VERIFIED (code): runJointInference never reads the artifact dir; the flag is only a trigger (main, comment + call).
- P2 VERIFIED (code): every E.2 flag is read only by an old-analysis path or an old-analysis dump. `--validate-slices`,
  `--dump-vl`, `--span-study`, the five joint drivers and `--dump-manifest` are not old modes and need no flag.
- P3 VERIFIED (code): record rootPc, symbol, numeral, first-event bass role use the same functions and inputs as the writer.
- P4 UNVERIFIED: every decoded class is in the vocabulary (the writer skips a missing one, the record does not).
- P5 UNVERIFIED: whole-score facts have startsInFirstMeasure true, so passing it equals today's default atScoreStart=true.
- P6 UNVERIFIED: the mono smoke scores give a non-empty joint analysis (exit 0) in the regressions script.
- P7 VERIFIED (code): run_bach_preset's manifest differs between flag and no flag only in joint_inference_dir.

## Expected
- 20 chorales, T-1 and T-2: with the flag, without it: 20/20 `.ours.json` byte-identical to F/start/joint (CRLF->LF);
  `--legacy-analysis`: 20/20 identical to F/start_legacy. Differences expected: 0. The 5-dump legacy command: 20/20 equal to F/legacy_dump_base1.
- The new default test fails on the start binary and passes after.
- span-study outputs byte-identical after removing "Ms" fields (T-2 changes the writer they share).
- T-2 costs the posterior slice and modal reading per score: a longer joint pass (size not predicted).
- composing/notation/snapshot suites: counts unchanged (no C++ test added), no golden changes.
