# Piece F (run 9): prediction, written before any change or measurement

Written 2026-12-23, before the base (S-1) is applied in `C:/w9/F` and before any edit. Reads so far: `git show
38e4a290b0` (whole), `git log 38e4a290b0..c38c69fcb2` on the five paths, `git grep` at the landing over `src` and
`tools` (`tools/audit/` included) and outside them, the S-1 patch at
`c38c69fcb2:records/cowork/fix_plan/run9_S-1_corrected.patch`. Scratch copies: `p5_diff.txt`, `later_log.txt`,
`since_p5_stat.txt`, `prep5_vs_landing_stat.txt`, `grep_landing.txt`, `grep_records.txt`, `S1_view.patch` in this folder.

## What I will change

One patch, `F-1.patch`, against the worktree's local commit "local: S-1" (landing + S-1 corrected):

1. `src/composing/analysis/joint/jointdecoder.cpp` and `src/composing/analysis/joint/jointdecoder.h` restored to
   their content at `38e4a290b0^` (P5's parent), i.e. P5's hunks reversed exactly: the sequential content scoring
   through the `content` lambda with its `contentCache` (keyed `i,j,stateEnc`), `segmentFeatures` taking
   `ChordCache&` again, `segmentContentScoreWith` calling `segmentFeatures` directly; the includes P5 added
   (`<atomic>`, `<cfenv>`, `<condition_variable>`, `<cstdlib>`, `<exception>`, `<functional>`, `<mutex>`,
   `<thread>` in the .cpp; `<cstdint>` in the .h) removed; the header's doc comments as before P5.
2. `src/composing/tests/CMakeLists.txt`: the line `joint_parallel_decode_tests.cpp` removed.
3. `src/composing/tests/joint_parallel_decode_tests.cpp` deleted (its three tests:
   `JointParallelDecodeTests.DecodeIsBitIdenticalAtEveryThreadCount`, `.SharedChordCacheGivesTheSameDecode`,
   `.ThreadCountResolution`).
4. `tools/batch_analyze.cpp` (S-1's span-study header): the `"decodeThreads":<joint::decodeThreadCount()>` field
   removed, so the header reads `..."declaredMode":"…","segCap":4,...`.
5. `tools/test_batch_analyze_span_study.py`: `"decodeThreads"` removed from the header field list it checks.

No new test (the outputs must be unchanged).

## Symbols P5 added (all removed by the patch)

`ContentScoringPool` (class), `decodeThreadCount()`, `setDecodeThreadCount(int)`, `decodeContentScoreCount()`,
`decodeWorkerBatchCount()`, `segmentContentScoreOf(...)` (anonymous namespace), the statics
`s_decodeThreadOverride`, `s_decodeThreadEnv` (the `MUSE_JOINT_DECODE_THREADS` read), `s_decodeContentScores`,
`s_decodeWorkerBatches`; in `decodePiece` the local `ContentItem`, `CandidateList` alias, `contentItems`,
`contentScores`, `contentFirst`, `contentCand`, `pool`, `scoreItem`; the test file and its CMake line.

## Premises

- P1 **verified**: no commit after P5 touched `jointdecoder.cpp`, `jointdecoder.h` or `src/composing/tests/CMakeLists.txt`
  (`git diff --stat 38e4a290b0 c38c69fcb2` over `src/composing/analysis/joint/` and the CMake file shows only
  `jointrender.h`; the log over the five paths shows only `2efc3a0315`, which touched `tools/batch_analyze.cpp` and
  `tools/test_batch_analyze_B2_2.py`, not P5's files). So "the form P5 replaced" is exactly `38e4a290b0^`'s content of
  those three files; no later change has to be kept.
- P2 **verified**: P5 did not touch `tools/batch_analyze.cpp`; the only reader there is S-1's header line
  (`S1_view.patch` lines 996–997) and the only test expectation is S-1's field list (line 1309). No other reader of any
  P5 symbol in `src/` or `tools/` (`tools/audit/` included) at the landing besides `jointdecoder.*` and the P5 test file
  (`grep_landing.txt`).
- P3 **verified**: `tools/batch_analyze.cpp` includes `<cstdint>` itself (line 23 at the landing), so removing
  `<cstdint>` from `jointdecoder.h` cannot break it; no other file changed since P5 except `jointrender.h`, and all
  other includers compiled against the pre-P5 header before P5. (Compile not run by me: rule 6, the session builds.)
- P4 **verified (by committed record)**: P5 changed no output (run 7 report, `records/cc/reports/cc_report_fix_plan_run7_2026_12_22.md`
  lines 15, 298–299: "P4 and P5 change no output, as required"); hence restoring the pre-P5 code changes no output.
  The pre-P5 sequential path scores the same candidates through the same `segmentContentScoreWith` →
  `segmentFeatures` → `weightedContent` on one thread; the `contentCache` only memoizes identical calls.
- P5 **unverified**: the span study's runner (`records/cc/reports/run8/S_tools/run_span_study.py`) only sets/unsets the
  environment variable `MUSE_JOINT_DECODE_THREADS`; after F it is read by nothing and is harmless. It does not read
  the header's `decodeThreads` field (git grep found no such read). Not run by me.

## What I expect

- The patch applies on "local: S-1" and touches exactly the six files of the brief's heading (one deleted).
- `jointdecoder.cpp`/`.h` after the patch are byte-identical to their `38e4a290b0^` blobs (checked by `git diff
  38e4a290b0^ -- <file>` being empty in the worktree).
- Diff size about −292/+29 lines in jointdecoder.cpp, −24/+? in the .h (P5's stat reversed: 569 insertions, 26
  deletions across the four src files → the patch removes ≈569 and adds back ≈26 there), plus 1–2 lines each in
  `batch_analyze.cpp` and the test.
- Neutral: every analysis output byte-identical to act 2's baselines (Baroque joint + legacy, R's legacy dump) and the
  span study's per-file header differs only by the absent `decodeThreads` field (which is not an analysis output).
- Suite: composing count = the start count minus 3 (P5's three tests), all passing; notation and pipeline snapshots
  unchanged.
- The proof search `git grep -n -e decodeThreadCount -e setDecodeThreadCount -e MUSE_JOINT_DECODE_THREADS -e
  ContentScoringPool -- src tools` finds nothing in `src` or `tools` after the patch. Outside `src`/`tools`, committed
  records still name P5 or its symbols (the 24 files of `grep_records.txt`: `OPEN_ITEMS.md`, `open_items/OI-387.md`,
  `open_items/OI-426.md`, run 7/8/9 instructions and reports, run 8's `S_tools/run_span_study.py` and S-1 patches,
  the rulings log); those are records and are not edited (rule 1).
- Decode wall time: no measurable change expected (run 7 measured P5 at 106 s → 101 s, one run each, not established);
  not measured by me.
