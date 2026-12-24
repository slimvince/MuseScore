# Piece R, run 10: prediction (written before any run of the tool)

## What I will do
Write one command script (`R_flag_dumps.py`) that runs ten flags of `batch_analyze` on the 20 chorales of
`F/sample20.txt`, preset Baroque, one flag per process, 200 processes for a full run; and one comparison script
(`R_compare_flags.py`). Establish both with the start program (`<scratchpad>/bin/`) by two full runs, one process at a
time. Extend run 9's commit list to the start commit `c13a884268`. I change no repository file.

Arguments: `--diagnose-measures` gets every number from 0 to the score's measure count; `--dump-key-candidates` gets
every quarter tick (480) from 0 up to the score's end (both read from the MusicXML, so they do not depend on the
program run); the other eight take none.

## Premises
| # | Premise | State |
|---|---|---|
| P1 | All ten flags exist at the old state bb9bb1dae7 | verified (`git grep` of its option loop: 5152-5319) |
| P2 | Timing fields: `wallTimeLegacyMs`, `wallTimeDecodeMs` (`--dump-fullspine`); `offMs`, `onMs`, `offMsTotal`, `onMsTotal` (`--reachback-ab`); the other eight write none; none of the ten writes a path | verified by reading each writer at both states |
| P3 | Between the old state and the start, the only non-test files under `src/` that changed are `joint/*` (4 sources), `param/paramoverride.*` and `notation/internal/notationcomposingbridge.*`; none is called by the ten flags' paths except the parameter registry | verified (`git diff --stat`), the calls by reading |
| P4 | The Baroque preset delivers the same values: `kWStepIn`'s initializer is 0.125 at both states, `bassNoteRootBonus`'s removed write equaled the default 0.70 | first half verified; second half read by run 9's R, not re-read |
| P5 | No chorale staff is excluded by either staff rule (parts Soprano, Alto, Tenor, Bass; no percussion clef; no staff marked not printed) | verified in the scores (`scan_scores.txt`) |
| P6 | The regions `--diagnose-measures` and `--dump-key-candidates` see are those of the Baroque legacy pass's outputs | by reading (`analyzeScore` with the same arguments); not run |
| P7 | Every dump is deterministic after P2's removals | unverified; the two runs test it |
| P8 | Every process exits 0 | unverified (these paths return normally, so the teardown failure OI-388 describes could show) |

## What I expect
1. **Start against start:** all ten flags identical on all 20 chorales after the removals (0 differences of 200 files).
2. **Old against start (act 5), eight flags** (`--dump-fullspine`, `--decode-keymode`, `--decode-chords`,
   `--reachback-ab`, `--dump-region-keymargin`, `--dump-vl`, `--dump-fanout`, `--dump-joint-probe`): 0 differences of
   160 files.
3. **Old against start, `--diagnose-measures`:** differences on exactly **9 of 20** chorales (bwv166.6, bwv244.10,
   bwv256, bwv316, bwv336, bwv382, bwv7.7, bwv80.8, bwv84.5), at 11 measure numbers borne by two measures each: 11
   blocks only in the start's output, and `occurrence` / `occurrences` added to the other 11. Commit 28b050e76d intends
   it.
4. **Old against start, `--dump-key-candidates`:** differences on exactly **6 of 20** chorales (bwv244.10, bwv383,
   bwv412, bwv46.6, bwv7.7, bwv84.5): 14 stub entries only in the start's output, one for each quarter tick no region
   holds. Commit 28b050e76d intends it.
5. **Any other difference** would contradict the reading of the diffs.
6. **Wall time:** 200 processes at 1 to 4 s each, 5 to 12 minutes for a full run at one process.

Items 3 and 4 come from the start's legacy pass outputs already in `F/start_legacy/baroque/` and the diffs, read by
`R_scan_scores.py` (`scan_scores.txt`).
