# The fresh reader's findings on the audit's cut-and-order surface draft, 2026-12-16

> The check of `ratification_surfaces/cowork_audit_cut_and_order_surface_2026_12_16.md` (the draft), by a fresh
> subagent given only the draft, its sources and the question, at the current commit `65c6a95e60…`, for the Cowork
> session started 08:01 (`claude-opus-5-5`). **An untrusted source**: each finding is to be settled at its object by
> the next sitting (the standing file §1 item 27). The reader's words are given as it gave them, shortened only where
> marked. *First kind* = changes what the surface decides or a statement a decision rests on.

## What the reader confirmed (re-derived with its own scripts)

Every figure of §2 (both tables; A 132 / 837 / 2,526 / 8,271; B 144 / 1,076 / 5,195 / 10,451 with the 99 / 45 split;
C 26 / 735 / 2,183 / 4,148, the bridges and `notationinteraction.cpp`); the 132 tagged paths; the 20 sampled ones;
the agreement and every Wilson bound of question 6 (189 rows give the 2% bound); the one reason over 300 characters;
the statuses' use of R1, R2, R3 and R5 only; line 181 of `textureclassifier.cpp`; the report's line 3; the caller
check's nine candidacies and its commit; the roadmap's lines 31 and 180; §1.1's quotation; the 01:39 rulings; the
`git grep` of the four files.

## Findings

1. **First kind. §3 question 1, its facts and option B** (*"none is scheduled for deletion"*, *"a schedule nobody now
   holds"*). Records hold the map open: `OPEN_ITEMS.md` OI-65, *"OPEN — hold confirmed 2026-07-13; trigger (E4) +
   owner still accurate"*; OI-180, open, its sanction *"in force until the map completes"*, its detail file's note of
   2026-07-27 saying the map is *"FULLY LIVE"*, the legacy path *"compiled ONLY as the flag-false dormant arm, awaiting
   the map's deletions"*, tied to the #6 / #23 dual-path sanction. `useJointNotationRecord` exists at the current
   commit. *"Stage 5"* in the roadmap's line 180 is the user's owed refactor of 2026-06-14 (lines 28 to 33), not a
   July-plan stage. **Confirmed by the writer at the objects:** OI-65 and OI-180's index rows as quoted; the flag in
   13 tracked files under `src/` [checked: `git grep` on the current commit].
2. **First kind. Question 1, option B's *"P9 stays as written"*.** P9 reads *"The module is partitioned against the
   retirement map"*; B sets that partition aside, a reading that departs from P9's text, and should say so. The
   boundary ruling of 2026-07-28 names the joint estimator module specifically; the draft widens it.
3. **First kind. Option A's cost, *"at most 406 rows"*, and the recommendation's *"under 5%"*.** §1 item 7 settles
   `harmonicfunctionlayer.cpp` and `.h` as R1's home (193 more rows), and A's own settling step may exempt up to 2,136
   more: the bound is about 2,542 rows, roughly 31%.
4. **First kind. §1 item 7, the look-ups of the `unclear` files.** OI-180 names `analyzeChord` and the
   `HarmonicRegion` / harmonic-rhythm path as awaiting deletion, which bears on *"survives as to R1"* for
   `chordanalyzer.cpp` and on *"not settled by the record"* for `regionanalyzer`, `sectionanalyzer` and
   `analysistypes.h`. The record read was narrower than *"the record"*. Minor: `decoder_design.md` lines 17 to 25 say
   *"emission model"*; *"scoring oracle"* is `redesign_plan.md`'s phrase.
5. **First kind. §1 item 6 and question 5's recommendation (*"decided at its row … DT-21"*).** DT-21
   (`DEFECT_TYPES.md` line 33) asks to *"RE-VERIFY every file the base file-table tags for that layer AT THE CODE"*:
   file grain, not a per-function decision. Ruling (4) says *"the wordings are not adopted here"*, so §1 item 11's
   reason for deferring the five wordings does not hold: question 5 rests on DT-21 and question 3 on DT-26 as if their
   content were settled.
6. **Second kind. §1 item 6, *"none of the three changes which portion"*.** True only because question 5's A joins
   L0 and L1; under §2's second table, `regiontoneprimitives.cpp` and `metricweights.cpp` move from L0 to L1.
7. **Second kind. Question 5 A, *"carries the L2 functions of ten mixed files"*.** Also L3 functions of 4 files,
   voice-leading of 2, measurement of 2; it holds the 4 partly retiring R5 files and 2 `unclear` files
   (`regionanalyzer.cpp`, `harmonicsegmenter.cpp`), so it depends on question 1, unsaid.
8. **Second kind. §2 population B and question 2.** The caller check's ruling sentence says *"30 cited: machinery;
   100 uncited"*; about 15 of the 45 are something else (`tools/tests/`, `open_items_split_check.py`,
   `status_archive_sweep_check.py`, the registries), with no standard in the measurement-design file. The candidacy's
   100 include `tools/cc_oi170_measure_artifact.sh`, outside B. Its verdict is HELD-BY-CALLERS
   (`tools/stage5_fit_driver.py` held), against *"one-off probes with no caller"* and *"nothing nobody runs"*.
