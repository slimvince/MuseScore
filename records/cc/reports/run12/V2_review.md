# V2: review of W-1, T-1, T-2 and R (run 12)

Commits: 831842380e (W-1), a8d1e7047b (T-1), 494176145a (T-2), 500b33c5b1 (R). Base 66aa303c01. Line numbers are at
500b33c5b1 unless said otherwise. Read only: nothing was built or run.

## FIRST-KIND POINTS

None.

## Other points

### Worth acting on

1. **T-1: the tools that ask for an old dump no longer work, and one passing test hides it.** `batch_analyze` now refuses
   every old option without `--legacy-analysis` (`tools/batch_analyze.cpp:7346`). These callers pass such an option and
   were not changed (found by searching the option names in `tools/*.py`; the call sites seen are quoted):
   `check_parity.py:105`, `classify_key_disagreement.py:214`, `measure_fanout.py:54`, `measure_joint_probe.py:162`,
   `compare_progressions_oracle.py:106,111`, `compare_l6_oracle.py:244`, `c1_gen_devbed.py:31`, `c1_gen_substrate.py:66,71`,
   `decode_chord_corpus.py:73-83`, `decode_keymode_corpus.py:72-82`, `survey_1pc_dominant_slices.py:91`,
   `audit/l3/measure_l3_firerate.py:64`, `refresh_divergence_20260424/corpus_sweep.py:71`,
   `stage5_2_2b_snapshot_preview.py:37`, `stage5_2_2d_surface.py:115`, and with `--param-override`:
   `stage5_fit_driver.py:364` and `run_dlc_baseline.py:102,108`.
   - They fail, they do not give wrong figures. But `run_dlc_baseline.py` sends stderr to DEVNULL (`_run_one`), so
     there the cause is not shown, only a count of failed movements.
   - `tools/tests/test_check_parity_launcher.py:55` pins `"--dump-regions notation"` with a replaced launcher. It
     passes while the real `check_parity.py` would be refused.
   - Not a broken rule: the brief tells T to change the tests and `run_bach_preset.py` and to list the scripts that call
     without a flag. The report should list this second group (now refused) too.

2. **T-1: `stage5_fit_driver.py` now mixes the two analyses.** `regen` passes no flag when there is no override, so its
   baseline is now the joint analysis, without a word; with an override it is refused. The fit it serves is of old-analysis
   constants. It should pass `--legacy-analysis` or be retired. `run_dlc_baseline.py` has the same split.

3. **T-1: `BUILD_AND_TEST.md` now says the opposite of the code.** Lines 27-46: the flag "is not optional", "defaults
   OFF", and without it the old pipeline runs; dumps may be run without a flag. Lines 214-272: the "legacy regen" commands
   have no flag, so they now write joint output into `tools/corpus/<preset>`. The next command, with
   `--expect-arm legacy`, would then be refused by the manifest check, so no wrong figure results.
   `docs/rules/gate_and_preset_policy.md:44` also calls `--joint-inference` opt-in. Rule 1 did not let T edit these; it
   needs a proposed open-items line (#10).

4. **R: a text that denies a slowing is published as a slowing.** `tempoWords` (`notatedmarks.cpp`) matches any word
   beginning with "rall", so "senza rallentare" (without slowing) gets `tempoChange = Rallentando`. R's own comparison
   has two such texts: Liszt at tick 486400 and Ravel, Jeux d'eau, at 157560 (`R/comparison.md`, extra items). The header
   says the field is "the written slowing or quickening, if one". R's file calls the word list "a choice, not measured",
   but does not name this fault. No reader exists yet, so nothing is affected now; correct it before step 4 uses it.

5. **R, the build order: acceptable as a stopgap, but the cause remains and can come back in the deletion run.**
   `joint/jointdecoder.cpp` uses `normalizePc` (:200, :298, :436-439), defined in `chord/analysisutils.h:69`, and does
   not get that header. The failed build log shows it (`error C3861`, lines 305-312). So:
   - Sources are grouped 12 at a time in list order, so adding or REMOVING any source before it can make it the first
     of a group again. The planned deletion of the old analysis removes many.
   - A build with `MUSE_COMPILE_USE_UNITY=OFF` should fail on this file (inferred, not run).
   - The fix is one include line. `joint/` was closed to R, so listing R's file last was the right choice within the
     rules, and the comment in `CMakeLists.txt` states the cause correctly. It needs an open-items line.

### Statements that are not true, or not quite

6. **T-2, `jointnotationrecord.h`, `RecordSegment::onsetPcs`:** "the pitch classes struck in its events (held notes not
   among them)". Not true for tied notes. The decode's notes are the written notes, tie continuations included
   (`jointfactadapter.cpp:570`, `n.tied`), and `Piece::prepare` (`jointdecoder.cpp`) leaves out only `measure == 0`. A note tied
   over into a segment therefore counts as struck. The value is the same as before; only the comment (and the commit's
   "struck pitch classes") is wrong. It should say "written note onsets, tie continuations included; the notes of an
   upbeat bar are not".

7. **W-1, commit message:** "the record path no longer includes sectionanalyzer.h" is true of the adapter
   (`sectionrecordadapter.cpp/.h`) only. `notationcomposingbridge.cpp:60` and `notationimplodebridge.cpp:61`, which are on
   the record path, still include it.

8. **R, `notatedmarks.h`:** the header calls the list "the positioned marks list, S-41". S-41's list holds only the marks
   that are NOT at a change point, beside flags per change point (S-39), and no mark is in both. R puts every mark in one
   list and has no such flags apart from ALL-SILENT. The header says the metric strength class is missing, but not
   this difference. The brief asked for one list, so the shape is allowed; the difference should be stated.

