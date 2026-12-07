# The closing surface of the whole-architecture coherence review — the specification set ratified jointly, 2026-12-07

> **What this is.** Sitting 4 of the coherence review's group E: the surface on which the specification set is
> ratified jointly. It is procedure A's closing step, in the opening surface
> `ratification_surfaces/cowork_coherence_review_opening_surface_2026_12_06.md` §5, which you ratified as Ruling 1 of
> `records/cowork/rulings/cowork_rulings_2026_12_06_coherence_review_opening_sitting.md`. Written by the Cowork sitting
> booted on handoff entry 1571, model `claude-opus-5-5`. **[checked]** means read at the object by this sitting.
> **[relayed]** means taken from a record this sitting did not re-check at its object. **[reading]** means this
> sitting's inference, yours to overrule.
>
> **This message asks nothing.** The questions are in §8, one per later turn.

## 1. The words used here, in plain terms

- **The five specification files:** `FRAMEWORK.md` (the architecture and the charters), and the four derived
  specifications. These are the L0/L1 file (`cowork_derived_specification_l0_l1_2026_09_03.md`), the L2 file
  (`…_l2_2026_10_10.md`), the L3 file (`…_l3_2026_11_08.md`) and the voice-leading axis file
  (`…_voice_leading_axis_2026_12_02.md`).
- **The layers.** L0 is the notated record as given. L1 publishes facts about the sounding music and decides nothing.
  L2 makes the one joint decision: segmentation, tonality, chord and chord-tone assignment, each with its rivals. L3
  reads off the views: cadences, phrases, chord symbols, figured bass and so on. **The spine** is L0 to L3. **The
  axis** is the voice-leading axis, which stands beside the spine.
- **A charter** is a layer's entry in `FRAMEWORK.md` §5: its *Consumes* line (what it reads) and its *Publishes* line
  (what it hands on). For L0 the line is called *Given*. **The boundary table** is §5's table of which facts cross
  from which layer to which. Together these are **the boundary contracts**.
