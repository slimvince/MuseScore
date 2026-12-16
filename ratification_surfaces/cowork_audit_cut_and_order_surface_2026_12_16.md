# Decision surface — how the audit is cut and in what order, with the sizes of the sizing run, 2026-12-16

> **STATUS: RULED 2026-12-16, 09:05, as recommended (B, B, A, A, B, A): the rulings log, six entries of that time.** Its first fresh reader upheld five findings of the first
> kind (they changed what it decides); each was settled by a look-up at its source and corrected here, and the
> answers, with each finding's kind and reason, are in
> `records/cowork/audit_sizing/cut_surface_fresh_reader_findings_2026_12_16.md`. One fresh reader then checked those
> corrections only, and the surface goes to the user whatever that reader finds (the standing file
> `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §1 item 27). That check is done and corrected (§5), so
> the surface needs no check after it is presented and ends with all its questions, each with its
> recommendation; they may be answered together or *as recommended*, and a question the user wants to take alone is
> then put alone (§1 item 22).
> Written by Cowork, 2026-12-16 (Stockholm): the session started 08:01 wrote the draft; the session started 08:38
> (`claude-opus-5-5`, on `records/cowork/progress.md` "Next" item 1) settled the findings and rewrote it, at the
> current commit `65c6a95e60…` (`master` and `origin/master` the same) [checked: `git rev-parse`]. **The short form**
> (§1 item 22): it changes no algorithm and is not a kind of surface the user has named; each alternative carries one
> line on each of the three grounds and the questions end it.
>
> **Documentation and algorithm, kept apart.** This surface sets how the audit's work is divided, ordered and checked.
> **It changes no algorithm, and no question on it changes one.** The method currently decided is the one the
> standing file's §3 states: the five analysis specification files at the blobs it names, with the measurement-design
> file beside them.
>
> **Labels**, kept on the claims that carry a decision: [checked] read at the object by the session named on the
> claim, or by this rewriting session where none is named; [relayed] taken from a record not re-read at its own home;
> [reading] an inference, the user's to correct.

## 0. What is being decided, from the beginning

**The audit** compares the code with the derived specifications, disagreement by disagreement, and ends with the
complete list of findings the fix plan works from (the phase-definition surface §3.6). Its method is
`cowork_audit_protocol.md` P1 to P10: every row of a machine-made inventory (a function, a numeric literal, a branch,
a field, a cross-file include) gets a verdict from a fixed set (P2); code that is about to be deleted gets no audit
(P9); the work goes layer by layer in dependency order (P9, P10); the error rate of the verdicts is measured on a
random sample checked in depth (P6).

**What was ruled at 01:39 today** (the rulings log, four entries): blind passes are carried out by executing sessions;
the per-row verdicts are written by Sonnet first, its error rate measured, Opus taking over only above a threshold
declared before the first portion runs; five recorded lessons (DT-20, DT-21, DT-26, C31's half (a), C40's method half)
become rules of how the audit is run, their wordings still to be adopted. Ruling (2) left two things to this surface:
**the threshold, and which rows make the first portion.**

**What the sizing run did** (Claude Code, commits `d180a9c1bc` to `65c6a95e60`, pushed): a new operating mode of the
inventory generator lists every row of three populations — **A**, the 255 tracked files of `src/composing/`; **B**,
the 144 measurement tools under `tools/`; **C**, the 26 files elsewhere under `src/` that include a header of the
module directly — and taggers gave each of A's 132 files outside its `tests/` folder one tag (which layer's charter in
`FRAMEWORK.md` §5 its code answers to) and one status (against the retirement map of `docs/implementation_roadmap.md`,
R1 to R10; the taggers were given that map only).

So this surface asks: which code enters the audit, in what order, and how Sonnet's error rate decides the model.

## 1. What is verified and settled, stated so it is not asked again

Each item follows from the record or from a check at the object. The user overrules any of them by saying so.

1. **The run holds at the objects** [checked by the session started 08:01]. The four commits are on the central
   repository. The patched generator and the eight extraction files equal the dispatch's expected blobs, in the
   commits and on disk. Recounted by that session's own script from the committed tables, every line of
   `tools/audit/specaudit/counts.csv` is reproduced, and so are the agreement (tags 17 of 20, statuses 19 of 20) and
   its Wilson intervals. The 132 tagged paths are exactly A's files outside `tests/`; the second tagger's 20 are
   exactly the drawn sample; every tag and status is one the brief allows; no reason holds any of the words a scan by
   script looked for (open-items and decision identifiers, defect-type numbers, and words such as *defect*, *bug*,
   *wrong*, *stale*, *should*). Line 181 of `textureclassifier.cpp` is `if (canLater) {`, which bears out the decision
   that resumed the run's one stop. The session-start comparison files are unchanged at 08:38 [checked: `stat`].
2. **Three facts about the run itself.** The report says it was run by Sonnet 5.5, where the hand-over named Opus at
   medium effort (the report's line 3; a condition of the session, declared, not established, #18, #24). If that
   statement holds, the 17 of 20 is the agreement of two Sonnet taggers, not an error rate against Opus [reading].
   Python 3.14.3 ran it, outside the range the writer tested, and every output still equalled its expected blob. One
   reason (the one of `analysis/param/paramoverride.cpp`) runs to 311 characters, over the brief's 300, a rule the tool
   does not check: **discarded** under #10 (2026-12-16; it bears on neither what is built nor whether code can be
   compared with its specification).
3. **The test files are not rows of the audit.** A's 123 files under `tests/` are tagged `test` by the tool. §3.6
   takes in the 20 test members derived from the specifications as three-way comparison points (specification, test,
   code); nothing in it makes the test files the audit's subject [reading].
4. **The order of layers.** L0, L1, L2, L3, then the voice-leading axis, which consumes L0's record and the spine's
   published facts (`FRAMEWORK.md`, the second axis's *Consumes*) [checked by the session started 08:01].
   `measurement`, `write-back` and `outside` code come after the layers [reading]: none of them is consumed by a layer.
5. **`outside` code is dispositioned, not skipped.** P1 gives every row a disposition, and the record exempts nothing
   for lying outside a charter. Its standard is the scope of §1.1 and §3.3's statement that the analysis does not
   depend on any preset a user may have chosen [reading].
6. **The second tagger's disagreements** [checked by the session started 08:01: `second_tagger_agreement.csv`]. Three
   are inside `mixed`: both taggers say the file mixes layers and differ on which — `phraseboundaryview.cpp` (with or
   without L3), `regiontoneprimitives.cpp` (L0 or L1 beside L2) and `metricweights.cpp` (with or without L0). Under
   question 5's A, which joins L0 and L1 in one portion, none of the three changes which portion the file falls in;
   placed one portion per layer as in §2's second table, `regiontoneprimitives.cpp` and `metricweights.cpp` move
   between the L0 and L1 portions [relayed: the first reader's finding 6]. The fourth, `paramoverride.h` (`unclear` or `partly
   retires R1`), is answered by question 1's settling.
7. **What the record says about the 15 `unclear` files, read wider than the draft did.** The draft read the roadmap's
   map, `docs/layer_audit_plan.md` §4 and two design files only, and wrote *"not settled by the record"*; that was
   wider than what it read. The open-items register says more:
   - **There are two retirement maps, both open.** `OPEN_ITEMS.md` OI-65, *"Retirement map R1–R9"*, status *"OPEN —
     hold confirmed 2026-07-13; trigger (E4) + owner still accurate"* (the roadmap's map, R10 added later). OI-180
     holds a second, the joint estimator's six-item map (`cowork_prefit_gates.md` lines 173 to 186), status *"the
     six-item retirement map is now FULLY LIVE"* [checked: both index rows].
   - **OI-180 names the legacy path itself as awaiting deletion.** Its detail file's note of 2026-07-27: the legacy
     `analyzeHarmonicRhythm` / `analyzeChord` / `ChordAnalysisResult` / `NoteHarmonicContext` / `HarmonicRegion` path
     and the per-arm legacy branches *"remain compiled ONLY as the flag-false dormant arm, awaiting the map's
     deletions"*; the sanction for the two paths *"stays in force … until the last map deletion lands"* [checked:
     `open_items/OI-180.md`]. OI-288 records that this is a general statement: no item of R1 to R10 and none of the six
     items names `analyzeHarmonicRhythm`, `regiontoneprimitives.cpp` or `findTemporalContext` [checked: the index row,
     which cites the map's own lines].
   - **The 15 files against that statement.** `analyzeChord` is declared in `chordanalyzer.h` and named in
     `chordanalyzer.cpp`; `ChordAnalysisResult` is declared in `chordanalyzer.h` and `HarmonicRegion` in
     `region/harmonicrhythm.h`; `regionanalyzer.{h,cpp}` and `sectionanalyzer.cpp` use these names, and `sectionanalyzer.h` and `analysistypes.h`
     name them in comments only [checked: `git grep` on the current commit; the comments found by the corrections
     reader]. So `chordanalyzer.cpp` survives *as to R1* — the design files
     call `analyzeChord` the *emission model* (`docs/decoder_design.md` lines 17 to 25) and the *scoring oracle*
     (`docs/redesign_plan.md` lines 70 to 78), and R1 names the competition in `harmonicfunctionlayer.cpp` — but it
     lies on the path OI-180 holds for deletion. Which of these files' functions are reached only through the legacy
     arm, and which the joint estimator also reaches, the record does not say function by function [reading]: that is
     the settling step of question 1.
   - **The names reach past the 15.** The five names occur in 40 of A's 132 files and the switch flag
     `useJointNotationRecord` in 7; 27 of those files were tagged `survives`, because the taggers had R1 to R10 only
     [checked: `git grep` on the current commit and the committed tag table, by this session's script].
   - **The fate of R1 to R10 is itself open.** OI-259: the engage-era agenda, the retirement map R1 to R9 (OI-65)
     among it, *"presupposes engaging the rebuilt legacy decoder with Layer 5"*, was overtaken by the joint estimator,
     and *"none has been re-dispositioned"*; the plan after the audit must give each row one fate (*transfers-to*,
     *superseded*, *stands*) [checked: `open_items/OI-259.md`; its status *"OPEN — phase-3 input (D-231)"*, and the
     phase-definition surface §3.7 maps D-231's phase 3 to the fix plan].
   - **When the deletions can happen.** OI-206 (open): the legacy escape *"Still blocks OI-180 map"* until the
     interactive regression it records is fixed [checked: the index row]. On the batch surface the joint estimator is
     reached through the opt-in flag `--joint-inference` (`tools/batch_analyze.cpp` line 1994), so the legacy pipeline
     is what a caller gets by default; OI-308 places the default flip *"for phase 3"*, beside the OI-180 map [checked:
     the line; relayed: OI-308's index row]. §3.6 of the phase surface forbids applying a fix during the audit. So no
     deletion lands before the fix plan [reading, from those three].
8. **How the statuses map to P2's code verdict.** `survives` is SURVIVES; `retires R<n>` is RETIRES(R<n>); a
   `partly retires` file is RETIRES at the functions its reason names and SURVIVES elsewhere; an `unclear` file gets
   its verdict at each row. P2 lists R1 to R9; the map gained R10 later; no file's status uses R10 (the statuses use
   R1, R2, R3 and R5 only) [checked by the session started 08:01], so the difference costs nothing now [reading]. R7
   renames and R9 is delivered: neither marks a file `retires`, as the brief ruled.
9. **A correction to the last surface.** Its §1 item 13 read the retirement caller check as bearing on P9's split of
   code [reading there]. It does not: `tools/audit/retirement_caller_check.json` covers nine classes of record files
   flagged for archiving, not R1 to R10 [checked: its `candidacies`]. It bears on population B instead (question 2).
10. **The tag table's reasons are an input of the blind pass**, so the withholding script of ruling (1) reads them too.
    The scan of item 1 found none of the words it looks for; the script is still owed, and checked once against a
    hand check before it carries load, as ruled.
11. **Ruling (4)'s five wordings need not come before this surface.** What DT-21 and DT-26 require is their catalog
    text in `DEFECT_TYPES.md` (lines 33 and 39), which ruling (4) made rules of the audit *"each stated without its
    recorded instances"*; the wordings still to be adopted state that text without its instances [reading, from the
    rulings log's 01:39 entry, question 4, which says the wordings *"are not adopted here"*]. The questions below rest only on the catalog text, quoted where used
    (questions 3 and 5). The wordings bind how passes are written, so they are written and put to the user with their
    edit list before the first pass's dispatch [reading].
12. **#8's gate is unmoved**, and the ambition stays §3.6's postcondition with P1 to P10 whole.

## 2. The sizes

Rows of all seven kinds the tool lists (functions, numeric literals, branches, fields, declarations, cross-file
includes, input and output calls) [checked by the session started 08:01: `counts.csv`, `file_list.csv`, recounted].

**Population A outside `tests/`: 132 files, 837 functions, 2,526 branches, 8,271 rows.**

| Tag | Files | Functions | Branches | | Status | Files | Functions | Branches | Rows |
|---|---|---|---|---|---|---|---|---|---|
| L0 | 2 | 24 | 27 | | survives | 109 | 689 | 1,671 | 5,729 |
| L1 | 2 | 1 | 3 | | partly retires | 5 | 20 | 111 | 234 |
| L2 | 51 | 283 | 979 | | retires | 3 | 5 | 76 | 172 |
| L3 | 14 | 107 | 237 | | unclear | 15 | 123 | 668 | 2,136 |
| voice-leading | 8 | 19 | 88 | | | | | | |
| measurement | 2 | 4 | 4 | | | | | | |
| write-back | 4 | 20 | 309 | | | | | | |
| outside | 24 | 217 | 94 | | | | | | |
| mixed | 25 | 162 | 785 | | | | | | |

The files that retire whole are `postscoringgates.cpp` (R1, Gates A to L) and `cadencekeyanchor.cpp` with its header
(R3). Those that partly retire are `regiontonecollector.h`, `regiontoneprimitives.cpp`, `keyresolver.cpp` and its
header (R5) and `sectioncadencedetection.cpp` (R2). **The files not tagged `survives`: 23, 2,542 rows (31% of A).
With the 27 `survives` files that hold one of OI-180's names or the switch flag: 50 files, 4,284 rows (52%)**
[checked: this session's script over the committed tag table and `git grep`]. These are not a bound on what a
settling step reads: they were found by the five legacy names and the flag only, and the six-item map's items name
code elsewhere — the key-mode decoder's change costs (`key/keymodesequence.cpp` line 231, `function/functionmodulation.cpp`
line 78), `wSeq` in `function/functionprogression.h`, and the OI-23 hand-set constants spread across the module — in
files tagged `survives` and outside the 50 [checked: `git grep` on the current commit; found by the corrections
reader]. Three of the 50 are files of the joint estimator module (66 rows), which P9's boundary ruling keeps in the
audit. How many rows a settling step reads, and how many retire, is known only after it.

**Placed by layer**, each `mixed` file whole in the portion of its first charter in the order of §1 item 4:

| Portion | Files (of them mixed) | Functions | Branches | Rows |
|---|---|---|---|---|
| L0 | 13 (11) | 81 | 358 | 761 |
| L1 | 7 (5) | 39 | 243 | 509 |
| L2 | 58 (7) | 347 | 1,181 | 4,423 |
| L3 | 14 (0) | 107 | 237 | 894 |
| voice-leading | 8 (0) | 19 | 88 | 403 |
| measurement | 4 (2) | 7 | 16 | 55 |
| write-back | 4 (0) | 20 | 309 | 576 |
| outside | 24 (0) | 217 | 94 | 650 |

**Population B: 144 files, 1,076 functions, 5,195 branches, 10,451 rows.** 99 of them are members of the inventory
ruling's class of measurement and analysis tools on its uncited side, which its ruling sentence sends to *"fact-gate
then retirement candidates, caller-check at the objects before any archiving executes"* (`retirement_caller_check.json`;
the class has 100 members, the hundredth, `tools/cc_oi170_measure_artifact.sh`, lies outside B): 499 functions, 2,870
branches, 6,158 rows. The caller check's verdict on the class is *HELD-BY-CALLERS*: one member,
`tools/stage5_fit_driver.py` (246 rows), is named by a caller that holds [checked: the candidacy's `verdict` and
`members_held_by_callers`]. The other 45 files of B (577 functions, 2,325 branches, 4,293 rows) are: the class's 30 cited
members, which the ruling sentence calls *"machinery"* — among them `dcml_parser.py`, `oracle_root_metric.py`,
`compare_rn.py`, `music21_batch.py`, `batch_analyze.cpp`, the fits `calibration_fit.py` and `theta_fit.py`, a few
probes such as `cc_eg2_probe.py`, and the register checks `open_items_split_check.py` and
`status_archive_sweep_check.py` — and 15 files outside the class: nine data files (registries, baselines, manifests)
and six under `tools/tests/` [checked: the class's 130 members in `tools/audit/artifact_inventory.json` against B, by
this session's script]. The caller check was measured at an older
commit, `b6134f41ff…`, and holds for it only [checked by the session started 08:01: its `measured_at_commit`].

**Population C: 26 files, 735 functions, 2,183 branches, 4,148 rows.** Eleven under `src/notation/internal/` (the
notation bridges: 441 functions, 1,760 branches), nine notation tests, six menu, preference and application files.
`notationinteraction.cpp` alone is 366 functions, 1,324 branches and 1,832 rows of MuseScore's own interaction code,
which includes the module [checked by the session started 08:01]. The extraction's cross-file rows are include lines,
not calls [checked by the same session: the columns of `specaudit_crosslayer.csv`], so it cannot yet say which of C's
functions call into the module.

## 3. The choices that remain

### Question 1 — which code does P9 exempt from the audit?

**The facts.** P9 (`cowork_audit_protocol.md` lines 138 to 148): *"The module is partitioned against the retirement
map: code that retires gets no audit at all"*, applied before the inventory; the only thing owed to that code is the
#12 check at the moment of deletion (does anything it knew go unrecorded?). P9 was written 2026-07-10, before the
six-item map was ratified on 2026-07-19, so its *"the retirement map"* then meant R1 to R9 [reading, from the dates in
P9 and in OI-180's index row]. Its boundary ruling of 2026-07-28 says P9 does not shield the joint estimator module,
which is production on both surfaces and not retiring [checked]. §1 item 7 gives the rest: two maps open; OI-180
holding the legacy path for deletion by a general statement, not function by function; R1 to R10's fate left to the
fix plan by OI-259; no deletion landing before the fix plan. A settling step, function by function, is needed under
every alternative that exempts anything, because the taggers had R1 to R10 only and the record names concepts, not
functions [reading]. It would read the 50 files of §2 and the code each of the six items names elsewhere, a size not yet measured
(§2), and never the joint estimator module, which P9's boundary ruling keeps in the audit.

- **A — P9 against both maps**: code that R1 to R10, the six-item map or OI-180's legacy path names as retiring is
  left out, once the settling step has shown, function by function, that it is reached only through the legacy arm;
  a row the step cannot settle is audited. *Objective:* the audit's effort goes to code the fix plan is to keep; code
  whose deletion is recorded is not audited for a specification it will never meet. *Principles:* P9 as written, its referent read as
  both maps; but code only R1 to R10 names is exempted on a fate OI-259 records as undecided, an unestablished premise
  carrying load (#18). *Meta level:* the audit's scope; one settling step before the inventory is cut. *Cost:* the
  settling step, its size not yet measured; how many rows it exempts is known after it.
- **B — P9 against the map the record holds live**: OI-180's six-item map and the legacy path its note names are left
  out, settled as in A; code that only R1 to R10 names is audited, each row's verdict recording RETIRES(R<n>) (§1 item
  8), because OI-259 leaves R1 to R10's fate to the fix plan. *Objective:* as A, without leaving unaudited any code
  whose deletion is not decided. *Principles:* P9, its *"the retirement map"* read as the map whose deletion the
  record holds in force [reading]; #18 (nothing exempted on an undecided fate); #12's check kept for the deletion.
  *Meta level:* as A. *Cost:* the settling step; exempts somewhat less than A, the difference known after it.
- **C — audit all 132 files; each row's verdict records what either map names there.** This sets P9's partition aside
  for this audit, a departure from P9's text that the user would be ruling. *Objective:* no settling step and no row
  left out by a misjudged reachability; rows on the legacy path get verdicts against a specification they will not
  be fixed to meet. *Principles:* P1 at its widest; departs from P9. *Meta level:* the audit's scope; no new step.
  *Cost:* the rows A or B would exempt, written by Sonnet and sampled by Opus (question 6), against an Opus settling
  step of unmeasured size saved.
- **D — first put OI-259 to the user (the fate of R1 to R10), then A or B.** *Objective:* settles the map for the fix
  plan too. *Principles:* OI-259 answered directly; but the record places it at the fix plan, after the audit (D-231's
  phase 3). *Meta level:* a planning decision pulled ahead of the audit. *Cost:* one more surface before any portion
  runs.

**Recommendation: B.** It exempts only code whose deletion the record holds in force, which is what P9 exists to
spare, and it audits code whose fate the record has left open, so no exemption rests on an undecided deletion (#18). The settling step costs the same as A's, and its result, the legacy path named function by function, is what
OI-288 records as missing [reading].

### Question 2 — does population B, the measurement tools, enter the audit?

**The facts.** §2 above. The measurement-design file is one of the derived specifications in force (the standing
file §3), so the tools that compute what it specifies have a standard to be compared with [reading]; the tests, the
register checks and the data files of the 45 have no standard in it. The July audits included the tools (the layer
`l5`) [relayed: the last surface §2]. The grading parser carries a suspicion carried to the audit (the standing file
§4, Owed item 7) [relayed].

- **A — B stays out**; the tools are audited when the fix plan builds measurement. *Objective:* every measurement the
  fix plan makes would rest on unaudited instruments meanwhile. *Principles:* strains #19 and #21 (an instrument
  trusted only once established). *Meta level:* the audit's scope. *Cost:* none now.
- **B — the 45 files outside the flagged class enter, with `tools/stage5_fit_driver.py`, which a caller holds**: each
  compared with the measurement-design file where it computes what that file specifies, and given a disposition
  outside a charter otherwise (as `outside` code, §1 item 5). The other 98 flagged files stay out until their fact
  check decides them, and enter if it keeps any. *Objective:* the instruments the analysis is graded with are audited;
  files the ruled route may archive are not audited first. *Principles:* #19, #21; the inventory ruling's route for
  the flagged side kept. *Meta level:* the audit's scope. *Cost:* 4,539 rows.
- **C — all 144 enter.** *Objective:* audits files the ruled route may archive. *Principles:* P1 at its widest;
  ahead of the inventory ruling's route. *Meta level:* the audit's scope. *Cost:* 10,451 rows, 5,912 more than B.

**Recommendation: B.**

### Question 3 — does population C, the code outside the module that includes it, enter the audit?

**The facts.** §2 above. On the notation surface, the bridges read the score into the analysis and write its reading
back [reading, from the file names and the write-back tag's reasons]; L0's input contract and the write-back both
reach into them. C was drawn by direct include lines, so a file that reaches the module through another header lies
outside it. DT-26 (`DEFECT_TYPES.md` line 39) is that case: a sweep complete *"about the wrong set"*; its rule is to run
the sweep's pattern *"over the WHOLE module tree"*, compare the two sets, and list every hit outside the scope,
reconciled by arithmetic [checked]. For a scan whose subject lies outside the module, the whole tree is read here as
the whole of `src/` [reading].

- **A — the functions outside the module that call into it enter**, found first by a caller scan added to the
  generator and run over the whole of `src/` outside the module, not over C's 26 files alone, every hit outside the 26
  listed and reconciled by arithmetic (DT-26), and the scan checked once against a hand count before it carries load
  (#19); sized then. *Objective:* the seams where the score enters and the reading leaves are audited, not the rest
  of MuseScore's own code. *Principles:* P1 with a machine-made scope; DT-26's rule, read as above.
  *Meta level:* a measurement tool, then the audit's scope. *Cost:* one mechanical batch, then rows not yet known.
- **B — all 26 files whole.** *Objective:* the same seams, buried in MuseScore's own code, and none outside the 26.
  *Principles:* P1 at its widest; DT-26's scope unchecked. *Meta level:* the audit's scope. *Cost:* 4,148 rows, 1,832
  of them in `notationinteraction.cpp` alone.
- **C — C stays out.** *Objective:* the seams are never compared with L0's contract or with what the layers publish.
  *Principles:* DT-26's lesson unanswered. *Meta level:* none. *Cost:* none.

**Recommendation: A.** The same call extraction can serve question 1's settling step (which functions are reached
only through the legacy arm), so one batch may serve both [reading].

### Question 4 — the scope of `write-back`

**The facts.** §1.1 says the reading *"is written back into the score as Roman numerals and chord symbols"*; no block
of §5 is a charter for that act [checked by the session started 08:01: §1.1, lines 128 to 133; the brief's tag]. A
rule that does reach it: a derived fact is published once on its producing layer's output, and consumers read it
(`CLAUDE.md`, the corollaries). The tag holds 4 files, 20 functions, 309 branches, 576 rows, and the write-back parts
of `mixed` files and of C.

- **A — in the audit, as a consumer**: each row compared with the published facts it reads, after L3 and the
  voice-leading axis; the absent charter recorded once as a finding of the kind *"something missing"* for the fix
  plan. *Objective:* the text the user sees is checked to carry the reading the layers publish. *Principles:* the
  publish-once corollary; #6; §3.6's five-way verdict used as written. *Meta level:* the audit's scope. *Cost:* 576
  rows and C's write-back rows.
- **B — out, like the temperaments**: not part of the analysis. *Objective:* a fact recomputed at write-back would go
  unseen. *Principles:* §1.1 read narrowly. *Meta level:* the audit's scope. *Cost:* none.
- **C — a charter for write-back written first**, then audited against it. *Objective:* the strongest standard.
  *Principles:* writing a specification is not audit work (§3.6 constraints) [reading]. *Meta level:* a specification
  act inside the audit. *Cost:* a specification portion before the audit reaches it.

**Recommendation: A.**

### Question 5 — which rows make the first portion (ruling (2))

**The facts.** §2's second table. P9 and P10 order the work by layer; the fix plan starts from the facts taken from
the score (the standing file §4 item 4) [checked by the session started 08:01]. No per-function tag exists for the 25
`mixed` files: their reasons name functions in free text [checked by the same session]. DT-21 (`DEFECT_TYPES.md` line
33) requires that *"when a layer audit opens"* every file the table tags for that layer is re-verified *"AT THE
CODE"*, a wrong tag being a finding; it works at the grain of files and decides no function's layer [checked]. Whatever
is chosen, the first portion is cut after question 1's settling step, since P9 applies before the inventory.

- **A — L0 and L1 together, each `mixed` file placed whole by its first charter**: 20 files, 120 functions, 601
  branches, 1,270 rows. It carries with it the L2 functions of ten mixed files, L3 functions of four, voice-leading of
  two and measurement of two, which its sessions compare with those layers' specifications ahead of the order; it
  holds the four partly retiring R5 files and two `unclear` files (`regionanalyzer.cpp`, `harmonicsegmenter.cpp`), so
  its size moves with question 1 [checked by the first reader; relayed]. *Objective:* the first facts the rest depend
  on come first, with rows of later layers mixed in. *Principles:* P10 by layer at file grain only; DT-21's
  re-verification of each file's tag at the code. *Meta level:* the audit's order. *Cost:* no extra step.
- **B — first tag the functions of the 25 `mixed` files by layer** (one mechanical tagging batch under the same brief,
  with a second tagger's sample, run when the first portion opens so that it is also DT-21's re-verification of those
  files at the code), then the first portion is the L0 and L1 rows only. *Objective:* the same, with no later layer's
  rows in it. *Principles:* P9's and P10's *"layer by layer, in dependency order"* at function grain; DT-21.
  *Meta level:* a tagging batch before the audit. *Cost:* one batch; the portion's size is known only after it.
- **C — a random first portion drawn from all of A.** *Objective:* Sonnet's error rate measured on every kind of row.
  *Principles:* departs from P9's *"layer by layer, in dependency order"*. *Meta level:* the audit's order. *Cost:*
  none extra.

**Recommendation: B.** DT-21 decides tags file by file, not function by function, so under A the first portion would
audit L2 and L3 rows before their layers' turn, ahead of the order P9 and P10 set. The batch is mechanical work for
Claude Code with Sonnet (ruling (3)) and doubles as DT-21's re-verification of the mixed files.

### Question 6 — the threshold, and how often Sonnet's error rate is measured (ruling (2))

**The facts.** A row's verdict is in error when Opus, checking it in depth at the objects, disagrees (P6). #24: no
decision rests on a difference within the uncertainty. The upper bound of the 95% Wilson interval for a sample of 120
rows is 3.1% with no disagreement, 4.6% with one, 5.9% with two; with 73 rows, 5.0% with none; a 2% bound needs about
190 rows with none [checked by the session started 08:01, and by the first reader]. P6 already requires a measured
error rate for every layer certified [checked by the session started 08:01]. Ruling (2) sets one measurement, on the
first portion, with Opus writing the remaining rows if the rate passes the threshold. The only measurement so far is
the taggers' 17 of 20 on tags (interval 0.640 to 0.948), which is not this task [checked by the same session].

- **A — 5% per row, judged on the upper bound; a random sample of 120 rows per portion (every row of a smaller
  portion), drawn by a seed recorded first, checked by Opus**. Sonnet writes the next portion only while the bound is
  at most 5% (at most one disagreement in 120); above it, Opus writes the rest. Two parts go beyond ruling (2)'s text,
  and the user would be ruling them: the measurement in every portion, not the first alone (which P6's per-layer
  error rate asks for in any case), and Opus rewriting the rows of the portion that failed. *Objective:* the verdicts
  the fix plan works from carry a bounded error in every portion. *Principles:* #24 (the decision on the interval);
  #17 (b) (declared before the run); P6 per layer; ruling (2), extended as said. *Meta level:* the audit's conduct.
  *Cost:* 120 rows of Opus checking per portion, and the failed portion's rows rewritten.
- **B — the first portion only, as ruling (2) names it: 5% on the point estimate, 60 rows** (Opus takes over at four
  disagreements or more). *Objective:* three disagreements in 60 pass, and their interval reaches 13.7%.
  *Principles:* departs from #24. *Meta level:* the audit's conduct. *Cost:* 60 rows of Opus checking once.
- **C — as A, at 2% on the upper bound with 200 rows per portion.** *Objective:* the tightest bound. *Principles:* as
  A. *Meta level:* the audit's conduct. *Cost:* two thirds more checking per portion than A, and Sonnet passes only
  with no disagreement in the 200.

**Recommendation: A.** The 5% is a judgment [reading]: the round value a sample Opus can check in one sitting can
establish.

## 4. The questions

1. **Which code P9 exempts:** A, B, C or D? *Recommended: B* — only the code OI-180's live map and its legacy path
   name, settled function by function first; code only R1 to R10 names is audited, its verdict recording RETIRES(R<n>).
2. **Do the measurement tools enter:** A, B or C? *Recommended: B* — the 45 files outside the flagged class and the
   one held by a caller; the 98 others wait for their fact check.
3. **Does the code outside the module that calls into it enter:** A, B or C? *Recommended: A* — found by a caller scan
   over the whole of `src/`, reconciled as DT-26 requires.
4. **The scope of `write-back`:** A, B or C? *Recommended: A* — audited as a consumer of the published facts, after
   L3 and the voice-leading axis; the absent charter recorded once as a finding.
5. **The first portion:** A, B or C? *Recommended: B* — the mixed files' functions tagged by layer first, then the L0
   and L1 rows only.
6. **The threshold:** A, B or C? *Recommended: A* — 5% on the upper bound, 120 rows per portion checked by Opus, the
   two extensions of ruling (2) named.

## 5. Its check

The first fresh reader's findings and their answers: `records/cowork/audit_sizing/cut_surface_fresh_reader_findings_2026_12_16.md`.
The corrections reader (one fresh subagent, given the corrected surface, the answers and the sources at the
current commit, asked to check the corrected passages only) upheld one finding of the first kind: the 50 files and
4,284 rows had been given as a bound on what the settling step of question 1 reads, and the six-item map names code
outside them. Corrected in §2 and question 1; question 1's recommendation rests on #18, not on that size, and is
unchanged. Its seven findings of the second kind are corrected at their passages. Under the standing file §1 item
27, no further reader runs. The answers: the findings file's last section.

## 6. What this surface does NOT do

It writes no dispatch, no rule wording and no edit list; it runs nothing; it changes no algorithm, specification,
measurement tool, gate or committed reference; it edits no tracked file; it allocates no decisions-register
identity.

*Provenance: Cowork, 2026-12-16 (Stockholm), `claude-opus-5-5`. The session started 08:01 read: the progress file;
the taggers' brief; the audit's standing-reads surface whole; the committed tag tables, file list, counts, agreement,
and the function and branch extraction files, recounted by script; through `git show`, the run's report, the
dispatch's §0 and acts 2 to 6, the rulings log's four entries of 01:39, the standing file §1 and §4 items 1 to 5,
`cowork_audit_protocol.md` lines 1 to 176, the roadmap lines 25 to 34 and 172 to 206, `docs/decoder_design.md` lines
1 to 26, `docs/redesign_plan.md` lines 68 to 90, `docs/layer_audit_plan.md` §4, `FRAMEWORK.md` lines 128 to 133, 753 to
778 and 793 to 801, `docs/rules/conventions.md` lines 300 to 340, the caller check's candidacies. The session started
08:38 read, through the file tools on staged copies: the progress file, the draft, the first reader's findings, the
standing file §1 to §4, `OPEN_ITEMS.md` (the rows of OI-65, OI-175, OI-180, OI-182, OI-196, OI-205, OI-206, OI-235,
OI-259, OI-261, OI-288, OI-308), `open_items/OI-65.md`, `OI-180.md` and `OI-259.md`, `cowork_prefit_gates.md` lines
160 to 200, `cowork_audit_protocol.md` lines 120 to 176, `DEFECT_TYPES.md` lines 33 and 39, the rulings log's 01:39
entries for questions 2 to 4; through `git show` and `git grep` on the current commit: the phase-definition surface
lines 195 to 215 and 340 to 390, `docs/decoder_design.md` lines 17 to 25, `docs/redesign_plan.md` lines 70 to 78, the
declarations of the five legacy names, `tools/batch_analyze.cpp`'s `--joint-inference` lines, and, by script, the tag
table, the file list and the caller check's measurement class.*
