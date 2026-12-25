# P: what was whole-score, what closes it, and the parity

Base `9717475ec2d440c0059c280f548b51c3d27419fc`. "Guard place" is the name the read record gives; evidence that the guard
fails there before P-1: `guard_on_P0.txt` (C++) and `guard_py_on_P0.txt` (the tool), both on P-0 without P-1.

## 1. The whole-score reads of a passage request at the base

| Where | Guard place | In the brief's list | After P-1 |
|---|---|---|---|
| `NoteModel::rebuildForLoadedSpan` (build with a span) | note walk | yes | walks the measures of the loaded span; a chain from before is reached by its ties (place "tied chain start") |
| `NoteModel::extend` | note walk | no, added | the same walk on the enlarged span |
| `buildAdapterFacts`, notes and events | note facts, events | yes | the span's measures, one before, the downbeat of the one after |
| `buildAdapterFacts`, meter fields and `multiMeter` | meter fields | yes | first measure and the list of meter changes, point lookups |
| `buildGrid`, meter changes | meter changes | yes | the list of meter changes, point lookups |
| `buildGrid`, one entry per bar | grid entries | yes | no entry is made; a bar is computed by arithmetic when asked for |
| `buildEventMeasMap` | bar map entries | yes | entries for the span's measures only |
| `produceNotationRecord`, cutting whole facts | span cut | yes | gone: the span's facts are read |
| `eventBars` in the growth | bar list | yes | gone from the growth: `scoreBars`, two end lookups |
| `eventRangeOfBars`, `growthSpan` | bar range search | yes | gone from the growth: `barStartTick`; the fallback to every event is gone |
| `growBoundedSpan`, finding the selection's events | selection search | no, added | gone: they are step 0's facts |
| `recordOfSelection`, modal reading | modal reading | yes | counts step 0's notes |
| product mode, facts, bar list, bar table, key list, header counts | the above, tool bar table, tool key list | yes (header counts added) | `buildScoreFacts` for the header, lookups only |

`eventBars`, `eventRangeOfBars` and `growthSpan` remain for the study's own growth, facts and fixed-window modes, which
decode the whole score as their reference.

## 2. Parity (`parity.txt`, `parity/`, `parity/tick_ranges.json`)

- 39 pieces, 758 selections (558 of run 9's draw, 200 tick ranges), steps 1 and 2, up to 32 bars: 22,752 spans, of which
  236 hold a note sounding in (step 0 of 118 of the 200 tick ranges). **0 differ** in any field, any span bound or any
  growth length, so no pair of fact sets needed a decode and no reading differs.
- Control (`parity_control.txt`): with the held notes left out of the reference side, all 236 spans are reported, 20 with a
  different reading.
- The reference side is P-1's own whole-score read. That it equals the base's in every field, pickup notes and `note.beat`
  included, was checked on the same 39 pieces, 33,590 notes: 0 differ (`allfacts.txt`).
- Run 9's draw has no selection for 6 of the 10 movements drawn from population (ii) (it drew 295 of the 586) nor for the
  chorales bwv244.40 and bwv7.7 (not in its population (i)). Those 8 have tick ranges only. 10 movements drawn with the
  same seed from the 295 were added, 9 of them new, for their selections.
- No piece here has a rest-only first or last bar that made the growths differ. The kind is real: on such a score P-1
  needs the step that takes in the silent bar before it reports the end reached. `joint_passage_facts_tests.cpp`,
  `ThePickupAndTheSilentLastBar`, pins it.

## 3. Pinned expectations changed

| Test | Old | New | Why |
|---|---|---|---|
| `test_batch_analyze_span_product.py`, refusals | `"construction": "reader"` refused | accepted; `"subpiece"` refused | the fact read limited to the span is what P builds |
| same, step fields | `eventLo`, `eventHi` compared with growth | not written, not compared | indices counted from the score's start |
| same, header | event and note counts, bar bounds, key list, a "measures" line | none of them | whole-score facts |

`joint_boundedspan_tests.cpp`: no expectation changed; its scripted growths run on real scores of whole-note bars, because
the loop now takes a score. `joint_span_tests.cpp` and `note_model_tests.cpp` are unchanged and pass.

## 4. Tests that cannot fail before (they need an API P-1 adds)

`joint_passage_facts_tests.cpp`, all of it. The guard test's `TheFixture`, `NothingOfTheWholeScoreIsKeptBetweenRequests` and
`AWholeScoreRequestReadsEveryBar` pass before too: they state what P must not break.

## 5. Whole-score runs made

One process per piece and mode. Suites and Python tests aside: 160 runs for P-0's neutrality, 160 for P-1's, 78 for
`allfacts`, and the parity's 78 (its final run and its control 78 each; one earlier attempt failed on a missing request file
and one was stopped by me when it would have passed the load quota). Wall times per run of the parity: last line of `parity.txt`.
