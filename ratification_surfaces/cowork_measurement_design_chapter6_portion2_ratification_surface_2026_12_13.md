# Ratification surface — chapter 6 of the measurement-design specification, its comparisons portion, 2026-12-13

> **STATUS: RATIFICATION SURFACE; NOTHING RULED.** Cowork, 2026-12-13 (Stockholm), model `claude-opus-5-5`, the session
> started 21:23 on `records/cowork/progress.md` ("Next", item 1). What is ruled on is two rows of §0 (the
> specification's table of term definitions): the row *arm of a research comparison* (line 238) and the extension the
> portion wrote into the row *paired comparison* (line 176); and §C6.7 to §C6.11 (lines 6307 to 6787) of
> `cowork_derived_specification_measurement_design_2026_12_09.md` as it stands on disk at blob `cccad32365…` (a *blob*
> is git's fingerprint of a file's exact content), not yet in git [checked: `git hash-object` on the device]. This
> session changed only two things in that file, both recording your ruling of 21:23: a paragraph at the end of §C6.12
> and one clause in the banner. §C6.12 records how four fresh readers checked the portion; it is the record of the
> checking and is not itself ruled on.
>
> **Three kinds of change, named so that no word carries two senses.** *Documentation only*: wording that changes no
> rule. *A rule of the measurement*: a change to how the analysis's output is graded. *An algorithm of the analysis*: a
> change to what the analysis computes or publishes, as its specification defines it.
>
> **The form.** One question: whether to ratify the portion, with two alternatives, A (ratify) and B (do not). I looked
> for a real choice left inside the portion and found none (§0, *Why there is one question*). The question comes in a
> later turn, after you have read this.
>
> **Checked** by one fresh reader before the question is put. Its 20 findings, K1 to K20, are recorded word for word,
> each with what was done, in `records/cowork/measurement_design_ch6/ch6_portion2_surface_reader_findings_2026_12_13.md`.
> All 20 were upheld and corrected here.
>
> **Labels**, only on claims that carry a decision: [checked] read at the object named, by this session; [relayed] taken
> from a record this session did not re-read at its own home; [reading] this session's inference, yours to overrule.
>
> **Principles named below** (`CLAUDE.md`): #6 one implementation per concern; #14 every behavior change ratified by you
> as one revertible step; #19 no measurement tool or recorded value trusted until established; #20 no value graded on
> data that helped fit it.

## 0. What is being decided, from the beginning

**The phase and the chapter.** The measurement-design phase writes down how the analysis's output is compared with
human analyses, one chapter at a time, each ratified before the next rests on it. Chapters 1 to 5 are ratified, and
chapter 6's first portion was ratified today at 19:08. Chapter 6 takes the inputs the record has routed to this phase
and, for each, says how it would be measured and against which ground truth, or why no ground truth exists. **It adopts
nothing.** This portion, the second of three, takes the comparisons that the research compilation in
`C:\s\ms-antigravity` proposes (it calls them C0 to C7), and the sorting rows routed with them: the protocol's
difficult cases (BS-1 to BS-5), N-134, N-135 (b), N-136, N-139 and N-141. The third portion, voice-leading, is not
written.

**Words used below, in plain terms.**
- *The research compilation; the protocol.* Your external research compilation in `C:\s\ms-antigravity`. Its file
  `PHASE6_FALSIFICATION_AND_INTEGRATION_PROTOCOL.md` (*the protocol*) names eight items, C0 to C7. Six of them (C0 to
  C5) compare two or more ways of doing an analysis, with endpoints (the values each comparison is judged on) and pass
  thresholds; C6 is a design review with no arms; C7 compares ways of handling note roles and has no endpoints yet. The
  protocol also lists fifteen difficult test cases. It says no experiment has yet been run [relayed: M-S65 (a), which
  quotes its line 4].
- *Sorting row.* One line of `reading_pass/research_sorting.md`, the file that sorts every finding of the research
  compilation and of Academia (the outside research assistant) and routes it to a phase. Rows are named by identifiers
  such as C0, P-A0 (b), BS-4 (a) or N-139.
- *Research methods and building blocks.* The compilation's own analysis methods and add-ons, named by identifiers: P-A0
  and P-X0 (two full methods), P-AF (another method), P-AK, P-AP and P-AN (building blocks added to a method), P-T0 (a
  method that labels only chord roots) and P-B0 (a gap the protocol names, not a method).
- *Candidate; admitted.* `FRAMEWORK.md` §8.7 lists these methods and building blocks as candidates. A candidate is not
  part of the analysis. Admitting one is a separate ruling that changes the analysis's algorithm [relayed: M-S65 (b),
  lines 6364 to 6370, citing `FRAMEWORK.md` line 1062 and the paragraph before §0].
