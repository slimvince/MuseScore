# R — prediction (#17b), written before the audit is measured

Written 2026-12-23 by piece R of run 8, after reading only the instruction (§1, act 2 to act 7, R's brief), and the
session's `G0/start_lines.md`, `G0/act2_times.md`, `G0/act2_baseline_summary.md`, `G0/presets_check.txt`,
`G0/a8_times.md`. Not edited afterwards.

## What R will measure (read-only; no analysis process, rule 6)

1. Every place that runs the joint analysis once per preset: callers of `tools/run_bach_preset.py`, the gate's a8
   (block (A) of `docs/rules/gate_and_preset_policy.md`), the snapshot suite, `tools/run_validation.py`, and the proof
   steps of the run instructions (run 7's and run 8's); with the time one pass instead of three would save, from act 2's
   and run 7's wall times.
2. Every test that decodes a whole score more than once for one score state (by reading each test that reaches the
   producer, the `notationRecordProduceCount` pins, the snapshot suite's paths, OI-401's open-command loop, Tune as),
   with its time from the start lines.
3. Tests and tools whose assertion concerns only a passage of a score they decode whole, with an estimated saving.
4. The exact commands for act 7's timing runs: the five slowest snapshot tests, three times each, alone.
5. A row left for the session (the proof scheme of this run against run 7's).

## Premises

- P1. First check 7 passed: the three committed presets' `*.ours.json` are equal once the `"preset"` key is dropped
  (352/352). **Verified** (`G0/presets_check.txt`: "equal across all three (preset key removed): 352", "differences: 0").
- P2. The a8 gate step reads the committed corpus and starts no analysis. **Unverified** (instruction act 4 item 3 says
  "it reads the committed corpus, not the new binary"; to be checked in `tools/` code).
- P3. The snapshot suite decodes each of its scores under more than one path (legacy arm and joint arm, or per preset).
  **Unverified.**
- P4. Run 7's proof scheme ran the three joint presets per C++ patch. **Unverified** (to be read in run 7's instruction
  or report).
- P5. Act 2's wall times (8 workers) are not comparable with run 7's (24 workers). **Verified**
  (`G0/act2_baseline_summary.md`, "Load" paragraph).
- P6. The start lines' per-test times were measured under load (up to 8 processes). **Verified** (`G0/start_lines.md`
  line 5).

## What I expect to find

- E1. Per-preset repetition: at least three places (the batch tool's joint passes per preset in run instructions'
  proofs, `run_validation.py` looping presets, and the snapshot suite or the reference-writer test running more than one
  preset). One joint pass instead of three saves about two thirds of the joint-pass time: on run 7's figures
  (163 + 184 + 187 s = 534 s) about 371 s per proof; on this run's 8-worker Baroque figure (451 s) about 900 s per proof
  if Jazz and Default would each take as long as Baroque (an estimate).
- E2. The a8 gate step: no analysis repeated (it reads committed files; 19.4 s at the start).
- E3. Tests: at least three tests decode one score state more than once (for example a test that produces the record
  twice to prove a cache or determinism, and the snapshot suite running legacy and joint paths on one score). The
  snapshot suite dominates: its 14 tests take of the order of 650 s summed over shards under load; mozart_k279_1
  (about 124 s) and bach_bwv806_gigue (about 81 s) alone are about a third.
- E4. Passage-only assertions: most composing_tests fixture tests that load a whole score assert at one tick or one
  measure; I expect at least five such tests, each with an estimated saving above 80 % of its decode time if a passage
  of a few measures with its convergence extension were decoded instead (estimate only).
- E5. The five slowest snapshot tests: mozart_k279_1, bach_bwv806_gigue, chopin_bi105_op30_1, and the slowest test of
  shard 0 and of shard 5 (each shard over 100 s).
