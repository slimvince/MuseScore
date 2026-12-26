# S: prediction (written before any change or measurement of the changed code)

Base 389a8fd3d57ad080bd836b63f72cb18a0b5f77d9.

## What I will change
1. `jointboundedspan.h`: the constant becomes { A, 1, E1, 16 } and its comment says it is ruled, provisional.
2. `harmonicAnnotation` (record arm only): asks `produceBoundedNotationRecord` for [note tick, note end) with the four
   configured settings, text through `buildNoteContextFromRecord`. The old arm keeps its call. Nothing is cached.
3. `NotationAccessibility`: stores the interaction; no harmonic request while a change is in progress; one reading per
   selected note and finished score state.
4. Tests: new file(s) in `src/notation/tests/`; the pinned expectations of item 5 only.

## Premises
- P1 VERIFIED (read `notationcomposingbridge.cpp:949-1010, 830-885`): harmonicAnnotation reaches the whole-score record
  only through analyzeNoteHarmonicContextDetails; no other caller of harmonicAnnotation in src/ than notationaccessibility.cpp:204 (git grep).
- P2 VERIFIED (read `notationinteraction.cpp:1208-1404, 337-346`): endDrag closes the command before its first
  notationChanged; three notifications follow, the state being idle at each.
- P3 VERIFIED (read `notationnoteinput.cpp:372-400`): the mode is already off when noteInputEnded is sent, and
  no selectionChanged or notationChanged is guaranteed after it, so the status bar must listen to noteInputEnded itself.
- P4 VERIFIED (read `notationinteraction.cpp:4619-4640`): textEditingEnded is sent after the editing has ended, then textEditingChanged (-> notationChanged).
- P5 VERIFIED (read `cmd.cpp:372-447`, `notationundostack.cpp`): every committed non-empty command, undo and redo sends
  changesChannel BEFORE notationChanged; an undo sends stackChanged after notationChanged, so stackChanged is not usable as the "score changed" sign.
- P6 VERIFIED (F/clicks_start, 27 files so far): where the whole-score record is empty (OI-215) the status bar shows "key: C maj", a default, not a reading.
- P7 UNVERIFIED: a real MasterNotation can be driven in notation_tests (run 12's D did it in a scratch test).
- P8 UNVERIFIED: the status bar's bounded text gives the same root, numeral and key as run 11's setting A/1/E1/16 (run 11's build
  carried U-1, since held, so some clicks may differ).

## What I expect
- Status bar text (new user's settings: symbols with scores, key). The printed scores are the content scores of a
  segment, so the text changes whenever the segment's bounds or the span change them. Changed share of the full text:
  (i) 3 to 15 %, (ii) 25 to 60 % (most from empty whole-score readings), (iii) over 60 %.
- Chord and key without the scores and alternatives: (i) 1 to 3 % changed (run 11: 98.63 % agree), (ii) and (iii) mostly the clicks that had no reading.
- Precision (run 11's graders): (i) root 85.9 before and after, difference inside its interval; numeral +0.0 to +1.2 points; local key 83.9, no
  difference. (ii): after much better than before where an empty whole-score reading counts as wrong; on the clicks answered both ways within about 2 points.
- Whole-score produce count during a status-bar request: 1 (cold) before, 0 after.
- Drag of 5 moves on the base code: 5 or more requests during it; after: 0 during, 1 at the end.
- Pinned tests: SomethingShownDecodesAsBefore fails on the change (count 0, not 1). Pin 3 and the four implode places: most still hold; Corelli's opening
  (4 places) may differ at a few ticks.
- The fixed selection (chord track, annotations, batch_analyze output): ALL EQUAL (nothing there calls harmonicAnnotation or the constant).
- First click: under about 1 s on ordinary scores (run 12: 2 to 35 s), and roughly independent of the score's length.
Fri Dec 25 20:05:09 WEST 2026
