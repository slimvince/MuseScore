# The coherence review, group B — what earns a place in the architecture, 2026-12-07

> **STATUS: RULED 2026-12-07** — item 5 by Ruling 1 ("A"), item 6 by Ruling 2 (ratified as §3.2), item 7 by Ruling 3
> (ratified as §4.2), item 8 by Ruling 4 ("A"), all of
> `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_b_sitting.md`; the record's words govern.
> *Former status line, kept:* **STATUS: DECISION SURFACE, nothing ruled.** Written by the Cowork sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_forty_two.md`, model `claude-opus-5-5`. Asked
> for by that entry's §3 item 1 and the standing file's *Next* line
> (`records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6): procedure A of the coherence review's opening surface
> (`ratification_surfaces/cowork_coherence_review_opening_surface_2026_12_06.md` §5, ruled 2026-12-06) takes that
> surface's §3 items in groups, each answered or placed with a reason. This surface takes **group B, items 5 to 8**.
>
> **Labels.** **[checked]** read at the object by this sitting; **[relayed]** taken from a record this sitting did not
> re-read at its home; **[reading]** this sitting's inference, yours to overrule.
>
> **Documentation and algorithm.** Items 6 and 7 are answered from the record and change documentation only. Items 5
> and 8 each offer alternatives; §7 says, per alternative, whether it only changes documentation or also the algorithm
> as the specifications define it. **None of the alternatives recommended here changes the algorithm.** The currently
> decided method is the one the ratified specifications state: `FRAMEWORK.md` §5 with the derived L0/L1, L2, L3 and
> voice-leading axis specifications as ratified, with L3-S30's one Defense sentence on `V6 V65` held out (the standing
> file §4) [relayed from the opening surface's banner], and with the four rulings on group A of today, all documentation
> only. In that method: the voice-leading axis has four objects (the accepted melodic phrase, the stock outer-voice
> patterns, part-writing, and chord voicing and arrangement) and no texture object; no advisory output exists anywhere;
> one method of inference is specified; and the spine's layers are L1, L2 and L3, with L0 the input contract.

---

## 1. The words used, explained once

- **The spine**: the harmonic layers, read in order. **L0** is the input contract, the notated score as given, and is
  named *NOT A LAYER* in `FRAMEWORK.md`. **L1** publishes facts and decides nothing. **L2** decides tonality, chord,
  segmentation and chord-tone assignment together. **L3** reads off what follows from L2's decision (cadences, phrases,
  chord symbols and so on).
- **The axis**: the voice-leading axis, beside the spine, ratified 2026-12-06 in
  `cowork_derived_specification_voice_leading_axis_2026_12_02.md`. It is written as four **objects**, not layers: its
  shape statement 1 says it *"names no layers inside the axis"* and its *Status* settles that for this phase.
- **The outgoing design**: `cowork_voiceleading_axis_design.md`, the axis design written before the derivation. Its
  components VL-A, VL-B and VL-C are built and dormant in the code; the others (VL-D to VL-H) are named only.
- **Texture**: how the voices of a passage relate as a whole: one melody with accompaniment, all voices moving in the
  same rhythm, voices moving in parallel or doubling each other, independent lines.
- **Arrangement**: how the music is distributed among the instruments or voices, and which role each part plays
  (melody, harmony, rhythm).
- **An advisory consumer**: a program that reads the analysis's facts to tell a writer something about their music, for
  example a part-writing checker that flags parallel fifths. It advises; it does not analyse.
- **A method of inference**: one complete way of producing readings. `FRAMEWORK.md` §8.7 allows more than one behind
  the product's one entry to inference. A **parallel method** is any method beside the one now specified.

## 2. Item 5 — texture as an object of its own, and arrangement's home

### 2.1 What the record holds

1. **The charter's objects** (`FRAMEWORK.md` lines 628 to 630) [checked]: *"the accepted melodic phrase, chord voicing
   and arrangement, part-writing, the stock eighteenth-century outer-voice patterns"*. Arrangement is named in the same
   object as chord voicing. Texture is not named.
