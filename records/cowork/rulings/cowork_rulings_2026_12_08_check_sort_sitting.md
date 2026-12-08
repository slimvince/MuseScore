# Ruling record: what happens to the twelve checks the stage-1 swap could not point, 2026-12-08

Cowork sitting started on `records/cowork/progress.md` ("Next", item 2), model `claude-opus-5-5`. **Algorithm: none.**
Nothing here changes the analysis.

## Ruling 1: alternative 1 (14:28)

The run of `records/cc/instructions/cc_instruction_working_method_stage1_resume_2026_12_08.md` was verified at the
git objects (commits `ec5b65e449`, `029785a689`, `31ee8f7449`, `44303d1e0f`; each SHA-1 recomputed, each tree
changing only the files its report names). Its report,
`records/cc/reports/cc_report_working_method_stage1_landing_2026_12_08.md` §6, lists twelve checks that change their
result when the `CLAUDE.md` core and the `docs/rules` files replace `CLAUDE.md`, and that a one-line path change cannot
point.

The surface was delivered whole as text at 13:59–14:10, with four alternatives: (1) sort the twelve tool by tool under
the user's rule of 2026-08-04 (a tool that re-derives a live invariant stays a guard; a tool that records a
point-in-time measurement moves to the historical list, its artifact preserved), point the live ones at `docs/rules`,
then swap; (2) repair all twelve to stay live; (3) swap and accept the changed results; (4) keep `CLAUDE.md`, do R2 and
R3 only. Recommendation: 1. After *"continue"* (14:10) the question was put alone. **The user's answer, 14:28:** *"1"*

## Correction found after the ruling, at the object

The surface stated, as a reading to be confirmed tool by tool, that about eight of the twelve would sort as
point-in-time. At `tools/audit/gen_guard_classification.py` → `VERDICTS`, **all twelve already carry the verdict
`re-derives-a-live-invariant`**, each with its evidence cited into the tool, authored under that same rule's per-tool
condition. `gen_phase1p_delegation_bar.py`'s verdict records that it was checked as the likeliest historical candidate
and refuted. So, applied, alternative 1 moves none of the twelve: every one stays live and is pointed at `docs/rules`.
The work is therefore the size of alternative 2, by a different route. Reported to the user in the same turn.
