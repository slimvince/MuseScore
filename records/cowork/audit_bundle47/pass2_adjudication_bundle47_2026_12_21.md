# The adjudication of paste 2 over the audit's portions 4 to 7 (catch-up rows, pass 2), 2026-12-21

> Cowork, Opus. Paste 2 of 2: landing `8d97f3cb5c`, freeze 1 `df5445722e`, predictions `9800216954`, instrument
> `331e70d3d7`, freeze 2 `aabc955610`, revert `652be245f8`, report `10f6d91245`
> (`records/cc/reports/cc_report_audit_bundle47_pass2_p4_2026_12_20.md`). Nothing here edits code or a frozen table.
> The per-hit routes are in the CSV beside this file (1,145 lines). P4 is judged in
> `records/cowork/audit_p4/p4_judgment_bundle47_2026_12_21.md`.

## 1. The checks, re-run on a clone of `10f6d91245`

- The seven catch-up blind checks at freeze 1 (`bundle47_catchup_check.py --batch 1.C1 … 7.C1`): rows 11, 14, 2, 55,
  207, 217, 176; findings 3, 4, 3, 13, 10, 3, 2; problems 0 each.
- The 29 pass-2 pieces at freeze 1 (sweep and 4.1 … 7.18) and the seven catch-up reviews at freeze 2: problems 0 each.
- `--piece all`: hits 1,145 (726 new), notes 6, disagreements on 52 of 7,070 rows (4 recorded earlier), catch-up
  disagreements on 7 of 682 rows. Same as the report.
- `p4_check_bundle47.py` (instrument `331e70d3d7`, predictions `9800216954`): rows 3,200, lines 4,798, predictions met
  4,354, drivers 444, problems 0. Same as the report.
- `git diff 8d97f3cb5c 10f6d91245 -- src tools/batch_analyze.cpp` is empty.
- A slip of this session: its first read of `records/cowork/progress.md` and of the report's headings was by `cat` and
  `grep` in the device shell, against the progress file's rule. Read only; nothing changed. Everything after was read
  on the clone.

## 2. The error estimate, per portion (blind pass + catch-up rows)

The run's own count (52 − 4 = 48 on the 7,070 rows, 7 on the 682) is corrected by the self-checks (report §9 and
Appendix B): one frozen line does not hold (7.18, `theta_fit.py:312`); owed lines never written are counted in, to be
safe: 7.6 rows 5311 and 5324; 7.14 `run_bach_preset.py:203`; 7.17 `test_oracle_root_metric.py:123`; 7.2's self-check
(e), `analyze_inversion_errors.py:280, 317, 320`; 7.8's self-check, `check_parity.py:511` (conditional, counted);
7.C1 `analyze_inversion_errors.py:233, 319`; 1.C1 row 36; the 4.C1 blind self-check's grace-note line; the 5.C1
blind self-check's three lines. 5.C1's `chordvoicing.cpp:116` and 7.C1's two `music21_batch.py` lines (music21's own
code, outside the blind reads) stay counted.

| Portion | Rows (blind + catch-up) | Errors | Rate | Wilson upper bound |
|---|---|---|---|---|
| 4 (voice-leading) | 446 + 55 = 501 | 1 | 0.2% | 1.1% |
| 5 (write-back) | 700 + 207 = 907 | 12 | 1.3% | 2.3% |
| 6 (outside) | 1,134 + 217 = 1,351 | 7 | 0.5% | 1.1% |
| 7 (measurement) | 4,790 + 176 = 4,966 | 48 | 1.0% | 1.3% |

**All four are under the 5% limit: the verdicts stand**, corrected by the disagreement lines. The 27 catch-up rows
carried back to portions 1 to 3 give 1 error (1.C1 row 36); those portions stay certified.

## 3. The new hits (726), by the routes ruled 2026-12-17 22:49 and 2026-12-20 09:05

Withdrawn by the self-checks: H-7.2-4, H-7.18-30 (with its disagreement), H-S-22. Class changed: H-7.C1-2 to class 1
(7.C1 self-check). `covered_by` corrected to NEW where a self-check showed the finding does not state it (H-7.2-7,
H-7.2-12, H-6.4-5, -21, -22 in part); these stay in their groups.

