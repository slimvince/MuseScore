# Report: run 4 of the fix plan — D committed; the When in Rome alignment repair (W) and bwv226.2's correction (T) measured under the rulings of 11:33, every judged check held; the re-baseline to ratify

> Claude Code (Opus, `claude-opus-5-5`), 2026-12-22, 12:00 to about 12:50. Instruction:
> `records/cc/instructions/cc_instruction_fix_plan_run4_2026_12_22.md` (blob `4c56f3f99dc1edf375c6893af2072e1a4f130785`).
> Phase 5 of 5 (the fix plan); group 1 of 5 (measurement: the alignment repair); run 4; paste 1 of 1.
> **D committed** (`9f4f6d5dac`): only the 12 transposed chorales move in the side reports; every a8 output file
> identical. **W measured, not committed:** R2 (P→W) and R3 (P→W with T) held every judged check; root agreement
> 77.03 → 86.09 % (W) and → 86.59 % (W with T). **T measured on top of W, not committed:** R4 held under its role, no
> label moved, only bwv226.2 changed. **One chorale under 85 %** with T applied: bwv364, already examined in run 3
> ("placement correct"), its labels unchanged since, so no examiner was started. Nothing re-baselined, no golden
> refreshed, no snapshot folder made, no open-items status, `STATUS.md` entry or decisions entry written. Every figure
> below is quoted from the file that produced it (#17f); every file is in `records/cc/reports/run4_wir/`.

## 1. First checks and the start state

| Check | Result |
|---|---|
| 0 | `date -Iseconds` 2026-12-22T12:00:29+01:00, exit 0; `python --version` Python 3.14.3, exit 0 |
| 1 | the banner records the fresh reader's check; the only `PENDING` in the file is check 1's own text (line 103); `## 4. The pieces' briefs` is line 291 |
| 2 | `HEAD` = `origin/master` = `def1008c09a33a2abce3ef904f043ef410d1a878`, subject `report: run 3 of the fix plan` — **the start commit** |
| 3 | `size_cap_check.py` exit 0 (`SIZE CAPS: PASS`); `upstream_push_disabled_check.py` exit 0 (`DISABLED: …`) |
| 4 | `git hash-object -w` on the instruction: `4c56f3f99dc1edf375c6893af2072e1a4f130785` |
| 5 | all 6 blobs of the table equal on disk, each by its own `git hash-object` call |
| 6 | `git ls-files -m`: exactly the table's 5 `modified` paths and `tools/audit/claude_md_finer_archive.json`; untracked under the named roots: the instruction, the table's 1 `new` path, the two run-1 strays. `register_lint.py` exit 0 (`407 row IDs`, PASS); `index_status_lint.py --check` exit 0; `open_items_split_check.py` exit 0, last line `OVERALL PASS …`, `register_check.json` `aa291c1b…` before and after; `gen_nongating_apparatus_rows.py --check` exit 0 |
| 7 | the suite green — the start lines below |
| 8 | 17,644 `.ours.json` and 352 scores hashed (`ours_hashes_start.json`, `scores_start.json`): **equal to run 3's** (key for key); a8 exit 0; `robust_stop_diff.py` exit 0, `OVERALL: PASS …`, runs +0/−0 on every preset (`diff_start.txt`); **every a8 file whose name is in `run3_wir/a8_P/` byte-identical to it (10 of 10)** — so T alone was not measured again and T's column is run 3's |

**The start lines** (each equal to the instruction's expectation):

- `tools/tests`: `Ran 184 tests`, `OK`
- `test_dcml_parser.py`: `Ran 4 tests`, `OK`
- the writers test (`test_batch_analyze_reference_writers.py`): 16 `PASS` lines, `batch_analyze reference writers: PASS`, exit 0

## 2. The commits

| Act / piece | Commit | Subject begins |
|---|---|---|
| start | `def1008c09a33a2abce3ef904f043ef410d1a878` | report: run 3 of the fix plan |
| act 1, the landing | `9f66c4c22833c9370972412e0bb280b6f5c78940` | record: run 3's seven rulings (2026-12-22 11:33), the register's notes on OI-390 and OI-405 … |
| act 4, D | `9f4f6d5daca73dcda252ed0dbb9d74b8dda7c517` | tools (run 4, D): the side reports read the 12 transposed chorales through the committed offsets |
| W | **not committed** (as the instruction says) | its patch: `run4_wir/W.patch` (sha256 `9d0da73c…54be`, blob `8e6cbcf5…`), against the landing |
| T | **not committed** (as the instruction says) | run 3's `run3_wir/T.patch` (sha256 `5c5d0362…f71e`), applied unchanged |
| this report | the next commit | report: run 4 of the fix plan |

The landing staged exactly the table's 6 paths and the instruction (`git diff --cached --stat`: 7 files, 604
insertions, 5 deletions); pushed; `HEAD` = `origin/master` after each of the landing and D. **W's parent (P) is D's
commit.**

## 3. The pieces

Each piece wrote its prediction before it changed anything (rule 6); each is quoted below and whole in `run4_wir/`.

### D — the side reports corrected through the shared reader: **committed** (`9f4f6d5dac`)

- **The patch (7 files, `git apply --numstat`):** `tools/cc_layer3_keymode_baseline.py` (+17 −14),
  `tools/cc_layer4_chord_baseline.py` (+12 −10), `tools/compare_bach_wir.py` (+1 −1, the allowed line,
  `parse_analysis(analysis_path, stem)`), `tools/compare_when_in_rome.py` (+13 −2), `tools/dcml_parser.py` (+10,
  `wir_transposed_pc`), new `tools/tests/test_wir_transposed_pc.py` (10 tests), new
  `tools/tests/test_compare_bach_wir_stem.py` (4 tests, **the call test**). Without the new call test the patch is
  run 3's `D_held.patch` file for file (D's own check; reviewer 1, A1, independently).
