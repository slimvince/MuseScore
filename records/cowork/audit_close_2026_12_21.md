# The audit closed (phase 4 of 5): the closing run's review, the last two points, and the harvest roll-up, 2026-12-21

> Cowork, Opus. Written after the resume of the closing run (report `842df1d9f1`,
> `records/cc/reports/cc_report_audit_bundle47_closing_resume_2026_12_21.md`; the stopped run's report `c5de112d2d`).
> All seven portions were signed off by the user: portion 1 on 2026-12-17, 07:13; portion 2 on 2026-12-18, 22:34;
> portion 3 on 2026-12-20, 01:26; portions 4 to 7 on 2026-12-21, 11:45, with the closing run owed and its findings
> routed to the fix plan without reopening the sign-off. With the closing run done, **the audit, phase 4 of 5, is
> closed**. The fix plan, phase 5 of 5, opens with `records/cowork/fix_plan/fix_plan_opening_2026_12_21.md`.

## 1. The closing run, checked

Re-run on a clone at `842df1d9f1`, each with its own tables, 0 problems in each:
- the blind check of batch 4.C2 at freeze 1 `5549fcf724`: rows 7 of 7, findings 6;
- the review check of 4.C2 at `5549fcf724`: catalogue 15 of 15, hits 11 (2 new), disagreements 0;
- the P4 check (instrument `1db8ebf820`, predictions `5549fcf724`): rows 2, lines 4, predictions met 4. `pickPeaks`'s
  `m == 0` never fires (C 722 calls, D 14); the peak test is mixed (C 4,982 of 59,392 true, D 87 of 4,910);
- `git diff 10f6d91245 842df1d9f1 -- src/ tools/batch_analyze.cpp` is empty: the counter is gone.

Portion 4's error estimate is unchanged by the seven rows (no disagreement). The six blind findings and the two new
hits concern `pickPeaks` and `phraseBoundaryTicks`, code reached only by diagnostics and the legacy arm: by the routes
ruled for portion 4, CODE-WRONG on such code is class 6 (owed before wiring), and the tag findings send
`phraseBoundaryTicks` to L3 (rowed, not surfaced). R wrote `legacy-only` where paste 2 wrote `unreached` for the same
code (H-4.C2-1, H-4.C2-7 against H-4.C1-15, H-4.C1-20); both lead to class 6. The self-checks' smaller points (wording
that fails in floating point, reach lists that miss the `MUSE_JOINT_KEY_WIRING` path, K2P's "hundreds of entries"
where the count shows about 82, a missing marker-iff comment at `phraseboundaryview.h:51-52`) change no verdict and go
with the phrase-boundary code to the fix plan's L3 build. The departures (one shell loop for thirty hashes, hooks
refusing a working-tree diff and an `ls`, git's default revert messages) touched no table.

## 2. The two points for this side

1. **OI-390 restates OI-184.** OI-184 (✅ RESOLVED (ESTABLISHED) 2026-07-19) already found the When in Rome `m0` label
   displaced (beat−1)·480 ticks late in all 207 anacrusis pieces, judged it negligible by duration for grading, and
   deferred the repair. The closing run re-found it on the joint arm (chorale 001: tick 960, true 0) and cited
   neither. **Done here:** OI-390's status cell now says so and keeps open only (a) OI-184's deferred repair and (b)
   the split-measure question below; `open_items/OI-390.md` carries a dated note. K3's `-480` for the default arm
   came from a direct `.mscx` run, not the grader's input: not a finding. (Edits on disk, uncommitted; the next Claude
   Code run commits them after the register checks.)
2. **Split measures on the joint arm.** `buildEventMeasMap` (`jointfactadapter.cpp:226-253`) writes the first part of
   a split measure as the previous measure, so OI-184's "correct at measure bodies", established before the joint
   arm's adoption, is unestablished on the joint arm (188 files of `tools/corpus/baroque` carry regions with beat ≥
   5.0). Hand-traced, not measured. **Routed:** the fix plan's measurement group, measured before the pickup repair
   (fix plan opening, group 1).

## 3. The harvest roll-up (the ruling of 2026-12-18, 12:04)

