# B2 — prediction (written before any change; #17b)

Piece B2 of run 7. Base: the landing `002bda6af78dccbe13925a6bc26494ca8c3daff2`. Files: `tools/batch_analyze.cpp`
(the audit's lines about 2200 to 4700; at the landing `runSliceValidation` to `runFullSpine`), `tools/compare_l6_oracle.py`
(F-7.4-2's Python half), new `tools/test_batch_analyze_B2.py`.

Line numbers below are the landing's (the audit's plus about 15).

## Planned patches

**B2-1 (neutral: no a8 figure, no `.ours.json`, no golden, no dump output moves).**

| row | change | expected to move |
|---|---|---|
| H-7.4-7 | one helper gives a slice start's measure number and beat; `runKeyModeDecode`, `runChordDecode` and `runFullSpine` call it in place of their three copies (#6) | nothing (same expression, same calls) |
| H-7.4-13 | one helper builds a chord symbol from a decoder candidate; `runChordDecode` and `runFullSpine` call it in place of their two `symbolFor` lambdas (#6) | nothing |
| H-7.4-11 | `runReachBackAB`'s ON arm drops the three literals (8, 0, 0.0) and takes `ReachBackOptions`' defaults from `regionanalyzer.h` (they are equal today: 8, 0, 0.0) | nothing (`--reachback-ab` output identical) |
| H-7.4-26 | `runFullSpine` computes the phrase-boundary profile once and reads the picked set off it (`phraseBoundaryTicks(score)` is `computePhraseBoundaryProfile(score).pickedTicks` by its definition) | no analysis field; `wallTimeDecodeMs` (a wall time, different on every run anyway) is expected a little lower |
| H-7.4-27 | the per-slice measure and beat are read from the score before the legacy `analyzeScore` wall-time call, so nothing after that call reads the score; the banner and the two in-function comments say what the call is and enumerate what follows it | nothing (checked on bwv227.7 with the start binary: the fullspine dump's 112 slice positions equal `--decode-chords`' (which never calls analyzeScore), 0 differ) |
| F-7.4-2 | the dump's `phraseBoundaryTicks` comment and `compare_l6_oracle.py`'s docstrings say it grades the L1.5 picked set as a proxy for L3's principal phrase reading (ends and beginnings pooled; the piece's end tick can be in it: observed on bwv227.7, its end tick 24960 is in the set); `compare_l6_oracle` prints one line saying so before its figures | no figure of `compare_l6_oracle` moves; its stdout gains one leading line |
| F-7.4-3 | a comment at the per-slice phrase flag and at the cadence emission says the cadences' phrase gate reads the same proxy | nothing (comment only); row stays open (`waits`) |

**B2-2 (diagnostic flags only: `--validate-slices` and `--dump-vl`; default `.ours.json` and every `run_bach_preset.py` dump unchanged).**

| row | change | expected to move |
|---|---|---|
| F-7.4-1 | `runSliceValidation` no longer stops each check at its first violation: every violating moment is listed, and the per-stem JSON adds `violationCount` and a `checks` list (each invariant, its violation count, and the B-statement it answers where the adjudication rules one: B8 for the covering and positive-width checks, none for the others) | `--validate-slices` JSON gains two keys; on a passing stem nothing else changes; `validate_slices_corpus.py`'s figures unchanged (it reads `ok`, the stats, and each violation's four fields, which keep their shape) |
| H-7.4-3 | the covering checks first test for an empty slice list over a domain of two or more boundaries, and record it as a `covering-empty` violation instead of reading `front()`/`back()` of an empty vector | no output on any correct slicer run (the case needs a slicer failure) |
| H-7.4-15 | `runVlDump` applies the tool's `excludeStaves` (drops excluded staves' notes from the view's input), as the tool's other paths do | `--dump-vl` output changes only for a score whose staff the tool excludes but the note model marks eligible (e.g. a part named "Chords"); on the Bach corpus nothing (no such staff) |

New test `tools/test_batch_analyze_B2.py` (same arguments as `test_batch_analyze_regressions.py`): asserts the
`--validate-slices` JSON carries `violationCount` 0 and the `checks` list with B8 on the covering checks (fails before:
keys absent), and that `--dump-vl` on a generated two-part MusicXML whose second part is named "Chords" has no reduced
line on staff 1 (fails before: the line is there).

## Rows I expect to hold (no change made)

- **H-7.4-8**: renaming the alternatives' `confidence` changes the region schema the standard `.ours.json` shares (the
  default output must not change) and its readers: held, the fix lies in the shared schema and its readers.
- **H-7.4-12**: the bound's home is `regionanalyzer.h:100` (src, not my files): held, fix there.
- **H-7.4-17**: replacing `fsFifthsForTonic` by the published primitive (`keySignatureFifthsForKey`, the legacy-side
  one; the joint copy is itself a declared duplicate of it) changes the fullspine dump's local key for keys whose
  relative major is F#/Gb, B/Cb or C#/Db on the far side of the reference: held (changes a dump output).
- **H-7.4-21, H-7.4-22, H-7.4-23, H-7.4-24, H-7.4-25, H-7.4-29**: each fix changes the `--dump-fullspine` output (the
  modulation recompute's confidence, the regions' `keyConfidence`, the phrase and final-bar flags the cadence detector
  reads, the per-slice notes and masks): held (a dump that `run_bach_preset.py` passes, which act 7 requires
  byte-identical).
- **F-7.5-2**: the fix is in the joint arm (`jointdecoder`'s `evBass`, `jointnotationrecord.cpp`, and the joint render
  in B3's range) and changes the joint output: held (group 3).

No a8 figure, `.ours.json`, golden or other tool's recorded figure is expected to move by any patch of this piece.
