# Piece G, first version on the base 389a8fd3d5: prediction (written before any change or measurement)

## What I will change
1. `note_model.h/.cpp`: shared, recorded score reads (first/last measure, measure at a tick, next measure up to an end,
   measure before, first segment of a measure, next segment up to an end, the meter-change list, tie followed back/ahead,
   line lookup). They record in a second part of ReadRecord (`shared`), beside the ReadPlace list, so the existing places,
   the span-study tool's guard lines and `joint_boundedspan_step_tests.cpp` see what they saw.
2. `notatedmarks.cpp`, `jointfactadapter.cpp`, `jointboundedspan.cpp`: every measure walk, segment walk and measure lookup
   goes through them. Existing `recordRead` calls stay.
3. `joint_passage_guard_tests.cpp`: the bound narrowed to [bar before, downbeat of the bar after]; exceptions counted and
   listed; new cases (growth to the limit of 16 bars, R's reader, sections).

## Premises
- P1 VERIFIED (read: jointfactadapter.cpp:535-537) the adapter builds its note model over [bar before, end of last + 1).
- P2 VERIFIED (read: sectionrecordadapter, W-2.patch removes `NoteModel::build(sc)`) on the base
  `analyzeSectionFromRecord` walks the whole score whatever the passage. This is "the adapter's walk" of the brief.
- P3 VERIFIED (grep of src) on the base no notation caller makes a passage request (`AnalysisSpan::ticks`, bounded growth):
  the passage requests are produceNotationRecord(ticks), produceBoundedNotationRecord/growBoundedSpan,
  analyzeSectionFromRecord on a passage's record, readNotatedMarks(range), NoteModel::build(range)/extend.
- P4 VERIFIED (read: note.cpp:1193, note_model.cpp:300-314) a note's release is read at the LAST note of its tie chain, so
  a chain that leaves the span is followed FORWARD. The brief's exceptions name only chains reached BACK.
- P5 UNVERIFIED: forward ties are the only reads (besides lookups) that leave the brief's bound in a passage's record.
- P6 UNVERIFIED: every lookup outside the bound is a time-signature-map entry, the first or the last bar, if a lookup is
  counted at the start of the measure it finds.
- P7 UNVERIFIED: bounding the walks at their end inside the shared read changes no reading (the loop tested the same
  condition one line later).

## Expectations
- E1 The section case FAILS on the base for all 6 passages: segments of all 20 bars recorded, about 14 to 17 bars outside.
- E2 The other cases pass the narrowed bound on the base for measure and segment walks (0 outside).
- E3 A growth to the limit in jp_bars_100 makes 17 steps (0 to 16), each inside its own bound; lookups outside per step:
  2 (first bar = the one meter entry, last bar).
- E4 jp_passage: lookups outside at most bars 1, 15, 17, 20. Tie back: bars 8 and 9 only.
- E5 Forward tie outside the bound occurs in jp_passage exactly when the span ends at bar 6 to 8 (bound reaches bar 7+
  downbeat of 8, or 8, 9): the growth from bars 1-2 reaches it if it runs to steps 5 or 6. Then the brief's strict list fails.
- E6 Suite: no other test moves; analysis outputs of the fixed selection byte-identical (0 files differ).
