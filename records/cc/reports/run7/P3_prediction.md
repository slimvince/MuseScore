# P3 — prediction (written before any change; not edited afterwards)

Piece P3 of fix plan run 7: OI-387's remedy 3, decode in the background. Stacked on P2's patch
(`scratchpad/P2/P2-1.patch`, applied in `C:/w7/P3` and committed there as the base of P3-1).

## What I will change (one patch, P3-1)

Files: `src/notation/internal/notationcomposingbridge.cpp`, `src/notation/internal/notationcomposingbridge.h`,
`src/notation/internal/notationaccessibility.cpp`; new test `src/notation/tests/notationnoteseam_background_tests.cpp`
and its line in `src/notation/tests/CMakeLists.txt`.

Design (the one that lets me show at the code that no other thread touches the score):
- The whole-score produce is today `buildAdapterFacts(score)` (reads the score) then
  `produceNotationRecord(piece, sigFifths, declaredMode)` (the decode; reads only the Piece, a plain value
  copy of ints/vectors/strings). P3 keeps the first step on the UI thread and moves only the second to a
  worker (QThreadPool::globalInstance()). The worker is handed a value copy of the Piece and never receives
  a Score pointer, so it cannot read the score; nothing else in the decode path holds mutable shared state
  (joint/ has only `static const` locals; tables, vocabulary, chord cache, adapter, weights are built per call).
- The status bar (NotationAccessibility -> a new non-blocking `harmonicAnnotationIfReady`) no longer waits:
  on a cold record cache it snapshots the facts, starts the background decode and shows the text without
  the harmonic part; when the decode finishes, a callback posted to the UI thread stores the record (only
  if the score did not change since the decode started, keyed as run 1's P2 cache is: Score*, changes
  channel identity, excluded staves, Concert Pitch, plus "no change notification since the start") and
  notifies; NotationAccessibility re-reads its text (cache hit) when the notified score is its own.
- The note seam (context menu, Tune as, `harmonicAnnotation`, `analyzeHarmonicContextAtTick`) stays
  synchronous; when a background decode of the very same score state is running it waits for that decode
  instead of decoding a second time. Inside an open command (`undoStack()->hasActiveCommand()`) nothing
  is started in the background and both paths produce synchronously as before.
- One background decode at a time; run 1's P2 record cache stays the one store.
- Test hooks: a hook called by the worker before and after the decode (a fixed interleaving), a wait
  function, and start/stored/discarded counters.

## Expected effect

- a8: does not move (no measurement tool touched).
- Analysis outputs (`batch_analyze` `.ours.json`, Baroque/Jazz/Default): do not move (no composing code and
  no batch path touched; the notation bridge is not on the batch path).
- Snapshot goldens (`pipeline_snapshot_tests`): do not move (they call the synchronous seams, unchanged in
  result).
- Other tools' recorded figures: none move.
- `notation_tests`: every existing test passes unchanged (P2's and run 1's tests use the synchronous paths,
  whose results and produce counts are unchanged when no background decode runs); the new tests pass.
- User-visible behavior change (why P3 is held whatever its result): on a cold cache the status-bar text
  first appears without its harmonic part and is completed when the background decode ends (one extra
  accessibility-text change); the UI thread waits only for the fact extraction, not the decode.
- Timing prediction (#17b): the UI-thread wait of a cold status-bar query on Brandenburg 4 III drops from
  about one decode (paste 2: ~142 s; run 1's P2 report: 5 to 27 s on its scores) to the fact extraction
  alone, which I expect under 1 s; the background decode's wall time stays about one decode.
