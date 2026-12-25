# V2: review of run 11's commits and the held patch

Reviewed: 0eb0e48ee3, e781d46af9, 4727bdac3b, 4f356ed9b6, f14f41c282, 79938d7c9e, held U-1. Report: `act9/report.md` as it stood on
2026-12-25 (line numbers move while it is edited). Nothing in C:/s/MS was changed.

## A. First-kind points

### A1. Report section 3, "Parity" (lines 92-95): the claim does not hold for the committed code

The report says 0 of 22,752 spans differ and "There is no accepted difference." The parity ran on a second build, `C:/b11/Pu`,
which has the held patch U-1 on both sides. The brief ordered that (instruction, brief P, item 4). But the report does not say
it. Its header (lines 21-22) says only that M's and act 7's figures were measured on held code. `P_parity.txt`,
`P_parity_session.txt`, `P_findings.md` section 2 and the message of e781d46af9 do not say it either.

**On HEAD, passage readings do differ from the whole score's.** I compared the study tool's product mode (passage facts) with its
growth mode (whole-score facts, cut), 1-bar steps, stop test A, step by step. Same requests on HEAD and on M's build (HEAD + U-1):

| score (bars selected) | steps compared | differ, HEAD | differ, with U-1 |
|---|---|---|---|
| Grieg op. 65 no. 6 (64-71) | 21 | 2 | 0 |
| BWV 809 Prelude (50, 52-56, 62-65) | 32 | 4 | 0 |
| Grieg op. 43 no. 5 (26-36) | 33 | 6 | 6 |

- BWV 809, bar 54, beat 3: passage "i6", whole score "V". Bar 64, beat 2: passage "vi", whole score "viio6/5/iii".
- op. 65 no. 6, bar 64: passage "V", whole score "iii" (both in D major).
- op. 43 no. 5 differs equally in both builds, so unison order is not its cause. The growth mode still gives the opening prior to every
  span, which would explain it. I did not separate that cause further.

Cause: `std::sort` with ties at `src/composing/analysis/joint/jointfactadapter.cpp:582` and `:598`. The order of tied notes depends on
how many notes are sorted, so a passage and the whole score can order a unison pair differently. The first two scores were chosen
because U-1 is known to change them. The rate over all scores was not measured.

**A second difference is missing from the report.** On a score whose first or last bar is silent, a growth now needs the step that
takes in that bar before it reports the end reached. The code before did not. `P_findings.md` section 2 says "The kind is real",
and `joint_passage_facts_tests.cpp:256` (`ThePickupAndTheSilentLastBar`) pins it. The brief names it as a difference to list.

**What to write:** the parity was measured with U-1 on both sides; on the committed code, unison notes can still make a passage read
differently until U-1 lands; silent outer bars are an accepted difference. This also bears on the user's choice about U-1 (section 9.4):
without it, the committed passage reading is not always the whole-score reading of the same span.
P-1 itself is not wrong by its brief.

### A2. Commit 4f356ed9b6 (with 4727bdac3b): the study tool's reuse key omits a fact the decode reads

`tools/batch_analyze.cpp:6359-6364`. With `"reuseAnalyses": true`, a stored analysis is found by first event start, last event end,
`reachesStart` and `reachesEnd`. Since O-1 the decode also depends on `startsInFirstMeasure`
(`jointnotationproducer.cpp:87`, set at `jointfactadapter.cpp:511`). Two spans can have the same key and differ in it: one starts in a
silence inside bar 1, the other at bar 2. The second then gets the first one's reading.

**Shown on HEAD** with made-up scores (`V2/craft.py`; bar 1 a quarter note and rests, sounding-set step 1). C minor signature, C major
and G major chords in bar 2, selection 1920-3840, step 0: with reuse, "V" in C minor; fresh, "I, V" in C major. 3 of 5 made-up scores
gave a wrong step. The final answers were the same in all 5.