2. **Shape statement 8, ratified 2026-12-06** (axis lines 335 to 348) [checked]: texture is *"**not placed on the
   axis as an object**"*; the facts the texture rows offer (parallel and doubled lines, which line carries the melody)
   are recorded as candidate inputs to the melodic phrase and to chord voicing, *"each to be declared at that object if
   used. Whether texture becomes an object of its own is carried to the whole-architecture coherence review."* Its
   *Premise*: *"No object needs a texture fact at the baseline."* Its false-negative path: the melodic phrase needing
   to know which voice is the melody. Its *Defense*: the three texture rows of the research were graded NOT CENTRAL.
3. **The conflict carried with it, C-27** (axis lines 1403 to 1408) [checked]: the outgoing design's one judgment
   component, VL-C, *"classifies the texture of a span into four classes from the motion and interval profiles"*, and is
   described as built and dormant. *"So the outgoing design has on the axis an object the derived shape does not
   have"*.
4. **What VL-C is, at the outgoing design** (§5.3, lines 364 to 367) [checked]: it owns *"the *measured-motion
   evidence* contribution to the question "what texture is this span?""*. Its §10 describes it as *"empirically-unvalidated at per-piece granularity"* [checked at the design; relayed for the
   build itself].
5. **Arrangement, at VC-2 (c)** (axis lines 1274 to 1275) [checked]: *"whether a role is published for a notated
   voice or a group of voices, and whether arrangement is this object's or texture's (shape statement 8)."* The
   candidate the research offers for roles is row 13's layer taxonomy, whose extract routes it to texture and its corpus
   to measurement design (VC-2, *Defense*, lines 1290 to 1294) [checked].
6. **The framework's rule on owners** (`FRAMEWORK.md` §8.2, lines 810 to 812) [checked]: *"Every analysis object has a
   named owner. An unowned object is how one concern gets built twice in two places."*

### 2.2 What the record settles, and what it leaves

**Arrangement's home is settled by the charter's own words** [reading]. The charter names *"chord voicing and
arrangement"* as one object, and VC-2 (c)'s alternative, texture, exists only if texture becomes an object. So if
texture stays off the axis, arrangement is the voicing object's and VC-2 (c) loses its second branch; the roles
themselves (which part is melody, which harmony) stay a decision of that object's gap, not taken.

**What remains is a real choice: whether texture becomes an object now.** Nothing in the record forbids it, and
nothing needs it: no object reads a texture fact at the baseline, and no measurement this sitting found shows that a
texture judgment improves a reading [checked: shape statement 8's *Premise*; reading for the absence of a measurement,
which was not searched for beyond the sections read here]. On the other side, a texture classifier already exists in the code,
dormant, and §8.2 asks that every analysis object have an owner.

### 2.3 The alternatives

**A — Texture stays off the axis now; its candidates are placed, and its route in is named.** Shape statement 8 stands.
VL-C's classifier and row 13's taxonomy are entered in the measurement-design phase's inputs as candidate methods for
a possible texture object. Texture becomes an object only when an object declares it needs a texture fact (the false-
negative path shape statement 8 already names) or a held-out measurement shows that a texture judgment improves a
reading. Arrangement is the voicing object's, as the charter says.
- *Towards the ultimate objective:* nothing is adopted unmeasured, and neither candidate is shut out: both keep a
  place and a stated route in.
- *Towards the principles:* #18 to #20 (admission by measurement); the parallel-paths ruling that a method is retired
  only by measurement, since VL-C keeps a place. **A cost to §8.2:** until texture is an object, the dormant VL-C code
  is owned by no object of the derived architecture. A difference between specification and code is evidence for the
  audit (the phase rule of 2026-08-15), so the audit would meet it there.
- *Meta level:* acts on the architecture, by settling what is in it. One entry added to the measurement-design inputs.
- *Algorithm:* none changed. *Documentation:* shape statement 8's *Status*, C-27 and VC-2 (c) record the settlement.

**B — Texture becomes a fifth object of the axis now, as a declared gap.** The charter's list of objects gains
texture; the object publishes nothing at the baseline; VL-C and row 13 are recorded as its candidates, not adopted;
VC-2 (c) stays open between the voicing object and texture.
- *Towards the ultimate objective:* a home is ready if a texture judgment proves useful; it publishes nothing, so it
  neither helps nor harms a reading now.
