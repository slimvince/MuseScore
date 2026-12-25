# Fix plan (phase 5 of 5): additions of 2026-12-24 and 2026-12-25

Written 2026-12-25 by Cowork, after run 11 (`records/cc/reports/cc_report_fix_plan_run11_2026_12_24.md`). It holds the
items the user asked to have kept in the plan, and the plan facts found since run 10, so that none is lost. **The
groups are not restructured here:** the thread "Review the whole fix plan" is reviewing the whole plan (the user,
2026-12-25 10:44), and the plan is rewritten once, from its proposal. Each item names where it sits until then.
Rulings are quoted in the rulings log (`records/cowork/rulings/cowork_rulings_log.md`); the rest are proposals.

## 1. Whole-score work: what remains after run 11
- **Run 11 fixed the bounded path** (P-0, P-1: a passage request reads only its passage; guard test, failing at every
  site on the code before). Whole-score work is **not** removed: MuseScore's own actions still analyze the whole score
  until B3 (OI-445). Nobody reports the ban done until the guard test passes for every caller.
- **Early and explicit in the next run:** `analyzeSectionFromRecord` (`src/composing/analysis/section/sectionrecordadapter.cpp:310-327`)
  takes a passage and builds the whole score's notes (also the whole-score walk behind `weightedPcView`, :327). The
  inventory gave it to run 11, the piece's brief left it out (run 11 report §3, V3's F1). OI-445 names it.
- **The sounding-set step reads through a silence up to the limit** (run 11 report §3): bounded by the limit, so not
  whole-score work, but beyond the guard's allowed set (the span and one bar on each side). A defect to fix, with a
  guard case (OI-446).
- No other site of the inventory's Part 1A was left without a brief: the rest of Part 1 belongs to B3 (1B), the older
  analysis's deletion (1C) and the tests rewritten with B3 (1D).

## 2. The older analysis (the legacy arm, OI-180)
- The user, 2026-12-25 09:16: parallel paths have been forbidden for a long time. Its deletion comes **directly before
  B3 or as B3's first piece**, never at an open-ended later step. Plan, dependents and order:
  `records/cowork/fix_plan/legacy_arm_deletion_plan_2026_12_25.md`.
- **Not deleted with it:** the cadence markers, pivot labels and key areas MuseScore shows. Their source is decided:
  the section layer derives them over the record until the L3 build (the notation output contract, D-009, §3 table and
  §4.1); the target is the ratified L3 specification (L3-S7, S15, S16) and D-454, D-472; the order is D-266 and the
  ruling of 2026-12-19 09:22 (the L3 build after the L2 rebuild). The audit's cadence findings F-6-8, F-6-9, F-7-19,
  F-7-21 go to that build.
- **Tests that run the older analysis:** see `records/cowork/fix_plan/legacy_tests_and_interim_producers_2026_12_25.md`;
  the fixtures that reset the switch to off are a test defect (OI-451).