- **Its prediction, as written before** (`prediction_D.md`, excerpt): "**a8:** no output file changes … `tools/tests`
  start count (184) + 10 … + the new call test file's tests (planned 3) … **Only the 12 transposed chorales move** …
  **Magnitudes: exactly run 3's figures** … `compare_bach_wir.py`: root agree 9,596 → 9,965 of 18,356 … layer 3 … `all`
  split unambiguous full match 6,022 → 6,248 of 7,486 … decoder lines +606 (baroque), +594 (jazz) … layer 4 … 2,305 →
  2,373 of 3,056 … `compare_when_in_rome.py`'s own full run, alone: byte-identical".
- **Proof (the session, act 4, in the main tree):**
  - before runs at HEAD (the landing), then `git apply --3way --check` exit 0 and `git apply --3way` exit 0, no conflict, exactly
    the 7 files (`changed_paths.py`: those 7 besides rule 2's path and the strays);
  - D's tests `Ran 14 tests … OK`; `tools/tests` `Ran 198 tests … OK` (184 + 14); `test_dcml_parser.py` `Ran 4 tests … OK`;
  - after runs: **the per-chorale comparison is byte-identical to run 3's** (`D_per_stem_cmp_vs_run3.txt`: `BYTE-IDENTICAL
    sha256=37631439…`); only the 12 stems of the offsets file move; key counts unchanged (layer 3 652, layer 4 652,
    `compare_bach_wir` 352); **`compare_when_in_rome.py`'s own full run, alone, byte-identical** before and after
    (`D_session/cwr_diff.txt`: `BYTE-IDENTICAL sha256=ef29df5e…`), closing run 3's reviewer 1, B2;
  - the layer 3, layer 4 and `compare_bach_wir` diffs equal D's own worktree diffs but for the file paths in their
    headers and layer 3's `[wrote]` line (`D_session/*_diff_vs_D.txt`);
  - **a8 under D: all 16 output files byte-identical to `G0/a8_start`** (`cmp_dirs`: 16 compared, 0 problems);
  - after every before and after run: `changed_paths.py` unchanged, and the listing of `tools/corpus/` and
    `tools/reports/` (36,044 + 14,328 files, sizes and modification times) equal.
- **The call test is a real check:** with `compare_bach_wir.py:60` reverted, 2 of its 4 tests fail
  (`D_test_mutant_line_reverted.txt`; reproduced independently by reviewer 1, B1).
- **Against the prediction:** every figure held. `compare_bach_wir` root agreement 9,596 → 9,965 of 18,356; layer 3
  `all` split per-region full match 6,022 → 6,248 of 7,486; layer 4 test split 2,305 → 2,373 of 3,056. The decoder's
  "+606 / +594" is the `all` split's full match plus top-1 match combined, as run 3's reviewer counted it
  (`run3_wir/review_V1_D.md:130`): full 12,773 → 13,269 and top-1 4,010 → 4,120 (baroque), full 12,122 → 12,623 and
  top-1 3,971 → 4,064 (jazz) (`D_session/l3_diff.txt` lines 65–74, 159–169). **One miss:** 4 call tests, not the
  planned 3, so the suite is 198, not 197 (reviewer 1, D1).
- **D's notes (unchanged from run 3, outside its brief):** layer 3's `except Exception: continue` will skip a stem W's
  loader stops on silently once W lands; `parse_analysis`'s `stem` stays optional; for a transposed stem the printed
  disagreement lines show When in Rome's own key text beside the moved root.

### W — the When in Rome alignment repair, amended for the rulings of 11:33: **measured, not committed**

- **The patch (45 files):** run 3's `W.patch` (44 files) unchanged in 41 of them (reviewer 2: byte-identical file
  sections), plus:
  - `tools/wir_placement_exclusions.json`: ten stems; bwv245.40, bwv279 and bwv190.7 added, each with the brief's
    reason and `OI-405`, each entry with only `reason` and `open_item`; `"ruled"` gains 2026-12-22 11:33 (Q1 (a), Q2
    (d)); its 06:29 wording "the other five" now names the five (reviewer 2, point 1: read by no code);
  - `tools/tests/test_wir_placement_stops.py`: the pinned list is the ten (`test_the_committed_list_is_the_ruled_ten`),
    and each entry's two fields are pinned;
  - `tools/wir_placement_check.py`: the root test assigns no cause; below 85 % it lists every label whose root does not
    sound (stem, measure, beat, pass, label, root pitch class, tick); check 3's verdict is music21's comparison alone;
    the docstring and Markdown speak of no cause;
  - new `tools/tests/test_wir_placement_check_root_test.py` (3 tests; fail on run 3's script).
- **Its prediction, as written before** (`prediction_W.md`, excerpt): "root agreement % | 77.0341 | 86.0859 (±0.0001;
  identical to the trial) / hard-stop duration (class (b)) | 1,817,280 | 1,049,640 / scored duration | 8,300,640 |
  8,078,400 / unscored duration | 186,720 | 40,320 / variant (b) root-failing runs | 4,547 | 3,178 / variant (a)
  root-failing runs | 1,468 | 1,694" … "The dump: 316 stems placed, 6 unfolded …, 10 left out, stopped on none, 17,988
  labels per preset" … "Check 2: 1,955 moved labels in 243 chorales …; UNEXPLAINED 0." … "R3 (with T): bwv364 only" …
  "With T on top (R4): root agreement about +0.4 to +0.5 points, bwv226.2 alone moving."
- **Against the prediction:** every a8 figure, the dump, check 2's counts and the root test's lists held exactly. T on
  top of W measured +0.5051, 0.005 above the stated range (reviewer 2, point 7). The suite count: W planned "about
  212-214" on the old base; measured 227 = 198 (with D) + 29.
- **Proof (act 5, in the main tree):** the two script copies in `<scratchpad>/W/` equal the worktree's (sha256
  `c456d8f8…` dump, `87f72caf…` check); W's worktree diff against the landing equals `W.patch` by hash (`9d0da73c…`).
  Applied on P (D's commit) with `--3way`, exit 0, no conflict and no `U` (15 lines of whitespace warnings), exactly
  the 45 files. W's tests `Ran 29 tests … OK`; `tools/tests` `Ran 227 tests … OK` (198 + 29); `test_dcml_parser.py`
  `Ran 4 tests … OK`.
- **W's notes:** in its worktree `test_dcml_parser.py` errors (it needs ignored data under `tools/dcml/corelli/`); it
  passes in the main tree (4 tests). The hook (D-253) kept W from writing a diff of its edits against run 3's patch;
  reviewer 2 did the comparison from the two committed patches.

### T — bwv226.2 as the 13th transposed edition: **measured on top of W, not committed**

Applied unchanged on W (`--3way`, exit 0, no conflict, its 2 files: the offsets file and
`tools/tests/test_wir_transposition_bwv226_2.py`); T's test `Ran 3 tests … OK`; W's tests at WT `Ran 29 tests … OK`.

**T's coverage on the new placement** (ruled 11:33, Part B; at state W, before T; `T_coverage.py`, `T_coverage.json`):
`_piece_transposition(ours, load_wir_regions(…, "bwv226.2", score_root="tools/corpus"))`, every preset identical:
**modal offset 3, coverage 0.923, 77 → 78 aligned regions** (`is_transposed: true`; 112 When in Rome regions, 78 of
ours), beside T.patch's 0.792 on 77 recorded at the old placement. For the commit run, which writes these into the
offsets file.

## 4. Act 5 — the states, the checks and the table

1. **P** (D's commit): `wt-P` made at HEAD; the copies and W's worktree checked (above). `.ours.json` (17,644) and scores
   (352) equal to the start's; a8 exit 0, **all 16 files identical to the start's**; the diff (no flag) exit 0; the dump
   `326 stems, 18418 labels (baroque); the three presets give the same ticks: yes`, exit 0.
2. **W:** applied; tests as above. a8 exit 0; `robust_stop_diff.py --grader-change` exit 1, ending `OVERALL: FAIL
   (grader-change mode: judged = WiR coverage non-shrink + reference consistency …)` — **expected** (the coverage
   shrinks by ten: `WiR COVERAGE: reference=326 candidate=316 -> COVERAGE SHRUNK` on each preset; the ten are a8's
   `wir_left_out_stems`: bwv140.7, bwv190.7, bwv244.40, bwv245.40, bwv279, bwv324, bwv348, bwv374, bwv48.3, bwv62.6);
   it also prints `!! WiR SOURCE DRIFT` (the left-out stems drop out of the source fingerprint, foreseen by run 3's W).
   The dump `316 stems, 17988 labels (baroque); the three presets give the same ticks: yes`, 10 left out, 6 unfolded
   (bwv110.7, bwv112.5, bwv20.7, bwv227.1, bwv277, bwv366), exit 0. `.ours.json` hashes equal to P's. **R2 run**, exit 0.
3. **WT:** T applied on W; tests as above; a8 exit 0; the diff `--grader-change` exit 1, the same expected FAIL; the
   dump as W's (316 stems, 17,988 labels); hashes equal to P's. **R3 and R4 run**, each exit 0.
4. **The examination:** R3 lists one chorale under 85 %, **bwv364, 32 of 38**. Its 38 rows in `ticks_WT.json` equal
   run 2's `ticks_after.json` (first eight fields; one pass each) (`bwv364_WT_vs_run2.txt`: `True 38 38`), and its six
   labels whose root does not sound are the six run 3's examiner named. **So run 3's `E_bwv364.md` is quoted and no
   examiner started**: "**Verdict: placement correct.** All six labels whose root does not sound at their tick are
   placed on the beat When in Rome names. In each case a non-chord tone sits on the beat's onset: four suspensions or
   neighbor notes in an upper voice, and two accented passing tones in an eighth-note bass. The labeled root sounds on
   the second eighth of the same beat, inside the label's own span. The cause is the analysis (a reading a musician could
   hold), not the placement and not a transposition."
5. **Restored:** 22 modified paths `git checkout HEAD --`, 25 new paths `git rm --cached -q` and removed, the empty
   fixture folder removed; `git diff --cached --name-only` empty; `changed_paths.py` identical to after the landing.
   `tools/robust_stop/` untouched (its one file restored by checkout). The listing of `tools/corpus/` and
   `tools/reports/` was equal before act 4 and after act 5. 114 files copied into `run4_wir/` (112 by the copy script,
   then the two reviews). `wt-P` removed.

**Whether every check held:** **yes.** R2 and R3 (role placement): checks 1–4 and the replica held, every judged check
held; check 5 is the table. R4 (role same-placement): checks 1, 2 and 4 and the replica held, **no label moved**; check
3 reported. Every difference is explained in the check files; the one difference outside them, two hashes of the
leave-out list, is LF against CRLF of the same git object (`W_leave_out_list_line_endings.txt`: one blob
`a58ba72b…`, equal after normalizing line endings and as JSON).

### R2's checks (P → W, role placement), verbatim (`run4_wir/checks_R2/wir_placement_checks.md`)

> ## Summary
>
> - check 1 (our analysis did not change): **held**
> - check 2 (every moved label accounted for): **held**
> - check 3 (music21's whole-file placement and the root test): **held**
> - check 4 (every moved run explained): **held**
> - check replica (each side reproduces its own a8 summary, its dump equals its loader, and its loader stops on no stem): **held**
> - the replica per preset: baroque before yes / after yes, jazz before yes / after yes, default before yes / after yes
> - before: dump equals the loader: yes; the loader stops on: no stem; leave-out list: none
> - after: dump equals the loader: yes; the loader stops on: no stem; leave-out list: bwv140.7, bwv190.7, bwv244.40, bwv245.40, bwv279, bwv324, bwv348, bwv374, bwv48.3, bwv62.6
> - every judged check held: **yes**
>
> ## Check 1 — our analysis did not change
>
> 17644 `.ours.json` hashes compared; differing: 0.
>
> ## Check 2 — every moved label accounted for
>
> | cause | labels | chorales |
> |---|---|---|
> | split bar | 806 | 149 |
> | beat unit | 23 | 1 |
> | pickup | 227 | 213 |
> | other | 65 | 2 |
> | repeat unfolded | 287 | 6 |
> | left out (OI-405) | 547 | 10 |
> | UNEXPLAINED | 0 | 0 |
> | all | 1955 | 243 |
>
> Labels classed 'other', by chorale:
>
> - bwv261: 31 labels (shifts -1920×29, -960×2); the score writes a bar at or before this one with another length than its own meter, so the old anchors (the analysis's numbering, a count on the score's metrical grid) are off from there on: bar 11 written 2 quarters (14), the score's meter 4/4 gives 4, the file's 2/4
> - bwv4.8: 34 labels (shifts -1920×29, -1440×5); the score writes a bar at or before this one with another length than its own meter, so the old anchors (the analysis's numbering, a count on the score's metrical grid) are off from there on: bar 4 written 3 quarters (4), the score's meter 4/4 gives 4, the file's 4/4
>
> Against run 2's committed `ticks_after.json` (every chorale with a differing label): the six unfolded chorales
> (bwv110.7 45, bwv112.5 53, bwv20.7 45, bwv227.1 47, bwv277 62, bwv366 39 labels differing), each "repeat unfolded:
> re-placed (run 2 graded it on the old placement), its second-pass labels added"; the ten left-out chorales (bwv140.7
> 69, bwv190.7 59, bwv244.40 49, bwv245.40 88, bwv279 52, bwv324 22, bwv348 50, bwv374 82, bwv48.3 37, bwv62.6 39),
> each "left out (OI-405): its labels are gone". *(Table condensed to one line per class here; whole at file lines 65–84.)*
>
> ## Check 3 — music21's whole-file placement and the root test
>
> music21 9.9.1. … Outside the expected ones, or not explained: 0. *(Seven rows: the six unfolded chorales — music21
> does not unfold, the grader's tick is the file-numbered position plus the passages before the label, "equal to the
> prediction on every differing label: yes" — and bwv4.8, "bar 4 is written 3 quarters (4); the file's meter gives 4";
> file lines 90–100.)*
>
> **The root test** (run 2's `root_sounding` measure at the label's tick; threshold 85 %): after 17,287 of 17,988 labels sound, before 16,864 of 18,418. Chorales under 85 % after: 2. Each is listed with its share and every label whose root does not sound; no cause is assigned here, and each is examined before the re-baseline.
>
> | chorale | sounding / labels | share | share before |
> |---|---|---|---|
> | bwv226.2 | 1 / 112 | 0.9 % | 5.4 % |
> | bwv364 | 32 / 38 | 84.2 % | 81.6 % |
>
> *(The 117 labels whose root does not sound are listed at file lines 109–229: 111 of bwv226.2, 6 of bwv364.)*
>
> ## Check 4 — the root-failing runs and the mapping
>
> | preset | variant | runs before | runs after | added | removed | duration changed | mapping rows changed |
> |---|---|---|---|---|---|---|---|
> | baroque | a | 1,468 | 1,694 | 277 | 51 | 24 |  |
> | baroque | b | 4,547 | 3,178 | 429 | 1798 | 56 | 201 |
> | jazz | a | 1,468 | 1,694 | 277 | 51 | 24 |  |
> | jazz | b | 4,547 | 3,178 | 429 | 1798 | 56 | 201 |
> | default | a | 1,468 | 1,694 | 277 | 51 | 24 |  |
> | default | b | 4,547 | 3,178 | 429 | 1798 | 56 | 201 |
>
> - baroque: moved runs by the causes in their chorale: pickup, split bar: 1627, left out (OI-405): 398, pickup, repeat unfolded: 190, pickup: 141, split bar: 107, repeat unfolded: 77, other, pickup, split bar: 37, other, pickup: 30, beat unit: 28
>
> *(jazz and default identical; every other graded figure that moves is named at file line 246.)*

### R3's checks (P → W with T, role placement), verbatim where they differ from R2 (`run4_wir/checks_R3/wir_placement_checks.md`)

> - check 1 … **held**; check 2 … **held**; check 3 … **held**; check 4 … **held**; check replica … **held**; every judged check held: **yes** (file lines 7–15; the before and after leave-out lists as R2's)
>
> Check 1: 17644 `.ours.json` hashes compared; differing: 0. Check 2: the same table as R2's (UNEXPLAINED 0, all 1955
> in 243), and "Labels whose root changed at an unchanged place: bwv226.2: 112 (transposition (T))." The comparison with
> run 2: the same sixteen rows as R2's. Check 3: "Outside the expected ones, or not explained: 0."
>
> **The root test** (run 2's `root_sounding` measure at the label's tick; threshold 85 %): after 17,397 of 17,988 labels sound, before 16,864 of 18,418. Chorales under 85 % after: 1. …
>
> | bwv364 | 32 / 38 | 84.2 % | 81.6 % |
>
> | bwv364 | 1 | 4.0 | 1 | V6/III | 0 | 1440 |
> | bwv364 | 2 | 2.0 | 1 | iio6 | 4 | 2400 |
> | bwv364 | 4 | 2.0 | 1 | V6/5 | 2 | 6240 |
> | bwv364 | 6 | 4.0 | 1 | iv6 | 0 | 11040 |
> | bwv364 | 8 | 4.0 | 1 | viio7 | 1 | 14880 |
> | bwv364 | 10 | 2.0 | 1 | viio7 | 6 | 17760 |
>
> | preset | variant | runs before | runs after | added | removed | duration changed | mapping rows changed |
> |---|---|---|---|---|---|---|---|
> | baroque | a | 1,468 | 1,699 | 283 | 52 | 24 |  |
> | baroque | b | 4,547 | 3,103 | 427 | 1871 | 55 | 205 |
>
> - baroque: moved runs by the causes in their chorale: pickup, split bar: 1599, left out (OI-405): 398, pickup, repeat unfolded: 190, pickup: 141, split bar: 107, pickup, split bar, transposition (T): 105, repeat unfolded: 77, other, pickup, split bar: 37, other, pickup: 30, beat unit: 28
>
> Inputs (#16): music21 9.9.1; 326 score files, combined sha256 `8d50663fc27d1fa28007de7f659801f437ead6b5e543a181df79a00c3ead35db`; 326 When in Rome analysis.txt files, combined sha256 `0ee72d1ddacff0ccb11a675142e524b3dc12e1693f3df7c88e71e480a8a2b20f`; before: reads the scores no (the grader before run 2), offsets file … sha256 `f1bc3e3765fe266735d6808e32202ccbc54915dd500a21800feaccf751dce10d`, leave-out list `None` sha256 `None`; after: reads the scores yes, offsets file … sha256 `9056ea69637e5d4311f87393cb33ab37d98405f3ce7b29f64aa9c47ecda7801b`, leave-out list … sha256 `d7f750575ce98e1382b263e238ed4424964f64723bddc0e790699ada7c38f903`. Every file's own hash is in `wir_placement_checks.json` (`fingerprints`).
>
> Not done here (the protocol's check 5, for the commit run): the outgoing reference snapshot, the generated manifest and the user's ratification of the re-baseline.

### R4's checks (W → W with T, role same-placement), verbatim (`run4_wir/checks_R4/wir_placement_checks.md`)

> - check 1 (our analysis did not change): **held**
> - check 2 (every moved label accounted for): **held**
> - check 3 (music21's whole-file placement and the root test): **held** (reported, not judged in this role)
> - check 4 (every moved run explained): **held**
> - check replica (each side reproduces its own a8 summary, its dump equals its loader, and its loader stops on no stem): **held**
> - every judged check held: **yes**
>
> Check 1: 17644 `.ours.json` hashes compared; differing: 0. Check 2: every cause 0, UNEXPLAINED 0, all 0. "Labels whose root changed at an unchanged place: bwv226.2: 112 (transposition (T))."
>
> **The root test** …: after 17,397 of 17,988 labels sound, before 17,287 of 17,988. Chorales under 85 % after: 1.
>
> | preset | variant | runs before | runs after | added | removed | duration changed | mapping rows changed |
> |---|---|---|---|---|---|---|---|
> | baroque | a | 1,694 | 1,699 | 6 | 1 | 0 |  |
> | baroque | b | 3,178 | 3,103 | 12 | 87 | 0 | 4 |
>
> - baroque: moved runs by the causes in their chorale: transposition (T): 106 *(jazz, default identical)*

### The table (`run4_wir/table.md`, generated from the three check files and run 3's R1 by `make_table.py`; baroque — jazz and default identical; every row and preset in the file)

Intervals: percentile, 2,000 draws resampling the chorales, seed 20261222, paired over the union of the two sides'
chorales. The generator verified R2's before = R3's before, R4's before = R2's after, R4's after = R3's after on every
row and preset ("every check held").

| figure | P | W | change P→W | W and T | change P→WT | change W→WT (T on top of W) | T alone (run 3, R1) |
|---|---|---|---|---|---|---|---|
| root agreement % | 77.0341 [75.1710, 78.7471] | 86.0859 [84.8784, 87.0456] | +9.0518 [+7.5196, +10.7510] | 86.5909 [85.9661, 87.2114] | +9.5568 [+7.8722, +11.4547] | +0.5051 [+0.0000, +1.5721] | +0.4279 [+0.0000, +1.3006] |
| Roman-numeral agreement % | 64.1184 [62.2400, 65.8872] | 72.0870 [70.7672, 73.3781] | +7.9686 [+6.6091, +9.4973] | 72.5282 [71.4004, 73.6683] | +8.4098 [+6.9036, +10.1160] | +0.4412 [+0.0000, +1.3733] | +0.3686 [+0.0000, +1.1205] |
| key agreement, home % | 56.1427 [53.4134, 58.9001] | 56.0086 [53.2840, 58.6982] | -0.1340 [-0.9106, +0.4731] | 56.4364 [53.7419, 58.9713] | +0.2938 [-0.7164, +1.3962] | +0.4278 [+0.0000, +1.3317] | +0.4106 [+0.0000, +1.2479] |
| key agreement, local % | 78.4161 [76.7163, 80.0851] | 82.1227 [80.5423, 83.6500] | +3.7066 [+2.8603, +4.7157] | 82.5743 [81.2714, 83.8700] | +4.1582 [+3.0332, +5.4756] | +0.4516 [+0.0000, +1.4057] | +0.4308 [+0.0000, +1.3094] |
| hard-stop duration (class (b) root disagree) | 1,817,280 [1,649,040, 2,004,840] | 1,049,640 [951,840, 1,152,960] | -767,640 [-940,200, -622,440] | 1,009,320 [940,200, 1,078,800] | -807,960 [-992,040, -652,800] | -40,320 [-161,280, +0] | -34,800 [-104,400, +0] |
| class (a) root-disagree duration | 89,040 [76,560, 101,520] | 74,400 [63,360, 85,440] | -14,640 [-21,840, -8,160] | 73,920 [63,120, 84,720] | -15,120 [-22,320, -8,640] | -480 [-1,920, +0] | -720 [-2,160, +0] |
| scored duration | 8,300,640 [7,972,320, 8,646,720] | 8,078,400 [7,719,840, 8,432,160] | -222,240 [-466,080, -18,240] | 8,078,400 [7,719,840, 8,432,160] | -222,240 [-466,080, -18,240] | +0 [+0, +0] | +0 [+0, +0] |
| unscored duration | 186,720 [140,160, 267,360] | 40,320 [28,800, 53,760] | -146,400 [-224,160, -104,160] | 40,320 [28,800, 53,760] | -146,400 [-224,160, -104,160] | +0 [+0, +0] | +0 [+0, +0] |
| variant (b) root-failing runs | 4,547 [4,178, 4,939] | 3,178 [2,913, 3,446] | -1,369 [-1,706, -1,087] | 3,103 [2,887, 3,330] | -1,444 [-1,797, -1,136] | -75 [-300, +0] | -65 [-195, +0] |
| variant (a) root-failing runs | 1,468 [1,337, 1,610] | 1,694 [1,554, 1,843] | +226 [+161, +286] | 1,699 [1,558, 1,848] | +231 [+166, +291] | +5 [+0, +15] | +4 [+0, +12] |

(Rows quoted; the cell counts, buckets and other a8 figures are in the file.) **The left-out chorales' durations**
(R3, file lines 288–302; ticks, the `.ours.json` length / the scored duration the before side graded; every preset
identical): bwv140.7 32,640 / 31,200; bwv190.7 61,440 / 60,960; bwv244.40 30,720 / 30,720; bwv245.40 53,760 / 53,280;
bwv279 30,720 / 30,240; bwv324 20,160 / 20,160; bwv348 30,720 / 30,240; bwv374 36,960 / 36,000; bwv48.3 19,680 /
18,720; bwv62.6 15,360 / 14,880; **all 332,160 / 326,400**.

**How to read T's interval** (reviewer 2, point 9; as in run 3): a change confined to one chorale has a lower bound of
exactly 0 by construction. T's gain is one chorale's correction, attested by checks 2 and 4, not a sampled improvement.

## 5. Act 6 — the reviewers

Two fresh reviewers (`model: opus`), one message, each given only what it reviews, the brief, rule 3 and the question.
Reviews: `run4_wir/review_V1_D.md`, `run4_wir/review_V2_W.md`. No commit was changed because of them.

**Reviewer 1 — D's commit** (verdict: does what its brief says and only that; nothing changes what is decided beyond
the intended correction).
- A1: without the call test the commit is run 3's held patch line for line. A2 (`compare_bach_wir.py:60`): passes the
  stem line 42 derives; the only outside caller of `parse_analysis`; 9,596 → 9,965 of 18,356. *Changes the decision, as
  intended.* A3: the call test goes through `compare_file` and asserts 1 annotation, 1 matched, 0 no-match. A4: seven
  files, nothing outside the brief. *No.*
- B1: the call test is real (line 60 reverted: 2 of 14 fail; at the parent with the test copied in: 2 of 4 fail). B2:
  the test pins `bwv115.6`'s offset +4 (`test_the_fixture_offset`), so a change to that entry fails with its cause
  named. **B3 (carried from run 3): no test reaches
  `cc_layer3_keymode_baseline.py:534`, `:540` or `cc_layer4_chord_baseline.py:239`; line 534 reverting to the raw parse
  would pass silently.** *No (outside D's brief).*
- C1: `compare_when_in_rome`'s own run hashed by the reviewer, same sha256 (3,812 bytes), 334 files, 1 parse failure
  in both; closes run 3's B2. C2: only the 12 stems move. C3: run 3's display and docstring points remain
  (`dcml_parser.py:718`, `compare_bach_wir.py:186-191`, `compare_when_in_rome.py:87`). *No.*
- D1: the prediction planned 3 call tests; there are 4 (suite 198, not 197). *No.*

**Reviewer 2 — W's patch and the evidence** (verdict: does what its brief says; nothing changes what is decided).
- 1 (`W.patch` 10004–10010): the ten stems, the three reasons word for word, two fields each; "the other five" spelled
  out (read by no code). 2 (7977–7983): the list test is real (fails on run 3's seven). 3 (9100–9125, 9479): the cause
  is dropped; the share is counted as before; check 3 is judged on music21's placement alone; no leftover use of the
  old fields. *No.*
- **4 (7847–7930): the new test file is real** (fails on run 3's code and on a mutant restoring the cause), with two
  gaps: its third test checks only the function's arguments; **no test covers `h3 = not outside` (file line 1173) —
  restoring a stop on the root test would pass every test**; only R2's live run (bwv226.2 at 0.9 %, check 3 held) shows
  the line working. *No.*
- 5: the diagnostics that served only the cause (best transposition, music21 share, uniform shift, an-eighth-later
  share) are gone too — not named by the brief; recomputable from the kept dump and scores (#12). 6 (file line 1259):
  the summary still reads "check 3 (music21's whole-file placement and the root test): held" though the root test now
  only lists. *No.*
- 7: the evidence — R2 and R3 held every judged check; R4 held with 0 labels moved; bwv364's rows equal run 2's at 32
  of 38, so no examiner was due; `diff_W` and `diff_WT` fail only on "coverage shrank by 10"; the figures match the
  prediction; T's +0.5051 is 0.005 above the predicted range. *No.*
- **8 (`checks_R4` line 278): two hashes for the same leave-out list (LF in the worktree, CRLF in the main tree; one
  git object). The commit run's manifest should hash the git object or line-ending-normalized bytes.** *No.*
- 9: T's interval (above). *No.*

## 6. Slips corrected

1. **The restore of W and T took two passes.** The paths read from `changed_paths.py` kept a trailing carriage return,
   so the first `git checkout HEAD --` and `git rm --cached` calls matched no path, while the Python removal (which
   strips it) removed the 25 new files from disk. Nothing was lost (the index and the patches held them). Redone with the
   carriage return stripped: 22 checked out, 25 unstaged; `git diff --cached --name-only` empty; `changed_paths.py`
   identical to after the landing.
2. Shell calls refused by the repository's hook (D-253) and redone: `tail`/`cat` on scratchpad files (read with the
   Read and Grep tools); a `git -C <wt-W> diff --binary $L` whose hash was in a shell variable (redone with the hash
   written out); a `python -c` listing given `.` as a path (done with the Glob tool).

## 7. Departures

1. **No examiner started** (act 5 step 6's own rule): the only chorale under 85 % in R3 is bwv364, its rows equal run
   2's and its share is 32 of 38, so run 3's finding is quoted.
2. **Extra files in `run4_wir/`** beyond step 7's list, kept so the ratification rests on committed evidence: the two
   reviews; W's two script copies (`W_copies/`); the numstat and apply logs; the leave-out list's line-ending check;
   D's call-test mutant run; the test outputs; the table generator `make_table.py`; bwv364's comparison with run 2.
3. The suite's C++ runs were not part of this run (no C++ change; the start lines are the Python ones).

## 8. For the user

**What moved, and by how much** (every preset identical; each change with its 95 % interval):

| | before (P) | with W | with W and T | T alone (run 3) |
|---|---|---|---|---|
| root agreement | 77.03 % | 86.09 % (+9.05 [+7.52, +10.75]) | 86.59 % (+9.56 [+7.87, +11.45]) | +0.43 [+0.00, +1.30] |
| Roman-numeral agreement | 64.12 % | 72.09 % | 72.53 % | +0.37 |
| key agreement, home | 56.14 % | 56.01 % (−0.13 [−0.91, +0.47]) | 56.44 % | +0.41 |
| key agreement, local | 78.42 % | 82.12 % | 82.57 % | +0.43 |
| hard-stop duration (class (b)) | 1,817,280 | 1,049,640 | 1,009,320 | −34,800 |
| scored duration | 8,300,640 | 8,078,400 | 8,078,400 | +0 |
| unscored duration | 186,720 | 40,320 | 40,320 | +0 |

T on top of W adds +0.51 points of root agreement, all in bwv226.2 — about what it added alone on the old placement.
Its coverage on the new placement is 0.923 (offset 3, 78 regions), against the 0.792 recorded at the old placement.

**What the ten left-out chorales cost in graded time** (scored before, every preset): bwv140.7 31,200; bwv190.7
60,960; bwv244.40 30,720; bwv245.40 53,280; bwv279 30,240; bwv324 20,160; bwv348 30,240; bwv374 36,000; bwv48.3 18,720;
bwv62.6 14,880 ticks — **326,400 in all**, out of 8,300,640 scored before. Over the whole corpus the scored duration
falls by 222,240 and the unscored duration by 146,400 (186,720 → 40,320); how the rest of the repair splits between
them is not decomposed in this report (the per-chorale figures are in the check files' JSON).

**Every chorale under 85 % and what its examiner found.** With W alone: bwv226.2 (1 of 112 — the transposition T
corrects) and bwv364 (32 of 38). With W and T: **bwv364 only**. Its labels are exactly where run 2 put them, and run 3's
examiner found its placement correct: each of its six failing labels has a non-chord tone on the beat (suspensions,
a neighbor note, accented passing tones in the bass), with the labeled chord arriving an eighth later.

**The re-baseline to ratify (#14).** Every check of the protocol held on P → W and on P → W with T, and T on top of W
moved only bwv226.2. **The graded set shrinks by the ten left-out chorales** (326 → 316): `robust_stop_diff.py
--grader-change` reports this as `COVERAGE SHRUNK … FAIL` and only your ratification accepts it. To ratify: the new
baseline from the "with W and T" column (root 86.59 %, hard stop 1,009,320, scored 8,078,400 per preset), or from
"with W" if T is not wanted. The next run commits W and T as separate commits, snapshots the outgoing reference,
generates the manifest and re-baselines.

**Notes for the commit run:**
- **Texts that still say 12 transposed:** `tools/dcml_parser.py:674` (comment), `:693` ("the 314 untouched pieces",
  313 after T), `:754` (`load_wir_regions` docstring); `tools/robust_stop/README.md:13, 42, 58`; the offsets file's
  `artifact` (line 3) and `independent_reverification` (line 9, T adds a sentence rather than changing "All 12"); and
  D's new `tools/tests/test_wir_transposed_pc.py:6`.
- **Stale hashes T makes:** `tools/robust_stop/manifest.json:15` (`offsets_file_sha256` `f1bc3e…`, after T `9056ea…`)
  and `tools/joint_estimator/wir_alignment_probe.json:10` (`transposition_offsets_sha256`). And T's
  `verification_by_preset` should carry the new placement's 0.923 on 78 regions (`run4_wir/T_coverage.json`).
- **Line endings:** the manifest should hash the leave-out list (and the offsets file) as the git object or
  line-ending-normalized bytes (reviewer 2, point 8).
- `gen_fold_assignment` counts a left-out chorale as a parse failure (run 3's reviewer 2, B6).
- **`cc_layer3_keymode_baseline.py` will cover fewer chorales once W lands:** since D, its first source reads through
  `load_wir_regions`, so it takes W's leave-out list and the unfolded second passes; its `except Exception: continue`
  would skip a chorale the loader stops on silently. No test reaches its call at line 534 (reviewer 1, B3).
- W's check script: no test covers `h3 = not outside` (a restored stop on the root test would pass every test), and
  the summary line still names "the root test" in check 3's verdict (reviewer 2, points 4 and 6).

**Open-items rows whose status this run would change** (proposed, not written):
- **OI-390** (the alignment repair): measured under the rulings of 11:33, every check held; awaits your ratification of
  the re-baseline and the commit run.
- **OI-405** (the left-out chorales): the list is ten in W's patch (not committed); unchanged until the commit run.
- **The row that holds the 06:29 Q3 correction of the three music21 readers:** D is committed (`9f4f6d5dac`), so it
  can close. This run found no row naming those readers in `OPEN_ITEMS.md` or `open_items/`; Cowork to name it.
- **A note on OI-390, or a new row:** the two test gaps in W's check script and the summary wording (reviewer 2, points
  4 and 6), and the untested layer 3 and layer 4 calls (reviewer 1, B3).
