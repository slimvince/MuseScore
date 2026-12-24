# Piece S, run 10: prediction (written before measuring; not edited afterwards)

Landing `0256de7116bce8fec0524d6af1f75f999c5332ee`. Measurement only; no repository file is changed.

## What will be measured
1. Run 9's stored growth runs (populations i, ii) and a re-run of the 230 large-score selections (iii) at steps 1 and 2
   (growth mode, `<scratchpad>/bin/batch_analyze.exe`, run 9's caps: 900 s per selection and step, 3600 s per score).
2. From the stored step sequences, with no other decode, every combination of stop test (A, B), step (1, 2 bars),
   empty step (E1, E2, E3) and limit (8, 16, 32 bars, none as a reference only).

## Definitions fixed now
- Step k at step size n covers k*n bars on each side. `empty` = the step's record has no segment (the flag's field).
- E1 = the C++ `equalRun` rule: an empty step sets the run of equal readings to 0; the first non-empty or a changed
  reading sets it to 1; an equal one adds 1. A holds at 2, B at 3. E2 = the same with empty steps skipped. E3 = the same
  until the first empty step after a non-empty one, where growth ends with the last non-empty reading.
- The outcome of a selection under a combination is exactly one of: settled (the test holds at a step that is not the
  whole score); whole (growth got to the whole score, whether or not the test holds there); cut by the limit; cut by E3;
  undeterminable (the stored steps end at a time cap before the combination's end is known). "No answer" (no non-empty
  reading) is counted beside these, not as one of them. A selection that got to the whole score without the test
  holding answers with its last non-empty reading (run 9's convention).
- A capped selection is undeterminable here; run 9's tables used its last non-empty reading. My code is first
  established by reproducing run 9's figures, points and intervals, with run 9's convention and seed 20261223.
- Paired differences: on the selections determinable (and, for reading figures, answered) under both the combination and
  the baseline (A, step 1, E1, no limit). "Differs by more than its interval" = the paired difference's 95 % interval
  leaves out 0.

## Premises
| # | Premise | Mark |
|---|---|---|
| P1 | The growth mode's rule for A and B is the `equalRun` code in `tools/batch_analyze.cpp`, spanStudyGrowth | verified: read at the landing, lines 6095-6205 |
| P2 | Every stored run goes on to B under E1, to the whole score, or to a cap; so A and B under E1, E2, E3 and every limit are determined by the stored steps unless a cap ended the run (E2's and E3's end is never later than E1's) | verified by reading the loop; the evaluator will count exceptions |
| P3 | A step that reused the whole-score reference already prints that decode's load, decode and assembly times | verified in the code (`d = &ensureReference()`, then `d->decodeMs`); will be checked on the data |
| P4 | Run 9's study outputs are present and complete | folders present (316, 297, 23 entries); the counts and the table reproduction are unverified until run |
| P5 | The start executable's growth mode gives run 9's readings | unverified; item 2's establishment tests it on all (iii) step-2 runs |
| P6 | The worktree's graders equal run 9's graders (no change of `compare_rn`, `dcml_joint_grade`, `a8_rebaseline_measure`, `dcml_parser` since) | unverified; tested by reproducing `S_tables.json` |
| P7 | (iii) per-score wall time at steps 1 and 2 stays under the 3600 s score cap | unverified; run 9's largest was 2674 s at step 2 (and a fifth at 4), 6 of 230 selections hit the selection cap |
| P8 | a8's cell verdicts are fixed at a cell's start, so the local-key tallies also add up over a partition | unverified; the extended check (d) |

## What I expect to find
- Establishment: 4,394 / 7,162 of 7,177 / 230 selections; `S_tables.json` reproduced exactly.
- (iii) re-run: all step-2 readings, flags and stops equal run 9's on the steps both have; 5 to 9 capped pairs (2 to 4 %).
- Baseline settled: (i) 100 %, (ii) 99.2 %, (iii) about 97 %; undeterminable (ii) 0.2 %, (iii) 2 to 3 %.
- **B against A:** (i) agreement with the whole-score reading (all three) from 98.4 % to about 99.2 %; (ii) from 96.8 % to
  about 97.8 %; human root, numeral and key differences under 0.5 points in both, most intervals holding 0 for the root;
  cost 1.5 to 2.2 times A's.
- **Step 2 against step 1:** the same reading for about 97 % (i) and 93 % (ii) (run 9), human differences under 0.7
  points with intervals holding 0; cost 1.2 to 2 times.
- **E2, E3:** (i) at most 2 selections change. (ii) under 1.5 % change; E3 cuts 0.5 to 1.5 %; E2 settles some of the
  selections E1 leaves to grow, with human differences under 0.2 points.
- **Limits:** (i) no selection cut at 8; (ii) under 1 % cut at 8, and 16 and 32 within 0.3 points of 8; (iii) 2 to 4 % cut
  at 8, nearly the same at 16 and 32, because the selections that do not settle early meet empty decodes for good.
- **(iii):** median extent at step 1 about 2 bars against 4 at step 2.
- The extended additivity check passes on all 19 chorales.
