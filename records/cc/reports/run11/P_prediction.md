# P: prediction (written before any change, build or measurement; not edited afterwards)

Base `9717475ec2`, worktree `C:/w11/P`. Read so far: the instruction's §1 and P's, U's, O's, Z's and M's briefs;
`note_model.h/.cpp`, `jointfactadapter`, `jointnotationproducer`, `jointboundedspan`, `Piece::prepare` and the factors in
`jointdecoder.cpp`, `computeModalReading`, the `--span-study` handler, the four tests the brief names, the engraving's
`tick2measure`, `measureByTick`, `setUpTempoMap`, `TimeSigMap`, and run 10's held B1-2 with its findings.

## What I will change

- **P-0** (instrument only): in `note_model.h/.cpp` a scoped, per-thread recorder; each place that collects notes, builds
  facts, the grid or the bar map, searches bars or counts the modal reading tells it the tick of every measure, note, event
  or entry it reads or makes, and how many per pass. Nothing is recorded unless a recorder is alive. The product mode can
  write the record.
- **P-1**: `NoteModel` walks only the measures of its loaded span (and the one before), and reaches a tied note's start by
  the tie; `buildAdapterFacts` takes a span and reads its measures, one before and one after; the grid and bar numbers come
  from the time-signature map by arithmetic; the growth loop finds its bars by measure lookups and builds the facts of its
  own step once; notes sounding into the span are kept; the product mode takes tick ranges and no longer reads the whole
  score. With the guard test.

## Premises

| # | Premise | State |
|---|---|---|
| 1 | A bar's grid number and downbeat depend only on the pickup's length and the list of meter changes, so they can be computed in closed form without counting measures | verified by reading `buildGrid`: the fill is `pos += L` with L constant between changes |
| 2 | `sigmap()` holds one entry at every measure whose nominal signature differs from the measure before (its other entries repeat the nominal), so its nominal list is the list `buildGrid` collects by walking | verified by reading `Score::rebuildTempoAndTimeSigMaps`; unverified on every imported score: the whole-score facts of the 30 pieces are compared with the landing's |
| 3 | The event map's entry for a measure needs only that measure, whether the next one starts in the same grid bar, and else the last measure starting before the grid bar's downbeat, which is one lookup by tick | verified by reading `buildEventMeasMap` and `eventMeasureBeat` (the last start per number wins; numbers never decrease) |
| 4 | `tick2measure` is a lookup, not a walk | verified: `MeasureBaseList::measureByTick`, a map's `upper_bound` |
| 5 | A chord lies inside its measure, so every note sounding in a measure begins in it, an event never crosses a barline, and only a touching neighbor can give an approach or departure mark | unverified for damaged imports; run 10 found no counterexample on 636 scores |
| 6 | `prepare()` and the decode read nothing outside the Piece | verified by reading |
| 7 | Written notes held into a span enter only the overlap, the look-back and the fermata context | verified: `notesByEvent` attaches a note only to the event that holds its onset |
| 8 | With U-1 on both sides the order of unison notes does not depend on how many notes were read | verified: a stable sort of a subsequence keeps the relative order |

## What I expect

1. **The guard test on the code before:** it fails at every place of the brief's list; after P it passes everywhere.
2. **Bar numbers and metric classes:** identical, without counting from the score's start (premises 1 to 3), so that part
   does not stop.
3. **Parity (with U-1 on both sides), whole bars:** 0 differing values in every fact field on the 20 chorales and 10 DCML
   movements. The departure mark of the last note does not differ either: a gap gives "none" in both readings, and a
   touching neighbor lies in the measure after.
4. **Parity, 200 tick ranges:** 0 differing values once the held notes are added to the cut on the whole-score side. About
   half of the ranges have at least one held note at step 0.
5. **The growth's spans:** equal step for step, except where a score begins or ends with more than one bar without a note, or
   has a pickup before a bar of rests: 0 to 2 of the 30 pieces. There the growth can take more steps to reach the end and
   the clamped bar number differs.
6. **Whole-score outputs:** unchanged, byte for byte.
7. **Pinned tests that change:** in `test_batch_analyze_span_product.py`, the refusal of `"reader"`, the shared fields
   `eventLo`/`eventHi` (indices counted from the score's start, which a passage cannot know) and the header; none in
   `note_model_tests.cpp`; probably none in `joint_span_tests.cpp`, whose ranges start on barlines.
8. **Time:** a growth on a large score becomes several times faster (not measured here as a finding).
