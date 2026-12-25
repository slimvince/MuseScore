# Piece U: prediction (written before any change or measurement)

Base: the landing 9717475ec2d440c0059c280f548b51c3d27419fc, worktree C:/w11/U.

## What changes
- `src/composing/analysis/joint/jointfactadapter.cpp`, `buildAdapterFacts`: the two `std::sort` calls (line 445, per
  part by onset then midi; line 461, all notes by onset, part, midi) become `std::stable_sort`, comparators unchanged.
- a new test file `src/composing/tests/joint_unison_order_tests.cpp`, and its line in that folder's `CMakeLists.txt`.
  The score is generated in the test and read from a temporary file (the way
  `src/notation/tests/notationtuning_producecount_tests.cpp` does), so no data file is added.

## Premises
1. VERIFIED (read): neither comparator separates two notes of one part with the same onset and pitch (lines 446-447,
   462-468); `std::sort` leaves the order of equals open.
2. VERIFIED (read): `melodic()` takes the FIRST of the nearest-pitch notes at the previous onset (line 308, strict `<`)
   and reads that note's length for contiguity (line 314), so the approach mark depends on the order of a unison pair
   of different lengths. The departure mark reads only the current note's own length (line 315) and the pitch of the
   other, so it does not depend on the order of equals.
3. VERIFIED (read): the reading order is segment, staff, voice, note within the chord (`note_model.cpp` 213-267), kept
   by `notatedNotes()` and by the loop that fills `notes`.
4. VERIFIED (read): the Python reference sorts with `list.sort` (stable) by the same keys
   (`tools/joint_estimator/gen_note_events.py` lines 186, 192).
5. VERIFIED (read): the other sorts in the fact building cannot expose an order of equals: `buildEventMeasMap` sorts
   pairs whose number is unique (they come from a map keyed by it); `Piece::prepare` sorts `liveNotes` by onset only, but its readers
   (`overlapPcs`, `approachWindowPcs`) only OR pitch-class bits.
6. UNVERIFIED: MSVC's `std::sort` reorders at least one equal pair in an already nearly sorted list of more than 32
   notes. The test on the code before decides it.
7. FROM THE RECORD, not re-measured here: with the stable order, facts change on 19 of 636 whole scores
   (`records/cc/reports/run10/held/B1-2.md`).

## What I expect
- The new test on the code before: FAILS, with some, not all, unison pairs reversed, and at least one wrong approach
  mark (step for none, or none for step). If no size tried makes it fail, I say so and the test is exempt.
- The new test after: PASSES, every pair in reading order.
- `composing_tests` after: the landing's count plus the new tests, all pass; no pinned expectation moves.
- 326 chorale facts and readings: unchanged (B1-2.md found no differing fact on the chorales).
- Whole-score readings of the DCML movements and the large scores (the session's reading check): 0 to a few scores
  change, all among the 19 whose facts change; at most 43 events' facts are touched. I cannot say that it is 0.
