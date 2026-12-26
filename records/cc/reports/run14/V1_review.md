<!-- Reviewer V1 of run 14, report as returned; model output, read at 1a3ad01a5e before the final proof ended -->

**V1 review, run 14: no blocking finding**

I found no change of behavior a user can see in tuning, display, the written chord track or preferences beyond the ruled and listed items. The code the joint-record path runs is equivalent wherever I compared it. I built and ran nothing, so everything below comes from reading, not testing.

## Findings

**1. Cosmetic: garbled comment.** `src/composing/analysis/vocabulary/harmonicvocabulary.h:53`, commit ea07b1fa1a (X-5).
- The text is "PAIRWISE MOTION — the which root motions between two neighboring chords are allowed is stated in…". The stray "the" should go.
- There is no runtime effect. Verified; still present at 1a3ad01a5e.

There are no other defects to report.

## Notes, no action needed
These follow from reading the code. None was observed in a running program.

- **Q, held key:** `KeyRepeatFilter` also ends "repeating" on a mouse press and on another key's first press. The brief does not list these two; the commit message does. Both only end the state earlier, which protects against a lost release.
- **Q, held key, real keyboard not verified:** the repair relies on Qt on Windows doing two things:
  - marking auto-repeat on `ShortcutOverride`;
  - delivering the final release of a key used as a shortcut.

  Q's tests use synthetic events. If that release never arrived, the harmonic text would stay absent until the next key press, mouse press or focus change. A one-minute hand check (hold an arrow key, let go) would settle it.
- **Q, held key, scope:** the state is application-wide, so a key held in any window suppresses harmonic text in every open score until it ends.
- **Q, display settings:** each of the 7 settings triggers its own refresh. Resetting several at once re-reads the selected note once per changed setting. This costs time only; the answer is the same.
- **X-3:** a user with a stored `useJointNotationRecord=false` moves to the present analysis. That is the ruled deletion; the default was already `true` (`composingconfiguration.cpp:188` at 17c8c41e3a).

## Does each commit do only what its brief says?

| Commit | Result |
|---|---|
| M 72427a4c28 | By its file list, only tests, test data, CMake lists and one tools test. `notatedmarks.cpp` is untouched and already knew allargando, calando, lentando, morendo and smorzando (lines 82–85). |
| P 80c82ddc4f | Tools and tests only. The behavior changes are the ones the commit message states: the joint arm is the default in `characterise_bir_false.py`, the blocker analysis is gone, and two battery gates are gone. |
| Q dca00881e5, 71459337be, d6d6b1dcaa | The three repairs read as correct: held key, changed display settings, tests' own settings. The test fixture uses a settings transaction that is rolled back, and `muse/framework/global/settings.cpp` writes nothing to disk while one is open. |
| Records 17c8c41e3a | Adds records only, in the part of the file list I saw. |
| X-1 | See the `batch_analyze` item below. |
| X-2 | File-level only; golden contents not read. |
| X-3 | Only the non-record branches went. The record branches keep the same calls and arguments. |
| X-4 | The new `kPedalTailWeight = 0.3` equals the old `pedalTailWeightMultiplier` default. The other joint, section and slicing edits are comments, includes and unread fields. Cadence logic is unchanged. |
| X-5 | Comments only in the kept file. |
| X-6 | `inferKeyMode` had no reader outside the preferences page. The preferences effects match `differences.md`. |
| X-7 | The note model's build logic is unchanged (one rename; uncalled functions removed). |
| X-9 | In kept analysis files, only comments and `tiePriority`. |

**Equivalence checks**
- **`batch_analyze`:** `writeJointInferenceJson`, `runJointInference` and `runSpanStudy` are identical before and after X once comments are stripped (checked by diff).
- **"(in area: …)" status text:** its removal is invisible, because the record path never filled that field.
- **Leftover callers:** a name search over `src` at 1a3ad01a5e found no live use of the main deleted functions and settings.
- **Files touched outside the module, tools and preferences:** only `BUILD_AND_TEST.md` and `notationcontextmenumodel.cpp` (include and comment only).

## Coverage
- **Read line by line:** the kept production diffs in `src/composing`, `src/notation`, `src/notationscene` and preferences, plus Q's production code and test fixture.
- **Read in part:**
  - M: four composing test files and the human-answers tests.
  - P: ten tools scripts; the rest by file list.
  - X-3: five test files.
  - `batch_analyze.cpp`: added lines, the new `main` and the three functions above. I did not compare the bodies of the five joint parity drivers.
- **Not read:**
  - contents of X-2's goldens;
  - most test-file diffs of X-4 to X-9;
  - `BUILD_AND_TEST.md` and `cc_layer3_keymode_baseline.py`;
  - the contents of the records commit, including O's cause report;
  - whether tests outside Q's fixtures restore their settings.
