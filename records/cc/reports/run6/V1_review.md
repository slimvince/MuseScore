# V1 review: run 6 of the fix plan, the commits of K8, K1, K2 and K3

Reviewer V1, 2026-12-22. Read only; nothing in `C:\s\MS` was written. Scope: 15 commits from b36760296e to 290a872f7f
(start b520f91c64, landing f2a87b67e1), and the 127 worklist rows of K8 (11), K1 (35), K2 (40) and K3 (41).

**What was read.** The instruction's banner, §1, act 5 and the briefs for K8, K1, K2 and K3. Each commit's diff
(`git show`, copies in `V1/show_<hash>.txt`). Every row's text from the adjudication table or `hits.csv` its `source`
names (`V1/rowtexts.txt`, made by `V1/rowtexts.py`). Each piece's `prediction.md` and `lines.csv`. The session's proof
per patch (`A/<patch>/a8_cmp.txt`, `fp_cmp.txt`, `listing_cmp.txt`, `suite_*.txt`, `diff.txt`, `diff_oldtool.txt`). The
four side-figure files `records/cc/reports/run6/figures/K1-2.md`, `K2-2.md`, `K2-3.md` and `K3-3.md`. The relevant
statements of the measurement specification (M-S28 (f) as amended, M-S26).

**What was run (independent checks):**
- **Every new behavior test, run on the parent's code and on the commit's code.** `V1/beforeafter.sh` extracts `tools/`
  at `<commit>^` and at `<commit>` (`git archive`) into `V1/ba/<commit>/`, puts the commit's new test file in both,
  and runs it on each. Log: `V1/ba_all.log`; per-test output: `V1/ba/<commit>_{before,after}_<test>.txt`. **All 12
  test modules fail on the parent and pass on the commit**: K8-2 to K8-5, K1-1, K1-2, K2-1 (two modules), K2-2, K2-3,
  K3-1, K3-2 and K3-3. The tests that pass on the parent were each read. Every one is a stated "kept"/regression case
  (for example `test_present_b_key_fail_unchanged`, `test_known_modes_still_run`, `KeptReadings.test_kept`,
  `test_three_way_case_is_analyzed`). Each row whose behavior is fixed has at least one test that fails before.
