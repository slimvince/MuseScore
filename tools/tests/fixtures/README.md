# Stage 1d metric-script test fixtures — hand derivations

These fixtures pin the **metric definitions** implemented by `tools/compare_analyses.py`,
`tools/characterise_bir_false.py`, and `tools/compare_rn.py`. Every expected count below
is derived by hand and cross-checked against a probe run of the actual functions
(`python tools/...` / direct calls) — never inferred from docstrings alone.

All fixtures use **ticks-per-beat = 480** and **measure 1 anchored at tick 0**, so the
DCML `(measure, beat) → tick` conversion in `compare_analyses._dcml_time_spans`
(`tick = measure_start + (beat-1)*tpb`) is trivial to follow.

---

## `rn/probe_rn.ours.json` + `rn/probe_rn.harmonies.tsv` — `compare_rn.score_piece`

9 regions, all measure 1, beats 1..9 → ticks `(k-1)*480 .. k*480`. The DCML TSV
(`mn_onset = k-1`, so `beat = k`) lands one row per beat, so alignment is 1:1 by exact
tick overlap. Roots: DCML root_pc comes from the **`numeral`** column resolved in the
**`localkey`**; the RN string compared comes from the **`chord`** column.

| beat | ours rn (root) | DCML chord / numeral @ localkey (root) | bucket | why |
|------|----------------|----------------------------------------|--------|-----|
| 1 | `I` (0)   | `I` / `I` @C (0)    | **exact**    | norm equal, root+case match |
| 2 | `I` (0)   | `I6` / `I` @C (0)   | **partial**  | root+degree-case match, inversion differs |
| 3 | `V` (7)   | `I` / `I` @G (7)    | **key_disagree** | root match (7); degree token differs (V vs I) but coarse quality both `Maj` → key/mode-context error, NOT quality error. **2026-06-04 regression pin.** |
| 4 | `V` (7)   | `v` / `i` @G (7)    | **quality_disagree** | root match (7); coarse quality `Maj` vs `Min` differ → true quality error |
| 5 | `ii` (2)  | `V` / `V` @C (7)    | **root_err** | roots 2 ≠ 7 |
| 6 | `iiø65` (2) | `ii%65` / `ii` @C (2) | **exact**  | `%`→`ø` normalization makes strings equal |
| 7 | `V` (7)   | `V(4)` / `V` @C (7) | **exact**    | paren figured-bass `(4)` stripped |
| 8 | `[C:]I` (0) | `I` / `I` @C (0)  | **exact**    | key-prefix `[C:]` stripped |
| 9 | `→V` (7)  | `V` / `V` @C (7)    | **exact**    | modulation marker `→` stripped |

Derived totals: **matched=9, exact=5, partial=1, key_disagree=1, quality_disagree=1,
root_err=1.** Buckets partition `matched` (5+1+1+1+1=9). ✓

**Sum invariant (2026-06-04 fix):** the old single `quality_err` bucket = #(root matches
AND degree token differs) = beats 3 and 4 = **2**. After the fix `key_disagree +
quality_disagree = 1 + 1 = 2`. ✓ (The fix conserves the total while routing the V→I
shape to `key_disagree` instead of mislabelling it a quality error.)

**root_agree vs rn_agree:** `root_aligned=9`; `root_agree=8` (only beat 5 mismatches pc).
`rn_agree = exact + partial = 6`. Beat 3 is the deliberate divergence: `root_agree=True`
yet not rn-exact — root agreement does **not** imply RN agreement.

---

## `bir_corpus/` — `characterise_bir_false.main()`

One synthetic score `probe01` (4 regions, measure 1, beats 1..4). `ours.json` and
`music21.json` align 1:1 by tick. The WiR rntxt (`probe01.wir.txt`,
`m1 C: I b2 V b3 IV b4 bII`) gives DCML roots I=0, V=7, IV=5, bII=1, aligned by the same
`(measure,beat)→tick` conversion.

A case enters the BIR=false residual set **iff** (script lines 95–104):
`classify(ours,music21).category == 'chord_disagree'` **and** `not ours.bassIsRoot`
**and** `three_way_classify(ours,music21,dcml) == 'music21_dcml_agree'`.
`delta = (our_root − dcml_root + 12) % 12`.

| beat | ours root / bassIsRoot | m21 root | DCML root | classify | three-way | counted? |
|------|------------------------|----------|-----------|----------|-----------|----------|
| 1 | 7 / **False** | 0 | 0 | chord_disagree | music21_dcml_agree | **YES — delta=(7−0)=7** |
| 2 | 2 / **True**  | 7 | 7 | chord_disagree | music21_dcml_agree | no — `bassIsRoot` excludes it |
| 3 | 5 / False | 9 | 5 | chord_disagree | dcml_ours_agree | no — we match DCML |
| 4 | 1 / True  | 1 | 1 | full_agree | all_agree | no — not a disagreement |

Derived: **TOTAL genuine BIR=false = 1**, delta histogram **{7: 1}**.