| Group | P4 | P5 | P6 | P7 | P1-3 | All | Route |
|---|---|---|---|---|---|---|---|
| A. Live code against a ratified standard (class 1) | 1 | 26 | 28 | 262 | 4 | 321 | Fix plan (portion 7's: measurement group) |
| B. Required part nothing builds (class 2) | 0 | 0 | 0 | 10 | 0 | 10 | Fix plan, built with its layer |
| C1. Legacy arm only (class 6) | 2 | 11 | 6 | 5 | 3 | 27 | No fix; retires with the arm, after harvest |
| C2. No production caller (class 6) | 33 | 18 | 28 | 9 | 2 | 90 | No fix while unwired; owed before wiring |
| D. The audit's own apparatus | 9 | 3 | 5 | 51 | 2 | 70 | Rowed, not surfaced |
| E. Comment, docstring or test claim the code contradicts (class 1) | 0 | 9 | 6 | 104 | 1 | 120 | Corrected with its code |
| F. Spec silent or small (classes 4, 5) | 1 | 7 | 17 | 47 | 1 | 73 | Phase-3 inventory, fix-plan notes |
| G. Verdict correction only (class 7) | 0 | 0 | 0 | 8 | 0 | 8 | None beyond §2 |
| H. Needs a citation or data check | 0 | 0 | 3 | 1 | 0 | 4 | Fix plan, with the check |

(The sweep's hits are counted in the portion of their row. 419 covered hits restate findings already sorted.)

**What matters most among them:**
1. **The batch tool's joint corpus is one figure three times:** `tools/corpus/{baroque,jazz,default}` are identical
   but for the preset field, because `--preset` never reaches `--joint-inference` (H-7.6-29). Every per-preset joint
   figure published so far is the same number three times.
2. **Silent incomplete decodes:** `runJointInference` and in-app `produceNotationRecord` never read
   `DecodeResult::complete`; an incomplete decode writes empty regions and exits 0 (H-7.5-38, H-6.1-3). The decode also
   takes notes from staves `main` marks ineligible (hidden, drum, chord-track) (H-7.5-37).
3. **Destructive defaults:** `run_validation.py --output tools` rewrites the ignored `tools/corpus` with legacy output;
   `open_items_split_check.py --split-baseline` overwrites a committed report; five joint diagnostic options overwrite
   committed files in `tools/joint_estimator/`; the Stage-5 fit driver with no arguments deletes the committed ledger.
4. **When in Rome beats:** RomanText beats are in the meter's beat unit (3/2, 12/8, 9/8), ours are quarters, so labels
   after beat 1 land early in those meters (H-7.9-22). DCML `mn_onset` is a fraction of a whole note (F-7.C1-1).
5. **In-app:** a `Harmony` erased from `segment->annotations()` while it is iterated (`notationinteraction.cpp:8234-8240`,
   undefined behavior, in production `addAnalyzedHarmony`); the Tune-as submenu and the Roman-numeral menu items exist
   only when `analyzeForChordFunction` is on (default off), so the "production" reach of F-6.5-1 (and possibly F-5.1-11,
   F-5.2-1, F-5.3-9) does not hold at the defaults: those stay class 1 (reachable by a user setting), noted.
6. **Corrections to earlier records:** F-7.14-2 has no effect today (key-fail counts 0); the note on F-4.2-1 holds for
   View B's input only; the P6 note on `composingconfiguration.cpp:833` misses the page's direct setters; F-5.1-8's
   minor-key outcome is not asserted (the decoder roots `VII | Dim` in minor on the raised seventh).

## 4. The attention points

1. **Concert pitch (checked at the code by this session; Vincent's question answered).** Transposition is well defined
   and MuseScore stores both spellings per note: `tpc1` (concert) and `tpc2` (transposed). `Note::tpc()` returns
   `m_tpc[concertPitchIdx()]`, which follows the score's concert-pitch display toggle (`note.cpp:700-703, 826-829`;
   `engravingitem.cpp:1880-1883`). Our note model reads `pitch = ppitch()` (always sounding) but `tpc = tpc()`
   (displayed) at `note_model.cpp:54` and `:97`, the only two such reads in `src/composing` and `src/notation`. So on a
   transposing staff shown at written pitch the analysis gets a sounding pitch with a written spelling, and its input
   changes when the user presses the Concert Pitch button. **It is a plain bug, not a design question: the fix is
   `tpc1()` at those two lines** (L1, class 1). Reach: the chorales and the measurement corpora have no transposing
   staves; of the device's extra scores, 15 of the 23 large scores and many jazz/big-band scores have transposed staves
   stored at written pitch (some are octave-only, which does not change spelling). Effect not measured; the fix's own
   run shows which snapshot goldens move.
2. **Tuning and click cost.** Region tuning decodes the whole score once per tie chain (18.6 h on Brandenburg 4 III);
   selecting a note, the context menu and Tune as each decode the whole score (about 2½ minutes on that score, from the
   code and one timing). Into the fix plan, first in its own performance group: pass the held record into
   `computeTieChainOffset`, then one record cache per score edit. Proved by unchanged snapshot goldens; any golden that
   moves goes to Vincent.
3. **The 0xC0000409 abort** of `batch_analyze --joint-inference` on three large scores (after the output is written on
   Dvořák II). Into the fix plan, investigated with item 2.
4. **The two missing catch-up rows** (`phraseboundaryview.cpp:257` `pickPeaks`, `:461` `phraseBoundaryTicks`, with
   their branches and literals): owed a blind verdict, a review and a P4 count (closing run, §6).
5. **P4 blind spots** (a dead sub-test in a multi-line Python condition, a dead disjunct in a C++ `if`): recorded in
   the rules for later counting runs; not re-counted now (the rows concerned are named by their self-checks and
   already carry hits).
6. **The Grep trap** (the Grep tool hides the 9 tracked `tools/cc_*` files). This session checked every Grep-based
   claim in portions 4 to 7 (248 claims over 67 names) against those 9 files: only 9 claims name something the files
   use (`MU_KEY_COLLECTION_PROBE` H-7.6-32; `WIR_DIR` at `theta_fit.py:36`; `analyzeChord` H-7.1-1; `dcml_parser`
   H-7.11-24; `parse_rntxt_file` H-7.11-49; `romanText` H-7.11-33; `uncertainThreshold` at `batch_analyze.cpp:1381`;
   `validate_corpus_dir` H-7.7-34; `bounds` on 7.1's `analysistypes.h` rows). The files are one-off probes, so a
   reader there makes nothing production; the 9 are re-judged in the closing run. Later dispatches search with
   `git grep`.
7. **The When in Rome pickup point** (UNVERIFIED): `_dcml_tick_for` assumes our pickup bar is measure 1; the joint
   writer numbers it 0. One run on one joint-arm chorale settles it (closing run, §6).
8. **The 13 proposed open-items rows** (report §11): write all 13; row 13 is an edit of OI-131 (its "read by no code"
   is stale). Row 9 is settled as a rule: a production crash seen through a driver is recorded as an open item and the
   run goes on (act 10 wins over rule 5).
9. **New problem types:** add five: DT-33 a comment, docstring or help text the code contradicts (other than DT-12,
   -27, -31, -32); DT-34 a loud crash on an unguarded edge that loses results already computed; DT-35 a test that
   cannot fail; DT-36 text written into JSON without escaping; DT-37 report content whose order depends on a process
   pool. The `--resume` duplication (7.15) is an instance of DT-34's family, recorded under it.
10. **The departures** (pytest without `--user`, drivers started during the last shard, the `git grep` sentence in 13
    self-check briefs, the 4-to-8-hour estimate): accepted; none touched a table.
11. **Measurement procedure for later counting runs** (report §10.2): a per-score time limit, results per score,
    cost-aware sharding, a smoke run on each population's costliest score with a written bound, measured driver
    estimates, placeholders checked against the runner. Into the rules in force.

## 5. Harvest of pass 2 (C1, C2 and F hits)

One YES: **per-note retuning protection** (`RetuningSusceptibility` with `computeSusceptibility`, no caller; H-6.4-23,
H-6.5-10): a note the user marks with an anchor expression stays at zero offset, and a reserved middle class keeps long
or fermata notes from being split. Described in `ARCHITECTURE.md` §11.3c and OI-62, in no ratified specification. To
the phase-3 list. Every other C1, C2 and F hit is a copy, a comment, a stale name or a missing check: NO.

## 6. The closing run (one Claude Code paste, all pieces at once)

Five independent pieces, run in parallel, one freeze, then the landing of this record set:
- **K1** blind verdicts for the two missing functions' rows (`pickPeaks`, `phraseBoundaryTicks`), then its review.
- **K2** their P4 count on the chorales (the counter cherry-picked from `331e70d3d7` for that one file, then reverted).
- **K3** the When in Rome pickup run on one joint-arm chorale (`001`), with the expected tick written before the run.
- **K4** the 9 Grep-trap claims re-judged with `git grep`.
- **K5** writing the 13 open-items rows and the five problem types into `DEFECT_TYPES.md`.
K1 and K2 depend on each other only through the row list, which this side writes before the paste.

## 7. What the sign-off of portions 4 to 7 covers

Each portion has gone through all seven steps: (1 of 7) blind pass, 7,070 rows and 101 statements, 370 findings;
(2 of 7) P6 samples 0, 0, 1 and 1 of 120; (3 of 7) adjudication, ruled 2026-12-20 09:05; (4 of 7) harvest, 9 YES plus
1 here; (5 of 7) pass 2 above, verdicts standing in all four; (6 of 7) P4, judged in its own record; (7 of 7) the
sign-off. The closing run's two rows belong to portion 4; a finding from them goes to the fix plan without reopening
the sign-off.