- *Towards the principles:* meets §8.2 at once (VL-C's question has an owner). Against shape statement 8's *Premise*,
  which you ratified on 2026-12-06, and it names an object that no consumer needs and no method fills.
- *Meta level:* acts on the architecture, at the charter.
- *Algorithm:* the charter's list of objects changes, which is part of the architecture the specifications define;
  no computation changes, because the object publishes nothing.

### 2.4 Recommendation: A

Towards the objective, A and B are equal now: neither changes a reading, and both keep VL-C and row 13 in place. A
keeps that place without naming an object that nothing needs. Towards the principles, A keeps the ratified shape
statement 8 and #18 to #20; its one cost, §8.2's owner for the dormant code, is met by the audit, which is where the
record already sends differences between specification and code. On the meta level, A adds one entry to a list; B
amends the charter.

## 3. Item 6 — the home of an advisory consumer of the axis's facts

### 3.1 What the record holds

1. **C-20** (axis lines 1346 to 1353) [checked]: the outgoing design calls the part-writing checker VL-H *"advice
   generation, not analysis — and a distinct output kind"*; PW-3 (c) says reading a departure as an error *"is a
   checker's reading of a composition, which the analysis is not"*. *"The two agree that checking is not analysis."*
   They differ only on where the advisory sits: the outgoing design keeps it on the axis; the derived file places it
   nowhere.
2. **The outgoing design** (§5.4, lines 449 to 460; §16 A7, lines 723 to 726) [checked]: VL-H is *"user-named
   2026-07-03"*; it would check parallel perfect intervals, awkward leaps for singers and tendency-tone resolution; ask
   A7 records it as *"the advisory consumer"*, a claim *"discharged only at each component's own ratified design"*.
3. **What the analysis is** (`FRAMEWORK.md` §1.1, lines 129 to 132) [checked]: it *"takes a notated score and produces
   a harmonic reading of it"*. Its scope (§1.3) is the layers, their questions, consumes, publishes and boundaries.
4. **The axis is part of the analysis** (`FRAMEWORK.md` §5, *The second axis*, line 630) [checked]: its objects *"form
   a **second axis** with its own layers, running beside"* the spine.

### 3.2 What follows from the record

**No real choice remains** [reading]. Both the outgoing design and the ratified axis file say that checking is not
analysis, and the axis is part of the analysis. So an advisory consumer is not an object of the axis and not a layer:
its home is **outside the analysis, as a consumer of what the analysis publishes**, specified in a design of its own when
the product commissions it. The analysis owes it nothing beyond publication: it reads the facts the axis and the spine
already publish (for a checker, PW-2's relative motion and vertical intervals, L1's melodic intervals, and the scale
degrees SP-3 reads against L2's tonality). Where it needs a fact nobody publishes, that is a question for the object
that would own the fact, decided there. This does not decide whether or when the checker you named on 2026-07-03 is
built; it decides only that its claim no longer sits on the axis. That claim (A7) is in the outgoing design, which the ratified files
replace; this is why it is put to you to ratify or overrule (D-599).

- *Towards the ultimate objective:* the analysis stays a reading of the music, not a judgment of the composer; the
  checker can still be built on everything the analysis publishes.
- *Towards the principles:* #7 (the axis holds only what belongs to it); #6 (the checker reads, never re-derives);
  `FRAMEWORK.md` §8.1 (publish once, consumers read).
- *Meta level:* acts on the architecture, by placing a consumer outside it. Documentation only (§7).

**Found with it, not changed here:** whether the per-pair motion events of C-22 (at every onset of either voice, not
only at chord changes) are published is PW-2's and PW-3 (a)'s open question; a checker would want them. It stays there.

## 4. Item 7 — may a parallel method span several layers, and how does it sit with #7?

### 4.1 What the record holds

1. **Why it is here.** Ruling 2 of `records/cowork/rulings/cowork_rulings_2026_12_02_research_protection_sitting.md`
   (lines 63 to 65) [checked]: *"Left UNSETTLED and not decided by this ruling: whether a parallel method may span
   several layers, and how such a method sits with principle #7."* `FRAMEWORK.md` §8.7 carries it here (lines 867 to
   868) [checked].
2. **Your words that admitted parallel methods** (the parallel-paths record, lines 28 to 31) [checked]: *"Within our
   inference machine - in order to collect as many good inference alternatives - we therefore CANNOT forbid parallell
   paths (mutually exclusive or imcompatible or what you want to  call it)."*
3. **§8.7 as written** (`FRAMEWORK.md` lines 846 to 859) [checked]: one entry to inference; behind it more than one
   method or building block; every reading carries its method's name; masses compared only within one method until a
   measurement decides; *"Each method is bound by the product-wide rules … and by the guiding principles, and not by
   another method's own design statements"*; *"A parallel method reads the facts the lower layers publish and does not
   re-derive them."*
4. **What a layer is** (`FRAMEWORK.md` §4.1, lines 260 to 262) [checked]: *"A layer is a question, with its own
   evidence and its own published facts. Two layers may be decided in one act. What a boundary forbids is one layer
   answering another layer's question, or consuming a fact that no layer has published."* The lines after it (264 to
   269) say a layer boundary is *"a boundary of **responsibility and of published fact**"*, not a boundary in time.