- **The gate diff output, compared after CRLF→LF (`V1/cmplf.py`).** `G0/diff_start.txt` equals `A/K8-{1..5}/diff_oldtool.txt`
  (the start commit's diff tool on each K8 a8), and also `A/K8-1/diff.txt`, `A/K8-5/diff.txt`, `A/K1-2/diff.txt` and
  `A/K3-4/diff.txt`.
- **The suite counts, read from `A/<patch>/suite_tests.txt`.** 256 → 261 → 265 → 276 → 278 (K8) → 290 → 295 (K1) → 311
  → 318 → 325 → 325 (K2) → 333 → 338 → 345 → 345 (K3). Each step is the commit's declared new tests. `test_dcml_parser.py`
  ran 4 tests every time, all OK. `a8_cmp.txt` reads IDENTICAL, and `fp_cmp`/`listing_cmp` read EQUAL, for all 15.
- **Searches with `git grep` at HEAD.** Callers of the changed `dcml_parser` functions. Consumers of the changed report
  labels and of `bass_is_root_breakdown`. Readers of the re-stamp manifest's provenance. Readers of `compare_gatej`
  (none outside `tools/audit/` and the records). Copies of `MANIFEST_NAME` and `ARM_*`.

---

## First-kind points

None of these is a defect in a commit's content. **No commit moved an a8 figure, an analysis output, a committed
record, a golden or an expected value pinned in an existing test.** No commit touched a file outside its piece's
heading in §4, apart from new files under `tools/tests/`. Every behavior test fails on the code before. The four
first-kind points are **wrong verdicts in `lines.csv`**. Each row is marked `fixed` by a patch that the session then
held as figure-moving and did not commit. At the committed state those rows are not fixed.

**What follows for all four:** no `git revert`, because no commit is at fault. In `worklist_verdicts.csv` (act 6),
each row reads `held`, naming the held patch, plus the committed part where there is one. The report's §5 counts them
as held, not fixed.

1. **H-7.11-43 (K1): `fixed, K1-3` is wrong. It should read `held` (K1-3, figure-moving).** The Neapolitan (`N`, `N6`
   read as bII) is only in `records/cc/reports/run6/held/K1-3.patch`. No K1-3 commit exists (`git log f2a87b67e1..HEAD`).
   At HEAD, `parse_rntxt_file` still drops `N`/`N6`. The notes on F-7.11-5 and F-7.17-7 ("N part fixed in K1-3") have
   the same error. Their verdict (`held`) is right.
2. **F-7.11-9 (K1): `fixed, K1-2 (TSV), K1-4 (RomanText)` is wrong at the committed state.** It should read `held`
   (RomanText half in K1-4, figure-moving; TSV half committed in 82924c12e4). The row's place
   (`dcml_parser.py:402, 496`) covers both paths. 82924c12e4 resolves chained DCML local keys and relativeroots. At HEAD,
   `_split_rntxt_applied` still takes one trailing target (`V/V/III` → `V/V` + `III`), so the three chorale labels K1
   counted (bwv176.6, bwv81.7) are still read one level. The RomanText fix is only in `held/K1-4.patch`.
3. **F-7.10-8 (K2): `fixed, K2-5` is wrong. It should read `held` (K2-5, figure-moving).** The row's defect is that
   `partial` is counted into `rn_agree`. It is changed only by K2-5, which is held (`held/K2-5.patch`). At HEAD,
   compare_rn's docstring still says `rn_agree = (exact + partial) / matched` and the code still counts it so. K2-1
   (224413b796) rewrote only the `partial` label and docstring, which is the row's secondary point ("the report label
   and docstring are also contradicted").
4. **H-7.10-36 (K2): `fixed, K2-5` is wrong. It should read `held` (K2-5, figure-moving).** The only fix is K2-5's
   exact-only `rn_agree`. At HEAD, `partial` is still agreement in `rn_agree` and a disagreement in the pattern list.

---

## Other points

### By commit: what was checked and holds

- **b36760296e (K8-1, H-7.14-10).** The diff and the re-stamp import `a8_rebaseline_measure.PRESETS`. Verdict right.
  The diff tool now imports a8 at load, so the gate's diff depends on a8's module importing cleanly. This is harmless,
  and the start-tool output check proves the output unchanged.
- **fd565f17d1 (K8-2, H-7.14-2, H-7.14-5).** `pct_of_scored` is the one derivation; the restamp keeps 4 dp and still
  refuses a missing field. The printer already formats `None` as `n/a` (`_kp`), and the abstain flag is guarded on
  `None`. The edge changes K8 stated hold: a missing `b_key_agree` now prints `n/a` instead of a KeyError, and a local
  column with `scored_dur` 0 now prints 0.0000%. Verdicts right.
- **48c3e46192 (K8-3, H-7.14-4).** I checked the claim that the per-stem score map's keys are exactly the covered
  stems. a8 writes `wir_score_by_stem[stem]` only after `wir_covered += 1` (a8 lines 428 to 454 at HEAD). The verdict
  and exit are unchanged on both paths. Verdict right.
- **92b3857b87 (K8-4, H-7.14-13 fixed; H-7.14-11 and H-7.14-12 held in part).** The guards are tested before and
  after. a8's summary writes `ours_load_fail`, `empty_ours` and `total_ours_files` (a8 lines 547 to 564), so
  `corpus_complete` derives on the real summary. No tool outside the re-stamp reads the robust-stop manifest's
  provenance (`git grep`). Both partial holds are justified. Head and corpus identity would need a8 to write new
  summary fields, which changes a8's output. Checking the snapshot's content would need the existing test's fixture
  changed (rule 1).
- **58d4589031 (K8-5, H-7.2-10 fixed; F-7.2-7 held).** The comments relabel the variant-(a) count as a lower bound
  (M-S1). The title line in the cells files is in held K8-6. Verdicts right. See point 9 for the same silent fold left
  on the score fingerprint.
- **4a127a93eb (K1-1).** The rewritten readers keep every TSV region and marker and every chorale region
  (`A/K1-1/parse_compare.txt`; a8 identical). Checked against the specification:
  - The pivot rule matches M-S28 (f) as amended: a key token is required between the numerals, and the second numeral,
    in the new key, is the region. `||` is in `_SKIP_TOKENS`, so `I || f: III` is read as a pivot.
  - The `_NUMERAL_TOKEN` and `_RNTXT_TARGET_RE` rebuilt from the one alternation constant match the same tokens as
    before (IGNORECASE / explicit lower-case form).
  - `_compute_root_pc` and `_resolve_dcml_key` both call `_numeral_semitones` (H-7.11-29).
  - Already-fixed rows checked at the landing: `cc_eg2_probe`, `classify_key_disagreement` and `theta_fit` read
    `load_wir_regions`, and no tool outside the parser and its tests calls `parse_rntxt_file`.
  - The holds are right: the D2 rows (rule 7), H-7.11-44 (pinned by `test_wir_placement_stops.py`) and H-7.11-33
    (`compare_when_in_rome.py`, outside the run's files).
- **82924c12e4 (K1-2).** The chain rule follows ms3 as cited, and the test uses ms3's docstring examples. a8 is
  unchanged, because RomanText targets are single links until K1-4. The side figures are declared and measured in
  `figures/K1-2.md`: DLC ALL `root_agree_pct` 66.5479 → 66.7952 and `scored_dur` unchanged, within the predicted
  ±0.5 points. The committed records left stale are listed there.
- **224413b796 (K2-1).** The overlap refactor keeps the old skip rules: the old `ds < 0 or de <= ds` skip becomes a
  `(0, 0)` span, which `_largest_overlap` skips, and zero-length spans never won before. No consumer parses the changed
  labels or reads `bass_not_root` outside compare_analyses (`git grep`). See point 6 on `inject_m21_rn`.
- **0a99acab9c (K2-2).** The side figure is declared and measured in `figures/K2-2.md`. `chord_agree_rn_differs`
  moves 0 → 745 and `chord_agree_key_differs` 5784 → 5039 on each preset; full, near, disagree and unaligned are
  unchanged. One edge case changed: two empty keys used to match, and now match nothing. This is stated in the
  docstring.
- **4d41004edc (K2-3).** The side figure is declared and measured in `figures/K2-3.md`: Maj→Dom7 18 → 16 and Maj→Maj7
  4 → 6. Neither key_disagree nor quality_disagree moves, consistent with a8 identical. The stale committed
  `count_inventory.json` quality tokens are listed. See point 7.
- **bebe1e3161 (K2-4, H-7.9-40).** A #6 refactor. In `dcml_direct_summarize`, a `dcml_disagree` row with
  `ours=None` used to raise and is now skipped. The docstring says that row cannot occur. See point 8 (no prediction).
- **9f15aa24fc (K3-1).** The version pin is enforced in `process_chorale` and `run_batch`, the two functions
  `run_validation.py` calls directly. The removed `_QUALITY_MAP` entries are unreachable under 9.9.1, by K3's reading
  of the installed source, which I did not re-read. Under `--allow-version-mismatch` with another music21, a
  "half-diminished" reading would now be written "Unknown"; that case is a re-baseline by definition. H-7.13-6 is
  rightly held.
- **5d4b8b9c29 (K3-2).** Verdicts right. F-7.7-10 is rightly held: `test_metric_scripts.py:519,545` pin
  `TOTAL genuine BIR=false: 1`. See point 1 for the import choice.
- **fc1930a077 (K3-3).** The three-way counts are unchanged (joint 845 = 205/640; legacy 111 = 48/63). What moves in
  the tool's own sections is declared and measured in `figures/K3-3.md`; on the legacy corpus, "Has clean triad/7th
  alt" goes 48 → 47 and should-have-fired 34 → 33. No committed record holds those sections. The `BUILD_AND_TEST.md`
  line quoting the old wording is listed. See point 10.
- **290a872f7f (K3-4, F-7.6-9).** `git grep` finds no reader of `compare_gatej` in `src/` or `tools/` outside
  `tools/audit/`. Its two baselines stay as committed records with no reader (H-7.6-58 held).

### Points to record (none calls for a revert)

1. **K3-2's import of `MANIFEST_NAME` and `ARM_*` from `run_bach_preset`, against #6 and the stale comment.**
   - *The direction is right under #6:* `run_bach_preset` writes the manifest, and its corollary says a derived fact is
     published once by its producer and read by its consumers. `MANIFEST_SCHEMA_WITH_ARM` stays a separate literal 2,
     with the comment corrected so that it is not tied to the writer's `MANIFEST_SCHEMA`. That is exactly H-7.7-33's
     point.
   - *No cycle:* `run_bach_preset` imports `compare_analyses` but not characterise_bir_false.
   - *Side effect:* a8, the gate instrument, now imports `run_bach_preset` (the corpus writer) through
     characterise_bir_false at load. No figure moves (a8 identical), but a future edit to `run_bach_preset` (K7's file)
     can now break the gate's import. Act 4 step 7's wrapper needs no new path constant, because the imported names
     are literals.
   - *The stale comment is still at HEAD:* `tools/run_bach_preset.py:39` reads "Kept in sync with
     characterise_bir_false.MANIFEST_NAME." Since 5d4b8b9c29 nothing is kept in sync; the reader imports the value.
     `run_bach_preset.py` is K7's file and was not touched in run 6 (`git log f2a87b67e1..HEAD -- tools/run_bach_preset.py`
     is empty). Its line 78, "The manifest schema that carries the arm.", blurs the same writer-schema versus
     first-arm-schema distinction that H-7.7-33 drew.
   - *#6 is not complete outside K3's row:* the manifest name is still a literal in
     `tools/joint_estimator/adoption_measure.py:72` (`MANIFEST_NAME = "corpus_manifest.json"`), `calibration_fit.py:70`,
     `classify_key_disagreement.py:798` and `measure_joint_probe.py:532`.
   - *Follows:* an open-items line (Cowork's), or a row for the next run: correct `run_bach_preset.py:39` and `:78`, and
     route the four remaining literals to `run_bach_preset.MANIFEST_NAME`.
2. **Two pairs of holds point at each other, so no piece can close either row alone.**
   - H-7.2-1 (K8) says the cell iterator must first be published in `compare_rn` (K2's file). H-7.10-41 (K2) says
     routing a8 and the mode probe to it lies outside K2's files.
   - H-7.2-2 (K8) says the per-region BIR=false gate must first be published in characterise_bir_false (K3's file).
     H-7.7-36 (K3) says the copy is in a8 (K8's file).
   - Each hold is right within its own piece's files. The fix needs one patch spanning two pieces' files: compare_rn +
     a8 + the mode probe, and characterise_bir_false + a8 + analyze_inversion_errors.
   - *Follows:* the report names these four rows as one cross-piece item for a later run, rather than four independent
     holds.
3. **H-7.11-37 (K1, `fixed`) is fixed only in part.** The hit says that *any* line beginning with `m` that does not
   match `m<digits>[varK]<space>` is dropped with no count, and gives measure-range lines as one example. K1-1 refuses
   measure-range lines, but `parse_rntxt_file` still `continue`s silently on every other non-matching `m` line.
   *Follows:* mark it "fixed in part"; the remainder is a count or message on the remaining drop.
4. **H-7.9-21 (K2, `fixed` by docstring) is documented, not fixed, and the role K2 left open is a live defect.**
   - K1-1 established (F-7.11-8) that a TSV region's `beat` is 1 + `mn_onset` in *whole notes*.
     `compare_analyses._dcml_tick_for` computes `(beat - 1) * tpb`, where `tpb` is ticks per *quarter*. So a DCML TSV
     row with both quarterbeats cells empty (no `abs_tick`) is placed at a quarter of its true offset within the
     measure. The new docstring says the unit "is not re-derived" there.
   - Its fire-rate on the DCML tables is not established.
   - *Follows:* the H-7.9-21 verdict reads `held` beside H-7.9-22, or `fixed in part (documented)`. The TSV case is a
     finding to record and to count, cheaply (#5), as the number of TSV rows with both quarterbeats columns empty.
5. **K1-1, H-7.11-28: the fix drops a marker whose tick is readable.** A marker's `abs_tick` comes from
   `quarterbeats`, not from `mn`. Before, an unreadable `mn` placed the marker at measure 0 with its correct tick; now
   the marker is left out of the cadence and phrase sets. The skip is recorded, but the ground-truth marker is lost
   (#12), and the L6 oracle's tick set changes. This is arguably a counting change of the kind rule 7 gives to N. It
   fires on no row of the data (K1's census: 0), so no figure moves. *Follows:* note it for the user. The alternative
   (keep the marker with no measure number, and record it) is the one the row's wording ("misplaced") asks for.
6. **K2-1, H-7.11-50: `inject_m21_rn.py` now needs music21.** It imports `music21_batch`, which runs `import music21`
   at load and `sys.exit(1)` if music21 is missing. Before, `inject_m21_rn` did not import music21. *Follows:* note
   it. `dcml_parser.TICKS_PER_QUARTER`, which the hit names as a copy of the same value, carries no such dependency;
   whether `test_cross_language_constants.py` checks that copy was not checked here.
7. **K2-3 rests on a reading K2 itself calls open.** `extract_quality` now reads `M`/`maj` before any seventh figure
   (`maj6/5`, `maj2`, `M65`) as the major seventh, on the RomanText side too. Yet K2's `lines.csv` (F-7.9-2) and
   `K2/m21check.txt` record that music21 9.9.1, the reader the When in Rome guide names, does *not* read `M7`/`maj7`
   as a quality sign: `IVmaj7` in minor is read as the diatonic seventh. The moved side figure (Maj→Maj7 4 → 6 on the
   `--wir-bach` quality table) depends on that reading. This is not a gate figure, and the change makes `maj6/5`
   consistent with how `maj7` was already read. *Follows:* the premise belongs in the M-S23 label-reader question K2
   holds, and the side figure should be read with it (#18).
8. **K2-4 (bebe1e3161) has no prediction (#17b).** `lines.csv` says the patch was added after `prediction.md`. It is a
   figure-neutral #6 refactor, proved by the unchanged suite and a8. *Follows:* a departure for §7 of the report.
   Also, the prediction's "K2-4" is the held K2-5, so prediction and patch names differ.
9. **K8-5 leaves the same silent fold on the score fingerprint.** At a8 lines 448 to 451 (HEAD),
   `Path(placement["score"]).read_bytes()` still folds an OSError into `b""` for `wir_score_sha256` and
   `wir_score_sha256_by_stem`. This is the exact shape H-7.2-10 fixed for the When in Rome file. The code came with
   run 5 (OI-390), after the audit's freeze, so it has no worklist row. *Follows:* a new finding (DT-23, K8's file) to
   record. The analogous fix would end the run naming the stem and the score.
10. **K3-3 widens a #6 duplicate that is held.** `_infer_quality` is copied into `analyze_bir_true_iter19.py:95`
    (H-7.2-11, held: no piece's file). K3-3 rewrote the original, so the two copies now give different readings
    (`mMaj7`, `sus`, `+`, `7#5`, `5`, 9/11/13). *Follows:* the report should say the duplicate now diverges, not merely
    exists.
11. **K1-2's declared side figures that were not measured.** `figures/K1-2.md` lists `compare_l6_oracle.py`'s key
    track and the `run_*_validation` figures as moving but "not measured (no runnable inputs in this run)". K1 names
    no committed record of either, so act 4 step 3, which covers *recorded* figures, does not strictly apply. They
    are moved figures with no before-and-after. *Follows:* list them in the report as unmeasured moved figures.
12. **Notes in `lines.csv` that cite held patches as done.** K1 F-7.11-5 and F-7.17-7 ("fixed in K1-3"). K2 F-7.2-4
    and F-7.10-7 ("K2-5 makes …"). K8 F-7.2-7 is correct: it names K8-6 as the user's. *Follows:* in act 6, rewrite
    the notes with the patch's held status.
13. **Not checked by me.** I did not re-run a8 myself; I relied on the session's per-commit `a8_cmp.txt`. I did not
    check music21's own `Cad64` reading in a minor key against K1-1's `I64`; it fires on no chorale. I did not open
    the music21 source behind K3-1's `Chord.quality` premise.

## Verdict tally for the 127 rows

All other `lines.csv` verdicts checked are right as written. That covers the already-fixed commits and the hold
reasons (D2 / rule 7, pinned tests, another piece's or no piece's file, committed records). Corrections: four rows
from `fixed` to `held` (first-kind points 1 to 4). Two rows better read as fixed in part: H-7.11-37 and H-7.9-21
(points 3 and 4).
