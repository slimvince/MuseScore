# P — prediction (written before any change or measurement; #17b)

Piece P of run 8 of the fix plan: where the decode's time goes. Base: the landing
`bc23390e63731bb56ef4b878a25749a26bb5fe1f` (worktree `C:/w8/P`). Written 2026-12-23 11:21 +01:00, after reading the
code only; nothing changed, built or run before it.

## What I will change

One patch, `P-1.patch`, for the profile build only (act 5; never committed, never applied to the main tree):

- a new header `src/composing/analysis/joint/jointprofile.h` (header-only; no `CMakeLists.txt` change): `enabled()`
  reads `MUSE_JOINT_PROFILE` once and is true only for the exact value `1`; stage and counter lines go to stderr in
  the form `[joint-profile] stage=<name> ms=<ms> n=<intervals>` and `[joint-profile] counter=<name> value=<v>`,
  plus one `[joint-profile] context ...` line per decode;
- `decodePiece` (`jointdecoder.cpp`): `std::chrono::steady_clock` timers, accumulated per stage over the whole decode
  and printed once at its end: setup (the emission-input table), candidate generation (`candidates(i, j)`), the
  content items, the content scoring (`pool.run`), the transition pass split into the per-boundary summary, the
  key-change pre-pass, the cadence and entry terms, the initial segment, the same-key chord-transition queries
  (`chordTransLogp`), the same-key comparison, the key-change term, the state update, and the exact-tie path walks
  (nested inside the others); the terminal choice and back-tracking. Counters are local variables of `decodePiece`,
  touched only on the calling thread (none in the parallel stage); the emission, spelling, content-score and
  worker-batch counts are read as deltas of HEAD's existing counters (`emissionLogpCallCount`,
  `spellingLogpCallCount`, `decodeContentScoreCount`, `decodeWorkerBatchCount`), which cost the same in both builds;
- `computePosteriorSlice` and `assembleNotationRecord`: one stage line each;
- `produceNotationRecord` (both overloads) and `tools/batch_analyze.cpp` (`runJointInference`, `main`'s
  `initModules` and `loadScore`): one stage line per step (tables, vocabulary, adapter, facts, decode, render,
  write);
- nothing printed and no timer read when the variable is not `1`; no output byte changes either way.

To split the same-key chord-transition queries from the comparison without a clock read per pair, the profile build
computes a candidate's chord-transition values into a reused buffer first, then runs the unchanged comparison over
them: the same doubles in the same order (`pck.second + wChord * value + stay`), so the decode is unchanged; act 5's
byte-identity check tests that.

## What I will measure myself

Only that the commands I hand to act 7 start and write what I say, on HEAD's start copy
(`<scratchpad>/bin/batch_analyze.exe`), one process at a time, under whatever load the other pieces put on the
machine (recorded; no timing of mine is a finding).

## Premises

1. **FACT, verified at the code:** `batch_analyze --joint-inference` runs `runJointInference`
   (`tools/batch_analyze.cpp:5301-5338`): `JointTables::loadEmbedded`, `Vocabulary`, `selectedWeights` +
   `FittedAdapter::loadEmbedded` (which loads the embedded tables a second time, `jointadapter.cpp:181`),
   `buildAdapterFacts`, `decodePiece(…, 4, …)`, `writeJointInferenceJson`. It does **not** run
   `produceNotationRecord`, `assembleNotationRecord` or `computePosteriorSlice`. The producer
   (`jointnotationproducer.cpp:33-86`) runs the same steps plus `assembleNotationRecord`, which calls
   `computePosteriorSlice` (`jointnotationrecord.cpp:261`). In `batch_analyze` the producer is reached only through
   `--dump-joint-probe --joint-probe-key-menu` (`batch_analyze.cpp:4140-4141`), which also runs the legacy region
   path. So the brief's path from `produceNotationRecord` is timed in two parts: act 7's `--joint-inference` runs
   (everything but the slice) and a producer-route run (the slice and the record assembly).