- *Arm of a research comparison.* One side of one comparison: a method, a method with or without a building block, a
  combination of methods, or a control the comparison names. This is the one term the portion defines (§0, line 238). It
  is kept apart from the older §0 word *arm* (line 177), which means one way of setting L2's combination weights, the
  three ways that M-S20 (c) compares.
- *Dormant.* Of a comparison: it cannot be run yet, because at least one of its arms is a candidate not admitted, or a
  combination of such candidates. C0 to C5 and C7 are dormant; C6 is not a measurement at all.
- *Fit, development and test pieces* (M-S19). Pieces are split by work before anything is fitted: fitted values are
  fitted on fit pieces, choices between alternatives are made on development pieces, and the published values are
  graded once on test pieces, where they decide nothing.
- *Paired comparison; uncertainty range* (M-S18). Two versions or two arms graded on the same pieces are compared as a
  difference with its own range, found by resampling whole works. A difference whose range includes zero is not a
  finding.
- *The rebuild.* The present period, in which the analysis is being rebuilt to its specifications; during it, no fixed
  pass bar is set on any value (convention 7 of `docs/rules/gate_and_preset_policy.md`; M-S21).
- *Convention 9* (the same file, lines 272 to 285). Whatever decides where the music changes key is graded on whether
  its key changes are right (M-S28, *modulation correctness*), never on the overall share of the music in the right key.
- *An annotation that meets M-S9.* One that passes chapter 1's tests for being usable as ground truth.
- *Passage.* A stretch selected from a piece, as a user selects one or as the protocol samples one. Chapters 2 to 5
  grade whole pieces moment by moment; chapter 6's first portion grades moments, key changes and subsets of moments; none
  grades a selected passage with a reading of its own.
- *Stratum.* The protocol's cut of the music by repertoire or condition (S1 to S8), across corpora.
- *B-statement* (M-S22). A statement of the analysis's specification about its own output that can be checked without
  any human annotation (for example, that a chord symbol agrees with its key and degree). M-S22 counts violations.
