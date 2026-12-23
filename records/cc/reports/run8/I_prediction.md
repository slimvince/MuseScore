# Piece I — prediction (written before any code was read for this piece)

Written 2026-12-23, at landing `bc23390e63731bb56ef4b878a25749a26bb5fe1f`, from the instruction's §1 and §4 (I), the
rulings log entries 2026-12-22 18:21 and 21:24 to 22:28, and nothing else. Not edited afterwards.

## What I will measure (read-only)

With `git grep` over `src/` and all of `tools/` (including `tools/audit/` and the test folders), every call site that
starts a joint decode or produces a notation record, directly or through a wrapper: `produceNotationRecord` (both
overloads), `decodePiece`, `analyzeHarmonicContextAtTick` and its uncached test variant, the record cache's entry
points, region tuning, annotation emit (chord symbols, Roman numerals, Nashville), implode, the note seam, the status
bar, the context menu, Tune as, the batch tool's joint paths, every test and Python tool that runs `batch_analyze`, and
the legacy arm's analysis entry points (marked legacy). Each wrapper followed to a user action, test or tool entry.
Output: `callers.csv` and `callers.md`. No process is run other than `git grep` / `git -C ... show/log`.

## Premises (all UNVERIFIED at the time of writing)

- P1. Run 1's record cache is dropped on every edit, undo and redo (OI-401). UNVERIFIED.
- P2. The cache is bypassed while an undo command is open (OI-401). UNVERIFIED.
- P3. Every production (non-test) caller decodes the whole score today; none passes a span (OI-212). UNVERIFIED.
- P4. The batch tool's joint path is the only place where the whole score is an explicit request by design. UNVERIFIED.
- P5. At least one single user action decodes the whole score more than once. UNVERIFIED.
- P6. Some tests pin a produce count (`notationRecordProduceCount` or similar). UNVERIFIED (name not yet read).

## What I expect to find (figures where I can)

- E1. Distinct C++ call sites of the producer / decode entry points (excluding tests): about 10 to 20; with tests
  about 40 to 80. Python tools/tests that launch `batch_analyze`: about 15 to 40.
- E2. `span_today` = whole score for every production C++ call site (100%); a range only in the decoder's internal
  window code, if anywhere. No caller passes a stated span to the producer.
- E3. `span_asked`: note click / status bar / context menu / note seam = a note; Tune as / region tuning / annotation
  emit / implode = a range or the selection; batch tool = the whole score on explicit request. So the large majority
  (> 80%) of production call sites are a mismatch against D-260 (selection grown for evidence).
- E4. P1 holds (cache key or invalidation on score change covers edit, undo, redo). P2 holds (bypass while a command
  is open).
- E5. P5 holds for at least one action: an action that runs inside an open undo command (annotation emit or implode,
  most likely) and asks per chord/segment would bypass the cache and decode the whole score once per call — N decodes
  for N segments. I expect 1 to 3 such actions.
- E6. 2 to 6 tests pin a produce count.
- E7. The legacy arm (`analyzeHarmonicContextAtTick` path and its chord-analyzer helpers) has its own entry points
  that scan a local window, not the whole score, for the chord itself, but key context may still be whole-score.

A finding against E2, E4 or E5 is a surprise to be surfaced (#13), not absorbed.
