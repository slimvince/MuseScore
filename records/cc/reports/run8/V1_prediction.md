# V1 prediction (written before any review read beyond the instruction and a file listing)

**What I will review** (act 8, V1): the measurements of run 8 — I's inventory against the code, S's validation and study
(not run: S-1 held; I review only what S produced and the held record), D's grader establishment (E1, G1–G3, E2), P's
profile (acts 5 and 7), R's audit — asking for each: is each premise verified where claimed, is each figure quoted from
a generated file, does each finding follow from its evidence, and is every whole-score run listed (rule 11). I measure
nothing, build nothing, run no analysis process; I read files and may run `git grep` / `git show` read-only, and small
scratchpad scripts that only read scratchpad files.

**Premises**
- P1 (verified from the task message): S-1 was held, so act 6's validation, pilot, study and S's act-7 cost runs did
  not run. Any S study figure appearing as a finding would be a first-kind point.
- P2 (unverified): D's establishment ran on a whole-score run made for it (E1/E2) — that run must appear in the
  rule-11 list (the report is not written yet; I can only check the line files carry wall times).
- P3 (unverified): P's profile is established only if its total wall time lies within HEAD's range at each thread
  setting, or its overhead is stated as a bound (P brief item 4).
- P4 (unverified): R's savings are split into measured and estimated as the brief requires.

**What I expect to find**
- I: callers.csv covers the listed entry points; I expect 1–3 omissions or `span_today` statements that are
  inferred rather than read (e.g. Tune as, status bar), and the OI-401 cache premise verified at the code.
- D: the grader reproduces run 1's figures exactly or after run 6's counting change — I expect either exact
  reproduction or a stated residual; probability ~30 % that some figure is matched only "after" an adjustment not
  named in the brief (would be a first-kind point).
- P: the profile's overhead at the default thread count is likely outside HEAD's range on at least one score (≈40 %)
  — then it must be stated as a bound; the decode's DP/content scoring stage takes the majority (>50 %) of wall time.
- R: a few savings are hand-computed from act-2 times; I expect at least one figure in audit.md not traceable to a
  generated file (≈50 %).
- Rule 11: I expect 1–2 whole-score runs (P's act-5 check builds/self-checks, D's E1/E2, R's act-7 snapshot runs)
  recorded without a wall time somewhere.
- Overall: 0–3 first-kind points.
