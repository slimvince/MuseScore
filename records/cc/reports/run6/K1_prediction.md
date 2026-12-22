# K1 — prediction (written before any change; not edited afterwards)

Piece K1 of run 6, `tools/dcml_parser.py`. Landing `f2a87b67e19bff8a4795b5654c365bb6e9a02bae`.
Worktree `C:\Users\vince\AppData\Local\Temp\claude\s\080889888503\scratchpad\wt-K1`.

## What I read the data to show before changing anything

A census at the landing (`K1/tmp/census.py`, output `K1/tmp/census_out.txt`; and `K1/tmp/grepwir.py`), over the
main tree's `tools/dcml/**/*.harmonies.tsv` (1,424 files, 304,239 graded rows) and the 348 When in Rome chorale files
that `find_wir_file` indexes (355 stems):

- TSV: `@none` 222 rows; `special` column Ger 988, It 501, Fr 329 (1,818); no numeral other than a plain degree;
  relativeroot chains (`V/vi` and the like) 930 rows; local-key chains (`vi/V`, `bIII/bIII/V`, …) 897 graded rows;
  no empty global or local key; no unreadable local key or relativeroot apart from the chains (whose first segment is
  read today); one odd global key spelling, `e.phrygian` (199 rows, read as e minor today); no marker row with an
  unreadable `mn`.
- When in Rome chorales: tokens dropped today: `N` and `N6` (Neapolitan; chorales 058, 194, 197, 262, 332, 360 =
  bwv174.5, bwv123.6, bwv276, bwv2.6, bwv418, bwv248.35-3), `Fr4/3` (146), `Ger6/5` (340), `:||:` (205). `It`, `It6`,
  `It6/ii` occur in 019, 089, 123, 216, 234, 303 and are rooted on the tonic today (they match `I`). No `Cad64`, no
  `NC`, no measure-range repetition line (`m32-33 = m26-27`; 2,174 such lines in 325 other When in Rome files). Three
  multi-level applied labels: `V6/5/V/III` (119 = bwv176.6), `V/V/III` and `V2/V/III` (324 = bwv81.7). 642 pivots
  (two numerals at one beat, a key token between); 5 same-beat pairs with no key token between (052, 076, 127, 283,
  370). No remote.json fails to read.
- The a8 wrapper `K1/tools/a8_wt.py` (imports a8 and every grader module from the worktree, sets the data paths to
  the main tree) reproduces the session's start a8 byte for byte at the landing (`K1/a8_landing` vs `G0/a8_start`).

## Per worklist row: what I will change, and what I expect to move

Figures named: **a8** = `tools/a8_rebaseline_measure.py`'s output (root, Roman-numeral, key home and local columns,
class-(a)/(b) durations, scored duration; the gate). **DLC baseline** = `tools/run_dlc_baseline.py`'s per-corpus
`root_agree_pct`, `rn_agree_pct`, `key_disagree`, `quality_disagree`, `root_err` and the grid figures (recorded in
`records/cc/reports/cc_corpus_wave1_report.md`; graded by `compare_rn.score_corpus` / `grid_score_corpus_tsv`). Also
`compare_rn.py --cross-corpus` (no committed record) and `compare_l6_oracle.py`'s key track (K6's file).

### Patch K1-1 (figure-neutral): wording, one-path refactors, failures made loud, a pivot's first reading kept, Cad64

