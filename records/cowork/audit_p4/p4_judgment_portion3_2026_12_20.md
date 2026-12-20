# P4 of the audit's third portion (L3): the Cowork side's reading, and what the sign-off carries

Written 2026-12-20 from the run `55cb7c1c6a`..`c4a3ad6ec3` (report
`records/cc/reports/cc_report_audit_p4_portion3_2026_12_19.md`).

## 1. The check

`p4_check_portion3.py` was re-run on a clone at `c4a3ad6ec3` (instrument `9da41d9450`, predictions `f5fe50220b`) and
gave the same lines as the run, with 0 problems:

- A: 361 scores, all run in full; DEAD 220, ALWAYS-TRUE 46, ALWAYS-FALSE 41, MIXED 105; predictions met 392 of 412.
- B: 23 scores, 11 run in full and 12 skipped; DEAD 220, ALWAYS-TRUE 48, ALWAYS-FALSE 39, MIXED 105; predictions met
  400 of 412.

`git diff 1cc4716fb4 c4a3ad6ec3 -- src` is empty. The suites gave the same pass lines at the start, with the counter
compiled in and off, and after the revert.

## 2. What the counts say

- **The dead rows confirm the adjudication.** 193 of the 220 dead rows are five whole files: `functioncadence.cpp`,
  `harmonicvocabulary.cpp`, `progressionrecognizer.cpp`, `groupinglayer.cpp` and `functionmodulation.cpp`. That
  confirms the blind pass's 51 "unreached" findings (class 6, no fix). Most of the other dead rows are the implode
  bridge's and the annotation bridge's legacy-arm lines.
- **The six rows dead on one population and live on the other** depend on the music, not on a defect. The implode
  bridge's region-lookup fallback fires 6 times on the chorales and never on B. The key-change lines fire only on the
  large scores. `sectioncadencedetection.cpp:148` fires only on the chorales. No finding.
- **Missed predictions.** The largest is the augmented-sixth sub-type in `jointnotationrecord.cpp` (75, 82, 85):
  predicted dead, it is reached 10 times on A and 55 on B. This shows the record does decide augmented sixths, which
  is what the class-1 finding on their output (written as a plain major chord on the tonic) needs to be real. Several
  conditions never change: `jointrender.cpp:51` is always false, and in `jointprimitives.cpp` lines 365 to 416 are
  always false and 399 always true. These go to the fix plan as notes, to remove or justify when that code is rebuilt
  (class 5). No new finding.

## 3. The two missed rows

Piece V judged `jointrender.cpp:81:branches:4` and `:83:branches:2` blind: premise FACT, CONFIRMED, disagreement
CODE-WRONG. Both are MIXED on both populations.

- **G-3-1** (the figure is taken from the first event's lowest note, not from L2's figure) is the same matter as the
  blind pass's **F-3-5**, which is already class 1 in the fix plan. Merged into F-3-5.
- **G-3-2** (the full spelled figure is never published) is part of figured bass. Figured bass is one of the missing
  L3 parts, built after the L2 rebuild as one fix-plan item (ruled 2026-12-19, 09:22, item 3). Merged there.
- The neighbor rows `81:branches:1` to `:3` and `83:branches:1` carry `NONE` for the same chain. Judged the same way,
  they would carry G-3-1, so they are counted as 4 more verdict errors. The pass-2 estimate becomes 21 of 1,179
  (Wilson upper bound 2.7%), still under 5%, so the verdicts stand.
- Piece V's remark (1), that the blind line for `jointrender.cpp:59` said `romanNumeral` has no production reader,
  is right: it is read at `notationcomposingbridge.cpp:1209` and `notationimplodebridge.cpp:1198`. It changes no
  class, since F-3-4 and F-3-5 already treat that output as live. Remark (2), the role-to-figure map held twice
  (`jointadapter.cpp:65-79`), goes to the fix plan with F-3-5 (class 1, DT-3).

## 4. Inputs the sign-off adds to the fix plan

Ruled by Vincent 2026-12-19, 21:29 ("Yes, at L3 sign-off"), from
`/mnt/project-files/ms_academia_review_2026_12_19/academia_five_pieces_assessment_2026_12_19.md`:

1. **The Schulhoff component targets.** These are 78 published DCML labels in bars 1 to 8 of five Schulhoff dances,
   split into root, quality, inversion, colour, function and cadence, each marked supported, context-only or held.
   Only 35 of the 78 roots are supported by the notes. They are used to re-grade Schulhoff, our worst-scoring corpus,
   on the supported components only, at the re-measurement after the rebuild.
2. **The Schulhoff cadence cases.** These are the five cadence tags in the same bars (4 HC, 1 PAC; the Tango's PAC has
   its dominant in first inversion, and two HCs depend on an applied-key reading). They become test cases for the
   rebuilt cadence detector, which checks the real bass and uses a time window rather than one chord pair. There are
   only five, so they give no accuracy figure.

They come through Academia's own catalog, outside the ruled intake procedure, and the annotated files carry the
answers: they are reference and test data only, never inference input.

## 5. What the sign-off of L3 covers

L3 has gone through all its steps:

1. the blind pass: 1,179 rows, 162 findings;
2. the P6 sample: 0 errors in 120;
3. the adjudication: 45 bugs in live code, 49 missing parts, 51 in unreached code, 17 small items;
4. the harvest: two yes items, harmonic sequence recognition and a name for key-area relations;
5. pass 2: 368 hits, 35 more live-code fixes, 21 of 1,179 verdicts wrong;
6. P4, above.

The fix plan carries the live-code fixes, the missing parts built after the L2 rebuild, the harvest's two items and
the two Schulhoff inputs.