5. **Principle #7** (`CLAUDE.md`, *Guiding principles*) [checked]: *"Adhere to layers. Enhance a layer only with
   algorithms/methods that belong to it, nothing else. Worst case, this forces a layer redesign rather than a cross-layer
   patch."*

### 4.2 What follows from the record

**The record already answers both halves, and no real choice remains** [reading]. §4.1 allows two layers' questions to
be decided in one act, and §8.7 binds every method by the guiding principles, #7 among them. Read together:

- **A parallel method may span several layers.** A method that decides, say, L2's and L3's questions together is one
  act deciding two layers, which §4.1 allows. Forbidding it would forbid a kind of parallel path, which your words of
  2026-12-02 rule out.
- **It sits with #7 on three conditions, each already in the record:** (i) each answer it gives is published on the
  surface of the layer whose question it answers, under that layer's publication contract, carrying the method's name
  (§4.1's *"its own published facts"*; §8.7); (ii) it reads only facts some layer below its lowest layer publishes, and
  re-derives none (§4.1's last clause; §8.7; #6); (iii) it answers no question that no layer owns. If a method needs a
  question no layer owns, that is #7's worst case: the layers are redesigned at the framework, by your ruling, and the
  method does not carry the new question on its own (§8.2's named owner; #7).
- **What such a method is not allowed by this:** inside it, a later layer's evidence may not override an earlier
  layer's committed answer by a numeric comparison before the two are on a declared common scale (§8.4, lines 833 to
  837) [checked]. A joint decision over both questions is not such an override [reading; §8.4's
  measured ground *"expressly does not bear on a fitted joint decode over spans"*, lines 828 to 829].

- *Towards the ultimate objective:* rival chains from the research that decide several questions together keep a place
  behind the one entry, to be measured, which is what the research-protection rulings ask.
- *Towards the principles:* #6, #7 and §8.2 stated as conditions; the parallel-paths rulings applied as ruled.
- *Meta level:* acts on the architecture. Written into §8.7 beside the sentence that leaves it open (§7).

**For the joint ratification's interface check:** with several methods, the unit the check tests is a fact as published
by one method; the opening surface's *"every fact read has one publisher"* (its §5 A) then means one publisher per
method [reading].

## 5. Item 8 — Δ7, what earns a layer

### 5.1 What the record holds

1. **Δ7** (`FRAMEWORK.md` Appendix A.4, lines 1525 to 1530) [checked]: the incumbent admits a layer on three co-equal
   gates, of which separation of concerns is sufficient alone; *"The derived framework applies a stricter test: **a
   layer must answer a question and must be able to be wrong about the music.** Under that test an evidence source is
   not a layer, and a view is not a layer."*
2. **The same test, used in the first-stage draft** (Appendix B, S4 (c), lines 1891 to 1893) [checked], to exclude a
   decomposition by evidence type: *"A layer must be able to be wrong about something; a bass layer cannot be wrong, it
   can only be mis-consumed."*
3. **The body's definition** (§4.1, line 260) [checked]: *"A layer is a question, with its own evidence and its own
   published facts."* It does not state the *"able to be wrong"* half as a test of what a layer is. A search of the
   body (lines 1 to 1360) for *wrong* finds the nearest wording in the reason given just after it (line 267): each
   question needs one home *"so that it can be specified, measured, and found wrong"* [checked by search].
4. **L1, as the body describes it** [checked]: its heading names it a layer and gives it a question, *"at which moments
   **may** a harmony begin"* (lines 354 to 356); and §4.3 says of its work: *"Nothing here is a judgment, so nothing here
   can be wrong about the music."* (lines 308 to 311).
5. **D-034**, a decisions-register entry, LIVE, homed in `ARCHITECTURE.md` (`DECISIONS.md` line 264;
   `decisions/group_C.md` lines 192 to 206) [checked]: *"A new layer or axis is admitted only when it clears three
   co-equal gates"*, with separation of concerns *"enough on its own, even with no immediate accuracy gain"*. It is the
   incumbent's rule Δ7 differs from.
6. **How it came here** (`records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_surface_11_part_2_sitting.md`
   lines 48 to 49) [checked]: Δ7 *"goes with the whole-architecture coherence review"*; the register status of D-033 and
   D-034 *"waits for the register's own route"*.

### 5.2 What the record settles, and what it leaves

**The framework already holds the test**: Δ7 is ratified text, and it says the derived framework applies it
[reading]. **What it leaves is a contradiction inside the framework, which is why it is a real choice:** read literally,
the test excludes L1. L1 publishes facts and evidence and, by §4.3, cannot be wrong about the music, while Δ7 says an
evidence source is not a layer. The body still names L1 a layer, with a question. And the test sits only in the
appendices, so a future proposal (a texture object, the hierarchical layer DP-O leaves open, a parallel method's new
question) has no stated rule in the body to be judged by. D-034's register status is not decided here: the register
cannot take a change while `cowork_register_rule_c_suspension_2026_08_28.md` is the route.

### 5.3 The alternatives

**A — The test is written into the body, for the layers that decide; L1 is named as the one layer that publishes facts
only.** §4.1 gains: a layer that decides must answer a question and be able to be wrong about the music, so an evidence
source and a view are not such layers; L1 is a layer under §4.1's definition (a question of its own, *where may a
harmony begin*, with its own published facts that every deciding layer reads), and it decides nothing, as §4.3 says.
Δ7 is amended to point at §4.1. `FRAMEWORK.md` §8.3's phrase *"The layers that carry facts — L0 and L1"* is corrected
in the same act, since L0 is not a layer.
- *Towards the ultimate objective:* a future layer is judged by one stated test, and a proposed layer that cannot
  be wrong about the music has a stated ground to be declined, in line with line 267's reason for one home.
- *Towards the principles:* #6 (one rule, in the body); #7 (a clear test of what a layer is); #10 (a specification
  that states a rule its own decomposition breaks is not a correct standard to compare code against).
