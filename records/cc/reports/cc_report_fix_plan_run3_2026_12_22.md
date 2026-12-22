# Report: run 3 of the fix plan — the When in Rome alignment repair completed under the seven rulings (stopped: three chorales fail the note-for-note check), bwv226.2's transposition measured, the diagnostic readers held

> Claude Code (Opus, `claude-opus-5-5`), 2026-12-22, 07:10 to about 08:10. Instruction:
> `records/cc/instructions/cc_instruction_fix_plan_run3_2026_12_22.md` (blob `387cb27e7a1f579db3fe7922b308d2fb08fbe38b`).
> Phase 5 of 5 (the fix plan); group 1 of 5 (measurement: the alignment repair); run 3; paste 1 of 1.
> **Four pieces: none committed.** **W stopped** (rule 5, "no third choice"): its unfolding refuses three of the nine
> chorales (bwv190.7, bwv245.40, bwv279), so a8 stops and the states W and WT could not be measured. **T measured**
> alone at W's parent: every judged check held, the ordinary hard stop passes. **D held:** its patch must also change
> `tools/compare_bach_wir.py` (one line), a file its brief does not name. **E** found bwv364's placement correct.
> Nothing was re-baselined, no golden refreshed, no snapshot folder made, no open-items status, `STATUS.md` entry or
> decisions entry written. Every figure below is quoted from the file that produced it (#17f); every file is in
> `records/cc/reports/run3_wir/`.

## 1. First checks and the start state

| Check | Result |
|---|---|
| 0 | `date -Iseconds` 2026-12-22T07:10:15+01:00, exit 0; `python --version` Python 3.14.3, exit 0 |
| 1 | the banner records the fresh reader's check (the only `PENDING` in the file is check 1's own text, line 111); `## 4. The pieces' briefs` is line 283 |
| 2 | `HEAD` = `origin/master` = `270da0620fec51c1a11fbc1d2977bddc10fa90ca`, subject `report: run 2 of the fix plan` — **the start commit** |
| 3 | `size_cap_check.py` exit 0 (`SIZE CAPS: PASS`); `upstream_push_disabled_check.py` exit 0 |
| 4 | `git hash-object -w` on the instruction: `387cb27e7a1f579db3fe7922b308d2fb08fbe38b` |
| 5 | all 14 blobs of the table equal on disk, each by its own `git hash-object` call |
| 6 | `git ls-files -m`: exactly the table's 10 `modified` paths and `tools/audit/claude_md_finer_archive.json`; untracked under the named roots: the instruction, the table's 4 `new` paths, the two run-1 strays. `register_lint.py` exit 0 (`407 row IDs`, PASS); `index_status_lint.py --check` exit 0; `open_items_split_check.py` exit 0, last line `OVERALL PASS …`, `register_check.json` still `aa291c1b…`; `gen_nongating_apparatus_rows.py --check` exit 0 |
| 7 | the suite green — the start lines below |
| 8 | 17,644 `tools/corpus/*/*.ours.json` and 352 `tools/corpus/*.xml` hashed (`ours_hashes_start.json`, `scores_start.json`); a8 exit 0; `robust_stop_diff.py` exit 0, last line `OVERALL: PASS (hard stop = class-(b) duration non-increase + WiR coverage non-shrink, all presets)`, runs +0/−0 on every preset (`diff_start.txt`) — as run 2's start |

**The start lines** (the instruction's expectations met on every one):

- `tools/tests`: `Ran 184 tests`, `OK`
- `test_dcml_parser.py`: `Ran 4 tests`, `OK` (as run 2's report)
- R3's test (`test_batch_analyze_reference_writers.py`): 16 `PASS` lines, exit 0

## 2. The commits

| Act / piece | Commit | Subject begins |
|---|---|---|
| start | `270da0620fec51c1a11fbc1d2977bddc10fa90ca` | report: run 2 of the fix plan |
| act 1, the landing | `58412e001fbe48e76b6015fe0d10fe118cf674e9` | record: run 2's seven rulings (2026-12-22 06:29), the register's rows OI-405 to OI-407 … |
| D | **not committed (held)** | its patch: `run3_wir/D_held.patch` (sha256 `8a6629e6…2eee`) |
| W | not committed (stopped) | its patch: `run3_wir/W.patch` (sha256 `2c652c5f…5025`), against `58412e001f` |
| T | not committed (as the instruction says) | its patch: `run3_wir/T.patch` (sha256 `5c5d0362…f71e`), against `58412e001f` |
| this report | the next commit | report: run 3 of the fix plan |

The landing staged exactly the table's 14 paths and the instruction (`git diff --cached --stat`: 15 files, 838
insertions, 22 deletions); pushed; `HEAD` = `origin/master` after. **W's parent (P) is the landing** (D held).

## 3. The pieces

Each piece wrote its prediction before it changed anything (rule 6); each is quoted below and whole in `run3_wir/`.

### D — the diagnostic readers corrected through the shared reader: **held**

- **Why held** (rule 1, act 4 step 1): `git apply --numstat` on the patch names `tools/compare_bach_wir.py` (+1 −1), which
  the brief does not name. D reported it itself as a STOP: `compare_when_in_rome.py`'s own run never reads a Bach
  chorale (its index takes only When in Rome folders holding a `score.mxl`; the chorale folders hold `remote.json`),
  and the only caller that reads the chorales through `parse_analysis` is `compare_bach_wir.py`, which alone holds the
  stem. Without that line the correction in `compare_when_in_rome.py` would be an unused parameter. The session may
  not edit a piece's patch, so D was held; **nothing of D was applied** (`--check` and `--numstat` only; `changed_paths.py`
  identical before and after). Act 4's before and after runs were therefore not run by the session.
