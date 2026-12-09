# The measurement-design specification: how the harmonic analysis is compared with human analyses

> **STATUS: Chapter 1 (the ground truth) is RATIFIED by the user, 2026-12-09, 15:37, with the rulings of 15:31, 15:33
> and 15:36 (`records/cowork/rulings/cowork_rulings_log.md`; surface
> `ratification_surfaces/cowork_measurement_design_chapter1_ratification_surface_2026_12_09.md`); chapters 2 to 6 are
> not written.** *Former wording, kept:* "DRAFT for sign-off. Chapter 1 (the ground truth) is DERIVED, CHECKED by a
> fresh reader (§C1.6) and NOT RATIFIED; chapters 2 to 6 are not written."
> Cowork, 2026-12-09 (Stockholm), model `claude-opus-5-5`, the deriving sitting started on
> `records/cowork/progress.md` ("Next", item 1) at `refs/heads/master` = `604c172476…`.
>
> **Documentation and algorithm, kept apart.** This file specifies the measurement layer: how the output of the
> harmonic analysis is graded against human analyses, which human analyses count as the standard, and how good that
> standard is. **It changes no algorithm of the analysis.** The analysis method as currently decided is the one the
> standing file `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §3 states: the five specification files at
> the blobs of the second coherence-review edit list, commit `f1787735cb…`. **It changes no running measurement tool,
> gate or committed reference** (the phase definition's constraint, §3.5 of
> `ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md`). How the analysis is graded today stays in
> `docs/rules/gate_and_preset_policy.md` until this file is ratified and the audit compares the two.
>
> **How chapter 1 was derived (the blind-derivation rule, §3.8 of the phase definition, as the rulings log's entry of
> 2026-12-09, 09:33 applies it).** Read before the statements were written: the ten ruled grading conventions
> (`docs/rules/gate_and_preset_policy.md` lines 175 to 313); the independent sources (Academia's four answers in
> `C:\s\ms-antigravity\academia_chat_2026_12_09\`, routed in Batch 29 of `reading_pass/research_sorting.md`, and the
> saved sources in that folder's archive; `EMPIRICAL_FINDINGS_LEDGER.md`); and the reads of §1 of
> `ratification_surfaces/cowork_measurement_design_standing_reads_surface_2026_12_09.md` that bear on this chapter:
> `docs/score_inventory.md` at the annotated corpora (its lines 102 to 240 and 316 to 400), `CLAUDE.md`,
> `cowork_design_doc_template.md`, `docs/rules/conventions.md`, and L2-S6 of the L2 specification (the analysis's
> tonality vocabulary, which is what a key is graded on). **Declared:** the score inventory's lines 152 to 240 describe
> today's gate corpus and its denominators, so a portion of today's measurement design was in sight before the
> statements were written. Nothing from those lines is used as a reason below; where a statement meets the same subject,
> the comparison section (§C1.4) says so (its preface lists where). Tool and function names and measured values that
> stand inside the conventions passage are set aside as audit questions (§C1.5), as the rule requires.
>
> **The file's name and form, proposed with chapter 1 (`records/cowork/progress.md`, *The step in hand*).** One file, as
> the granularity ruling of 2026-12-09, 09:53 sets, named like the other derived specifications; a §0 terms table; the
> six chapters in order; statements numbered M-S1, M-S2 and onward across all chapters, after the L2 and L3 files' L2-S
> and L3-S numbering; each statement with *Defense*, *Source class*, *Status* and, where it carries load, *Premise* and
> *Falsifier*, as in those files; open questions numbered OQ-M1 onward. A *Status* states where the derivation stands;
> a chapter's statuses take effect with that chapter's ratification (chapter 1's on 2026-12-09, 15:37). A specification
> is bound by the fourteen sections of `cowork_design_doc_template.md`. **Ruled 2026-12-09, 15:36 ("A"):** this file
> keeps the form above, after the L2 and L3 files; whether and how the derived specifications meet the fourteen
> sections stays an open point for all of them together, neither met nor waived. *Former wording, kept:* "every status
> in this draft is proposed, and takes effect only with the chapter's ratification. A specification is bound by the
> fourteen sections of `cowork_design_doc_template.md`; how the chapters sit in them is not settled here and goes with
> chapter 1's ratification."
>
> **Labels on the claims that carry a statement:** [checked] read at the saved source by this sitting; [relayed] taken
> from a record this sitting did not re-read at its own home; [reading] this sitting's inference, the user's to correct.
> A claim of Academia's is cited by its identifier (for example MD1-Q1-C15); Batch 29 established [relayed: Batch 29 of
> `reading_pass/research_sorting.md`, not redone here] that every quoted sentence in Academia's four answers stands word
> for word in its saved source, so a [checked] label here marks a check that went further than the quotation: to the
> cited section, to a sentence the claim did not quote, or to a negative claim.

---

## 0. Terms

Every term below is standard music theory in its standard sense, defined here, or cited to the document that defines
it. Music-theory words carry only their musical meaning (`docs/rules/conventions.md`, the reserved-word convention).

| Term | Meaning in this file |
|---|---|
| **annotation** | A written harmonic analysis of a piece, made by a person, published with a named source: a sequence of labels, each naming a chord as a Roman numeral in a key, with the moment in the piece where the label starts. |
| **label** | One entry of an annotation: a chord written as a Roman numeral, with whatever key, inversion and alteration the annotation's standard lets it carry. |
| **span** | The stretch of the piece over which one label holds, by the rule of the annotation's own standard (statement M-S3). |
| **ground truth** | The annotation a measurement grades the analysis against (statement M-S1). |
| **the analysis** | This project's harmonic analysis, as its five specification files define it. |
| **the DCML standard** | The harmonic annotation standard of the Digital and Cognitive Musicology Lab (EPFL), documentation version 2.3.0, documentation commit `7b85a06b951c7b2365300c6afbe44a4e55bc3462` as saved in Academia's archive. |
| **DCML corpora** | Corpora annotated under the DCML standard: among them the Annotated Beethoven Corpus (ABC), the Annotated Mozart Sonatas, and the Distant Listening Corpus (DLC). |
| **RomanText** | The plain-text format for Roman-numeral analyses described by Tymoczko, Gotham, Cuthbert and Ariza (ISMIR 2019). |
| ***When in Rome*** | The meta-corpus of Roman-numeral analyses in RomanText described by Gotham, Micchi, Nápoles López and Sailor (TISMIR 2023), held at the commit Academia saved, `1c61fe41b8c2910296d7d2bcbf6476c7c1f2fe35`. |
| **native annotation** | An annotation written by its analyst in the format in which it is held. |
| **converted annotation** | An annotation translated from another format into the one in which it is held, by a program or by hand. |
| **global key** (also *home key*) | The one key a DCML annotation names for the whole piece, written once at its start as a note name (statement M-S5). |
| **local key** | The key in force at a moment of the piece: in the DCML standard a Roman numeral relative to the global key; in RomanText the most recent absolute key written. |
| **tonicization** | A brief emphasis on a degree other than the tonic, written with an applied chord (slash notation, as V/V) and no change of key. |
| **same-tonic family** | For a mode, the major or minor key on the same tonic into which an annotation standard writes music in that mode (statement M-S4). |
| **parent collection** | The diatonic or harmonic-minor collection of which a mode is a rotation. |
| **composite minor** | One minor tonality whose sixth and seventh degrees vary (natural, harmonic and melodic forms together), as L2-S6 of the L2 specification defines it. |
| **regression pin** | A stored output of the analysis kept to detect a change of behavior; never a standard of correctness (statement M-S1). |
| **provenance class** | For one annotation: whether it is native or converted, from what source, by which program or person, and what human review its record names (statement M-S9). |
| **ceiling** | The agreement between two human annotators on the same axis of the same music, which bounds the agreement any analysis can be shown to reach against one of them (principle #21; open item OI-179; chapter 4). |
| **declared bound** | A condition of a result that cannot be established at an inspectable object, stated beside the result (principle #24, second paragraph). |
| **independent source** | A source made outside this project: published papers, standards documentation and corpus files, here as saved in Academia's archive. Never this project's own records or the analysis's output. |
| **#1 to #24** | The project's guiding principles, numbered as in `CLAUDE.md`, stated in full in `docs/rules/guiding_principles.md`. |
| **fact-gate** | The admission mechanism in front of `EMPIRICAL_FINDINGS_LEDGER.md` (defined in its header, line 61); a finding not admitted through it is not a ledger fact. |
| **the church-mode increment** | The extension named beside L2-S6 of the L2 specification that would admit the church modes to the analysis's tonality vocabulary; not decided. |
| **audit question** | A matter set aside for the audit phase, not used as design input here (§3.8 of the phase definition). |

---

## Chapter 1. The ground truth

### C1.1 What this chapter settles, and what it leaves to later chapters

This chapter states what counts as the standard a measurement grades against; how an annotation's labels are read
before anything is compared with them; how the keys and modes an annotation can write are related to the keys and
modes the analysis can produce; which annotations may serve as ground truth; and that the accuracy of the ground truth
is itself a quantity to measure. It does not define the unit of measurement or how agreement is counted (chapter 2),
how the chord root, Roman numeral and local key are graded (chapter 3), or the ceiling measurement itself (chapter 4).
Where a statement here hands a question on, it says to which chapter.

### C1.2 The statements

**M-S1. The ground truth is the published human annotation, and nothing else.** An analysis produced by an algorithm is
never ground truth: not the analysis's own output, not music21's analysis, and not an automatic analysis a corpus ships
beside its human annotations. The analysis's own outputs, the chord catalog and the golden files are regression pins,
never a standard of correctness. A count taken only over the cases where an algorithmic analysis also disagrees with
ours is never called agreement with the ground truth; it is reported as a lower bound on disagreement with the human
annotation.
- *Defense.* Convention 1 of `docs/rules/gate_and_preset_policy.md` (the user, 2026-06-10), with its three clauses: a
  measurement filtered through an algorithmic analysis is not "ground-truth agreement"; the human-annotation-only form
  governs; no self-annotation enters a measurement [checked: lines 180 to 192]. Principle #21: the ground truth is
  itself a standard whose accuracy is measured [reading: that this presupposes a human analysis and not a second machine
  is this file's reading of #21 beside convention 1, not #21's own words]. Ledger entries C1 and C34: the published
  human annotation is a functional reading, and it can name a root that does not sound, or a reading that the sounding
  pitches at that moment do not support; so a reading computed from the sounding pitches cannot be taken as the
  annotation's reading. *When in Rome* lets automatic analyses (it names AugmentedNet) be added to a piece's folder in
  the same format as the human ones, *"in the same way as a human analysis"* [checked: `wir-2023.html`, the description
  of `analysis_<automatic_source>.txt`]. So the exclusion has to be made by the source of each file, not by its format.
- *Source class.* Ruled (convention 1); the *When in Rome* clause derived.
- *Status.* Settled as ruled.
- *Premise.* Every file used as ground truth has a recorded human source. **False-negative path:** an automatic analysis
  held under a name that does not show its source. The provenance record of M-S9 is what closes the path. A human
  analysis converted by a program (*When in Rome*'s Bach chorale 001 file from the Bach Chorales Melody-Harmony corpus
  names an *"Automated translation"* in its proofreader field, MD1-Q2-C21) is still a human annotation; its conversion
  is M-S9 (d)'s and (e)'s matter.
- *Falsifier.* A measurement is falsified as a ground-truth measurement if any file it grades against is not a human
  annotation by its provenance record.

**M-S2. The annotation is a reading of the music, made under its own standard's rules; a difference between it and the
analysis can be a difference between two readings, not only an error of the analysis.** The annotator chooses a harmonic
pace for each piece and keeps it; ornaments (neighbor tones, passing tones, embellishments) are not labeled, while
suspensions, retardations and added tones are (the DCML standard); a label can name a chord whose root does not sound.
- *Defense.* MD1-Q1-C23 and MD1-Q1-C24 (the DCML reference's general principles; quotations established by Batch 29).
  Ledger C1 and C34 (the annotation can name a root that does not sound, and is functional where the evidence at the
  moment is acoustic) and C7 (a residual disagreement between reading a sonority vertically and reading it by its
  role is a legitimate divergence between two readings). What a label claims is therefore fixed by the standard it was
  written under, which is why M-S3 reads every label under its own standard before anything is compared.
- *Source class.* Derived from the ledger and the standards' documentation.
- *Status.* Settled. **Handed on:** that the annotator's pace differs from piece to piece bears on the unit of
  measurement (chapter 2).

**M-S3. Every annotation is read under the documented rules of its own standard, at the version its corpus declares,
before it is compared with anything.** In particular:
- (a) *Span.* A DCML label holds from the moment it is attached to the next label (a half-open span). A RomanText chord
  holds through the beats the line omits, until the next chord or an explicit "no chord". Neither standard ends a span
  at a barline. No rule closing the last span of a piece was found in either standard (for the DCML standard, Academia's
  inference MD1-Q1-C49, not re-checked; for RomanText, *When in Rome*'s padding, MD1-Q1-C34); the last span is closed at
  the end of the score the annotation is paired with (M-S9 (c)).
- (b) *No harmony.* The DCML symbol `@none` and the RomanText token `NC` state that no harmony is present. Each is a
  value of the ground truth, not a missing annotation.
- (c) *Inversion.* An omitted inversion means root position in both standards, not an unknown inversion.
- (d) *Alternative readings.* A DCML alternative label (a dash between two readings, or the `altchord` column of the
  ABC tables) and a RomanText optional key belong to the ground truth and are kept (#12). How agreement is credited
  against an annotation that carries an alternative is chapter 2's (OQ-M1).
- (e) *Version.* A DCML annotation is read under the standard version its corpus declares for that piece. Where the
  declaration is missing, or is known not to certify the syntax actually used, the reading rule is pinned for that
  corpus before any measurement and stated with it. A RomanText annotation's reading of the sixth and seventh degrees
  in minor, and of the `||` mark, is pinned the same way.
- *Defense.* (a) MD1-Q1-C10 (the DCML specification's half-open spans), MD1-Q1-C31 and C32 (RomanText's omitted beats
  and `NC`), MD1-Q1-C33 (a *When in Rome* Bach chorale label carried across the barline), MD1-Q1-C34 (*When in Rome*
  says RomanText analyses often stop at the final chord's arrival and pads them to the score's length); for the DCML
  standard, that no rule closes the last span is MD1-Q1-C49, an inference of Academia's, which this sitting did not
  re-check. Closing the span at the end of the paired score is what *When in Rome* itself does for RomanText, and it
  adds no harmonic claim the annotator did not make. (b) MD1-Q1-C27, MD1-Q1-C32. (c) MD1-Q1-C29 (DCML) and MD1-Q1-C44
  (RomanText). (d) The ABC paper: the `altchord` column *"contains alternative analyses (if provided by the annotator)"*
  [checked: `abc-2018.html`]; MD1-Q1-C28 and C45; #12 forbids dropping them. (e) The three DCML corpora follow different
  versions of the standard (the Mozart corpus integrated version 2.3.0 in its v2.0, MD1-Q1-C5), and the DLC differs
  within itself: 909 of its 1,283 annotated pieces declare version 2.3.0, others 2.1.0, 2.1.1, 2.2.0 or 1.0.0, and 101
  declare none (MD1-Q1-C8) [relayed: recomputed in Batch 29]; the ABC declares 1.0.0 for all 70 pieces while its README
  calls its labels a hybrid with later syntax (MD1-Q1-C1, C2) [relayed: C2 recomputed in Batch 29]. RomanText's paper of
  2019 and the *When in Rome* syntax guide differ on the default reading of the sixth and seventh degrees in minor and
  on the meaning of `||` (MD1-Q1-C47, C50). The reading of an annotation belongs to the measurement, so it is pinned and
  stated like any other component of it (#16, #19).
- *Source class.* Derived.
- *Status.* Settled, except OQ-M1, handed to chapter 2.
- *Falsifier.* A measurement is falsified if any label is read under a rule other than its standard's, or under an
  unstated version.

**M-S4. An annotation's key names a tonic and one of two modes, major or minor; music in another mode is written in the
annotation as a major or minor key, and only the DCML standard says which, for Dorian, Phrygian, Lydian and Mixolydian
only.**
- (a) Both standards write the mode of a key by letter case only: upper case for major, lower case for minor. Neither
  standard's documentation, as saved in Academia's archive, gives a token for any other mode.
- (b) The DCML standard writes Dorian and Phrygian music as minor keys and Lydian and Mixolydian music as major keys.
  For Lydian and Mixolydian its tutorial shows the tonic kept: a C Lydian or C Mixolydian piece opens `C.I`, in C major.
  For Dorian and Phrygian the reference does not name the tonic of the minor key; the next sentence measures the
  degrees "from the tonic" of the key, and this file reads the rule as keeping the tonic [reading].
- (c) Neither the RomanText paper nor the *When in Rome* syntax guide, searched for the names of the modes, states a
  rule for writing modal music [checked]. Neither standard's saved documentation states one for Locrian, for the modes
  of the harmonic or melodic minor collections, or for any mode beyond the four in (b).
- *Defense.* (a) MD1-Q1-C13 (the ABC paper's description of the DCML standard: upper-case key symbols major, lower-case
  minor) and MD1-Q1-C35 (RomanText: `C:` is C major, `c:` is C minor); that RomanText has no further mode token
  [checked: `romantext-2019.pdf` §2.2
  *Keys*, and the *When in Rome* syntax guide's *New key* entry, neither of which names a mode other than major and
  minor]. (b) The DCML Annotation Reference, section *Roman numerals*, in a remark: *"Dorian and phrygian modes are
  annotated as minor keys; lydian and mixolydian as major."* [checked: `dcml-reference.html`, documentation commit
  `7b85a06b…`]. The tutorial: *"C.I for the first tonic chord in a C major (lydian, mixolydian) piece"* (MD1-Q1-C15)
  [checked at the tutorial page]. (c) A search of the saved DCML pages, the RomanText paper and the *When in Rome*
  syntax guide for the names of the modes found no other mode rule [checked]; Academia's search for a published rule for
  the Phrygian dominant found none (MD1-Q4-C28).
- *An omission in an independent source, recorded.* Academia's answer to question 1 reports the DCML standard's
  placement of Lydian and Mixolydian (MD1-Q1-C15) and does not cite the reference's remark above on Dorian and Phrygian;
  MD1-Q1-C16 says only that the inspected documentation gives no exhaustive mode mapping, naming the Phrygian dominant,
  which is right [checked: the question 1 claim table, searched for the four mode names]. Batch 29's point (a), which
  reported only Lydian and Mixolydian, inherited the omission and was corrected on 2026-12-09.
- *Source class.* Fact (the standards' documentation), with the tonic of Dorian and Phrygian a reading.
- *Status.* Settled for (a) and (c), and for (b) with the reading marked.

**M-S5. Of the two standards, only the DCML standard writes a global key. For a RomanText annotation the global-key
column has no ground truth, and a comparison of global keys counts such a piece as not covered.** An annotation in any
other format carries a global key only if its own standard's documentation says it writes one; that is established per
format before such a corpus is graded on global key.
- The DCML standard writes a global key once, as a note name, and every local key as a Roman numeral relative to it.
  RomanText writes a sequence of absolute keys. The first is the key in force at the start of the piece; the *When in
  Rome* syntax guide calls it the start of *"a new key area (including, necessarily, the start of the piece)"*, not a
  key of the whole piece. A global key derived from a RomanText key sequence by any rule of ours would be our reading,
  not part of the published annotation, which M-S1 makes the only ground truth. The comparison of global keys therefore
  runs only on DCML annotations; a RomanText-annotated piece enters that comparison's coverage denominator as not
  covered (convention 5).
- *Defense.* MD1-Q1-C12 and C14 (the DCML global key and local key); MD1-Q1-C36 (RomanText has no separate global key);
  the *When in Rome* syntax guide's *New key* entry [checked]. The rule "the first key is the global key" fails on
  exactly the pieces where the difference matters: the DCML tutorial's own example is a C major piece that opens with a
  slow introduction in A minor, written `C.vi.i`, global key C major and opening local key A minor [checked:
  `dcml-tutorial-key.html`, *The syntax*]. Convention 3 (`docs/rules/gate_and_preset_policy.md` line 203) requires key
  agreement reported against both the global key and the local key; this statement says where the global half has a
  ground truth at all.
- *Source class.* Derived.
- *Status.* Settled: ruled "A" by the user, 2026-12-09, 15:31 (the rulings log), over a first key taken as the global
  key and a global key derived by a rule of ours. *Former wording, kept:* "Settled as derived [reading: the user may
  overrule it, in which case the rule that replaces it must say how a global key is taken from a RomanText annotation
  and carry that rule as an ASSUMPTION under #18]."
- *Premise.* The DCML annotations' global keys are the annotators' own. **False-negative path:** a DCML-format file
  converted from RomanText, whose global key the converting program supplied. M-S9 (d) records conversions, and such a
  file is graded on global key only if its record shows the key was written by a person.
- *Falsifier.* A global-key agreement reported over any annotation whose global key was not written by its annotator.

**M-S6. Whether a passage changes key or only tonicizes is the annotator's judgment under qualitative criteria; neither
standard fixes a length.** The DCML standard writes a brief tonicization with applied chords, changes the local key
"only when the music genuinely stays in the new key", places a change "as early as consistently possible" and no later
than the first chord that fits the new key but not the old, and leaves a borderline passage to the annotator. RomanText
reserves full key changes for "longer modulations". Neither gives a number of bars or beats, as far as Academia read
their documentation.
- *Defense.* MD1-Q1-C17 to C22 (the DCML reference, examples and tutorial), MD1-Q1-C40 to C42 (RomanText paper and
  *When in Rome* syntax guide). So the local-key column of the ground truth holds, in part, a judgment the standards
  leave open, and a disagreement on it is in part annotator latitude. That latitude is a quantity of the ceiling
  (#21), measured in chapter 4; how a local key and a tonicization label are graded is chapter 3's (conventions 9 and
  10).
- *Source class.* Relayed from the standards' documentation as Academia reports it; the quotations established by Batch
  29, the absence of a length rule Academia's finding, not re-checked.
- *Status.* Settled.

**M-S7. How each mode the analysis can produce is graded against the annotation's two modes.**
- (a) *The decided method.* The analysis's tonality vocabulary is the spelled tonics in two modes, major and composite
  minor (L2-S6 of `cowork_derived_specification_l2_2026_10_10.md`) [checked]. A major key is graded against the
  annotation's major key, and a composite-minor key against its minor key. No mapping is needed.
- (b) *The church modes, when the increment named beside L2-S6 admits them.* Each is graded against its same-tonic
  family as the DCML standard writes it: Lydian and Mixolydian against the major key on the same tonic; Dorian and
  Phrygian against the minor key on the same tonic [reading: M-S4 (b), the tonic kept]. Aeolian is the natural minor
  collection, which the composite minor contains (standard music theory), so it is minor. Locrian is not admitted
  (L2-S6: *"out on musical grounds"*), so it needs no mapping.
- (c) *The five dominant-family exotic modes of convention 2.* The decided method does not produce them: L2-S6 admits
  two modes, and its named increment lists only the church modes [checked]. Convention 2 stands as the user ruled it
  for any analysis that does produce them: such a mode is graded against the minor key of its parent collection (the
  passage's example: C♯ Phrygian dominant grades as F♯ minor). The conventions passage names only that one of the five
  [checked], so this chapter cannot yet state the mapping of the other four (OQ-M3).
- (d) The two rules differ in kind and do not meet. (b) keeps the tonic; (c) moves it to the tonic of the parent
  collection. They cover different modes, and neither is extended to the other's.
- *Defense.* (a) L2-S6 and its ruling
  (`records/cowork/rulings/cowork_rulings_2026_10_04_l2_tonality_vocabulary_sitting.md`, Ruling 1) [relayed: quoted
  beside L2-S6, not re-read at the ruling record]. (b) M-S4 (b): in a DCML annotation a Dorian or Phrygian passage is
  written as a minor key and a Lydian or Mixolydian passage as a major key, so this is what the annotator's label means
  for such a passage, and grading by the same rule compares like with like. The published practice Academia found keeps
  the tonic too: Noland and Sandler (ISMIR 2006) treated Lydian and Mixolydian songs as major and Dorian and Aeolian
  songs as minor (MD1-Q4-C3), and their reported errors (Mixolydian songs taken for the major key on their fourth
  degree) show the tonic was kept, since under a parent-collection mapping those answers would have been counted correct
  [checked: `hmm-key-2006.pdf`, §4 and §5]; Beauguitte, Duggan and Kelleher (SMC 2017) group Ionian with Mixolydian and
  Aeolian with Dorian on one tonic from the outset (MD1-Q4-C9, C10). L2-S6's own text already names this rule as the
  grading convention the increment needs, *"the DCML standard's own same-tonic reduction (Dorian and Phrygian to minor,
  Lydian and Mixolydian to major), which is NOT D-210's parent-collection rule and needs its own ruling"* [checked];
  this statement is that ruling's derivation. (c) Convention 2 (the user, 2026-07-13) [checked: lines 193 to 202].
- *What is not established, and carried.* Academia found no published study that compares mappings (MD1-Q4-C8,
  MD1-Q4-C13), so that the same-tonic rule grades best is not shown; the rule is chosen because it is how the annotation
  was written, not because it was measured best. The DCML rule binds DCML annotations only: RomanText states none (M-S4
  (c)), so on a RomanText annotation of modal music the rule rests on an ASSUMPTION that the analyst wrote it the same
  way. That premise goes into the increment's premise ledger (#17a), with its quantitative prediction (#17b), when the
  increment is built. Convention 2's defense is a measurement of one implementation's output (the measured agreement the
  passage cites, set aside as A3); it has not passed the fact-gate into the ledger, and it is carried here only as the
  reason the user gave when he ruled.
- *Source class.* (a) and (c) ruled; (b) derived from the standard's documentation.
- *Status.* (a) settled. (b) settled as derived, with M-S4 (b)'s reading on Dorian and Phrygian, to take effect with the
  increment. (c) settled as ruled, with OQ-M3 open.
- *Falsifier.* (b) is falsified for a corpus if its annotators write a passage in a church mode under a key other than
  its same-tonic family, which can be read in the passage's annotation once the passage's mode is established
  independently of the analysis.

**M-S8. A disagreement that remains on a passage the analysis reads in a mode the annotation cannot write is read as a
limit of the ground truth, and it stays in every count.** Convention 8 governs how such a disagreement is read; it
moves no value. Each such disagreement is counted as a disagreement and reported, with its duration, as a class of its
own beside the measurement it belongs to.
- *Defense.* Convention 8 (the user, 2026-06-22) [checked: lines 258 to 271], and the block's own sentence that
  conventions 8 and 9 *"bind on how a disagreement this block's figures contain is READ; neither moves a value in
  them"* [checked: lines 255 to 256]. Counting the class apart keeps the information (#12) without letting it reduce a
  reported disagreement.
- *Where it applies.* Under the decided method the analysis writes no mode label other than major and minor (L2-S6),
  so the class is empty. It fills when the church-mode increment lands, after M-S7 (b)'s mapping has been applied, and
  for any analysis that produces the exotic modes of convention 2.
- *Source class.* Ruled (convention 8, how the disagreement is read); derived from #12 (that it is counted as a class of
  its own).
- *Status.* Settled, except OQ-M2: the convention calls such a reading *"defensible"* and states no test for it within
  the passage; the test it points to is a layer's own completion criterion, which is implementation material.

**M-S9. An annotation serves as ground truth only when its provenance is recorded and it meets five requirements.**
- (a) It is a published human annotation (M-S1), its analyst named in the annotation's own record or in its corpus's
  publication.
- (b) Its corpus is pinned by commit or release (#16), and the pinned version is the corpus's latest released
  correction when the measurement is specified, or the differences from that release are recorded with the
  measurement.
- (c) It is paired with the score it was made on, by content and never by catalogue number (ledger C15). An annotation
  made on a different musical text from the score being graded (the Bach Chorales Melody-Harmony corpus annotates
  homorhythmic reductions, not the full chorales) grades only against that text, or through an alignment rule that is
  stated and whose sensitivity is reported (chapter 4).
- (d) Its provenance class is recorded: native or converted; for a converted annotation, its source, the converting
  program or person, and whether a manual check of the conversion is reported; and the human review its record names.
- (e) Where the original of a converted annotation is held, the original is the ground truth and the conversion is not.
- *Defense.* (a) M-S1 and its premise, a recorded human source. (b) Corrections are released as new versions: ABC v2.0
  corrected *"vii chords in major keys that had often been wrongly labeled as #vii"* and other systematic errors
  (MD1-Q3-C5, C6); the Mozart corpus and the DLC release corrections the same way (MD1-Q3-C16, C19, C26); *When in Rome*
  has no tagged release and is pinned by commit (MD1-Q3-C43). A pinned old version can therefore hold errors its
  publisher has corrected, which is what *"non-stale"* in #9 guards against. (c) Ledger C15 (*"PAIR BY CONTENT, NEVER BY
  NUMBER"*); the Bach Chorales Melody-Harmony corpus *"consists of homorhythmic, harmonic-melodic reductions of 100 Bach
  chorales"* and its annotations were encoded *"in addition to the reduction"* [checked: `bcmh-README.md`]; *When in
  Rome* treats anacruses, repeats and the final bar as alignment problems separate from conversion (MD1-Q2-C29). (d)
  *When in Rome* mixes native analyses with conversions from DCML, kern sources and the BPS-FH dataset (MD1-Q2-C1, C6 to
  C11); conversion can lose information, for example when a destination format has fewer chord qualities (MD1-Q2-C25,
  C26); among the sources Academia looked at, a manual check is reported for the original conversion of the ABC corpus
  only (MD1-Q2-C28), and no conversion error rate is reported anywhere Academia looked (MD1-Q2-C33); the proofreader
  field names a person in one file and an automated translation in another (MD1-Q2-C24, MD1-Q3-C36), so it is read per
  file. (e) Because conversion can lose information (above), and *When in Rome* itself sends corrections of a converted
  DCML file to the DCML repository rather than to its own copy [checked: `wir-README.md`, *For correcting cases of clear
  errors*]: in the one case found, the original is the version its maintainers correct (#12, #19).
- *Source class.* Derived.
- *Status.* Settled.
- *Premise.* An annotation's record states its source truthfully. **False-negative path:** a file whose header credits
  a person for a conversion the person did not check (MD1-Q2-C35: module authorship and file credits do not establish
  who ran each conversion or check). Where the record cannot settle it, the provenance class says "not stated", and the
  annotation enters with that on its face.

**M-S10. The ground truth's accuracy is a measured quantity, per axis; until it is measured, every reported agreement
carries that as a declared bound.** The record holds that no published study reports per-axis agreement between
annotators for Roman-numeral or key annotation of Baroque and classical symbolic music (ledger pointer C17), and none of
the four corpus families Academia examined (the ABC, the Mozart sonatas, the DLC and *When in Rome*) publishes an
accuracy rate for its annotations or a rate of the errors corrected in them. The review a corpus reports is provenance,
not accuracy. Where a piece has more than one human annotation, each is kept as a ground truth of its own, subject to
M-S9, one of them is named in advance as the one a reported measurement grades against, and their disagreement with each
other is evidence for the ceiling (chapter 4).
- *Defense.* Principle #21; the ledger's pointer C17 (*"No published study reports per-axis inter-annotator agreement
  for Roman-numeral or key annotation of Baroque/classical symbolic music"*, homed at #21 and decisions-register entry
  D-474, tracked at OI-179). The review evidence, corpus by corpus: the ABC was split between two annotators who
  cross-checked each other (MD1-Q3-C1); the Mozart sonatas were reviewed in full by two further experts in exchange with
  the annotators (MD1-Q3-C11, C12); the DLC paper states consensus between at least two music theorists (MD1-Q3-C18),
  while 904 of its 1,283 annotated pieces name a reviewer (MD1-Q3-C21); only 1 of the ABC's 70 pieces names one
  (MD1-Q3-C3) [relayed: both recomputed in Batch 29]. None gives a count or rate of corrected errors over a corpus
  (MD1-Q3-C9, C17, C28, C44). The one rate published (1.2 % of the Corelli labels syntactically wrong at some point in
  their history) is about syntax over one corpus's history, not accuracy (MD1-Q3-C31, C33), and a changed label is not a
  corrected error (MD1-Q3-C13, C32). The Mozart paper itself says that a richer label vocabulary *"enhances the
  potential for inter-annotator disagreement"* [checked: `mozart-2021.html`]. More than one annotation exists for some
  pieces: *When in Rome* holds alternative analyses (`analysis_<analyst>.txt`) and, for some Bach chorales, both a
  native analysis and the Bach Chorales Melody-Harmony one (MD1-Q2-C17, C19); its README lists several sources for
  Beethoven's sonatas with possible overlap (MD1-Q2-C12); ledger C16 records that the published ground truth *"carries
  analyst variants"*. Naming the graded annotation in advance keeps a choice made after seeing the results from moving a
  reported value (#20's principle of declaring before measuring).
- *Source class.* Derived from #21 and the sources.
- *Status.* Settled. The measurement is chapter 4's.
- *Falsifier.* A reported agreement without the declared bound while the ceiling is unmeasured; or a residual called
  irreducible before the ceiling is measured (#21).

### C1.3 Open questions this chapter hands on

- **OQ-M1 (M-S3 (d); chapter 2).** How agreement is credited against an annotation that carries an alternative
  reading.
- **OQ-M2 (M-S8).** The test that makes a modal reading *"defensible"* under convention 8. Needed when the church-mode
  increment lands.
- **OQ-M3 (M-S7 (c)).** Which five modes convention 2 names as the dominant-family exotic modes, and the parent
  collection of each. The conventions passage names one. *Partly answered by the comparison (§C1.4 item 7): the five are
  named at lines 129 to 130 of the same file (item 7 gives their parent collections as a [reading]); what remains open
  is whether the convention's rule or its gloss governs the altered, Lydian dominant and Lydian augmented modes, where
  the two give different keys.* **Ruled 2026-12-09, 15:33 ("A"):** that part stays open and goes to the audit phase
  with A3; convention 2 stands as ruled, unamended.

### C1.4 Comparison with today's measurement design

*Written after the statements above, as the standing-reads ruling "A" orders. Read for it: the remainder of
`docs/rules/gate_and_preset_policy.md` (lines 1 to 174 and 314 to 529) and, of the draft
`docs/precision_metric_design.md`, its banner (lines 1 to 30) and the lines a search for the ground-truth terms
returned. No measuring tool's code was read; where a difference turns on what a tool does, it is an audit question.
Declared: while the line numbers of the conventions were being checked after the statements were written, a search hit
showed lines 130 and 330 of the file: line 130 ends the list of the five exotic modes begun at line 129, and line 330
names them only as "the five dominant-family exotic modes"; nothing in the statements rests on them. The statements that
meet the subject of the score inventory's lines 152 to 240 (the chorale gate corpus) are M-S1 (the music21-filtered
count), M-S5 (coverage) and M-S9 (c) (pairing); items 1, 4 and 9 below make those comparisons, from the governing
block.*
*Each item is a finding for the user, not a change: this chapter is not ratified, and nothing here changes a running
measurement tool, gate or committed reference.*

1. **The global-key column of today's governing measurement has no ground truth under M-S5.** Today's governing
   regression stop grades the analysis on the Bach chorales against *When in Rome* annotations (the ground truth is
   loaded from When in Rome, lines 137 to 141; *"326/352 coverage"*, lines 60 to 61) and reports key agreement *"vs
   HOME/global"* beside *"vs LOCAL"* (lines 60 to 61 and 320). *When in Rome* holds every analysis in RomanText
   (MD1-Q1-C30), and RomanText writes no global key (M-S5). So the global key that column grades against was not written
   by an annotator. What supplied it (a rule of the measuring tool, a metadata field or another source), and whether it
   is the first key of each file, was not read (audit question). Under M-S5 that column has no ground truth until a
   DCML-annotated corpus carries it.
2. **"DCML-only" names a ground truth that, on the chorales, is RomanText.** The governing stop is *"variant (b)
   DCML-only (music21 is NOT ground truth)"* (lines 15 to 17), and the draft metric design files the *When in Rome*
   chorale annotations under *"the DCML annotation"* (its §1.1 and §1.2). The phrase means "human annotations only"
   [reading], but it merges two standards whose key syntax differs (M-S3 to M-S5). This answers audit question A1 as far
   as the text goes: the human-annotation-only form of convention 1's clause (ii) grades, on the chorales, against *When
   in Rome*. Wording, and the substance of item 1.
3. **Which *When in Rome* file is graded for each chorale is not stated in the governing block.** For many chorales
   *When in Rome* holds a native analysis (`analysis.txt`) and some hold the automatically translated Bach Chorales
   Melody-Harmony analysis made on a homorhythmic reduction (`analysis_BCMH.txt`) (M-S9 (c), M-S10). The draft metric
   design says its wiring finds `analysis.txt` [relayed from that draft; the tool not read]. M-S10 requires the graded
   annotation to be named in advance.
4. **The pairing of score and annotation.** The graded scores are music21's Bach corpus, identified by BWV number; the
   annotations are *When in Rome*'s; twelve pieces whose edition was transposed against the annotation were corrected by
   a constant offset applied to the annotation (lines 137 to 141). M-S9 (c) admits a stated alignment rule whose
   sensitivity is reported; a constant transposition is a stated rule, and no sensitivity is reported for it. Whether
   the 326 pairings were made by content, as ledger C15 requires, or by catalogue number, is not established here (audit
   question).
5. **An algorithmic analysis is called ground truth in two places.** The class-(a) policy asks for each case to be
   *"verified at the score per case against the actual notes (e.g. the music21 GT region)"* (line 373), and the batch
   diagnostic's history calls the WiR roots *"oracle-correct (music21 `RomanNumeral`, 100% on all gate cases)"*
   (lines 421 to 422). The first, if "music21 GT region" means music21's own analysis, names an algorithmic analysis
   as ground truth, against M-S1 and convention 1 [reading: the phrase may instead mean music21's rendering of the
   human label; the text does not settle it]. The second uses a program's reading of the human label as the oracle
   for that label's root: under M-S3 that reading belongs to the measurement, pinned and stated, and under #19 it is
   established before it carries load. The standing file's Owed item 7 (how a sharp before a lower-case vi or vii in
   minor is read) is an instance of M-S3 (e).
6. **No declared ceiling bound and no uncertainty on the headline values.** The ratified values (lines 60 to 61 and
   320) carry neither. M-S10 asks for the declared bound while the ceiling is unmeasured; the uncertainty is #24's and
   chapter 2's.
7. **Convention 2's five modes, and a divergence inside the convention (answers OQ-M3 in part).** Lines 129 to 130 name
   the five: Phrygian dominant, altered, Lydian dominant, Lydian augmented and Mixolydian ♭6. As rotations of a
   collection [reading: standard nomenclature, not stated in the file]: Phrygian dominant is the fifth mode of the
   harmonic minor collection, and the other four are modes of the melodic minor collection (Mixolydian ♭6 the fifth,
   Lydian dominant the fourth, Lydian augmented the third, altered the seventh). The convention's rule is *the minor key
   of its parent collection*; its gloss is *"the key it is the dominant of"*. The two agree for the Phrygian dominant
   and the Mixolydian ♭6, whose tonic is the fifth degree of the parent minor. They disagree for the other three. A G
   altered scale belongs to A♭ melodic minor, so the rule grades it as A♭ minor, while a G7 chord with altered fifth and
   ninth is heard as the dominant of C. Whether convention 2's measured agreement covered all five modes, or mainly the
   two for which rule and gloss agree, was not read (its report is audit question A3). The decided method produces none
   of the five (M-S7 (c)), so this bears on today's tool and on any analysis that produces them.
8. **The draft metric design separates tonicization from modulation by "DCML `localkey` ≠ `globalkey`"** (its line
   248). For a RomanText annotation there is no global key to compare (M-S5), and M-S6 says the distinction is the
   annotator's, written as a key change or as an applied chord. Draft only; recorded for chapter 3.
9. **In agreement.** Today's measurement publishes its coverage (326 of 352 chorales resolve to a human annotation), as
   convention 5 requires; it keeps music21 out of the governing ground truth, as M-S1 requires (item 5's two places
   stand in sections (B) and (C) of the file, outside the governing block (A), lines 13 to 352 [checked at its
   headings]); and its root-agreement caveat (line 68 onward, decisions-register entry D-576) is chapter 3's.

### C1.5 Audit questions set aside from the conventions passage

- **A1.** Convention 1, clause (ii), names the human-annotation-only form that governs as *"the variant-(b) DCML-only
  unit above"*, a unit of today's measurement defined outside the passage. Whether today's governing measurement grades
  only against DCML annotations, and on which corpora, is a question for the comparison (§C1.4) and the audit; it was
  not used here.
- **A2.** The function and file names inside conventions 2 and 4 (the shared key reduction and the abstain decision of
  today's comparison script, and the stop's difference tool). Implementation descriptions, not design input.
- **A3.** Convention 2's measured values and their report (`records/cc/reports/cc_mode_grading_adjudication_probe_report.md`).
  A measurement of an implementation, not admitted through the fact-gate.

### C1.6 The fresh-reader check of chapter 1, and what was done with it

*Done 2026-12-09 by a fresh subagent given only this file and the question "is each statement supported by the defense
and sources it cites, and is anything claimed wider than its check?" (the standing file §1 item 24). Each finding was
checked at this file and, where it named one, at the cited object before anything was changed. The text above is the
corrected text; the version checked is the one the deriving sitting wrote, which is not in git, and its wordings are
not kept here (the leaner method's point (3): history in git, from this file's first landing on).*

- **Adopted, as wording corrections:** the banner's promise on the score inventory (now kept in §C1.4's preface); the
  term *independent source*, the principles #1 to #24, the *fact-gate* and the church-mode increment added to §0; the
  [relayed] labels on Batch 29's quotation check and recomputed counts; the measured agreement of convention 2 no
  longer quoted (A3); what a *Status* means in a draft; M-S1's [reading] on #21, its narrowed claim on readings computed
  from the sounding pitches, and its premise example moved to conversion; M-S2's "can be"; M-S3 (a)'s last span as a
  rule not found, and (e)'s Mozart corpus; M-S4's headline and (c) narrowed to what was searched; M-S5's ground for
  excluding a derived global key, and convention 3's line; M-S6's source class; M-S7 (b)'s [reading] carried into the
  rule and its status, Aeolian's ground, "published practice Academia found", "Academia found no published study";
  M-S8's source class; M-S9's "requirements", (a)'s defense, and the scope of its manual-check and (e) clauses; M-S10's
  repertoire, "accuracy rate", and "subject to M-S9"; OQ-M3's [reading]; §C1.4 items 1, 2, 4, 7 and 9.
- **Not adopted, with the reason:** M-S1's chord catalog and golden files, and its "lower bound", are in convention 1
  itself, clause (iii) and line 184 of `docs/rules/gate_and_preset_policy.md` [checked]. M-S7's "show the tonic was
  kept" stands, with its reason now written: under a parent-collection mapping those answers would have counted as
  correct. M-S10's "1 of the ABC's 70" was recomputed in Batch 29 (its Q3-C3) [checked at Batch 29's text]. D-210 and
  the standing file's Owed item 7 are described where they are used, so they are not added to §0.
- **Found by this sitting while checking a source, not by the reader:** M-S4's former note said that MD1-Q1-C16 claims
  the DCML documentation gives no mapping beyond Lydian and Mixolydian. C16 does not say that; it says the documentation
  gives no exhaustive mapping and names the Phrygian dominant, which is right. The omission is the answer's as a whole
  (no row cites the reference's remark on Dorian and Phrygian) [checked at the question 1 claim table]. The note is
  corrected; the finding itself (the DCML standard writes Dorian and Phrygian as minor keys) is unchanged.
- **Left for the ratification, not judgeable from the chapter alone:** the support of the cited Academia claims beyond
  their quotations (which Batch 29 established), checked at the source only where this file says [checked].
