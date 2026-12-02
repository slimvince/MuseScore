# Decision surface — who computes the per-voice boundary strength: the voice-leading axis or L3 (open question 2 of the axis specification)

> **STATUS: RULED 2026-12-02 — "D"** (Ruling 1 of
> `records/cowork/rulings/cowork_rulings_2026_12_02_melodic_phrase_surface_sitting.md`). (was: "DELIVERED FOR READING;
> NOT RULED.") Written by Cowork on 2026-12-02, the sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_four_hundred_six.md`. One decision. Its choice question comes
> in a later turn. The object is the accepted melodic phrase, the first of the voice-leading axis's four objects, derived
> in `cowork_derived_specification_voice_leading_axis_2026_12_02.md` §5 and compared with the outgoing documents in its §6.

---

## 1. What is being decided, in plain words

The analysis has two places that want the same number.

- **The voice-leading axis** is the second analysis dimension, which runs beside the harmonic layers. One of its objects
  is the **accepted melodic phrase**: where each single voice's own phrases begin and end. Phrases of different voices
  may overlap. The draft derivation (§5) measures, for each voice and at each note, how strongly the change into that
  note marks a phrase boundary. It uses three quantities L1 already publishes for every voice: the melodic interval from
  the voice's previous note, the time since its previous attack, and the silence before the note. It turns each into a
  **local-change profile** (how much it differs from its neighbours, the method of the paper this project calls row 1,
  LBDM), and combines the three with weights into one **boundary strength**. Nothing of this is ratified.
- **L3**, the harmonic layer that decides where the texture's phrases end (one phrase partition for all voices
  together), already uses **the same kind of per-voice profile as evidence**. It inherited it from the former
  phrase-boundary primitive, which computes a local-change profile for each voice and sums them note by note into a
  texture strength. That is ratified.

So the same per-voice local-change profile would be computed twice, once by each side. The question is **which side
computes it and publishes it, and which side reads it**.

## 2. The record, quoted at its objects

1. L3 decides the texture's phrase and keeps the primitive as evidence: *"The re-homed primitive's strength profile and
   the notated markers stay, as evidence entering as fitted terms (L3-S9 (i)), not as rules."* (beside L3-S8, Ruling 1
   of the 2026-11-02 phrase-ends record). L3-S9 (i) lists among L3's evidence *"the per-voice relations (the silence
   before an onset, the time since that voice's preceding attack, the spelled melodic interval) with the chordal
   count"*.
2. L3 reads nothing of the axis: *"The accepted melodic phrase, which overlaps across voices, is the axis's, and L3 reads
   no fact of the axis in this specification."* (L3-S42 (i)).
3. The primitive's per-voice half: *"each voice gets its own gap, inter-onset, and pitch-interval profiles"*; *"the
   texture strength at an onset is the sum of the per-voice strengths at that onset"*; *"The primitive exposes both: the
   per-voice boundary strengths … and the texture boundary strength"* (`cowork_phrase_boundary_design.md` §4.3).
4. Register entry **D-479**, status LIVE: *"The boundary cues run per eligible voice and aggregate to the texture, and
   BOTH the per-voice and the texture boundaries are published"*. A ruling at the L0/L1 ratification (Ruling 48)
   relocated D-476 to D-485 to the consumer that decides the phrase, which is L3 (as §5 records it from IC; not re-read
   here). **The L3 specification names D-478 and
   D-481 but not D-479, and none of its statements publishes a per-voice strength** (checked by search of the L3 file;
   its only mention of the profile is the sentence quoted in item 1).
5. L1 publishes the raw quantities and leaves the transform to whoever uses them: *"The local-change transform, the
   normalisation and everything after them are the consumer's"* (IC, beside S-39, Ruling 49; quoted in §5 MP-1).