2. **FACT, verified at the code:** `decodePiece`'s stages (`jointdecoder.cpp:822-1224`): per boundary j, [1] the
   candidate states of each live segment [i, j) (`candidateStates`, cached under a string key) and the content items;
   [2] the content scores in parallel (`ContentScoringPool::run`); [3] the sequential transition pass. In [3], for
   each candidate, the same-key chord transition loops over every class of the predecessor key at boundary i
   (`sm.perClass`) and calls `adapter.chordTransLogp` once per pair; that function builds strings per call
   (`prev.key()`, `Node::ofClass(cls).keyStr()`, `firstBucket`'s `std::set`, `apportion`'s cache key)
   (`jointadapter.cpp:369-406`, `197-268`), and the loop builds a `stateEnc` string per pair.
3. **FACT, measured by run 7** (`records/cc/reports/run7/timings/timings_summary.md`): Brandenburg 4 III
   `--joint-inference` took 101,102 ms at one thread and 101,361 ms at the default (one run each, no range). If the
   parallel stage [2] took a share p of the one-thread time and ran on 24 threads, the default would be about
   (1 − p) of it; the two times are within 0.3 %, so p is small (below about 5 %) — **unless** the workers did not
   take part on that score (unverified; the worker-batch counter will show it).
4. **ASSUMPTION:** the transition pass [3] holds most of the decode's time on Brandenburg 4 III, and within it the
   same-key chord-transition queries (`chordTransLogp`, called once per (predecessor class, candidate) pair) are the
   largest part.
5. **ASSUMPTION:** the exact-tie path walks (`prefixSig`, whose cost grows with the path's length) fire, but take a
   small part of the time.
6. **ASSUMPTION:** score loading and `buildAdapterFacts` are a small part of the process's time on the two large
   scores, and the larger part on the chorale (process start-up, module initialization and import dominate a short
   decode).
7. **ASSUMPTION (the profile's own cost):** the profile reads the clock a few times per candidate and per segment,
   never per (predecessor, candidate) pair except on an exact tie; its overhead is below 1 % of the decode on the two
   large scores.

## What I expect (figures; each an assumption until act 7)

| score | thread setting | process wall | decode share of process | transition pass share of decode | chord-transition queries share of decode | content scoring share of decode | candidate generation share | tie walks share | back-tracking share |
|---|---|---|---|---|---|---|---|---|---|
| Brandenburg 4 III | 1 | 95–110 s | ≥ 90 % | 70–95 % | 40–80 % | 2–10 % | 1–5 % | < 10 % | < 1 % |
| Brandenburg 4 III | default | within 3 % of the 1-thread time | ≥ 90 % | 75–97 % | 40–80 % | 1–5 % | 1–5 % | < 10 % | < 1 % |
| K279-1 | both | 15–35 s (run 7's produce on it: 26.7 s) | ≥ 80 % | 60–95 % | 30–80 % | 2–15 % | 1–5 % | < 10 % | < 1 % |
| bwv66.6 | both | 1–5 s | < 50 % | 50–95 % | 20–80 % | 2–20 % | 1–10 % | < 10 % | < 1 % |

Counters: worker batches 0 at one thread and above 0 at the default; content scores the same at both settings;
emission queries per decode at most 3 × 72 = 216 (P4's table: 3 categories × the distinct (mc, ap, dp, tied)).
The producer route: the posterior slice is below 10 % of the producer's time on each score (it scores about 24 +
|vocabulary| candidates per committed segment, against the decode's every candidate of every segment).

Cost: the profile's process wall time lies within HEAD's three-run range at each setting on the two large scores; on
the chorale the range is dominated by start-up noise and the check may need to be stated as a bound.

**What a speed change would then target (prediction):** the transition pass's per-pair string work — the
chord-transition query and the state encoding — not the content scoring that run 7's P4 and P5 changed.