## 3. Presets (OI-444)
- The preset buttons in the preferences are presentation, so they are asked separately before they are touched (the
  user's rule of 2026-12-24 20:16). Read in the code: the mode priors they set reach only the older analysis, so with
  the new analysis on they change nothing shown. The question to put: remove the Jazz button and the preset choice,
  with saved Jazz settings mapped to the default, at the gate rewrite.
- The removal list (Jazz, and Baroque and Default as test axes) is carried out with the gate rewrite, after run 11,
  with three additions the user accepted on 2026-12-25 00:41: write down the musical ideas behind the Jazz values
  before they go; keep the scores now labelled jazz, without the label; do not give the Baroque and Default values an
  idiom name.

## 4. Which knowledge about a piece helps the inference (the user's idea of 2026-12-24 19:56; plan accepted 2026-12-25 00:41)
Source: `records/cowork/fix_plan/idioms_combined_account_2026_12_25.md` (the idiom thread's account, copied here). Four steps; the exact settings and scores go to the user before anything is
measured, and the user is asked before any trial version of the program is built (OI-453):
1. **See what moves:** turn each of the thirteen settings up and down on very different music; no human analyses
   needed. **After the group 3 refit.**
2. **Try hints at particular places** (a right hint, a wrong hint, the program's own guess). **After group 4.**
3. **See what improves** on music with human analyses, against one general set of values and against combining several
   analyses. **After group 4.**
4. **Only then look for groups** (idioms that matter when inferring), a setting chosen on one half of a piece and judged
   on the other. **After group 4.**
Before the group 3 refit: the beat strengths off common time (OI-248) and the split bars (OI-408) are fixed; the empty
analyses (OI-215, with OI-226, OI-227) come to the user as a decision on which answers may be considered, covering the
admission gates, the six-key limit (`kKeyPruneTopK`) and the four-moment limit (`seg_cap` 4).

## 5. Spelling (the user, 2026-12-25 09:05 and 09:06)
- **Wanted:** sooner or later we must find misspelled notes (enharmonically right, spelled wrong); very different
  confidence under different spellings is a clue; trying all respellings would be slow.
- **Ruled before:** a cost for "sounds right, spelled differently" was **declined** by the user on 2026-10-07 (L2
  sitting, Ruling 1, Alternative C; beside L2-S10 and OQ-L2-1, and S-14). Under the ruling of 2026-12-10 16:47 (B) it
  is only a candidate method (FRAMEWORK §8.7), now with the user's words of 2026-12-25 as the reason to look again.
  Building it needs the user's ruling.
- **First, a measurement** (with OQ-L2-1, in step 1 of §4): let MuseScore guess the spelling of well-spelled scores, as
  it does for MIDI, count the wrong guesses, and measure what they do to our answers. Shown to the user with step 1's
  plan before anything is measured (OI-452).

## 6. More music with human analyses (candidates, not ruled)
- **POP909-CL** (https://github.com/AndyWeasley2004/POP909-CL-Dataset): 906 pop songs in MIDI with human-corrected
  chords and keys, no Roman numerals. Possible material for step 3 of §4: take out the chord track and chord markers
  before analysis, convert with MuseScore by our own small script, keep the answers in a separate file, try a few songs
  first. Its spelling is unknown, which is the same candidate as §5 and needs the user's ruling. The songs' rights are
  unclear: our own testing only, and nothing fitted on it may ship (OI-271).
- **Two human analyses of the same songs** on the user's computer: all 24 of Schubert's Winterreise and 6 by Clara
  Schumann, maybe 4 Monteverdi madrigals (OI-441; independence and bar alignment unchecked).
- **PDF to MuseScore** stays with the Academia thread's tool; its trial on "35mm" stopped after 2 of 12 pages
  (2026-12-25).

## 7. What the analysis reads from the score (drafted for group 3; held for the plan review)
A sweep of 2026-12-25 (`/mnt/project-files/ms_forgotten_fixes_2026_12_25/forgotten_fixes_2026_12_25.md`), checked by
Cowork against the code at 79938d7c9e (`/mnt/project-files/ms_fix_plan_2026_12_21/legacy/group3_opening_block_draft_2026_12_25.md`),
found that the adopted L2 adjudication (2026-12-17 22:49) calls for rebuilding the estimator to L2's reading, while the
plan names only a few plain bugs. Drafted as group 3's opening block, before the recount: held notes as evidence and
the sounding bass (OI-228), the key signature at every change and no hidden mode tag (OI-247), beat strength by the
meter in force (OI-249), note weights by duration and beat with octave doublings designed (OI-277), spelled keys
(OI-243, OI-244), the full chromatic vocabulary, and no answer thrown away before it is weighed (OI-188, OI-215,
OI-226). Fixable at any time: drums, hidden and silent notes left out; bars written with a repeat sign (OI-252, method
to be confirmed with the user). The licence of the annotations (OI-271) before anything ships. **Where it goes is
decided by the plan review.** Run 11's growth settings were measured on today's analysis and are measured again after
that block.

## 8. Run 11's results (for the settings surface)
Click figures, the unison order (U-1, held; OI-448), the pickup click with no reading (OI-447), the study tool's false
alarm (OI-449) and the rounding ties (OI-450): run 11 report §4, §5 and §9.

## 9. When the growth settings are measured again (ruled 2026-12-25 11:58; OI-454)
The settings chosen after run 11 (stop after two equal answers, one bar per step) are provisional. The window around a click is always whole bars, and nobody knows whether that is good or bad. The re-measurement (plan review step 7 of 12, or the step that replaces it) must compare whole bars with a bar's worth of music before and after the clicked note itself, and compare the answers for notes early and late in the bar. If the lopsided view hurts, it is changed.
