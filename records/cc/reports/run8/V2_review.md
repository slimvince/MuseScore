# V2: review of run 8's commits (T-1, T-2, B-1, D-1) and of S-1's hold

Reviewer V2, act 8. Prediction: `<scratchpad>/V2/prediction.md`, written before anything was read.
What I did: I read each commit whole with `git -C C:/s/MS show <hash>` and checked every claim against
the code at HEAD `f63b6de37a` (`git grep`, Read). I read the line files of act 4
(`<scratchpad>/C/<patch>/`, `C_S-1_run.txt`, `C/final_*`), the start lines (`G0/start_lines.md`),
B's, D's and S's outputs, and `held/S-1.md`. I wrote nothing outside `<scratchpad>/V2/`, built
nothing and ran no analysis process. HEAD equals `origin/master` (`f63b6de37a91f1e2…`, both refs).

## First-kind points

**None.** No commit changes something it should not. No commit changes an analysis output, a
golden, a pinned test value or an a8 figure. Every behavior test fails on the code before. S's flag
is off by default, and the tool's output does not change without it. Holding S-1 was right, and its
hold record is accurate in every statement I checked. No revert is called for.

## The checks, per commit

### T-1 `8e909cdca4` (texts)
- **Paths:** `BUILD_AND_TEST.md`, `src/composing/analysis/joint/jointrender.h` (exactly two comment
  lines: 2 removed, 2 added) and `tools/theta_fit.py` (docstrings only). All three are in T's heading.
  The `src/` change is within rule 1's exception. The subject prefix is `fix (run 8, T): `.
- **`jointrender.h:49-50`** now says what `jointrender.cpp:33-37` says (H-7.1-14): the quality string
  is graded by `compare_analyses`, not by `compare_rn` or a8.
- **`theta_fit.py`:** I checked each of the three corrected statements (run 7 report §9, line 306)
  against the code.
  - The four `--param-override` names are registered at `batch_analyze.cpp:3414-3417`, and the help
    text (`:2076-2081`) says they act on the `--dump-fullspine` dump only.
  - `--fullspine-fire-trace` writes `l5ReresolvedAfterFire`, `l5ChangedByFire`, the three
    `l5NoOverride*` fields, `l5OverrideBar`, `reresolvedAfterFireUnits` and `changedByFireUnits`
    (`:3836-3837`, `:4004-4011`). Per modulation it writes `overrideTested` … `overrideSlicesReread`,
    `overrideIncumbentConfidence` among them (`:3911-3916`).
  - The new text keeps "this tool does not read them yet (OI-424)". The tool's behavior is not
    changed, as the brief asked.
- **`BUILD_AND_TEST.md`:**
  - Gate block (C) in `docs/rules/gate_and_preset_policy.md:479-482` does carry the two pairs
    without `--expect-arm`.
  - `characterise_bir_false.py:432-433` has the default `legacy`, so the corrected sentence is true.
- **Proof:** the suite equals the start lines (`C/T-1/suite_lines.txt`: no difference against
  `G0/suite_start`). a8 is 16/16 equal (`C/T-1/a8_cmp.txt`).

### T-2 `98612d62b1` (OI-409's remainder)
- **Paths:** 9 files. Each is one of the files in T's heading, `tools/audit/corpus_arm_stamp.py`
  included.
- **Completeness:** I ran `git grep -E "cbf\.(ARM_|MANIFEST_)"` over all of `tools/` (`tools/audit/`
  included) and it finds nothing.
  - No other alias reads the names: the only other `import characterise_bir_false` is a string in
    `tools/tests/test_run_bach_preset_report.py:114`. That test asserts the re-export is the same
    object (`:124`), which is intended.
  - `run_bach_preset.py:44,78-81` defines `MANIFEST_NAME`, `ARM_JOINT`, `ARM_LEGACY`, `ARM_MIXED`
    and `ARM_UNKNOWN`. `characterise_bir_false.py:47-48` re-imports them from there.
  - `corpus_arm_stamp.py` already imported `rbp` (`:68`).
  - `mode_grading_adjudication_probe.py` dropped `import … as cbf`, and nothing in it still uses
    `cbf`. The tests that patch `a8.cbf`, `c1.cbf` and `cf.cbf` keep working: those modules still
    import `cbf` for `validate_corpus_dir`.
- **No pinned value changed.** Three test expressions follow the new import
  (`c1.rbp.ARM_JOINT`, `cf.rbp.ARM_JOINT`, `rbp.MANIFEST_NAME`).
- **Proof:** the suite is equal (503 tests OK), a8 is 16/16 equal, and
  `corpus_arm_stamp.py --establish --check` re-derives the committed establishment JSON byte for
  byte (`C/T-2/establish.txt`). `--check` only compares and writes nothing (`corpus_arm_stamp.py:579-588`).

