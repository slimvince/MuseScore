# Outgoing reference snapshot: the copy taken before the When in Rome alignment re-baseline (2026-12-22)

**Why this exists** (O-12; #16; the protocol "A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS CHECKS", check 5, in block
(A) of `docs/rules/gate_and_preset_policy.md`). The outgoing `tools/robust_stop/` reference is preserved byte for
byte before the re-baseline the user ratified on 2026-12-22 at 13:18 (`records/cowork/rulings/cowork_rulings_log.md`),
in its own commit, before the repair's.

**What this is.** An exact copy of every file directly in `tools/robust_stop/` as it stood after run 5's landing: the OI-178
joint-estimator adoption reference of 2026-07-26 (root-agree 77.03 %, RN-agree 64.12 %, key-agree vs home 56.14 %,
vs local 78.42 %, class-(b) hard-stop duration 1,817,280 per preset, 326 chorales graded), with the offsets file of
the 12 transposed editions as it stood.

**What replaced it.** The re-baseline at the When in Rome alignment repair (OI-390; fix plan runs 2 to 5): the
grader places each label from the score's own bar starts, unfolds six written-out repeats, leaves out ten chorales
(OI-405) and grades bwv226.2 as the 13th transposed edition. Measurement: `records/cc/reports/cc_report_fix_plan_run4_2026_12_22.md`;
commits: `records/cc/reports/cc_report_fix_plan_run5_2026_12_22.md`.