- *Meta level:* acts on the architecture's own text.
- *Algorithm:* none changed. *Documentation:* §4.1, Δ7 and §8.3.

**B — The test is applied literally: L1 becomes NOT A LAYER, like L0.** L1 keeps its name and its contract, and the
spine's deciding layers are L2 and L3.
- *Towards the ultimate objective:* the same as A for future layers.
- *Towards the principles:* the test holds without a qualification. But L1 has a question, and the *NOT A LAYER*
  section names things that answer none; and every specification and ruling that calls L1 a layer would read against
  the charter until amended.
- *Meta level:* acts on the architecture, with a wider rewording than A.
- *Algorithm:* none changed. *Documentation:* the charter's L1 heading, *NOT A LAYER*, §4.1, Δ7, §8.3, and every place
  in the other four files that calls L1 a layer (not counted by this sitting).

**C — Nothing is written now.** Δ7 stays in the appendix; the admission rule is settled when a new layer is next
proposed.
- *Towards the ultimate objective:* no effect now.
- *Towards the principles:* leaves the contradiction in a ratified file, which the coherence review exists to find;
  and leaves two admission rules on record that disagree (Δ7 and D-034) with neither in the framework's body.
- *Meta level:* no act. *Algorithm:* none changed.

### 5.4 Recommendation: A