| Row | Change | Expected effect |
|---|---|---|
| F-7.11-8 | Correct the beat-unit comments/docstrings: TSV `beat` = `mn_onset` (a whole-note fraction) + 1; RomanText `beat` = the beat token in the meter's own beat; `DcmlRegion.beat` has no single unit; the comparators place by `abs_tick`. (The RomanText beat units were established by run 5's placement, `music21_beat_offset`.) | none (comments) |
| H-7.11-26 | One constant for the number of skipped-row examples shown. | none |
| H-7.11-27 | One helper for a row's absolute tick (and its quarterbeats fallback) and one for its measure number, used by both TSV readers. | none (same arithmetic) |
| H-7.11-28 | The marker reader no longer turns an unreadable `mn` into 0: the row is recorded (an optional `skipped` list, else one stderr line), like the region reader. | none on the data (0 such rows) |
| H-7.11-29 | The degree reading was made one function by M1 (`_numeral_semitones`, b009bb8d78); the degree alternation still repeated in `_DEGREE_TOKEN`, `_NUMERAL_TOKEN`, `_RNTXT_TARGET_RE` is built from one constant. | none |
| H-7.11-44 | A When in Rome folder without the Chorales folder raises (FileNotFoundError naming it) instead of an empty index. | none with the data present |
| H-7.11-46 | The broad `except Exception: continue` over remote.json is removed: an unreadable remote.json raises, naming the file. | none (0 failures) |
| H-7.11-48 | A missing or malformed transposition-offsets file raises instead of disabling the correction. | none (file present) |
| F-7.S-10 | Its second half is H-7.11-48 (fixed here); its first half (pairing by catalogue path) is held (see A4 below). | none |
| H-7.11-37 | A measure-range repetition line (`m32-33 = m26-27`) raises ValueError naming the file and line instead of vanishing (the reader does not copy measures; music21's copy rule is not implemented from memory). | none on the chorales (0 such lines) |
| F-7.S-32 | A pivot's first numeral (read in the prevailing key) is no longer overwritten: it is kept on the region as an additive `pivot_first` (a DcmlRegion of its own, no tick), transposed with the region. The region's own reading stays the second numeral in the new key (M-S28 (f) as amended names the new key in advance). | none (no grader reads the new field) |
| (part of F-7.11-5) | `Cad64` is read as `I64` (M-S26 (a), settled 2026-12-09 21:55). | none on a8 (0 in the chorales) |

Proof: the suite at its count plus the new test file's tests; a8 byte-identical to the start a8 (through
`K1/tools/a8_wt.py`); the DLC baseline unchanged (TSV path unchanged except the marker reader's skip).

### Patch K1-2 (a8-neutral; moves the DLC baseline): DCML local-key and applied chains resolved through every link

| Row | Change | Expected effect |
|---|---|---|
| F-7.11-9 (TSV half) | `_resolve_dcml_key` resolves a chain (`vi/V`, `V/vi`, `bIII/bIII/V`) right to left, each link in the key of the link to its right, as ms3 2.7.1's `resolve_relative_keys` / `rel2abs_key` do (read in the wheel, `K1/ms3src/ms3/utils/functions.py` 5299-5375, 5556-5583; `transformations.py` 913-945). Applies to the local key and to the relativeroot. | a8 **unchanged** (When in Rome targets are single links until K1-4). DLC baseline **moves**: about 930 relativeroot rows and 897 local-key-chain rows of 304,239 change their root (and their key for the local-key chains); direction: root agreement up where our analysis follows the annotated chord, `key_disagree` shifts; magnitude: ALL `root_agree_pct` within ±0.5 points, per-corpus larger where chains are dense. `compare_rn --cross-corpus` and `compare_l6_oracle.py`'s key track move the same way (no committed record of either). |

### Patch K1-3 (moves a8, class (ii)): the Neapolitan read as bII

| Row | Change | Expected effect |
|---|---|---|
| H-7.11-43 (and the N part of F-7.11-5, F-7.17-7) | `N`, `N6` (RomanText) read as a major triad on the lowered second degree (M-S24 (a) 4): root = tonic + 1 semitone in either mode; `chord_symbol` and `roman_numeral` stay verbatim. | a8 **moves**: about 10 labels in bwv174.5, bwv123.6, bwv276, bwv2.6, bwv418, bwv248.35-3 now carry bII where the previous chord was stretched over them; root and RN columns move by well under 0.1 point, direction expected up for root (our analysis names the sounding chord); class (ii): only what is read at a place changes (the spans' edges come from labels already placed; the N gets its own span inside the previous one's former span; the scored duration is unchanged because both readings carry a root). Key columns unchanged (the key is the region's local key either way). |

### Patch K1-4 (moves a8, class (ii); stacked on K1-2): RomanText applied chains

| Row | Change | Expected effect |
|---|---|---|
| F-7.11-9 (RomanText half) | `_split_rntxt_applied` takes every trailing target link (`V/V/III` -> `V`, `V/III`), and the chain is resolved by K1-2's resolver. Cross-checked against music21 9.9.1's RomanNumeral for the three chorale labels. | a8 **moves**: 3 labels in bwv176.6 and bwv81.7 change root (V of V of III instead of V of III) and `roman_numeral` (`V/V` -> `V`); root column direction expected up, magnitude a few hundredths of a point at most; class (ii). |

### Rows I do not change

| Row | Verdict expected | Why |
|---|---|---|
| F-7.11-1, F-7.S-27 | already-fixed (b009bb8d78, run 1 M1) | DCML roots in minor follow ms3's natural-minor rule; key resolvers take the convention. |
| F-7.7-6, F-7.8-7 | already-fixed (3746d648e7, run 2 G1a) | cc_eg2_probe and classify_key_disagreement read through load_wir_regions. |
| F-7.14-9 | already-fixed (3746d648e7, 027422db06) | no tool outside the parser and its tests calls parse_rntxt_file. |
| F-7.18-1 | already-fixed (027422db06, run 2 G1b) | theta_fit reads load_wir_regions. |
| H-7.11-36 | already-fixed (b47dee4afd, run 5 W) | `_rntxt_time_signatures` reads body Time Signature lines; the placement uses the meter in force. |
| F-7.10-20, F-7.11-2, F-7.S-2, F-7.16-7 | held (D2) | `@none` / `NC` as a graded no-harmony span (M-S16 (a)) changes the graded duration and needs the comparator (`compare_analyses.py`, K2's) too. |
| F-7.11-5, F-7.17-7 | held (D2) for the augmented sixths and NC; N and Cad64 fixed in K1-3 / K1-1 | M-S25 (c) leaves an augmented sixth out of the root share: a denominator change. |
| H-7.11-24 | held (D2) | reading `special` serves only to leave the augmented sixths out of the root share (M-S25 (c)). |
| H-7.11-21, H-7.11-30, H-7.11-31 | held (D2) | publishing an unreadable key's label with its cause (M-S16 (d)) changes how an unreadable label is counted; 0 rows on the data today. |
| F-7.10-21, F-7.11-7, F-7.13-11 | held | pairing by content and a provenance class (M-S9 (c), (d)) need a provenance record per annotation and decide which pieces are graded (the graded set: D2 / the gate, #22). |
| F-7.S-5 | held | the When in Rome onsets part was fixed by b47dee4afd; the last span closed at the analysis's end is `compare_analyses._dcml_time_spans` (K2's file) and moves the scored duration. |
| H-7.11-33 | held | the second reader is `tools/compare_when_in_rome.py`, outside the run's files. |

No a8 figure moves in K1-1 or K1-2. K1-3 and K1-4 are expected to move a8 and to be held figure-moving.