### B-1 `2efc3a0315` (B2-2 re-made)
- **Paths:** `tools/batch_analyze.cpp` and the new `tools/test_batch_analyze_B2_2.py`, which B's
  heading names. Nothing in `src/`.
- **D-003:** the diff adds no read of `presetName`, `keyPrefs`, `chordPrefs`, `kWStepIn` or any other
  preset-set global.
- **F-7.4-1:**
  - Every `break` after a first violation is removed. For an inverted tie span the `break` becomes a
    `continue`, which correctly skips that note's endpoint check.
  - `violationCount` and a `checks` list are added.
  - The B8 attribution (covering-empty/front/back/contiguous and positive-width; null elsewhere)
    matches the adjudication's text (`adjudication_bundle47_2026_12_20.csv:132`) and
    `FRAMEWORK.md:1399`.
  - `empty-domain` and `covering-empty` both exist as invariants (`batch_analyze.cpp:2483`, `:2519`).
- **H-7.4-3:** an empty slice list over a domain of two or more boundaries is now recorded as a
  violation. Before, `front()` and `back()` were read on an empty vector, which is undefined behavior.
- **H-7.4-15:** `runVlDump` now drops the notes of excluded staves. This is the same pattern
  `:3508` uses (`excludeStaves.count(static_cast<size_t>(ne->staff))`).
  - `buildVoiceLinearView(const NoteModel&)` is only `buildVoiceLinearView(model.notes())`
    (`voicelinearview.cpp:97-100`), so the overload switch is neutral.
  - Every output of the dump filters notes with `plays && visible && staffEligible`
    (`voicelinearview.cpp:37`). Dropping notes that are already ineligible therefore changes nothing.
    Only a staff that is excluded at tick 0 but eligible at a later onset changes, as `lines.csv` says.
- **Readers of the changed outputs:**
  - `validate_slices_corpus.py` reads only `ok` and, on failure, `violations`. `ok` keeps its truth
    value.
  - `compare_vl_parity.py` dumps and compares within one run.
  - No committed artifact holds a `--validate-slices` or `--dump-vl` output (`git ls-files`).
