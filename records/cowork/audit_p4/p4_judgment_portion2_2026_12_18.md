# The Cowork side's check of P4's fire counts over the second portion, 2026-12-18

> Cowork, Opus. The run: `records/cc/instructions/cc_instruction_audit_p4_portion2_2026_12_18.md`; commits landing
> `dfbad2a6b7`, predictions `c1bc06a970`, counter `bdb4e48afb` (the one-cherry-pick re-add), freeze `010f5694dc`,
> revert `c58ba5c461`, report `541120a17d` (`records/cc/reports/cc_report_audit_p4_portion2_2026_12_18.md`).

## 1. At the objects

- `git diff 80119c39dd c58ba5c461 -- src` is empty: the code is as it was.
- The check script re-run on the clone prints the run's lines:
  `population A: scores 361 (full 361); DEAD 246, ALWAYS-TRUE 53, ALWAYS-FALSE 84, MIXED 177; predictions met 525 of 560`;
  `population B: scores 23 (full 11, skipped 12); DEAD 246, ALWAYS-TRUE 52, ALWAYS-FALSE 76, MIXED 186; predictions met 522 of 560`;
  `rows 560, sites 560, counts 1120, predictions 1120, problems 0`.
- Departures, all declared in the report: `forwardoverride.cpp:87` wrapped as `static_cast<bool>(reread)` (a
  `std::function`; the first build failed on it); builds through a scratch `.bat` that loads the compiler environment.
- Twelve of the 23 large scores were skipped (over 4,000 events), not five as the Cowork side first told the user.

## 2. What the counts show

1. **The verdicts' arm reading holds at run time.** 246 of 560 branches never ran on either set, the same 246 on
   both; no row is dead on one set and live on the other. 168 of them sit in units the settling table gives no arm
   (the legacy function resolver, relational labels, the slice decoder and the like), as the verdicts said.
2. **78 DEAD rows sit in units the settling table marks live.** They fall in three kinds:
   (a) paths the sets do not contain: the pedal-window paths of `regiontonecollector.cpp` (no pedal marks in either
   set, as in the first portion); (b) options the record arm never passes: `excludeLookAheadOnDenseStart`
   (`regiontonecollector.cpp:184-202`); (c) code that is legacy in fact: the sub-boundary detectors
   (`regiontoneprimitives.cpp`), `tonicizationlabeler.cpp`, `sparsechordrefinement.cpp`, `keyModeIsMajor`. Kind (c)
   is the settling table's known weakness (pass 2's rule 8 points; repaired at portion 3's opening). One row is
   unreachable by the code itself: `regiontonecollector.cpp:361` is ruled out by line 359 (a comment-free dead
   fallback; class 1 cleanup, to the fix plan's group E with the comment fixes).
3. **The key-signature prior is flat on every call.** `jointadapter.cpp:287` and `:291` are always false and `:303`
   always true, on both sets: no tested score declares a mode, so the prior uses table 5's `none` row, which holds
   only `BASE`, and every key gets log(1/24). At run time the key signature has no effect on the initial key. This is
   finding F-3-2 (adjudicated class 1, fix plan), now confirmed on 384 scores; no new finding.
4. **Two memo caches never hit:** `jointdecoder.cpp:653` and `:661` (the candidate and content caches) are always
   false on both sets. No output effect; noted for the fix plan's cleanup, no question.
5. **The prediction misses (35 on A, 38 on B)** are the prediction's, not the code's: guards and back-off levels the
   sets exercise more or less than read (the back-off parent rows of `jointprimitives.cpp` 547 to 587 are live; the
   fermata map always supplies a probability, so `jointadapter.cpp:496` never runs). Each was looked at its line.

## 3. The portion's state

The blind pass (2,643 rows; P6 1 in 120), its adjudication (ruled 2026-12-17, 22:49), pass 2 (ruled 2026-12-18,
12:31; error 15 in 2,643), the gap rows (86, adjudicated under ruled routes) and P4 are done. The findings are carried
by the fix plan; the harvest list is the pass-2 adjudication's §8. Open into portion 3: the settling table's repair,
the inventory regenerated, DT-23 reclassed.

**Put to the user:** certify the second portion (L2) as audited, its findings carried by the fix plan, with the
harvest list. *Recommended: yes.*