Every portion had its harvest: portions 1 and 2 on 2026-12-18 (`/mnt/project-files/ms_harvest_2026_12_18/`, the
survey and its addendum over the 343 settling-exempt legacy units), portion 3 on 2026-12-19
(`records/cowork/audit_portion3/harvest_portion3_2026_12_19.md`), portions 4 to 7 on 2026-12-20
(`records/cowork/audit_bundle47/harvest_bundle47_2026_12_20.md`) and from their pass 2
(`pass2_adjudication_bundle47_2026_12_21.md` §5); the closing run added none. **Thirteen distinct mechanisms are
useful and missing from the specifications.** They go to the phase-3 list as candidates; none is adopted without the
user.

| # | Mechanism | Where it lives | Specification it would enter | Source |
|---|---|---|---|---|
| 1 | Length of a key area as evidence: a short-duration term over a key's first two or three chords (measured 2026-12-18: absorbing one-segment key areas +1.1 points in sample; a five-chord minimum loses about 8) | `localmodulationdetector.cpp:34-47` (legacy) | L2 (L2-S31's falsifier bars it as written: needs a ruling) | portions 1-2 |
| 2 | Counted key-change table by fifths bands, parallel and relative as own entries | `jointprimitives.cpp:506-516` (live) | L2 (OQ-L2-3) | portions 1-2; already phase-3 (F-2-16, F-3-17) |
| 3 | Mode discrimination and style-conditioned priors, as a test bed for the modal increment | `keymodeanalyzer.cpp:70-75, 330-354, 378-403`, `modepriorpresets.cpp` (legacy) | L2 (OQ-L2-23, OQ-L2-35) | portions 1-2 |
| 4 | vii° and vi° in minor read on the raised degree | `jointprimitives.cpp:115-122` (live) | L2 §0 | portions 1-2; already phase-3 (F-2-12) |
| 5 | The reader of notated boundary marks (fermata, breath, bar lines, written slowing) | `collectMarkerTicks`, `phraseboundaryview.cpp:98` (legacy) | L1 (S-40 to S-54), reused when L1's surface is built, not as forced boundaries | portions 1-2 and 4 (F-4.S-7) |
| 6 | Write-back snaps a mid-tuplet chord boundary to the tuplet's start | `harmonicsegmenter.cpp:274-300` (legacy) | a write-back specification (none yet) | portions 1-2 |
| 7 | Harmonic sequence recognition | progression folder `HarmonicSequence` (dormant) | L3, as a read-off fact | portion 3 |
| 8 | A name for the relation between consecutive key areas | chord staff (live, wrong rule F-6-20) | L3 (K1, K2) | portion 3 |
| 9 | The top-note reduction as the rival MP-5 records | `F-4.2-3` (dormant) | voice-leading axis (MP-5, PW-3/C-23) | portion 4 |
| 10 | The keyboard-reduction realization on the chord staff | `F-5.1-14` (live) | write-back; carries a question: must the chord staff's bass follow L2's figure? | portion 5 |
| 11 | Detecting a ground-truth pairing defect from the analysis's own roots | `F-7.8-8` (live tool) | measurement (M-S1, M-S9 (c)); carries a question: is the offset confirmed by score content? | portion 7 |
| 12 | Mode offsets for the melodic-minor family | `F-7.10-14`, `F-7.12-7`, `F-7.13-10`, `F-7.16-6`, `F-7.S-7` (grader tables) | measurement (OQ-M3, M-S7 (c)) | portion 7 |
| 13 | Per-note retuning protection (an anchor mark keeps a note at zero offset; long or fermata notes are not split) | `RetuningSusceptibility`, `computeSusceptibility` (no caller) | tuning (ARCHITECTURE.md §11.3c, OI-62); no ratified specification | portion 6 (pass 2) |

**Measured and not adopted:** a minimum chord length (merging chords of half a beat or less lowers RN agreement
62.25% to 61.17% on the 326 chorales). **The rest** (cadence-based key anchors, root-continuity bonuses, hysteresis and
look-ahead, the legacy section analysis, and others listed in the three harvest files) are covered by the
specifications, ruled against, or carry nothing the record arm lacks.

**What follows from it:** the harvest is complete for every portion, so the rule "nothing legacy is deleted before its
harvest" no longer holds back the legacy arm's retirement (OI-180). Retiring it is a step of the fix plan, not done
here. Questions 10 and 11 and the OQ-M3 item reach the user with the phase-3 list, not now.