- **The test fails on the code before:** `C/B-1/test_before.txt` shows check 1 failing ("publishes no
  violationCount"). Check 2 failing on HEAD's start binary is B's own run
  (`<scratchpad>/B/head_check2.txt`: reduced lines on staves [0, 2]). Second-kind point 1 covers this.
- **Proof:**
  - Joint and legacy Baroque passes: 705/705 equal.
  - The seven dump passes on the 20 chorales: 41/41 equal each (`C/B-1/cmp_*.txt`, all `RESULT: EQUAL`).
  - a8 is 16/16 equal. The suite equals T-2's plus the new test.

### D-1 `f63b6de37a` (a grader of `.ours.json` against the DCML tables)
- **Paths:** two new files, both in D's heading. Nothing imports the tool, so it cannot move an
  output, a golden or an a8 figure (a8 is 16/16 equal).
- **The test fails before** with `ModuleNotFoundError` (`C/D-1/test_before.txt`). It passes after:
  the suite has 513 tests, 503 + 10.
- **#6:** every figure is a committed function's. These exist at HEAD: `score_regions`,
  `classify_pair`, `union_of_boundaries_cells`, `grid_score_regions`, `key_tonic_verdict`,
  `key_mode_verdict`, `discover_corpora` and `_find_tsv` (`compare_rn.py`); the direct and anchored
  summaries and `roots_agree` (`compare_analyses.py`); `_git_head_short`
  (`rerun_dcml_comparison.py:50`).
  - The whole-piece grid is checked against `grid_score_regions` on every piece, and a divergence
    raises.
  - The proof table (`C/D-1/proof_cmp.md`) has 478 rows, 477 equal. The one difference is cpe_bach:
    the committed tool gives `None` and D gives `0`, because no cpe_bach output has regions on the
    legacy arm. The commit message states this exactly.
- **The commit message's additivity claim is accurate.** The claim is "sums to the whole piece on the
  partition by measures".
  - The by-measures partition has 0 differences. The 4 differences in `C/D-1/proof_add.md` are all in
    the second partition (fixed 1,920-tick ranges from 0), and all in unscored duration only.
  - `D/findings.md` §3 M-c attributes them to annotation labels past our last tick. The module
    docstring excludes that case ("sums … over ranges that cover that span").
- Whether D's grader is established (E1/G1/G3) is V1's question, not reviewed here.

## S-1: the hold

- **Holding was right.** The patch's own new test exited 1 on the built patch
  (`C/S-1/suite/test_batch_analyze_span_study.txt`). Rule 5 makes "a test that fails" a STOP for the
  patch. Act 4 allows a remake only for a conflict, so committing or editing the patch in the session
  would have broken the instruction.
- **The record (`held/S-1.md`) is accurate in every statement I checked:**
  - +1,108 lines in `batch_analyze.cpp`: the hunks sum to 1+2+1+16+1038+3+7+21+19. The test file has
    299 lines.
  - The base is the landing: the patch's pre-image index `8f96a64196` is B-1's pre-image.
  - The traceback is the one in the suite file.
  - The cause:
    - `factFields` is written only in the facts header (patch line 1011-1012,
      `else if (req.mode == "facts")`).
    - `check_facts` reads it from the `header` argument, which is `check_measures`'s header
      (patch line 1453, and `main` passes `header` from `check_measures`).
    - `check_facts` calls `check_header(lines, "facts")` and discards the return value.
  - "Cases 1 to 7 passed": the traceback is in case 8, after cases 1 to 7 ran in order.
  - "The test on the code before failed at case 3": `C/S-1/test_before.txt` shows
    `unknown option '--span-study'` in `check_measures`. Cases 1 and 2 pass on the code before, as the
    test's docstring says.
  - Baroque 705/705 equal and a8 16/16 equal (`C_S-1_run.txt`).
  - The restore: `C/S-1/changed_restored.txt` lists neither path; its only `M` is
    `claude_md_finer_archive.json`. `C/S-1_restore/suite_lines.txt` has no difference from D-1's.
- **Off by default and unchanged without it (act 8's question), on the held patch.**
  - Every change in `main` is guarded by `!spanStudyRequestPath.empty()`. The patch adds only three
    includes, one help entry, one parser branch, the refusal block and the dispatch. Nothing
    outside the new functions runs without the flag.
  - Measured: the Baroque pass with the patched build equals the baseline (705/705). The test's
    case 1 passed on the built patch: a `--joint-inference` run without the flag equals the committed
    `bwv227.7.ours.json`.
  - No preset read: the patch has no `presetName`, `keyPrefs`, `chordPrefs` or `kWStepIn`.

## Second-kind points (recorded, no revert)

1. **B-1's test covers F-7.4-1's published form, not its behavior.**
   - On a correct slicer every count is 0. So "every violation listed, not only the first" (the removed
     `break`s) is checked only by reading the code. H-7.4-3 has no test at all; `lines.csv` says so,
     as run 7's verdict did.
   - Testing either would need a slicer that fails, i.e. fault injection in `src/`, which this run may
     not do.
   - The session's own before-run only reached check 1. Check 2's failure on HEAD rests on B's run
     (`B/head_check2.txt`), not on a run by the session.
2. **D-1's docstring overstates the range mode's exactness.**
   - It says that inside the range the cells "are the whole-piece grid's cells". But
     `union_of_boundaries_cells(ours_sub, dcml_sub)` recomputes `_dcml_time_spans` from `ours_sub`,
     whose measure anchors and `_infer_ticks_per_beat` can differ from the whole reading's
     (`compare_analyses.py:760-772`). So a label without `abs_tick` can be placed differently even
     with the same reading.
   - The docstring presents that limit only as an effect of "a different reading".
   - No figure is affected: 0 annotation rows lack `quarterbeats` on the 520 DCML pieces
     (`proof_add.md`), and the rn-fixture partition test passes. A later docstring fix would say
     "exact where `anchor_placed_rows` is 0".
3. **D-1's exit codes:** the docstring says exit 2 on a usage error. A range item naming a corpus or
   piece with no table raises `ValueError`, which is a traceback with exit 1. This is minor.
4. **D-1's `annotation_local_key`** repeats `compare_l6_oracle.gt_local_key_track`'s one resolution
   call (`_resolve_dcml_key(local, global, convention=CONVENTION_DCML)`) rather than sharing a helper.
   It is one line and `gt_local_key_track` works per file, so this is noted against #6, not a defect.
5. **Why S-1 was lost:** pieces do not build (rule 6), so S could never run its new C++ test after its
   own patch (`S/test_on_code_before.txt` is the before-run only).
   - This is the second run in a row in which a piece's new C++ test failed only after the session
     built it (run 7's B2-2).
   - A one-line defect in the test cost the run its central measurement: act 6's validation, pilot
     and study, and S's cost runs in act 7.
   - For the next instruction: a remake path when the only failure is in the piece's own new test,
     with the remade patch proved as new. This is a matter for the Cowork side, not a defect of this
     run.
6. **D's establishment run E1 (`D/E1_run.txt`) ran although act 6 is gated "once S's commit is pushed
   and built".** It is a sensible reading, since D's establishment does not depend on S. It belongs
   in the report's §8 as a departure.

## Against my prediction

- I predicted 0 or 1 first-kind points and found 0.
- P1 to P4 (the path lists) are verified.
- P5 (S-1 held for a test or test-before failure) is verified. The cause was a defect in the new test
  itself, not in the instrument.
- I gave about 0.4 to the hold record misstating something small. I found no misstatement.
