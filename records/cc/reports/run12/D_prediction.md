# Piece D, prediction (written 2026-12-25 before any measurement or build; read only the code at 66aa303c01, OI-206, OI-211, run 11's act 7 lines)

## What will be measured
1. Scratch tests (never committed) in worktree C:/w12/D, built in C:/b12/D into notation_tests:
   a. the number of record produces (`notationRecordProduceCount`) per selection change, driven through a real
      `Notation` / `NotationInteraction::select` / `NotationAccessibility`, not a copy of the handler; the thread id of the
      handler; whether `select` returns before or after the status-bar text is set; the same after an edit, an undo, and
      while a command is open; the old analysis (switch off) for the same steps.
   b. OI-211: a hidden piano part made visible by `NotationParts::setPartVisible`, switch on and off.
2. Exceptions: the finished joint corpus pass (F/start/joint + joint.log), read only; then the 23 large scores through
   batch_analyze's joint path, one process each, every exception, crash and nonzero exit listed.
3. A timing script for the session (record produce per call, three calls a score); not run by D as a timing.

## Premises
| # | premise | status |
|---|---|---|
| P1 | selectionChanged -> NotationAccessibility::updateAccessibilityInfo -> singleElementAccessibilityInfo -> harmonicAnnotation -> analyzeHarmonicContextAtTick -> noteSeamRecord -> produceNotationRecord(wholeScore) | verified by reading (notationaccessibility.cpp:44-46,110-129,203-204; notationcomposingbridge.cpp:949-974,1092-1107,830-866,695-740) |
| P2 | only a single selected NOTE reaches it | verified by reading (notationaccessibility.cpp:118-124, 203) |
| P3 | the handler runs synchronously on the sender's thread | unverified here (stated in OI-206 and the code comment); test 1a measures the thread id |
| P4 | an edit with one note still selected decodes in the edit itself, by selectionChanged or notationChanged, not first at a later click | read (notationaccessibility.cpp:48; notationundostack.cpp notifyAboutNotationChanged); test 1a |
| P5 | with a command open (a drag), each notationChanged decodes again, because the cache is bypassed | read (notationcomposingbridge.cpp:711-713); test 1a |
| P6 | the paint is asked for by scheduleRedraw -> QQuickItem::update, which needs the event loop | read (abstractnotationpaintview.cpp:273-275,1141-1153); not measurable without the GUI |
| P7 | no try/catch lies between the handler and the producer | unverified; to be read |
| P8 | the user's later reports in OI-206 (the highlight comes after 3-4 s; space works once it has come) are the record's own answer to its objection | verified in OI-206.md lines 52-72 (the user's reports, not re-observed by D) |

## What I expect
- Produces per selection event: 1 for the first single note after load or edit; 0 for a second note; 0 for range, list,
  rest, empty. After an edit with a note selected: 1 in total although two signals fire. After undo: 1. With a command
  open: 1 per signal. On July's code (no cache) each signal would cost 1, so 2 for an undo.
- Thread: the same id as the caller; the status-bar text is already set when `select` returns.
- Exceptions: 0 over the corpus of act 2; 0 over the 23 large scores (chance that at least one throws or crashes: 10 %).
  Several large scores give an empty analysis, which is not an exception.
- Timing (for the session's run): chorales and snapshot-size scores 0.5 to 8 s per produce; the first produce on a DCML
  movement 3 to 30 s; large scores from 20 s to minutes, except those whose decode ends early with nothing.
- The old analysis runs in the same handler on the same thread (it would block too, for a shorter time: a window of
  bars, not the score). So it would shorten the wait, not remove the blocking.
- Verdict expected: (a) confirmed, (b) not supported. OI-206's objection is met by the user's own later reports plus
  the cost on a larger score.
- OI-211: no crash with either switch (80 %).