9. **Second kind. Question 2 B's *"#10 (no work on code no consumer reads)"*.** #10 is about which documentation
   issues are worth fixing; it does not say this.
10. **Second kind. §1 item 2, *"So the 17 of 20 is the agreement of two Sonnet taggers"*.** Inferred from a declared
    condition; should be labelled [reading].
11. **Second kind. Question 6 A.** Measuring every portion, and Opus rewriting a failed one, go beyond ruling (2)'s
    text; A does not say it is an extension.
12. **Second kind. Completeness.** All assigned items are present except ruling (4)'s five wordings (see 5). The
    [checked] labels on question 1's plan statements reach only the four files grepped, not the open-items register.

First-kind findings: 5 (1 to 5).

## Answers, by the session started 08:38 (`claude-opus-5-5`)

Each finding settled at its source, its kind stated with its reason (the standing file §1 item 27). Where the surface
is corrected, the correction is in the surface itself; the sources named are the ones its provenance lists.

The five subjects of the first-kind findings were settled by look-up: (i) which retirement map the record holds open
and when its deletions can happen (findings 1 to 3); (ii) what the record says of the `unclear` files (finding 4);
(iii) what DT-21 and DT-26 say, and whether ruling (4)'s wordings must come first (finding 5).

1. **Upheld, first kind** (the recommendation of question 1 rested on it). Settled wider than the finding: two maps
   are open, R1 to R10 (OI-65) and the six-item map with the legacy path OI-180's note names (fully live, its
   deletions blocked by OI-206); OI-259, also open, records that R1 to R9's premise no longer holds and leaves their
   fate to the fix plan; no deletion lands before the fix plan. Question 1 rebuilt on these facts (§1 item 7, §3):
   four alternatives, recommendation B, partition against the live map only.
