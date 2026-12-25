# Deleting the old analysis (the legacy arm, OI-180): what depends on it, and when it can go

Read-only, at `348b9482ba` (run 11 is running, so nothing here is on the computer yet). **[read]** means read in the
code; **[inferred]** means concluded from what was read, not run.

## What "the old analysis" is

The program still contains the rule-based analysis that came before the joint estimator: the Pass-0 harmonic rhythm
(`analyzeHarmonicRhythm`), `analyzeSection`, the region analyzer, the key resolver (`resolveKeyAndModeRanked`) with
its mode priors, and the chord analyzer (`ChordAnalyzerFactory`/`analyzeChord`). Since the switch of 2026-07-27 the
joint estimator is the production analysis. The old one is kept behind an internal switch,
`composing/useJointNotationRecord` (default true, no UI), "compiled and dormant, awaiting deletion at the OI-180
map" (`composingconfiguration.cpp:183-188`) **[read]**. OI-180's sanctioned dual path "stays in force until the map
completes".

## 1. What still depends on it

**MuseScore, with the switch at its default:** the four bridges each branch on the switch: the note seam
(`notationcomposingbridge.cpp:858`), annotation (`:1635`), the chord track (`notationimplodebridge.cpp:1417`) and
region tuning (`notationtuningbridge.cpp:825`). With it on, each takes the record and returns; the old code below
runs only with the switch off **[read]**. Not behind the switch, and still old logic on the record's output: see
section 3.

**The batch tool's default mode is the old analysis.** Without `--joint-inference` the corpus run is the legacy arm
(`tools/batch_analyze.cpp:6909`; its comments call the legacy path dormant only in MuseScore) **[read]**. These run it
without the flag:
- six batch tool tests (`test_batch_analyze_B1`, `_B2_2`, `_B3`, `_reference_writers`, `_regressions`,
  `_span_product`; the last at least partly drives the span-study modes, which are joint) **[read: they don't pass the
  flag; which arm each exercises is inferred]**;
- the legacy dump command (`records/cc/reports/run9/R_legacy_dump.py`) and run 7's ten diagnostic dump flags, which
  write only on the legacy path (OI-432) **[read]**;
- `tools/stage5_fit_driver.py`, which runs the batch tool with `--param-override` and no `--joint-inference`. It fits
  the old analysis's parameters **[read: the command; inferred: it fits the legacy arm]**.
- `tools/theta_fit.py` reads `--dump-fullspine`, a legacy-path dump **[inferred from its header]**.

**Tests in MuseScore's suites:** the snapshot goldens set the switch on, so they pin the record arm
(`pipeline_snapshot_tests.cpp:925-939`) **[read]**. But each snapshot also stores the old layers, called directly
whatever the switch says: P1 `analyzeHarmonicRhythm` (`:372`, `:771`) and P4 `analyzeHarmonicContextLocallyAtTick`
(`:570`) **[read]**. Several notation tests switch the arm on and then "restore" it to off "before the rest of the
suite runs" (`notationtuning_tests.cpp:197-203`, and seven other places). So the suite's ambient arm is the old one,
and every notation test that doesn't set the switch exercises the old analysis **[read: the restores; inferred: the
ambient default in the test environment is off]**.

**Figures in current reports:**
- The gate and a8 are joint-arm: a8 checks the arm (`EXPECT_ARM_DEFAULT = ARM_JOINT`), and the stored corpora are
  joint **[read]**.
- The DCML grading, the span study (runs 9 and 10) and the settings figures are joint **[inferred from their tools
  passing `--joint-inference` or calling the joint producer]**.
- Legacy-arm figures appear only as unchanged-output proofs: run 9's and run 10's legacy dump proofs, the legacy
  corpus pass in the proof scheme (runs 7 to 11), and P1/P4 inside the snapshot goldens **[read]**.