**Reach:** only the study tool with reuse on. The product path (`produceBoundedNotationRecord`) does not use it. M's queue used reuse
for every growth (`M/scripts/make_jobs.py`). I scanned M's 3,971 output files: 3 key collisions, in 3 files (Corelli op. 4 no. 10a, rounds
1 and 2; Beethoven op. 127 iii, round 2). I ran these three requests again with and without reuse, at a limit of 8 bars: every line
was equal. **So I found no effect on M's figures.**

**Fix:** add `facts.startsInFirstMeasure` to the key, with a test. Until then, name it in the report as a known fault of the tool.

## B. Other points

1. Report line 11, "No analysis output moved": true for whole-score output only. O-1 changes passage readings (section 4 gives 39 % of
   the chorale selections). Write "No whole-score output moved".
2. Section 2, "P's guard test fails at every place on its list": true, but three of its cases pass on the code before (`TheFixture`,
   `NothingOfTheWholeScore...`, `AWholeScoreRequest...`). They are controls; `P_findings.md` says so and the report does not.
3. Section 2 does not mention that `JointPassageRecordTests.ARangesRecordHears...` also fails on the code before. It is evidence for the
   held-notes fix.
4. A click on a note of measure 0 that is read as measure 0 gives an empty reading. The behavior is older than this run
   (`jointfactadapter.cpp`, the erase of `n.measure == 0`); it matters once clicks are wired in.
5. The gate policy says "2026-12-24"; the commit is from 2026-12-25 00:22 local time. Trivial.

## C. The questions

1. **Only what it should?** Yes. I read each diff whole. A2 is an omission.
2. **Do the behavior tests fail before?** Yes, by the stored runs: P's guard at 12 C++ places and the 2 Python places; O's in 3 of 4; G's two
   files. The exemptions (Z's tests, `joint_passage_facts_tests.cpp`) are true: they call new functions. U's test fails before.
3. **Pinned tests:** each change is allowed by its brief and correct. The table is complete.
4. **Outputs:** my own comparison of P0, P1, O1 and Z1 with the baselines: joint 705 of 705, legacy 705 of 705 (only the manifests' run
   fields differ), dumps 20 of 20, a8 16 of 16. I hashed all 17,644 `.ours.json` files again: all equal the start's. The re-baseline is
   right: the snapshot's 14 files are the previous commit's blobs (plus a note), the references equal `S/G/a8_G1`, and the figures match.
5. **Outside the abstract inference:** nothing changed after the landing in `src/notation/`, preferences, stored keys, menus or tuning.
6. **Edge cases:** pickups, split and long bars, meter changes, ties, silent outer bars, empty, inverted and outside ranges, and null scores:
   read in the code, no further bug found. Repeats: the code reads written measures; I ran no case.
7. **The draft report:** sections 2, 4 and 8 are true but for B2 and B3. Section 3 needs A1. The six C++ places, "Its bounds", "One exception"
   and the `analyzeSectionFromRecord` item came in from V3 while I worked; I did not check them. Section 8 item 4 is true: `git diff` of M's
   build commit 935079acb5 against HEAD shows only U-1 in `src/` and the tool.

**U-1 (held):** the patch does what `U-1.md` says, and holding it follows the brief. 540 + 4 + 65 = 609. The patch applies
cleanly to HEAD (`git apply --check`, exit 0).

## D. Runs I made

All with `--span-study`; each loads the score, and growth mode also builds the whole score's facts and may decode up to the whole
score. Wall seconds, HEAD / M's build, one at a time:

| score | product | growth (whole-score reference) |
|---|---|---|
| Grieg op. 43 no. 5 | 26.8 / 27.1 | 55.2 / 56.6 |
| Grieg op. 65 no. 6 | 7.9 / 8.0 | 72.6 / 80.0 |
| BWV 809 Prelude | 58.9 / 60.6 | 168.8 / 180.1 |

Reuse check, reuse / fresh: Corelli 3.0 / 3.4 and 3.1 / 3.4; Beethoven 14.8 / 23.5. Also ten runs on five 3-bar made-up scores (not timed).
Scripts: `V2/unison.py`, `un_cmp.py`, `craft.py`, `scan_reuse.py`, `reuse_run.py`, `cmpout.py`.
