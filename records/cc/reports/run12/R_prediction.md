# R — prediction (written 2026-12-25, before any change or measurement; not edited afterwards)

Base: 66aa303c0199ffc3513b2be3bf0a9ab9bde588c9. Worktree C:/w12/R, build C:/b12/R.

## What it adds

New file pair `src/composing/analysis/notemodel/notatedmarks.h` / `notatedmarks.cpp`; one new place in the read record
(`ReadPlace::MarkWalk`, `note_model.h/.cpp`); new test file `src/composing/tests/notated_marks_tests.cpp` with fixtures
`data/nm_marks.mscx` (made by a script); both `CMakeLists.txt`. No caller in `src/` (the brief: nothing in the analysis reads it).

- `readNotatedMarks(score, startTick, endTick)`: the marks of a tick range; `readNotatedMarks(score)`: the whole score, only this
  overload. A mark that stands on a note, or opens what follows, belongs to [start, end); one that closes what precedes it (an end
  bar line, a breath mark, a caesura) to (start, end], since it is written in the measure that ends there. Two ranges
  side by side therefore give every positioned mark once. A mark with a span (pedal, tempo line) belongs to every range it overlaps.
- Per mark: written tick, end tick (fermata: the release of what it sits on, S-39; pedal and tempo line: the span's end), staff
  (-1 = whole texture), voice, visible, and its kind's facts.
- Per change point of the range (the existing slicer over the range's note model): the pedal marks that hold it (PEDAL-HELD, S-54) and
  whether the slice starting there is silent (ALL-SILENT, S-39: the old reader's "all voices rest" marker has no place in the
  brief's list of marks; S-39 makes it a flag of the change point, so it is published there).

## Premises

| # | Premise | State |
|---|---|---|
| P1 | The old reader finds: any fermata or TempoText at its segment; a breath segment; a change of concert key on the first staff that has a signature; end bar lines DOUBLE / END / END_REPEAT / END_START_REPEAT at the measure's end; repeatStart at the measure's start; seven slowing kinds of GradualTempoChange at their end; silent slices of 240 ticks or more | verified, phraseboundaryview.cpp:98-216 |
| P2 | `SpannerMap::findOverlapping` is closed at both ends of the range, so a filter is needed; its result is a shared buffer | verified, spannermap.cpp; closedness from the call's use, unverified in IntervalTree |
| P3 | Bar lines are one element per staff in a segment; inside a measure they are in a `SegmentType::BarLine` segment; repeats at the ends are also flags of the measure | verified, measureread.cpp:228-255, measurelayout.cpp:1690-1765 |
| P4 | No DCML score has a GradualTempoChange line: written slowing is there as staff text ("ritard.") | verified by search of tools/dcml/**/MS3 (0 files); so a reader of tempo elements only misses it, and the reader must recognize the words |
| P5 | No DCML score has a sostenuto pedal | verified by search (keyboardPedalS: 0 files) |
| P6 | A repeat inside a bar can be written as a bar-line element with a repeat type in the middle of a measure and survives reading and layout | unverified; the fixture tests it |
| P7 | The slicer stays after the deletion of the old analysis | not settled in the deletion inventory (G, item 4: "keep together or drop together"); R's use of it is a reason to keep it |

## Expected

- Comparison, 20 chorales + 11 snapshot scores: every tick of the old reader found with the same kind; 0 misses. Extras: words of slowing in
  staff text (expected in the Mozart, Chopin and Schumann scores: 0 to 10 per score); silent slices shorter than 240 ticks (Mozart: a few to
  some tens); fermatas on several staves at one tick (several marks, one old tick) in all chorales; few or no other bar-line types.
- Differences with a statement: the old reader merges marks at one tick into one tick (S-40 keeps each); the fermata's place is its written tick
  in the old reader, the new one gives that and the release (S-39); key changes are read on every staff.
- Pedals on W's seven scores (chopin BI16-1, BI157-1op59-1; grieg op12n01, op43n05, op47n05; schumann kinderszenen n10; tchaikovsky
  op37a06): the count of windows is half the count of `<Spanner type="Pedal">` tags (16, 70, 6, 13, 12, 6, 1 = 124); all found with the same
  start and end; 0 differences, except a zero-length pedal, which the old helper drops and the new reader lists.
- Tests: composing_tests grows by the new tests and nothing else changes; notation, snapshot unchanged. The patch is neutral.
- What could prove this wrong: a mark written on a segment type the walk does not reach; a pedal whose part is unknown; a key signature on the
  second staff only.