Towards the objective, A and B both give future layers one stated test; C gives none. Towards the principles, A removes
the contradiction with the smallest change and keeps L1 as ratified, its standing resting on §4.1's own definition; B
removes it by reclassifying a layer that has a question of its own, which the *NOT A LAYER* section does not fit. On
the meta level, A rewrites three passages of one file; B rewrites more across five.

## 6. How items 5 to 8 bear on each other

Item 8's test, if ruled A, is the one a future texture object (item 5) or a parallel method's new question (item 7)
would be judged by for a layer; an axis object is not a layer (shape statement 1) and is admitted by its own route, as
item 5's alternative A names it for texture. Item 6 places the checker outside the analysis, so no layer or object test reaches it.

## 7. What a ruling here would change, and where

**Documentation only, for items 6 and 7, for item 5 under A, and for item 8 under A, B or C.** By an edit list at the
joint ratification, as for group A:
- Item 5 (A): shape statement 8's *Status*, C-27 and VC-2 (c) of the axis file; one entry in the measurement-design
  phase's inputs (VL-C and row 13 as candidate methods for a texture object). Under B, the charter's list of objects
  also changes: the architecture as specified gains an object, with no computation.
- Item 6: C-20 of the axis file, and one sentence where the opening surface's item 6 is carried.
- Item 7: §8.7 of `FRAMEWORK.md`, beside the sentence that leaves it open.
- Item 8 (A): §4.1, Δ7 and §8.3 of `FRAMEWORK.md`.
**No computation of the analysis changes under any alternative on this surface.**

## 8. Found while reading, and not an item of this group

1. **`FRAMEWORK.md` §3.2, *What the analysis publishes*** (lines 224 to 228) lists the spine's facts only and names
   none of the axis's [checked]. The axis is part of the analysis by §5. This looks like a staleness of the charter,
   for the joint ratification's interface check to meet; nothing is proposed here [reading].
2. **`FRAMEWORK.md` §8.3** calls L0 a layer (*"The layers that carry facts — L0 and L1"*, lines 814 to 815) while L0's
   heading says *NOT A LAYER* [checked]. Taken into item 8's alternative A; under B or C it stays a staleness fix.

## 9. The questions, one per later turn

1. Item 5: A or B (§2.3).
2. Item 6: ratify the derivation of §3.2 (the advisory consumer lives outside the analysis, reading what it publishes),
   or overrule it.
3. Item 7: ratify the derivation of §4.2 (a parallel method may span several layers, on its three conditions), or
   overrule it.
4. Item 8: A, B or C (§5.3).

## 10. What this surface does not do

It decides nothing; it edits no specification, writes no edit list or dispatch, adopts or rejects no method, measures
nothing, and allocates no decisions-register identity.

## 11. The check of this surface, run after writing as a pass of its own

Run after writing, as a pass of its own, for coherence, completeness, correctness and words wider than their ground.
Every quoted passage was matched by a container script against its cited file (the forty-three passages in §§1 to 10, all
found after the corrections below; the draft wordings quoted in this section are this surface's own). Every line range was re-opened at its file. Found and corrected before landing:
- A quotation from C-27 ended with a full stop the file does not have there; ended at the file's words.
- The opening surface's *"every fact read has one publisher"* was quoted without naming that surface; its §5 A named.
- VL-C's unvalidated status was cited to the outgoing design's banner and §10; only §10 was read. Now cited to §10, in
  its own words.
- Four wordings wider than their ground: *"no measurement on this project's material shows"* (now: none this sitting
  found, the search bounded); *"nothing is shut out"* (now: neither candidate); *"every future layer … cannot be
  measured"* (now: a stated ground to decline a layer that cannot be wrong); *"the product feature … is not affected"*
  (now: this does not decide whether or when the checker is built).
- §5.1 item 3 said a search of the body finds the test *"nowhere else"*; the search found, at line 267, the reason for
  one home, *"found wrong"*. Rewritten to say so.
- §4.2's claim that a joint decision is not an override was unlabelled; labelled a reading, with §8.4's measured ground
  quoted at its lines.
- D-034's range corrected to end at line 206; §6's pointer to item 5's route scoped to texture.
None of these is a degradation tell as the ruling of 2026-08-15 lists them: each is a wording slip, an overstatement or
a missing citation caught by the check, not a summary cited in place of a source, a count never derived, or a claim
revised across messages.
