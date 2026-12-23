# Piece B (run 8) — prediction, written before any change or measurement

Worktree `C:/w8/B`, detached at the landing `bc23390e63731bb56ef4b878a25749a26bb5fe1f`.
Rows: F-7.4-1, H-7.4-3, H-7.4-15. Source of the held work: `records/cc/reports/run7/held/B2-2.patch` and `B2-2.md`.

## What I will change

One patch, `B-1.patch`:
1. `tools/batch_analyze.cpp`, `runSliceValidation` (F-7.4-1): every check records every violating moment (the
   `break` after the first violation removed from determinism, boundary-set-match, covering-contiguous, positive-width,
   constant-sonority, tie-span; the inverted-span tie check `continue`s instead of breaking); the JSON gains
   `violationCount` and a `checks` list (each invariant, its count, the B-statement it answers where the adjudication
   rules one: B8 for covering-empty/front/back/contiguous and positive-width, null elsewhere). Re-made from B2-2 as is.
2. Same function (H-7.4-3): an empty slice list over a domain of two or more boundaries records `covering-empty`
   instead of calling `front()`/`back()` on an empty vector.
3. `runVlDump` (H-7.4-15): applies `excludeStaves` to the view's input — **only if** H-7.4-15 is not already fixed by
   B1-4 (see below).
4. New `tools/test_batch_analyze_B2_2.py` (the name the brief gives): check 1 the `--validate-slices` counts (on
   `mono_smoke_test.musicxml` and `bwv227.7`); check 2 `--dump-vl` on a generated score whose staff the tool excludes
   under the committed rule but whose notes the note model flags eligible.

## Premises

| # | Premise | Status |
|---|---|---|
| P1 | After B1-4 (`bc2f85900b`) the tool's `excludeStaves` = staves with `!engravingbridge::staffIsEligible(score, si, Fraction(0,1))` (`batch_analyze.cpp` 388-392, 6209-6214); no other writer of the set | verified (read at HEAD) |
| P2 | The note model's `staffEligible` is the same predicate at each note's onset tick (`note_model.cpp:224`) | verified (read) |
| P3 | `staffIsEligible` = `show()` && `!instrument(tick)->useDrumset()` && not chord-track ("Chord Track" in part name or track name) (`regiontonecollector.h:75-106`); only the drumset test depends on the tick | verified (read) |
| P4 | Hence on HEAD `--dump-vl` (which keeps every note flagged and filters by `plays && visible && staffEligible`, `voicelinearview.cpp:37`) differs from the tool's exclusion only on a staff whose instrument is a drumset at tick 0 and pitched at a later note's onset: such notes enter the dump's reduced lines although the tool's other paths drop the whole staff. So **H-7.4-15 is narrowed by B1-4, not already fixed**; the parameter is still accepted and ignored | verified by reading; to be shown by the test on HEAD |
| P5 | A part named "Chords" is eligible under the committed rule; "Chord Track" is excluded by both the tool and the note model (so it cannot make a test fail on HEAD) | verified (read) |
| P6 | `batch_analyze` loads `.mscx` (`loadScore`, 359-364), and a 3.01 `.mscx` with `<useDrumset>1</useDrumset>` in the part's `Instrument` and an `<InstrumentChange>` to a pitched instrument in measure 2 gives `instrument(0)->useDrumset() == true` and `instrument(tick of m2)->useDrumset() == false` | **unverified** — checked by the first run of the test on HEAD |
| P7 | No reader breaks on the two added keys: the only reader, `tools/validate_slices_corpus.py`, reads `violations`, `releaseOpenedNonEmptySlices` and other named keys with `.get` | verified (git grep) |
| P8 | Neither `--validate-slices` nor `--dump-vl` is among act 4's passes (Baroque joint, legacy, the seven dump flags of `run_bach_preset.py`); neither flag reaches the analysis | verified (`run_bach_preset.py` flags 495-526; both paths return before analysis) |
| P9 | The change adds no read of `presetName`, `keyPrefs`, `chordPrefs`, `kWStepIn` or a preset global on the joint path | by construction; checked on the diff |

## What I expect

- The new test **fails on HEAD** (start binary `<scratchpad>/bin/batch_analyze.exe`) at check 1: no `violationCount`.
  Run with check 1 bypassed is not possible in one file, so I will also run the dump half alone (a scratch probe) to see
  check 2 fail on HEAD: the drumset-at-tick-0 staff (staff 2 of 3) has a reduced line on HEAD (expected: staves
  [0, 2]; staff 1, "Chord Track", absent). If P6 fails (the drumset/instrument change does not load as intended), check
  2 cannot fail on HEAD; then H-7.4-15 is reported narrowed with no failing test possible from a generated score, and
  I record it as a STOP for that check rather than weaken the test.
- After the patch (built by the session): check 1 passes (every count 0, `ok` true on both inputs; `violationCount` =
  listed = sum of the checks' counts = 0); check 2 passes (staves [0] only).
- H-7.4-3: no test can fail before (the real slicer never returns no slice over a domain of two or more boundaries);
  output unchanged on every correct run apart from the two new keys.
- Analysis outputs (joint, legacy, the seven dumps): byte-identical, 0 files differ — the change touches only the two
  diagnostic paths that return before analysis.
- `--validate-slices` output on a correct score: two new keys, nothing else changed. `--dump-vl` output: changes only on
  a score with a drumset-at-tick-0 staff that turns pitched; none in the Bach corpus (expected 0 such scores; not
  measured, no analysis quota spent on it).
- I run at most one `batch_analyze` process at a time, from `<scratchpad>/bin/` only.
