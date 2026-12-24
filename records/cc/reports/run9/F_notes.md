# F — notes (as returned by piece F, run 9; saved by the session)

- Base: the worktree's local commit "local: S-1" (the landing plus `run9_S-1_corrected.patch`), never pushed.
- `jointdecoder.cpp` and `jointdecoder.h` restored to `38e4a290b0^` (P5's parent): `git diff 38e4a290b0^` on both is
  empty, blobs `96cad6f932` and `7983bedc83`. No commit after P5 touched them or the CMake file.
- Symbols removed: `ContentScoringPool`, `decodeThreadCount`, `setDecodeThreadCount`, `decodeContentScoreCount`,
  `decodeWorkerBatchCount`, `segmentContentScoreOf`; the statics `s_decodeThreadOverride`, `s_decodeThreadEnv` (the
  `MUSE_JOINT_DECODE_THREADS` read), `s_decodeContentScores`, `s_decodeWorkerBatches`; P5's includes.
- Tests removed: `JointParallelDecodeTests.DecodeIsBitIdenticalAtEveryThreadCount`, `.SharedChordCacheGivesTheSameDecode`,
  `.ThreadCountResolution` (the file deleted); S-1's `decodeThreads` header field and its test expectation.
- P5 had removed the decoder's `contentCache`; restoring P5's parent brings it back ("the form P5 replaced").
- Committed records that still name P5 or its symbols, left unedited (rule 1): `OPEN_ITEMS.md`, `open_items/OI-387.md`,
  `open_items/OI-426.md`, the run 7, 8 and 9 instructions, run 7's report and records under `records/cc/reports/run7/`
  and `run8/`, `records/cowork/fix_plan/run9_S-1_corrected.patch`, `records/cowork/rulings/cowork_rulings_log.md`. No
  source comment in `src/` or `tools/` names P5 after the patch.
- `records/cc/reports/run8/S_tools/run_span_study.py` still sets `MUSE_JOINT_DECODE_THREADS`; after F nothing reads it.
