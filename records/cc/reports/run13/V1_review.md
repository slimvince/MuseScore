# V1: the commits of run 13 (156dba4134 .. af57ada27c)

Line numbers are at af57ada27c. No build was made. No commit needs a revert.

## First kind

1. **9054e612f0 (S) leaves comments that its own change made false. Small repair (comments only).**
   The status bar now calls `produceBoundedNotationRecord` and reads the four stored settings, but these still say otherwise:
   - `src/composing/analysis/joint/jointboundedspan.h:53`: "The notation bridges do not use the loop yet; its caller so far is --span-study's "product" mode." S edited this header.
   - `src/composing/analysis/CMakeLists.txt:414`: "no caller in src/ yet". K's 988697d2be and the marks patch 6b51c75e5d edited this file later and left it.
   - `src/composing/icomposinganalysisconfiguration.h:157-158`: "nothing reads these settings yet", and "placeholders until the user has chosen them".
   - `src/composing/composingconfiguration.cpp:194`: "the user has not chosen them yet"; the constant's own comment now says they were ruled on 2026-12-25.
   - `src/notation/internal/notationcomposingbridge.cpp:826` and `notationcomposingbridge.h:153`: `analyzeHarmonicContextAtTick` is called the production status-bar path; with the joint record on (the default) it no longer is.
   The two configuration files are outside S's file list, so their repair needs the coordinator's yes.

## Second kind

2. **S: the status bar can show an old text after a preference change.** `notationaccessibility.cpp:226-236` reads again only when the selected note differs or the score changed (`:82-83`). Nothing there listens to the configuration. Before S, every later notification read the note again. So, after switching the key or the numerals on or off, the same selected note keeps its old text until another note is selected or the score is edited. Established by reading; no test covers it. To settle: a test that selects a note, changes `showKeyModeInStatusBar`, sends `notationChanged`, and compares the text. The brief's "read once" leads to this; repair it or state it in the report.

3. **Two tests pass on the code before, so they are not evidence for the change.**
   - W2, `TheChordTrackWritesWhatSounds`: passes on the start commit (`W2/before3_notation_tests.txt`), fails on run 12's held W-2 (`W2/held_notation_tests.txt`). It guards against that patch's fault.
   - S, Pin 3 `StatusBarRendersRecordCommittedSymbol`: passes before (`changed_tests_before.txt`); on its fixture the passage's symbols and the whole score's agree. The new status-bar tests do distinguish them.
   The report should not count these two as failing before.

4. **K: two scripts now stop and are named nowhere.** `tools/stage5_2_2c_sweep.py:56-58` and `tools/stage5_2_2d_sweep.py` measure `tools/corpus`, which holds joint output, through `stage5_fit_driver.measure`, which now expects the old analysis. They refuse; they give no wrong figure. Read, not run.
   `tools/refresh_divergence_20260424/corpus_sweep.py:70` is in run 12's section 7 and still lacks the flag. K's `prediction.md` item 10 explains it (its modes no longer exist), but the commit message does not.

5. **K: `run_dlc_baseline.py` now deletes earlier `*.ours.json` in its output folder**, also with `--limit`. Its docstring says so; the folder is ignored by git.

6. **W2 alone built a second note model per request** (through `readNotatedMarks`), against its message's "the one note model". 6b51c75e5d repaired it. History only.

7. **G: the source scan does not see `first()`, `next()`, `last()` or `segments()`.** A new walk written with only these is not found by the scan. Mutant 11 (a raw walk) was caught by the scan, so this concerns the pattern's reach only. The commit's subject ("fails on any read outside its bound, wherever it comes from") is therefore wider than the test. State the limit in the report.

## Checked, nothing found

- **Scope:** W2, S, K, G and the marks patch stay within their briefs plus the coordinator's decisions.
- **Other tests fail before:** W2's section test and its two pedal tone tests (by mutant; the other 8 tone tests pass there); S's 7 status-bar tests and `SomethingShownDecodesAsBefore`; K's denied-slowing, launcher and old-analysis-caller tests; the marks reader's range test. G: 16 mutants caught (15 in `summary.txt`, number 11 in `m11_composing.txt`), the control passes.
- **Pinned tests:** S changed only the two its brief names; `notationimplode_tests.cpp` is untouched. W2's change to `section_record_adapter_tests.cpp` is in a file of W-2.patch and is stricter. `joint_span_tests.cpp` gains a test.
- **Defaults:** only the limit, 32 to 16. No setting key, preference page, tuning or presentation file is touched.
- **Proof logs:** all five say suite exit 0, FAILED [], ALL EQUAL over 51 files.
- **W2's figures:** recounted 49,520 NOTE lines over two modes = 24,760, and 33,220 = 16,610 on the 38 scores; before and after are byte-identical. In 9,632 of 10,441 regions the tones differ, only in weight or bass mark, never in pitch or spelling. The chord track's voicing reads only the pitch.
- **K's scripts:** every option they pass exists, and every old-only option comes with the flag. None is broken by its edit.
