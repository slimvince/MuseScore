# The Cowork side's check of P4's fire counts over the first portion, 2026-12-17

> Cowork, Opus. The run: `records/cc/instructions/cc_instruction_audit_p4_portion1_2026_12_16.md`; commits landing
> `48afb7f36a`, predictions `ae72af444b`, counter `39ae85235d` (the one-cherry-pick re-add), freeze `926d45ec23`,
> revert `47293faa0c`, report `15693d1622` (`records/cc/reports/cc_report_audit_p4_portion1_2026_12_16.md`).

## 1. At the objects

- The landing commit holds the six files at the pinned blobs (`git rev-parse 48afb7f36a:<path>`, all six equal).
- `git diff b518af54bb 15693d1622 -- src/` is empty: the code is as it was.
- The check script re-run on the clone prints the run's lines:
  `population A: scores 361 (full 361); DEAD 6, ALWAYS-TRUE 17, ALWAYS-FALSE 40, MIXED 31; predictions met 88 of 94`;
  `population B: scores 23 (facts-only 12, full 11); DEAD 6, ALWAYS-TRUE 16, ALWAYS-FALSE 31, MIXED 41; predictions met 92 of 94`;
  `rows 94, sites 94, counts 188, predictions 188, problems 0`.
- Departures, all declared in the report: run on Opus, not Sonnet; built through a scratch `.bat` that loads the
  compiler environment; the test runs of acts 3 and 6 sharded on the user's ruling in that session.

## 2. What the counts show

1. **New finding, bears on the analysis: no chorale fermata reaches the analysis.** `chordHasFermata`
   (`note_model.cpp:73-86`) reads only Fermata items among a segment's annotations. The 361 DCML chorale files write
   their fermatas as chord articulations (`<Articulation><subtype>fermataAbove</subtype>`; the report's §7), so on
   all 361 every fermata row is ALWAYS-FALSE (`note_model.cpp:81`, `jointfactadapter.cpp:418`, `:474`, `:489`,
   `jointdecoder.cpp:136`, `:149`); on the large scores the same rows fire. The music has the fermatas; the reader
   misses one of their notated forms. S-7 supplies every fermata, so by the standards of the adjudication method this
   is class 1 (specification right, code wrong), on live code. What it moves: the joint arm's fermata covariates
   (event fermata, the boundary factor's fermata context) are empty on any score that stores fermatas this way,
   though the model was fitted on data where they were present. Which measurements ran on such files is not
   established here.
2. **Six branches never ran on either set:** the pedal branches of `buildPedalWindowIndex` (`metricweights.cpp:147`,
   `:152`, `:158`, `:163`, `:173`) and `NoteModel::onsetIn` (`note_model.cpp:409`). Neither set holds a piano pedal
   marking. Not a defect of the code (DT-7 asks whether the designed population is empty; here the test population is
   what lacks it); these six rows rest on reading alone until a score with pedal marks is counted.
3. **The two misses on B** are the prediction's, not the code's: some large scores hide staves
   (`regiontonecollector.h:96`), and five grace notes are tied back (`note_model.cpp:244`).
4. No row is dead on one set and live on the other. The one-sided rows (ALWAYS-TRUE or ALWAYS-FALSE) are guards and
   cases the sets do not contain, each predicted so except the fermata rows.

## 3. The portion's state

Both passes are done, the blind pass's error rate is measured (0 in 120 after the rewrite; the second pass added 0
verdict errors, ruled 20:39), every finding is sorted and routed (ruled 16:35, 20:39), and P4 is counted. The open
points are the fermata finding (above) and the six pedal rows counted on no score.

**Put to the user:** (1) the fermata finding goes to the fix plan as class 1, like the other live findings, or is
looked at now (which measurements ran on articulation-encoded fermatas); (2) certify the first portion as audited,
its findings carried by the fix plan, with the six pedal rows recorded as not exercised.
