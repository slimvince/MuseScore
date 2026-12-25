# Z: a growth step of any size. What was found (base eea3d3d791, one process, load quota 1)

## Boundary and event

The fact adapter cuts its events at every onset and every end of the written notes it keeps (no grace note, no zero
length, no excluded staff) and keeps the stretches in which something sounds. So the boundaries are exactly the events'
edges, a tie's inner joins included. A silence has a boundary at each edge and no event: a step across it on one side adds
no event there. Pinned on 7 fixtures (`joint_boundedspan_step_tests.cpp`).

## Two faults of my own drafts, found by the guard and corrected before the patch

1. The limit's ticks were looked up before step 0, which touched the grid 8 bars away.
2. A bar's far end was looked up on entering it or from inside a split bar (bwv166.6, bar 4 in two measures; and
   jp_irregular after its silent bar 7), one measure beyond the allowed set. It is now looked up only when a measure's notes
   are used up. `AStepReadsItsOwnMeasuresAndOneOnEachSide` pins it.

## Real scores (`final7.txt`, `sizes7/`)

3 chorales and 5 movements, 6 one-event selections each, A and B, 1 and 4 boundaries, E1, limit 8: 192 growths, 796 steps,
every step's ticks at the expected event edges, no read outside the step's measures and one on each side, at most 15
steps, 0 steps that added no event. None of these reached the limit; the limit is tested on fixtures only.

## Against the prediction

- "At most one measure newly read per side for a step into the next bar" holds without a silence.
- Predicted 30 to 60 steps to a limit of 8 bars on a chorale "when the reading never settles": not seen, since every real
  growth settled within 15 steps.

## Found, not changed

- The tool's guard line under **bar** steps takes "allowed" from the step's events. Where the step's outer bars are silent
  it is too narrow and names a read that is inside the step's own bars (beethoven n08op59-2_01, first event, 1 bar). A false
  alarm of the diagnostic, in the base too; left, because the output under bar steps had to stay as it was.
