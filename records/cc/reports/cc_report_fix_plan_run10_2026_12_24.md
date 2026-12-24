# Report: run 10 of the fix plan - the four settings graded; the bounded span built (B1, B2 committed) and MuseScore's use of it proved and held (B3); D-011 and D-020 settled in the register; run 7's flags proved

> Claude Code (Opus), 2026-12-24 09:55 to 18:49. Instruction:
> `records/cc/instructions/cc_instruction_fix_plan_run10_2026_12_24.md` (blob
> `63bade21687483258c61849dbbbb103986759251`). Phase 5 of 5 (the fix plan), run 10.
>
> **Result.**
> - **Committed** (each proved on the state it landed on, pushed, `HEAD` = `origin/master`): the landing; **T-1, T-2,
>   T-3**, the register changes of Q2 (a) and Q4; **B1-1**, the analysis takes a stated span; **B2-1**, the growth
>   loop with its four settings. No analysis output, a8 figure, golden or fitted record moved. Nothing a user would
>   notice is committed.
> - **Held, for the user:** **B3**, MuseScore's nine analyzing actions on the bounded span; **G-1**, a grader fix that
>   moves a8; **B1-2**, a faster way to read a span's notes that changes some facts.
> - **The four settings** are graded on 11,786 selections (section 3), and timed on 35 (section 4.4). No value is
>   recommended.
> - **Run 7's diagnostic flags:** the ten that can be run are proved. Two differ from the old state, both as intended
>   (section 5).
> - **Reviews:** V2 found no first-kind point on any commit or held patch. V1 found five on the measurements' texts
>   and none in the measurements themselves; three are corrected and two are marked as disputed (section 7). Nothing
>   was reverted.
>
> Every figure is quoted from the file that produced it (#17f). The files are in `records/cc/reports/run10/`; names
> below without a folder are there. The larger raw outputs stay in the session's scratch folder. **Byte-identity**
> means equal after replacing CRLF with LF on both sides.

## 1. First checks and start lines

- **Start:** 2026-12-24T09:55:34+01:00; Python 3.14.3 (the project's `.venv`, as in run 9); `NUMBER_OF_PROCESSORS` 24,
  so K = 8. The start commit is `c13a8842687772fc00c35060a64bbe992efe6e5b`; the landing is
  `0256de7116bce8fec0524d6af1f75f999c5332ee` (17 files). This instruction's blob is
  `63bade21687483258c61849dbbbb103986759251`.
- **First checks 0 to 9: all passed.** The blobs, the untracked list, the register checks (442 rows), the size cap and
  the disabled upstream push are as the instruction states. The preset premise holds: 352 of 352 Baroque outputs equal
  their Jazz and Default namesakes once `"preset"` is removed (`G0_presets_check.txt`).
- **The start lines** (`G0_start_lines.md`; 143.7 s, 8 processes at once): composing 1189 passed; notation 77 run, 73
  passed, 4 skipped; pipeline snapshots 14 run, 13 passed, 1 skipped; `tools/tests` 513 OK; `test_dcml_parser` 4 OK;
  every `tools/test_batch_analyze_*.py` exit 0.
- **a8 at the start:** `OVERALL: PASS`, 3100 of 3100 runs per preset, `(+0 / -0)` (`G0_diff_start.txt`).
- **Act 2's baselines:** the Baroque joint pass equals the committed outputs; two runs of the legacy dump command are
  identical, 20 of 20. Times: `G0_act2_times.md`.

## 2. The commits, and what is held

### 2.1 Committed

| commit | subject | closes | proof |
|---|---|---|---|
| `0256de7116` | the landing (17 files) | | the first checks |
| `878709472f` | T-1: D-011 superseded, its determinism kept as D-681; D-030's stale note removed | Q4 | suite = the start lines; a8 byte-identical, 16 of 16 files; the register's checks answer as before |
| `7d29f62594` | T-2: D-020's "no cache of its own" part superseded, its other part kept as D-682 | Q2 (a) | the same |
| `231975dd0a` | B1-1: `produceNotationRecord` takes a stated span | part of OI-212 | rule 13's four proofs; 5 new tests |
| `f5da9dd346` | T-3: `ARCHITECTURE.md`'s D-011 paragraph reworded as built, and the quotes of D-011 and D-681 taken again | Q4 | suite = B1-1's lines; a8 byte-identical; the checks as before |
| `5cda119f32` | B2-1: the growth loop with its four settings, and `--span-study`'s product mode | part of OI-212, OI-437 | rule 13's four proofs; parity; 8 new tests |

**Rule 13's proofs, for both C++ commits:** the Baroque joint pass and the legacy pass equal act 2's baselines, 705 of
705 files each; the legacy dumps are identical, 20 of 20; every suite line equals the start's, but for the new tests
(`composing_tests` 1189, then 1194, then 1202). The new tests use the patches' own functions, so they cannot fail on
the code before (rule 6's exemption). **The Jazz and Default passes** at HEAD equal its Baroque pass once `"preset"`
is removed, 352 of 352, with the same file names (`G0_presets_check_head.txt`).

**G-2 needed no patch:** how the DCML key labels resolve to a tonic and mode is established
(`G_key_establishment.md`). 327 label pairs equal music21's reading with its flat setting; 14 differ from music21's
default, which run 8's finding already explains.

### 2.2 Held

- **B3** (`held/B3.patch`, `held/B3.md`): MuseScore's actions use the bounded span. Held by design; section 4.3.
- **G-1** (`held/G-1.patch`, `held/G-1.md`): the grader reads the labels `N`, `It` and `It/ii`. It moves a8:
  Roman-numeral agreement 72.546 % to 72.516 % of the scored ticks, the same in each preset; roots, keys and runs do
  not move.
- **B1-2** (`held/B1-2.patch`, `held/B1-2.md`): the notes of a span are read from its own bars. Its own rule holds it:
  30,293 of 96,688,711 compared values differ on ten DCML movements, and 25 of 792 growths differ on eight movements
  chosen because their facts differ most. No reading differs on the brief's sample.

**Not established:** two of S's statements, marked as disputed in section 3.5. Bounds are at each figure.

## 3. The four settings

Every figure is from `S_settings_tables.md` and `S_findings.md`, which scripts generated. Differences are paired, in
percentage points, with 95 % intervals by resampling pieces. The baseline is stop test A, step 1, E1, no limit: a
reference, not a proposal. **Nothing here recommends a value (rule 14).** A difference whose interval holds 0 is not a
finding (#24).

The populations: (i) Bach chorales, 316 pieces, 4,394 selections; (ii) the DCML corpora, 295 pieces, 7,162 selections;
(iii) the large scores, 23 pieces, 230 selections, with no human analysis. Only 100 of (iii)'s 230 can be compared
with a whole-score reading, because it is empty for the rest.

### 3.1 The stop test: B (three equal readings in a row) against A (two)

| population | selections with another answer | agreement with the whole-score reading | human root | human numeral | human local key | cost ratio |
|---|---|---|---|---|---|---|
| (i) | 128 of 4394 | +1.44 [+1.08, +1.83] | -0.02 [-0.12, +0.09] | +0.02 [-0.17, +0.23] | +0.17 [-0.07, +0.42] | 2.07 [2.04, 2.09] |
| (ii) | 506 of 7162 | +2.41 [+2.01, +2.90] | -0.07 [-0.19, +0.06] | +0.03 [-0.14, +0.20] | +0.24 [-0.00, +0.48] | 1.88 [1.81, 1.95] |
| (iii) | 19 of 230 | +0.82 [+0.00, +2.90] | none | none | none | 2.10 [1.96, 2.30] |

### 3.2 The step: 2 bars on each side against 1 (the selections run with both)

| population | selections with another answer | agreement with the whole-score reading | human root | human numeral | human local key | cost ratio |
|---|---|---|---|---|---|---|
| (i) | 30 of 879 | +2.01 [+1.20, +2.94] | +0.08 [-0.08, +0.25] | -0.11 [-0.67, +0.39] | +0.13 [-0.51, +0.81] | 1.65 [1.60, 1.69] |
| (ii) | 97 of 1431 | +1.94 [+1.38, +2.57] | -0.16 [-0.37, +0.03] | +0.11 [-0.12, +0.35] | +0.12 [-0.23, +0.49] | 1.36 [1.20, 1.48] |
| (iii) | 21 of 223 | +0.82 [+0.00, +2.90] | none | none | none | 1.61 [1.49, 1.76] |

In (i), step 2 gave the whole-score reading on all 879 selections. Seven of (iii)'s 230 pairs were cut by a time cap
and are left out (3.0 %; the bar was 10 %). In (ii) 6 of the 1,431 pairs were cut by a cap and are kept in; the
figures use the selections answered both ways.

### 3.3 The empty step: E2 and E3 against E1

| population | E2: another answer | E3: another answer | E3: agreement with the whole-score reading | E3: human root | E3: human numeral | E3: human local key | E3: cost ratio |
|---|---|---|---|---|---|---|---|
| (i) | 0 of 4394 | 0 of 4394 | +0.00 | +0.00 | +0.00 | +0.00 | 1.00 |
| (ii) | 0 of 7162 | 9 of 7162 | -0.02 [-0.04, +0.00] | +0.00 [-0.01, +0.02] | +0.01 [-0.01, +0.03] | -0.00 [-0.02, +0.00] | 1.00 [0.99, 1.00] |
| (iii) | 0 of 230 | 2 of 230 | -0.55 [-1.90, +0.00] | none | none | none | 0.99 [0.98, 1.00] |

E2 changed no answer in any population; a zero difference here means that the data hold no differing case. **The cost
ratios leave out the runs that a time cap ended**, which is where E3 saves. Over every selection E3's mean cost
without a limit is 3.87 s against E1's 4.98 s in (ii), and 14.20 s against 18.02 s in (iii), all lower bounds.

### 3.4 The limit

| population | cut off at 8 bars | at 16 bars | at 32 bars | largest growth of a settled selection |
|---|---|---|---|---|
| (i) | 0 of 4394 | 0 of 4394 | 0 of 4394 | 6 bars |
| (ii) | 45 of 7162, 0.63 [0.31, 1.00] % | 38 of 7162, 0.53 [0.26, 0.84] % | 20 of 7162, 0.28 [0.11, 0.48] % | 7 bars |
| (iii) | 4 of 230, 1.74 [0.43, 3.48] % | 4 of 230, 1.74 [0.43, 3.48] % | 4 of 230, 1.74 [0.43, 3.48] % | 5 bars |

**The limit hardly ever acts in (i) and (ii).** By share it acts most in (iii); by count it cuts more in (ii). No
limit changed an answer on the selections answered both ways. Of the 49 selections cut at 8 bars, every later step
that was run came back empty. For 32 of them that covers the growth to its end; a time cap ended the other 17 first
(V1's F2). The mean cost per selection, in seconds under load (a time cap makes some rows lower bounds):

| population | no limit | limit 32 | limit 16 | limit 8 |
|---|---|---|---|---|
| (i) | 2.47 [2.34, 2.61] | 2.47 | 2.47 | 2.47 |
| (ii) | at least 4.98 [3.68, 6.59] | at least 3.64 [3.29, 4.02] | 3.41 [3.20, 3.61] | 3.35 [3.16, 3.55] |
| (iii) | at least 18.02 [6.31, 33.00] | 4.31 [2.78, 6.18] | 2.94 [2.24, 3.94] | 2.80 [2.11, 3.80] |

These figures are for stop test A at step 1. They compare combinations; section 4 gives the waiting times.

### 3.5 Combinations, and the level against the human analyses

None of the 48 combinations differs from the baseline in root or numeral by more than its interval, in (i) or (ii),
nor in local key in (i). **Disputed (V1's F4): the local key in (ii) with stop test B at step 1**, 12 combinations.
With the prescribed random seed the interval just holds 0 (+0.24 [-0.0031, +0.4820]); with 39 of 40 other seeds it
lies just above 0. So neither a difference nor its absence is claimed there. The levels:

| population | reading | human root | human numeral | human local key |
|---|---|---|---|---|
| (i) | baseline | 87.20 [86.55, 87.83] | 72.98 [71.84, 74.07] | 82.35 [81.05, 83.56] |
| (i) | whole score | 87.18 [86.55, 87.80] | 73.00 [71.83, 74.06] | 82.53 [81.25, 83.74] |
| (ii) | baseline | 63.03 [61.60, 64.37] | 22.55 [21.25, 23.86] | 66.96 [64.72, 69.12] |
| (ii) | whole score, **disputed** | 63.11 [61.62, 64.53] | 22.67 [21.22, 24.06] | 67.02 [64.47, 69.35] |

**Disputed (V1's F3): in (ii) the two rows do not cover the same selections**, 7,132 for the baseline and 6,459 for
the whole score, so they cannot be compared. On the 6,459 graded both ways V1 computes 63.14 / 22.77 / 66.88 for the
baseline and 63.11 / 22.67 / 67.02 for the whole score (`V1_review.md`). The same holds for these rows in
`S_findings.md` and for `S_settings_tables.md`'s column "every selection".

### 3.6 Bounds on these figures

- The stop test compares each segment's bounds, tonic, mode and key-relative class inside the selection. A chord that
  changes without changing those shows only in the human root and numeral figures.
- (ii)'s numerals are graded with **G-1, a held patch** (section 2.2). It changes 22 of 42,362 readings, and the
  figure is still too low by at most 0.032 points. (i) is graded without it.
- (ii)'s local key: the check covers how DCML's key labels resolve to a tonic and mode, not how our keys are compared
  with them.
- **Establishment:** run 9's tables re-made with 802 figures equal; the evaluator against a second implementation with
  0 of 350,448 combination results unlike; (iii)'s re-run equal to run 9 on 230 of 230 selections at step 2 (on the
  steps both runs have, where a cap ended one). For the additivity check, 18 chorales carry it, not 19: `bwv7.7` has
  no human file.
- S's predictions that missed: B's difference in agreement is larger than predicted; E2 settled no selection; in (ii)
  limits 8 and 32 differ by 0.35 points in the share cut off (0.3 was predicted); in (iii) the share cut off at 8 bars
  and the share undeterminable are 1.74 % each (2 to 4 % and 2 to 3 % were predicted).

## 4. The build

### 4.1 B1-1: the analysis takes a stated span

`produceNotationRecord` now requires the caller to say what it asks for: the whole score, by name, or a range of
ticks. Every caller that existed asks for the whole score, so nothing changes for them. A range is analyzed as its own
piece, built as the span study built it; that code moved to one place. Requests for a range are counted apart.

### 4.2 B2-1: the growth loop

`produceBoundedNotationRecord` analyzes the selection alone, then with more music on each side, until the reading
inside the selection settles, the limit is reached, an empty step ends it (E3), or both ends of the score are reached.
It returns the selection only, says how the growth ended, and marks a cut-off result. The four settings are in the
analysis configuration, without a control in the program. **Their defaults (A, 1 bar, E1, 32 bars) are placeholders,
not a recommendation.** Nothing in MuseScore calls the loop yet.

**Parity with the study's growth mode:** 200 selections, 0 differences, over 792 combinations with 2,961 steps in one
comparison and 7,128 answers in the other; 2 selections were cut by the growth mode's time cap
(`B2_findings_parity.md`). No selection was a pickup bar, which `--span-study` refuses.

**Two facts about the committed build:**
- **Each step reads the whole score's notes again** and cuts the span from them. On large scores that is most of the
  waiting time; B1-2 is the held remedy (`held/B1-2.md`).
- **A growth that reaches both ends of the score with its stop test unmet is not marked as cut off.** That happened on
  6 of the 94 DCML selections of the parity check at limit 32 under E1.

### 4.3 B3: MuseScore's actions, held

`held/B3.md` says what changes for a user, the eight choices in it that are not ruled on, and every expectation that
moves. In short:
- The status bar, the menus and Tune as analyze the note's bar with the music it needs around it. The commands that
  act on a range analyze that range. Select all asks for the whole score by name.
- Tune selection and the chord track are greyed out when neither a range nor a single note is selected.
- **Its proofs:** its guard test fails on the code before (25 of 31 checks) and passes with it (31 of 31); the corpus
  passes and dumps equal the baselines; 7 of 122 notation tests and 8 of 11 snapshots fail because the behavior they
  pin has changed (`B3_held_suite.md`).
- **Not done:** the whole application was not built or tried by hand with it.

### 4.4 The waiting times (act 7)

One process at a time, three times each, on run 9's cost sample: 7 scores with 5 selections each. **Nothing else of
this run was running.** The user's other project on this computer may have been: the processor load before each of the
105 processes was 4 % at the median and 34 % at most. Empty step E1 and limit 32 throughout (the placeholders): **the
waiting time of the other empty steps and limits was not measured.** The times are of the committed build and include
every step of the growth, not only the last. In ms, each growth the median of three (`act7_lines.md` has all 140, with
ranges; `act7_summary.md`):

| score | A, 1 bar | A, 2 bars | B, 1 bar | B, 2 bars | whole score (range) |
|---|---|---|---|---|---|
| bwv164.6 | 918 / 1,294 / 1,922 | 1,810 / 2,530 / 3,115 | 2,263 / 2,959 / 3,637 | 4,155 / 5,154 / 5,992 | 2,953 (2,914 to 3,065) |
| bwv418 | 236 / 932 / 3,195 | 646 / 1,774 / 3,416 | 873 / 1,903 / 5,442 | 2,152 / 4,356 / 6,374 | 4,469 (4,442 to 4,590) |
| bwv438 | 1,381 / 2,418 / 3,317 | 2,115 / 4,119 / 6,279 | 3,469 / 4,093 / 6,479 | 5,933 / 7,579 / 10,364 | 3,794 (3,701 to 3,809) |
| mozart K332-3 | 423 / 1,047 / 1,317 | 654 / 1,698 / 3,673 | 958 / 1,920 / 4,593 | 1,923 / 3,491 / 6,692 | 43,541 (42,089 to 44,575) |
| corelli op01n10b | 697 / 1,492 / 3,966 | 1,683 / 2,298 / 5,669 | 2,249 / 3,463 / 6,581 | 4,933 / 5,551 / 10,983 | 5,853 (5,849 to 6,253) |
| corelli op01n10d | 91 / 190 / 590 | 392 / 637 / 1,564 | 230 / 870 / 2,524 | 951 / 1,542 / 3,402 | 3,201 (3,132 to 3,248) |
| bach_brandenburg4_mvt3 | 983 / 1,288 / 1,802 | 1,697 / 2,208 / 3,619 | 1,903 / 3,289 / 4,211 | 3,293 / 6,326 / 7,318 | 102,711 (101,998 to 104,781) |

Each cell gives the smallest, the middle and the largest of the five selections.

| setting | slower than analyzing the whole score (of 35) | middle of the 35 | largest |
|---|---|---|---|
| A, 1 bar | 0 | 1,129 | 3,966 |
| A, 2 bars | 5 | 2,031 | 6,279 |
| B, 1 bar | 9 | 2,794 | 6,581 |
| B, 2 bars | 15 | 5,132 | 10,983 |

The slower ones are all on the short scores. For 2 of the 5 with A and 2 bars, and 2 of the 9 with B and 1 bar, the
ranges of the two times overlap, so those are not established as slower. The whole-score column is the decode alone;
loading and assembly add 16 to 21 ms on the short scores and 135 and 192 ms on the two long ones. The program timed
was byte for byte HEAD's build, compared just before the start.

## 5. Run 7's diagnostic flags

R's ten flags were run on the 20 chorales with three builds (the start, its rebuild and the old state), and the two
flags that differ with two more. `R_compare_flags.py` compared them.

- **The method is established:** two runs of the start build are identical, and the start commit rebuilt in the second
  folder equals the start build, 200 of 200 files (`act5_cmp_control.md`).
- **Old state (`bb9bb1dae7`) against the start:** eight flags are identical on all 20 chorales: `--dump-fullspine`,
  `--decode-keymode`, `--decode-chords`, `--reachback-ab`, `--dump-region-keymargin`, `--dump-vl`, `--dump-fanout` and
  `--dump-joint-probe` (`act5_cmp_old.md`).
- **Two flags differ, both as intended and as predicted:** `--diagnose-measures` on 9 chorales now writes one block
  for each measure that bears a repeated number, and `--dump-key-candidates` on 6 chorales now writes an entry where
  it wrote none. Every block the old build wrote is still there, unchanged.
- **Confirmed by building** (2 of at most 8 builds): `28b050e76d` is the only cause. Its parent `bc2f85900b` equals
  the old state on both flags; `28b050e76d` equals the start and differs from its parent on exactly those 9 and 6
  files.
- **No unexpected difference, so no finding for the user here.**
- **Bound:** these 20 chorales have no hidden, percussion or chord-symbol staff, so the staff-exclusion changes of
  `bc2f85900b` and `2efc3a0315` are not tested by them. `R_commit_list.md` lists the flags no such run can prove.

## 6. Every whole-score run (rule 11)

`S6_whole_score_runs.tsv` lists each process with its wall time, made from the runs' own logs by `gen_s6.py`. "Mixed"
is a test program in which some tests analyze whole scores.

| run | processes | kind | longest, s | sum of wall times, s |
|---|---|---|---|---|
| act 2 | 2 | whole score | 449.1 | 782 |
| proof B1-1 | 2 | whole score | 833.1 | 1,202 |
| proof B2-1 | 2 | whole score | 348.3 | 657 |
| proof B3 | 2 | whole score | 545.9 | 901 |
| proof HEAD | 2 | whole score | 443.6 | 815 |
| suite start | 21 | mixed | 104.6 | 853 |
| suite B1-1 | 21 | mixed | 152.7 | 1,224 |
| suite B2-1 | 21 | mixed | 100.7 | 852 |
| suite B3 | 22 | mixed | 171.1 | 1,243 |
| suite HEAD | 22 | mixed | 153.3 | 1,335 |
| suite T-1 | 21 | mixed | 148.9 | 1,193 |
| suite T-2 | 21 | mixed | 143.8 | 1,173 |
| suite T-3 | 21 | mixed | 99.4 | 889 |
| act 2 dump 1 | 20 | whole score | 8.6 | 142 |
| act 2 dump 2 | 20 | whole score | 8.1 | 137 |
| proof dump B1-1 | 20 | whole score | 3.6 | 67 |
| proof dump B2-1 | 20 | whole score | 8.5 | 145 |
| proof dump B3 | 20 | whole score | 11.7 | 201 |
| R, first run | 200 | whole score | 6.7 | 657 |
| R, second run | 200 | whole score | 9.7 | 711 |
| act 5, 28b050e76d | 40 | whole score | 4.8 | 140 |
| act 5, bc2f85900b | 40 | whole score | 5.2 | 142 |
| act 5, control | 200 | whole score | 4.6 | 571 |
| act 5, old | 200 | whole score | 7.8 | 786 |
| S (iii) re-run | 23 | growth, with the whole-score reference | 3,095.7 | 23,665 |
| B2 parity | 165 | growth, with the whole-score reference | 1,703.1 | 9,647 |
| B2 parity | 196 | growth | 136.5 | 2,680 |
| B1-2 | 144 | whole score or growth | 101.3 | 2,110 |
| B3 | 40 | mixed | 713.0 | 3,226 |
| B3 | 32 | whole score | 15.6 | 267 |
| act 7 | 21 | growth, with the whole-score decode | 137.4 | 916 |
| R trial | 1 | whole score | 27.5 | 28 |
| B1 own tests | 11 | mixed | 139.0 | 218 |
| B1 own proof | 2 | whole score | 481.0 | 481 (1 not kept) |
| B1 own tests, again | 8 | mixed | 100.0 | 296 |
| B2 own tests | 8 | mixed | 120.9 | 250 |
| B1-2 own tests | 10 | mixed | 155.0 | 473 |
| act 4, beside the suite | 1 | mixed | 110.0 | 110 |
| act 4b, beside the suite | 2 | mixed | 102.0 | 102 (1 not kept) |
| B1-2, a growth that reached the whole score | 26 | growth | 136.3 | 2,050 |
| act 7, a growth that reached the whole score | 3 | growth | 42.1 | 123 |

**Beside the list:** before the run started, `composing_tests` without one test, 107 s. The reviewers: V1 ran none. V2
ran B3's 45 guard and cache tests (101 s) and a check of three scores (27 s).

## 7. The reviews

Two fresh reviewers: V1 on the measurements (`V1_review.md`), V2 on the commits and the held patches (`V2_review.md`).
**Nothing was reverted.**

**V2: no first-kind point.** It read every diff whole (but for one test score's body), compared the saved outputs
again, and found that every caller states its span and that B3 leaves no path that analyzes the whole score unasked.
Its other points:
- B3 changes one comment outside its files: now said in `held/B3.md`.
- The pickup bar was in none of the samples: now said in section 4.2 and `held/B3.md`.
- D-682 does not name the user as its ratifier. T-3's sentence describes the producer before B1-1 (section 9.6).
- B2-1's new Python test is in `tools/`, beside its siblings, not in `tools/tests/` as rule 1 words it.

**V1: five first-kind points.** It recomputed 36 paired differences from the raw outputs with its own code, and every
one equals S's. The five points are about lists and sentences:

| | point | what was done |
|---|---|---|
| F1 | the list of whole-score runs was incomplete | corrected: the missing runs are in section 6 |
| F2 | "nothing but empty analyses" after 8 bars holds for 32 of the 49 cut selections; a time cap ended the other 17 | corrected in section 3.4 |
| F3 | in (ii) the whole-score row and the baseline row cover different selections | **marked as disputed** in section 3.5, with V1's figures |
| F4 | in (ii) the local key with B at step 1 depends on the random seed | **marked as disputed** in section 3.5 |
| F5 | two wrong counts in the draft (builds; missed predictions) | corrected in sections 3.6 and 5 |

V1's eleven other points are taken into sections 3, 4.4 and `held/B1-2.md`. S's own files are kept as S wrote them, so
F3 and F4 stand uncorrected there.

## 8. Departures from this instruction

1. **The banner names another Opus version** than the one this session ran; subagents were started as `opus`, as
   written.
2. **The session was dispatched from the project chat**, not pasted into VS Code. The user approved pushing this run
   to `master` there (2026-12-24 08:39 UTC).
3. **`composing_tests` ran as 4 parts side by side** in the suite; the parts' totals are summed and the names checked.
4. **Some acts overlapped to save time.** Act 5's builds and B1's first build ran during act 2's passes, and act 5's
   runs beside other work. So every time in this report but act 7's was taken under load.
5. **T-3 was committed after B1-1.** Its sentence says that the producer decodes the whole score once per call, which
   was true before B1-1 and is no longer the whole truth (section 9).
6. **The subagents were told facts about the computer** beyond rule 6's list, and shared a file that set how many
   processes each may run. B2 used 8 processes against 7 allowed for about five minutes (12:01 to 12:06).
7. **G-1 was applied in the main folder for about 1.5 minutes** for its proof, then taken out.
8. **B1-2 changes two files outside B1's heading** (`tools/test_batch_analyze_span_product.py` and a test score), and
   **B3 one comment** in `jointboundedspan.h`. Both are held. B1-2's agent also checked more than its brief asked: all
   chorales, movements and large scores, and the stable-sort variant.
9. **B3 was built and proved on B1-2's held patch**, as acts 4 and 4b say.
10. **The snapshot test prints only its first difference.** To list every value (act 4b), a copy of the test in B3's
    throwaway folder, with one added line, saved the full outputs. No golden was written.
11. **`tools/audit/changed_paths.py` and scratch scripts replaced shell commands** that the repository's hook refuses
    (D-253); several commands were refused and redone.

**The self-check** (`docs/rules/self_check.md`). The session read each committed diff and each held patch whole,
before it landed or was held, and V2 read them again.
- The commits changed the decisions register and its generated views, `ARCHITECTURE.md` lines 126 to 130 (T-3, as
  ruled), the named files of B1 and B2 under `src/` and `tools/batch_analyze.cpp`, and their tests. Nothing else.
- No golden, snapshot, fitted record, corpus file, a8 figure, `STATUS.md`, `OPEN_ITEMS.md` or `open_items/` file
  changed. No pinned test value changed.
- `tools/audit/claude_md_finer_archive.json` and the untracked files were never staged.
- Lapses found: the errors in this report's first draft that V1 lists (section 7), and B2's use of one process too
  many (departure 6).

## 9. For the user

### 9.1 The four settings, in plain words

When you select some music, the analysis first reads the selection alone, then again with more bars on each side,
until its reading stops changing. Four settings steer that. They were compared on Bach chorales (4,394 selections),
the DCML pieces (7,162) and large scores (230, with no human analysis to compare with).

**Against the human analyses, no setting made a clear difference.** For the root and the Roman numeral all 48
combinations score the same within the uncertainty. The key is the one open case: on the DCML pieces B scores about
0.24 points higher than A when growing 1 bar at a time, right at the edge of the uncertainty. What clearly differs is
how close each comes to the whole-score reading, and the waiting time.

1. **When to stop: A after two equal readings in a row, B after three.**
   - B gives another answer on 128 of 4,394 chorale selections, 506 of 7,162 DCML selections and 19 of 230 on large
     scores.
   - B's answers agree with the whole-score reading more often: by 1.4 points on chorales and 2.4 on the DCML pieces.
   - B takes about twice as long: 2.8 s against 1.1 s for the middle selection, growing 1 bar at a time.
2. **How far to grow at each step: 1 or 2 bars on each side.**
   - 2 bars gives another answer on 30 of 879 chorale selections, 97 of 1,431 DCML selections and 21 of 223 on large
     scores.
   - It agrees with the whole-score reading more often, by 2.0 and 1.9 points.
   - It takes longer: 2.0 s against 1.1 s for the middle selection with A, and 5.1 s against 2.8 s with B.
3. **What to do when a wider reading comes back empty: E1 goes on, E2 compares past the gap, E3 stops there.**
   - E1 starts the count of equal readings again after the gap. E2 compares with the last reading before it. E3 takes
     that last reading and marks the result as cut off.
   - E2 changed no answer anywhere. E3 changed 9 of 7,162 DCML selections and 2 of 230 on large scores, and none on
     the chorales. No difference in agreement could be shown.
   - The waiting time was not measured apart.
4. **The limit: at most 8, 16 or 32 bars on each side.**
   - No chorale selection reached 8 bars. On the DCML pieces 45, 38 and 20 of 7,162 were cut off at 8, 16 and 32 bars;
     on large scores 4 of 230 at each.
   - No limit changed an answer that settled. Every settled reading needed at most 7 bars.
   - What the limit saves is time on the few selections that never settle: on the large scores the mean falls from at
     least 18 s without a limit to 4.3 s, 2.9 s and 2.8 s at 32, 16 and 8 bars. Those times are under load.

**Against analyzing the whole score:** with A and 1 bar, no timed selection was slower than the whole score. With A
and 2 bars 5 of 35 were, with B and 1 bar 9, with B and 2 bars 15, all on short scores and some of them only just. On
the two longest scores the growth took 0.4 to 7.3 s against 44 s and 103 s.

### 9.2 What B3 will change in MuseScore when it is committed

- Clicking a note analyzes its bar with the music it needs around it, not the whole score. On a long score the first
  click after an edit is much faster. Each other bar you click then costs its own short wait, where today it is free.
- Commands on a range analyze and write only in that range. Select all still analyzes the whole score.
- **Tune selection and the chord track are greyed out** unless a range or a single note is selected. Today they then
  act on the whole score.
- A single note now fills its whole bar in the chord track, not only its own length.
- A rest with nothing sounding at the edge of a bar offers no reading. Today it offers its neighbor's.
- Some readings change, because the analysis no longer sees the whole score: written symbols changed at 6 places in 3
  of the 11 test scores, under placeholder settings. Which reading is better was not measured there.

### 9.3 Decisions that wait for you

1. **The four settings** (9.1). B3's commit needs them.
2. **A clicked note asks for its bar.** B3 is built that way, and it is not yet ruled. `held/B3.md` lists seven
   smaller choices.
3. **B1-2, reading only the span's own bars.** On a large score it cut one growth from 9.8 s to 3.0 s. It also changes
   a few notes' facts, because notes in unison are sorted in no fixed order today. The options are:
   - take it with a fixed sorting order, which also touches whole-score analyses of 19 of 636 scores, with an effect
     on their readings that is not measured;
   - take it as it is;
   - leave it, and keep the slower reading that is committed now.
4. **G-1, the grader reading Neapolitan and augmented-sixth labels.** It needs your yes to a8's numeral agreement
   moving from 72.546 % to 72.516 %. The analysis itself does not change.
5. **A growth that reaches both ends of the score without settling:** should the result be marked as cut off? D-263
   names that case, and the committed build does not mark it. It happened on 6 of 94 DCML selections in one check.

### 9.4 Run 7's diagnostic flags

Eight of the ten write exactly what they wrote before run 7. The other two write more, as intended. Nothing here needs
you.

### 9.5 What moved that was not expected

- B1-2 was expected to change no fact outside three edge fields. It changed others, which showed that unison notes are
  sorted in no fixed order today.
- B agrees with the whole-score reading more often than predicted, and E2 settled no selection.
- B3's snapshots showed one unpredicted case: a silent rest at the edge of a bar now has no reading.

### 9.6 Open-items lines this run would change (proposed, not written)

- **OI-430** (D-011 against D-030): can close; T-1 to T-3 are in.
- **OI-212, OI-437** (the bounded span): B1 and B2 committed; B3 held, waiting for 9.3's first two decisions.
- **OI-432** (run 7's proofs): the ten runnable flags proved; `R_commit_list.md` names the flags no such run can
  prove.
- **OI-411** (the second re-baseline): G-1 held; it leaves at most 0.032 points uncounted on the DCML corpora.
- **New: unison notes of one part have no fixed order** in `buildAdapterFacts` (found by B1-2).
- **New: every growth step reads the whole score's notes.** With B1-2 the loop still does so once
  (`jointboundedspan.cpp:322`).
- **New: the end of the score reached without settling is not marked** (9.3, point 5).
- **New: `ARCHITECTURE.md` lags B1-1.** Lines 126-130 (T-3's ruled wording) say the producer decodes the whole score
  per call; line 130 gives the old signature of `produceNotationRecord`; lines 220-222 are stale in the same way.
- **New: `tools/notation_seams/gen_callpath_facts.py`** checks call text at fixed line numbers, and at least three of
  its four entries for `produceNotationRecord` were already stale before this run.
