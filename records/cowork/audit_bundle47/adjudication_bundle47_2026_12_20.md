# Adjudication of the blind pass over portions 4 to 7, 2026-12-20

> Cowork, Opus 5.5. Run checked: `70e9a54d54`..`f3aeb75130` (freeze `0e3ad0b416`). All 30 form checks re-run on a
> clone: 0 problems each. src/ and tools/ unchanged from `c4a3ad6ec3`. Per-finding table:
> `adjudication_bundle47_2026_12_20.csv` (370 rows: finding, batch, group, kind, five_way, route, cluster, harvest,
> checked, text). Worker records: `adj/adj_{p4,p5,p6,p7a,p7b}.md`, P6 records `adj/p6_p{4..7}.md`.

## 1. P6 sample check (120 rows per portion; seeds recorded on the device before the draw, 09:05)

| Portion | Seed | Disagreements | Wilson 95% upper | Result |
|---|---|---|---|---|
| 4 voice-leading | 14142135 | 0/120 | 3.1% | passes |
| 5 write-back | 17320508 | 0/120 | 3.1% | passes |
| 6 outside | 22360679 | 1/120 (`just_intonation.h:66` ESTABLISHED → UNFIT) | 4.6% | passes |
| 7 measurement | 26457513 | 1/120 (`dcml_parser.py:524:branches:1` ASSUMPTION → FACT) | 4.57% | passes |

The verdicts stand. The two disagreements are carried to pass 2 as corrections.

## 2. Findings by group (370)

| Piece | A | B | C1 | C2 | D | E | F |
|---|---|---|---|---|---|---|---|
| Portion 4 | 1 | 6 | 0 | 16 | 14 | 0 | 0 |
| Portion 5 | 23 | 0 | 5 | 2 | 2 | 13 | 1 |
| Portion 6 | 2 | 0 | 3 | 1 | 2 | 17 | 0 |
| Portion 7 (7.1-7.9) | 50 | 13 | 0 | 0 | 2 | 8 | 1 |
| Portion 7 (7.10-7.S) | 90 | 76 | 0 | 5 | 0 | 6 | 11 |
| **Total** | **166** | **95** | **8** | **24** | **20** | **44** | **13** |

A = running code against a ratified standard (class 1, fix plan; portion 7's go to the measurement group).
B = something a ratified spec requires that nothing builds. C1 = legacy arm only (exempt). C2 = no production caller.
D = tag or portion moves (rowed in pass 2's catch-up batch). E = wrong comments. F = both right differently (spec
questions, recorded for the fix plan, not decided now).

## 3. What matters most

1. **DCML parser roots (`tools/dcml_parser.py` `_compute_root_pc`, ~141-159).** Verified against ms3's
   `roman_numeral2semitones`: DCML roots minor-key numerals on the natural minor scale (VI=8, VII=10) whatever their
   case, and adds a semitone per `#`. The parser adds +1 for a lower-case vi/vii in minor and then the `#` on top, so
   `#viio` gets the tonic as its root, `#vi` gets 10, and plain lower-case vi/vii in minor are a semitone high. About
   11,381 rows carry these numerals. Every DCML-graded root figure published so far is suspect until re-graded. This
   was already owed item 7 (read-only check); the blind pass found it independently. The audit's own verdicts do not
   depend on these figures, so it is not an audit stop. The RomanText path (line 579) uses the same function under
   music21's convention, where the +1 may be right; check it separately before fixing.
2. **Python inventory gap.** `gen_inventory.py` (~1258) skips any literal equal to 0 or 1, which also drops float
   0.0/1.0 and -1.0 (the C++ path drops only the tokens "0" and "1"). 175 float literals in 36 Python tool files have
   no row (largest: c1_reliability.py 42, test_metric_primitives_l0l1.py 20, compare_analyses.py 17).
3. **User-visible:** "Tune as" ignores the rival the user picks (F-6.5-1). Augmented sixths: the chord staff writes a
   tonic major triad (record carries the framework tonic as root).
4. **New for the L2 fix plan:** `jointfactadapter.cpp:279` `melodic()` breaks L2-S24 (F-4.S-4).
5. **Measurement:** calibration mixes the joint and legacy arms and its fit/held-out split leaks (F-7.6-2);
   When in Rome global key invented from the first key token; about 30 tools skip the transposed-edition correction
   (`load_wir_regions`); the parser drops `@none`/NC, Ger/Fr/N/Cad64, roots It6 on the tonic, never reads `special`;
   `compare_analyses.py:176` reads IV/iv/It6 as I/i and `compare_rn.py:179` cuts the suffix at the first slash (both
   owed as new rows); theta_fit's held-out pieces influence candidate choice (minor M-S19 (b) departure).
6. **Needs Vincent later (fix plan, under #22):** some fixes touch ratified gate figures (the hard stop, the 9600-tick
   tripwire, the OI-33 key denominator). Kirnberger III values possibly ~2 ¢ high: unestablished, citation check owed.
7. **Spelling cluster A1** rests on reading L3-S5 as "not falsified by a display layer showing its own respelling".

## 4. Harvest (useful and missing from the spec): 9 YES

F-4.2-3, F-4.S-7, F-5.1-14, F-7.8-8, F-7.10-14, F-7.12-7, F-7.13-10, F-7.16-6, F-7.S-7 (texts in the CSV). They go to
the phase-3 list.

## 5. F findings (13), recorded for the fix plan

F-5.1-14, F-7.8-8, F-7.10-2, F-7.10-14, F-7.10-15, F-7.10-16, F-7.12-7, F-7.13-10, F-7.15-4, F-7.16-5, F-7.16-6,
F-7.17-9, F-7.S-7. Most concern OQ-M3 (modes) or scope.

## 6. Owed to paste 2 (pass 2 + catch-up + P4 of portions 4-7)

The two P6 corrections; the D moves; the two numeral-reader rows; the augmented-sixth row; the 175 float literals (if
choice 4 is adopted); P4 of all four portions (shared counter build and sweep; portion 7 by Python coverage).
