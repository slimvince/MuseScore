# Decision surface — what the audit's sittings read, who carries out its passes, and on which model (ruling 5 of 2026-11-27), 2026-12-16

> **STATUS: DECISION SURFACE; RULED "as recommended" by the user, 2026-12-16, 01:39: question 1 A, question 2 B,
> question 3 A, question 4 B (`records/cowork/rulings/cowork_rulings_log.md`, the four entries of that time).** *Former
> wording, kept:* "DECISION SURFACE, NOT RULED. It needs no check after it is presented, so it ends with all its
> questions, each with its recommendation; they may be answered together, or *as recommended*, and a question the user
> wants to take alone is then put alone (the standing file §1 item 22)."
> Cowork, 2026-12-16 (Stockholm), the session started 01:25 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, at the current commit `ba72321172…` (`master` and `origin/master` the same, as the progress file
> records). The full form, because the user named this kind of surface (the standing file
> `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §1 items 9 and 22). This is the audit's opening surface
> in the sense of the ratified retrospective's §7 (the rulings log, 2026-12-15, 18:52): it carries §5 items 1 and 6
> and R-11 of `cowork_measurement_design_phase_retrospective_2026_12_15.md`.
>
> **Documentation and algorithm, kept apart.** This surface sets procedure only: what each sitting of the audit reads,
> who carries out the audit's passes, on which model, and which recorded lessons bind how the audit is run. **It
> changes no algorithm, and no question on it changes one.** The method currently decided is the one the standing
> file's §3 states: the five analysis specification files at the blobs it names, with the measurement-design file beside them. The
> pre-audit run's gathered list has since edited these files; the standing file's §4 item 3 records that run's lists as
> documentation fixes [relayed].
>
> **Labels**, kept on the claims that carry a decision: [checked] read at the object by this session; [relayed] taken
> from a record not re-read at its own home; [reading] this session's inference, the user's to correct.

## 0. What is being decided, from the beginning

**The audit** is the sixth and last of the phases the user ruled on 2026-08-15. Its definition,
`ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md` §3.6 [checked, lines 349 to 375], in plain words:

- *Purpose:* compare the code with the derived specifications, disagreement by disagreement, and decide at each one
  whether the code is wrong, the specification is wrong, both are wrong, both are right in different ways, or
  something is missing entirely; the result is the complete list of findings the fix plan works from.
- *Inputs:* the code (the audit's subject); the derived specifications; the audit questions set aside by every earlier
  phase; the examination set carried by name (the changed passage in `docs/scoring_model.md` that the July screen found
  influenced by the code, and the fifteen changed passages it could not clear); the 20 test members derived from the
  specifications, recorded at the batch-return ruling §1 as three-way comparison points (specification, test, code);
  the open-items detail files as the feed of questions.
- *Postcondition:* finding issues is exhausted with measured coverage (every channel enumerated, every miss rate
  measured, every finding entered as an open-items row), ending in a bounded statement of how far the code can be
  trusted.
- *Constraints:* no fix is designed or applied during the audit; no specification is amended to match the code; a
  saved earlier result is never read as evidence of correctness; every audit measurement writes down its expectations
  before it runs, and a surprise is a STOP (#13).

**Ruling 5 of 2026-11-27**, as the standing file's §1 item 9 applies it: when a new kind of work begins, its standing
reads go to the user as a decision surface first, and with every change of task character the procedure, the reading,
the model and the ambition are optimized for the task, with mechanical work moved into tools (the user's rule of
2026-12-02: maximum progress, minimum credits, *"without too much sacrifice in regards to prime objective"*).

**What this surface does not decide:** how the audit is cut into pieces of work and in what order. That needs the size
of the audit's inventory first (§1 item 11), and goes on a surface of its own after this one, as the measurement-design
phase had its granularity surface after its reads surface.

**Two terms used below.** A *pass* is one complete run of the audit's method over its inventory: the protocol
`cowork_audit_protocol.md` names a blind first pass and a second pass with the catalog (P8). An *executing session* is
a Claude Code or Codex session that carries out a written dispatch; a *Cowork sitting* is a session like this one,
which writes and checks dispatches and puts decisions to the user.

## 1. What the record already settles, stated so it is not asked again

Each item follows from a rule already made. The user overrules any of them by saying so.

1. **Ruling 5 reaches the audit.** The standing file's §4 item 4 names this surface as the audit's first act
   [checked].
2. **What every Cowork sitting reads at its start** stays as now: `records/cowork/progress.md` whole (capped at
   10,000 bytes by `tools/audit/size_cap_check.py`); the session-start comparison of `STATUS.md`, `DECISIONS.md` and
   `tools/audit/nongating_apparatus_rows.json` against the values it records, a changed file read in full; the standing
   file's §1 and §4 with the lists under §4 (the file is 49,792 bytes); its §3 by a sitting that puts a ratification
   question; its §2 by a sitting that writes an edit list (the standing file §1 items 6 and 7) [checked: the standing
   file; the sizes by `git cat-file -s` at the current commit].
3. **The audit's own definition** is read by the first sitting of each kind of work in the audit: §3.6 and §3.8 of the
   phase-definition surface (lines 349 to 375 and 385 to 394), not the surface whole.
4. **The implementation-blind rule does not bind the audit.** §3.8 binds it on *"every deriving session"*; the audit
   derives nothing and the code is its subject (§3.6, *Inputs*) [checked]. §3.6's *NOT DONE* and *NOT ALLOWED* lists
   bind every sitting and every executing session of the audit.
5. **The audit's method is `cowork_audit_protocol.md` P1 to P10** (lines 11 to 176; the file is 122,030 bytes): a
   machine-generated total inventory (P1), a closed set of verdicts with *"no issue"* a recorded claim (P2), both
   directions, specification to code and code to specification (P3), the fire rate of every branch counted (P4), a
   blind second pass (P5), a measured residual error rate (P6), the catalog of known defect types `DEFECT_TYPES.md`
   (P7), two passes, blind first and catalog second (P8), no audit for code about to be deleted (P9), and audit by layer
   once a layer's pieces are in place (P10). It was user-ratified for the layer audits of July and states itself as
   *"One protocol, reused by every layer audit (#6)"* [checked, line 9]. It is read at lines 1 to 176 by every Cowork
   sitting that writes or checks a pass's dispatch or adjudicates a pass's verdicts. The dispatch protocol below line 180
   is not a standing read; what a dispatch writer reads of it stays as the standing file's §2 and the route C
   instructions give it [reading].
6. **The five-way verdict of §3.6** (code wrong, specification wrong, both wrong, both right differently, something
   missing) is the verdict on a disagreement; P2's rubric is the verdict on a row of the inventory. The two do not
   replace each other: a row's disposition can find a disagreement, which then takes one of the five [reading]. How a
   disagreement is classified and adjudicated is the subject of `cowork_spec_code_audit_adjudication_method.md` (7,307
   bytes), which P3's pointer states is *"NOT ratified, NOT a specification and NOT an authorization"* [checked, lines
   66 to 74]. It is an untrusted source, read by the writer of the next surface, which puts the classification method
   to the user.
7. **Reads for the work itself follow the rule of 2026-11-27, 20:45** (only what the work needs, at the ranges it
   quotes or applies):
   - the derived specifications, each at the statements a pass compares, never whole (the L0/L1 file 151,126 bytes,
     L2 260,570, L3 291,261, the voice-leading axis 200,473, the measurement-design file 710,627, `FRAMEWORK.md`
     207,903) [checked: `git cat-file -s`];
   - the code at the rows of the inventory a pass dispositions;
   - `docs/score_inventory.md` at the corpus a question concerns (`CLAUDE.md`'s table);
   - `cowork_design_doc_template.md` and `docs/rules/conventions.md` by a sitting that writes a surface;
   - `OPEN_ITEMS.md` (371,449 bytes) never whole; its detail files at the rows a pass takes up (but see §2, question 1,
     on when they may enter);
   - `ARCHITECTURE.md` (533,169 bytes) not a standing read: it describes the implementation, and under §3.6 the
     standard the code is compared with is the derived specifications [reading]; it is read only where a question
     quotes a line of it.
8. **Not read, unless a question quotes a line of it:** `STATUS_ARCHIVE.md`, `DECISIONS.md` whole, the ruling records
   whole, the blind derivations and their briefs, the comparison reading files.
9. **Published research** is read by tool and checked at the paper where a claim carries load (the standing file §1
   items 15, 17 and 23).
10. **The ambition is the one §3.6 rules**: its postcondition and P1 to P10 whole. No reduction is proposed here. A
    reduction would need the inventory's size and the cost per row, neither of which is known; if one is wanted, it is
    put on the next surface with those values. #8's gate is unmoved.
11. **What is known of the size** [checked at the current commit]: `src/composing/` holds 190 C++ source and header
    files, 3,262,005 bytes in all, of which 129 lie outside `src/composing/tests/` (1,996,973 bytes); its 255 tracked
    files come to 4,126,805 bytes. *Corrected 2026-12-16 (the session from 01:40, at the blobs by `git ls-tree -l`);
    former wording, kept: "190 C++ source and header files, 4,126,805 bytes in all", a total that is all the tracked
    files. Corrected again by the session from 01:50, the count of tracked files at `git ls-tree -r` on the current
    commit: 255, where the first correction said 256.* The existing inventory generator `tools/audit/gen_inventory.py` (last changed
    2026-07-28) tags files by the layers of July (`l1l2`, `l3`, `l4`, `l5`, with measurement tools under `tools/` in
    `l5`), not by the layers of the derived specifications (L0/L1, L2, L3 and the voice-leading axis). The tag table
    is authored, and `DEFECT_TYPES.md` DT-21 records that such tags are *"best-guesses, never established at the code"*
    [checked]. So the first measurement of the audit is the inventory itself, under tags derived from the specifications
    in force; its row counts then size the passes.
12. **The model for Cowork sittings** is Opus (`claude-opus-5-5`), for surfaces, dispatches and adjudication (the
    standing file §1 item 23). The model for the executing sessions is §2's questions 1 to 3.
13. **What is carried to the audit**, listed so that none of it is taken for a new finding. These are inputs, not questions
    here:
    - the standing file's Owed item 5 (i) (the external audit's finding 10, rows S-9 with S-43 and S-10 with S-13, about
      statements of the L0/L1 specification) and Owed item 9 (the catalog content rows 46.14 and 57.453 wait on; D-406
      and D-341; the decisions-register status of D-033, D-034 and D-472; Δ7);
    - §C5.22 and §C5.23 of the measurement-design file (a comparison and audit questions; the standing file's Owed item
      16) [checked], and its §C6.16 and §C6.17 (a comparison and audit questions of the voice-leading portion)
      [reading: by what the standing file's §4 item 3 calls them]; the remainder of OQ-M3 with audit question A3 (R-11,
      as ruled 2026-12-09, 15:33);
    - R-11 destination (a), ruled 2026-12-15, 18:52: OQ-M17, OQ-M18, OQ-M19, OQ-M21 and the classes L3-S30 publishes
      at a boundary beside an augmented sixth, as known gaps of the audit's standard, settled at the fix plan's block
      for their layer;
    - the pre-audit run's test of item 8 (the shell hook refused `Get-Item STATUS.md` before it ran;
      `records/cc/reports/cc_report_pre_audit_run_2026_12_15.md` §9) [checked];
    - the retirement caller check, which now stops with *"43 member(s) of the live population have no base name in
      the tracked tree … measure again with --at at a commit that carries them"* (the same report, §5) [checked]. It
      bears on P9's split of retiring code from surviving code, so it belongs to the next surface [reading];
    - the pre-audit run's finding (1): the word *figure* for a written Roman numeral in the OI-385 row and its detail
      file, documentation only, for the next gathered list of documentation fixes.
14. **Owed item 5 (ii) is not put on this surface.** It asks whether the reading file's transfer list (§10) gets an
    entry for the remainder of Row 3.5 (iii), which Ruling 2 of
    `records/cowork/rulings/cowork_rulings_2026_11_11_l3_application_release_part2_sitting.md` leaves *"not decided
    here"*, naming it the same open point as the working list's item (xxxvii) [checked, lines 76 to 77]. It is a
    documentation question about a closed phase's record, not about the audit's reads, and the record may already
    answer it at item (xxxvii), which this session did not open. A question this side can settle by a look-up is not
    put to the user first (`docs/rules/conventions.md`, the decision-surface order, step 2). The look-up goes to the
    writer of the next surface, which puts the point only if a real choice remains. The placement list's own word for
    the destination was a reading [checked: its §1 row 5 (ii)].

## 2. The choices that remain

### Question 1 — who carries out the blind passes, and so what they read

**The facts.**

- P5: the primary auditor receives the inventory and rubric and *"NO list of suspects"*; and, user-ratified
  2026-07-28, *"A WITHHELD FINDING NEVER ENTERS A MANDATORY SESSION-START READ"*; before a blind pass is dispatched,
  every required read and the dispatch body are cross-checked against every withholding requirement [checked, lines
  87 to 104]. P8: the first pass runs with the catalog withheld [checked, lines 128 to 130].
- The mandatory start reads of a Cowork sitting name suspects. The standing file's §4 Owed item 7 names
  `tools/dcml_parser.py`, `_compute_root_pc`, as a suspected reading of a sharp before a lower-case vi or vii in minor
  [checked, line 350]; the progress file names the new open-items row OI-385 [checked]. The July audits included the
  measurement tools (the layer `l5`) [checked: `gen_inventory.py`'s docstring], and the grading tool is one the audit's
  comparisons depend on [reading].
- `DEFECT_TYPES.md` is itself full of named instances: DT-23 names the same `_compute_root_pc` [checked]. `CLAUDE.md`'s
  self-check reads it after every coding exercise, document edits included [checked: `CLAUDE.md`, its last section].
  A first-pass session that ran the self-check before its verdicts were fixed would read the withheld catalog.
- The open-items detail files are §3.6's question feed, and each row records an issue already known [reading].
- `DEFECT_TYPES.md` DT-20 records this shape as a defect type of its own: a required read that leaks what a blinding
  requirement withholds; the July pass 2 of the L1/L2 audit was only partly blind for that reason [checked].
- The first pass of the July review of the joint estimator ended in a freeze commit (`0ea3d31204`, 2026-07-28,
  *"pass 1 FREEZE … blinding boundary"*) [checked: the commit's subject; its content not read].

**A — the blind passes are carried out by executing sessions; Cowork sittings keep their reads.** Each blind pass is a
dispatch to a Claude Code session (or, for the second pass, a fresh session of another kind), which boots from
`CLAUDE.md` and its dispatch alone. The dispatch names its reads, and a script cross-checks them and the dispatch body
against every withholding requirement before it is released (P5, DT-20). The open-items detail files, the carried
list of §1 item 13 and `DEFECT_TYPES.md` enter with the second pass, not the first. A first-pass session makes its
freeze commit before it runs `CLAUDE.md`'s self-check, so the catalog is read after its verdicts are fixed (P5's
*"opened only after the freeze commit"*). Cowork sittings write, check and adjudicate, with their start reads as now.
- *Towards the ultimate objective (#4):* keeps the blind pass able to find what nobody suspected, which is the
  protocol's reason for existing (P1, the PC-1 lesson); a defect that our side's priors would not look for is still
  found.
- *Towards the guiding principles:* keeps P5 and P8 as ratified; the cross-check is DT-20's detection made a script
  (the standing file §1 item 24, checks by tool); #19, the blind pass's recall is measurable only if it was blind.
- *Meta level:* acts on the audit's conduct. One new script (the cross-check), checked once against a hand check
  before it carries load (#19).
- *Cost:* the lowest of the three that keep blinding [reading]: no new boot file, no edit of the progress or
  standing file. Each blind dispatch is checked by script before release.

**B — fresh Cowork sittings carry out the blind passes from a curated boot list.** A short boot file is written for
them; the carried items are moved out of the progress file and the standing file into a separate file, with a pointer
left behind, for as long as a blind pass is open.
- *Towards the ultimate objective (#4):* the same blindness as A.
- *Towards the guiding principles:* P5's pointer pattern, applied to two files; but the progress and standing files
  stop being the one place where the state is read, for the length of the audit (#6 strained).
- *Meta level:* acts on the governance apparatus: a new boot file, a move of record content and its reversal.
- *Cost:* higher than A [reading]: the boot file, its check, two record moves, and a Cowork sitting per pass.

**C — blinding set aside for this audit.** One pass, with the catalog, the carried list and the open-items feed read
from the start. It needs the user's ruling, entered in `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2 as an amendment for the
audit phase.
- *Towards the ultimate objective (#4):* finds the known types and the carried suspects quickly, but the protocol's
  own record says a search led by priors chose its coverage (lines 3 to 9: PC-1's premise was invisible to every sweep),
  and the audit's recall of what was not suspected could no longer be measured.
- *Towards the guiding principles:* departs from P5 and P8 by ruling; P6's measured error rate would then measure
  agreement between passes that share the same anchors [reading]; #19 weakened for the audit itself.
- *Meta level:* one amendment of the governance record.
- *Cost:* the lowest in passes: one instead of two.

**Recommendation: A.** It keeps the protocol as ratified at the smallest cost, because executing sessions do not boot
from the Cowork record at all. C saves one pass but makes the audit's completeness unmeasurable, which is what the
postcondition asks for. B buys nothing over A.

### Question 2 — on which model the executing sessions write the per-row verdicts

**The facts.** The standing file §1 item 23 gives Opus to *"design, derivation and decisions"* and Sonnet or Sol 6.2
to mechanical batches [checked]. A verdict for each row of the inventory (P2) is judgment, not mechanical [reading].
P6 makes the audit's completeness a measured number: a random sample of rows is verified in depth at the objects, and
the disagreement rate is the audit's error estimate [checked, lines 106 to 114]. The number of rows is not known
(§1 item 11), so the cost of either model is not known.

**A — Opus for every verdict pass**, as the standing file's rule reads.
- *Towards the ultimate objective (#4):* the strongest model on the judgment that decides what the fix plan works
  from.
- *Towards the guiding principles:* the rule as written; P6 still measures the result.
- *Meta level:* acts on the audit's conduct; no new act.
- *Cost:* the highest in credits, by a factor not established here.

**B — Sonnet first, on the first portion of the inventory; its error rate measured by P6's sample, verified by
Opus; Opus for the remaining rows only if that rate exceeds a threshold declared before the portion is run.** The threshold is
put on the next surface, with the inventory's size.
- *Towards the ultimate objective (#4):* the model is chosen by a measured error rate, not by assumption; if Sonnet's
  rate is too high, Opus takes over before most rows are done.
- *Towards the guiding principles:* #19 (the cheaper executor is established on our own rows before it carries load);
  #17 (b) (a written prediction, the threshold, before the measurement); the user's rule of 2026-12-02.
- *Meta level:* acts on the audit's conduct; one extra decision (the threshold).
- *Cost:* lower than A if Sonnet's rate is acceptable; about A's plus one portion if it is not.

**C — Codex with Sol 6.2 for the verdicts.**
- *Towards the ultimate objective (#4):* untested on this kind of judgment.
- *Towards the guiding principles:* the user's own words of 2026-12-03 give Sol 6.2 *"mechanical work"* [relayed:
  the standing file §1 item 23]; this is not mechanical work.
- *Meta level:* acts on the audit's conduct.
- *Cost:* uses no Claude credits; every result an untrusted draft checked at the files (the standing file §1 item 23).

**Recommendation: B.** It answers the user's rule of 2026-12-02 by measuring, on our own rows, whether the cheaper model
is good enough, and P6 already requires the measurement. A is safe but spends without knowing it must. C goes against
what the user said Sol 6.2 is for.

### Question 3 — which mechanical batches go to Codex (the retrospective's §5 item 6)

**The facts.** The retrospective proposed that this surface say which of the audit's mechanical passes, if any, go to
Codex with Sol 6.2, since the user wants such work handed there when Claude credits run low (his profile, 2026-12-03)
[checked: the retrospective §5 item 6]. Claude Code does every git act (the standing file §1 item 2); what Codex
delivers is an untrusted draft, checked at the files (§1 item 23). Which mechanical batches the audit has (the
inventory generation, the fire-rate counts of P4, the signature scripts of P8's second pass) is fixed by the next
surface [reading].

**A — Claude Code with Sonnet by default; Codex with Sol 6.2 when the user says Claude credits are low,** then for
any mechanical batch that makes no commit, its output landed and committed by Claude Code.
- *Towards the ultimate objective (#4):* neutral; both are checked at the objects.
- *Towards the guiding principles:* the user's stated condition, as he stated it.
- *Meta level:* acts on the audit's conduct.
- *Cost:* no extra hand-over while credits last.

**B — Codex by default for every mechanical batch that makes no commit.**
- *Towards the ultimate objective (#4):* neutral.
- *Towards the guiding principles:* within §1 item 23; goes further than the condition the user gave.
- *Meta level:* acts on the audit's conduct.
- *Cost:* saves Claude credits on every such batch, at one more hand-over and one more check each (Codex's output
  landed by Claude Code, then checked by a Cowork sitting).

**Recommendation: A.** It does what the user said, when he said it; the user switches any batch to Codex at any time.

### Question 4 — which recorded lessons become rules of how the audit is run (the retrospective's §5 item 1)

**The facts.** `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §3 holds four pending proposals, unruled since 2026-08-28
[checked, lines 99 to 128]. The ratified retrospective routes them to this surface, *"each the user's to rule"*: DT-17,
DT-20, DT-21, DT-22 and DT-26 of `DEFECT_TYPES.md`, C31's half (a) and C40's method half, each as a proposed constraint
or stop rule of the audit; C45's reading three to stay pending until tuning; the other DT rows absorbed, since the
self-check reads `DEFECT_TYPES.md` after every coding exercise [checked: the retrospective §5 item 1]. What each says,
in plain words [checked at each row]:
- DT-17: a specified behavior that was never coded and fails quietly; found by P3's specification-to-code direction.
- DT-22: a built mechanism that omits or contradicts a fixed rule of the ratified design; found by P3, rule by rule.
- DT-20: a required read that leaks what a blinding requirement withholds (Question 1).
- DT-21: a file given the wrong layer in the inventory's tag table; every tag re-checked at the code before a layer's
  audit inherits it.
- DT-26: an enumeration complete only inside a scope nobody checked; the pattern is rerun over the whole module tree
  and the remainder reconciled arithmetically.
- C31 (a): a group of residual errors named for an assumed cause is not trusted as a division of the errors.
- C40's method half: a benefit predicted from structure is graded against the prediction, and the way the mechanism
  fails is predicted too.

**A finding of this session that bears on the choice** [reading]: DT-17 and DT-22 describe kinds of defect in the code.
Written as rules that bind every pass, they would hand the blind first pass a portion of the catalog P8 withholds. P3
already requires the first pass to locate every specified behavior and rule in the code without naming defect types
[checked, lines 57 to 64]. DT-20, DT-21, DT-26, C31 (a) and C40 bind how passes are written, scoped and graded, not
what defects to look for, so they can bind the first pass without anchoring it. Each written rule must state the rule
without its recorded instances, which name suspects.

**A — as the retrospective proposes:** all seven become rules of the audit.
- *Towards the ultimate objective (#4):* every lesson binds; the first pass is partly anchored on two defect types.
- *Towards the guiding principles:* the routing as ratified; strains P8's withheld catalog.
- *Meta level:* acts on the governance record (entries in `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2).
- *Cost:* seven wordings for the user and one edit list.

**B — as proposed, except DT-17 and DT-22,** which stay catalog signatures for the second pass only (P8), the first
pass covering them through P3's specification-to-code direction.
- *Towards the ultimate objective (#4):* every lesson binds where it can without anchoring the blind pass, so the
  blind pass can still find new defect types.
- *Towards the guiding principles:* P8 and P3 kept whole; the routing ruled on 2026-12-15 is answered row by row, as
  the retrospective says it is the user's to do.
- *Meta level:* acts on the governance record.
- *Cost:* five wordings for the user and one edit list.

**C — none written as rules now;** all seven stay in the catalog or pending, and are taken up when the next surface
writes the passes.
- *Towards the ultimate objective (#4):* the lessons bind only through whoever writes each dispatch.
- *Towards the guiding principles:* leaves a ruled routing unanswered a fourth phase running.
- *Meta level:* no act now.
- *Cost:* none now; the question returns.

**Recommendation: B.** In every case the wordings themselves are not adopted here: they go to the user with the edit
list that writes them (the standing file §2 item 5). C45's reading three stays pending, and the other DT rows are
recorded as absorbed, as the retrospective proposes.

## 3. The questions

1. **Who carries out the blind passes:** A, B or C? *Recommended: A* — executing sessions booted from `CLAUDE.md` and
   their dispatch, the reads cross-checked by script, the catalog and the carried list entering with the second pass.
2. **On which model the per-row verdicts are written:** A, B or C? *Recommended: B* — Sonnet on the first portion,
   its error rate measured by P6's sample, Opus for the remaining rows only above a threshold declared first.
3. **Which mechanical batches go to Codex:** A or B? *Recommended: A* — Claude Code with Sonnet by default, Codex
   when you say Claude credits are low.
4. **Which recorded lessons become rules of how the audit is run:** A, B or C? *Recommended: B* — DT-20, DT-21,
   DT-26, C31 (a) and C40's method half; DT-17 and DT-22 stay catalog signatures for the second pass.

## 4. What this surface does NOT do

It does not cut the audit into pieces of work or order them; it writes no dispatch, generates no inventory, and runs
nothing; it changes no algorithm, specification, measurement tool, gate or committed reference; it writes no wording
of a new rule; it edits no tracked file; it allocates no decisions-register identity.

*Provenance: Cowork, 2026-12-16 from 01:25 (Stockholm), `claude-opus-5-5`. Read through the file tools on staged
copies: the progress file; the standing file whole; the phase-definition surface lines 48 to 207 and 349 to 418;
`cowork_audit_protocol.md` lines 1 to 240; the measurement-design phase's reads surface whole; the placement list
whole; the retrospective lines 268 to 357; the rulings log's entry of 2026-12-15, 18:52; the pre-audit run's report
lines 52 to 191; `docs/rules/conventions.md` lines 40 to 110 and 296 to 340; `DEFECT_TYPES.md` lines 20 to 47;
`PHASE_CONSTRAINTS_AND_STOP_RULES.md` §3; the findings-candidates file at C31 and C40; `cowork_rulings_2026_11_11_l3_application_release_part2_sitting.md`
lines 55 to 89. Device shell: `stat` for the session-start comparison, `git rev-parse`, `git ls-tree`,
`git cat-file -s`, `git grep` and `git show` on the current commit, and `git log -1` on one path.*