- *Desk simulation.* Tracing a mechanism by hand through real cases before anything is built (#17 (c)).
- *Projection.* A declared mapping by which a method that does not publish some field (P-T0 publishes no chord quality
  or key) turns its output into that field so that it can be compared.
- *The protocol's shared adapter.* The common output format the protocol asks every arm to emit; an arm that cannot emit
  it the protocol calls *"not comparable"*.
- *The 15-of-15 rule.* The protocol's requirement that a method pass all fifteen difficult cases to be eligible.
- *Ruling 3 of the parallel-paths record; the placement procedure.* Your ruling of 2026-12-02 that a parallel method or
  building block is retired once *"shown never to do inference better than the alternatives"*. The test for that is
  written in §4 of `cowork_research_placement_procedure_2026_12_02.md` (*the placement procedure*); its third item
  rests on a method supplying a reading the others miss, where the methods' readings are pooled [relayed: M-S65 (c),
  lines 6394 to 6404, and the fourth reader's answers file, J2].
- *L1, L2, L3.* Layers of the analysis. L1 reads the notes and the notated meter; L2 decides the harmonic spans
  (stretches of one chord in one key) with their keys and chords and publishes rival readings with masses (the model's
  own, uncalibrated weight for each); L3 decides phrases, cadences and sections, and publishes chord symbols and key
  areas read off L2. The *effort setting* is an L2 setting stated with its output; below its top setting, some rival
  readings are withheld as recomputable.
- *Routes (1), (2), (3)* (M-S62, ratified with the first portion). Three ways of weighing the readings of several
  admitted methods: fit a combination; calibrate each method, then combine; or show them side by side. Dormant until a
  second method is admitted.
- *Today's measurement design.* What the project measures now: the gate policy `docs/rules/gate_and_preset_policy.md`
  (its Gate I and Gate L thresholds and its regression stop) and the earlier draft `docs/precision_metric_design.md`
  (*today's draft*).
- *Derived, ratified, landed.* A statement is *derived* when written and checked but not yet ruled on by you;
  *ratified* when you have ruled it; a file is *landed* when Claude Code has committed it to git.

**Documentation and algorithm, stated apart** (your rule of 2026-10-07).
- *What changes an algorithm of the analysis: nothing.* C0 to C5 and C7 are dormant, and C6 is no measurement; admitting
  a candidate is a separate ruling [checked: M-S65 (b), lines 6364 to 6388, and M-S67 (g), lines 6568 to 6570; that
  none of the arms is admitted, and the clause on building blocks, are readings there, lines 6382 and 6386 to 6388].
  M-S65 (c) says that when a comparison runs, its test-piece values decide nothing and an adoption is a ruling of its
  own [checked: lines 6392 to 6394]. M-S66 says its table adds no value to any chapter [checked: lines 6503 to 6505].
  M-S69 is dormant while P-T0 is not admitted [checked: (f), line 6682].
- *What acts on the decided method now, and how.* M-S68 grades the protocol's difficult cases by values chapters 2 to 6
  already define: the agreement values only on test pieces with an annotation meeting M-S9, counted only inside their
  corpus's values; M-S22's checks on every piece, as on any piece; no value published for the cases alone [checked:
  M-S68 (b), lines 6615 to 6621]. M-S69 (c) counts the decided method as one side P-T0 would be paired against, once P-T0
  is admitted [checked: lines 6670 to 6673]. OQ-M29 would be a value of the decided method, but it is handed on, not
  decided. So the portion adds no value of the decided method and nothing to the values that stop the adoption of L2's
  fitted weights, or to what L2's fit aims at [reading: from the statements as read].
- *What is a rule of the measurement or documentation only: everything the portion writes.* Each statement says how a
  comparison or case would be graded, or records what the protocol asks and where this file has no counterpart. No
  statement names a change to a running measurement tool, gate, committed reference or ruled convention [reading: from
  the statements as read]; §C6.10's opening note says the same of its own items for running tools, gates and committed
  references [checked: lines 6726 to 6727].
- *The currently decided method* (the standing file `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §3
  [checked]): the five specification files at the blobs of commit `f1787735cb…`, the L3 file since at its blob
  `6b1d31e333…` of commit `38b4829e8b…`, read with the rulings named there, among them the measurement-design rulings on
  M-S20 (a) and (b), M-S26, M-S28 and chapter 5's third portion. In plain terms for this portion: there is one inference
  method. L2 decides the harmonic spans with their chords and keys and publishes a principal reading with rival readings;
  its search is exact or prunes only by a bound that cannot discard a reading that could beat a kept one (L2-S36)
  [relayed: M-S67 (a), line 6527]. L3 publishes chord symbols, key areas, phrases, cadences and sections read off L2.
  None of the research's methods or building blocks is part of it. Nothing on this surface changes any of this.

**What the portion says, statement by statement** (§C6.8, statements M-S65 to M-S69).
1. *The frame for every comparison* (M-S65). Each of C0 to C5 and C7 has an arm that is a candidate not admitted, or a
   combination of such candidates, so none can be run now; C6 has no arms. When a comparison runs, its arms are graded
   on the same pieces and compared paired; the choice among them is made on development pieces; the test pieces are
   graded once and decide nothing; an adoption is a ruling of its own. A method is retired under Ruling 3 by the test
   the placement procedure's §4 writes, a test that procedure marks as written *"for the user to correct"* [relayed:
   M-S65 (c), line 6396]; ratifying M-S65 (c) uses that test as it now stands, and your correction of it, whenever you
   make one, would apply. The protocol's thresholds, margins and pass rules (its survival floors, lower bounds, minimum
   gains, calibration bounds and the 15-of-15 rule) are not adopted: during the rebuild no fixed bar is set, and a
   borrowed threshold would be an unestablished value (#19). The protocol's unit and averaging are not adopted either.
   Its strata: values stay per corpus; a stratum that cuts across or within corpora, a protected one among them, is
   published as a declared subset of each corpus that holds it, its rule declared and pinned before the measurement
   runs, beside the per-corpus values; a protected stratum that is a corpus of its own is met by that corpus's value;
   S5's chord-input diagnostic and S6's performance recordings are graded by no value, the analysis reading neither; S8's
   material is not held.
2. *The protocol's metrics, one by one* (M-S66, a table of 16 rows). Most have a counterpart in chapters 2 to 6, some
   defined differently (harmonic boundaries are graded by duration, not by tolerance-matched counts; calibration per
   moment, not per passage, and no Brier score). Some have none: the passage values (OQ-M28), permissible-span survival
   (OQ-M29), the diversity of the n best readings, the precision of merging equivalent readings, and the cost values
   (latency, memory). A function label beyond the Roman numeral is not graded, cadences apart [reading there: no held
   standard writes one]. The illegal-factor rate, the consistency values and the protocol's line 84 (note identities
   traceable, no silent re-ranking by L3) have a counterpart only where a B-statement states them.
3. *The comparisons one by one* (M-S67). C0 to C5 and C7 are dormant; when one runs it is graded by M-S66's
   counterparts. The main points where it differs from the protocol: C2 (a key building block) is judged by modulation
   correctness (M-S28), never by the local-key share, as convention 9 requires, and the protocol's joint key-and-
   tonicization endpoint is not one of this file's values; C3's two endpoints are formed from M-S28's matched and
   unmatched key changes, at M-S28's three tolerances, with M-S28's precision and recall published beside them; a
   component one arm does not publish is not graded for it (C1); the passage endpoints wait on OQ-M28. C6 is a design
   review, not a measurement. C7 (note roles) has no endpoints yet, the protocol waiting on an amendment; when graded,
   the harmony by chapters 3 and 5, the note roles by the marked tones, the pedal point and the ornament subset, and no
   role derived from chord labels counts as ground truth.
4. *The protocol's difficult cases* (M-S68). They are cases, not a sample, graded as described above under *What acts
   on the decided method now*; otherwise they serve a desk simulation and the check of a measurement tool. No rate is
   taken from them, and the 15-of-15 rule is not adopted.
5. *N-139, the root-only method P-T0* (M-S69). When admitted, it is graded only on the axes it publishes (roots,
   segmentation, its ornament account), paired against every admitted method on those axes; the measurement supplies no
   projection to fill a field it does not publish; its protected kinds of passage are declared subsets, each rule pinned
   before the measurement runs.

**The one term defined, and three values formed: a departure, named.** The granularity surface ruled on 2026-12-09 says,
in its item 3, that chapter 6 *"only assigns metrics the earlier chapters define"* [checked: that surface, lines 88 to
89]. This portion does a little more: it defines the term *arm of a research comparison*, extends §0's *paired
comparison* to two such arms, and forms three values that no earlier chapter names as such: C3's two endpoints, from
M-S28's counts (M-S67 (d)), and C4's legal-factor rate, counted on the arm's own output in M-S22's form (M-S67 (e))
[checked: §C6.7, lines 6317 to 6321]. Each rests only on ratified values or checks, and all three are dormant
[reading]. Ratifying the portion accepts the departure. Chapter 6's first portion made a departure of the same kind,
which you ratified at 19:08.

**Open questions handed on** (§C6.9; not decided now; the next number becomes OQ-M30).
- *OQ-M28:* whether the analysis is also graded on passages selected from a piece, with values over whole readings of a
  passage (the first-ranked reading right as a whole, the ground truth's reading among the first *k*, a whole permissible
  reading kept). It needs a selection rule declared before measuring, and a rule for how recorded alternative readings
  form whole readings. Needed before C0, C2, C4 or C5 can be graded on the protocol's passage endpoints, and before
  N-139's top-*k* passage coverage can be graded.
- *OQ-M29:* whether a value is published stating how much of the ground truth's spans could be a span of the
  analysis's reading at all (edges among L1's change points, label within the analysis's vocabulary). It would show how
  much of each share's disagreement the segmentation and the vocabulary force. Needed before C0's survival endpoints, or
  N-139's boundary and segment survival, are read against the decided method.

**The comparison with today's measurement design** (§C6.10, eight items) is findings for you; it changes nothing
running. In short: today's design compares no methods; its fixed values (the Gate I and Gate L thresholds, the
9,600-tick alarm, the hard stop) are of another kind than the protocol's margins; presets are not strata; the draft's
reason for its own unit would also refuse a segment-label F1, for a reason other than M-S66's [reading there]; the
draft plans no function label beyond the numeral and a reserved slot for cadential function; its table of what the
measurement can read and the analysis can write asks OQ-M29's question as a list of classes; it draws no passages; and
the move away from a gate of named cases agrees with M-S68.

**Audit questions set aside** (§C6.11): none.

**The four readers, and the corrections named for your reading.** Four fresh readers checked the portion in turn; their
findings ran 25, 21, 14 and 4, each answered and corrected where upheld (§C6.12). Under your ruling of 21:20, and of
21:23 which replaced the stop condition, no fifth reader runs, and the corrections of the fourth reader's J1 to J3 are
named here for your reading. None of the four findings changes what is graded, by which value, on which pieces, or what
is adopted; that is the test of your ruling of 21:23, and each finding's reason is in the fourth reader's answers file:
- *J1* (M-S65 (b)). The claim that C0's strong non-segmental reference is named by none of the sorting rows the row C0
  lists with it was labelled as checked. It is checked for two of the three rows; for the row P-A0 (b) it rests on a
  reading of which of C0's two references that row means. The label now says so.
- *J2* (M-S65 (c)). The sentence saying that, under route (3), a method can still supply a reading the others miss,
  which is the ground of the placement procedure's §4 third item, was labelled as checked. The procedure states that
  ground for readings that are pooled; that readings shown side by side keep it is a reading. The label now says so.
- *J3* (§0, the row *arm of a research comparison*). Its last sentence said the portion names M-S20 (c)'s arms in words
  *"where those sections cite M-S20 (c)"*; one place cites M-S20 (c) without naming its arms. It now says *"where those
  sections speak of M-S20 (c)'s arms"*.

**The rules marked [reading] in §C6.7 to §C6.11, ratified as written unless you name one.** These are the readings that
carry a rule; readings of a fact only (what a cited file says) are not listed:
- §C6.7: *mapping* a comparison onto chapters 1 to 5 is read as saying which values would grade it on the day its arms
  are admitted, not as scheduling it.
- M-S65 (b): none of the arms is admitted; the two arms nearest the decided method (C0's unfiltered reference, C7's
  single best role assignment) are still built on the research's method; a building block's comparison has nothing to
  run on until the method it would be added to is named.
- M-S65 (c): for the retirement test of Ruling 3, the portions of the corpus are its corpora and the declared subsets,
  the pooled result is the combined result of route (1) or (2) with and without the item, and retirement is decided on
  development pieces; under route (3), how the third item is judged is not settled here.
- M-S65 (g) and (h): a stratum that cuts across or within corpora, a protected one among them, is published as a
  declared subset of each corpus; an arm that cannot emit the protocol's shared adapter is graded on what it publishes.
- M-S65's defense: the protocol's thresholds are its defaults, not results.
- M-S66: segment-label F1 is refused for M-S13's reason (it mixes boundary and label errors); M-S13's reasoning gives no
  reason against a count of matched harmonic boundaries alone, though none is published; the passage values have no
  counterpart, since chapters 2 to 6 draw no passages; a function beyond the numeral is not graded, cadences apart,
  since no held standard writes one; permissible-span survival for the decided method reduces to OQ-M29's question; the
  illegal-factor and consistency values have a counterpart where a B-statement states them; the protocol's
  selective-risk curve corresponds to agreement at coverage, per moment.
- M-S67: a component one arm does not publish is not graded for it, this file's form of the protocol's *"where the same
  vocabulary is valid"* (C1); C2's key building block is taken to change where the key changes, with the false-negative
  path named (a block that changes only the tonicized key), and the protocol's joint key-and-tonicization endpoint is
  not one of this file's values; C3's endpoints formed from M-S28's matched pairs, the protocol's matching read as not
  requiring the same key; C4's legal-factor rate counted in M-S22's form on the arm's output.
- M-S68 (c): BS-1's *one chord per bar* in BWV 846 is what the bar-count share grades; for BS-4 (the cadential six-four
  and its two readings), rival recall shows whether the reading not made principal keeps its mass only where the
  principal reading disagrees with the annotation; BS-5's bass relation by the bass note; N-141's six cases are checks of
  that arm's own build.
- M-S69: P-T0's ornament account graded by the marked tones where it publishes spelled pitches at moments; its
  disclosure of retained search graded by the withheld mass where it publishes masses; a projection belongs to the
  arm's own publication, never to the measurement; M-S17's bar on filling a gap carried to any arm; its protected kinds
  of passage published as declared subsets, and the cases of M-S68 that show one graded as M-S68 grades them.
- OQ-M28: the selection rule must also say how recorded alternatives form whole readings; none of its three values
  needs analysts' rankings of competing readings.

**Why there is one question.** I looked for a real choice left inside the portion [reading]. The portion adopts nothing,
adds no value of the decided method, and every comparison that could change the analysis waits on a separate ruling
that admits an arm. These places come nearest to a choice, and none is one now:
- *A count of matched harmonic boundaries* (M-S66's first row): the portion records that none is published and that
  M-S13 gives no reason against one; it proposes none. Adding one would be a new value for chapters 2 and 3, not a
  question of this portion.
- *OQ-M28 and OQ-M29*: each needs a rule written before it can be decided (a selection rule; a definition per
  component). They are handed on, as the portion says.
- *How the placement procedure's third item is judged under route (3)* (M-S65 (c)): left, without an open-question
  number, for the ruling that would retire an item; route (3) itself is dormant.
- *BS-2* (both spellings of an enharmonic pivot kept reachable): whether it bears on the decided method waits on
  OQ-L2-1, an open question of the L2 specification, not of this file.
- *C5 (b)*: which method's reading the product puts first when several publish and no weighing has been measured, the
  open point beside `FRAMEWORK.md` §8.7; not a measurement, so not this file's.
- *The departure from the granularity surface's item 3*: you accepted one of the same kind for the first portion; it is
  named above and accepted with the ratification.

**Points that need no question now.**
- *Your ruling of 21:23*, recorded in the rulings log and applied: none of the fourth reader's four findings changes
  what is graded or adopted (each classed in its answers file), and the passages restating what J1 to J3 changed were
  checked and still agree.
- *Owed elsewhere, not on this surface* (`records/cowork/progress.md`, *State*), for the next gathered
  specification-edit run: M-S62 (e) cites *"line 121"* for the paragraph before §0 on candidate parallel methods, which
  is now line 133; two passages that still speak of M-S64 (b)'s choice as open, ruled at 19:07; *log score* used before
  it is introduced; *figure* in the numerical sense in M-S59 (c) and M-S33 (c); finding F1 of the chapter 5 run. And the
  L3 gaps OQ-M26 (1), OQ-M26 (2) and OQ-M27, owed as an L3 act with its own surface, when is yours to place.

## 1. The question: ratify chapter 6's comparisons portion

**Which kind of change?** A ratification of rules of the measurement and documentation. No algorithm of the analysis
changes, no value stops a fit, and no running measurement tool, gate, committed reference or ruled convention changes.

### A — ratify the two §0 rows and §C6.7 to §C6.11 as checked and corrected

With it, named: statements M-S65 to M-S69; the §0 row *arm of a research comparison* and the extension of the row
*paired comparison* to two such arms; the requirement that every declared subset's rule (strata, protected kinds of
passage) be declared and pinned before its measurement runs; the departure from item 3 of the granularity surface;
OQ-M28 and OQ-M29 handed on, open; §C6.10's comparison as findings for you; §C6.11 (no audit question); the corrections
of J1 to J3 as checked by the answering sitting; and the rules marked [reading], as written. §C6.12 and the readers'
records in `records/cowork/measurement_design_ch6/` stand as the record of the checking and are not ruled on.
- *Towards the objective:* each research comparison now has a defined way to be graded before any of its methods is
  proposed for admission, so a later admission can be judged on measured differences with their uncertainty, not on the
  research's own pass rules.
- *Towards the principles:* #14 (one ratified step); #19 and #20 (no borrowed threshold, choices on development pieces,
  test pieces deciding nothing); #6 (the protocol's metrics mapped onto this file's existing values where a counterpart
  exists, rather than kept as a second set beside them) [reading].
- *Meta level:* a ratification of rules of the measurement; it acts on the measurement, not on the analysis.
- *Cost:* one edit list and one Claude Code run, landed with the Cowork side's files not yet in git.

### B — do not ratify

- *Towards the objective:* the voice-leading portion waits, and nothing is gained unless a defect is named that the
  readers missed.
- *Towards the principles:* right only if a statement is shown to break a principle; none is named here.
- *Meta level:* acts on the governance of the work, not on the measurement.
- *Cost:* the portion stays derived, and a later sitting rereads it.

### Recommendation: A

Four readers checked the portion, the last returning four findings, none of which changes what is graded or adopted;
the portion adopts nothing, adds no value of the decided method, and every comparison that could change the analysis
waits on a separate ruling. My confidence is fairly high.

## 2. What follows the ruling, and what this surface does not do

After the ratification comes the edit list: the status lines of M-S65 to M-S69 become *ratified*, and the banner's
clause on this portion becomes *ratified* with its range narrowed from *§C6.7 to §C6.12* to *§C6.7 to §C6.11*, §C6.12
being the record of the checking, as was done for the first portion. Claude Code applies it and lands the Cowork side's
files not yet in git (the progress file lists them). Then the voice-leading portion of chapter 6, whose literature
question goes to Academia at its start. This surface changes no file and writes no specification text.