Beat 4 doubles as the **enharmonic/pc point**: DCML `bII` resolves to pc 1 (Db ≡ C#);
the comparison is purely pitch-class based, so the analyzer root_pc 1 agrees regardless
of spelling.

The script's WiR *discovery* (`dcml.find_wir_file` / `_build_wir_index`, which needs a
real When-in-Rome repo tree with `remote.json`) is stubbed in the test; the WiR
*parser* (`parse_rntxt_file`) and the *classification + delta* code run for real.

---

## `align/contract.ours.json` — `compare_analyses.load_analysis`

One region exercising the camelCase-JSON → snake_case-dataclass field mapping
(`rootPitchClass→root_pc`, `bassPitchClass→bass_pc`, `bassIsRoot→bass_is_root`,
`noteCount→note_count`, `pitchClassSet→pitch_class_set`, `chordScore`,
`chordScoreMargin`, `keyModeRunnerUp→key_runner_up`, `alternatives`). This pins the
input contract that all comparators depend on.

---

## `wir_placement/` — `dcml_parser.load_wir_regions`'s label placement (`test_wir_placement.py`)

Six Bach chorales, each a score and its When in Rome analysis, for the placement of When in Rome
labels from the score (OI-390, OI-184's pickup; fix plan run 2, piece G3):

| chorale | what it pins | source score (`tools/corpus/`) sha256 | When in Rome folder |
|---|---|---|---|
| bwv10.7 | no pickup, no split bar | `0c2c9e6366461c762c32aa5a1ab6e07acb9e565f24576528277c781f42fd20bb` | 358 |
| bwv101.7 | a one-quarter pickup; split bars 4 + 4a, 8 + 8a | `22ac2f367809b57fe4dc8821699af31711139be9152c44d86814c3b9438afbb5` | 292 |
| bwv113.8 | the pickup written as measure "1"; split bars written as numbered measures "5" + "6", "10" + "11" | `223fe4a6f1b975dd9b0df55dde19afbc36e8d54ff59fb4622ceef119ba4a72f1` | 294 |
| bwv123.6 | 3/2: a beat is a half note | `9c79f66bac357ebede24e364d28505238b646a1735b3dae2e4f33c8e634b80c2` | 194 |
| bwv276 | the file's 5/4 bar 20 = written measures 20 + 21 | `28e3e33ce5731cbb2191aa815f6048f888605a0e3650d396fbd81fb4048efd32` | 197 |
| bwv4.8 | a three-quarter written bar 4 (music21's whole-file placement differs from bar 5 on) | `1c74d60a33fce0711aafc48dbca5a8056c011a5cb54d818d526924b3f9bbf9c9` | 184 |

- `<stem>.xml` is the FIRST PART of `tools/corpus/<stem>.xml` (the score the graded `.ours.json`
  was made from), reduced to the measure-number attributes, `<divisions>`, `<time>`, repeat
  barlines and each note's pitch and duration. When it was made, `dcml_parser.score_written_measures`
  gave the same written measures (number, start, length, time signature) on the reduced file and
  on the full score, for every chorale; the file's first comment says so and names the source's
  sha256.
- `<stem>.analysis.txt` is the When in Rome clone's
  `Corpus/Early_Choral/Bach,_Johann_Sebastian/Chorales/<folder>/analysis.txt`, byte for byte.

The pinned ticks in the test are derived by hand from the written measures (its docstring gives
each score's structure); the music21 tests compare the placement with music21's own reading of the
same files and skip when music21 is not installed.

Two more chorales, for the unfolding of a written-out repeat (`test_wir_placement_unfold.py`; fix
plan run 3, piece W, ruled 2026-12-22, 06:29, Q1 (b)), made the same way but keeping more parts and
each note's ties, chords, backups and forwards (condition (c) of the unfolding compares every part
note for note, a tied continuation being part of its note):

| chorale | what it pins | parts kept | source score (`tools/corpus/`) sha256 | When in Rome folder |
|---|---|---|---|---|
| bwv110.7 | the repeated passage is the pickup and three beats of bar 1 (`m1 … b3 i :\|\| b4 D: I`) | all four | `5d9f9ce1ff5027cf74902cbe332c46d8e00e771624e8caf4a0543781db52124a` | 055 |
| bwv277 | a `:\|\|` that ends its line after a pickup; part 2's second pass writes two tied eighths where the first writes a quarter | 1 and 2 | `4312406596bacbe269a79eef3d4cc397c7dd9e286e538547cff835627f586083` | 015 |

`probe_one_bar_4_4.xml` is made up: one 4/4 bar of four quarter notes from tick 0, the score of the
synthetic one-bar stems of `test_metric_scripts.py` (`bir_corpus/probe01`) and
`test_metric_primitives_l0l1.py` (`probeA`), whose labels `load_wir_regions` places from a score
since OI-390 (a stem with no score stops the reader: ruled 2026-12-22, 06:29, Q6 (b)).

---

## Alignment / classify / three_way / extract_quality / classify_pair

These are pinned with **inline-constructed** `Region` / `DcmlRegion` objects in
`test_metric_scripts.py` (no data files needed) — see the per-test docstrings for the
threshold-bracket derivations (`align_regions`: 50% boundary, lenient-OR containment,
multi-candidate max-overlap, zero-length, no-overlap).
