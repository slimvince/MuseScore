# W — prediction (written before any change or measurement; not edited afterwards)

Base: 66aa303c01. Worktree C:/w12/W.

## What will change
1. `NotationRecord` gains `notes`: the notes the decode read (onset, offset, MIDI pitch, line-of-fifths spelling, part, and
   whether the written note continues a tie), filled in `assembleNotationRecord` from `Piece.notes` by the decode's own rule
   (`measure != 0`, `Piece::prepare`, jointdecoder.cpp:103, :126). Nothing in the decode reads it.
2. One function in `sectionrecordadapter` builds the tones of a stretch from those notes by overlap: one tone per pitch
   class, its lowest pitch and that note's spelling (the shape `weightedPcView` returns, regiontonecollector.cpp:369-391).
   `analyzeSectionFromRecord` and the chord track's record arm (notationimplodebridge.cpp:642) both call it. The legacy arm
   (`record == nullptr`) keeps `collectRegionTones`.
3. `groupKeyAreas` moves verbatim to `keyareagrouping.h/.cpp`.
4. Tests: a guard case over the adapter; tests of the tones; the comment and message at section_record_adapter_tests.cpp:208-210.

## Premises
| # | Premise | State |
|---|---|---|
| P1 | On the record path only the chord track reads `region.tones` (implode bridge :680, :1083, :1105, :1116); tuning copies no tones; the annotation emitter and `detectCadences` read none | verified: `git grep '\.tones'` over src/notation and section/ |
| P2 | `ChordAnalysisTone` weight, isBass and counts reach no written note on the record path; only `pitch` and emptiness do | verified: the same lines |
| P3 | The three callers of `analyzeSectionFromRecord` pass the exclusion set the record was produced with | verified: read at notationcomposingbridge.cpp:1644, notationtuningbridge.cpp:833, notationimplodebridge.cpp:1426 |
| P4 | `NoteRec.midi` and `NoteEvent.pitch` are both `ppitch`, and both spellings are `tpc1` | verified: note_model.cpp makeEvent, makeNotatedNote |
| P5 | Overlap with the written notes of a tied chain equals overlap with the joined note | unverified for odd ties (partial ties, ties over a gap); the comparison tests it |
| P6 | Old and new tones differ only by (a) sustain-pedal tails, (b) upbeat notes, (c) the plays / visible / staff-eligible flags | unverified; the comparison attributes every change, and an unattributed one is a surprise (STOP) |
| P7 | The record is a pure addition: no decode output moves | unverified; 20 chorales byte for byte |

## What I expect
- Guard on the code before: FAILS for every passage at the place "note walk" (all 20 bars touched). After: passes.
- 20 chorales, `--joint-inference`: 20 of 20 byte-identical.
- Written notes, "as written" voicing (`useCollectedTones` = true), whole-score request:
  - chorales: changed in every score with an upbeat (I expect 12 to 18 of 20), only at or before the first full bar, at
    most 4 written chords per score; no change from pedals or flags.
  - pedal scores (7 named below): changed in 7 of 7; between 5 % and 40 % of the written chords, mostly pedal tails.
  - the 11 snapshot scores: the two Chopin mazurkas change by pedals; those with an upbeat change at the upbeat.
- "Close position" voicing (the default): tones are read only where no canonical voicing exists, so fewer than 1 % of the
  written chords change.
- Region tones: the same causes, in more regions than written chords only because regions are longer.
- So W is expected to be **held**, not neutral.
- No change that is not attributed to (a), (b) or (c).

## Method
A measurement driver (temporary code in the worktree's tools/batch_analyze.cpp, NOT in the patch), built on the code before
and after, dumps for 11 snapshot scores + 20 chorales + 7 pedal scores: the tones of every region of
`analyzeSectionFromRecord` and every note, spelling, chord symbol, numeral and text on the two chord-track staves, for the
whole score, for 4 bars at 5 places cut from the whole-score record (what MuseScore does today), and for the same 4 bars from
a passage record (what step 2 will do), in both voicings. It also dumps, per stretch, the pitches under each cause toggled
alone, which attributes the changes.
Pedal scores: chopin BI16-1, BI157-1op59-1; grieg op12n01, op43n05, op47n05; schumann kinderszenen n10; tchaikovsky op37a06.