6. The charter lets published facts cross between the harmonic layers and the axis in either direction (L3-S42's
   defence), and forbids either side re-deriving a fact the other publishes (as §5 records it from the charter). Neither L2's nor L3's *Consumes* line names the axis; that
   tension is left to the whole-architecture coherence review (open question 4 of the axis file; beside L2-S24).
7. The outgoing axis design (2026-07-03, before the present layering) answered the question one way: *"VL-E consumes
   the existing primitive rather than re-detecting the cues"* (§6 C-5 of the axis file).

## 3. The currently decided method (so you can see what changes)

- **L3 (ratified):** L3 decides the texture's phrase ends as a weighed choice. Its evidence includes L1's per-voice
  quantities and the primitive's strength profile (computed per voice and summed per note), each entering as a term
  whose weight is fitted. L3 publishes its phrase partition with rivals; it does not publish the per-voice profiles,
  although D-479 says they are published.
- **The axis:** nothing ratified. §5 proposes that the axis computes the per-voice profiles itself and publishes the
  combined strength, the candidate boundaries and their rivals.

## 4. Is there a real choice left?

The principles narrow it but do not settle it. Principle #6 (one path per concern) and its corollary (a derived fact is
published once and read, never re-derived) rule against both sides computing the same profile. That leaves three
placements, and between the two strongest the principles pull in different directions from a standing user ruling.
So a choice remains, and it is yours.

## 5. The alternatives

