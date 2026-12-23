# P5 — prediction (written before any change; #17b)

Piece P5 of run 7 (OI-387's remedy 5: the decoder's content scoring in parallel). Base: the landing `002bda6af7`
with P4's two patches applied first (P4-1, then P4-2, from `<scratchpad>/P4/`), because P5 touches the lines P4-2
changed in `decodePiece` (the `content` lambda) and `segmentContentScoreWith`. **P5's patch must follow P4-2.**
No worklist rows (the worklist has no row with piece P5).

## What the decoder does today (read at the code, on P4-2)

`decodePiece` (`src/composing/analysis/joint/jointdecoder.cpp`) loops over boundaries j = 1..N (sequential: V[j]
reads V[i] for i < j), then over segment starts i in [j-4, j) whose V[i] is live, then over the candidate states of
(i, j). For each candidate it calls `content(i, j, state)` (the weighted within-segment content score: the emission,
spelling, bass, missing-factor and boundary features of the segment's notes, each feature a running sum, then the
five weighted terms through `neumaierSum`), then the transition terms (prior, entry, same-key chord transitions,
key change, cadence) and the §5 comparison into V[j]. The content score depends only on (i, j, state) and the
piece, never on V; so every content score of one boundary j can be computed before that boundary's transition
pass. `contentCache` (string-keyed) is never hit: each (i, j) is visited once and its candidate states are distinct.

## What I will change (one patch, P5-1, stacked on P4-2)

1. Per boundary j, in three steps: (a) sequentially, the candidate states of every live segment ending at j (the
   same `candidates(i, j)` calls, the same order), each with what its scoring reads (its class, its `ChordInfo`
   resolved through `ChordCache::get` — a cache hit, since `candidateStates` already resolved it — and the segment's
   sounding pcs); (b) **in parallel**, every one of those content scores, each score computed wholly by one thread
   through the one scoring function (`segmentFeatures` + `weightedContent`, unchanged arithmetic; no sum is split
   or reduced across threads); (c) sequentially, the transition pass exactly as today, reading the scores in the
   candidate order. `contentCache` and the `content` lambda go (never hit).
2. `segmentFeatures` takes the resolved `ChordInfo` instead of the `ChordCache` (so no thread writes a shared
   cache); `segmentContentScoreWith` (P4's) resolves it and calls the same path (#6: one scoring path).
3. A small pool of worker threads per decode: made on first need, at most min(thread count, work items) threads take
   part in a batch (the calling thread is one of them), joined at the decode's end; each worker applies the calling
   thread's floating-point environment (`std::fegetenv` / `std::fesetenv`) before it takes an item.
4. The thread count: `setDecodeThreadCount(n)` (tests; 0 restores the default), else the environment variable
   `MUSE_JOINT_DECODE_THREADS` (an integer >= 1, read once at start-up, as `MUSE_JOINT_KEY_WIRING` is; batch_analyze
   and the test executables honor it with no change to `tools/batch_analyze.cpp`), else
   `std::thread::hardware_concurrency()` (1 if unknown). No existing thread-count setting was found (`git grep` over
   `src/composing`, `src/notation/internal`, `tools/batch_analyze.cpp`: no `hardware_concurrency`, `std::thread`
   or thread setting).
5. Two test-visible counters in the decoder (the P4-1 pattern): content scores computed by decodePiece, and batches
   handed to worker threads.
6. New test file `src/composing/tests/joint_parallel_decode_tests.cpp` and its `CMakeLists.txt` line.

## Expected effect

| | a8 | analysis output (.ours.json, act 2's baseline) | snapshot goldens | another tool's recorded figure |
|---|---|---|---|---|
| P5-1 | no move | no move (bit-identical decode at every thread count) | no move | none |

**Neutral.** Every existing composing, notation and pipeline snapshot test passes unchanged; the Baroque, Jazz and
Default passes are byte-identical to act 2's baseline at the default thread count, with
`MUSE_JOINT_DECODE_THREADS=1`, and with `MUSE_JOINT_DECODE_THREADS=24` (this machine's `os.cpu_count()`).

**The new tests (quantitative):** on bwv324 and bwv352, identity and selected weights, the decode at 2, 3, 7 threads
and at more threads than any boundary's work items equals the 1-thread decode in every field, doubles compared bit
for bit (and the posterior slice of the result likewise); the content-score count is the same at every thread
count (each score computed exactly once); the worker-batch count is 0 at 1 thread and > 0 at 2 and more. Before
the patch the test file does not compile (it uses only the new interface); the assertion that would fail there is
"worker batches > 0 at 7 threads" (the code before has no parallel path).

**Timing (ASSUMPTION — not measured; P5 cannot build):** the content scoring is a fraction p of the decode after
P4-2, the transition pass (same-key chord transitions per predecessor class, key change, cadence, string keys) stays
sequential. I assume p between 0.3 and 0.7 (point 0.5). Amdahl at 24 threads: speed-up of the decode 1.4x to 3x
(point about 1.8x) at the default against `MUSE_JOINT_DECODE_THREADS=1`; at 1 thread, within 5 % of P4-2 (faster or
equal: `contentCache`'s string keys go). Direction: faster at the default; magnitude below 4x. Not the paste-2
estimate of about 10x "on the scoring" alone, because the whole decode is timed.
