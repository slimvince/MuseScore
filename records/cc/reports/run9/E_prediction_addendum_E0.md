# E — prediction addendum (written after prediction.md, before this check is run; prediction.md is unedited)

**Added check E-0 (no analysis process):** the scan's per-window gate counters on the 326 fit pieces
(`tools/joint_estimator/note_events/note_events.json`, no signature key, as `JointFireFit.DISABLED_Sweep` ran
at `a5d10a328d`) against `tools/audit/oi199/joint_firecount_fit.json` `admissionScan` (`candWindows`,
`candOffered`, `rejRootPresent`, `rejMemInvalid`, `rejMemberOverlap`, `rejFit`, `admitted`,
`onsetDiversityHistogram`) and `coverageAggregate`. This checks premise P4 (the Python vocabulary and chord
facts equal the C++ ones) gate by gate, which the coverage counts alone check only at the outcome.

Already run before this addendum (no prediction was needed for it, and it is reported as such):
`fit_selftest.py` on `tools/joint_estimator/adapter_facts.json` (the C++ adapter's facts, with each piece's
signature): 326 pieces, 26,698 events, 0 uncoverable, 326 reach the end (recorded: 26,698 / 0 / 326).

**Expected:** every counter equal, **if** `tables_all.json` (the vocabulary's source) is unchanged since
2026-07-28 (`candOffered` = Σ windows × keys × classes: it moves with the class count, 106 now). If the
tables were refit since, `candOffered` and the rejection counts differ while `candWindows` and the
histogram (onset facts only) stay equal; then the cause is named from `git log` of `tables_all.json`.