- **The patch (6 files):** `tools/dcml_parser.py` (+10: `wir_transposed_pc(stem, pc)` = `(pc +
  wir_transposition_offset(stem)) % 12`, placed directly after `wir_transposition_offset`);
  `tools/cc_layer3_keymode_baseline.py` (the call at :531 through `load_wir_regions`; the music21 key tonic through the
  helper); `tools/cc_layer4_chord_baseline.py` (root and chord tones through the helper);
  `tools/compare_when_in_rome.py` (`parse_analysis(analysis_path, stem=None)`); `tools/compare_bach_wir.py` (passes the
  stem); new `tools/tests/test_wir_transposed_pc.py` (10 tests; 9 fail at the landing). It applies cleanly to the
  landing (`git apply --3way --check`, exit 0). **Why a pitch-class helper** (D): all three music21 readers take only
  pitch classes from the parse (key tonic and mode, root, chord tones), a transposition keeps every mode, and
  `dcml_parser` stays free of music21.
- **Its prediction, as written before** (`prediction_D.md`, excerpt): "**a8:** no output file changes … **Only the 12
  transposed stems move**, in every script below … `unamb_full + amb_top1` rises by about 150 regions (range 50 to
  400) … a rise of roughly 150 to 300 matches on the `all` split per preset … `Root agree` up by … about 200 to 400
  annotations … `compare_when_in_rome.py` own run: byte-identical output".
- **Its evidence** (D's own worktree runs against the main tree's data; not repeated by the session; per-stem comparison
  in `run3_wir/D_per_stem_cmp.txt`): only the 12 transposed stems move in every script. Layer 3, all split, unambiguous
  full match 6022 → 6248 of 7486; layer 4 test split, per-region baseline root 2305 → 2373 of 3056; `compare_bach_wir`
  root agree 9596 → 9965 of 18356. **Against the prediction:** the direction and every unchanged count held; the size
  missed high on two scripts (layer 3 +405 against 50–400 on the combined count, its decoder lines +606 / +594; layer 4
  +433 per preset over all stems against 150–300), the 12 stems having scored about zero before (reviewer 1, D1).