- **The edit list** is `records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md`. It
  holds 63 edits that write the group A to D rulings of 2026-12-07 into the five files. Their words were ratified
  (Rulings 1 to 8 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_edit_list_wordings_sitting.md`),
  and two sittings that wrote none of it checked it [relayed from the edit list's banner, checked at the banner]. It
  has not been run: the run waits for the applier's extension (its H5).
- **A rival chain** is a different method from the research for something our chain does, as placed in
  `reading_pass/research_sorting.md`. It is either a row classed *"Alternative path or building block"*, or a row
  classed *"Our current method rules otherwise"*.

## 2. What is put for ratification

1. **The set.** The five files as the edit list leaves them: `FRAMEWORK.md` at blob `1dd0c762…`, the L0/L1 file at
   `06e6afa6…`, the L2 file at `55927cb4…`, the L3 file at `32aad560…`, and the axis file at `6ff375c6…` (the edit
   list's H4) [checked at H4]. Each file was ratified on its own before (L3 with one sentence held out). The founding
   words of 2026-08-30 ask that the set also be ratified as a chain: *"the chosen chain evaluated as a chain against
   rival chains"* (Ruling 2 item 6 of `records/cowork/rulings/cowork_rulings_2026_08_30_detail_phase_opening_sitting.md`)
   [relayed from the opening surface §2 item 1, which checked it].
2. **Items 1 to 11 of the opening surface's §3 are answered.** The nine group A to D ruling records of 2026-12-07
   answer them, and the edit list carries each answer to its sites [relayed from the edit list's H1 and §A; the nine
   records not re-read here]. L3-S30's held-out sentence is among them; it is ratified with the rest of L3-S30 (the
   edit list's site L3-15).
3. **Items 12 and 13 are the chain itself:** the interface check of the boundary contracts, and the rival chains.
   Sittings 2 and 3 made these checks. What they found is in §3. What the record already settles about it is in §4.

## 3. What the two chain-level checks found

### 3.1 The interface check (item 12, and item 13's contracts)

Done by an established tool, `reading_pass/tools/interface_check.py`. It was checked by hand at every row and by
negative tests (#19) [relayed from the interface-check record
`records/cowork/edit_lists/interface_check_joint_ratification_2026_12_07.md` §5.3; checked at that section]. The
tool ran on the files as the edit list leaves them. Then a second tool listed every sentence in the five files that
names another layer's facts (871 sentences), and every listed sentence was read at its source (the record's §6 to §11).

**What passes** [checked at the record's §5.1 and §5.2]:
- **Every layer reads only from layers that have a boundary row to it** (check C2).
- **No fact is published by two layers** (check C3, by name). This is principle #6 at the interfaces.
- **Every read named in the items below is allowed by a *Consumes* line** [checked at each item in the record's
  §7.2, §8.2, §9.2, §10.2 and §11.2]. So what the items find are gaps in what the contracts and some statements
  *say*, not reads a contract forbids.

**What does not pass, sorted into four kinds** [the sorting is this sitting's reading; each item is the record's]:

**Kind 1 — the contracts state less than the ratified files do.**
- (a) **L0's *Given* line** does not name rests, stem direction, tremolo marks, breath marks, caesuras, tempo
  markings, slurs, articulation signs, dynamic markings and hairpins, or the record file's declared-mode tag. The
  L0/L1 file's L0 supplies all of them (record §7.2 item 2, §8.2 item 5, §5.4 item 5).
- (b) **L1's *Publishes* line** names fewer facts than S-50 of the L0/L1 file, which says what L1 publishes
  *"exactly"*. Missing: ten kinds of notated boundary evidence, each with its scope (not five); the positioned marks
  list; the junction adjacencies; the span's edges; the PEDAL-HELD attribute; the ornamental attachments; the
  silent-notes and annotation carriers; the defect flags; the interval content with each cue; the sounding set of
  each slice by event identity; the witness of the lowest sounding pitch; and the metric level's period. L2, L3 and the axis each read some of
  these (record §7.2 item 3; confirmed from the readers' side at §8.2 item 2, §9.2 item 2, §10.2 item 3 and §11.2
  item 4).
- (c) **L2's *Publishes* line** names *"per span, the rivals with their mass"*. It does not name the rival objects
  that cover several spans, the ranked whole readings, the principal reading as such, the withheld mass, or the tie
  flag. Between them, L3 and the axis read each of these (record §9.2 item 3, §10.2 item 2, §11.2 item 3).
- (d) **The axis has no *Publishes* line at all.** The axis file says what it publishes: phrase-boundary strengths
  and candidates with their rivals and mass, the three per-voice local-change profiles, the stock patterns' tones,
  degrees and located instances, the pairwise motions and intervals, the voicing per slice, and two stand-ins. So
  check C4 (every published fact is read or named as an end product) cannot be run for the axis (record §5.4 items 7
  and 9, §11.2 item 1).
- (e) **§3.2's list of end products** does not name four facts L3's charter publishes: the form-function names, the
  key areas, the pivot label, and the chord member of the lowest sounding note (record §5.4 item 8).
- (f) **The acyclicity rule** is called *"the charter's spine–axis contract"* in a ruling the L0/L1 file quotes. The
  charter states no such rule; the axis file states one (record §7.2 item 7). The quotation is the ruling's words.
- (g) **Four rows of the boundary table name fewer facts than the readers consume.** These are the rows L0 → L2,
  L1 → L2, L1 → L3 and L0 → L3 (record §5.4 items 1, 2, 4 and 6). The note of 2026-11-28 under the table says the
  *Consumes* lines govern and the table summarises them. So these are gaps in a summary, not breaches.

**Kind 2 — ratified statements that a later ruling has made wrong, in a way a builder would act on.**
- (a) **L3-S9 (i) and its falsifier.** On 2026-12-02 you ruled that L3 reads the axis's three per-voice local-change
  profiles (Ruling 1 of the melodic-phrase record). L3-S9 (i) still names only L1's per-voice relations. Its
  falsifier says it is *"falsified if any term reads a quantity not published by L0, L1 or L2"*. So as written, the
  ruled read falsifies the statement that is supposed to carry it (record §9.2 item 4).
- (b) **L3-S37 and its falsifier**, the statement of L3's inputs, have the same staleness. L3-S37 says *"L3 consumes
  what L0, L1 and L2 publish, and nothing else"* (record §10.2 item 1).
- (c) **L3-S37's *"nothing else"* has no exception for the catalog of named progressions.** L3's *Consumes* line
  reads the catalog, and `FRAMEWORK.md` exempts that read from §3.1's *"And nothing else"*; L3-S37 and its falsifier
  carry no such exemption. The record left open whether a catalog entry is a *"value"*
  under that falsifier (record §10.2 item 1).

**Kind 3 — one finding that is not a slip.** `FRAMEWORK.md` §6.8 says *"L3 publishes the contradiction as its own
fact and does not act on it."* B5's *Not falsified by* says the same of *"the later layer"*, and §8.4's heading
states it as a principle. Yet L3's *Publishes* line names no contradiction, and the L3 file carries none (record §7.2
item 1). So either L3 lacks a published fact that three passages rest on, or those passages say more than the method
does. Neither record settles which [reading]. Either answer is a change to the method as the specifications define
it.

**Kind 4 — names and wordings that went stale. No reading changes.**
- **One L1 fact under four names.** The charter's name is *notated boundary evidence*. Elsewhere it appears as
  *notated phrase evidence* (the L1 → L3 row; `FRAMEWORK.md`'s note on why the phrase reading is a decision; L2-S49's
  falsifier and the entry beside it; the L3 file's Terms row and L3-S9's Defense), as *notated punctuation evidence*
  (the L0/L1 file's §0, quoting Ruling 56), and as *Notated section evidence* (L3-S23 (i)) (record §5.4 item 3, §7.2
  item 4, §8.2 item 1, §9.2 item 1).
- **Facts under names the charter does not carry:** *"L3's phrase ends"* in the axis file (record §11.2 item 2);
  *"L1's published note facts"* in a quoted ruling (record §10.2 item 4); *"its chords-only mark"*, given to L3 in
  SP-6 (record §11.2 item 5); and *"the type of an elaboration"* in R-4 (record §7.2 item 6).
- **Wrong attributions or claims:** Appendix A.5 item 2, *"phrase structure moved off the harmonic spine"* (record
  §7.2 item 5). L2-S1's premise, *"Under L1 these become one chord plus an elaboration assignment"* (record §8.2 item
  3). The sentence beside S-45 on Row 11.8 (record §7.2 item 8).
- **Lists of another layer's facts at an older width:** the L2 file's and the L3 file's Terms rows for the layers;
  L2-S27's chord symbol; L2-S49's list of what L2 does not read (record §8.2 item 4, §9.2 item 5).
- **Notes whose state has been overtaken:** the note beside S-1 and S-2 on the declared-mode tag; the entry beside
  L2-S19 on the pivot label; the Defense of the axis's shape statement 2. Also, three L3 Defenses quote the charter's
  former phrase paragraph (L3-S8, L3-S9 and L3-S10), and two comparison notes of the axis use the former numbering
  (record §7.3, §8.3, §9.3, §11.3).

**Not an item here.** Decisions-register entries D-476 to D-485 are received at L3 only in part (record §10.3).
Whether the register records that is for the register's own route. The register cannot take new entries while
`cowork_register_rule_c_suspension_2026_08_28.md` is the route [checked at `CLAUDE.md`'s decision-surface block].

### 3.2 The rival chains (item 12's *"against rival chains"*)

From the rival-chains record `records/cowork/edit_lists/rival_chains_joint_ratification_2026_12_07.md` §4. Its tool
`reading_pass/tools/rival_chains.py` was checked against a declared hand sample [checked at the record]:
- **158 parts in scope:** 81 *"rules otherwise"* and 77 *"Alternative"*.
- **Every Alternative sits in at least one of the three places:** a declared parallel method, kept out with a written
  reason, or the measurement list.
- **32 *"rules otherwise"* parts sit in none of the three.** Their destinations say only *"beside our statement"*.
  Read at their rows, they fall into three groups:
  - **(a) 2 parts (L2-10, N-109)** name `FRAMEWORK.md` §3.3: inference *"does not depend on any style identity, on
    any preset a user may have chosen, or on any presentation concern"*.
  - **(b) 7 parts** name a charter design point, such as *"Spelling is given, not inferred"* or *"Meter is given"*.
    Rows I-01 and I-02 (b) attach that same question to `FRAMEWORK.md` §8.7 and put it on the measurement list.
    These seven do neither.
  - **(c) 23 parts** state only how our method differs; 12 of them are Batch 1's seed rows.
- **55 parts sit in one place where the placement procedure owes them two.** 16 Alternatives have a parallel-method
  place but no measurement-list place. 39 parts (14 Alternatives and 25 *"rules otherwise"*) have a measurement-list
  place but no parallel-method place. These were listed by identifier, not read one by one (record §4 item 6).

## 4. What the record and the principles already settle — no choice in these

Under `CLAUDE.md`'s decision-surface block, steps 1 and 2 (D-599), these follow from rulings already given. They are
put to you for ratification as a derivation (§8, question 1), not as options.

1. **Kind 2 is fixed before anything rests on L3-S9 or L3-S37.** L3-S9 (i) names the axis's three profiles as the
   ruling places them. L3-S37 names the axis read and the catalog. Their two falsifiers admit both, as L3's *Consumes*
   line already does. *Ground:* your ruling of 2026-12-02 is the governing text. A statement and falsifier that forbid
   it are stale, and you ruled on 2026-09-22 that staleness is fixed without asking. Principle #10: a builder must be
   able to compare code with a correct specification, and here the specification contradicts itself.
2. **Kind 1 is fixed in the charters, by kinds of fact, each pointing at the statement that lists the items.** The
   L1 line points at S-50; the axis's new *Publishes* line points at MP-3, SP-2 to SP-5, PW-2 and VC-1. **The
   charter does not copy the detail lists.** *Ground:* #6 — S-50 already says *"exactly"* what L1 publishes, and a
   second full list would be a second home that drifts, which is how kind 1 arose. #10 and #19 — the axis needs a
   *Publishes* line so that check C4 can run on it. Item 13 makes the contracts themselves a subject of this review.
   This also answers the record's three open questions on the charters (§7.2 item 3, §9.2 item 3, §11.2 item 2). The
   whole readings, withheld mass and tie flag are named as kinds of L2 fact. The phrase ends are named within L3's
   phrase grouping. §3.2 gains L3's four facts. The spine ↔ axis row states the acyclicity rule the axis file states,
   since the ruling quoted beside S-53 calls that rule *"the charter's spine–axis contract"*.
   The four summary gaps of kind 1 (g) stay as they are: the 2026-11-28 note makes the table a summary, and it says so.
3. **Kind 4 is fixed as staleness**, where the words are the files' own. Where they are a ruling's quoted words (the
   L0/L1 file's §0, Ruling 56; the modal-counts ruling; Ruling 62), they are not edited. A short note beside names the
   charter's term, as the record proposes at §7.2 item 4. *Ground:* your rule of 2026-09-22, and #12: a ruling's
   words are kept as ruled.
4. **The words of every fix in 1 to 3 go on a wordings surface and are ratified before they enter an edit list.**
   *Ground:* the standing file §3 item 7 — the edit-list writer flags and does not author words. This is the route
   the staleness fixes in the present edit list took (its Edits 29, 47, 53 and 61).
5. **The 32 rival parts are placed before the set is ratified.** *Ground:* procedure A, as you ratified it, ends with
   *"each rival chain … named with where it went (declared parallel method, kept out with its reason, or to
   measurement)"* (the opening surface §5). "Nowhere" is not one of the three. The placements follow the placement
   procedure's §3, as the rival-chains record quotes it [relayed]:
   - (c) the 23 are owed a candidate-parallel-method place and the measurement list. Each is read at its row first,
     and is kept out instead, with the rule written as the reason, where a product-wide rule excludes it.
   - (b) the 7 are attached to the design-point question and put on the measurement list, as I-01 and I-02 (b) already
     are.
   - (a) the 2 are kept out, with §3.3 written as the reason. This rests on the reading that §3.3 is a product-wide
     rule; it sits under *"Context and scope — the external view"* [relayed from the rival-chains record §4 item
     3 (a); the reading is that record's and this sitting's, yours to overrule].
   The edits are to destination cells of the sorting file. That is Cowork's own file, on its own route. No rival is
   adopted or rejected.
6. **The other 55 single-place parts are completed on the sorting's route before the measurement list is used**
   (the measurement-design phase). They already meet procedure A, so they do not hold up this ratification.
   *Ground:* the placement procedure's §3 owes both places to both classes, unless a product-wide rule excludes one.
7. **Kind 3 is not settled here.** It needs §6.8, B5, §8.4 and the L3 file read against each other, and either answer
   changes the method. It gets a small decision surface of its own. Where it falls relative to ratification is part
   of question 2.

## 5. What this does to the algorithm

- **Documentation only:** everything in §4 items 1 to 6. These bring the contracts and stale statements into line
  with what is already ratified, and fill in sorting destinations. **No reading the analysis commits to changes, and
  no rival is adopted or rejected.**
- **Algorithmic, and not decided here:** kind 3 (§4 item 7).
- **The joint ratification itself** adds nothing to the algorithm. The edit list it ratifies writes in additions you
  ruled on 2026-12-07, which are already decided. In L2: candidate scores turned into masses, one fitted scale, and
  what a shortcut must keep; in a minor tonality the degree counted on the natural-minor collection, an applied
  chord's target read in the mode of its own quality, and the rule for the pair terms at a repeat junction. In L3:
  three declared cadence vocabularies under six rules; and the continuo-grain figure under a held bass note. Ruling 1
  of the item 9 record fixes what one published field holds (the figure: the bass member only).
- **So the currently decided method:** the standing file's §4 states the L3 method (`FRAMEWORK.md` §5's L3 block as
  amended, written into the ratified L3 file) and the 2026-12-07 additions just listed [checked at the standing file
  §4]. For the other layers it is their ratified files, under `FRAMEWORK.md` §5's charters [reading].

## 6. The order — three ways, weighed

All three place the 32 rival parts first (§4 item 5). All three end in the one Claude Code run, which applies the
edit list (and the second list, if there is one) and is still waiting for the applier's extension anyway. After that
comes the phase's retrospective. They differ in **what is ratified, and when**.

**A — Ratify the set now, as the edit list leaves it, with §3's failures recorded.** Kinds 1, 2 and 4 then go to
the gathered specification-edit run after the external-research comparison (the standing file §2 item 24). Kind 3
goes to its own surface whenever it is taken.
- *Towards the ultimate objective:* the comparison with the external research starts soonest. But it would be made
  against contracts that do not state what L1, L2 and the axis publish. The first part of that comparison is to
  answer the compilation handoff's five interface questions *"against our specifications"* (step 1 (a) of the plan)
  [checked at the standing file §6; the five questions not read here]. And L3-S9 and L3-S37 would stay
  self-contradicting through that comparison.
- *Towards the principles:* the ratified ambition allows it — *"the interface check passes or its failures are
  recorded"* (the opening surface §6). But #10 is not met for the time being: the ratified text contradicts itself at
  kind 2.
- *Meta level:* acts on the specifications. *Cost:* fewest sittings before ratification. The fix work is not saved,
  only moved later.

**B — Fix first, then ratify the set as both edit lists leave it.** Kinds 1, 2 and 4 go into a second edit list,
with their words ratified on a wordings surface. Kind 3 is settled on its own small surface. The interface tool is
run again on the result. Then a short closing act ratifies the set.
- *Towards the ultimate objective:* the chain is ratified as it will stand. The established tool is run again on
  the fixed text, so the chain is ratified with no known failure of kinds 1 to 3 left in it [reading: a prediction,
  which the rerun tests]. The external comparison then meets contracts that say what each layer publishes, and C4 runs for the
  axis. This is the founding text's *"evaluated as a chain"*, done on the chain as it will stand.
- *Towards the principles:* #10 is met before ratification. #6 is kept, because the charter points at its lists and
  does not copy them. #19: the established tool confirms the result rather than a reading.
- *Meta level:* acts on the specifications; one more edit list, one more surface, no new governance. *Cost:* the most
  sittings before ratification [reading: about five — an inventory with words, a check, kind 3's surface, the rival
  placements, the tool rerun]. No extra Claude Code run, since the one run waits for the applier's extension anyway
  [reading: whether the second list is appended to the first or applied in the same run is for its writer to settle
  from the applier's instruction].

**C — Fix only kinds 2 and 3 first; ratify; leave kinds 1 and 4 to the gathered run.**
- *Towards the ultimate objective:* removes what a builder could act on wrongly (kind 2), and settles the one
  question about the method (kind 3). But the contracts, which item 13 made a subject of this review, are ratified
  while known to be incomplete. And the external comparison meets them that way.
- *Towards the principles:* #10 is met for the statements that contradict themselves. Item 13 is only partly met.
- *Meta level:* acts on the specifications. *Cost:* between A and B.

**Recommendation: B.**
- *Towards the objective:* only B runs the interface check again on the fixed text before the chain is ratified. Only B hands the external
  comparison contracts that state what each layer publishes. The comparison's first part asks exactly about
  interfaces.
- *Towards the principles:* B meets #10 before ratification and keeps #6, by pointing rather than copying.
- *On the meta level:* B adds no governance. The extra cost is a few Cowork sittings and no Claude Code run, because
  the one run is waiting anyway.
- A saves no work, since every item of §4 is owed either way (kinds 2 and 4 under your rule of 2026-09-22, kind 1
  under item 13, the rival placements under procedure A); it only moves the work later and the ratification earlier. C saves part of that, at the price of ratifying contracts known to be
  incomplete.

## 7. What this surface does not do

It edits no specification file, sorting row or edit list. It writes no dispatch. It adopts or rejects no rival. It
settles kind 3 in neither direction. It allocates no decisions-register identity.

## 8. The questions, one per later turn

1. **Do the derivations of §4 stand?** (Documentation only, except item 7, which leaves kind 3 open.)
2. **Which order: A, B or C (§6)?** (Order of work only. Under B, the ratification itself is a later short act. Under
   A or C, a third question follows: whether you ratify the set jointly now.)

## 9. The check of this surface, run after writing as a pass of its own

Run after writing, as a pass of its own, for coherence, completeness, correctness and words wider than their
ground. Every citation of the two records and the edit list was re-opened at its section. Found and corrected before
landing:
- **Wider than the ground:** *"No reading was found that a layer's Consumes line does not allow … So the layers are
  not wired wrongly"*. Rewritten to what the items show: every read the items name is allowed. *"L3 and the axis read
  all of these"* became *"between them … each of these"*. *"Only B ratifies a chain that passes its own interface
  check"* and *"the check passes"* were predictions; rewritten as the rerun, marked a reading. *"A saves no work, since
  every fix in §4 is owed … under your rule of 2026-09-22"*: that rule covers kinds 2 and 4 only; rewritten with each
  item's own ground. *"The register records this on its own route"* became *"whether the register records that is for
  its own route"*.
- **Incorrect or incomplete:** kind 2 (c) said the *Consumes* line *"makes"* the catalog exception; the record says
  `FRAMEWORK.md` exempts the consume line's read from §3.1's *"And nothing else"*. Rewritten. Kind 1 (b) lacked the
  metric level's period (record §10.2 item 3). Added. §5's *"currently decided method"* was cited as wholly checked at
  the standing file §4, which states the L3 method only; the rest is now marked a reading.
- **Grounds not stated:** the acyclicity fix (§4 item 2) now names its ground. The 23 rival parts (§4 item 5 (c)) are
  now read at their rows first, as the procedure's product-wide exception asks. §4 item 5 (a)'s reading is now marked
  as relayed from the rival-chains record. B's *"no extra Claude Code run"* is now marked a reading, with what it
  leaves to the list's writer.
- **Checked and found to hold:** the route of §4 item 4, at Edits 29, 47, 53 and 61 (each cites the wordings surface
  §14.2, §24.8, §29.6 and §34.8 and a wordings ruling); C2 and C3 passing (record §5.1, §5.2); the counts 158, 81, 77,
  32, 2, 7, 23, 16, 39 and 14 (rival-chains record §4); the five H4 blobs.

None of these is a degradation tell as the ruling of 2026-08-15 lists them. Each is an overstatement or an omission
caught by this check, not a summary cited in place of a source, a count never derived, or a claim revised across
messages.
