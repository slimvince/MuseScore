# W2, prediction (written 2026-12-25 before any change or measurement; not edited afterwards)

Base 389a8fd3d57ad080bd836b63f72cb18a0b5f77d9, worktree C:/w13/W2.

## What will change
1. W-2 (run 12, held) applied as it is.
2. The fact adapter hands over, beside the decode's input, the tie-resolved notes of the one note model it builds
   (`NoteModel::notes()`, upbeat, flags and all, less the excluded staves) and the damper-pedal spans R's reader gives for
   the span's measures. The producer puts them in the record. W-2's list made from `Piece.notes` goes.
3. For a passage under a pedal that began earlier, the note model starts at that pedal's start, at most 4 whole notes before
   the passage's first measure. The decode's loop skips every note struck before its own range's start.
4. The pedal tail of `weightedPcView` becomes one function that `weightedPcView` and `recordTones` both call.
5. `recordTones` reads the resolved notes (so 1c needs no change of `note_model`), with the old helper's filter
   (plays, visible, eligible staff, no grace note).

## Premises
| # | Premise | State |
|---|---|---|
| P1 | The change cannot be made in the files W2's heading names: `Piece.notes` has lost the upbeat's notes for a passage, the staff, the flags and the resolved releases; the note model is built in `jointfactadapter.cpp`. So `jointfactadapter.cpp/.h` and `jointnotationproducer.cpp` change too | verified by reading (jointfactadapter.cpp:536, :540-585, :656-664; jointnotationproducer.cpp decodeRequest). To be reported as outside the heading's list |
| P2 | `NoteEvent.release` already bridges a tie over a gap, as the old helper reads it | verified by reading (note_model.cpp makeEvent, playTicksFraction); BWV 806 tests it |
| P3 | On the record path only pitches and emptiness of the tones reach a written note | verified by run 12's W (its P1, P2), read again in notationimplodebridge.cpp:638-690 |
| P4 | R's damper spans with a positive length equal the old windows | verified by run 12's comparison (R_comparison.md: 56, 124 and 674 of the same) |
| P5 | R's public reader builds a note model of its own for its change points; it cannot be asked for marks only | verified (notatedmarks.cpp readChangePoints). Its notes are not used here; to be reported |
| P6 | The notes struck before the decode's range are the only ones a longer model adds to `notatedNotes()` | verified by reading (the walk's order is by onset; a written note ends inside its measure); the unchanged decode tests it |
| P7 | A pedal on a staff whose instrument is a drum set at the stretch's start but not at the note's onset is the only case where dropping the old test of the pedal's staff matters | unverified, by reading only; no such score is known |

## What I expect
- Written chords, 38 scores, 11 requests, both voicings: 0 of 16,610 changed in each voicing. Upbeat 0, pedal 0, tie over a gap 0.
- Symbols, numerals, texts, region bounds, key areas, annotations: unchanged. batch_analyze's output on the 51 pieces: byte-identical.
- The regions' internal weights and in rare places the bass mark differ (`cmp.py --tones` not equal); pitches and spellings equal.
- `weightedPcView`'s own results (the driver's cause columns) unchanged to the last digit.
- The guard case over the section: fails on the base at "note walk" for all six passages, passes after.
- Without the longer note model (item 3 left out), a passage starting under a pedal loses a tail: the new test fails then.
- No golden changes. Suite: 1240 composing tests plus the new ones, all passing; notation and snapshots as at the start.
- Any changed written chord is a surprise: the patch is then held.
