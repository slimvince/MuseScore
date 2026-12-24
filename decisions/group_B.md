# Decisions group B — The notation output surface and the record path

> **GENERATED FILE — do not hand-edit.** Part of the decisions register: the index,
> the how-to-read guide and the terms table are `DECISIONS.md` (repository root);
> the source of record is `tools/audit/decisions/backbone_decisions.json`; the
> generator is `tools/audit/decisions/gen_decisions_register.py`. To change an
> entry, edit the data and regenerate.

### D-009 — The notation record is the ONE surface the in-app path reads, and it never re-decodes

> assembles the ONE surface the in-app notation path will read (Decision A2), from the
> decode outputs + the decode's prior inputs + the compiled-in provenance — it NEVER re-decodes and never reads the
> score.

**In plain words.** Everything the program shows you about harmony in the score comes from one assembled result. Nothing downstream re-runs the analysis or looks at the notes again.

**Why.** Stated constraint, ARCHITECTURE.md:130 and :71-72 - the seams read the record as pure views (#6, one path per concern): the record never re-decodes and never reads the score, so there is exactly one place the in-app answer comes from.

**Status.** LIVE · date not stated · ratifier not stated

**Home.** `ARCHITECTURE.md:82-84`

**Provenance.** ARCHITECTURE.md:73 names 'Decision A2' and cites cowork_notation_output_contract.md §3.1-§3.4 ★ THE DECIDING ACT RECOVERED AND KEPT (user's ruling of 2026-08-16, cowork_rulings_2026_08_16_preparation_return.md §3 (B1)): a passage at `ARCHITECTURE.md` line 11, carrying a user-act marker, a ratification event named and matching the decisions register's own recogniser `Decision A2`, reads — "**★★ AS-BUILT (the OI-178 adoption, user-ratified 2026-07-26, option 1 — STAGED SCOPE): the joint estimator is now the PRODUCTION inference layer on the batch/corpus surface.** As-built module `src/composing/analysis/joint/`: the **L1 fact adapter** (`jointfactadapter` — score → `Piece` from the published `notemodel::notatedNotes()` tie-unresolved surface + the score's structural facts, per the OI-180 sanction: no module-private raw-note walk); the **event lattice + exact block-factorized semi-Markov Viterbi decoder** (`jointdecoder`) with the ratified **§5 total-order tie-break**; the **factor log-probability provider** (`jointadapter` — the ten-factor log-linear score, Katz leftover option 2a); the frozen generative **tables** (`jointtables` — the committed all-326 `tables_all.json` / `note_tables_all.json` / `factor_presence_all.json` / `fermata_boundary_addendum.json`); and the **wei" The act is quoted from `tools/audit/deciding_act_recovery.json`; no other field of this entry is touched.

### D-010 — The switch - the record path is the production in-app notation analysis

> flipped `useJointNotationRecord`'s default to **ON**.

**In plain words.** Since 27 July 2026 the harmony you see inside the program is produced by the joint estimator. The old path is still compiled in but is only reachable by explicitly turning the new one off.

**Why.** Measurement, ARCHITECTURE.md:246-251: every legacy->record difference in the refreshed pipeline-snapshot goldens was reconciled to the P6 classified taxonomy - 0 unexplained, 0 input-scoping, the non-flag-gated surfaces byte-identical - with the P6 report and the OI-178 adoption record cited as the switch's preconditions.

**Status.** LIVE · decided 2026-07-27 · ratified by user

**Home.** `ARCHITECTURE.md:250`

**Provenance.** ARCHITECTURE.md:239; CLAUDE.md gate block (A) 'STAGED SCOPE - CLOSED AT THE NOTATION SWITCH'; confirmed at composingconfiguration.cpp:178 Val(true)

### D-011 — The producer decodes the WHOLE score once, and does not cache

> As built, the producer decodes the WHOLE score once per call (the bounded working
> span of D-030 is not yet built, OI-212); the analysis is deterministic (D-681); the record store of the ruling of 2026-12-21 11:45 keeps a
> record between calls.

**In plain words.** Every request analyses the entire score from the beginning, every time, and nothing is remembered between requests.

**Why.** Recorded for the no-caching half only, ARCHITECTURE.md:119-120: a cache is 'a later, measured concern - #17's funnel, not built speculatively'. The whole-score extent itself has no recorded derivation (open_items/OI-210 records that the last ruling on extent went the other way).

**Status.** SUPERSEDED BY Q2 (a) of the entry of 2026-12-23 17:52 in `records/cowork/rulings/cowork_rulings_log.md` · date not stated · ratifier not stated

**Home.** `ARCHITECTURE.md:126-128`

**Provenance.** Recorded as specification, no ratification named. Conflicts with D-030 (bounded context) - see OPEN_ITEMS OI-210 (the extent question) and OI-212 (the whole-score analysis input); the no-caching half is OI-203 (the deferred record cache) and OI-213 (the per-command multiplier) ★ THE DECIDING ACT RECORDED AND KEPT (user's ruling of 2026-08-17, cowork_rulings_2026_08_17_residue_sitting.md §2 (Ruling 2) — a ratification of a document reaches the decisions that document carries): the recovered act ratifies `OPEN_ITEMS.md`, and that document carries this entry's own subject recogniser the entry's own identity at line 205, reading — "| OI-238 | §5.13's analyze-at-tick path table predates the record arm: it asserts "no path-selection flag" while a flag selects between two arms, and its entry-point list describes the arm that is not running | `ARCHITECTURE.md:3688-3690` states "no path-selection flag"; `notationcomposingbridge.cpp:728-738` branches on `useJointNotationRecord` (default ON, `composingconfiguration.cpp:178`) and returns from the record arm before any legacy code. Sharper consequence: the table's `analyzeHarmonicRhythm(score, start, end, …)` row is the only place a reader is told an analyze-at-tick path takes a TIME RANGE — on the record arm no such narrowing exists (D-011), which is the [[OI-212]] input-scope question arriving on the note seam through a stale table. Third item the table should record: D-063's revisit trigger was never discharged AND the P4 fallback is now unreachable from the production f" The match is quoted from `tools/audit/ratified_document_check.json`; no other field of this entry is touched. ★ USER RULING 2026-12-23 17:52 (Q2 (a) of the entry of 2026-12-23 17:52 in `records/cowork/rulings/cowork_rulings_log.md`, the user's words "all as recommended"; written by run 9 of the fix plan, piece T, and held there, `records/cc/reports/run9/held/T-1.md`; landed by run 10 of the fix plan, piece T, `records/cc/instructions/cc_instruction_fix_plan_run10_2026_12_24.md`, on Q4 of the entry of 2026-12-24 09:28 in the same log): "D-011's whole-score and no-caching halves are retired; "the analysis is deterministic" is kept as its own entry." The whole-score half is SUPERSEDED BY D-031 (an explicit whole-score request: select all, the batch tool, the gate), with D-030 (cost scales with the working span, not the whole score); the no-caching half is SUPERSEDED BY D-030 and the ruling of 2026-12-21 11:45 in the same log (the record cache); its determinism is kept as its own entry, D-681. This settles the conflict rowed as OI-430 (was live). The quoted wording, its home and the 2026-08-17 deciding-act stamp above are kept (#12); `ARCHITECTURE.md:126-127` is not changed by this act, because that paragraph is the as-built record and the code still analyzes the whole score (OI-212). ★ Verbatim RE-TAKEN 2026-12-24 (run 10 of the fix plan, piece T, `records/cc/instructions/cc_instruction_fix_plan_run10_2026_12_24.md`, on Q4 of the entry of 2026-12-24 09:28 in the same log; the form of D-058 and D-101): the sentence this entry quoted — "WHOLE-score decode ONCE; deterministic; NO caching (a later, measured concern — #17's funnel, not built speculatively)." — stood at `ARCHITECTURE.md:126-127` and is replaced in place by the as-built statement now quoted, at `ARCHITECTURE.md:126-128`. The former wording is preserved here rather than deleted (#12), and the words quoted under Why are from it. The status is unchanged.

### D-013 — Which staves feed the analysis is decided at the fact adapter, not by a later filter

> INPUT selection at the fact
> adapter (the layer that owns its input surface, #7), before the note enters the L1 fact view the decode reads; NOT a
> consumer-side post-filter, NOT an inference change

**In plain words.** When a staff is excluded from analysis - for instance the chord staff the program itself writes to - its notes are dropped before the analysis starts, not filtered out of the answer afterwards.

**Why.** Stated constraint, ARCHITECTURE.md:124-128: input selection belongs at the layer that owns its input surface (#7), and doing it there is what stops a populated chord staff's own notes from being fed back into a re-analysis - the self-feedback hazard the legacy design guarded against (ARCHITECTURE.md:5786-5787).

**Status.** LIVE · decided 2026-07-27 · ratifier not stated

**Home.** `ARCHITECTURE.md:131-133`

**Provenance.** open_items/OI-204 (RESOLVED 2026-07-27); confirmed at jointnotationproducer.h:72-73 ★ THE DECIDING ACT RECORDED AND KEPT (user's ruling of 2026-08-17, cowork_rulings_2026_08_17_residue_sitting.md §2 (Ruling 2) — a ratification of a document reaches the decisions that document carries): the recovered act ratifies `OPEN_ITEMS.md`, and that document carries this entry's own subject recogniser the decisions register's own recogniser `excludeStaves` at line 168, reading — "| OI-212 | The record producer analyzes the WHOLE SCORE regardless of the requested span | `produceNotationRecord(score, stem, excludeStaves)` takes NO tick range; all four record-arm seams (annotation emit `notationcomposingbridge.cpp:1495`, implode `:1420`, tuning `:777`, note-seam `:732`) analyze the entire score and narrow by view AFTERWARD, while every legacy arm passed the actual span into `analyzeHarmonicRhythm` (+~8-bar RN lookahead). Both a cost multiplier on every seam AND a silent analysis-INPUT-SCOPE change made without a ruling; the contract's span seam specifies the opposite. The layer-correct fix (if the extent ruling calls for it) is a span input at the producer/adapter (input-scoping, NOT inference — the OI-204 pattern for the temporal axis). | composing / the record producer's input surface | OPEN — the cost side quantified by the analysis-cost phase profile; the scope-" The match is quoted from `tools/audit/ratified_document_check.json`; no other field of this entry is touched.

### D-014 — The two seams read the record as pure views - no recomputation

> The two §1 seams READ this record as pure VIEWS (#6, no recompute)

**In plain words.** The two ways of asking the record a question - 'what is in this stretch of music' and 'what is at this moment' - only look things up. Neither works anything out for itself.

**Why.** Stated constraint, ARCHITECTURE.md:130 - #6, one path per concern: a view cannot disagree with the record it reads, a second computation can.

**Status.** LIVE · date not stated · ratifier not stated

**Home.** `ARCHITECTURE.md:137`

**Provenance.** ARCHITECTURE.md:130-136; confirmed at jointnotationproducer.h:86-90 ★ THE DECIDING ACT RECORDED AND KEPT (user's ruling of 2026-08-17, cowork_rulings_2026_08_17_residue_sitting.md §2 (Ruling 2) — a ratification of a document reaches the decisions that document carries): the recovered act ratifies `cowork_handoff.md`, and that document carries this entry's own subject recogniser the decisions register's own recogniser `noteView` at line 2033, reading — "chorale → ~27 s sonata); memoized `noteView` sub-microsecond — the ~10⁷–10⁸× gap that is the cache design's bound. The marginals oracle PASSES on all 326 (fwd==bwd 8.5e-14; max-plus == decoder Δ=0; fit-arc logZ tie Δ=0; normalization 5.6e-16; synthetic hand-trace 3.3e-16; MAP-consistency positive) — OI-193's publication gate is established; Tasks 3–4 (C++ + record fields) partitioned to a follow-up. **Cowork's logsumexp ruling (dated amendment on" The match is quoted from `tools/audit/ratified_document_check.json`; no other field of this entry is touched.

### D-019 — The record arm publishes the raw key-axis gap, with no remapping to 0..1

> `keyConfidence` = the RAW §3.3
> key-axis gap in nats (a model-internal quantity, NO [0,1] remap)

**In plain words.** The confidence value carried on the record arm is the estimator's own raw score gap, on its own scale - deliberately not converted into a 0-to-1 number.

**Why.** SEARCHED 2026-08-09 and the record holds NO REASON for the choice. What it holds INSTEAD is a recorded CONFLICT, which is why this gap is the sharper kind: the raw nats gap is written into a field whose declared range is 0 to 1, and carrying an unmapped model-internal quantity there contradicts the ratified confidence contract's rule that a confidence is compared only within its declared class and frame (**D-032**). The conflict is tracked at `OPEN_ITEMS.md` OI-231 and is not resolved here. So the entry records a decision whose defense is absent AND whose conformance is disputed — two different things, and neither is filled in from memory.

**Status.** LIVE · date not stated · ratifier not stated

**Home.** `ARCHITECTURE.md:212-213`

**Provenance.** ARCHITECTURE.md:176-177 and :198-199; confirmed at sectionrecordadapter.cpp:293. CONFLICTS with the ratified confidence contract rule U2 (D-032) and with the declared range of the field it is written into (keymodeanalyzer.h:111) - see OPEN_ITEMS OI-231 ★ THE DECIDING ACT RECORDED AND KEPT (user's ruling of 2026-08-17, cowork_rulings_2026_08_17_residue_sitting.md §2 (Ruling 2) — a ratification of a document reaches the decisions that document carries): the recovered act ratifies `OPEN_ITEMS.md`, and that document carries this entry's own subject recogniser the entry's own identity at line 190, reading — "| OI-231 | ★ NON-CONFORMANCE: the production notation path publishes an UNBOUNDED score gap (nats) in a field whose declared contract is [0,1] — against the ratified cross-layer confidence contract | The confidence contract is RATIFIED (user 2026-07-02, `cowork_confidence_contract.md:3`) and its rule U2 (`:39-40`) requires every confidence crossing a layer boundary to be `[0,1]`, class-declared, decision-named; U4 forbids silent re-interpretation downstream. The record arm writes the raw §3.3 key-axis gap straight into `KeyModeAnalysisResult::normalizedConfidence` (`sectionrecordadapter.cpp:293`), a field whose own type header (`keymodeanalyzer.h:111`) and the canonical architecture document (`ARCHITECTURE.md:2224`) both declare `[0,1]`, and carries it across the module boundary as `NoteHarmonicContext::keyConfidence`. NOT a live defect — the one in-tree consumer reads the STORED `hasAss" The match is quoted from `tools/audit/ratified_document_check.json`; no other field of this entry is touched.

### D-020 — The interactive path bypasses the old window cache and has none of its own

> The bounded-window decode
> cache is BYPASSED on the record arm (a whole-score produce per invocation, the P3a/P4 pattern; a record cache is a later
> measured concern

**In plain words.** Clicking a note re-analyses the whole score. The old shortcut that reused a small window's work is not used on the new path, and no replacement has been built yet.

**Why.** Stated constraint, ARCHITECTURE.md:214-216: bypassing the bounded-window cache is recorded as a cost, not a structural incompatibility - a record cache is 'a later measured concern', the same measure-before-build funnel as D-011.

**Status.** SUPERSEDED BY the ruling of 2026-12-21 11:45 (the record cache), on Q2 (a) of the entry of 2026-12-24 09:28, both in `records/cowork/rulings/cowork_rulings_log.md` · decided 2026-07-27 · ratifier not stated

**Home.** `ARCHITECTURE.md:220-222`

**Provenance.** open_items/OI-203 (OPEN, priority raised post-switch); open_items/OI-206 ★ THE DECIDING ACT RECORDED AND KEPT (user's ruling of 2026-08-17, cowork_rulings_2026_08_17_residue_sitting.md §2 (Ruling 2) — a ratification of a document reaches the decisions that document carries): the recovered act ratifies `cc_instruction_notation_switch.md`, and that document carries this entry's own subject recogniser the decisions register's own recogniser `OI-203` at line 81, reading — "(this commit), half (b) open; `open_items/OI-203.md` dated note — the latency is now on the DEFAULT path, the cache increment's priority rises. INDEX rows only where status actually changes. 6. **Commit + push origin only.** Message: `THE NOTATION SWITCH: the record path is the production notation analysis (user-ratified 2026-07-27) — flag default ON; goldens" The match is quoted from `tools/audit/ratified_document_check.json`; no other field of this entry is touched. ★ USER RULING 2026-12-24 09:28 (Q2 (a) of the entry of 2026-12-24 09:28 in `records/cowork/rulings/cowork_rulings_log.md`, the user's words "agree on all as recommended"; applied by run 10 of the fix plan, piece T, `records/cc/instructions/cc_instruction_fix_plan_run10_2026_12_24.md`): "D-020's "no cache of its own" part is marked superseded by the ruling of 2026-12-21 11:45 (the record cache), as D-011's no-caching half was; the decisions register only." That part is SUPERSEDED BY the ruling of 2026-12-21 11:45 in the same log (was live). The other part, that the interactive path bypasses the old window cache, is kept as its own entry, D-682. The quote's "a whole-score produce per invocation" restates D-011's whole-score half, which Q2 (a) of the entry of 2026-12-23 17:52 in the same log retired. The quoted wording, its home and the 2026-08-17 deciding-act stamp above are kept (#12); `ARCHITECTURE.md:220-222` is not changed by this act, because the ruling is for the decisions register only.

### D-021 — The pedal-point fields are suspended on the record arm

> the pedal fields stay false/-1 (suspended, OI-194)

**In plain words.** The new path does not yet mark pedal points - a sustained bass note the harmony moves over. The field is left empty rather than guessed.

**Why.** Stated constraint, open_items/OI-194.md:7: the labels' independent validation resource is not on disk, and coupling an open establishment question to the one commit whose verification must be airtight would mix the two (#22/#13); publication before validation is lawful only status-marked unvalidated with no consumer under load (#19).

**Status.** DEFERRED · date not stated · ratifier not stated

**Home.** `ARCHITECTURE.md:213`

**Provenance.** open_items/OI-194 (OPEN - its own increment after the switch) ★ THE DECIDING ACT RECOVERED AND KEPT (user's ruling of 2026-08-16, cowork_rulings_2026_08_16_preparation_return.md §3 (B1)): a passage at `ARCHITECTURE.md` line 11, carrying a user-act marker, a ratification event named and matching the decisions register's own recogniser `OI-194`, reads — "**★★ AS-BUILT (the OI-178 adoption, user-ratified 2026-07-26, option 1 — STAGED SCOPE): the joint estimator is now the PRODUCTION inference layer on the batch/corpus surface.** As-built module `src/composing/analysis/joint/`: the **L1 fact adapter** (`jointfactadapter` — score → `Piece` from the published `notemodel::notatedNotes()` tie-unresolved surface + the score's structural facts, per the OI-180 sanction: no module-private raw-note walk); the **event lattice + exact block-factorized semi-Markov Viterbi decoder** (`jointdecoder`) with the ratified **§5 total-order tie-break**; the **factor log-probability provider** (`jointadapter` — the ten-factor log-linear score, Katz leftover option 2a); the frozen generative **tables** (`jointtables` — the committed all-326 `tables_all.json` / `note_tables_all.json` / `factor_presence_all.json` / `fermata_boundary_addendum.json`); and the **wei" The act is quoted from `tools/audit/deciding_act_recovery.json`; no other field of this entry is touched.

### D-275 — Every published record carries its own instrument provenance; a provenance-less analysis cannot exist

> Every published record carries its instrument provenance: the embedded table set's source-artifact
> hashes and the selected weight-vector identity (both compiled in per Decision D1), plus the
> decoder's version. A consumer — and any future measurement — can always answer "which fitted
> values produced this analysis" from the record itself; a provenance-less analysis cannot exist.

**In plain words.** Each record published for the notation path carries the source-artifact hashes of the fitted table set, the identity of the selected weight vector, and the decoder's version. A consumer, or any later measurement, can always answer which fitted values produced a given analysis from the analysis itself.

**Why.** It is principle #16 (every measurement stamped to its corpus and its tooling) applied at the record level rather than at the measurement level: an analysis that has left the module can otherwise no longer be attributed to the values that produced it, which makes any later reproduction check impossible.

**Status.** LIVE · decided 2026-07-26 · ratified by user

**Entry ratified.** 2026-08-02 · by user

**Home.** `cowork_notation_output_contract.md:54-57`  — homed in a RATIFIED CONTRACT SURFACE the owning `ARCHITECTURE.md` section points to: a proper home (the fifth home case, user-ratified 2026-08-02 at OI-268; its unit narrowed from the document to the SECTION by the user's ruling of 2026-08-03 — see *Home section* below where the entry carries one).

**Home section.** **§2** — `## 2. Provenance on the surface (#16/#19)` (heading at line 52). A delegation at ARCHITECTURE.md:79 reaches this section. Decided by **D-430, the section-level unit — the delegation reaches this section and it STATES RULES**.

**Provenance.** cowork_notation_output_contract.md:3 records the user's ratification, dated 2026-07-26, as specified and without amendments; the provenance rule at :52-57. Found by the phase-1d enumeration wave, 2026-08-02. ★ RATIFIED (user, 2026-08-02, the phase-1d queue).

### D-276 — Modal colour is published as un-rounded per-degree counts; no mode label is inferred or published anywhere

> For each key run and each scale degree 1..7 of its key: the sounding duration and onset count of
> EVERY chromatic inflection of that degree actually observed in the run (computed from the
> published L1 note facts relative to (tonic, mode)). This is the whole publication — counted,
> un-rounded, nothing hand-set: minor's variable 6̂/7̂ (Dorian color, subtonic-vs-leading-tone),
> major's lowered 7̂ (Mixolydian color) or raised 4̂ (Lydian color), and every borrowing appear as
> their actual counts. The presentation layer may FORMAT a reading from it ("Dorian-leaning"); the
> published fact is the counts, with establishment status (§5.4). No 21-value mode label is
> inferred or published anywhere (C1); the two-mode key plus this table informationally dominates
> the retired labels (#12).

**In plain words.** For each key run and each scale degree, the record publishes the sounding duration and onset count of every chromatic inflection of that degree actually observed. That is the whole publication - counted, un-rounded, nothing hand-set - so minor's variable sixth and seventh, major's lowered seventh or raised fourth, and every borrowing appear as their actual counts. A presentation layer may format a reading from it; no twenty-one-value mode label is inferred or published.

**Why.** The reason is stated with the decision (cowork_notation_output_contract.md:146-147): the two-mode key plus the count table informationally dominates the retired mode labels, so publishing counts rather than a label loses nothing (#12) while removing an inference nobody had established. Register entry D-054 records the twenty-one-mode vocabulary this supersedes on the record surface.

**Status.** LIVE · decided 2026-07-26 · ratified by user

**Entry ratified.** 2026-08-02 · by user

**Home.** `cowork_notation_output_contract.md:139-147`  — homed in a RATIFIED CONTRACT SURFACE the owning `ARCHITECTURE.md` section points to: a proper home (the fifth home case, user-ratified 2026-08-02 at OI-268; its unit narrowed from the document to the SECTION by the user's ruling of 2026-08-03 — see *Home section* below where the entry carries one).

**Home section.** **§3.4** — `### 3.4 Per key run — the un-rounded modal reading (C1; ratified decision 1 delivered)` (heading at line 137). A delegation at ARCHITECTURE.md:79 reaches this section. Decided by **D-430, the section-level unit — the delegation reaches this section and it STATES RULES**.

**Provenance.** cowork_notation_output_contract.md:3 records the user's ratification, dated 2026-07-26, as specified and without amendments; the modal reading at :137-147. Found by the phase-1d enumeration wave, 2026-08-02. ★ RATIFIED (user, 2026-08-02, the phase-1d queue).

### D-425 — The uncertainty surface's contract IS the full posterior; the local slice is the first delivered step, and the completion is a named step, never an indefinite upgrade

> **Recommendation: the contract IS B-full; B-slice is the first DELIVERED step (it is established
> today and is a strict subset of B-full's surface), and the marginal completion is a NAMED, ROWED
> step of this increment — not an indefinite upgrade.** Register row at ruling time (register rule
> (c)); the slice's fields are defined as views of the posterior so nothing is published twice
> (#6). If the marginal oracle's establishment surfaces a blocker, that is a #13 STOP returning to
> the user — never a silent regression to B-slice-as-end-state.

**In plain words.** What the analysis publishes about its own uncertainty is, by contract, the full spread of probability over every reading it considered — not just a note about the runner-up. The narrower runner-up form ships first, because it is the part already checked and it is a subset of the full form; finishing the rest is a named, tracked step of the same piece of work, not something that waits for someone to ask for it. If checking the full form turns up a problem, that stops the work and goes back to the user; it never quietly becomes a decision to keep the narrow form forever.

**Why.** Three recorded grounds point the same way and are given with the decision. The ratified decode plan already requires it — "the full posterior (not only the best path) is retained for the published alternatives and the uncertainty surface" — so delivering less would re-ratify away a ratified clause. The evidence-publication amendment (`CLAUDE.md`, the fact-publication corollary as amended 2026-07-12) says evidence-class facts are published broadly EVEN WITHOUT a named consumer, which answers the "wait for a consumer" deferral directly. And the named information loss is specific rather than general: a local slice hides the mass that lies across segmentations, so a passage whose boundaries are ambiguous looks artificially certain (#17e, the false-negative path stated). The document also records that the previous writing recommended the slice and that the recommendation was VOID, because its basis was the slice's ready-made checking tool — reuse value, which the decision-neutrality corollary (D-190) ranks secondary.

**Status.** LIVE · decided 2026-07-26 · ratified by user

**Home.** `cowork_notation_adoption_increment.md:282`  — homed in a RATIFIED CONTRACT SURFACE the owning `ARCHITECTURE.md` section points to: a proper home (the fifth home case, user-ratified 2026-08-02 at OI-268; its unit narrowed from the document to the SECTION by the user's ruling of 2026-08-03 — see *Home section* below where the entry carries one).

**Home section.** **§4** — `## 4. Decision B — what the published posterior IS (the uncertainty surface)` (heading at line 215). A delegation at ARCHITECTURE.md:7054 reaches this section. Decided by **D-430, the section-level unit — the delegation reaches this section and it STATES RULES**. Home class **re-classified 2026-08-03** (the one re-classification pass) from `gap` to `contract-home`; the former class is kept here rather than overwritten (#12).

**Provenance.** `cowork_notation_adoption_increment.md`:282-287, the Decision-B recommendation, which the document's §9 records the user granting on 2026-07-26 — "B-full (slice-first, completion rowed OI-193)" — and its opening banner repeats. Distinct from D-006 (the record publishes two full candidate lists with no truncation) and from D-007/D-008 (the published values are log-scores, with true probabilities deferred), which govern what the RECORD carries and in what units; this governs what the uncertainty surface IS by contract, and it carries the anti-regression guard. The completion step is tracked as `OPEN_ITEMS.md` OI-193. Its natural home is the notation output-surface contract `cowork_notation_output_contract.md`, which `ARCHITECTURE.md`:73 names and which is a contract home (D-275/D-276), hence the documentation-gap flag. Found by the phase-1l continuation wave, 2026-08-03, reading `cowork_notation_adoption_increment.md` IN FULL (the OI-207 reading list's next document, 17 unresolved clusters). The document carries a status banner and is user-ratified 2026-07-26, but NO user-ratified surface names it — it is absent from `ARCHITECTURE.md`, `CLAUDE.md` and `cowork_engage_arc_plan.md` alike (measured this session at Task 7) — so it is not a contract home under either the phase-1i criterion or the delegation-specificity criterion the user ruled 2026-08-03. NOT RATIFIED as a register entry — entered with the record's own status and put to the user in the phase-1l ratification queue.

### D-426 — The modal reading lands inside the notation increment; the ornament labels get their own increment, with the tracking row created at ruling time

> **Recommendation: modal reading inside the increment; ornament labels as their own increment
> (E-orn-2) with the row created at ruling time.**

**In plain words.** Of the two publications the record already promised, the one describing a passage's modal colour ships with this piece of work, because everything it is computed from is already checked. The one naming ornamental notes becomes a separate piece of work, because the material that would independently validate it is not held; its tracking entry is opened at the moment the decision is made, so the gap has a named way out rather than becoming something forgotten.

**Why.** The two halves are split on a stated establishment difference, not on size. The modal reading is computed from emission quantities that are already fitted and already established, so nothing blocks it. The ornament labels' independent validation resource is a dataset the record names and that is NOT on disk (verified at the OI-185/OI-179 rows), so publishing them now would be lawful only marked unvalidated — and attaching an open establishment question to the ONE commit whose verification has to be airtight would weaken exactly the event that must not be weakened (#22/#13/#15). The drop-out risk the split creates is answered by the register mechanism itself: the row is opened at ruling time (the decisions register's rule (c)), which makes it a declared and bounded migration state (#23) with a named exit rather than an item that quietly disappears.

**Status.** LIVE · decided 2026-07-26 · ratified by user

**Home.** `cowork_notation_adoption_increment.md:436`  — homed in a RATIFIED CONTRACT SURFACE the owning `ARCHITECTURE.md` section points to: a proper home (the fifth home case, user-ratified 2026-08-02 at OI-268; its unit narrowed from the document to the SECTION by the user's ruling of 2026-08-03 — see *Home section* below where the entry carries one).

**Home section.** **§7** — `## 7. Decision E — scheduling the two ratified presentation publications` (heading at line 394). A delegation at ARCHITECTURE.md:7054 reaches this section. Decided by **D-430, the section-level unit — the delegation reaches this section and it STATES RULES**. Home class **re-classified 2026-08-03** (the one re-classification pass) from `gap` to `contract-home`; the former class is kept here rather than overwritten (#12).

**Provenance.** `cowork_notation_adoption_increment.md`:436-437, the Decision-E recommendation, which §9 records the user granting on 2026-07-26 — "the E split (modal reading in-increment; ornament labels rowed OI-194)". The ornament increment is `OPEN_ITEMS.md` OI-194, and D-207 (the voice-independent pedal-point class, DEFERRED) is one of the classes it carries. The modal-reading half is delivered and registered as D-276, homed in the notation output-surface contract; what is registered HERE is the SCHEDULING decision and its establishment reason, which lives in neither. Its natural home is that same contract, hence the documentation-gap flag. Found by the phase-1l continuation wave, 2026-08-03, reading `cowork_notation_adoption_increment.md` IN FULL (the OI-207 reading list's next document, 17 unresolved clusters). The document carries a status banner and is user-ratified 2026-07-26, but NO user-ratified surface names it — it is absent from `ARCHITECTURE.md`, `CLAUDE.md` and `cowork_engage_arc_plan.md` alike (measured this session at Task 7) — so it is not a contract home under either the phase-1i criterion or the delegation-specificity criterion the user ruled 2026-08-03. NOT RATIFIED as a register entry — entered with the record's own status and put to the user in the phase-1l ratification queue.

### D-681 — The analysis is deterministic: the same music always gives the same analysis

> the analysis is deterministic (D-681);

**In plain words.** Running the analysis again on the same music always gives exactly the same result. This was one of the three parts of D-011; when the user retired its other two parts (the whole score analyzed on every request, and nothing kept between requests), this part was kept as its own entry.

**Why.** derivation not recorded — `ARCHITECTURE.md:127` states it without a reason, and the ruling that keeps it as its own entry gives none; no defense is supplied here from memory.

**Status.** LIVE · decided 2026-12-23 · ratified by user

**Home.** `ARCHITECTURE.md:127`

**Provenance.** User ruling of 2026-12-23 17:52, Q2 (a) of the entry of 2026-12-23 17:52 in `records/cowork/rulings/cowork_rulings_log.md` (the user's words: "all as recommended"): "D-011's whole-score and no-caching halves are retired; "the analysis is deterministic" is kept as its own entry." Entered in the same commit that marks D-011 superseded (written by run 9 of the fix plan, piece T, and held there, `records/cc/reports/run9/held/T-1.md`; landed by run 10 of the fix plan, piece T, `records/cc/instructions/cc_instruction_fix_plan_run10_2026_12_24.md`, on Q4 of the entry of 2026-12-24 09:28 in the same log). ★ Verbatim RE-TAKEN 2026-12-24 (run 10 of the fix plan, piece T, `records/cc/instructions/cc_instruction_fix_plan_run10_2026_12_24.md`, on Q4 of the entry of 2026-12-24 09:28 in the same log): this entry first quoted D-011's own word, "deterministic;", at `ARCHITECTURE.md:126-127`; that paragraph is reworded as the as-built record and names this entry, and the quote above is its clause (the former quote is preserved here, #12). The entry itself carries no separate ratification event (#14): the user ruled the split, and the entry text was written afterwards. Cross-ref D-011 (the entry this part was kept from), OI-430 (the conflict the ruling settles).

### D-682 — The interactive path bypasses the old window cache

> The bounded-window decode
> cache is BYPASSED on the record arm

**In plain words.** The old shortcut that reused a small window's work is not used on the new path.

**Why.** Stated constraint, ARCHITECTURE.md:220-222: bypassing the bounded-window cache is recorded as a cost, not a structural incompatibility.

**Status.** LIVE · decided 2026-07-27 · ratifier not stated

**Home.** `ARCHITECTURE.md:220-221`

**Provenance.** Kept from D-020 when Q2 (a) of the entry of 2026-12-24 09:28 in `records/cowork/rulings/cowork_rulings_log.md` (the user's words: "agree on all as recommended") superseded D-020's "no cache of its own" part. Entered by run 10 of the fix plan (piece T, `records/cc/instructions/cc_instruction_fix_plan_run10_2026_12_24.md`) in the same commit that marks D-020 superseded. The title, the quote, the plain words and the reason are D-020's own for this part, at D-020's home, and the date and the ratifier ("not stated") are D-020's own values. The entry itself carries no separate ratification event (#14): the user ruled that D-020's other part is superseded, and the entry text was written afterwards. Cross-ref D-020 (the entry this part was kept from).

