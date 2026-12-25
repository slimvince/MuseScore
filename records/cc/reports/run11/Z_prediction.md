# Z: prediction, written before any change or measurement

Base: eea3d3d791ea64403646d593069fc209dd72ec20 (the landing 9717475ec2 with P's two patches).

## What I will change

- `jointboundedspan.h/.cpp`: a step unit (bars, or sounding-set changes) and a size, in `BoundedSpanSettings`, as an
  optional trailing field that a request states; without it the stored `stepBars` (1 or 2) holds as today. Its own check
  (a known unit, a size of at least 1). The loop asks for the next step's ticks under the unit in force.
- Under sounding-set changes each side of the growth moves outward by n boundaries, found measure by measure with
  `NoteModel` (one measure per read), never past the limit.
- `tools/batch_analyze.cpp`, product mode only: the settings entry takes either `stepBars` (any whole number from 1) or a
  sounding-set count; new output fields only under the new unit.
- Tests: a new C++ file, one case in the guard test, one check and the changed refusals in the Python test.

## Premises

| # | Premise | Mark |
|---|---|---|
| 1 | The event lattice's bounds are exactly the onsets and ends of the written notes the adapter keeps; an event is a stretch between two consecutive bounds in which something sounds (`jointfactadapter.cpp`, the event lattice). So every boundary is an event edge and every event edge a boundary; a silence has a boundary on each side and no event. | verified by reading; a test will pin it on several fixtures |
| 2 | A written note lies inside its own measure, so the boundaries inside a measure come from its own notes, and the one on its opening barline from its own notes or from the measure before. | verified by reading P's comment and construction (`buildAdapterFacts`, "The span's measures, the one before"); the test compares with the whole score's event edges |
| 3 | `joint_boundedspan_tests.cpp` pins `{A, 3, E1, 32}` in positional form as refused (EdgeDuties), and I may not change that file. | verified (its lines 373 to 382) |
| 4 | Nothing outside the bounded span, its tests and the tool's product mode reads `BoundedSpanSettings`, except `composingconfiguration`, which reads the placeholder's four fields by name. | verified by `git grep` |
| 5 | The limit in bars, taken as ticks through `barStartTick`, gives both units the same furthest span. | unverified; a test will check it |

## What I expect to find

- composing_tests: every test of the base still passes unchanged; my new ones pass.
- Product-mode output with 1 or 2 bars, fresh and reused, guard on and off: byte for byte the base's once the `Ms` fields
  are removed (0 lines differ), the read record included.
- Joint and legacy whole-score outputs: 0 differ.
- Sounding-set growth: step k's span ends exactly k boundaries out on each side until the limit or the score's end; at the
  limit the span holds the same events as the bar growth's last step under the same limit when the bar step divides it.
- Steps to a limit: about the number of boundaries in the limit's bars on the denser side; on a chorale (about 4 to 8
  boundaries a bar) roughly 30 to 60 steps for 8 bars when the reading never settles.
- Guard: no place outside the span's measures and one on each side; at most one measure newly read per side for a step
  inside or into the next bar.
- A step over a silence adds no event, so its reading equals the step before it: it counts for the stop tests. I expect
  this in few places of the chorales (rests are rare there).