Each is weighed towards the ultimate objective (the most precise inference, #4), towards the guiding principles, and by
its meta level. All four act on the **specification of the analysis**, not on this project's governance apparatus.

### A — The axis publishes its combined strength; L3 reads that

- **What happens:** the axis computes the profiles and its weighted strength and publishes the strength; L3 reads that
  one number in place of its own profile terms.
- **Towards the objective:** worse. The axis's weights are fitted to the melodic phrase of one voice; L3's target is the
  texture's phrase end. L3 could no longer fit the three quantities separately for its own target.
- **Towards the principles:** satisfies #6. Changes L3-S42 (i).
- **Meta level:** amends the charter (L3's *Consumes* line), a ratified specification (L3) and D-479's home.
- **Algorithm or documentation:** **changes the algorithm** — what L3 fits changes. Documentation also changes (the
  charter, L3-S42, D-479).

### B — L3 publishes the per-voice profiles (D-479's per-voice half); the axis reads them

- **What happens:** L3 publishes the three weight-free per-voice local-change profiles it already computes as evidence.
  The axis reads them and applies its own weights and its own boundary decision (§5's MP-2 and MP-3, minus the
  computation).
- **Towards the objective:** equal to D. Both sides fit their own weights on the same quantities.
- **Towards the principles:** satisfies #6 and the corollary. Keeps Ruling 48's placement and L3-S42 (i) as they stand,
  and leaves the coherence review's question untouched (the axis reading L3 is already allowed). **Weaker on #7**
  (a layer is enhanced only with methods that belong to it): a per-voice melodic-line transform is computed and published
  by the harmonic layer that decides the texture phrase, while the charter gives the per-voice phrase to the axis. The
  axis's phrase would also wait on L3's run.
- **Meta level:** the smaller act: one added publication in a ratified specification, and D-479 named at its home
  (which closes the finding in item 4 above).
- **Algorithm or documentation:** **the decided method's arithmetic is unchanged** (L3 computes what it already
  computes). L3's published output gains an item, which is a change to the specification's published surface, not to
  how anything is decided. The axis's method is unratified, so no ratified algorithm changes.

### C — Keep them apart: each computes its own from L1's raw quantities

- **What happens:** both keep computing; neither publishes the profile for the other.
- **Towards the objective:** equal.
- **Towards the principles:** **fails #6** and the corollary: one derived fact, two derivations. It follows Ruling 49's
  words (*"the consumer's"*) literally, and whether Ruling 49 weighed two consumers needing the same transform is not established here.
- **Meta level:** the smallest act: nothing ratified changes. D-479's per-voice half stays without a statement at L3.
- **Algorithm or documentation:** **no ratified algorithm changes.** Documentation only (D-479's status to be stated).

### D — The axis publishes the per-voice profiles; L3 reads them

- **What happens:** the axis computes the three weight-free per-voice profiles and publishes them, beside its own
  weighted strength and boundaries. L3 reads the profiles as its fitted terms and keeps its own weights and its own sum
  over voices into the texture strength.
- **Towards the objective:** equal to B.
- **Towards the principles:** satisfies #6 and the corollary, and **is the strongest on #7**: the transform of one
  melodic line sits with the object the charter gives the per-voice phrase to, and L3 keeps only what is its own (the
  texture sum and the decision). It reverses Ruling 48's placement for D-479's per-voice half. It requires L3 to read an
  axis fact, which L3-S42 (i) forbids today and which the charter's *Consumes* line for L3 does not provide; that is
  the coherence review's open question, taken now for one fact. The dependency stays acyclic as long as the profiles
  come from L1's facts alone; if the axis later reads L3's phrase ends as a candidate term (§5 MP-6, added at §6 C-9),
  that term enters the axis's weighted strength and not the published profiles.
- **Meta level:** the larger act: amends the charter, L3-S42 (i), D-479's home, and revisits a user ruling (48).
- **Algorithm or documentation:** **the decided method's arithmetic is unchanged** (the same profiles, the same fitted
  terms in L3), **but L3's algorithm as specified changes in where its input comes from**: it reads an axis fact instead
  of computing the profile. Documentation changes with it (the charter, L3-S42, D-479).

One condition common to B and D, settled by the record rather than a choice: the primitive computes per *eligible* voice,
the axis per notated voice. The publishing side publishes for every notated voice; L3 applies its own eligibility when it
sums.

## 6. Recommendation: D

- **Towards the objective:** D ties with B and is better than A; C ties but at the cost below. Nothing measured
  separates B and D, because they compute the same quantities.
- **Towards the principles:** D and B both satisfy #6; C does not. Between D and B, **#7 decides for D**: the per-voice
  melodic transform belongs with the per-voice melodic phrase, which the charter puts on the axis. The guiding principles
  override convenience, so the smaller size of B's act is not a reason to prefer it.
- **By meta level:** D is the larger act and pre-empts the coherence review on one fact, and it revisits Ruling 48. My
  reading is that Ruling 48 placed the primitive with L3 while the axis's melodic phrase was only a design-gated claim with no derived
  specification, so the axis now existing is
  the new fact that makes revisiting it worth its cost. That is a reading; you made Ruling 48 and you can say it still
  holds, in which case B is the right answer.

If you choose D, the work is: L3-S42 (i) amended, L3's *Consumes* line in the charter amended by an applier run (with
the coherence review told this one fact is settled), D-479's per-voice half given a statement in the axis file, and a
note at L3 that D-479's texture half is L3's. If you choose B: one statement added to the L3 file publishing the
profiles and naming D-479, and §5's MP-1 and MP-2 changed to read them.

## 7. Settled by the record, no question for you

The comparison (§6 of the axis file) found no claim of §5 contested by the sections read, and added four things to §5 as
draft text, none touching a ratified specification or the decided algorithm: where a rest between phrases belongs, and
elision as a declared gap (MP-3); the Essen phrase-annotated folk collection recorded as held but off-repertoire (MP-4, a
staleness fix); the outgoing design's top-note reading of a chordal voice as a rival admitted by measurement (MP-5); and
L3's phrase ends as a candidate term admitted by measurement (MP-6).

---

*Provenance: Cowork, 2026-12-02 (Stockholm). Read for it: the axis file §3, §4, §5 and §6; L3-S8 with the ruling beside
it, L3-S9 (i) and its defence, L3-S42; `DECISIONS.md` row D-479; `cowork_phrase_boundary_design.md` §4.3. The
quotation of IC Ruling 49 is §5's, read at IC by the previous sitting.*
