# P4 — prediction (written before any change; #17b)

Piece P4 of run 7 (OI-387's remedy 4: each note's emission inputs once per decode). Base: the landing `002bda6af7`.
No worklist rows (the worklist has no row with piece P4).

## What the decoder's inner loops recompute today (read at the code)

`decodePiece` (`src/composing/analysis/joint/jointdecoder.cpp`) scores every candidate (segment [i,j), key, class)
through `segmentFeatures`, cached per (i, j, state) only. With seg_cap 4, every note is rescored once per
(segment containing it) x (candidate state of that segment). Per note, per such evaluation, it recomputes:

1. `noteCategory(n.pc, mem, tonic, isMajor)` — builds a `std::string` ("member" / "within" / "outside").
2. `adapter.emissionLogp(cat, kMcName[n.mc], kMvName[n.ap], kMvName[n.dp], n.tied)` — builds the display key
   `emitDisplay(...)` (four string concatenations), hashes it into the emission rows map, may build the context
   chain, then a string-keyed find of the category. Its value depends on the note only through (mc, ap, dp, tied)
   and on the state only through the category (3 values).
3. `adapter.spellingLogp(spellingBin(n.lof - pcToFifths(tonic), isMajor), isMajor)` — builds the bin string and
   does string-keyed finds. Its value depends on the note only through lof and on the state only through the key
   (24 values).

Per event, per evaluation: `adapter.boundaryLogp(kMcName[mc], e == i, evFermCtx[e])` — two string-keyed finds;
its value depends on the event and on whether e is the segment's first event (2 values).

(Also recomputed per state, but not a note's or event's own input, so left alone here and named in the notes: the
bass term's `bassLogp` per event (class- and key-dependent), the `facPc` map built per call, `cache.get`'s string
key, and the decoder's own `contentCache` / `candCache` string keys.)

## What I will change

**P4-1 (instrument, neutral):** two test-visible counters in `jointadapter.{h,cpp}`: how many times
`FittedAdapter::emissionLogp` and `FittedAdapter::spellingLogp` have run in the process (relaxed atomics, the
`notationRecordProduceCount()` pattern). No result changes.

**P4-2 (the remedy):** in `jointdecoder.cpp`, a per-decode table of each note's inputs, built once:
- per note (only the notes `notesByEvent` holds, exactly the notes scored today): the emission log-probability for
  each of the three categories, and the spelling log-probability under each of the 24 keys;
- per event: the boundary log-probability as first event and as not-first event.
Each value is the SAME adapter call with the SAME arguments as today (filled through small local memos keyed by the
adapter call's own arguments, so each distinct call is made once). `segmentFeatures` reads the table instead of
calling the adapter; the sums add the identical doubles in the identical order into the same accumulators, so the
results are bit-identical. The category becomes an index through one new primitive `noteCategoryIndex` in
`jointprimitives.{h,cpp}`, which `noteCategory` then delegates to (#6, one path). `decodePiece` builds the table
once per decode; `computePosteriorSlice` builds it once per call (it no longer calls the public
`segmentContentScore` per candidate, but the same internal scoring function); the public diagnostic
`segmentContentScore` builds it for its own span.
New test file `src/composing/tests/joint_emission_inputs_tests.cpp` + its `CMakeLists.txt` line.

## Expected effect (per patch)

| | a8 | analysis output (.ours.json, act 2's baseline) | snapshot goldens | another tool's recorded figure |
|---|---|---|---|---|
| P4-1 | no move | no move | no move | none |
| P4-2 | no move | no move (bit-identical decode and slice) | no move | none |

Both patches are **neutral**: no a8, analysis output, golden, or side figure moves. Existing composing tests,
including the bit-exact slice-vs-`segmentContentScore` tests and the decode parity tests, pass unchanged.

**Counts (the new test, quantitative):** after P4-2, during one `decodePiece`, `emissionLogp` runs exactly
3 x (the number of distinct (mc, ap, dp, tied) among the scored notes) times (at most 3 x 72 = 216), and
`spellingLogp` exactly the number of distinct (lof - pcToFifths(tonic), mode) pairs over the scored notes and the
24 keys; both counts are the same at seg_cap 1 and seg_cap 4. On P4-1 alone (the code before) the emission count
is at least the number of scored notes times the number of finite-or-invalid content evaluations per note, i.e.
thousands on a chorale, and it grows with seg_cap: the test fails there.

**Timing (prediction, ASSUMPTION — not measured):** one `batch_analyze --joint-inference` decode of Brandenburg 4 III
(paste 2: 141.7 s) falls by 30 % to 70 % (point estimate about 50 %), since the per-note string building and
string-keyed lookups leave the innermost loop but the per-state costs listed above stay. Direction: faster;
magnitude below a factor of 4.
