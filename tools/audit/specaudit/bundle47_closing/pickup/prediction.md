2026-12-21T13:31:38+01:00

# K3, the When in Rome pickup check: the prediction, written before any run

Written by piece K3 of `records/cc/instructions/cc_instruction_audit_bundle47_closing_2026_12_21.md` (§K3 item 3),
at the landing commit `fa09697d9acb0bd02d4ad32dd30997082f92c50e`, before batch_analyze was run on anything. It rests
only on the code read below and on the score and analysis files; no output of this piece and no committed corpus
output was read before writing it.

## The chorale and its When in Rome labels

- **The score:** `tools/dcml/bach_chorales/MS3/001 Aus meines Herzens Grunde.mscx` (the first `.mscx` of that folder
  in sorted order whose name begins `001`; BWV 269). Its first `<Measure>` is `len="1/4"` under a `3/4` time
  signature: a one-quarter pickup, 480 ticks. The file carries no `<irregular>` element and no `<noOffset>` anywhere.
- **The When in Rome file as the grader finds it:** the grader looks a stem up with `dcml_parser.find_wir_file`, which
  indexes each folder's `remote.json` `music21` entry; `.../Chorales/001/remote.json` names `bwv269.mxl`, so the stem
  is `bwv269` and the file is `tools/dcml/when_in_rome/Corpus/Early_Choral/Bach,_Johann_Sebastian/Chorales/001/analysis.txt`,
  loaded by `dcml_parser.load_wir_regions` (the grader's `a8_rebaseline_measure.py` line 390).
- **Its meter and first labels:** `Time Signature: 3/4`; `m0 b3 G: I`; `m1 b2 IV6 b3 V6`; `m2 I b2 V b3 vi`.
  So the labels of measures 0 to 2 are: m0 b3 I; m1 b2 IV6; m1 b3 V6; m2 b1 I; m2 b2 V; m2 b3 vi. Measure 1 carries
  no beat-1 label: the m0 b3 I runs through m1 beat 1.

## The true ticks (480 ticks a quarter, the pickup's first note at tick 0)

The pickup is beat 3 of an incomplete 3/4 measure, 480 ticks long, so measure 1 begins at tick 480 and a full
measure is 1,440 ticks; measure 2 begins at 1,920.

| Label | True tick |
|---|---|
| m0 b3 I | 0 |
| m1 b2 IV6 | 960 |
| m1 b3 V6 | 1440 |
| m2 b1 I | 1920 |
| m2 b2 V | 2400 |
| m2 b3 vi | 2880 |

## The resolver (read at the code)

`compare_analyses._dcml_time_spans` (lines 625 to 658): a When in Rome region has no `abs_tick`, so each start is
`_dcml_tick_for(measure, beat, measure_starts, tpb)`. `tpb` is `_infer_ticks_per_beat` (the median of
`(end_tick - start_tick) / duration`); both writers give `duration` in quarters (`(endTick - startTick) / 480`), so
`tpb` = 480. `_build_measure_anchors` takes, per `measureNumber` of OUR regions, the region with the smallest `beat`
and sets the measure's start to `start_tick - (beat - 1) * tpb`. `_dcml_tick_for`: a measure that is anchored gives
`anchor + (beat - 1) * tpb`; a measure below the lowest anchor is extrapolated from the next anchor with the median
measure length of the anchors (`_derive_ticks_per_measure`). A span ends at the first later start strictly greater
than its own.

## The joint arm (`--joint-inference`)

The joint writer (`tools/batch_analyze.cpp` lines 4740 to 4743) writes `measureNumber` and `beat` from the segment's
first event, `piece.events[s.i].measure` and `.beat`. Those come from `eventMeasureBeat` over `buildEventMeasMap`
(`src/composing/analysis/joint/jointfactadapter.cpp` lines 239 to 273), whose numbers are the metrical grid's: the
grid sets `hasPickup` when the first measure's actual length (480) is below its time signature's (1,440) and pushes
the pickup as metrical measure 0 (line 173), then measure 1 at tick 480, measure 2 at 1,920. The event beat is
`(tick - that measure's start) / 480 + 1` (line 272), counted from the pickup's own start, not padded.

So the first joint region (tick 0) reads measure 0, beat 1.0; the anchors are measure 0 -> 0, measure 1 -> 480,
measure 2 -> 1,920 (whichever region of measure 1 or 2 has the smallest beat, the subtraction gives the measure's
start).

| Label | Predicted resolved tick | True tick | Why |
|---|---|---|---|
| m0 b3 I | **960** | 0 | measure 0 is anchored at 0, and beat 3 adds 2 x 480; the pickup's beat 3 is its first beat in our numbering, beat 1 |
| m1 b2 IV6 | 960 | 960 | anchored at 480 |
| m1 b3 V6 | 1440 | 1440 | anchored at 480 |
| m2 b1, b2, b3 | 1920, 2400, 2880 | same | anchored at 1,920 |

**Predicted: misplaced on the joint arm, YES.** The m0 b3 I span becomes (960, 1440), the same span as m1 b2 IV6;
nothing of the When in Rome stream covers ticks 0 to 960. In the a8 grid (`build_piece_grid`, and its oracle
`compare_rn.grid_score_regions`), the cells in 0 to 960 have no When in Rome span and go to the unscored duration, and
the cell 960 to 1440 is graded against the I (the first containing span, `compare_rn._active_index_at`), not the IV6.

## The default arm (no `--joint-inference`)

The standard writer takes `measureNumber` from `locateMeasureByTick` (`tools/batch_analyze.cpp` lines 432 to 464):
the displayed number, `nextMeasureNumber + 1`, counting every measure not `excludeFromNumbering`. This `.mscx` marks
no measure irregular, so **the pickup is our measure 1, When in Rome's m1 is our measure 2, and every later measure
is one above When in Rome's number**. Each region's beat is `1 + (tick - its measure's tick) / 480` (lines 693 to 694).

So the anchors are measure 1 -> 0 (the pickup), measure 2 -> 480, measure 3 -> 1,920, and so on; the median measure
length of the anchors is expected to be 1,440 (most measures are full; the pickup and the split measures of this
score, `len="4/8"` and `len="2/8"`, are a minority).

| Label | Predicted resolved tick | True tick | Why |
|---|---|---|---|
| m0 b3 I | **-480** | 0 | measure 0 is below the lowest anchor (1 -> 0): 0 - 1 x 1,440 + 2 x 480 |
| m1 b2 IV6 | **480** | 960 | When in Rome's m1 meets our measure 1, the pickup, anchored at 0 |
| m1 b3 V6 | **960** | 1440 | the same |
| m2 b1 I | **480** | 1920 | our measure 2 is When in Rome's m1, anchored at 480 |
| m2 b2 V | **960** | 2400 | the same |
| m2 b3 vi | **1440** | 2880 | the same |

**Predicted on this `.mscx`: the default arm misplaces every label by one measure of numbering** (a larger fault than
the joint arm's, and of a different kind). Two cautions, stated now: (1) the grader's own corpus is not made from
this `.mscx` but from `tools/corpus/<stem>.xml` (`run_bach_preset.py` lines 499 to 500 glob `*.xml` in its
`--corpus-dir`, default `tools/corpus`), whose MusicXML import may mark the pickup irregular, which would change the
default arm's numbers (pickup and m1 both "1"); the joint arm's numbering does not read that flag (it compares the
first measure's length with its time signature), so the joint prediction holds for either input. (2) If the default
arm's first region does not start at tick 0, the measure-1 anchor moves and the m1 ticks move with it.

## What would refute it

- Joint arm: the first region carries `measureNumber` 1 (the grid saw no pickup), or the m0 b3 label resolves to 0.
- Default arm: the pickup region carries `measureNumber` 0, or the m2 labels resolve to 1,920 and up.