- **D's notes:** in its worktrees `test_metric_scripts…test_main_validates_manifest_then_runs` errors because the
  worktree checkout gives a fixture CRLF line endings (passes in the main tree; T and W saw the same);
  `compare_when_in_rome.py`'s parallel before/after runs gave one transient Lieder parse failure ("Error -5 while
  decompressing data"), identical when re-run alone; layer 3's `except Exception: continue` would skip a stem W's
  loader stops on silently; `_transpose_region` carries the same `(pc + offset) % 12` sum (#6, for the commit run).

### T — bwv226.2 becomes the 13th transposed edition: **measured, not committed**

- **The patch (2 files):** `tools/robust_stop/corpus_transposition_offsets.json` (`bwv226.2` with offset 3,
  `verification_by_preset` for the three presets: modal offset 3, coverage 0.792, 77 aligned regions; a
  `notated_signature_evidence` line; `artifact` 12 → 13; a sentence on the 13th in `independent_reverification`; a new
  field `amendment_2026_12_22` naming the 06:29 ruling); new `tools/tests/test_wir_transposition_bwv226_2.py` (3 tests).
- **Its prediction, as written before** (`prediction_T.md`, excerpt): "modal offset **3** … Coverage fraction **≥
  0.90** on every preset … root agreement on the chorale figures rises by about 0.3–0.6 points per preset … No other
  stem's cells move. The ordinary hard stop passes; the class-(b) root-fail duration falls."
- **Against the prediction:** offset 3 and the effect held (+0.4279 points; only bwv226.2 moves; the hard stop passes).
  **Coverage missed** (0.792 against ≥ 0.90): 61 of 77 regions at offset 3, the rest scattered (offset 8 on 6, 0, 4
  and 10 on 2 each). T's reading: placement misalignment under the parent's old placement, not a second offset; the
  rulings surface gives 79 % today and 92 % after the repair. Not established (reviewer 2, C2); the recorded coverage
  is for the old placement and the commit run should recompute it.
- **Proof (the session, act 5 step 2, in the main tree at P):** applied with `--3way`, no conflict, exactly its 2
  files; its test `Ran 3 tests … OK`; `tools/tests` `Ran 187 tests … OK` (184 + 3); `.ours.json` hashes equal to P's;
  a8 exit 0; `robust_stop_diff.py` (no flag) exit 0, `OVERALL: PASS`, per preset: runs 4547 → 4482 (+21 / −86),
  coverage 326 → 326, class (b) 1,817,280 → 1,782,480 (−34,800) PASS, class (a) 89,040 → 88,320, key home 56.1427 →
  56.5532 %, local 78.4161 → 78.8469 % (`diff_T.txt`); the dump `326 stems, 18418 labels (baroque); the three presets
  give the same ticks: yes`; **R1 held under its role** (§4). Then restored (rule 5): `git checkout HEAD --` the
  offsets file; the test `git rm --cached` and removed; `git diff --cached --name-only` empty; `changed_paths.py`
  identical to after the landing.
- **T's notes, for the commit run:** texts that still say 12 — `tools/robust_stop/README.md:42`,
  `tools/dcml_parser.py:674` (comment), `:744` (`load_wir_regions` docstring), and `:693` ("the 314 untouched pieces",
  313 after T). Hashes T makes stale, which nothing checks: `tools/robust_stop/manifest.json`
  (`generated_by.offsets_file_sha256`, for the re-baseline) and `tools/joint_estimator/wir_alignment_probe.json:10`
  (`transposition_offsets_sha256`).

### W — the When in Rome alignment repair, completed: **STOP (for the user)**

- **The stop** (rule 5, "no third choice", and brief item 2's "not on one of these, is a STOP"): the unfolding fires,
  with (a), (b) and (c) holding, on six of the nine — bwv110.7, bwv112.5, bwv20.7, bwv227.1, bwv277, bwv366. On
  **bwv190.7, bwv245.40 and bwv279** (a) and (b) hold and **(c) — the written-out second pass identical to the first,
  note for note — does not**. They are neither placed nor on the ruled leave-out list, so the loader raises its stop
  and a8 ends. Confirmed by the session in the main tree (act 5 step 3), verbatim:
  - a8 (`a8_W_stop.log`), exit 3: `[baroque] !! STOP: When in Rome stem bwv190.7 (WirPlacementStop): the file's last
    measure (18) is not the score's last bar (32): the bar counts differ; the written-out repeat is not unfolded: (c)
    passage 1 (m0 + 3 quarters to m8 + 3 quarters, 32 quarters): the second pass equals the first, 111 notes in 4
    parts; passage 2 (m8 + 3 quarters to m14 + 3 quarters): 150 notes differ between the two passes (first: part 1, 0
    quarters into the passage, MIDI 73)`
  - the dump (`dump_W.log`), exit 1: `316 stems, 17988 labels (baroque); the three presets give the same ticks: yes` /
    `left out (the leave-out list): 7 — bwv140.7, bwv244.40, bwv324, bwv348, bwv374, bwv48.3, bwv62.6` / `placed from
    the score: 316 stems, of them with a written-out repeat unfolded: 6 — bwv110.7, bwv112.5, bwv20.7, bwv227.1,
    bwv277, bwv366` / `STOP — the loader stops on 3 stem(s) (neither placed nor left out):` bwv190.7 (as above),
    `bwv245.40: … (c) passage 1 (m0 + 3 quarters to m7 + 3 quarters): 2 notes differ between the two passes (first:
    part 2, 0 quarters into the passage, MIDI 67)`, `bwv279: … (c) passage 1 (m0 + 3 quarters to m4 + 3 quarters): 4
    notes differ between the two passes (first: part 4, 6 quarters into the passage, MIDI 42)`.
- **What differs, note by note** (`W_diag_c.txt`, confirmed independently by reviewer 2 with its own MusicXML reader):
  - **bwv245.40:** the alto's pickup is B♭4 in the first pass and G4 in the second (the other three voices equal).
  - **bwv279:** the bass is an octave lower in the second pass at two notes: F♯3 → F♯2 and E3 → E2.
  - **bwv190.7:** passage 1 is equal; passage 2 differs in all 150 notes. **Reviewer 2 found the cause (A3):** the
    score is A A B B C C D; the When in Rome file marks `:||` at m8 and m14 but only a plain `||` at m10, where the
    score repeats B. The rule therefore takes B+C as one passage, and the unfolding comes out A A (B C)(B C) D. With A,
    B and C taken as the score's own passages, each pair is identical (0 notes differ). So **relaxing (c) cannot rescue
    bwv190.7** — only reading an unmarked repeat boundary by hand would, which the brief forbids.
- **The patch** (44 files by `git apply --numstat`; W's own return says 45; applied in the main tree with `--3way`, no conflict, 15 lines of whitespace warnings;
  `W_numstat.txt`): code — `tools/dcml_parser.py` (+841 −12), `tools/a8_rebaseline_measure.py`,
  `tools/robust_stop_diff.py` (+45: the score-hash warning and a docstring paragraph), `tools/compare_analyses.py`
  (comments), `tools/classify_key_disagreement.py`, `tools/cc_oi125_extrapolation_probe.py`; the #23 one-line comment
  at each `load_wir_regions` call in `tools/c1_reliability.py`, `tools/theta_fit.py` and ten files under
  `tools/joint_estimator/`; new `tools/wir_placement_exclusions.json` (the seven), `tools/wir_placement_dump.py`,
  `tools/wir_placement_check.py`; tests `test_wir_placement.py`, new `test_wir_placement_unfold.py` and
  `test_wir_placement_stops.py`; **edits to two existing test files the brief does not name**
  (`test_metric_scripts.py`, `test_metric_primitives_l0l1.py`: the ruled missing-score stop broke six tests whose
  made-up stems had no score; W pointed them at a new one-bar fixture score); fixtures (G3's 12 files plus bwv110.7,
  bwv277 and `probe_one_bar_4_4.xml`; 116,815 bytes per reviewer 2, under the 300 KB cap).
- **Its tests (the session, in the main tree):** `test_wir_placement*.py` `Ran 26 tests … OK`; `tools/tests` `Ran 210
  tests … OK` (184 + 26); `test_dcml_parser.py` `Ran 4 tests … OK`. `.ours.json` hashes equal to P's. Mutation proofs
  (W and, independently, reviewer 2): removing the bar-count guard, condition (c), the tie rule or the time-order sort
  each makes the unfold tests fail.
- **Its prediction, as written before** (`prediction_W.md`, excerpt): "P3 ASSUMPTION: the nine scores' second passes
  are note-for-note identical to the first … If one fails condition (c), that stem is a STOP for W, not graded." / "The
  unfold rule fires on exactly the nine … condition (c) passing on all nine (P3; confidence moderate)." / Against P:
  "root about +8 points, hard stop about −670,000, scored about −85,000." **P3 failed on three of nine** — the stop.
- **W's departures from its brief** (its own list): where a `:||` that ends its line stands (inferred: the second pass
  starts at the same point of the bar, guarded by (c)); **the tie rule** (a tied continuation is part of the note it
  continues — without it bwv277 fails (c) on a quarter written as two tied eighths; reviewer 2, B1: this decides
  bwv277, so it is put to the user); stopped stems are also named on stderr at exit; `place_wir_labels` returns
  (index, tick, pass) triples; a8 drops `wir_not_placed_stems` and adds `wir_unfolded_stems`; the dump requires
  `--corpus-root` and `--wir-dir`; the check script no longer compares with run 1's M4 figures. Expected once W can run:
  `robust_stop_diff` will report a WiR SOURCE DRIFT (the left-out stems drop out of the source fingerprint);
  `cc_oi125_extrapolation_probe.py` will print 0 firings; readers keying labels by (measure, beat) will see duplicates
  in the six unfolded chorales.

### E — bwv364 examined (read-only): **placement correct**

`run3_wir/E_bwv364.md`. **Verdict: "placement correct."** All six labels whose root does not sound at their tick are
on the beat When in Rome names; in each a non-chord tone sits on the beat's onset — three prepared 7–6 suspensions
(#3 m1 b4 V6/III, #5 m2 b2 iio6, #20 m6 b4 iv6), one accented upper neighbor (#12 m4 b2 V6/5), two accented passing
tones in an eighth-note bass (#26 m8 b4 viio7, #33 m10 b2 viio7) — and the labeled root sounds on the second eighth of
the same beat, inside the label's span. Cause: the analysis (a reading a musician could hold); not the placement
(no single shift fixes the six, and any shift breaks the 32 that pass); not a transposition (G minor in both). Read
over each label's whole span, 38 of 38 roots sound (for comparison only; E does not propose a span-wide test).
**Its prediction** (`prediction_E.md`): "Verdict predicted: 'placement correct' … analysis 4 to 6 … placement 0 to
1 … transposition 0". Held; the mechanism missed (expected rootless dominants; found non-chord tones on the onset).

## 4. Act 5 — the four states, the checks and the table

1. **P** (the landing `58412e001f`; D held): `wt-P` made at HEAD. W's worktree diff against the landing hashed equal to
   W's patch (`2c652c5f…`). `.ours.json` hashes (17,644) and scores (352) equal to the start's; a8 exit 0, **all 16
   files identical to the start's**; the diff (no flag) identical to the start's, `OVERALL: PASS`; the dump `326
   stems, 18418 labels (baroque); the three presets give the same ticks: yes`, exit 0.
2. **T** (alone): as §3. **R1 run** (`--role same-placement`, `--before-tools-dir <wt-P>/tools`, `--after-tools-dir
   tools`), exit 0: every judged check held.
3. **W:** applied; its tests and the suite pass (§3); **a8 exit 3, the dump exit 1 — the stop.** No a8 folder, no
   diff, no R2. W restored (rule 5: 21 modified files `git checkout HEAD --`, 23 new files `git rm --cached` and
   removed, the empty fixture folder removed); `git diff --cached --name-only` empty; `changed_paths.py` identical to
   after the landing.
4. **WT:** not run — W cannot be measured (a8 stops before T could matter). **R2, R3 and R4 were not run.**
5. **The five checks:** only R1 exists; verbatim below.
6. W and T restored; `tools/robust_stop/` untouched (its one file restored byte-identical by checkout). The listing of
   `tools/corpus/` and `tools/reports/` (50,372 files, sizes and modification times) was equal before and after act 5.
   Copied into `records/cc/reports/run3_wir/` (61 files): the three patches (D's as `D_held.patch`), the four
   predictions, E's finding, the three dumps and their logs (`ticks_W_stopped.json` is the dump of the 316 placed
   stems only), R1's `.md`, `.json` and log, the hash files (start, P, T, W), `diff_start.txt`, `diff_P.txt`,
   `diff_T.txt`, the W stop log and evidence, T's verification, D's per-stem comparison, the summaries, run lists and
   mappings of `a8_P/` and `a8_T/`, the two reviews, and **W's scratch trial** (below). `wt-P` removed.

**Whether every check held:** for T (R1), **yes** — checks 1, 2 and 4 held, the replica reproduced each side's a8
summary on every preset, no label moved; check 3 reported, not judged, in this role. For W, **the protocol's checks
could not be run**: the stop comes before any measurement.

### R1's checks (P → T, role same-placement), verbatim (`run3_wir/checks_R1/wir_placement_checks.md`)

> Generated 2026-12-22T07:51:13+01:00 by `wir_placement_check.py` (no number typed by hand), role `same-placement`.
>
> ##### Summary
>
> - check 1 (our analysis did not change): **held**
> - check 2 (every moved label accounted for): **held**
> - check 3 (music21's whole-file placement and the root test): **NOT HELD** (reported, not judged in this role)
> - check 4 (every moved run explained): **held**
> - check replica (each side reproduces its own a8 summary, its dump equals its loader, and its loader stops on no stem): **held**
> - the replica per preset: baroque before yes / after yes, jazz before yes / after yes, default before yes / after yes
> - before: dump equals the loader: yes; the loader stops on: no stem; leave-out list: none
> - after: dump equals the loader: yes; the loader stops on: no stem; leave-out list: none
> - every judged check held: **yes**
>
> ##### Check 1 — our analysis did not change
>
> 17644 `.ours.json` hashes compared; differing: 0.
>
> ##### Check 2 — every moved label accounted for
>
> | cause | labels | chorales |
> |---|---|---|
> | split bar | 0 | 0 |
> | beat unit | 0 | 0 |
> | pickup | 0 | 0 |
> | other | 0 | 0 |
> | repeat unfolded | 0 | 0 |
> | left out (OI-405) | 0 | 0 |
> | UNEXPLAINED | 0 | 0 |
> | all | 0 | 0 |
>
> Labels whose root changed at an unchanged place: bwv226.2: 112 (transposition (T)).
>
> ##### Check 3 (reported, not judged in this role)
>
> **The root test** (run 2's `root_sounding` measure at the label's tick; threshold 85 %): after 16,964 of 18,418 labels sound, before 16,864 of 18,418. Chorales under 85 % after: 36; of them with the placement as the cause found: bwv110.7, bwv123.6, bwv261, bwv47.5.
>
> (Both sides of R1 are the grader before run 2's repair, so check 3's 240 chorales "outside the expected ones" are the old placement's differences from music21, each row naming that cause; the full table is in the file, lines 42–326.)
>
> ##### Check 4 — the root-failing runs and the mapping
>
> | preset | variant | runs before | runs after | added | removed | duration changed | mapping rows changed |
> |---|---|---|---|---|---|---|---|
> | baroque | a | 1,468 | 1,472 | 5 | 1 | 0 |  |
> | baroque | b | 4,547 | 4,482 | 21 | 86 | 0 | 3 |
> | jazz | a | 1,468 | 1,472 | 5 | 1 | 0 |  |
> | jazz | b | 4,547 | 4,482 | 21 | 86 | 0 | 3 |
> | default | a | 1,468 | 1,472 | 5 | 1 | 0 |  |
> | default | b | 4,547 | 4,482 | 21 | 86 | 0 | 3 |
>
> - baroque: moved runs by the causes in their chorale: transposition (T): 113
> - jazz: moved runs by the causes in their chorale: transposition (T): 113
> - default: moved runs by the causes in their chorale: transposition (T): 113
>
> ##### Check 5 — the table (baroque; jazz and default are identical, file lines 399–493)
>
> Intervals: percentile, 2000 draws resampling the chorales (paired, over the union of the two sides' chorales; a chorale graded on one side only counts zero on the other), seed 20261222. The before is the a8 run given as `--before-a8`.
>
> | figure | before [95 %] | after [95 %] | change [95 %] |
> |---|---|---|---|
> | root agreement % | 77.0341 [75.1710, 78.7471] | 77.4620 [75.7648, 79.0313] | +0.4279 [+0.0000, +1.3006] |
> | Roman-numeral agreement % | 64.1184 [62.2400, 65.8872] | 64.4871 [62.6497, 66.1732] | +0.3686 [+0.0000, +1.1205] |
> | key agreement, home % | 56.1427 [53.4134, 58.9001] | 56.5532 [53.8631, 59.0458] | +0.4106 [+0.0000, +1.2479] |
> | key agreement, local % | 78.4161 [76.7163, 80.0851] | 78.8469 [77.3675, 80.3399] | +0.4308 [+0.0000, +1.3094] |
> | hard-stop duration (class (b) root disagree) | 1,817,280 [1,649,040, 2,004,840] | 1,782,480 [1,630,080, 1,955,160] | -34,800 [-104,400, +0] |
> | class (a) root-disagree duration | 89,040 [76,560, 101,520] | 88,320 [75,840, 101,040] | -720 [-2,160, +0] |
> | scored duration | 8,300,640 [7,972,320, 8,646,720] | 8,300,640 [7,972,320, 8,646,720] | +0 [+0, +0] |
> | unscored duration | 186,720 [140,160, 267,360] | 186,720 [140,160, 267,360] | +0 [+0, +0] |
> | variant (b) root-failing runs | 4,547 [4,178, 4,939] | 4,482 [4,137, 4,854] | -65 [-195, +0] |
> | variant (a) root-failing runs | 1,468 [1,337, 1,610] | 1,472 [1,341, 1,614] | +4 [+0, +12] |
> | b_root_agree | 6,394,320 [6,120,600, 6,673,920] | 6,429,840 [6,155,880, 6,711,960] | +35,520 [+0, +106,560] |
> | b_root_dis | 1,906,320 [1,734,480, 2,099,040] | 1,870,800 [1,713,600, 2,046,120] | -35,520 [-106,560, +0] |
> | b_rn_agree | 5,322,240 [5,090,160, 5,561,760] | 5,352,840 [5,116,680, 5,598,120] | +30,600 [+0, +91,800] |
> | b_rn_dis | 2,978,400 [2,769,840, 3,203,400] | 2,947,800 [2,751,000, 3,165,600] | -30,600 [-91,800, +0] |
> | b_key_agree | 4,660,200 [4,410,960, 4,923,720] | 4,694,280 [4,440,360, 4,956,960] | +34,080 [+0, +102,240] |
> | b_key_dis | 3,640,440 [3,356,400, 3,945,480] | 3,606,360 [3,324,960, 3,903,480] | -34,080 [-102,240, +0] |
> | b_key_agree_local | 6,509,040 [6,243,240, 6,795,480] | 6,544,800 [6,280,320, 6,830,280] | +35,760 [+0, +107,280] |
> | b_key_dis_local | 1,791,600 [1,627,320, 1,961,280] | 1,755,840 [1,609,080, 1,910,160] | -35,760 [-107,280, +0] |
> | a_root_dis_dur | 472,800 [430,200, 515,160] | 474,000 [431,400, 516,000] | +1,200 [+0, +3,600] |
> | bucket exact | 3,845,400 [3,667,080, 4,032,240] | 3,867,600 [3,683,520, 4,052,640] | +22,200 [+0, +66,600] |
> | bucket root_err | 1,906,320 [1,734,480, 2,099,040] | 1,870,800 [1,713,600, 2,046,120] | -35,520 [-106,560, +0] |
> | batch_gate_count | 515 [458, 571] | 516 [459, 572] | +1 [+0, +3] |
>
> (Rows quoted; every row, with the cell counts and the other buckets, is in the file, lines 351–397.)

**How to read T's interval** (reviewer 2, D1): a change confined to one chorale has a lower bound of exactly 0 by
construction — about 37 % of the resampled draws leave bwv226.2 out. The interval does not say T's effect is noise;
it says the effect sits in one chorale.

### The table the instruction asks for (five columns) — what exists

| Figure (per preset, all identical) | P | T alone (R1) | W (R2) | W and T (R3) | T on top of W (R4) |
|---|---|---|---|---|---|
| root agreement % | 77.0341 | 77.4620 (+0.4279 [+0.0000, +1.3006]) | not measured (W stopped) | not measured | not measured |
| hard-stop duration (class (b)) | 1,817,280 | 1,782,480 (−34,800 [−104,400, +0]) | not measured | not measured | not measured |
| scored duration | 8,300,640 | 8,300,640 (+0) | not measured | not measured | not measured |

(The P and T values are R1's, quoted above.)

### W's scratch trial — for scale only, NOT a measurement of state W

W, in its own scratch copy, added the three stopped chorales to the leave-out list (a third choice no ruling allows)
and ran its check script P → that copy (`run3_wir/W_TRIAL_unruled_three_left_out_checks_R2x.md`, generated by the
script). Every check held there, check 3 included. Verbatim rows (baroque; the presets identical): `root agreement % |
77.0341 … | 86.0859 [84.8784, 87.0456] | +9.0518 [+7.5196, +10.7510]`; `hard-stop duration (class (b) root disagree) |
1,817,280 … | 1,049,640 [951,840, 1,152,960] | -767,640 [-940,200, -622,440]`; `scored duration | 8,300,640 … |
8,078,400 [7,719,840, 8,432,160] | -222,240 [-466,080, -18,240]`. It is not offered for ratification: it grades a
corpus no ruling defined.

## 5. Act 6 — the reviewers

Two fresh reviewers (`model: opus`), one message, each given only what it reviews, the briefs, rule 3 and the
question. **D was not committed, so reviewer 1 reviewed D's held patch** (a departure, §7). Reviews:
`run3_wir/review_V1_D.md`, `run3_wir/review_V2_W_T.md`. No commit was changed because of them.

**Reviewer 1 — D's held patch** (verdict: does what its brief says; every moved figure on the 12 transposed stems).
- A1 (`dcml_parser.py:714-721`): the helper sits where the brief says, clear of W; "readers take only pitch classes"
  is true for grading, though `compare_when_in_rome` also prints the key and figure text. *No.*
- A2 (`cc_layer3_keymode_baseline.py:534`): through `load_wir_regions` — today it differs only by the transposition;
  **once W lands it also brings W's leave-out list, its stops (skipped silently by the `except Exception: continue`
  at :535) and the unfolding into layer 3**, which will grade fewer stems. *Changes the decision, as intended.*
- A3, A4: layer 3's tonic and layer 4's root and tones moved by the offset; before D, layer 4 graded the 12 stems
  against two editions at once. *As intended.*
- A5 (`compare_when_in_rome.py:19`, 87-118): its own run cannot reach a chorale (checked on disk); the stem argument is
  optional, so a future caller who leaves it out gets uncorrected roots silently. *No.*
- A6 (`compare_bach_wir.py:60`): 9596 → 9965 of 18356. *As intended.*
- B1: only the 12 stems move. B2: `compare_when_in_rome`'s full run is not shown byte-identical (one transient
  failure, identical when re-run alone); one clean full re-run would close it. B3 (`compare_bach_wir.py:186-191`):
  disagreement lines show When in Rome's key beside our-edition root (none printed with the defaults). *No.*
- C1: the test is real (9 of 10 fail on the base, 8 of 10 with the correction removed). **C2: the call sites are not
  tested** — the extra file's line could revert and the test would still pass; a small `compare_file` test would close
  it (#11). C3: a private function used; survives W. *No.*
- D1: the prediction's size missed (above); state the miss under #3. *No.*
- **E1: the extra file is needed** — `git grep` finds two callers of `parse_analysis`, `compare_when_in_rome.py:189`
  (no stem) and `compare_bach_wir.py:60`. **E2: no clean way within the brief's files** — deriving the stem from the
  path would need a second path-to-stem mapping beside `find_wir_file` (#6), and is ambiguous (7 files are read under
  more than one stem).
- F1: `compare_bach_wir`'s figures are also quoted in `tools/corpus_registry.json:1282` (superseded), which the brief's
  `records`/`docs` search does not reach.

**Reviewer 2 — W's and T's patches and evidence.**
- A1, A2: bwv245.40's and bwv279's (c) failures are real (alto B♭4/G4; bass an octave lower, 4 notes). *W's stop
  stands.*
- **A3 (changes what the user is asked):** bwv190.7's failure is structural — a repeat sign missing from the When in
  Rome file at m10 (score A A B B C C D; file `:||` at m8 and m14, plain `||` at m10); with the score's own passages
  each pair is identical. Relaxing (c) cannot rescue it; the choices are the leave-out list or a ruled exception.
- **A4 (changes what the user decides if a relaxation is ever put):** the root test passes bwv190.7's *wrong*
  unfolding at 86.7 % (`W_stop_evidence.txt:2`), so it cannot stand in for (c).
- A5: the stop is right on two grounds (item 2, and rule 5). Over 352 scores W's loader gives 310 placed, 6 unfolded,
  3 stopped, 7 left out, 26 with no file; unfolding was tried on exactly the nine. A6: a8 names only the first stopped
  chorale. A7: "first:" in the stop text is the earliest differing note of either pass, so the MIDI number quoted for
  bwv245.40 and bwv279 is the second pass's (`W.patch:977-979`).
- **B1 (changes what W decides for bwv277):** the tie rule (`W.patch:438-440`, 810-812) is W's own reading; defensible;
  the user should rule on it.
- B2–B5: (c) compares onsets and pitches, not durations or rests; the end-of-line `:||` position inferred; a `|:` sign
  refused (none occurs); (a) uses the score's own last-bar length. *No.*
- B6: other readers count a left-out chorale as having no regions or as a parse failure (e.g. `gen_fold_assignment`
  counts it as `wir_parse_fail`, `W.patch:1136-1142`); the exit line still names the seven. For the commit run.
- B7: additive outputs the brief does not name; no gate reads them. B8: items 1, 3, 4, 7, 8 done as briefed (the #23
  comment at every call in the 10 `joint_estimator` files that call the loader). B9: the tests are real (4 mutants).
  The a8 exit 3 is tested only in the loader, not at a8's exit. B10: the two existing test files' pinned values
  unchanged. *No.*
- **B11 (changes what check 3 decides in R2 and R3):** the check script's root test names a repeat misplacement
  "analysis" (`wir_placement_check.py:835-855`) — it says "placement" only when a uniform shift repairs the labels,
  and a written-out repeat displaces only the labels after it (in R1 bwv245.40, bwv279, bwv190.7 are classed
  "analysis" yet unfolded reach 97.5 %, 97.2 %, 86.7 %). The script's placement role has never run on a real state
  (#19: unestablished).
- C1: T's entry as briefed, from a generated artifact. C2: the coverage miss is not explained by evidence; recompute
  at the commit run. C3: `independent_reverification` keeps "All 12 re-verified" and adds a sentence rather than
  changing it to 13 (`T.patch:15-16`). C4: T's tests are real. C5: R1 holds; variant (a) has 4 more failing runs
  (+1,200 ticks), all bwv226.2, named but not explained. C6: `tools/robust_stop/manifest.json:15` pins the old offsets
  hash (`f1bc3e…`, after T `9056ea…`), unchecked until the re-baseline. C7: T's list of texts saying 12 — given in §3.
- **D1 (changes how T's result is reported):** the lower bound of 0 (§4).

## 6. Slips corrected

1. Three shell calls were refused by the repository's hook (D-253) and redone through the file tools: a `grep` for
   check 1's line (done with the Grep tool), a `git diff --binary $L` whose hash was in a shell variable (redone with
   the hash written out), and an `ls`/`python -c` listing of scratch folders (done with the Glob tool).

## 7. Departures

1. **D held for a file outside its brief** (rule 1, act 4 step 1); act 4's before and after runs, D's commit and the
   check that a8 does not move under D were therefore not run by the session. D's own worktree evidence is reported.
2. **W stopped** (rule 5); act 5 steps 3–5 ran only as far as the stop: W's tests and a8, no diff, no R2; **WT, R2, R3
   and R4 not run**, so the five-column table has only two columns.
3. **Reviewer 1 reviewed D's held patch**, since there is no D commit.
4. **Extra files in `run3_wir/`** beyond step 6's list: D's held patch, W's stop evidence (`W_stop_evidence.txt`,
   `W_diag_c.txt`, `W_probe_unfold_all2.txt`, `W_numstat.txt`), T's verification, D's per-stem comparison, the two
   reviews, test outputs, and W's scratch trial check file (labeled `W_TRIAL_unruled_…`) — kept so the user's rulings
   rest on committed evidence.
5. **R1's check 3 table is not quoted whole** here (240 rows, both sides on the old placement); it is in the committed
   file at the lines named.
6. **W's own departures** (§3: the tie rule, two existing test files edited, the extra outputs) and **T's** (the
   `independent_reverification` wording, a new top-level `amendment_2026_12_22` field) are recorded, not acted on.
7. The suite's C++ runs were not part of this run (no C++ change; the instruction's start lines are the Python ones).

## 8. For the user

**What moved, and by how much.**
- **No gate figure moved in anything committed.** This run committed only the landing and this report. a8 at P was
  byte-identical to the start on all 16 files. No golden moved.
- **T alone (bwv226.2 as the 13th transposed edition)**, measured at W's parent on the old placement, every preset
  identical: root agreement 77.03 → 77.46 % (+0.43 [+0.00, +1.30]); Roman numeral 64.12 → 64.49 %; key home 56.14 →
  56.55 %, local 78.42 → 78.85 %; the hard-stop duration 1,817,280 → 1,782,480 (−34,800) — **the ordinary hard stop
  passes**; scored duration unchanged; 113 root-failing runs move, all in bwv226.2. bwv226.2's labels whose root
  sounds: 1 of 112 as written, 111 of 112 at +3 semitones (Cowork's figure in T's brief; W's scratch trial
  reports the same 111 of 112). The interval's lower bound is 0 only
  because one chorale carries the whole change.
- **With W, and with W and T: not measured.** W stops before a8 can finish (below).

**W stopped: three of the nine repeat chorales do not repeat note for note.** Your Q1 ruling unfolds a repeat only when
the written-out second pass equals the first. It does on six (bwv110.7, bwv112.5, bwv20.7, bwv227.1, bwv277, bwv366)
and does not on three:
- **bwv245.40** — one alto note in the pickup (B♭4 the first time, G4 the second).
- **bwv279** — two bass notes an octave lower the second time.
- **bwv190.7** — the When in Rome file is missing a repeat sign: the score repeats three passages (A A B B C C), the
  file marks only two, so the reader groups B and C together and the unfolding comes out wrong. Here, loosening the
  note-for-note check would not help; it would grade a wrongly placed chorale (and the root test would not catch it:
  that wrong unfolding scores 86.7 %).

**To rule, for each of the three:** leave it out of the graded set and list it (as for the seven), or allow it — for
bwv245.40 and bwv279 by ruling what difference the check tolerates (one pickup note; an octave), for bwv190.7 only by
an exception that reads a repeat the file does not mark. **Also to rule:** W's tie rule (a note written as two tied
notes the second time counts as the same note) — it is what lets bwv277 unfold; without it bwv277 would stop too.

**What the left-out chorales cost in graded time** (from W's trial file, generated, the before side's scored
duration per chorale, every preset): the seven you ruled out — bwv140.7 31,200; bwv244.40 30,720; bwv324 20,160;
bwv348 30,240; bwv374 36,000; bwv48.3 18,720; bwv62.6 14,880 ticks. If the three stopped chorales were left out too,
they would add bwv190.7 60,960; bwv245.40 53,280; bwv279 30,240. For scale, W's trial with all ten left out (not a
ruled state, not for ratification) measured root agreement 77.03 → 86.09 %, the hard stop 1,817,280 → 1,049,640, and
scored duration 8,300,640 → 8,078,400.

**Every chorale the root test examined.** The root test in check 3 could not be run on the repaired placement (W
stopped). On the old placement (R1, reported only) 36 chorales are under 85 %; that list mostly reflects the old
placement, not the repair. The two the instruction named:
- **bwv226.2** — the transposition; T fixes it (111 of 112 roots sound).
- **bwv364** — E: **placement correct.** Its six failing labels each have a non-chord tone on the beat (three
  suspensions, one accented neighbor note, two accented passing tones in the bass), with the labeled chord arriving
  an eighth later. E notes, for Cowork, that a correctly placed chorale with many on-beat dissonances can fall under
  85 %, so the threshold flags such chorales for examination rather than marking them wrong.
- Reviewer 2 also found the check script names a repeat misplacement "analysis" rather than "placement" (its test
  of a placement cause looks only for a uniform shift); that classification needs correcting before check 3 judges W.

**D — held for your ruling.** The ruled correction of the three music21 readers cannot reach the chorales through
`compare_when_in_rome.py` alone: only `compare_bach_wir.py` reads chorales through it, and it must pass the stem (one
line). Reviewer 1 confirms the line is needed and that there is no clean way within the named files. **To rule:**
allow `compare_bach_wir.py` in D's change (then the next run applies `D_held.patch` as it is, checks that a8 does not
move, and commits it), or another route. D's figures (its own runs): only the 12 transposed chorales move; e.g.
`compare_bach_wir` root agreement 9596 → 9965 of 18356; layer 4's per-region root 2305 → 2373 of 3056 (test split).
Reviewer 1 recommends a test of the call sites.

**The re-baseline to ratify (#14) — not yet.** Nothing can be ratified for W: its checks could not run. T alone passes
the ordinary hard stop, but your ruling (Part B item 1) puts it with the re-baseline. After your rulings on the three
chorales, the tie rule and D, the next run re-measures P → W, P → W+T and W → W+T, and the commit run snapshots the
outgoing reference, generates the manifest and asks you to ratify.

**A note for the commit run** (as the instruction asks): once W lands, `cc_layer3_keymode_baseline.py`'s two parsers
— the shared loader and music21 — will differ: fewer chorales covered (the left-out ones) and extra copied regions
(the unfolded second passes); nothing in this run measures it. Reviewer 1 adds that layer 3 skips a stopped chorale
silently (`except Exception: continue`). Also for the commit run: the texts saying 12 transposed editions (§3, T's
notes), the two stale hashes T makes, `gen_fold_assignment` counting a left-out chorale as a parse failure (reviewer 2,
B6), and T's coverage to recompute on the new placement.

**Open-items rows whose status this run would change** (proposed, not written):
- **OI-405** (the left-out chorales): add the three stopped chorales and the question above; if you leave them out, the
  list becomes ten.
- **OI-390** (the alignment repair): still open — the repair stopped at condition (c) on three chorales.
- **A new row, or a note on OI-390:** the check script's root-test cause names a repeat misplacement "analysis"
  (reviewer 2, B11), and its placement role is not yet established (#19).
- **A note on the row that holds the three music21 readers (Q3):** D held for the extra file.
