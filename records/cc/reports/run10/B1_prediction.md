# B1: prediction (written before any change; not edited afterwards)

Landing `0256de7116`, worktree `C:/w10/B1`.

## What I will change

**B1-1 (the span).**
- A small type `AnalysisSpan` in `jointfactadapter.h` (B1-2's reader needs it there too): `AnalysisSpan::wholeScore()`
  or `AnalysisSpan::ticks(start, end)`; no public default constructor, so neither an omitted argument nor `{}` compiles.
- The growth mode's `spanStudySubPiece` moves from `tools/batch_analyze.cpp` into the module as the one sub-piece
  construction (principle 6); the batch tool calls it.
- The score overload of `produceNotationRecord` takes the span, required, before `excludeStaves`. Whole score: the
  present path, unchanged. A tick range: whole-piece facts, cut to the events overlapping the range, decoded with the
  whole piece's `sigFifths` and `declaredMode`; all events = the whole piece itself, as the growth mode does.
- `notationRecordProduceCount` counts whole-score requests only; new `notationRecordSpanProduceCount` counts the others.
- Every existing caller passes `AnalysisSpan::wholeScore()`.
- New test file `src/composing/tests/joint_span_tests.cpp`.

**B1-2 (the span read), not begun until B1-1 is returned.** `buildAdapterFacts` with a tick range reads only what the
span needs.

## Premises

| # | Premise | State |
|---|---|---|
| P1 | The only callers of the score overload are the 4 bridge sites, `batch_analyze.cpp:4213` and the 4 test files the brief names (12 test calls) | verified: `git grep` over `src/` and `tools/` at the landing |
| P2 | `prepare()` of a sub-piece reads nothing but its own notes and events | verified: `jointdecoder.cpp:93-151` |
| P3 | Events are disjoint and ascending, so the events overlapping `[events[e0].start, events[e1-1].end)` are exactly `[e0, e1)`: a tick range taken from a growth-mode span gives the growth mode's span | verified: `jointfactadapter.cpp:458-491` (consecutive elements of one sorted set of bounds) |
| P4 | The two cut constructions are the same function, so B1-1 with a growth-mode range equals the growth mode's decode | follows from P2 and P3; to be tested |
| P5 | No golden or pinned value depends on the count of span requests | verified by reading: the counter's readers compare differences, and no caller makes a span request |
| P6 | For B1-2: ap/dp of a note at the span's edge depend on the same part's neighboring onset outside the span; an event boundary inside the span can come from a note that began before it | verified: `jointfactadapter.cpp:279-320, 458-463` |
| P7 | For B1-2: a reader can get P6's neighbors without reading the whole piece | unverified |

## What I expect

- **B1-1 is neutral:** the suite's old counts plus my new tests, all passing; Baroque joint outputs and `--span-study`
  growth and facts outputs on sampled chorales byte-identical after rule 12's removals (0 differing files).
- A tick range's record: every segment inside the range when the range's edges are event edges; equal, segment for
  segment, to the sub-piece's decode. A range covering every event equals the whole-score record exactly.
- **B1-2:** with the notes sounding into the span and each part's neighboring onsets read, every field outside
  `approachPcs`, `hasNext` and `fermCtx` equal (0 differences). If the reader keeps notes the sub-piece construction
  leaves out (a note sounding in from before the span), `overlapPcs` and `approachPcs` would differ; I expect to have to
  drop those notes after the lattice is built to keep parity, and then expect 0 readings to differ. Confidence in 0
  field differences on the DCML movements (multi-staff parts, cross-staff voices): moderate; one or two causes of
  difference to be found and handled is likely.