2. **Upheld, first kind** (option B's claim about P9 carried its rating). The alternative that sets P9's partition
   aside now says it departs from P9's text (question 1, C); the boundary ruling is stated as naming the joint
   estimator module only. Added: P9 predates the six-item map, so its referent is read [reading] in both A and B.
3. **Upheld, first kind** (the cost carried the recommendation). Recomputed: the 23 files not tagged `survives` hold
   2,542 rows (31%), and with the 27 `survives` files holding one of OI-180's names or the switch flag, 50 files and
   4,284 rows (52%); the rows that retire are known only after the settling step (§2). (The 50 were first given as a
   bound on what that step reads; the corrections reader's finding 1 below corrects that.)
4. **Upheld, first kind** (§1 item 7's *"not settled by the record"* fed question 1). The look-ups are widened to the
   open-items register (§1 item 7); the names' reach past the 15 files is measured. The minor point is upheld too:
   *"emission model"* is `decoder_design.md`'s phrase and *"scoring oracle"* `redesign_plan.md`'s, now attributed so.
5. **Upheld, first kind** (question 5's recommendation rested on DT-21's content). DT-21 works at the grain of files
   and decides no function's layer; the sentence *"decided at its row … DT-21"* is removed, and question 5's
   recommendation changes from A to B. On the wordings: the content of DT-21 and DT-26 is their catalog text, which
   ruling (4) made rules *"each stated without its recorded instances"*; the surface now rests only on that text,
   quoted, so the five wordings need not come before it and go with their edit list before the first pass's dispatch
   (§1 item 11). Question 3's caller scan is corrected to DT-26's rule (run over the whole tree, reconciled); the corrections
   reader's finding 4 below marks *the whole of `src/`* as this surface's reading of *"the WHOLE module tree"*.
6. **Upheld, second kind** (a description of the tagging, not a basis of any recommendation). §1 item 6 corrected.
7. **Upheld, second kind** at the time of the finding; with finding 5's settlement it became part of question 5's
   rebuilt rating (A now names the rows of later layers it carries and its dependence on question 1).
8. **Upheld, second kind** (the size of B's option B is unchanged in kind; its description was wrong). Checked by
   script: 99 of B are in the class of 100, the hundredth outside B; verdict HELD-BY-CALLERS, `stage5_fit_driver.py`
   held; the 45 others first listed wrongly by kind (the corrections reader's finding 2 below gives them right: 30 are the
   class's cited machinery, 15 lie outside the class). §2 and question 2 corrected; option B now takes in the held
   file (4,539 rows).
9. **Upheld, second kind.** The appeal to #10 is removed from question 2.
10. **Upheld, second kind.** §1 item 2's sentence is now conditional and labelled [reading].
11. **Upheld, second kind.** Question 6's A now names its two extensions of ruling (2) as the user's to rule; B is
    described as the first-portion-only measurement ruling (2) names.
12. **Upheld, second kind.** The wordings: answered under 5. The labels: question 1's facts are rebuilt with labels
    that say what was read.

## The corrections reader, and its answers (the session started 08:38)

One fresh subagent, given the corrected surface, the answers above and the sources at the current commit
`65c6a95e60…`, checked the corrected passages only (the standing file §1 item 27). It confirmed §1 items 2, 6 and 7,
§2's figures, question 5's A, question 6's A and B and §4 against their sources, and upheld eight findings. Each was
settled at its object by the writer and corrected in the surface; no further reader runs.

1. **First kind** (the size carried question 1's comparison of the alternatives). The 50 files and 4,284 rows had been
   given as a bound on what the settling step reads; the six-item map's items name code outside them
   (`KeyModeSequenceDecoder::changeCost`, `key/keymodesequence.cpp` line 231; `function/functionmodulation.cpp` line
   78; `wSeq` in `function/functionprogression.h`; the OI-23 constants) [checked: `git grep` on the current commit].
   §2 and question 1 now give no bound; the recommendation rests on #18 and is unchanged.
2. **Second kind** (no option's rating used the sentence). `tools/audit/artifact_inventory.json` gives the class 130
   members; its 30 cited members are all in B's 45, and the other 15 (nine data files, six tests) lie outside the
   class [checked by script]. §2 corrected; answer 8 above corrected.
3. **Second kind** (questions 3 and 5 quote the catalog text). §1 item 11's claim about the wordings relabelled
   [reading].
4. **Second kind** (stricter than the source; option A unchanged). DT-26 says *"the WHOLE module tree"*; question 3
   now quotes it and labels the reading for `src/` [reading].
5. **Second kind** (a size, not a ground of the recommendation). *"at most A's 1,270 rows"* removed from question 5 B.
6. **Second kind** (subsumed by 1). The three joint estimator module files among the 50 (66 rows) are named as kept in
   the audit by P9's boundary ruling.
7. **Second kind** (descriptive). §1 item 7 now says `sectionanalyzer.h` and `analysistypes.h` name the legacy names
   in comments only.
8. **Second kind** (nothing decided rested on it). The citation of `docs/rules/local_patches.md` in question 3 A is
   removed.