- No current headline figure compares the two arms. The side-by-side grading OI-180 sanctioned (#15) is historical
  **[inferred: no report since the switch grades the legacy arm against humans]**.

## 2. Do the key and mode preferences (the Jazz button) reach anything shown?

**No, with the switch at its default.** The mode priors are read in two places only: `resolveKeyAndMode`
(`notationcomposingbridgehelpers.cpp:162`) and `analyzeHarmonicRhythm` (`notationharmonicrhythmbridge.cpp:92`). Both
are legacy, reached only on the switch-off branches. Of `analyzeHarmonicContextLocallyAtTick` (`:765`), the only
in-app caller is the legacy branch after the record's early return **[read]**. The joint code (`analysis/joint/`)
and the record adapter read no preference at all **[read: no matches]**. So the Jazz, Baroque and Default buttons
change nothing a user sees today **[inferred from the call graph; not run]**.

Preferences that do reach what is shown from the record are presentation thresholds, not presets:
`minimumDisplayDurationBeats` (annotation, `notationcomposingbridge.cpp:1614`), and `modeNameConfidenceThreshold`,
`minimumDisplayDurationBeats` and `minKeyStabilityBeats` (chord track, `notationimplodebridge.cpp:845-851`) **[read]**.

## 3. Logic in both arms, or shared, that mixes the two

These are not dormant. They run on the record's output with the switch on:
- **Cadence markers and pivot labels come from the old rule-based detectors.** `detectCadences` and
  `detectPivotChords` (`sectioncadencedetection.cpp`) run over the record's regions when Roman numerals are written
  (`notationcomposingbridge.cpp:1253`, `:1489`) and on the chord track (`notationimplodebridge.cpp:1318`) **[read]**.
  The joint estimator has its own cadence evidence. So the cadences a user sees are decided by a second, older
  inference, not by the analysis that chose the chords. This is the apples-and-oranges case Vincent describes
  **[inferred]**.
- **Key areas:** `groupKeyAreas` (the legacy section analyzer) groups the record's segments into key areas
  (`sectionrecordadapter.cpp:361`) **[read]**.
- **Key annotation stability:** `collectStableKeyAnnotationCandidates` filters which keys are written on the chord
  track, with the thresholds above **[read]**. Whether it was built for the legacy stream's holes is unchecked.
- **Tone views:** `weightedPcView` (the legacy region tone collector) gives the record's regions their tones
  (`sectionrecordadapter.cpp:355`), over a `NoteModel::build(sc)` of the whole score (`:327`) **[read]**. That is
  also a whole-score walk outside the bounded path, to add to OI-445.
- **The shared presentation formatter** for chord symbols and Roman numerals serves both arms (comments at
  `notationcomposingbridge.cpp:1357`) **[read: the comment; the formatter itself not traced]**.

Influence between the arms: they share the Layer-1 note model, the tone view and the formatters, so a change to one
of these moves both. With the switch on, the legacy arm's own decisions don't feed the record **[inferred]**.

## 4. The earliest safe place, and what must come first

**Harvest:** recorded as complete. The fix plan's opening says "legacy-only lines go when the legacy arm retires (its
harvest is complete, so OI-180 can be scheduled)" (`fix_plan_opening_2026_12_21.md:49-50`), and 161
retire-after-harvest lines wait on it **[read]**. The audit's close rolled the harvest up (13 candidates).

**Proposed place: one run directly before B3, or B3's own first piece.** B3 rewrites the same four bridges' record
branches to bounded requests. Deleting the switch and the legacy branches first means B3 is written once, against
one path, and its guard test covers one arm. It also means the "restore to off" test pattern can't hide legacy
behavior.

**What must come first, or be decided:**
1. **Section 3's shared pieces are inference, not dead code.** Deleting the legacy arm doesn't remove the cadence
   and pivot detectors, key-area grouping or key-annotation stability, because the record path calls them. Whether
   the cadence markers shown come from the joint estimator's own evidence or from the old detectors is a decision for
   Vincent. It is about inference, so it fits a surface. Until it is decided, those functions stay and the deletion
   covers only what the record path never calls.
2. **Goldens:** removing the P1/P4 layers from the snapshots changes every golden file's content, though not the
   record arm's part. Under the fix plan's rule that "a golden that moves goes to the user", that change is listed
   for Vincent with the deletion.
3. **The batch tool:** its default becomes the joint analysis (or `--joint-inference` becomes mandatory). The six
   tests and the scripts in section 1 move to the joint arm or go. The legacy dump command, the legacy corpus pass in
   the proof scheme, run 7's legacy-only diagnostic dumps (OI-432), `stage5_fit_driver.py` and `theta_fit.py` go with
   the arm.
4. **The preset buttons:** with the legacy key resolver gone, the mode-prior preferences and their buttons have
   nothing left to drive. Their removal is on the list Vincent approved at 00:41 ("sounds reasonable", (a)). The UI
   part still falls under the 20:16 rule, which that answer covers.
5. **No interaction with run 11:** run 11 touches only the joint path and the gate. The deletion can be planned now
   and written after run 11's report.

Not decided here: the deletion's own proof scheme. The proposal: the record arm's outputs unchanged (one joint corpus
pass, the snapshot goldens' record layers, the gate), and the guard test.

## Addition, 25 December (from the plan review)

Before the old analysis is deleted, two replacements must exist and be proved:
1. A new reader of fermatas, breaths, bar lines, tempo marks and key-signature changes (ruled 16 December, 16:35: the old one is replaced before the old analysis goes).
2. The chord track gets the present analysis's own notes instead of the note helper borrowed from the old analysis (`sectionrecordadapter.cpp:327,355`); shared parts such as `groupKeyAreas` move out.

The unused L4/L5 chain (about 13 files) is deleted with the old analysis, as the retirement map says (OI-284, ruled 3 August). Vincent sees the full list before anything is deleted.

OI-206 (no selection highlight, dead spacebar playback after the switch) says the old analysis must not be deleted while that fault is undiagnosed. Vincent's words of 25 December 09:16 replace the fallback; the fault itself is diagnosed in the same step, before the deletion lands.
