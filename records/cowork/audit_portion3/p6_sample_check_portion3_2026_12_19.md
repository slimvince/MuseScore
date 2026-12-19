# P6: the sample check of the third portion's blind pass, 2026-12-19

> Cowork, Opus (`claude-opus-5-5`). The pass: commits `f1e0d8f821` (row list), `47e48b8360` (freeze), `d0690ca87c`
> (report), `74106d3ebf` (records). Seed `16180339`, recorded on the device's progress file before the draw
> (2026-12-19, 09:07). The draw: `random.Random(16180339).sample` of 120 over the row list's 1,179 addresses in its
> order (`p6_sample_addresses_seed_16180339.txt`).

## 1. At the objects

- The seven form checks re-run on the clone at the freeze commit print the run's lines, 0 problems each: batches 1
  to 6, 295, 203, 182, 139, 103 and 257 rows; batch 7, 42 statements, 36 searches, remainder 1,088 hits; findings
  8, 27, 22, 10, 24, 26 and 45 (162).
- `git diff 541120a17d 74106d3ebf -- src` is empty. The row list's blob is `bf6cf068…`, as pinned.

## 2. The sample

By batch: 1 26, 2 23, 3 18, 4 15, 5 8, 6 30. By word: FACT 27, DEAD 24, ASSUMPTION 17, PUBLISHED 13, UNCLEAR 11,
ESTABLISHED 10, SURVIVES 7, RULED 3, DUPLICATED 1, and 7 rows routed away (`-`).

Each row was read at its code against the dispatch's own definitions (§4). The reach claims behind the 24 `DEAD`
rows were checked by `git grep` over `src/`: the vocabulary and progression recognizer, the functional cadence
detector, the modulation decision and the grouping layer have no caller outside their own files and the tests; the
batch tool's joint path calls only `joint/`.

**Disagreements: 0 in 120.** Wilson upper bound 3.1%, under the 5% threshold: **the verdicts stand.**

Three readings the adjudication should weigh (not counted as errors, each defensible under the rubric):
1. **Fields written only by tests.** Batch 1 calls the vocabulary's input fields (`bassPc`, `localTonicPc`) and
   batch 5 the grouping output's fields `PUBLISHED` (an intended L3 consumer exists), where batch 4 calls the
   progression recognizer's output fields `UNCLEAR` (its only named consumer is L2's decision, which L3-S38 bars).
   The difference follows the consumer each names, but the adjudication should apply one rule.
2. **Display conventions** (`jointrender.cpp:72`, `:76`): the sigil conditions are `ASSUMPTION` (no statement fixes
   a writing convention inside the analysis); `FACT` by the definition of the notation would also be a reading.
3. **The suggest query** (`harmonicvocabulary.cpp` 200, 554, 591): routed `WRONG:outside` as a tool beside the
   analysis.

## 3. The run's notes

- Batch 7 ran one Grep over `tools/audit/specaudit/` and saw the file names of earlier portions' tables, no content:
  a breach of §2's reads by name only; no verdict or statement rests on it.
- Batches 1 and 4 read the L3 specification in parts, not whole. Their 41 sampled rows show no error from it.
- The session ran on Sonnet; it wrote no verdict. All fourteen subagents ran on Opus.
- A hook refused `git diff --no-index`; act 1 compared by blob instead (equal).
- **A slip of this session:** a `grep -c` on the device's progress file, to confirm the seed line, read the working
  tree with a shell utility against the read rule. Read only; nothing changed.

Next: the adjudication of the 162 findings, then the harvest, pass 2 and P4.