### Smaller

9. **T-1, `test_batch_analyze_span_study.py:102`:** the changed case "beside --dump-fullspine" now also passes
   `--legacy-analysis`, which `--span-study` refuses by itself (`batch_analyze.cpp:7323`). The case no longer tests
   `--dump-fullspine`. The change was not needed: the span-study refusal comes before the new one.
10. **T-1: the new `test_batch_analyze_default_arm.py` is not registered in `tools/CMakeLists.txt`**; only the regressions
    script is. That is the existing habit for these scripts, so it runs only when a session runs it.
11. **R: the guard test does not know the new read place.** `ReadPlace::MarkWalk` is not in `guardedPlaces()`
    (`joint_passage_guard_tests.cpp:122-131`). R's own test covers the reader alone. Add it when step 4 connects the reader.
12. **R: a line of zero length exactly at the end of the score is never listed**, not even by the whole-score call: `readLines`
    drops `tick >= m_end`. Read from the code; no case found in the comparison.
13. **T-2: the span study still loads the tables and decodes by itself** (`spanStudyDecode`), to time the three steps
    apart. Its comment says so, and the brief asked only for `runJointInference`. V3's subject.
14. **The 705-of-705 comparisons are not saved.** In `act4/` I found the outputs and logs but no file with the comparison's
    result; the figure stands only in the commit messages. The report should hold the comparison's output.

## The questions, commit by commit

| | only what it should | test fails before | pinned tests | outputs unchanged |
|---|---|---|---|---|
| W-1 | yes: the function body is identical (diffed) | no behavior change, none needed | none changed | yes, by the evidence below |
| T-1 | yes; also B3 and the span-study script, allowed as "any other test T finds" | yes, both | two removed, both named by the brief (checks 3 and 4); the others only gain the flag | yes |
| T-2 | yes: the fields the brief names | no behavior change, none needed | none changed | yes |
| R | yes; `note_model.h/.cpp` gain one read-record name, inside the folder the brief names | exempt: tests of a new API | none changed | yes; nothing in `src/` calls it |

- **Presentation, preferences, stored setting keys: no change.** The 25 files changed from the base to R hold no file
  under `src/notation`, no preference or settings file, and no golden.
- **T-1's tests before:** `T1_before_default_arm.txt` has 38 FAIL lines, among them the default's `analysisPath`
  'batch' instead of 'joint'. `T1_before_preset_arm.txt`: 5 tests, 3 failures and 2 errors; the test that
  `--joint-inference` is still accepted passes before, as it should.
- **T-2, why the output cannot differ (code):** the root, quality and key come from the same decode fields; symbol, numeral
  and bass role from the same functions on the same inputs. The old "skip a class not in the vocabulary" could never happen: the
  decoder itself dereferences that lookup when it builds the segment. `startsInFirstMeasure` is true for a whole score that has
  a measure, which equals the old default.
- **R's failed first proof:** its build log has the compile error and no link line. The valid proof's log has no error and
  links all four programs, and the composing count rises from 1230 to 1240, so the new code did run.
- **R's committed source is the source R compared:** every file but `CMakeLists.txt` has the same blob in `R-1.patch` and in the commit.

## What I checked and how

- All four diffs, whole, with `git show`; the W-1 function body by diff between the two commits.
- The code around them at 500b33c5b1: the record assembly, the producer, the decoder's backtrack, the fact adapter, the
  slicer, the old marks reader, `SpannerMap`, the option parsing and refusals, the guard test.
- S-39 to S-43 and S-52 to S-54 of the derivation, against R's header and code.
- Logs of the four valid proofs: suite counts (1230 / 73+4 / 13+1, then 1240 for R), every suite script exit 0, robust
  stop PASS with +0 / -0 in all four, no failed step in any build log. Dump log: R only (20 of 20 ran).
- Outputs byte for byte, a sample only: 7 chorales (bwv227.7, 10.7, 245.37, 383, 40.8, 320, 412) in the 9 output folders of
  the four proofs, 63 comparisons with the start baselines, all equal.

## Not checked

- The other 698 outputs per folder, `corpus_manifest.json`, the 20 dumps' content, and that the a8 files are byte-identical.
- The old helper's `buildPedalWindowIndex`; R's figures against it are taken from `R/comparison.md`.
- T's own notes (no file of them found), so I cannot say whether points 1 and 2 are already listed there.

## To run later

1. The full comparison. It prints only differences; the manifest and report files may differ, `*.ours.json` may not
   (line endings may need CRLF to LF first):
   `S=C:/Users/vince/AppData/Local/Temp/claude/s/470883766499/scratchpad; for p in W-1 T-1 T-2 R-1; do diff -rq $S/F/start/joint $S/act4/$p/joint; diff -rq $S/F/start_legacy $S/act4/$p/legacy; done; diff -rq $S/F/start/joint $S/act4/T-1/joint_noflag`
2. Point 1, one refused caller's command (expect exit 1 and "belongs to the old analysis"):
   `C:/s/MS/ninja_build_rel/batch_analyze.exe C:/s/MS/tools/corpus/bwv227.7.xml <scratchpad>/V2/x.json --preset Standard --dump-regions notation; echo "exit:$?"`
3. Point 5: configure a scratch build folder with `-DMUSE_COMPILE_USE_UNITY=OFF` and build the target `composing_analysis`; expect
   `jointdecoder.cpp` to fail on `normalizePc`.
