Every verdict below is Codex's own judgment, made by Astra 6.2 on drafts written by Sol 6.2; none is established.

## N-1 — Restrict iterative analysis to joint search or a forward rerun

- Drafts: `GOVERNING_PRINCIPLES_INVENTORY.md`, draft 1.
- Research: “re-run forward from an earlier stage's carried alternative” (`GOVERNING_PRINCIPLES_INVENTORY.md:284`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Confirmation. beside `FRAMEWORK.md` §8.4 / DP-M.
- Project evidence: “selecting among carried alternatives and re-running forward.” (`FRAMEWORK.md:1559`).

## N-2 — Ceiling for isolated pitch-class classifiers

- Drafts: `GOVERNING_PRINCIPLES_INVENTORY.md`, draft 3.
- Research: “any algorithm relying solely on isolated slice or frame pitch-class sets has a mathematically bounded, suboptimal accuracy ceiling.” (`GOVERNING_PRINCIPLES_INVENTORY.md:288`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Confirmation. beside L2-S30 in `cowork_derived_specification_l2_2026_10_10.md`.
- Project evidence: “No chord term decides a chord from the pitch-class content of the span alone.” (`cowork_derived_specification_l2_2026_10_10.md:1253`).

## N-3 — Enharmonic limit of unspelled piano rolls

- Drafts: `AUDIT_REPORT_013_Chen_Su_HarmonyTransformer_2019_2021.md`, draft 3.
- Research: “Because pitch spelling is absent at input, enharmonic spelling ambiguities cannot be distinguished at the note level, placing an intrinsic ceiling on tonal function precision.” (`AUDIT_REPORT_013_Chen_Su_HarmonyTransformer_2019_2021.md:116`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Confirmation. beside S-14 in the L0/L1 specification.
- Project evidence: “spelling is a required input and L0 does not infer it.” (`cowork_derived_specification_l0_l1_2026_09_03.md:516`).

## N-4 — Common continuation cancels in a pairwise score

- Drafts: `PHASE6_PROGRESSION_KNOWLEDGE_IN_PASSAGE_INFERENCE.md`, draft 2.
- Research: “The common t(V,I) cancels if evaluated identically.” (`PHASE6_PROGRESSION_KNOWLEDGE_IN_PASSAGE_INFERENCE.md:17`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Confirmation. beside L2-S34.
- Project evidence: “Progression: a term on the pair of adjacent chords *read as degrees in their tonalities*” (`cowork_derived_specification_l2_2026_10_10.md:1407`).

## N-5 — Use phrase context to distinguish half cadences from prolonged dominants

- Drafts: `AUDIT_REPORT_016_Bigo_CadenceDetection_2018.md`, draft 1.
- Research: “distinguishing an HC arrival from ordinary dominant prolongations requires broader phrase-level or syntactic context” (`AUDIT_REPORT_016_Bigo_CadenceDetection_2018.md:146`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Confirmation. beside L3-S15.
- Project evidence: “A cadence is published only at a phrase end L3 has decided” (`cowork_derived_specification_l3_2026_11_08.md:603`).

## N-6 — Pitch-number spelling provider with minimal-accidental fallback

- Drafts: `CATALOG_ENHANCEMENT_FRAMEWORK.md`, draft 2.
- Research: “**Graceful Failure Mode:** When local tonality is completely indeterminate (e.g., highly chromatic or atonal cluster), the engine must default to circle-of-fifths minimal accidentals rather than throwing an exception or hallucinating microtonal drift.” (`CATALOG_ENHANCEMENT_FRAMEWORK.md:142`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Our current method rules otherwise. beside the named statement, as a candidate parallel method where permitted, and on the measurement list.
- Project evidence: “spelling is a required input and L0 does not infer it.” (`cowork_derived_specification_l0_l1_2026_09_03.md:516`).

## N-7 — Start-weighted motif restatement and boundary votes

- Drafts: `CATALOG_ENHANCEMENT_FRAMEWORK.md`, draft 3; `SECOND_OPINION_001_Thematic_Parallelism_OQ_L3_5.md`, draft 1; `AUDIT_REPORT_051_Cambouropoulos_2006.md`, draft 1.
- Research: “**Algorithmic Constraint (Start-Oriented Asymmetry):** End-weight penalty parameter $W_s \to 0$ to guarantee that cadential divergence does not corrupt phrase onset recognition.” (`CATALOG_ENHANCEMENT_FRAMEWORK.md:150`).
- Versions: At `SECOND_OPINION_001_Thematic_Parallelism_OQ_L3_5.md:33`, Both retain onset-oriented restatement under divergent endings, with endpoint attenuation as the parameter. At `AUDIT_REPORT_051_Cambouropoulos_2006.md:105`, Both assign asymmetric boundary evidence to repeated-pattern starts and ends.
- Placement: the product's inference · Our current method rules otherwise. beside the named statement, as a candidate parallel method where permitted, and on the measurement list.
- Project evidence: “It publishes the relation itself; turning repetitions into boundary evidence (including GTTM's start-orientation) is L3's own terms.” (`cowork_derived_specification_l3_2026_11_08.md:1517`).

## N-8 — Historical-period key-signature rule

- Drafts: `CATALOG_ENHANCEMENT_FRAMEWORK.md`, draft 7; `SECOND_OPINION_002_Scoped_Constrained_Joint_Inference.md`, draft 1.
- Research: “**Period-Conditioned Key Signature Priors:** Rather than a flat weak global prior, key signature must be conditioned by historical epoch:” (`CATALOG_ENHANCEMENT_FRAMEWORK.md:163`).
- Versions: At `SECOND_OPINION_002_Scoped_Constrained_Joint_Inference.md:187`, Both use a Baroque offset and a Classical/Romantic home-key envelope.
- Placement: the product's inference · Our current method rules otherwise. beside the named statement, as a candidate parallel method where permitted, and on the measurement list.
- Project evidence: “never constrains them.” (`cowork_derived_specification_l2_2026_10_10.md:698`).

## N-9 — Convex maximum-likelihood fit over candidate spans

- Drafts: `CATALOG_ENHANCEMENT_FRAMEWORK.md`, draft 8.
- Research: “**Convex Discriminative Fitting (Recommendation 4):** Soft scoring weights replacing Gates A–L must be trained via convex maximum-likelihood estimation over candidate spans rather than manual scalar trial-and-error.” (`CATALOG_ENHANCEMENT_FRAMEWORK.md:166`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Our current method rules otherwise. beside the named statement, as a candidate parallel method where permitted, and on the measurement list.
- Project evidence: “is the graded measure, not likelihood alone.” (`cowork_derived_specification_l2_2026_10_10.md:1593`).

## N-10 — Represent paired pivot functions in one analysis

- Drafts: `PHASE6_COMMON_HARMONY_FUNCTION_SEAM_ONTOLOGY_AND_MAPPING_2026_11_19.md`, draft 1; `PHASE6_PIVOT_CHORDS_AND_PASSAGE_READINGS.md`, draft 1.
- Research: “A common-chord pivot can carry two paired key–degree relations within one analysis.” (`PHASE6_COMMON_HARMONY_FUNCTION_SEAM_ONTOLOGY_AND_MAPPING_2026_11_19.md:47`).
- Versions: At `PHASE6_PIVOT_CHORDS_AND_PASSAGE_READINGS.md:34`, Both preserve two simultaneous key–degree roles separately from rival analyses or a timed change.
- Placement: the product's inference · Our current method rules otherwise. beside L2-S19 and L3-S7 as a parallel representation candidate and on the measurement list.
- Project evidence: “The other tonality's reading of the same span is published as a rival with its” (`cowork_derived_specification_l2_2026_10_10.md:808`).

## N-11 — Inferred metric period from pattern lags

- Drafts: `AUDIT_REPORT_058_Temperley_2026_Parallelism_Meter_Grouping.md`, draft 3; `AUDIT_REPORT_051_Cambouropoulos_2006.md`, draft 3.
- Research: “Layer 1 takes period bounds from PAT, then solves phase via Filtered Semi-CRF.” (`AUDIT_REPORT_058_Temperley_2026_Parallelism_Meter_Grouping.md:110`).
- Versions: At `AUDIT_REPORT_051_Cambouropoulos_2006.md:111`, Both propose metrical hypotheses from repetitions.
- Placement: the separate workflow · Our current method rules otherwise. beside S-34 and S-38 in L0/L1.
- Project evidence: “of levels, each a period and a phase within the bar, from the bar downward.” (`cowork_derived_specification_l0_l1_2026_09_03.md:972`).

## N-12 — Joint phase and grouping transitions

- Drafts: `AUDIT_REPORT_058_Temperley_2026_Parallelism_Meter_Grouping.md`, draft 4.
- Research: “Metric phase and group boundaries are jointly resolved by the Layer 2 Filtered Semi-CRF, where the *Early-in-Motive* and *First-Occurrence-Strong* priors enter as transition potentials.” (`AUDIT_REPORT_058_Temperley_2026_Parallelism_Meter_Grouping.md:115`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Our current method rules otherwise. beside L2-S49.
- Project evidence: “L2 consumes nothing L3 publishes: no cadence type, phrase or section grouping, chord symbol,” (`cowork_derived_specification_l2_2026_10_10.md:2113`).

## N-13 — Inversion figures as direct L2 vocabulary

- Drafts: `AUDIT_REPORT_064_Barthelemy_Bonardi_2001_Figured_Bass_Tonality.md`, draft 3.
- Research: “into the Layer 2 Bass/Inversion output vocabulary (Component 2 of Jiang's decomposition).” (`AUDIT_REPORT_064_Barthelemy_Bonardi_2001_Figured_Bass_Tonality.md:118`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Our current method rules otherwise. beside L2-S28 and L3-S25.
- Project evidence: “The figured bass L3 publishes describes the harmony L2 decided, in thoroughbass notation.” (`cowork_derived_specification_l3_2026_11_08.md:943`).

## N-14 — Respell a diminished seventh from its resolution

- Drafts: `AUDIT_REPORT_065_Garcia_2021_Harmonic_Analysis_in_Practice.md`, draft 2.
- Research: “Layer 0 must resolve enharmonic spelling using scale-degree resolution rules rather than trusting raw accidentals blindly.” (`AUDIT_REPORT_065_Garcia_2021_Harmonic_Analysis_in_Practice.md:131`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Our current method rules otherwise. beside L0 spelling and L2-S6.
- Project evidence: “spelling is a required input and L0 does not infer it.” (`cowork_derived_specification_l0_l1_2026_09_03.md:516`).

## N-15 — Parallelism-derived downbeat feedback

- Drafts: `SECOND_OPINION_001_Thematic_Parallelism_OQ_L3_5.md`, draft 4.
- Research: “L3's fast surface-parallelism detector (PAT on IOI ratios and pitch contour) must be able to inject boundary potentials back into L1 to disambiguate phase alignment and downbeat placement.” (`SECOND_OPINION_001_Thematic_Parallelism_OQ_L3_5.md:65`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Our current method rules otherwise. beside OQ-L3-5 and the L1 metric contract.
- Project evidence: “L1 publishes a restatement relation over the notes; its similarity measure is measured; L3 reads it” (`cowork_derived_specification_l3_2026_11_08.md:1512`).

## N-16 — Adopt the prospective-schemas order for cadence closure

- Drafts: `AUDIT_REPORT_021_Sears_CadenceExpectations_2018.md`, draft 2.
- Research: “The project should adopt the **Prospective Schemas Model**” (`AUDIT_REPORT_021_Sears_CadenceExpectations_2018.md:154`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Our current method rules otherwise. beside L3-S17, as a named competing view.
- Project evidence: “The cases where the traditions disagree are named, not settled.” (`cowork_derived_specification_l3_2026_11_08.md:689`).

## N-17 — Graph features with filtered semi-Markov decoding

- Drafts: `CATALOG_ENHANCEMENT_FRAMEWORK.md`, draft 4.
- Research: “**Candidate Engines:** `Filtered Semi-Markov CRF` (Zaratiana 2023) paired with `MusGConv` feature potentials.” (`CATALOG_ENHANCEMENT_FRAMEWORK.md:154`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. declared parallel method in the owning specification and the measurement list.
- Project evidence: “Any subset of L1's change points may be the boundary set of a reading.” (`cowork_derived_specification_l2_2026_10_10.md:401`).

## N-18 — Overridable strong evidence from complete vertical triads

- Drafts: `CATALOG_ENHANCEMENT_FRAMEWORK.md`, draft 15.
- Research: “**Constitutional Lesson (Recommendation 1):** Complete vertical triads must be modeled as **strong syntactic priors** ($w_{\text{triad}} \gg 0$) rather than immovable hard constraints, allowing horizontal contrapuntal passing penalties to override them.” (`CATALOG_ENHANCEMENT_FRAMEWORK.md:245`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. declared parallel method in the owning specification and the measurement list.
- Project evidence: “terms also read the neighbouring spans' readings (the progression), the assignments (which notes” (`cowork_derived_specification_l2_2026_10_10.md:1254`).

## N-19 — Use textual completion as evidence of vocal phrase articulation

- Drafts: `PHASE6_L2_18_PHRASE_AND_FORM_CUE_REVIEW_2026_12_02.md`, draft 1; `PHASE6_WORKED_CHECK_KOSAR_PHRASE_CLOSURE_2026_12_02.md`, draft 1.
- Research: “Keep textual completion as evidence of phrase articulation.” (`PHASE6_L2_18_PHRASE_AND_FORM_CUE_REVIEW_2026_12_02.md:3`).
- Versions: At `PHASE6_WORKED_CHECK_KOSAR_PHRASE_CLOSURE_2026_12_02.md:50`, Both use text closure as optional phrase evidence and distinguish repose from tonic cadence.
- Placement: the product's inference · Alternative path or building block. beside L3-S9 as a candidate phrase-evidence term and on the measurement list.
- Project evidence: “the per-voice relations (the silence before an onset, the time since” (`cowork_derived_specification_l3_2026_11_08.md:415`).

## N-20 — Disclose the lower bound when exact derivation search leaves projected classes unresolved

- Drafts: `PHASE6_PH0_A1_PRIMARY_CONFIGURATION_2026_11_19.md`, draft 3; `PHASE6_PN0_A1_PRIMARY_CONFIGURATION_2026_11_19.md`, draft 3.
- Research: “If `k` derivations are insufficient to prove exact top-`k` equivalence classes, report `class_ranking_status: lower_bound_from_k_derivations`.” (`PHASE6_PH0_A1_PRIMARY_CONFIGURATION_2026_11_19.md:67`).
- Versions: At `PHASE6_PN0_A1_PRIMARY_CONFIGURATION_2026_11_19.md:46`, Both report a lower bound when the retained derivations cannot certify projected class ranks.
- Placement: the product's inference · Alternative path or building block. in the PH0-A1 publication contract and on the measurement list.
- Project evidence: “The ranked list of whole readings is always bounded, and its length is an” (`cowork_derived_specification_l2_2026_10_10.md:1780`).

## N-21 — Evaluate a pivot by the chord’s role on both sides of the change

- Drafts: `PHASE6_PIVOT_CHORDS_AND_PASSAGE_READINGS.md`, draft 2.
- Research: “To identify the pivot, require a musical reason specific to the proposed chord on each side.” (`PHASE6_PIVOT_CHORDS_AND_PASSAGE_READINGS.md:40`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. in the declared pivot method beside L2-S19 and on the measurement list.
- Project evidence: “The tonality terms read the chords the reading proposes (degree, function, cadential” (`cowork_derived_specification_l2_2026_10_10.md:849`).

## N-22 — Treat a fixed frame grid as an observation representation

- Drafts: `PHASE6_PN0_NEURAL_SPAN_READING_SPECIFICATION_2026_11_19.md`, draft 1.
- Research: “P-N0 may use that representation as a declared feature view, but it must preserve the project L0/L1 evidence and cannot harden its grid into an irreversible boundary decision.” (`PHASE6_PN0_NEURAL_SPAN_READING_SPECIFICATION_2026_11_19.md:25`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. in the declared scorer’s input and support specification and on the measurement list.
- Project evidence: “Change points include releases, not only onsets.” (`FRAMEWORK.md:1546`).

## N-23 — Allow learned note-role likelihoods as optional soft evidence

- Drafts: `PHASE6_PX0_CONDITIONAL_HYPOTHESIS_RULING_2026_11_18.md`, draft 1; `reading_pass/cross_checks/uehara-tojo-2025-note-level-nct-gnn.md`, draft 1; `reading_pass/extracts/uehara-tojo-2025-note-level-nct-gnn.md`, draft 1.
- Research: “note-level NCT-GNN likelihoods only as soft auxiliary evidence; and” (`PHASE6_PX0_CONDITIONAL_HYPOTHESIS_RULING_2026_11_18.md:38`).
- Versions: At `reading_pass/cross_checks/uehara-tojo-2025-note-level-nct-gnn.md:12`, Both pass a learned note-level score as optional soft evidence into a coupled role method. At `reading_pass/extracts/uehara-tojo-2025-note-level-nct-gnn.md:26`, Both propose the same soft note-level auxiliary factor and require a test on harmony.
- Placement: the product's inference · Alternative path or building block. in a separately declared P-X0 variant and on the measurement list.
- Project evidence: “relative to each candidate reading's chord, and never by a detector that runs first.” (`cowork_derived_specification_l2_2026_10_10.md:999`).

## N-24 — Group cross-method readings by their material assertions

- Drafts: `PHASE6_SELECTION_EQUIVALENCE_AND_BOUNDARY_CASE_2026_11_19.md`, draft 1.
- Research: “A many-to-one corpus-grading translation cannot establish equivalence of user-visible readings.” (`PHASE6_SELECTION_EQUIVALENCE_AND_BOUNDARY_CASE_2026_11_19.md:38`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. beside the multi-method presentation contract and on the measurement list.
- Project evidence: “differently-notated readings can be compared belongs only to the machinery that grades this project” (`FRAMEWORK.md:203`).

## N-25 — Explain a ranking by substituting the rival under fixed observations

- Drafts: `PHASE6_SHARED_EVIDENCE_IN_PASSAGE_RANKING.md`, draft 1.
- Research: “For each claimed preference, ask what changes when the rival interpretation is substituted while the observations stay fixed.” (`PHASE6_SHARED_EVIDENCE_IN_PASSAGE_RANKING.md:22`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: both · Alternative path or building block. in the passage explanation contract and measurement list.
- Project evidence: “The tonality terms read the chords the reading proposes (degree, function, cadential” (`cowork_derived_specification_l2_2026_10_10.md:849`).

## N-26 — Compare tonal vocabularies and partially resolved outputs

- Drafts: `PHASE6_TONAL_CONTEXT_AND_MODE_ALTERNATIVES_2026_11_27.md`, draft 1.
- Research: “Retain the major/minor comparator, explicit named-mode candidates, learned modes, and a centre-only or unresolved account as distinct design possibilities.” (`PHASE6_TONAL_CONTEXT_AND_MODE_ALTERNATIVES_2026_11_27.md:34`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. beside the modal increment in L2-S6 as candidates for declared routes and on the measurement list.
- Project evidence: “A mode other than these is not admitted until the named” (`cowork_derived_specification_l2_2026_10_10.md:333`).

## N-27 — Show what later chords changed in a tonic interpretation

- Drafts: `PHASE6_TONAL_CONTEXT_AND_MODE_ALTERNATIVES_2026_11_27.md`, draft 4.
- Research: “Preserve the earlier interpretation, its context and the point of revision when presenting competing passage readings.” (`PHASE6_TONAL_CONTEXT_AND_MODE_ALTERNATIVES_2026_11_27.md:42`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. with a declared tonal-evidence path’s explanatory output and on the measurement list.
- Project evidence: No statement found using the exact search phrase “Show what later chords changed in a tonic interpretation”.

## N-28 — Present the source for a mechanism and the score evidence for a reading

- Drafts: `USER_RULING_METHOD_AND_RESEARCH_PROVENANCE_2026_11_19.md`, draft 2.
- Research: “source links explain why a mechanism is included; note/span links explain why this score reading was selected.” (`USER_RULING_METHOD_AND_RESEARCH_PROVENANCE_2026_11_19.md:26`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. with the declared method-and-evidence view and its measurement list.
- Project evidence: “publication and may not read them as frequencies of being right.” (`cowork_derived_specification_l2_2026_10_10.md:1697`).

## N-29 — Common reduction as a restatement witness

- Drafts: `AUDIT_REPORT_052_Tojo_Hirata_2013_2016_Tree_Distance.md`, draft 2.
- Research: “provides a formal method for extracting the *underlying skeleton* shared by an original theme and its ornamented variation.” (`AUDIT_REPORT_052_Tojo_Hirata_2013_2016_Tree_Distance.md:111`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. beside the ratified restatement relation in the L3 specification.
- Project evidence: “L1 publishes a restatement relation over the notes; its similarity measure is measured; L3 reads it” (`cowork_derived_specification_l3_2026_11_08.md:1512`).

## N-30 — Sequence proposals checked by reduction distance

- Drafts: `AUDIT_REPORT_052_Tojo_Hirata_2013_2016_Tree_Distance.md`, draft 3.
- Research: “the algebraic reduction distance $d(\sigma_A, \sigma_B)$ can then be evaluated over the candidate trees to verify whether they share an identical high-level head and reduction skeleton.” (`AUDIT_REPORT_052_Tojo_Hirata_2013_2016_Tree_Distance.md:113`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. beside OQ-L3-5 and the similarity measurement.
- Project evidence: “which one infers best is measured (D-254)” (`cowork_derived_specification_l3_2026_11_08.md:1519`).

## N-31 — PAT as the parallelism finder

- Drafts: `AUDIT_REPORT_058_Temperley_2026_Parallelism_Meter_Grouping.md`, draft 1.
- Research: “Run Cambouropoulos's PAT algorithm as the computational implementation of Temperley's Parallelism Finder.” (`AUDIT_REPORT_058_Temperley_2026_Parallelism_Meter_Grouping.md:107`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. beside OQ-L3-5.
- Project evidence: “L1 publishes a restatement relation over the notes; its similarity measure is measured; L3 reads it” (`cowork_derived_specification_l3_2026_11_08.md:1512`).

## N-32 — Pattern compression and onset boundary votes

- Drafts: `AUDIT_REPORT_058_Temperley_2026_Parallelism_Meter_Grouping.md`, draft 2.
- Research: “Mathematical grounding for why boundary voting must be restricted to pattern onsets.” (`AUDIT_REPORT_058_Temperley_2026_Parallelism_Meter_Grouping.md:109`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. beside OQ-L3-5’s downstream use of restatements.
- Project evidence: “turning repetitions into boundary evidence (including GTTM's start-orientation) is L3's own terms.” (`cowork_derived_specification_l3_2026_11_08.md:1517`).

## N-33 — Hard weak-to-strong test for dominant resolution

- Drafts: `AUDIT_REPORT_060_Choi_2011_Optimal_Tonality_Segmentation.md`, draft 1.
- Research: “$$\text{IsResolution}(c_i \to c_{i+1}) \implies \text{Salience}(c_i) < \text{Salience}(c_{i+1})$$” (`AUDIT_REPORT_060_Choi_2011_Optimal_Tonality_Segmentation.md:120`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. beside L2-S20 with the jazz-specific test in measurement.
- Project evidence: “The tonality terms read the chords the reading proposes (degree, function, cadential” (`cowork_derived_specification_l2_2026_10_10.md:849`).

## N-34 — Train the jazz transition and modulation costs on score corpora

- Drafts: `AUDIT_REPORT_060_Choi_2011_Optimal_Tonality_Segmentation.md`, draft 2.
- Research: “our **Filtered Semi-CRF** trains these transition potentials and modulation penalties convexly on large-scale corpora (When-in-Rome / BCFB).” (`AUDIT_REPORT_060_Choi_2011_Optimal_Tonality_Segmentation.md:126`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the separate workflow · Alternative path or building block. beside L2-S39 with corpus parity in measurement.
- Project evidence: “table, a scale-degree profile) enters the candidate score as a feature whose single weight is fitted.” (`cowork_derived_specification_l2_2026_10_10.md:1650`).

## N-35 — Polyphonic reduction with a binary elaboration grammar

- Drafts: `AUDIT_REPORT_061_Marsden_2010_Schenkerian_Reduction_Parser.md`, draft 1.
- Research: “Layer 3 will adopt Marsden's unified contrapuntal reduction tree rather than GTTM's split trees, utilizing Layer 1's metric grid to enforce Marsden's metric syncopation and trochaic duration bounds (Rules 3–5).” (`AUDIT_REPORT_061_Marsden_2010_Schenkerian_Reduction_Parser.md:197`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the separate workflow · Alternative path or building block. beside the L3 charter as a structural explanation on a fixed reading.
- Project evidence: “given a settled tonal reading, what else does a harmonic analysis of this music say?” (`FRAMEWORK.md:541`).

## N-36 — Chart parsing constrained by structural reachability

- Drafts: `AUDIT_REPORT_061_Marsden_2010_Schenkerian_Reduction_Parser.md`, draft 3.
- Research: “bottom-up CKY chart parsing with top-down Ursatz reachability filtering” (`AUDIT_REPORT_061_Marsden_2010_Schenkerian_Reduction_Parser.md:220`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the separate workflow · Alternative path or building block. beside the L3 charter and with reachability loss in measurement.
- Project evidence: “given a settled tonal reading, what else does a harmonic analysis of this music say?” (`FRAMEWORK.md:541`).

## N-37 — BREVE feature families for a segmental score

- Drafts: `AUDIT_REPORT_062_Radicioni_Esposito_2010_BREVE_BaCh_Benchmark.md`, draft 1.
- Research: “Use BREVE's 4 feature classes (Asserted-Notes, Bass-At-Degree, Metric Chord Changes, Root Distances) as the feature emission functions $\boldsymbol{\phi}$.” (`AUDIT_REPORT_062_Radicioni_Esposito_2010_BREVE_BaCh_Benchmark.md:154`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the separate workflow · Alternative path or building block. beside L2-S31 and its term ablations.
- Project evidence: “assignments, attachments), the evidence at and inside it, and its four fields.” (`cowork_derived_specification_l2_2026_10_10.md:1284`).

## N-38 — Product of component scores across every frame of a span

- Drafts: `AUDIT_REPORT_063_Jiang_2019_Chord_Structure_Decomposition.md`, draft 1.
- Research: “$$\psi(\text{Span}_{[u, v]}, C) = \prod_{t=u}^v \prod_{i=1}^6 a^{(t, i)}_{c_i}$$” (`AUDIT_REPORT_063_Jiang_2019_Chord_Structure_Decomposition.md:123`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the separate workflow · Alternative path or building block. beside L2-S31 with the vocabulary comparison.
- Project evidence: “The candidate score of a reading is a sum over its spans of span terms” (`cowork_derived_specification_l2_2026_10_10.md:1282`).

## N-39 — Interval-size cue for preliminary span candidates

- Drafts: `AUDIT_REPORT_064_Barthelemy_Bonardi_2001_Figured_Bass_Tonality.md`, draft 2.
- Research: “Barthélemy's melodic interval heuristic ($\le 2$nd vs $\ge 3$rd) provides an ultra-fast $\mathcal{O}(1)$ feature for the Layer 1/2 span candidate generator.” (`AUDIT_REPORT_064_Barthelemy_Bonardi_2001_Figured_Bass_Tonality.md:109`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the separate workflow · Alternative path or building block. beside L2-S23 with deletion and survival diagnostics.
- Project evidence: “relative to each candidate reading's chord, and never by a detector that runs first.” (`cowork_derived_specification_l2_2026_10_10.md:999`).

## N-40 — One tonic-span rival across passing dominant and voice exchange

- Drafts: `AUDIT_REPORT_065_Garcia_2021_Harmonic_Analysis_in_Practice.md`, draft 1.
- Research: “as a single prolonged **Tonic Span**, leaving the internal voice leading to Layer 3!” (`AUDIT_REPORT_065_Garcia_2021_Harmonic_Analysis_in_Practice.md:119`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the separate workflow · Alternative path or building block. beside L2-S14 with the passing-chord stress test.
- Project evidence: “A change of figure alone, such as V6 to V65, is a change of” (`cowork_derived_specification_l2_2026_10_10.md:630`).

## N-41 — Functional-label limits on regular sequences

- Drafts: `AUDIT_REPORT_065_Garcia_2021_Harmonic_Analysis_in_Practice.md`, draft 3.
- Research: “Formally record García's sequential pattern limits” (`AUDIT_REPORT_065_Garcia_2021_Harmonic_Analysis_in_Practice.md:162`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the separate workflow · Alternative path or building block. beside L2-S20 with a sequence diagnostic in measurement.
- Project evidence: “progressions) and a recency-weighted account of which spelled scale degrees have sounded.” (`cowork_derived_specification_l2_2026_10_10.md:850`).

## N-42 — Conserve observation evidence across administrative splits

- Drafts: `PHASE6_FOCUSED_DESIGN_REVIEW_PB0_PJ0_2026_12_02.md`, draft 1.
- Research: “One possible convention assigns attack evidence to its note occurrence, apportions sustained-duration evidence over disjoint time intervals, and counts each melodic link once.” (`PHASE6_FOCUSED_DESIGN_REVIEW_PB0_PJ0_2026_12_02.md:21`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the separate workflow · Alternative path or building block. beside L2-S14 with an unchanged-harmony split test.
- Project evidence: “Two adjacent spans never carry the same tonality and the same chord” (`cowork_derived_specification_l2_2026_10_10.md:629`).

## N-43 — Carry a proposed melodic attachment across a harmonic boundary

- Drafts: `PHASE6_FOCUSED_DESIGN_REVIEW_PB0_PJ0_2026_12_02.md`, draft 2.
- Research: “Carry the note identity, voice-link alternative, preparation and unresolved relation across the proposed boundary; let the receiving harmony determine whether the arrival supports the claimed role.” (`PHASE6_FOCUSED_DESIGN_REVIEW_PB0_PJ0_2026_12_02.md:23`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the separate workflow · Alternative path or building block. beside L2-S9 with the P-B0 comparison in measurement.
- Project evidence: “chord tone in the span where it is prepared and a suspension in the span where it dissonates.” (`cowork_derived_specification_l2_2026_10_10.md:476`).

## N-44 — Fixed structural cue as a comparator for reciprocal inference

- Drafts: `PHASE6_FOCUSED_DESIGN_REVIEW_PB0_PJ0_2026_12_02.md`, draft 3.
- Research: “Derive a structural cue once from the score, with a stated uncertainty, then condition the harmonic comparison on it.” (`PHASE6_FOCUSED_DESIGN_REVIEW_PB0_PJ0_2026_12_02.md:36`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the separate workflow · Alternative path or building block. beside L2-S49 with matched alternatives in measurement.
- Project evidence: “The dependency is one-way: L3 reads L2.” (`cowork_derived_specification_l2_2026_10_10.md:2115`).

## N-45 — CTC alongside a segmental model for uncertain boundaries

- Drafts: `PHASE6_NON_MUSIC_ALGORITHMIC_TRANSFER_SEARCH_2026_11_18.md`, draft 1.
- Research: “Train span model without hard commitment to a unique boundary grid” (`PHASE6_NON_MUSIC_ALGORITHMIC_TRANSFER_SEARCH_2026_11_18.md:23`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the separate workflow · Alternative path or building block. beside L2-S38 with a same-data comparison.
- Project evidence: “No value is graded on data that helped fit it.” (`cowork_derived_specification_l2_2026_10_10.md:1595`).

## N-46 — Factorial hidden semi-Markov model for linked harmony and note roles

- Drafts: `PHASE6_NON_MUSIC_ALGORITHMIC_TRANSFER_SEARCH_2026_11_18.md`, draft 3.
- Research: “One latent harmony-span chain plus note-role/NCT chain(s), coupled through emission compatibility” (`PHASE6_NON_MUSIC_ALGORITHMIC_TRANSFER_SEARCH_2026_11_18.md:25`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the separate workflow · Alternative path or building block. beside L2-S23 with approximation effects in measurement.
- Project evidence: “relative to each candidate reading's chord, and never by a detector that runs first.” (`cowork_derived_specification_l2_2026_10_10.md:999`).

## N-47 — Differentiable dynamic programming for compatibility training

- Drafts: `PHASE6_NON_MUSIC_ALGORITHMIC_TRANSFER_SEARCH_2026_11_18.md`, draft 4.
- Research: “This is useful if an eventual P-X0 learns local compatibility factors from data while retaining global structured decoding.” (`PHASE6_NON_MUSIC_ALGORITHMIC_TRANSFER_SEARCH_2026_11_18.md:46`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the separate workflow · Alternative path or building block. beside L2-S38 with the capacity check.
- Project evidence: “No value is graded on data that helped fit it.” (`cowork_derived_specification_l2_2026_10_10.md:1595`).

## N-48 — Conformal sets of passage readings

- Drafts: `PHASE6_NON_MUSIC_ALGORITHMIC_TRANSFER_SEARCH_2026_11_18.md`, draft 5.
- Research: “Post-hoc coverage-controlled passage sets, after model scoring” (`PHASE6_NON_MUSIC_ALGORITHMIC_TRANSFER_SEARCH_2026_11_18.md:28`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the separate workflow · Alternative path or building block. beside the uncertainty discussion in `FRAMEWORK.md` and the calibration measurement list.
- Project evidence: “quantities are on a declared common scale.” (`FRAMEWORK.md:835`).

## N-49 — Expose grammar repair as a hypothetical musical reading

- Drafts: `PHASE6_PG0_GRAMMAR_ROUTE_FEASIBILITY_AUDIT_2026_11_19.md`, draft 1.
- Research: “Using HarmTrace-style silent insertion/deletion would change the score event sequence and must instead surface as an explicit hypothetical harmony/ornament operation with its own display and alternative semantics.” (`PHASE6_PG0_GRAMMAR_ROUTE_FEASIBILITY_AUDIT_2026_11_19.md:39`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the separate workflow · Alternative path or building block. beside the L2 reading and assignment contract.
- Project evidence: “relative to each candidate reading's chord, and never by a detector that runs first.” (`cowork_derived_specification_l2_2026_10_10.md:999`).

## N-50 — Backward progression proposals keep both predominant constructions

- Drafts: `PHASE6_PROGRESSION_KNOWLEDGE_IN_PASSAGE_INFERENCE.md`, draft 1.
- Research: “From a possible V–I, consider preceding ii and IV where the sounding notes, bass and available spans permit them.” (`PHASE6_PROGRESSION_KNOWLEDGE_IN_PASSAGE_INFERENCE.md:11`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the separate workflow · Alternative path or building block. beside L2-S34 with proposed-span survival in measurement.
- Project evidence: “Progression: a term on the pair of adjacent chords *read as degrees in their tonalities*” (`cowork_derived_specification_l2_2026_10_10.md:1407`).

## N-51 — Longer progression factor for a context-dependent preference

- Drafts: `PHASE6_PROGRESSION_KNOWLEDGE_IN_PASSAGE_INFERENCE.md`, draft 3.
- Research: “To express that additional dependence, a method needs a term or state that distinguishes the longer context.” (`PHASE6_PROGRESSION_KNOWLEDGE_IN_PASSAGE_INFERENCE.md:17`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. beside L2-S34 with the comparison in measurement.
- Project evidence: “Progression: a term on the pair of adjacent chords *read as degrees in their tonalities*” (`cowork_derived_specification_l2_2026_10_10.md:1407`).

## N-52 — Local pattern window plus distant phrase-head matching

- Drafts: `SECOND_OPINION_001_Thematic_Parallelism_OQ_L3_5.md`, draft 2.
- Research: “*Long-range architectural restatement (Global):* Evaluated sparse-to-sparse between established phrase heads, avoiding dense note-to-note cross-product matrices.” (`SECOND_OPINION_001_Thematic_Parallelism_OQ_L3_5.md:45`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the separate workflow · Alternative path or building block. beside OQ-L3-5.
- Project evidence: “L1 publishes a restatement relation over the notes; its similarity measure is measured; L3 reads it” (`cowork_derived_specification_l3_2026_11_08.md:1512`).

## N-53 — Texture-conditioned rule weights

- Drafts: `SECOND_OPINION_001_Thematic_Parallelism_OQ_L3_5.md`, draft 3; `AUDIT_REPORT_050_Hamanaka_Hirata_Tojo_2007.md`, draft 1.
- Research: “Dynamically condition rule priors on local texture estimators (tempo variance, note density, syncopation ratio).” (`SECOND_OPINION_001_Thematic_Parallelism_OQ_L3_5.md:56`).
- Versions: At `AUDIT_REPORT_050_Hamanaka_Hirata_Tojo_2007.md:134`, Both test adaptive grouping weights against fixed weights, with style supplying a conditioning variable.
- Placement: the product's inference · Alternative path or building block. beside L3-S14 with an out-of-piece comparison.
- Project evidence: “Every weight of the phrase model is fitted from annotated phrase boundaries” (`cowork_derived_specification_l3_2026_11_08.md:567`).

## N-54 — Coupled rhythm–interval tokens with overlapping thirds

- Drafts: `SECOND_OPINION_001_Thematic_Parallelism_OQ_L3_5.md`, draft 5; `AUDIT_REPORT_051_Cambouropoulos_2006.md`, draft 2.
- Research: “Designating diatonic 3rds as overlapping members of $\{step, leap\}$ dynamically resolves tonal answers without sacrificing string-matching determinism.” (`SECOND_OPINION_001_Thematic_Parallelism_OQ_L3_5.md:76`).
- Versions: At `AUDIT_REPORT_051_Cambouropoulos_2006.md:107`, Both allow thirds to belong to overlapping step and leap classes to retain tonal answers.
- Placement: the separate workflow · Alternative path or building block. beside OQ-L3-5.
- Project evidence: “L1 publishes a restatement relation over the notes; its similarity measure is measured; L3 reads it” (`cowork_derived_specification_l3_2026_11_08.md:1512`).

## N-55 — Nested segmental decoding for independent change times

- Drafts: `AUDIT_REPORT_003_Yang_Cwitkowitz_Duan_2023.md`, draft 2.
- Research: “nesting/coupling semi-CRFs hierarchically” (`AUDIT_REPORT_003_Yang_Cwitkowitz_Duan_2023.md:136`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “Each span has exactly one tonality, and the tonality can change only at a span boundary.” (`cowork_derived_specification_l2_2026_10_10.md:680`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-56 — Fixed-chord baseline for detecting rare alterations

- Drafts: `AUDIT_REPORT_004_McLeod_Rohrmeier_2024.md`, draft 1.
- Research: “Post-processing is a feasible baseline for handling rare alterations” (`AUDIT_REPORT_004_McLeod_Rohrmeier_2024.md:120`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “The assignments are part of the one decision.” (`cowork_derived_specification_l2_2026_10_10.md:998`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-57 — Score language-model transitions on distinct chords

- Drafts: `AUDIT_REPORT_014_Korzeniowski_Widmer_DurationLM_2018.md`, draft 1.
- Research: “It must operate on the collapsed, compressed chord sequence” (`AUDIT_REPORT_014_Korzeniowski_Widmer_DurationLM_2018.md:114`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “Each span has exactly one tonality, and the tonality can change only at a span boundary.” (`cowork_derived_specification_l2_2026_10_10.md:680`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-58 — Transparent beat-level key-tracking reference

- Drafts: `AUDIT_REPORT_018_Feisthauer_KeysModulations_2020.md`, draft 3.
- Research: “serves as a primary reference implementation for symbolic Viterbi/HMM decoding within Layer 2.” (`AUDIT_REPORT_018_Feisthauer_KeysModulations_2020.md:206`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “The tonality terms read the chords the reading proposes (degree, function, cadential” (`cowork_derived_specification_l2_2026_10_10.md:849`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-59 — Fix key emissions or supervise their estimation

- Drafts: `AUDIT_REPORT_019_Noland_Sandler_KeyHMM_2006.md`, draft 1.
- Research: “Emission models (chord-to-symbol, pitch-to-chord) must be estimated from supervised ground truth or fixed perceptual matrices.” (`AUDIT_REPORT_019_Noland_Sandler_KeyHMM_2006.md:161`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “Its internal constants are the published ones, unchanged, and are not tuned on evaluation music.” (`cowork_derived_specification_l2_2026_10_10.md:1651`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-60 — Use ordered chord pairs as key evidence

- Drafts: `AUDIT_REPORT_019_Noland_Sandler_KeyHMM_2006.md`, draft 2.
- Research: “directly incorporates local harmonic directionality” (`AUDIT_REPORT_019_Noland_Sandler_KeyHMM_2006.md:166`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “Progression: a term on the pair of adjacent chords *read as degrees in their tonalities*” (`cowork_derived_specification_l2_2026_10_10.md:1407`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-61 — Measure the rise in surprise after cadential arrival

- Drafts: `AUDIT_REPORT_021_Sears_CadenceExpectations_2018.md`, draft 1.
- Research: “A large positive step change identifies a structural phrase boundary.” (`AUDIT_REPORT_021_Sears_CadenceExpectations_2018.md:153`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “Cadential-progression evidence read off each L2 reading” (`cowork_derived_specification_l3_2026_11_08.md:417`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-62 — Represent chord containment in the vocabulary and transitions

- Drafts: `AUDIT_REPORT_022_Humphrey_Bello_ACEInsights_2015.md`, draft 1.
- Research: “must be natively supported in transition cost matrices.” (`AUDIT_REPORT_022_Humphrey_Bello_ACEInsights_2015.md:159`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “Progression: a term on the pair of adjacent chords *read as degrees in their tonalities*” (`cowork_derived_specification_l2_2026_10_10.md:1407`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-63 — Upstream per-voice elaboration detector as a pipeline rival

- Drafts: `AUDIT_REPORT_023_Ju_NCT_DNN_2017.md`, draft 1.
- Research: “an upstream NCT classifier can achieve $>86\%$ precision with minimal compute (2-layer MLP on 42 input features)” (`AUDIT_REPORT_023_Ju_NCT_DNN_2017.md:74`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “The assignments are part of the one decision.” (`cowork_derived_specification_l2_2026_10_10.md:998`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-64 — Defer conflicted early note-role assignments until a chord is chosen

- Drafts: `AUDIT_REPORT_038_Illescas_Rizo_Inesta_2007.md`, draft 1.
- Research: “A hybrid elaboration detector that defers conflicted NCT assignments to post-harmonic resolution” (`AUDIT_REPORT_038_Illescas_Rizo_Inesta_2007.md:88`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “The assignments are part of the one decision.” (`cowork_derived_specification_l2_2026_10_10.md:998`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-65 — Compare a harmony-only section detector

- Drafts: `AUDIT_REPORT_039_Lazzari_2022.md`, draft 1; `reading_pass/extracts/lazzari_2023_pitchclass2vec_symbolic_music_structure_segmentation_chord.md`, draft 1.
- Research: “large-scale formal structure is substantially recoverable from harmonic progressions alone.” (`AUDIT_REPORT_039_Lazzari_2022.md:56`).
- Versions: At `reading_pass/extracts/lazzari_2023_pitchclass2vec_symbolic_music_structure_segmentation_chord.md:11`, Its independence from chosen chord labels is the precondition to test.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “where the tonality changes and how far, across the candidate boundary.” (`cowork_derived_specification_l3_2026_11_08.md:875`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-66 — Use a first pass to prune the chord vocabulary

- Drafts: `AUDIT_REPORT_045_Ni_et_al_2012.md`, draft 1.
- Research: “an unconstrained chord search space can be safely pruned using an inexpensive first pass without degrading accuracy.” (`AUDIT_REPORT_045_Ni_et_al_2012.md:82`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “The search is exact, or it prunes only by a bound that provably cannot discard a reading” (`cowork_derived_specification_l2_2026_10_10.md:1495`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-67 — Separate forward and backward attention for symbolic chord evidence

- Drafts: `AUDIT_REPORT_066_Jonggwon_Park_2019_BiDirectional_Transformer_Chord_Recognition.md`, draft 1.
- Research: “This is evidence for adopting transformer encoders in symbolic L2 chains” (`AUDIT_REPORT_066_Jonggwon_Park_2019_BiDirectional_Transformer_Chord_Recognition.md:161`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “The candidate score carries three families of terms relating the four fields across spans.” (`cowork_derived_specification_l2_2026_10_10.md:1404`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-68 — Compare attention-based boundaries with explicit span enumeration

- Drafts: `AUDIT_REPORT_066_Jonggwon_Park_2019_BiDirectional_Transformer_Chord_Recognition.md`, draft 2.
- Research: “an alternative segmentation mechanism to explicit span enumeration in semi-CRFs.” (`AUDIT_REPORT_066_Jonggwon_Park_2019_BiDirectional_Transformer_Chord_Recognition.md:162`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “Rivals that differ only in where a boundary falls are carried as rivals, with their mass,” (`cowork_derived_specification_l2_2026_10_10.md:660`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-69 — Preserve melodic boundary alternatives independently of harmonic changes

- Drafts: `PHASE6_WORKED_CHECK_MELODIC_PHRASE_AND_HARMONIC_SPANS_2026_12_02.md`, draft 1.
- Research: “Two voices can have different phrase boundaries inside one harmonic span.” (`PHASE6_WORKED_CHECK_MELODIC_PHRASE_AND_HARMONIC_SPANS_2026_12_02.md:20`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “axis's, and L3 reads no fact of the axis in this specification” (`cowork_derived_specification_voice_leading_axis_2026_12_02.md:618`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-70 — Use activation as tonal evidence before the tonic appears

- Drafts: `reading_pass/cross_checks/bharucha-1987-musact.md`, draft 1.
- Research: “A reading can consider a key before its tonic chord arrives.” (`reading_pass/cross_checks/bharucha-1987-musact.md:3`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “The tonality terms read the chords the reading proposes” (`cowork_derived_specification_l2_2026_10_10.md:849`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-71 — Bound top-reading search separately from passage mass

- Drafts: `reading_pass/cross_checks/bonafonte-research-145.md`, draft 1.
- Research: “The proof alone does not license its use for P2 ranking, tie enumeration or preserving alternative witnesses.” (`reading_pass/cross_checks/bonafonte-research-145.md:3`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “The candidate score is normalised over whole readings: the masses of all readings of the” (`cowork_derived_specification_l2_2026_10_10.md:1470`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-72 — Retain a rendition-specific reading when its pitch content diverges

- Drafts: `reading_pass/cross_checks/castellano-bharucha-krumhansl-1984.md`, draft 1.
- Research: “preserve a rendition-specific reading when its pitches diverge from the scale suggested by repertoire knowledge.” (`reading_pass/cross_checks/castellano-bharucha-krumhansl-1984.md:3`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “never constrains them.” (`cowork_derived_specification_l2_2026_10_10.md:698`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-73 — Allow structural links only when grounded in successive occurrences

- Drafts: `reading_pass/cross_checks/finkensiep-2021-2023-proto-voice-and-l2-11.md`, draft 1.
- Research: “A structural analysis could propose a link if it identifies exact successive sounding occurrences in a plausible voice.” (`reading_pass/cross_checks/finkensiep-2021-2023-proto-voice-and-l2-11.md:21`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “The axis takes the notated voice as its line and infers no line the notation does not mark.” (`cowork_derived_specification_voice_leading_axis_2026_12_02.md:166`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-74 — Test a shared rhythmic grammar over rival chord sequences

- Drafts: `reading_pass/cross_checks/harasim-odonnell-rohrmeier-2019-focused-source-recheck.md`, draft 1.
- Research: “An extension could let a shared rhythmic and structural analysis influence which chord sequence is preferred.” (`reading_pass/cross_checks/harasim-odonnell-rohrmeier-2019-focused-source-recheck.md:19`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “The dependency is one-way: L3 reads L2.” (`cowork_derived_specification_l2_2026_10_10.md:2115`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-75 — Preserve compatible voice readings before assessing note roles

- Drafts: `reading_pass/cross_checks/karystinaios-2023-voice-link-alternatives-source-recheck.md`, draft 1.
- Research: “retain several mutually compatible voice readings before harmonic adjudication.” (`reading_pass/cross_checks/karystinaios-2023-voice-link-alternatives-source-recheck.md:17`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “The axis takes the notated voice as its line and infers no line the notation does not mark.” (`cowork_derived_specification_voice_leading_axis_2026_12_02.md:166`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-76 — Retain several meter and phase pairs from PRIMA

- Drafts: `reading_pass/cross_checks/prima-and-jiang-2022-metrical-proposals-source-recheck.md`, draft 1.
- Research: “Keeping multiple scored pairs for later adjudication would be a project adaptation of the pair model.” (`reading_pass/cross_checks/prima-and-jiang-2022-metrical-proposals-source-recheck.md:7`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “as L1 publishes them.” (`cowork_derived_specification_l2_2026_10_10.md:563`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-77 — Test higher-level groupings under each admitted downbeat grid

- Drafts: `reading_pass/cross_checks/prima-and-jiang-2022-metrical-proposals-source-recheck.md`, draft 2.
- Research: “It could be evaluated under each admitted downbeat grid if the route were extended to hypermeter.” (`reading_pass/cross_checks/prima-and-jiang-2022-metrical-proposals-source-recheck.md:22`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “No metric level forbids a boundary.” (`cowork_derived_specification_l2_2026_10_10.md:562`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-78 — Compare three treatments of linked tones in root scoring

- Drafts: `reading_pass/cross_checks/sapp-2007-focused-source-recheck.md`, draft 1.
- Research: “remove their contribution, transfer their weight to the attachment tone, or scale their own contribution.” (`reading_pass/cross_checks/sapp-2007-focused-source-recheck.md:19`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “tones, elaborations and the absence of chord members each contribute. The coverage part is a cost,” (`cowork_derived_specification_l2_2026_10_10.md:1339`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-79 — Keep unsmoothed tonal estimates beside the smoothed track

- Drafts: `reading_pass/cross_checks/shmulevich-yli-harja-2000.md`, draft 1.
- Research: “Preserve the unsmoothed estimates as evidence.” (`reading_pass/cross_checks/shmulevich-yli-harja-2000.md:3`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “The tonality terms read the chords the reading proposes” (`cowork_derived_specification_l2_2026_10_10.md:849`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-80 — Keep remote context and the immediate predecessor separately inspectable

- Drafts: `reading_pass/cross_checks/tillmann-1998-148.md`, draft 1.
- Research: “Keep earlier tonal context and the immediate predecessor available as distinct evidence.” (`reading_pass/cross_checks/tillmann-1998-148.md:3`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “Progression: a term on the pair of adjacent chords” (`cowork_derived_specification_l2_2026_10_10.md:1407`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-81 — Retain an unreduced chord sequence alongside the reduced sequence

- Drafts: `reading_pass/cross_checks/white-2015-corpus-sensitive-tonal-analysis.md`, draft 1; `reading_pass/extracts/de-haas-robine-hanna-veltkamp-wiering-2011-cmmr-chord-sequence-similarity-assessment.md`, draft 1; `reading_pass/extracts/white-2015-corpus-sensitive-tonal-analysis.md`, draft 1.
- Research: “Keeping an unreduced alternative is a project proposal.” (`reading_pass/cross_checks/white-2015-corpus-sensitive-tonal-analysis.md:3`).
- Versions: At `reading_pass/extracts/de-haas-robine-hanna-veltkamp-wiering-2011-cmmr-chord-sequence-similarity-assessment.md:5`, Here the consuming task is retrieval. At `reading_pass/extracts/white-2015-corpus-sensitive-tonal-analysis.md:13`, Both preserve unreduced alternatives when reducing the chord alphabet.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “Rivals that differ only in where a boundary falls are carried as rivals, with their mass,” (`cowork_derived_specification_l2_2026_10_10.md:660`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-82 — Compare boundary-conditioned encoding with joint segmentation

- Drafts: `AUDIT_REPORT_037_BACHI_2026.md`, draft 1; `AUDIT_REPORT_049_Bachi_2026.md`, draft 1.
- Research: “Boundaries supervised separately and injected as encoder conditioning.” (`AUDIT_REPORT_037_BACHI_2026.md:52`).
- Versions: At `AUDIT_REPORT_049_Bachi_2026.md:31`, Both nominate BACHI as the boundary-conditioned comparator.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “where the boundaries fall is decided together” (`cowork_derived_specification_l2_2026_10_10.md:541`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-83 — Add chord context to a geometric key-boundary comparator

- Drafts: `AUDIT_REPORT_047_Chew_2002.md`, draft 1.
- Research: “consider extending with chord context for richer coupling.” (`AUDIT_REPORT_047_Chew_2002.md:32`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “The tonality terms read the chords the reading proposes” (`cowork_derived_specification_l2_2026_10_10.md:849`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-84 — Use a continuous major–minor score as optional evidence

- Drafts: `AUDIT_REPORT_048_Eerola_Schutz_2025.md`, draft 1.
- Research: “Incorporate the continuous major‑minorness scalar as an optional feature for mode‑aware analysis pipelines.” (`AUDIT_REPORT_048_Eerola_Schutz_2025.md:31`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “in two modes, major and composite minor.” (`cowork_derived_specification_l2_2026_10_10.md:333`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-85 — Length weighting for rhythmic and pitch-pattern matches

- Drafts: `AUDIT_REPORT_050_Hamanaka_Hirata_Tojo_2007.md`, draft 2.
- Research: “micro-parallelisms (e.g. 2-note figures) overwhelm macro-phrase boundaries.” (`AUDIT_REPORT_050_Hamanaka_Hirata_Tojo_2007.md:125`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “which one infers best is measured” (`cowork_derived_specification_l3_2026_11_08.md:1519`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-86 — Keep graded melodic proposals when comparing harmonic boundaries

- Drafts: `reading_pass/extracts/000294-dec01-assessment.md`, draft 1.
- Research: “Preserve graded melodic proposals when comparing them with harmonic boundaries.” (`reading_pass/extracts/000294-dec01-assessment.md:5`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “That primitive's strength profile is a local-change profile computed **per eligible voice**” (`cowork_derived_specification_voice_leading_axis_2026_12_02.md:622`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-87 — Supply melodic prominence without committing to voice links

- Drafts: `reading_pass/extracts/1906.10547v1-dec01-assessment.md`, draft 1.
- Research: “The method is a feature supplier for melodic prominence, with different output from voice separation.” (`reading_pass/extracts/1906.10547v1-dec01-assessment.md:5`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “which line carries the melody” (`cowork_derived_specification_voice_leading_axis_2026_12_02.md:310`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-88 — Test melodic surprise as a proposal without a forced chord boundary

- Drafts: `reading_pass/extracts/bassan_2022_unsupervised_symbolic_music_segmentation_ensemble_temporal.md`, draft 1.
- Research: “Could melodic surprise propose a boundary without forcing a change in harmony?” (`reading_pass/extracts/bassan_2022_unsupervised_symbolic_music_segmentation_ensemble_temporal.md:11`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “Cadential-progression evidence read off each L2 reading” (`cowork_derived_specification_l3_2026_11_08.md:417`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-89 — Separate position relative to a cadence from chord function

- Drafts: `reading_pass/extracts/bigand-pineau-1997-expectancy.md`, draft 1.
- Research: “For the map, distinguish proposed key, inferred function and position relative to the cadence.” (`reading_pass/extracts/bigand-pineau-1997-expectancy.md:7`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “A cadence is published only at a phrase end L3 has decided” (`cowork_derived_specification_l3_2026_11_08.md:603`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-90 — Use tonal step distance to explain similarities among retained readings

- Drafts: `reading_pass/extracts/de-haas-veltkamp-wiering-2008-tonal-pitch-step-distance.md`, draft 1.
- Research: “For L2-08 this supports an optional description of related readings.” (`reading_pass/extracts/de-haas-veltkamp-wiering-2008-tonal-pitch-step-distance.md:3`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “a cost for a tonality change, graded by the distance between” (`cowork_derived_specification_l2_2026_10_10.md:1405`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-91 — Run repetition-based form proposals under each harmonic candidate

- Drafts: `reading_pass/extracts/dehaas_2013_structural_segmentation_music_based_repeated_harmonies.md`, draft 1.
- Research: “Can repetition propose structure under each harmonic candidate without assuming a single chord transcription?” (`reading_pass/extracts/dehaas_2013_structural_segmentation_music_based_repeated_harmonies.md:11`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “The dependency is one-way: L3 reads L2.” (`cowork_derived_specification_l2_2026_10_10.md:2115`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-92 — Use phrase-final predictions without requiring chord changes

- Drafts: `reading_pass/extracts/entropy-27-00460-dec01-assessment.md`, draft 1.
- Research: “Candidate phrase evidence can be reused without equating a phrase ending with a chord change.” (`reading_pass/extracts/entropy-27-00460-dec01-assessment.md:5`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “The dependency is one-way: L3 reads L2.” (`cowork_derived_specification_l2_2026_10_10.md:2115`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-93 — Test learned dependency arcs with uncertain chord labels and boundaries

- Drafts: `reading_pass/extracts/foscarin_2023_predicting_music_hierarchies_graph_based_neural.md`, draft 1.
- Research: “Check what can transfer to joint inference when chord and boundary interpretation are themselves uncertain.” (`reading_pass/extracts/foscarin_2023_predicting_music_hierarchies_graph_based_neural.md:11`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “The dependency is one-way: L3 reads L2.” (`cowork_derived_specification_l2_2026_10_10.md:2115`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-94 — Explain partial matches between alternatives with musical factors

- Drafts: `reading_pass/extracts/hanna-robine-rocher-2009.md`, draft 1.
- Research: “For L2-08, keep the musical reason for a partial match visible.” (`reading_pass/extracts/hanna-robine-rocher-2009.md:5`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “Progression: a term on the pair of adjacent chords” (`cowork_derived_specification_l2_2026_10_10.md:1407`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-95 — Preserve spelled tendency and voice resolution in enharmonic pivots

- Drafts: `reading_pass/extracts/igoa-analisis-musical-i.md`, draft 3.
- Research: “An appropriate comparison retains sounding pitches, notated spelling, interpretation in each region and available resolution separately.” (`reading_pass/extracts/igoa-analisis-musical-i.md:31`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “are admitted, and both are carried as rivals with their mass.” (`cowork_derived_specification_l2_2026_10_10.md:766`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-96 — Carry a shared annotation convention across successive chord choices

- Drafts: `reading_pass/extracts/ju-2021-ambiguity-chord-labelling.md`, draft 2.
- Research: “If successive choices must follow the same analytical convention, their connection needs to be carried forward explicitly.” (`reading_pass/extracts/ju-2021-ambiguity-chord-labelling.md:7`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “The candidate score is normalised over whole readings” (`cowork_derived_specification_l2_2026_10_10.md:1470`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-97 — Use voice-conditioned interval profiles for tonal evidence

- Drafts: `reading_pass/extracts/madsen-widmer-2007.md`, draft 1.
- Research: “For the map this is a candidate source of evidence when voice succession is known.” (`reading_pass/extracts/madsen-widmer-2007.md:9`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “The tonality terms read the chords the reading proposes” (`cowork_derived_specification_l2_2026_10_10.md:849`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-98 — Retain unresolved out-of-vocabulary readings beside reconstructions

- Drafts: `reading_pass/extracts/napoles-lopez-2023-phd-harmonic-analysis.md`, draft 1.
- Research: “Preserving an out-of-vocabulary reading as unresolved alongside a reconstructed reading is a project alternative.” (`reading_pass/extracts/napoles-lopez-2023-phd-harmonic-analysis.md:15`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “Open** on whether the vocabulary is complete” (`cowork_derived_specification_l2_2026_10_10.md:248`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-99 — Retain source part identities in multipart melodic alignments

- Drafts: `reading_pass/extracts/pardo-sanghi-2005-polyphonic-alignment.md`, draft 1.
- Research: “Keep the source part of each matched note if borrowing this idea for comparison or explanation.” (`reading_pass/extracts/pardo-sanghi-2005-polyphonic-alignment.md:5`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “L1 publishes a restatement relation over the notes; its similarity measure is measured” (`cowork_derived_specification_l3_2026_11_08.md:1512`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-100 — Check structural-position priors on French sarabandes

- Drafts: `reading_pass/extracts/ponsford-wiggins-mellish-1999-harmonic-movement.md`, draft 1.
- Research: “a source for a style-specific expectation about what chords tend to follow one another in a given position.” (`reading_pass/extracts/ponsford-wiggins-mellish-1999-harmonic-movement.md:7`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “Progression: a term on the pair of adjacent chords” (`cowork_derived_specification_l2_2026_10_10.md:1407`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-101 — Test pairs of onset-defined harmonic states as tonal evidence

- Drafts: `reading_pass/extracts/quinn2010-research-274.md`, draft 1.
- Research: “A competing representation for L2-02, with chorale-specific evidence.” (`reading_pass/extracts/quinn2010-research-274.md:5`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “The tonality terms read the chords the reading proposes” (`cowork_derived_specification_l2_2026_10_10.md:849`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-102 — Keep alternate roles for harmony bypassed by a cadential pattern

- Drafts: `reading_pass/extracts/sears-widmer-2021-jmm-voice-leading-skipgrams.md`, draft 1.
- Research: “Keep an alternative interpretation when the intervening harmony could itself be structurally significant.” (`reading_pass/extracts/sears-widmer-2021-jmm-voice-leading-skipgrams.md:9`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “Cadential-progression evidence read off each L2 reading” (`cowork_derived_specification_l3_2026_11_08.md:417`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-103 — Compare a learned mode count with a fixed vocabulary

- Drafts: `reading_pass/extracts/uehara-2024-automatic-mode-recognition-harmonic-analysis.md`, draft 1.
- Research: “mode-number flexibility and differing key/chord time scales are valuable hypotheses” (`reading_pass/extracts/uehara-2024-automatic-mode-recognition-harmonic-analysis.md:24`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “in two modes, major and composite minor.” (`cowork_derived_specification_l2_2026_10_10.md:333`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-104 — Chord-aware modal features

- Drafts: `AUDIT_REPORT_056_NavarroCaceres_2024.md`, draft 2.
- Research: “consider extending with chord‑aware features for richer coupling.” (`AUDIT_REPORT_056_NavarroCaceres_2024.md:30`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Alternative path or building block. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “in two modes, major and composite minor.” (`cowork_derived_specification_l2_2026_10_10.md:333`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-105 — Dependency-tree output over harmonic readings

- Drafts: `CATALOG_ENHANCEMENT_FRAMEWORK.md`, draft 10.
- Research: “**Output Contract:** Projective or non-projective dependency tree $\mathcal{T} = (\mathcal{V}_{\mathcal{Y}}, \mathcal{E}_{head})$ where each chord node points to its structural head or cadential resolution.” (`CATALOG_ENHANCEMENT_FRAMEWORK.md:172`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Candidate answer. attached to the named open question.
- Project evidence: “Does the framework commit to a hierarchical reading of harmony?” (`FRAMEWORK.md:1085`).

## N-106 — Replace rigid unweighted grammars with weighted alternatives

- Drafts: `CATALOG_ENHANCEMENT_FRAMEWORK.md`, draft 11.
- Research: “**Constitutional Lesson:** Never deploy rigid unweighted CFG parsers for music surface analysis. Grammars must be probabilistic (PCFGs) with neural span scorers, or replaced by Eisner-style dependency decoders.” (`CATALOG_ENHANCEMENT_FRAMEWORK.md:220`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Candidate answer. attached to the named open question.
- Project evidence: “NONE CHOSEN — underived: open, and deliberately not foreclosed.” (`FRAMEWORK.md:1086`).

## N-107 — Restrict tree-reduction distance to structural use

- Drafts: `CATALOG_ENHANCEMENT_FRAMEWORK.md`, draft 14; `AUDIT_REPORT_052_Tojo_Hirata_2013_2016_Tree_Distance.md`, draft 1.
- Research: “**Constitutional Lesson:** Tree grammars are powerful downstream structural skeleton verifiers and cadence hierarchical models, but must **never** be used as front-line chord classification metrics.” (`CATALOG_ENHANCEMENT_FRAMEWORK.md:240`).
- Versions: At `AUDIT_REPORT_052_Tojo_Hirata_2013_2016_Tree_Distance.md:107`, Both restrict tree-reduction distance as a primary chord score. The audit specifically concerns pitch-blind distance.
- Placement: the product's inference · Candidate answer. attached to the named open question.
- Project evidence: “Does the framework commit to a hierarchical reading of harmony?” (`FRAMEWORK.md:1085`).

## N-108 — Test a tonic-substitute reading of VI after a minor dominant

- Drafts: `reading_pass/extracts/igoa-functional-harmony-2017-2023.md`, draft 2.
- Research: “This gives a named, conditional preference for a particular succession.” (`reading_pass/extracts/igoa-functional-harmony-2017-2023.md:22`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · Candidate answer. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “the cadential progressions that confirm a tonality.” (`cowork_derived_specification_l2_2026_10_10.md:1408`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-109 — Analyst control over whether bass motion segments harmony

- Drafts: `AUDIT_REPORT_024_Koops_AnnotatorSubjectivity_2017.md`, draft 2.
- Research: “allowing the user/analyst to toggle whether melodic bass lines trigger new harmonic events or are treated as contrapuntal elaborations.” (`AUDIT_REPORT_024_Koops_AnnotatorSubjectivity_2017.md:113`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · New question. beside L2-S28 and the boundary comparison.
- Project evidence: “span's structural bass, which is not necessarily the lowest pitch sounding at the span's first slice.” (`cowork_derived_specification_l2_2026_10_10.md:1169`).

## N-110 — Soprano scale-degree reinterpretation across a modulation

- Drafts: `AUDIT_REPORT_034_deClercq_2015.md`, draft 1.
- Research: “The specification should cite this paper for DP-E's empirical grounding and note the melodic covariate.” (`AUDIT_REPORT_034_deClercq_2015.md:81`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · New question. beside L2-S34 and the melodic analysis interface.
- Project evidence: “a cost for a tonality change, graded by the distance between” (`cowork_derived_specification_l2_2026_10_10.md:1405`).

## N-111 — Expose the melodic unit and final in modal evidence

- Drafts: `reading_pass/extracts/cornelissen_2020_mode_classification_natural_units_plainchant.md`, draft 1.
- Research: “Check whether mode evidence should explicitly expose melodic unit and final rather than reuse major/minor assumptions.” (`reading_pass/extracts/cornelissen_2020_mode_classification_natural_units_plainchant.md:11`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the product's inference · New question. Beside the named method in the owning specification and on the measurement list.
- Project evidence: “in two modes, major and composite minor.” (`cowork_derived_specification_l2_2026_10_10.md:333`). The placement procedure permits the product route at line 20 (“parallel methods are not forbidden”).

## N-112 — Specify rāga evidence before translating mode concepts

- Drafts: `reading_pass/extracts/jairazbhoy_1971_rags_of_north_indian_music_faber_lokvirsa_reprint.md`, draft 1.
- Research: “Determine which features are needed for an explicit rāga analysis and which transfer to the current project.” (`reading_pass/extracts/jairazbhoy_1971_rags_of_north_indian_music_faber_lokvirsa_reprint.md:11`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the separate workflow · New question. method comparison beside L2-S6.
- Project evidence: “in two modes, major and composite minor.” (`cowork_derived_specification_l2_2026_10_10.md:333`).

## N-113 — Declare whether a musical ending can cycle back into the opening

- Drafts: `reading_pass/extracts/mouton-pachet-1995.md`, draft 1.
- Research: “making assumptions about repetition and tonal closure explicit.” (`reading_pass/extracts/mouton-pachet-1995.md:5`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: the separate workflow · New question. method comparison beside L2-S18.
- Project evidence: “candidate score over the whole sequence, not by a rule.” (`cowork_derived_specification_l2_2026_10_10.md:767`).

## N-114 — Five-axis evidence rubric and catalogue scoring

- Drafts: `CATALOG_ENHANCEMENT_FRAMEWORK.md`, draft 1.
- Research: “Every external tool, pretrained model, and theoretical algorithm cataloged by Antigravity is evaluated across five empirical axes. Each axis is scored from **0 (Fails / Unsubstantiated)** to **1 (Fully Satisfied / Rigorously Proven)**, yielding an aggregate Empirical Rigor Score” (`CATALOG_ENHANCEMENT_FRAMEWORK.md:35`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: No statement found using the exact search phrase “Five-axis evidence rubric and catalogue scoring”.

## N-115 — Claimed linear runtime from retained spans

- Drafts: `CATALOG_ENHANCEMENT_FRAMEWORK.md`, draft 5; `PHASE6_WIDER_DECISION_PRESERVATION_AUDIT_2026_11_26.md`, draft 2.
- Research: “A linear-time filter pass and exact decoding on retained spans do not prove linear total runtime or preservation of the unfiltered optimum.” (`PHASE6_WIDER_DECISION_PRESERVATION_AUDIT_2026_11_26.md:22`).
- Versions: The November 26 wider decision audit at `PHASE6_WIDER_DECISION_PRESERVATION_AUDIT_2026_11_26.md:22` rejects the earlier runtime inference. A small retained fraction may still grow quadratically.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “input length for a fixed maximum span length” (`cowork_derived_specification_l2_2026_10_10.md:1503`).

## N-116 — Use the annotation ceiling to interpret residual errors

- Drafts: `GOVERNING_PRINCIPLES_INVENTORY.md`, draft 2; `SOFTWARE_AND_BENCHMARK_REGISTRY.md`, draft 4.
- Research: “no precision percentage or residual error rate can be proven to reflect algorithmic deficiency rather than natural human annotation variance.” (`GOVERNING_PRINCIPLES_INVENTORY.md:286`).
- Versions: At `SOFTWARE_AND_BENCHMARK_REGISTRY.md:134`, The register supplies numerical candidates for the same agreement-ceiling check, with population and annotation scope requiring verification.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “The ground-truth ceiling is unmeasured for this repertoire, and it gates.” (`FRAMEWORK.md:1197`).

## N-117 — Compare recursive grammar with semi-Markov sequence decoding

- Drafts: `GOVERNING_PRINCIPLES_INVENTORY.md`, draft 4.
- Research: “Requires an empirical evaluation on whether recursive grammar/tree modeling provides measurable advantages over semi-Markov flat sequence decoding on this repertoire.” (`GOVERNING_PRINCIPLES_INVENTORY.md:298`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6, with a pointer at DP-O.
- Project evidence: “tree model beating a matched-capacity sequence model on this repertoire's ground truth” (`FRAMEWORK.md:1094`).

## N-118 — Validate the scale for downstream contradiction comparisons

- Drafts: `GOVERNING_PRINCIPLES_INVENTORY.md`, draft 5.
- Research: “a common calibration scale must be formally defined and validated to satisfy Constraint C-6.” (`GOVERNING_PRINCIPLES_INVENTORY.md:299`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6, with a pointer at R-3.
- Project evidence: “numeric comparison until the scales are declared.” (`FRAMEWORK.md:1208`).

## N-119 — Count shared annotation groups and experiments once

- Drafts: `JU_2021_CITATION_AND_ACQUISITION_RECONCILIATION_2026_11_28.md`, draft 1; `RESEARCH_PAPER_INTAKE_2026_11_27_AFTERNOON.md`, draft 6.
- Research: “Do not count reports and journal versions as independent annotator groups.” (`JU_2021_CITATION_AND_ACQUISITION_RECONCILIATION_2026_11_28.md:9`).
- Versions: At `RESEARCH_PAPER_INTAKE_2026_11_27_AFTERNOON.md:90`, Both require counting a shared experiment or annotation group once across publications.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6. Record study identity, annotator-group identity and publication relationship before using several reports as independent agreement estimates.
- Project evidence: “The ground-truth ceiling is unmeasured for this repertoire, and it gates.” (`FRAMEWORK.md:1197`).

## N-120 — Report agreement and coverage under the same frozen mapping

- Drafts: `PHASE6_COMMON_HARMONY_FUNCTION_SEAM_ONTOLOGY_AND_MAPPING_2026_11_19.md`, draft 4.
- Research: “For alternatives/contested cases, report strict-source agreement and permissible-set coverage separately.” (`PHASE6_COMMON_HARMONY_FUNCTION_SEAM_ONTOLOGY_AND_MAPPING_2026_11_19.md:125`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6, with a pointer beside OQ-L2-1.
- Project evidence: “list every annotated reading the admission rule does not reach.” (`cowork_derived_specification_l2_2026_10_10.md:2174`).

## N-121 — Separate independently variable analytical responsibilities

- Drafts: `PHASE6_COMPONENT_ENCAPSULATION_AND_INDEPENDENT_TESTING_2026_11_20.md`, draft 1.
- Research: “Credible alternatives can occupy one part while holding the other part fixed.” (`PHASE6_COMPONENT_ENCAPSULATION_AND_INDEPENDENT_TESTING_2026_11_20.md:15`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 as a method for identifying the units to vary or test. For a proposed split, identify the observable result and the upstream inputs held fixed.
- Project evidence: “a means of computing a decision, never a decision.” (`FRAMEWORK.md:899`).

## N-122 — Test a responsibility with controlled inputs and test the complete interaction separately

- Drafts: `PHASE6_COMPONENT_ENCAPSULATION_AND_INDEPENDENT_TESTING_2026_11_20.md`, draft 2.
- Research: “An atom may be tested conditionally by supplying controlled valid inputs from its dependencies; a complete method still needs integration tests for the interactions among atoms.” (`PHASE6_COMPONENT_ENCAPSULATION_AND_INDEPENDENT_TESTING_2026_11_20.md:9`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 for matched tests of dependents and interactions.
- Project evidence: No statement found using the exact search phrase “Test a responsibility with controlled inputs and test the complete interaction separately”.

## N-123 — Constructed-score suite for specification and regression

- Drafts: `PHASE6_CONSTRUCTED_DIAGNOSTIC_SUITE_POLICY_2026_11_20.md`, draft 1.
- Research: “Constructed cases can demonstrate that a proposed method has a defined response to a designed musical situation.” (`PHASE6_CONSTRUCTED_DIAGNOSTIC_SUITE_POLICY_2026_11_20.md:18`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 as a test-design protocol. Record cases separately from independently annotated benchmarks.
- Project evidence: No statement found using the exact search phrase “Constructed-score suite for specification and regression”.

## N-124 — Ambiguous meter and harmonic-boundary cases with uncoupled controls

- Drafts: `PHASE6_CONSTRUCTED_DIAGNOSTIC_SUITE_POLICY_2026_11_20.md`, draft 2.
- Research: “Create cases in which two metrical phase or strength accounts are plausible and the resulting harmonic-boundary account differs.” (`PHASE6_CONSTRUCTED_DIAGNOSTIC_SUITE_POLICY_2026_11_20.md:42`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the P-M0 comparison.
- Project evidence: “Nothing L1 publishes depends on anything L2 decides.” (`cowork_derived_specification_l0_l1_2026_09_03.md:1611`).

## N-125 — Match output vocabulary, support and supervision in a neural span comparison

- Drafts: `PHASE6_DEFERRED_PATH_NORMALIZATION_2026_11_19.md`, draft 1; `PHASE6_PN0_A1_PRIMARY_CONFIGURATION_2026_11_19.md`, draft 2.
- Research: “P-A0/P-N0 are segmental competitors only if their output ontologies, candidate support, and supervision are made identical.” (`PHASE6_DEFERRED_PATH_NORMALIZATION_2026_11_19.md:30`).
- Versions: At `PHASE6_PN0_A1_PRIMARY_CONFIGURATION_2026_11_19.md:32`, This configuration fixes the shared support and names neural scoring as the remaining difference.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the P-N0 comparison.
- Project evidence: No statement found using the exact search phrase “Match output vocabulary, support and supervision in a neural span comparison”.

## N-126 — Evaluate graph features independently of the graph route

- Drafts: `PHASE6_DEFERRED_PATH_NORMALIZATION_2026_11_19.md`, draft 2; `PHASE6_PROSPECTIVE_PATH_CARDS_2026_11_19.md`, draft 2.
- Research: “P-GNN0 may supply features to another path only as a declared auxiliary ablation.” (`PHASE6_DEFERRED_PATH_NORMALIZATION_2026_11_19.md:31`).
- Versions: At `PHASE6_PROSPECTIVE_PATH_CARDS_2026_11_19.md:99`, P-N0 and P-X0 are specific host routes for the feature-only ablation.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the graph-feature comparison.
- Project evidence: No statement found using the exact search phrase “Evaluate graph features independently of the graph route”.

## N-127 — Hold evidence and context fixed in a raw-score grammar comparison

- Drafts: `PHASE6_L213_RAW_SCORE_SONORITY_KEY_PROPOSAL_ADAPTER_2026_11_19.md`, draft 2; `PHASE6_WIDER_DECISION_PRESERVATION_AUDIT_2026_11_26.md`, draft 3; `AUDIT_REPORT_007_GranrothWilding_2013_PhD.md`, draft 2.
- Research: “a P-A0 or P-N0 comparison may share candidate support only through a named ablation, never by giving P-G0 privileged labels; and” (`PHASE6_L213_RAW_SCORE_SONORITY_KEY_PROPOSAL_ADAPTER_2026_11_19.md:129`).
- Versions: At `PHASE6_WIDER_DECISION_PRESERVATION_AUDIT_2026_11_26.md:14`, The same matched grammar experiment gains jazz substitution and modulation stress cases. At `AUDIT_REPORT_007_GranrothWilding_2013_PhD.md:132`, Both test a grammar over ambiguous matched proposals and distinguish parser effects from those of upstream segmentation.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 for a future P-G0 comparison.
- Project evidence: No statement found using the exact search phrase “Hold evidence and context fixed in a raw-score grammar comparison”.

## N-128 — Measure a second-group cue against complete local-key readings

- Drafts: `PHASE6_L2_18_PHRASE_AND_FORM_CUE_REVIEW_2026_12_02.md`, draft 2; `PHASE6_PJ0_BEETHOVEN_FORM_ANNOTATION_CHECK_2026_12_02.md`, draft 1.
- Research: “Measure musical duration, so dividing a sustained harmony into extra chord labels gives no advantage.” (`PHASE6_L2_18_PHRASE_AND_FORM_CUE_REVIEW_2026_12_02.md:28`).
- Versions: At `PHASE6_PJ0_BEETHOVEN_FORM_ANNOTATION_CHECK_2026_12_02.md:22`, The same fixed-form intervention is evaluated with identical harmonic inference and disclosed provenance.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the fixed-form comparison for L2-18.
- Project evidence: “The dependency is one-way: L3 reads L2.” (`cowork_derived_specification_l2_2026_10_10.md:2115`).

## N-129 — Separate supplied-form sensitivity from notation-derived inference

- Drafts: `PHASE6_L2_18_PHRASE_AND_FORM_CUE_REVIEW_2026_12_02.md`, draft 4.
- Research: “With unknown provenance, a supplied cue can illustrate how the result depends on an assumption. Its effect cannot be credited as fresh score evidence.” (`PHASE6_L2_18_PHRASE_AND_FORM_CUE_REVIEW_2026_12_02.md:9`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with provenance and independence criteria for L2-18.
- Project evidence: “It reads the restatement relation L1 publishes” (`cowork_derived_specification_l3_2026_11_08.md:876`).

## N-130 — Compare duration factors under a frozen supervised regime

- Drafts: `PHASE6_PH0_A1_PRIMARY_CONFIGURATION_2026_11_19.md`, draft 4.
- Research: “The named difference is PH0-A1's explicit two-timescale duration/key factors.” (`PHASE6_PH0_A1_PRIMARY_CONFIGURATION_2026_11_19.md:76`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the P-H0 contrasts.
- Project evidence: “No value is graded on data that helped fit it.” (`cowork_derived_specification_l2_2026_10_10.md:1595`).

## N-131 — Test a duration and latent-role hybrid as a distinct method

- Drafts: `PHASE6_PH0_DURATION_AWARE_HARMONY_SPECIFICATION_2026_11_19.md`, draft 2.
- Research: “A later P-H0 + latent-role hybrid must name L2-11 as a new decisive factor and be compared with role-free/deterministic/latent controls; it is not this path.” (`PHASE6_PH0_DURATION_AWARE_HARMONY_SPECIFICATION_2026_11_19.md:73`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the P-H0 variant.
- Project evidence: “The assignments are part of the one decision.” (`cowork_derived_specification_l2_2026_10_10.md:998`).

## N-132 — Report duration-specific failures alongside the matched route scores

- Drafts: `PHASE6_PH0_DURATION_AWARE_HARMONY_SPECIFICATION_2026_11_19.md`, draft 3.
- Research: “duration-specific failures: passing-tone fragmentation, borrowed-chord/modulation confusion, and long stable spans.” (`PHASE6_PH0_DURATION_AWARE_HARMONY_SPECIFICATION_2026_11_19.md:93`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the duration configuration and held-out comparisons.
- Project evidence: No statement found using the exact search phrase “Report duration-specific failures alongside the matched route scores”.

## N-133 — Compare inferred pivots with fixed-reading explanations and explicit non-support

- Drafts: `PHASE6_PIVOT_CHORDS_AND_PASSAGE_READINGS.md`, draft 3; `PHASE6_HARMONIC_BOUNDARIES_HARANA_AND_MODULAR_SEARCH.md`, draft 2.
- Research: “Options include generating paired tonal roles during passage inference, deriving a pivot explanation from an already ranked passage with sufficient evidence on both sides, or reporting only the individual tonal readings a route can substantiate.” (`PHASE6_PIVOT_CHORDS_AND_PASSAGE_READINGS.md:36`).
- Versions: At `PHASE6_HARMONIC_BOUNDARIES_HARANA_AND_MODULAR_SEARCH.md:27`, Both compare route support for a pivot in a single span against split or separately reported tonal readings.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the pivot comparison.
- Project evidence: “flag stating whether that chord is diatonic in both tonalities.” (`cowork_derived_specification_l3_2026_11_08.md:339`).

## N-134 — Test learned neural candidate generation as a named variant

- Drafts: `PHASE6_PN0_NEURAL_SPAN_READING_SPECIFICATION_2026_11_19.md`, draft 2.
- Research: “A later P-N0 variant may learn proposal/filtering itself, but it is a separate named ablation.” (`PHASE6_PN0_NEURAL_SPAN_READING_SPECIFICATION_2026_11_19.md:64`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 alongside the fixed-support neural comparison.
- Project evidence: “No beam that discards readings on partial” (`cowork_derived_specification_l2_2026_10_10.md:1496`).

## N-135 — Test a neural scorer with separately declared role mechanisms

- Drafts: `PHASE6_PN0_NEURAL_SPAN_READING_SPECIFICATION_2026_11_19.md`, draft 3.
- Research: “A P-N0 + latent-role component is a later hybrid and must be compared against P-X0/R2/R3/R4-style role controls, not folded into this path.” (`PHASE6_PN0_NEURAL_SPAN_READING_SPECIFICATION_2026_11_19.md:78`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the proposed neural hybrid.
- Project evidence: No statement found using the exact search phrase “Test a neural scorer with separately declared role mechanisms”.

## N-136 — Report functional and search endpoints separately from chord-label gains

- Drafts: `PHASE6_PN0_NEURAL_SPAN_READING_SPECIFICATION_2026_11_19.md`, draft 4.
- Research: “A root/quality gain alone cannot establish a functional-analysis gain.” (`PHASE6_PN0_NEURAL_SPAN_READING_SPECIFICATION_2026_11_19.md:107`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the P-N0 endpoints.
- Project evidence: No statement found using the exact search phrase “Report functional and search endpoints separately from chord-label gains”.

## N-137 — Track harmonic and metrical outcomes separately in the joint route

- Drafts: `PHASE6_PROSPECTIVE_PATH_CARDS_2026_11_19.md`, draft 1; `PHASE6_PM0_METER_HARMONY_FEASIBILITY_AUDIT_2026_11_19.md`, draft 2.
- Research: “Non-circular supervision, fallback for rubato/unmetered material, and separation of meter benefit from harmonic benefit.” (`PHASE6_PROSPECTIVE_PATH_CARDS_2026_11_19.md:71`).
- Versions: At `PHASE6_PM0_METER_HARMONY_FEASIBILITY_AUDIT_2026_11_19.md:89`, This adds baseline-parity conditions to its separate metrical and harmonic endpoints.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the P-M0 comparison.
- Project evidence: “Nothing L1 publishes depends on anything L2 decides.” (`cowork_derived_specification_l0_l1_2026_09_03.md:1611`).

## N-138 — Measure whether structural constraints remove permissible readings

- Drafts: `PHASE6_PROSPECTIVE_PATH_CARDS_2026_11_19.md`, draft 3.
- Research: “a test that checks whether structural constraints discard permissible harmonic readings.” (`PHASE6_PROSPECTIVE_PATH_CARDS_2026_11_19.md:110`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the P-J0 feasibility conditions.
- Project evidence: “The dependency is one-way: L3 reads L2.” (`cowork_derived_specification_l2_2026_10_10.md:2115`).

## N-139 — Compare the transparent root reference on protected failure cases

- Drafts: `PHASE6_PROSPECTIVE_PATH_CARDS_2026_11_19.md`, draft 5; `PHASE6_PT0_TRANSPARENT_ROOT_SPAN_SPECIFICATION_2026_11_19.md`, draft 3.
- Research: “test false boundaries, arpeggiation, NCTs, seams and root/function disagreement against P-A0.” (`PHASE6_PROSPECTIVE_PATH_CARDS_2026_11_19.md:35`).
- Versions: At `PHASE6_PT0_TRANSPARENT_ROOT_SPAN_SPECIFICATION_2026_11_19.md:114`, This specifies comparable fields and lists the unsupported endpoints for the same protected P-T0 comparison.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the P-T0 profile conditions.
- Project evidence: “No chord term decides a chord from the pitch-class content of the span alone.” (`cowork_derived_specification_l2_2026_10_10.md:1253`).

## N-140 — Test a root-and-span candidate supplier for the functional rules

- Drafts: `PHASE6_PT0_PR0_TRANSPARENT_ROUTE_DISTINCTION_2026_11_19.md`, draft 1.
- Research: “It must expose candidate recall and compare against P-R0 without that supplier; it cannot use a P-T0 final answer as privileged input.” (`PHASE6_PT0_PR0_TRANSPARENT_ROUTE_DISTINCTION_2026_11_19.md:36`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the P-R0/P-T0 comparison.
- Project evidence: “list every annotated reading the admission rule does not reach.” (`cowork_derived_specification_l2_2026_10_10.md:2174`).

## N-141 — Protect six bounded-search diagnostics before interpreting C7

- Drafts: `PHASE6_PX0_CANDIDATE_SPECIFICATION_FROZEN_2026_11_23.md`, draft 4.
- Research: “The search implementation must log and preserve six protected diagnostic cases:” (`PHASE6_PX0_CANDIDATE_SPECIFICATION_FROZEN_2026_11_23.md:283`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the C7 diagnostics.
- Project evidence: No statement found using the exact search phrase “Protect six bounded-search diagnostics before interpreting C7”.

## N-142 — Test prior effects separately for harmony, classes and witnesses

- Drafts: `PHASE6_PX0_PROPOSED_METHOD_SPECIFICATION_REVISION_4_DRAFT_2026_11_21.md`, draft 4.
- Research: “A distinct surviving zero-credit family can split a class. Individual witness weights can change.” (`PHASE6_PX0_PROPOSED_METHOD_SPECIFICATION_REVISION_4_DRAFT_2026_11_21.md:295`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the prior-perturbation cases.
- Project evidence: No statement found using the exact search phrase “Test prior effects separately for harmony, classes and witnesses”.

## N-143 — Keep a silent method from collapsing conflicting closure readings

- Drafts: `PHASE6_SELECTION_EQUIVALENCE_AND_BOUNDARY_CASE_2026_11_19.md`, draft 2.
- Research: “A's silence is compatible with both B and C. It cannot make B and C equivalent.” (`PHASE6_SELECTION_EQUIVALENCE_AND_BOUNDARY_CASE_2026_11_19.md:50`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the cross-method equivalence test.
- Project evidence: No statement found using the exact search phrase “Keep a silent method from collapsing conflicting closure readings”.

## N-144 — Require a tied suspension test at both kinds of boundary crop

- Drafts: `PHASE6_SELECTION_EQUIVALENCE_AND_BOUNDARY_CASE_2026_11_19.md`, draft 3.
- Research: “Choose `S` to begin at the boundary or end before the resolution; choose `C` both with and without preparation/resolution.” (`PHASE6_SELECTION_EQUIVALENCE_AND_BOUNDARY_CASE_2026_11_19.md:30`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the P-A0/P-X0 instrument tests.
- Project evidence: “adjacent span reads that adjacent span's candidate reading.” (`cowork_derived_specification_l2_2026_10_10.md:1368`).

## N-145 — Check cancellation at the displayed aggregation level

- Drafts: `PHASE6_SHARED_EVIDENCE_IN_PASSAGE_RANKING.md`, draft 2.
- Research: “The same list of possible multipliers need not cancel if the readings give different shares to the alternatives.” (`PHASE6_SHARED_EVIDENCE_IN_PASSAGE_RANKING.md:30`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with pooled-ranking sensitivity.
- Project evidence: “span-rival's mass is the marginal” (`cowork_derived_specification_l2_2026_10_10.md:1694`).

## N-146 — Preserve the failure condition of local key-set intersection

- Drafts: `PHASE6_SOURCE_COVERAGE_LEDGER.md`, draft 1; `AUDIT_REPORT_064_Barthelemy_Bonardi_2001_Figured_Bass_Tonality.md`, draft 1; `PHASE6_WIDER_DECISION_PRESERVATION_AUDIT_2026_11_26.md`, draft 1.
- Research: “Retain surface-inversion lesson; disqualify heuristic island growing” (`PHASE6_SOURCE_COVERAGE_LEDGER.md:51`).
- Versions: At `AUDIT_REPORT_064_Barthelemy_Bonardi_2001_Figured_Bass_Tonality.md:3`, The correction retains it for comparison once the conditional failure is explicit. At `PHASE6_WIDER_DECISION_PRESERVATION_AUDIT_2026_11_26.md:18`, Both retain local key-set intersection as a comparator with conditional empty-set failure.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with local and global segmentation under uncertain chords.
- Project evidence: No statement found using the exact search phrase “Preserve the failure condition of local key-set intersection”.

## N-147 — Compare same-collection and same-tonic alternatives separately

- Drafts: `PHASE6_TONAL_CONTEXT_AND_MODE_ALTERNATIVES_2026_11_27.md`, draft 2.
- Research: “Two spans with the same pitch counts can differ in the order and placement of their arrivals.” (`PHASE6_TONAL_CONTEXT_AND_MODE_ALTERNATIVES_2026_11_27.md:19`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with modal and tonal-extent diagnostics.
- Project evidence: “progressions) and a recency-weighted account of which spelled scale degrees have sounded.” (`cowork_derived_specification_l2_2026_10_10.md:850`).

## N-148 — Vary repertoire and transposition invariance independently

- Drafts: `PHASE6_TONAL_CONTEXT_AND_MODE_ALTERNATIVES_2026_11_27.md`, draft 3; `reading_pass/extracts/quinn-white-2017-key-profiles.md`, draft 1.
- Research: “Retain the common rotated profile and the tonic-specific alternative for comparison.” (`PHASE6_TONAL_CONTEXT_AND_MODE_ALTERNATIVES_2026_11_27.md:40`).
- Versions: At `reading_pass/extracts/quinn-white-2017-key-profiles.md:5`, The tonic-specific profile comparison is one axis of that design.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 beside the tonality evidence comparison.
- Project evidence: “read a global pitch-class profile of the span.” (`cowork_derived_specification_l2_2026_10_10.md:851`).

## N-149 — Test chord prediction specifically at true changes

- Drafts: `RESEARCH_PAPER_INTAKE_2026_11_27_AFTERNOON.md`, draft 1.
- Research: “Compare prediction at a chord change with prediction at an arbitrary instant before interpreting the benefit of a longer memory.” (`RESEARCH_PAPER_INTAKE_2026_11_27_AFTERNOON.md:65`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the corresponding evaluation or interpretation check.
- Project evidence: No statement found using the exact search phrase “Test chord prediction specifically at true changes”.

## N-150 — Disaggregate key outcomes by mode and analytical grain

- Drafts: `RESEARCH_PAPER_INTAKE_2026_11_27_AFTERNOON.md`, draft 2; `AUDIT_REPORT_018_Feisthauer_KeysModulations_2020.md`, draft 2.
- Research: “Inspect major and minor separately and distinguish global key from a modulation boundary.” (`RESEARCH_PAPER_INTAKE_2026_11_27_AFTERNOON.md:67`).
- Versions: At `AUDIT_REPORT_018_Feisthauer_KeysModulations_2020.md:199`, This adds confidence and key-relation errors.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the corresponding evaluation or interpretation check.
- Project evidence: No statement found using the exact search phrase “Disaggregate key outcomes by mode and analytical grain”.

## N-151 — Measure common and rare labels separately under reweighting

- Drafts: `RESEARCH_PAPER_INTAKE_2026_11_27_AFTERNOON.md`, draft 3; `reading_pass/extracts/deng-kwok-2017-ismir-large-vocabulary-even-chance-training-scheme-assessment.md`, draft 1.
- Research: “Preserve an explicit distinction between common-class and rare-class performance.” (`RESEARCH_PAPER_INTAKE_2026_11_27_AFTERNOON.md:101`).
- Versions: At `reading_pass/extracts/deng-kwok-2017-ismir-large-vocabulary-even-chance-training-scheme-assessment.md:5`, the same proposal is restated.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the corresponding evaluation or interpretation check.
- Project evidence: No statement found using the exact search phrase “Measure common and rare labels separately under reweighting”.

## N-152 — Check shared errors before fusing source readings

- Drafts: `RESEARCH_PAPER_INTAKE_2026_11_27_AFTERNOON.md`, draft 4.
- Research: “Compare source reliability and shared errors before applying this to whole-passage readings.” (`RESEARCH_PAPER_INTAKE_2026_11_27_AFTERNOON.md:82`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the corresponding evaluation or interpretation check.
- Project evidence: No statement found using the exact search phrase “Check shared errors before fusing source readings”.

## N-153 — Retain the evidence behind a gapped voice-leading match

- Drafts: `RESEARCH_PAPER_INTAKE_2026_11_27_AFTERNOON.md`, draft 5; `reading_pass/extracts/sears-arzt-frostel-sonnleitner-widmer-2017-ismir-skipgrams.md`, draft 1.
- Research: “Preserve the chosen voices, temporal distance and skipped material when explaining a match.” (`RESEARCH_PAPER_INTAKE_2026_11_27_AFTERNOON.md:105`).
- Versions: At `reading_pass/extracts/sears-arzt-frostel-sonnleitner-widmer-2017-ismir-skipgrams.md:9`, This adds explicit units for measuring their distance.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the corresponding evaluation or interpretation check.
- Project evidence: No statement found using the exact search phrase “Retain the evidence behind a gapped voice-leading match”.

## N-154 — Key-modulation and tonicisation test from theory-textbook examples

- Drafts: `SOFTWARE_AND_BENCHMARK_REGISTRY.md`, draft 1; `PHASE6_PRIORITY_HELD_CORPUS_MANIFEST_AUDIT_2026_11_19.md`, draft 2; `AUDIT_REPORT_008_NapolesLopez_AugmentedNet_2021.md`, draft 1; `reading_pass/extracts/napoles-lopez-et-al-2020-local-keys.md`, draft 1.
- Research: “Explicitly distinguishes fleeting secondary tonicizations from structural modulations.” (`SOFTWARE_AND_BENCHMARK_REGISTRY.md:82`).
- Versions: At `PHASE6_PRIORITY_HELD_CORPUS_MANIFEST_AUDIT_2026_11_19.md:50`, The named Cad64 excerpt is an additional fixture within that collection. At `AUDIT_REPORT_008_NapolesLopez_AugmentedNet_2021.md:118`, Both identify the local-key modulation and tonicisation benchmark. At `reading_pass/extracts/napoles-lopez-et-al-2020-local-keys.md:15`, This distinguishes the origin of each reference.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 with the local-key diagnostics.
- Project evidence: No statement found using the exact search phrase “Key-modulation and tonicisation test from theory-textbook examples”.

## N-155 — Check Beethoven functional harmony annotations against the proposed endpoints

- Drafts: `SOFTWARE_AND_BENCHMARK_REGISTRY.md`, draft 2.
- Research: “Complete phrase, key, inversion, and Roman numeral annotations; baseline test set for MTL.” (`SOFTWARE_AND_BENCHMARK_REGISTRY.md:74`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 as a candidate source manifest.
- Project evidence: No statement found using the exact search phrase “Check Beethoven functional harmony annotations against the proposed endpoints”.

## N-156 — Verify the cited local and global key implementation as a possible comparator

- Drafts: `SOFTWARE_AND_BENCHMARK_REGISTRY.md`, draft 5.
- Research: “Version, availability and reuse terms await artifact verification.” (`SOFTWARE_AND_BENCHMARK_REGISTRY.md:164`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 as a possible implementation source.
- Project evidence: No statement found using the exact search phrase “Verify the cited local and global key implementation as a possible comparator”.

## N-157 — Alicante human note-role annotations

- Drafts: `ASTRA_INDEPENDENT_CORPUS_DISCOVERY_REVIEW_2026_11_19.md`, draft 1.
- Research: “Several students analysed BWV 257, 260 and 420.” (`ASTRA_INDEPENDENT_CORPUS_DISCOVERY_REVIEW_2026_11_19.md:79`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: Measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “session knows of carries per-note chord-tone and elaboration labels made independently of the chord” (`cowork_derived_specification_l2_2026_10_10.md:2361`).

## N-158 — Alicante score-attached note-role fixtures

- Drafts: `ASTRA_INDEPENDENT_CORPUS_DISCOVERY_REVIEW_2026_11_19.md`, draft 2.
- Research: “A future permitted use would check score import and note addressing against verified expected values.” (`ASTRA_INDEPENDENT_CORPUS_DISCOVERY_REVIEW_2026_11_19.md:87`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: Measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “session knows of carries per-note chord-tone and elaboration labels made independently of the chord” (`cowork_derived_specification_l2_2026_10_10.md:2361`).

## N-159 — Hutchinson note-role exercises

- Drafts: `ASTRA_INDEPENDENT_CORPUS_DISCOVERY_REVIEW_2026_11_19.md`, draft 3.
- Research: “This source can test whether either stated note reading remains representable after matching a lawful score.” (`ASTRA_INDEPENDENT_CORPUS_DISCOVERY_REVIEW_2026_11_19.md:93`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: Measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “session knows of carries per-note chord-tone and elaboration labels made independently of the chord” (`cowork_derived_specification_l2_2026_10_10.md:2361`).

## N-160 — Common-Practice Cadence Corpus lead

- Drafts: `ASTRA_INDEPENDENT_CORPUS_DISCOVERY_REVIEW_2026_11_19.md`, draft 4.
- Research: “Chiu's project page identifies over a thousand hand-encoded eighteenth- and nineteenth-century cadences and a study of cadential stress in Polish mazurkas.” (`ASTRA_INDEPENDENT_CORPUS_DISCOVERY_REVIEW_2026_11_19.md:97`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: Measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “A phrase end and its cadential arrival are published as two positions.” (`cowork_derived_specification_l3_2026_11_08.md:468`).

## N-161 — Conditional tree probabilities alone preserve harmonic totals

- Drafts: `PHASE6_FOCUSED_DESIGN_REVIEW_PB0_PJ0_2026_12_02.md`, draft 4.
- Research: “summing w(H) × p(T given H) over the complete set of trees gives exactly w(H).” (`PHASE6_FOCUSED_DESIGN_REVIEW_PB0_PJ0_2026_12_02.md:39`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “working span sum to one. No span's alternatives are normalised against each other alone.” (`cowork_derived_specification_l2_2026_10_10.md:1471`).

## N-162 — Worked tonic-versus-dominant comparison

- Drafts: `PHASE6_PB0_INVENTED_PASSAGE_COMPARISON_2026_12_02.md`, draft 1.
- Research: “The raw membership difference favors the distinct dominant by two beats of sounding duration.” (`PHASE6_PB0_INVENTED_PASSAGE_COMPARISON_2026_12_02.md:34`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “belongs and does not sound (coverage), each with duration-weighted and metric-weighted forms.” (`cowork_derived_specification_l2_2026_10_10.md:1338`).

## N-163 — Artificial subdivision and cropped-resolution controls

- Drafts: `PHASE6_PB0_INVENTED_PASSAGE_COMPARISON_2026_12_02.md`, draft 2.
- Research: “A method that adds a new attack, applies a new duration preference or earns a new voice-link contribution solely because of this division fails the control.” (`PHASE6_PB0_INVENTED_PASSAGE_COMPARISON_2026_12_02.md:36`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “Two adjacent spans never carry the same tonality and the same chord” (`cowork_derived_specification_l2_2026_10_10.md:629`).

## N-164 — Meter diagnostic control that preserves harmonic ranking

- Drafts: `PHASE6_PM0_METER_HARMONY_FEASIBILITY_AUDIT_2026_11_19.md`, draft 1.
- Research: “same L2 output plus meter diagnostics that cannot alter the L2 rank;” (`PHASE6_PM0_METER_HARMONY_FEASIBILITY_AUDIT_2026_11_19.md:86`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “L1 publishes the *notated* metric strength class only.” (`cowork_derived_specification_l0_l1_2026_09_03.md:1075`).

## N-165 — Meter-phase evidence beyond time signature on the same score

- Drafts: `PHASE6_PM0_METER_HARMONY_FEASIBILITY_AUDIT_2026_11_19.md`, draft 3.
- Research: “A time signature is not automatically a reference for perceived hypermetrical phase, and harmonic annotations must not be generated from P-M0's own selected meter.” (`PHASE6_PM0_METER_HARMONY_FEASIBILITY_AUDIT_2026_11_19.md:81`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “L1 derives, from each time signature in force, a *notated metrical hierarchy*” (`cowork_derived_specification_l0_l1_2026_09_03.md:971`).

## N-166 — Match Mozart harmony to separately held schema labels

- Drafts: `PHASE6_PRIORITY_HELD_CORPUS_MANIFEST_AUDIT_2026_11_19.md`, draft 1.
- Research: “This creates a **verified same-identity L2-harmony plus schema/progression-pattern near-match**.” (`PHASE6_PRIORITY_HELD_CORPUS_MANIFEST_AUDIT_2026_11_19.md:31`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “how an annotation's phrase signs map onto L3's tiling” (`cowork_derived_specification_l3_2026_11_08.md:1561`).

## N-167 — Rolling Stone dual-analyst disagreement corpus

- Drafts: `PHASE6_PRIORITY_HELD_CORPUS_MANIFEST_AUDIT_2026_11_19.md`, draft 3.
- Research: “Rock/pop chord/function/key diagnostics, analyst-disagreement studies, and melody-plus-harmony inputs.” (`PHASE6_PRIORITY_HELD_CORPUS_MANIFEST_AUDIT_2026_11_19.md:62`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “every recorded analyst variant as an acceptable answer. No value is given here.**” (`cowork_derived_specification_l2_2026_10_10.md:1594`).

## N-168 — Paired POP909 inputs for symbolic boundary stress tests

- Drafts: `PHASE6_PRIORITY_HELD_CORPUS_MANIFEST_AUDIT_2026_11_19.md`, draft 4.
- Research: “Broad symbolic pop chord/key/boundary stress material after parser/timebase alignment is verified.” (`PHASE6_PRIORITY_HELD_CORPUS_MANIFEST_AUDIT_2026_11_19.md:73`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “Any subset of L1's change points may be the boundary set of a reading.” (`cowork_derived_specification_l2_2026_10_10.md:401`).

## N-169 — File-paired DCML families for harmony and cadence checks

- Drafts: `PHASE6_PRIORITY_HELD_CORPUS_MANIFEST_AUDIT_2026_11_19.md`, draft 5.
- Research: “DCML Mozart, Beethoven and Scarlatti now have verified local score/harmony identity at the file level and visibly rich L2/cadence/phrase fields.” (`PHASE6_PRIORITY_HELD_CORPUS_MANIFEST_AUDIT_2026_11_19.md:78`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “how an annotation's phrase signs map onto L3's tiling” (`cowork_derived_specification_l3_2026_11_08.md:1561`).

## N-170 — Repeated figure across a disputed voice link

- Drafts: `PHASE6_WORKED_CHECK_BWV846_FIGURE_ACROSS_VOICE_LINK.md`, draft 1.
- Research: “Compare the interval-only, simultaneous-pair and repeated-figure judgements separately.” (`PHASE6_WORKED_CHECK_BWV846_FIGURE_ACROSS_VOICE_LINK.md:28`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “relations. These are, per onset change point and notated voice” (`cowork_derived_specification_l2_2026_10_10.md:1036`).

## N-171 — Subject match that leaves predecessor identity tied

- Drafts: `PHASE6_WORKED_CHECK_BWV846_SUBJECT_AND_VOICE.md`, draft 1.
- Research: “If the cue is invariant under exchanging the predecessors, it cannot justify changing their relative weights.” (`PHASE6_WORKED_CHECK_BWV846_SUBJECT_AND_VOICE.md:34`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “relations. These are, per onset change point and notated voice” (`cowork_derived_specification_l2_2026_10_10.md:1036`).

## N-172 — Minimum-motion pairing that loses the written crossing

- Drafts: `PHASE6_WORKED_CHECK_BWV853_CROSSING_AND_RECURRENCE.md`, draft 1.
- Research: “This passage establishes a counterexample to eliminating a crossing on total movement alone.” (`PHASE6_WORKED_CHECK_BWV853_CROSSING_AND_RECURRENCE.md:24`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “relations. These are, per onset change point and notated voice” (`cowork_derived_specification_l2_2026_10_10.md:1036`).

## N-173 — One note’s ornament changes with its voice link

- Drafts: `PHASE6_WORKED_CHECK_BWV853_NEIGHBOUR_OR_PASSING.md`, draft 1.
- Research: “A check that compares only chord labels or numerical totals could pass while reporting the wrong ornament.” (`PHASE6_WORKED_CHECK_BWV853_NEIGHBOUR_OR_PASSING.md:24`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “span boundary receives one assignment in each span it sounds in.” (`cowork_derived_specification_l2_2026_10_10.md:475`).

## N-174 — Cross two harmonies with two candidate voice links

- Drafts: `PHASE6_WORKED_CHECK_BWV853_TWO_HARMONIES.md`, draft 1.
- Research: “A regression check should catch an explanation that carries the dominant's neighbour or passing label into the major-triad reading, or that awards the F♯ root an extra role bonus for its melodic contour.” (`PHASE6_WORKED_CHECK_BWV853_TWO_HARMONIES.md:18`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “span boundary receives one assignment in each span it sounds in.” (`cowork_derived_specification_l2_2026_10_10.md:475`).

## N-175 — Exchange upper voices while preserving the cadential sonority

- Drafts: `PHASE6_WORKED_CHECK_EXCHANGED_UPPER_VOICES.md`, draft 1.
- Research: “A regression case can inspect three distinct results: arrival of the five-three in the harmonic reading, the two observed or absent same-voice resolutions, and the resulting passage order.” (`PHASE6_WORKED_CHECK_EXCHANGED_UPPER_VOICES.md:36`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “elaborations. The two are carried as rivals.” (`cowork_derived_specification_l2_2026_10_10.md:1222`).

## N-176 — Runner-up sensitivity to mixed keyboard voice assignments

- Drafts: `PHASE6_WORKED_CHECK_UNASSIGNED_UPPER_VOICES.md`, draft 1.
- Research: “The exact tie occurs at p = [exp(0.3)−1]/(m²−1).” (`PHASE6_WORKED_CHECK_UNASSIGNED_UPPER_VOICES.md:26`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “L1 publishes no note-to-note link inside a voice that sounds several pitches” (`cowork_derived_specification_l2_2026_10_10.md:2332`).

## N-177 — Check false boundaries on unsegmented music

- Drafts: `SECOND_OPINION_002_Scoped_Constrained_Joint_Inference.md`, draft 2; `AUDIT_REPORT_044_Hu_Arthur_2021.md`, draft 1.
- Research: “rather than testing whether an unsegmented score should have triggered a harmonic boundary in the first place!” (`SECOND_OPINION_002_Scoped_Constrained_Joint_Inference.md:115`).
- Versions: At `AUDIT_REPORT_044_Hu_Arthur_2021.md:18`, Both require weak-beat, complete-triad passage references to measure real false boundaries.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “Any subset of L1's change points may be the boundary set of a reading.” (`cowork_derived_specification_l2_2026_10_10.md:401`).

## N-178 — Check how often the fifths cap excludes key transitions

- Drafts: `AUDIT_REPORT_001_McLeod_Rohrmeier_2021.md`, draft 2.
- Research: “What proportion of the training corpus has” (`AUDIT_REPORT_001_McLeod_Rohrmeier_2021.md:588`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “a cost for a tonality change, graded by the distance between” (`cowork_derived_specification_l2_2026_10_10.md:1405`).

## N-179 — Measure sensitivity to the modular key-change scale

- Drafts: `AUDIT_REPORT_001_McLeod_Rohrmeier_2021.md`, draft 3.
- Research: “that its performance on key detection is sensitive to a corpus-specific global scale factor.” (`AUDIT_REPORT_001_McLeod_Rohrmeier_2021.md:548`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6.
- Project evidence: “No value is graded on data that helped fit it.” (`cowork_derived_specification_l2_2026_10_10.md:1595`).

## N-180 — Compare parse coverage and time on clean chords and note input

- Drafts: `AUDIT_REPORT_007_GranrothWilding_2013_PhD.md`, draft 1.
- Research: “A pure tree grammar is computationally heavy and fragile to input noise” (`AUDIT_REPORT_007_GranrothWilding_2013_PhD.md:130`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “tree model beating a matched-capacity sequence model on this repertoire's ground truth, measured on the” (`FRAMEWORK.md:1094`).

## N-181 — Sonata-form annotations for Mozart quartet evaluation

- Drafts: `AUDIT_REPORT_011_Karystinaios_AnalysisGNN_2025.md`, draft 1.
- Research: “provides sonata-form cadence ground-truth annotation methodology for Mozart string quartets” (`AUDIT_REPORT_011_Karystinaios_AnalysisGNN_2025.md:106`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: No statement found using the exact search phrase “Sonata-form annotations for Mozart quartet evaluation”.

## N-182 — Test single-corpus and pooled training across corpora

- Drafts: `AUDIT_REPORT_011_Karystinaios_AnalysisGNN_2025.md`, draft 2.
- Research: “demonstrating that multi-corpus joint training is essential for generalization” (`AUDIT_REPORT_011_Karystinaios_AnalysisGNN_2025.md:125`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “No value is graded on data that helped fit it.” (`cowork_derived_specification_l2_2026_10_10.md:1595`).

## N-183 — KSN functional harmony corpus lead

- Drafts: `AUDIT_REPORT_015_Chen_Su_BPSFH_MTL_2018.md`, draft 1.
- Research: “Early pioneer symbolic functional harmony dataset (KSN corpus)” (`AUDIT_REPORT_015_Chen_Su_BPSFH_MTL_2018.md:101`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: No statement found using the exact search phrase “KSN functional harmony corpus lead”.

## N-184 — Compare Weber's table with fifths distance

- Drafts: `AUDIT_REPORT_018_Feisthauer_KeysModulations_2020.md`, draft 1.
- Research: “Gottfried Weber's 2D grid of key relationships is superior to the 1D circle of fifths for Classical repertoire” (`AUDIT_REPORT_018_Feisthauer_KeysModulations_2020.md:191`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “table, a scale-degree profile) enters the candidate score as a feature whose single weight is fitted.” (`cowork_derived_specification_l2_2026_10_10.md:1650`).

## N-185 — Grade harmonic output across defensible references

- Drafts: `AUDIT_REPORT_022_Humphrey_Bello_ACEInsights_2015.md`, draft 2; `AUDIT_REPORT_024_Koops_AnnotatorSubjectivity_2017.md`, draft 3.
- Research: “Benchmark suites in `ms` must adopt **multi-reference evaluation** or continuous soft-margin loss that rewards predictions falling within the span of human expert consensus.” (`AUDIT_REPORT_022_Humphrey_Bello_ACEInsights_2015.md:163`).
- Versions: At `AUDIT_REPORT_024_Koops_AnnotatorSubjectivity_2017.md:117`, This adds an affinity distribution or union-recall implementation.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “every recorded analyst variant as an acceptable answer.” (`cowork_derived_specification_l2_2026_10_10.md:1594`).

## N-186 — Compare annotation agreement before inferring model overfit

- Drafts: `AUDIT_REPORT_024_Koops_AnnotatorSubjectivity_2017.md`, draft 1.
- Research: “has memorized the specific annotator's biases” (`AUDIT_REPORT_024_Koops_AnnotatorSubjectivity_2017.md:98`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “from a system fitted to one annotator.” (`FRAMEWORK.md:1202`).

## N-187 — Check whether fitted weights exploit the grading metric

- Drafts: `AUDIT_REPORT_025_Och_2003.md`, draft 1.
- Research: “susceptibility to metric exploitation.” (`AUDIT_REPORT_025_Och_2003.md:108`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “No value is graded on data that helped fit it. Held-out data and a capacity budget are” (`cowork_derived_specification_l2_2026_10_10.md:1595`).

## N-188 — Music Theory Workbench as a chorale baseline

- Drafts: `AUDIT_REPORT_038_Illescas_Rizo_Inesta_2007.md`, draft 2.
- Research: “Music Theory Workbench (MTW); primary competitor baseline for symbolic chorale analysis” (`AUDIT_REPORT_038_Illescas_Rizo_Inesta_2007.md:75`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: No statement found using the exact search phrase “Music Theory Workbench as a chorale baseline”.

## N-189 — Measure sample efficiency of generative and constrained discriminative chord models

- Drafts: `AUDIT_REPORT_043_Burgoyne_et_al_2007.md`, draft 1.
- Research: “discriminative models require substantial data or strong structural priors (e.g. semi-Markov segmental constraints) to surpass generative baselines in chord estimation.” (`AUDIT_REPORT_043_Burgoyne_et_al_2007.md:121`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “No value is graded on data that helped fit it. Held-out data and a capacity budget are” (`cowork_derived_specification_l2_2026_10_10.md:1595`).

## N-190 — Compare early removal, post-hoc explanations and joint roles on passages

- Drafts: `AUDIT_REPORT_044_Hu_Arthur_2021.md`, draft 2.
- Research: “The choice between removing notes early, explaining them after harmonic analysis and allowing their possible roles to influence the harmonic reading remains a question for passage-level evaluation.” (`AUDIT_REPORT_044_Hu_Arthur_2021.md:107`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “The assignments are part of the one decision.” (`cowork_derived_specification_l2_2026_10_10.md:998`).

## N-191 — Track root agreement without annotator labels

- Drafts: `AUDIT_REPORT_067_Micchi_2021_Frog_NADE_Coherence_Chord_Recognition.md`, draft 1.
- Research: “an elegant internal consistency benchmark that is independent of annotation subjectivity” (`AUDIT_REPORT_067_Micchi_2021_Frog_NADE_Coherence_Chord_Recognition.md:206`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “a tonality: a spelled tonic and a mode.” (`cowork_derived_specification_l2_2026_10_10.md:122`).

## N-192 — Separate chord and tonality boundary annotations

- Drafts: `PHASE6_HARMONIC_BOUNDARIES_HARANA_AND_MODULAR_SEARCH.md`, draft 1.
- Research: “separate permissible annotations for chord and tonal changes, timing precision, and competing passage readings.” (`PHASE6_HARMONIC_BOUNDARIES_HARANA_AND_MODULAR_SEARCH.md:25`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “Rivals that differ only in where a boundary falls are carried as rivals, with their mass,” (`cowork_derived_specification_l2_2026_10_10.md:660`).

## N-193 — Withhold written parts and test alto re-entry recovery

- Drafts: `PHASE6_WORKED_CHECK_BWV846_VOICE_REENTRY.md`, draft 1.
- Research: “Does the written continuation survive among the candidates when part identities are withheld? If so, where does it rank?” (`PHASE6_WORKED_CHECK_BWV846_VOICE_REENTRY.md:24`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “The axis takes the notated voice as its line and infers no line the notation does not mark.” (`cowork_derived_specification_voice_leading_axis_2026_12_02.md:166`).

## N-194 — Test structural voice links at distinct repeated attacks

- Drafts: `PHASE6_WORKED_CHECK_PROTO_VOICE_BWV1007_2026_12_02.md`, draft 1.
- Research: “A future proposal would need to show which attacks realize the structural line, how repeated notes are represented, whether the resulting connection was already available, and what supports preferring it.” (`PHASE6_WORKED_CHECK_PROTO_VOICE_BWV1007_2026_12_02.md:21`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “The axis takes the notated voice as its line and infers no line the notation does not mark.” (`cowork_derived_specification_voice_leading_axis_2026_12_02.md:166`).

## N-195 — Check voice continuation on the named Haydn rest case

- Drafts: `reading_pass/cross_checks/karystinaios-2023-voice-link-alternatives-source-recheck.md`, draft 2.
- Research: “a cello continuation across a rest in Haydn Op. 17 No. 2, first movement, mm. 25–26.” (`reading_pass/cross_checks/karystinaios-2023-voice-link-alternatives-source-recheck.md:21`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “The axis takes the notated voice as its line” (`cowork_derived_specification_voice_leading_axis_2026_12_02.md:166`).

## N-196 — Measure disagreement between key and chord heads

- Drafts: `AUDIT_REPORT_029_Wu_Nakamura_Yoshii_2020.md`, draft 1.
- Research: “One additional candidate for DP-A's ground not in the record” (`AUDIT_REPORT_029_Wu_Nakamura_Yoshii_2020.md:70`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “a tonality: a spelled tonic and a mode.” (`cowork_derived_specification_l2_2026_10_10.md:122`).

## N-197 — Evaluate with graded distances between chord labels

- Drafts: `AUDIT_REPORT_035_McLeod_et_al_2022.md`, draft 1.
- Research: “they can only sit beside them.” (`AUDIT_REPORT_035_McLeod_et_al_2022.md:66`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “is the graded measure, not likelihood alone.” (`cowork_derived_specification_l2_2026_10_10.md:1593`).

## N-198 — Test confidence-ordered reconstruction by repertoire

- Drafts: `AUDIT_REPORT_037_BACHI_2026.md`, draft 2.
- Research: “Learned decoding order diverges sharply by style” (`AUDIT_REPORT_037_BACHI_2026.md:54`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “No value is graded on data that helped fit it.” (`cowork_derived_specification_l2_2026_10_10.md:1595`).

## N-199 — Orchestral layers for texture evaluation

- Drafts: `reading_pass/extracts/2022-dlfm-corpus-orchestral-texture-dec01-assessment.md`, draft 1.
- Research: “Good candidate for evaluating texture descriptions.” (`reading_pass/extracts/2022-dlfm-corpus-orchestral-texture-dec01-assessment.md:5`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “are recorded as candidate inputs to the melodic phrase and to chord voicing” (`cowork_derived_specification_voice_leading_axis_2026_12_02.md:311`).

## N-200 — Check the overlap of thesis orchestration examples and corpus

- Drafts: `reading_pass/extracts/2024ulilb047-dec01-assessment.md`, draft 1.
- Research: “Compare for overlap with the 2022 corpus contribution.” (`reading_pass/extracts/2024ulilb047-dec01-assessment.md:5`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “are recorded as candidate inputs to the melodic phrase and to chord voicing” (`cowork_derived_specification_voice_leading_axis_2026_12_02.md:311`).

## N-201 — Map merged tokens back to note times in boundary evaluations

- Drafts: `reading_pass/extracts/analyzing_byte-pair_encoding_on_monophonic_and_polyphonic_2410.01448v1-dec01-assessment.md`, draft 1.
- Research: “Preserve the mapping to note times before comparing boundary evidence.” (`reading_pass/extracts/analyzing_byte-pair_encoding_on_monophonic_and_polyphonic_2410.01448v1-dec01-assessment.md:5`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “A boundary is one of L1's change points” (`cowork_derived_specification_l2_2026_10_10.md:541`).

## N-202 — Check stability of chord embedding distances across periods and labels

- Drafts: `reading_pass/extracts/anzuoni_2021_chord_embeddings_harmonic_progressions_reveal_historical_trends.md`, draft 1.
- Research: “Compare stability across periods and label systems before treating distance as harmonic coherence.” (`reading_pass/extracts/anzuoni_2021_chord_embeddings_harmonic_progressions_reveal_historical_trends.md:11`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “Its internal constants are the published ones, unchanged, and are not tuned on evaluation music.” (`cowork_derived_specification_l2_2026_10_10.md:1651`).

## N-203 — Report root, extension and bass errors separately

- Drafts: `reading_pass/extracts/deng-kwok-2016-ismir-hybrid-gaussian-hmm-deep-learning-chord-estimation-assessment.md`, draft 1.
- Research: “Root, extension and bass therefore need separate error accounting.” (`reading_pass/extracts/deng-kwok-2016-ismir-hybrid-gaussian-hmm-deep-learning-chord-estimation-assessment.md:5`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “Per span, a chord: degree with alteration, quality,” (`cowork_derived_specification_l2_2026_10_10.md:122`).

## N-204 — Test a tension feature with and without transposition assumptions

- Drafts: `reading_pass/extracts/ebrahimzadeh_2025_emergent_tonal_structure_learned_chord_embeddings.md`, draft 1.
- Research: “Can tension contribute evidence without double-counting progression likelihood or assuming transpositional equivalence?” (`reading_pass/extracts/ebrahimzadeh_2025_emergent_tonal_structure_learned_chord_embeddings.md:11`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “Progression: a term on the pair of adjacent chords” (`cowork_derived_specification_l2_2026_10_10.md:1407`).

## N-205 — Perturb supplied chord and key boundaries in both directions

- Drafts: `reading_pass/extracts/gotham-et-al-2021-when-and-what.md`, draft 1.
- Research: “Deliberately perturbing the boundaries reveals an asymmetry, with even short late starts damaging key recognition.” (`reading_pass/extracts/gotham-et-al-2021-when-and-what.md:5`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “Rivals that differ only in where a boundary falls are carried as rivals, with their mass,” (`cowork_derived_specification_l2_2026_10_10.md:660`).

## N-206 — Track votes from related heuristic rules separately from human readings

- Drafts: `reading_pass/extracts/ju-2021-ambiguity-chord-labelling.md`, draft 1.
- Research: “record which rules share assumptions and whether one rule can contribute several labels.” (`reading_pass/extracts/ju-2021-ambiguity-chord-labelling.md:26`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “every recorded analyst variant as an acceptable answer.” (`cowork_derived_specification_l2_2026_10_10.md:1594`).

## N-207 — Validate notation conversion on omitted members and Mozart bar coordinates

- Drafts: `reading_pass/extracts/kaneko-kawakami-sagayama-2010-functional-harmony.md`, draft 1.
- Research: “Figure 2 supplies a passage reference for checking duration and key scope.” (`reading_pass/extracts/kaneko-kawakami-sagayama-2010-functional-harmony.md:13`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “span's structural bass, which is not necessarily the lowest pitch sounding at the span's first slice.” (`cowork_derived_specification_l2_2026_10_10.md:1169`).

## N-208 — Compare terminal and phrase-bisecting cadences in Byrd

- Drafts: `reading_pass/extracts/long-2022-reassessing-plagal-cadence.md`, draft 1.
- Research: “The map can retain phrase position, the other voices and subsequent continuation as evidence for rival cadence readings” (`reading_pass/extracts/long-2022-reassessing-plagal-cadence.md:7`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “The cases where the traditions disagree are named, not settled.” (`cowork_derived_specification_l3_2026_11_08.md:689`).

## N-209 — Test whether pitch-jump thresholds transfer across melodic corpora

- Drafts: `reading_pass/extracts/mrodriguez-cmmr13-corrected-dec01-assessment.md`, draft 1.
- Research: “This is evidence against assuming a universal pitch threshold.” (`reading_pass/extracts/mrodriguez-cmmr13-corrected-dec01-assessment.md:5`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “Every weight of the phrase model is fitted from annotated phrase boundaries, held out by” (`cowork_derived_specification_l3_2026_11_08.md:567`).

## N-210 — Exclude matching empty intervals from root agreement

- Drafts: `reading_pass/extracts/napoles-lopez-2017-msc-harmonic-analysis.md`, draft 1.
- Research: “A matching empty pair establishes nothing about chord inference.” (`reading_pass/extracts/napoles-lopez-2017-msc-harmonic-analysis.md:15`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “is the graded measure, not likelihood alone.” (`cowork_derived_specification_l2_2026_10_10.md:1593`).

## N-211 — Use documented rival readings of the Chopin Mazurka opening

- Drafts: `reading_pass/extracts/noden-skinner-1984-tonal-ambiguity.md`, draft 1.
- Research: “Footnote 4 explicitly identifies William Thomson (1983) as offering a different interpretation of the same Mazurka.” (`reading_pass/extracts/noden-skinner-1984-tonal-ambiguity.md:7`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “Rivals that differ only in where a boundary falls are carried as rivals, with their mass,” (`cowork_derived_specification_l2_2026_10_10.md:660`).

## N-212 — Measure falling-fifth bass motion independently of root motion

- Drafts: `reading_pass/extracts/parncutt-2024-origin-of-the-dominant.md`, draft 1.
- Research: “Distinguishes octave-generalised root motion from lowest-voice falling-fifth motion at final cadences.” (`reading_pass/extracts/parncutt-2024-origin-of-the-dominant.md:25`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “span's structural bass, which is not necessarily the lowest pitch sounding at the span's first slice.” (`cowork_derived_specification_l2_2026_10_10.md:1169`).

## N-213 — Record the point where each recomposition departs from the score

- Drafts: `reading_pass/extracts/rabinovitch-2023-faure.md`, draft 1.
- Research: “Each alteration should be traced to the measure where it departs from the original.” (`reading_pass/extracts/rabinovitch-2023-faure.md:17`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “Rivals that differ only in where a boundary falls are carried as rivals, with their mass,” (`cowork_derived_specification_l2_2026_10_10.md:660`).

## N-214 — Compare directional dependence in key smoothing

- Drafts: `reading_pass/extracts/shmulevich-coyle-1997.md`, draft 1.
- Research: “Preserve the distinction when comparing their accounts of a modulation.” (`reading_pass/extracts/shmulevich-coyle-1997.md:11`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “a cost for a tonality change, graded by the distance between” (`cowork_derived_specification_l2_2026_10_10.md:1405`).

## N-215 — Test tonal clarity independently of naming a tonic

- Drafts: `reading_pass/extracts/takeuchi_1994_perception_psychophysics_mkc_tonal_structure.md`, draft 1.
- Research: “Check experimental contrasts and whether the index measures tonal clarity separately from choice of tonic.” (`reading_pass/extracts/takeuchi_1994_perception_psychophysics_mkc_tonal_structure.md:11`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. handoff rules and plan §6.
- Project evidence: “The candidate score is normalised over whole readings” (`cowork_derived_specification_l2_2026_10_10.md:1470`).

## N-216 — Mode baseline with a supplied tonic

- Drafts: `AUDIT_REPORT_056_NavarroCaceres_2024.md`, draft 1.
- Research: “Include as a reference for tonic‑given mode detection” (`AUDIT_REPORT_056_NavarroCaceres_2024.md:30`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: measurement only · Measurement input. Measurement-design inputs in records/cowork/handoff/cowork_rules_and_plan_in_force.md §6.
- Project evidence: “in two modes, major and composite minor.” (`cowork_derived_specification_l2_2026_10_10.md:333`). The placement procedure names “A corpus, protocol, diagnostic or comparison design” (line 74).

## N-217 — Catalogue tagging and candidate-review policy

- Drafts: `CATALOG_ENHANCEMENT_FRAMEWORK.md`, draft 17.
- Research: “3. **Every Dead-End Candidate Must Be Cross-Referenced:** Proposals exhibiting any of the documented 8 failure modes must be explicitly challenged in independent second-opinion audit reports.” (`CATALOG_ENHANCEMENT_FRAMEWORK.md:265`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: outside our layers · Outside our layers. ledger with the reason recorded.
- Project evidence: No statement found using the exact search phrase “Catalogue tagging and candidate-review policy”.

## N-218 — Offer a Berklee terminology view of retained readings

- Drafts: `reading_pass/extracts/ganc-2026-functional-harmony-popular-music.md`, draft 1.
- Research: “The project may eventually explain an inferred passage in familiar Berklee-derived terms” (`reading_pass/extracts/ganc-2026-functional-harmony-popular-music.md:36`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: outside our layers · Outside our layers. ledger as a possible explanatory display.
- Project evidence: No statement found using the exact search phrase “Offer a Berklee terminology view of retained readings”.

## N-219 — Create a post-inference tonal and reharmonisation map

- Drafts: `reading_pass/extracts/ganc-2026-functional-harmony-popular-music.md`, draft 2.
- Research: “A tonal/reharmonisation map can consume already retained ranked passage readings and make their functional relationships explorable.” (`reading_pass/extracts/ganc-2026-functional-harmony-popular-music.md:38`).
- Versions: No conflicting version identified among the merged drafts.
- Placement: outside our layers · Outside our layers. ledger as a possible compositional feature.
- Project evidence: No statement found using the exact search phrase “Create a post-inference tonal and reharmonisation map”.

## Drafts retained separately by ledger identifier or reason

- `ASTRA_PX0_REVISION_4_R2_FALLBACK_REPAIR_2026_11_21.md`, draft 1 — Admissibility-row fallback for deterministic note roles. a detail of an entry. C7 compares deterministic candidate-conditioned roles with other assignments (PHASE6_FALSIFICATION_AND_INTEGRATION_PROTOCOL.md:63). The repair at line 19 specifies the fallback within that arm. Its frozen rule selects chord-support only on K1 and K2 and otherwise selects unknown (PHASE6_PX0_CANDIDATE_SPECIFICATION_FROZEN_2026_11_23.md:229–231). T28 supplies eligibility, while C7 owns the comparison.

- `PHASE6_PX0_PROPOSED_METHOD_SPECIFICATION_REVISION_4_DRAFT_2026_11_21.md`, draft 5 — Test the row-restricted deterministic fallback on a covered fourth. a detail of an entry. C7 compares deterministic candidate-conditioned roles with other assignments (PHASE6_FALSIFICATION_AND_INTEGRATION_PROTOCOL.md:63). The repair at line 19 specifies the fallback within that arm. Its frozen rule selects chord-support only on K1 and K2 and otherwise selects unknown (PHASE6_PX0_CANDIDATE_SPECIFICATION_FROZEN_2026_11_23.md:229–231). T28 supplies eligibility, while C7 owns the comparison.

- `ASTRA_PX0_REVISION_4_R2_FALLBACK_REPAIR_2026_11_21.md`, draft 2 — Failed role attempts and direct unknown in the comparison arms. a detail of an entry. T10 governs failure of a required relation and its role credit. Lines 19 and 44 specify accounting within C7. R4 and R4q keep the original weight of a failed draw under unknown and record the attempted role. A direct R2 fallback has no attempted role to record. OD-6 governs the initial shares.

- `CATALOG_ENHANCEMENT_FRAMEWORK.md`, draft 6 — Variable-density contiguous span Viterbi solver. already an entry. SPEC_PROPOSAL_L2, RESEARCH_TOPICALITY_INVENTORY.md:779, explicitly specifies “Dynamic contiguous span Viterbi decoding”. Lines 253–255 add the repertoire-density stress case.

- `CATALOG_ENHANCEMENT_FRAMEWORK.md`, draft 9 — Calibrated posteriors for dense suspensions. a detail of an entry. L2-09a already requires condition-specific within-method calibration. Line 167 supplies one condition, dense suspensions, and identifies the rival interpretations whose reported probabilities require validation.

- `CATALOG_ENHANCEMENT_FRAMEWORK.md`, draft 12 — Reject fixed time slices in symbolic chord analysis. a detail of an entry. T6 compares admissible boundaries and span lengths. Lines 223–225 give fixed temporal grids as a negative example and distinguish event- and beat-aligned variants. Only the event-aligned variant can confirm the release-inclusive change points in FRAMEWORK.md:1546.

- `CATALOG_ENHANCEMENT_FRAMEWORK.md`, draft 13 — Exclude flat fusion across incompatible annotation taxonomies. a detail of an entry. L2-05 covers factorized chord representation against flat classes and L2-12 requires source-label mapping. Lines 233–235 specify the five predicted fields and identify mixed-corpus training as the test condition.

- `CATALOG_ENHANCEMENT_FRAMEWORK.md`, draft 16 — Quantitative claim for a downstream function lookup. not an offer. Source. Line 249 attributes the 12–18% figure to AugmentedNet and AnalysisGNN. A later paper check would need the metric and comparison. The catalogue's own recommendation at line 250 concerns seam representation, already addressed by T24.

- `PHASE6_C0_FILTER_SURVIVAL_CLARIFICATION_2026_11_26.md`, draft 1 — Diagnose which step lost a permissible reading. a detail of an entry. C0 already asks whether filtering loses permissible paths. The clarification specifies feasibility, annotation agreement and actual output as distinct observations in each arm. (Source line 5.)

- `PHASE6_C0_FILTER_SURVIVAL_CLARIFICATION_2026_11_26.md`, draft 2 — Check the subset invariant for the filter comparison. a detail of an entry. C0 removes spans from fixed reference support. The subset check detects a mismatched comparison when a permissible reading appears only after removal. (Source line 12.)

- `PHASE6_COMMON_HARMONY_FUNCTION_SEAM_ONTOLOGY_AND_MAPPING_2026_11_19.md`, draft 2 — Distinguish an excluded mode from unresolved or low-ranked modes. a detail of an entry. L2-12a owns canonical field semantics. The three mode statuses specify how a route reports the status of an individual field relative to its vocabulary. (Source line 51.)

- `PHASE6_COMMON_HARMONY_FUNCTION_SEAM_ONTOLOGY_AND_MAPPING_2026_11_19.md`, draft 3 — Qualify a source manifest before use. a detail of an entry. L2-12b owns the manifest acceptance checks. The ten-example minimum, named phenomena, independent review and frozen mapping specify that gate. (Source line 134.)

- `PHASE6_COMMON_HARMONY_FUNCTION_SEAM_ONTOLOGY_AND_MAPPING_2026_11_19.md`, draft 5 — Keep contested seam evidence separate from missing labels. a detail of an entry. L2-12a and L2-12b cover the canonical seam field and source-mapping status. The passage requires preserving rival seam evidence separately from absent annotations. (Source line 58.)

- `PHASE6_CONSTRUCTED_DIAGNOSTIC_SUITE_POLICY_2026_11_20.md`, draft 3 — Compare harmonic, explanatory and jointly selected structural readings. a detail of an entry. P-J0 already compares joint inference against the same harmonic method with later structural explanation. The three reported readings add the L2-only control and expose duplicate evidence. (Source line 46.)

- `PHASE6_DEFERRED_PATH_NORMALIZATION_2026_11_19.md`, draft 3 — Give a transparent preference and rule hybrid its own route identity. a detail of an entry. L2-20a/b records the relationship between the transparent preferences and the theory profile. Naming a hybrid separately preserves that distinction during comparison. (Source line 29.)

- `PHASE6_L213_RAW_SCORE_SONORITY_KEY_PROPOSAL_ADAPTER_2026_11_19.md`, draft 1 — Signal an overlength candidate without creating a forced boundary. a detail of an entry. L2-13a owns boundary proposals and T8 owns search loss. The status identifies an overlength request without inserting a spurious split. (Source line 80.)

- `PHASE6_L2_18_PHRASE_AND_FORM_CUE_REVIEW_2026_12_02.md`, draft 3 — Run the competing landmark placements and the no-cue control. a detail of an entry. The Beethoven form annotation check identifies the same passage and competing landmarks. This specifies the matched arms and no-cue control for the case. (Source line 31.)

- `PHASE6_PA0_C0_BASELINE_CONFIGURATION_REVISION_3_2026_11_23.md`, draft 1 — Freeze the baseline identity and share a single fitted parameter set. a detail of an entry. C0 and OD-5 require a matched baseline. This specifies the single training support and lists changes that require a fresh configuration identity. (Source line 63.)

- `PHASE6_PA0_C0_BASELINE_CONFIGURATION_REVISION_3_2026_11_23.md`, draft 2 — Assess licensed seam bass against the functional root position. a detail of an entry. T15 and T24 cover bass scoring and licensed seam representation. The licensed functional root-position exemption is the sub-rule for this bass score. (Source line 296.)

- `PHASE6_PA0_C0_BASELINE_CONFIGURATION_REVISION_3_2026_11_23.md`, draft 3 — Set the support of the named baseline. a detail of an entry. T34, T6 and T17 own vocabulary, span limits and transitions. The concrete spelling inventory and permitted applied targets freeze their values for this baseline. (Source line 297.)

- `PHASE6_PA0_C0_BASELINE_CONFIGURATION_REVISION_3_2026_11_23.md`, draft 4 — Protect the role-neutral score when substituting a score per occurrence. a detail of an entry. T5, T14 and OD-5 specify ownership, fit and baseline reuse. The declaration identifies the one replaceable contribution and fixes the remaining terms. (Source line 105.)

- `PHASE6_PA0_C0_BASELINE_CONFIGURATION_REVISION_3_2026_11_23.md`, draft 5 — Check that seam motion contributes zero while construction remains sensitive. a detail of an entry. OD-2 owns seam-motion treatment. The worked contrast holds bass and licence fixed to isolate the numerical effect under the baseline coefficients. (Source line 258.)

- `PHASE6_PA0_DETERMINISTIC_NOTE_ROLE_BASELINE_2026_11_19.md`, draft 1 — Apply a fixed explanatory role inventory to a retained passage. a detail of an entry. L2-11a already defines deterministic explanation after ranking. The seven labels, tie identity, specificity order and ambiguity outcome specify that explanation. (Source line 27.)

- `PHASE6_PH0_A1_PRIMARY_CONFIGURATION_2026_11_19.md`, draft 1 — Represent long harmonic and tonal durations with explicit overflow states. a detail of an entry. L2-19a/b owns duration and key persistence. The two thresholds, overflow states and unavailable-clock outcome specify this configuration. (Source line 22.)

- `PHASE6_PH0_A1_PRIMARY_CONFIGURATION_2026_11_19.md`, draft 2 — Give the explicit-duration route one owner for cadential motion. a detail of an entry. T5 assigns one owner per evidence item. This is the PH0-A1 choice of the F factor as owner of seam-motion evidence. (Source line 59.)

- `PHASE6_PH0_DURATION_AWARE_HARMONY_SPECIFICATION_2026_11_19.md`, draft 1 — Keep score links alongside pitch-class duration observations. a detail of an entry. I-01 and L2-11a require source events for explanation. This adapter preserves those links alongside pooled duration observations. (Source line 25.)

- `PHASE6_PIVOT_CHORDS_AND_PASSAGE_READINGS.md`, draft 4 — Deduplicate continuation variants around a displayed pivot. a detail of an entry. T11 and L2-08 already govern display extent and alternatives. The pivot-specific identity rule keeps two numerals in one reading from counting twice. (Source line 30.)

- `PHASE6_PN0_A1_PRIMARY_CONFIGURATION_2026_11_19.md`, draft 1 — Keep persistent key state at the admitted harmonic boundaries. a detail of an entry. P-N0 and L2-16 identify the route. The persistent-key state and boundary-only transition rule fix its A1 parameterization. (Source line 26.)

- `PHASE6_PR0_BAROQUE_FUNCTIONAL_SPECIFICATION_2026_11_19.md`, draft 1 — Keep the Baroque functional claim explicitly profile-relative. a detail of an entry. P-R0-CBP0 and L2-12a already identify profile and theory provenance. The field value attaches the named school to each functional assertion. (Source line 33.)

- `PHASE6_PR0_BAROQUE_FUNCTIONAL_SPECIFICATION_2026_11_19.md`, draft 2 — Distinguish weighted rule search from an ordering-only rule system. a detail of an entry. P-R0-CBP0 identifies versioned rule priorities or weights. This selects weighted derivations as primary and reserves the ordered configuration for comparison. (Source line 76.)

- `PHASE6_PR0_BAROQUE_FUNCTIONAL_SPECIFICATION_2026_11_19.md`, draft 3 — Carry explicit exception states through the rule lattice. a detail of an entry. L2-20b and profile rule R8 govern bounded exceptions. The four state values distinguish exceptional, unknown and out-of-profile outcomes. (Source line 55.)

- `PHASE6_PROSPECTIVE_PATH_CARDS_2026_11_19.md`, draft 4 — Publish the limits of beam-derived passage alternatives. a detail of an entry. T8 and L2-08 cover loss and publication of alternatives. The adapter specializes those reports for the L2-21 beam, including its bounds and uncalibrated values. (Source line 122.)

- `PHASE6_PT0_TRANSPARENT_ROOT_SPAN_SPECIFICATION_2026_11_19.md`, draft 1 — Keep the root method’s unsupported outputs explicitly unavailable. a detail of an entry. L2-12a owns availability of published fields. The P-T0 contract identifies the specific fields unavailable without an additional projection. (Source line 40.)

- `PHASE6_PT0_TRANSPARENT_ROOT_SPAN_SPECIFICATION_2026_11_19.md`, draft 2 — Use a deterministic ornament-compatibility account inside root scoring. a detail of an entry. L2-20a covers root, span and ornament preferences. The five compatibility outcomes specify the ornament contribution within candidate scoring. (Source line 56.)

- `PHASE6_PX0_CANDIDATE_SPECIFICATION_FROZEN_2026_11_23.md`, draft 1 — Compare one deterministic assignment, the best increment and prior-weighted pooling. a detail of an entry. C7 names the comparison arms. The frozen configuration defines the zero-increment identity, fixed R1 outputs and R2 fallback used to validate the comparison. (Source line 223.)

- `PHASE6_PX0_CANDIDATE_SPECIFICATION_FROZEN_2026_11_23.md`, draft 2 — Settle simultaneous observations before admitting new obligations. a detail of an entry. T9 and OD-3b govern bounded obligations. The within-onset processing order and tie key specify which new obligations can take a freed slot. (Source line 278.)

- `PHASE6_PX0_CANDIDATE_SPECIFICATION_FROZEN_2026_11_23.md`, draft 3 — Include covered seam notes and selected member pedals in explanatory identity. a detail of an entry. OD-1 and T2 govern harmonic and subordinate role displays. This specifies which K5 and pedal occurrences count when forming the subordinate class. (Source line 238.)

- `PHASE6_PX0_CANDIDATE_SPECIFICATION_FROZEN_2026_11_23.md`, draft 5 — Test motion symmetry at derivation level and keep pooled masses distinct. a detail of an entry. OD-2 fixes seam-motion treatment and OD-6 prior shares. The arithmetic checks that symmetric derivation rewards can yield unequal pooled harmonic masses. (Source line 198.)

- `PHASE6_PX0_PROPOSED_METHOD_SPECIFICATION_REVISION_4_DRAFT_2026_11_21.md`, draft 1 — Keep a single musical derivation across administrative chunks. a detail of an entry. T6 governs the maximum span and T12 age limits. The chunk continuation and single duration charge specify how a finite representation preserves one musical derivation. (Source line 127.)

- `PHASE6_PX0_PROPOSED_METHOD_SPECIFICATION_REVISION_4_DRAFT_2026_11_21.md`, draft 2 — Share capacity only for identical obligations. a detail of an entry. T9 and OD-3b govern capacity and expiry. Subscriber identity, orphan release, and boundary ordering implement these constraints. (Source line 133.)

- `PHASE6_PX0_PROPOSED_METHOD_SPECIFICATION_REVISION_4_DRAFT_2026_11_21.md`, draft 3 — Keep selection identity stable when outside context varies. a detail of an entry. T11 and L2-08 own selection, display and grouping. The typed sentinel and group keys prevent unknown outside context from changing selection identity. (Source line 106.)

- `PHASE6_PX0_PROPOSED_METHOD_SPECIFICATION_REVISION_4_DRAFT_2026_11_21.md`, draft 6 — Vary accompaniment density while preserving relation time. a detail of an entry. OD-3a selects the search clock. The accompaniment-density contrast tests tempo independence by preserving relation time while changing intervening event count. (Source line 311.)

- `PHASE6_SELECTION_EQUIVALENCE_AND_BOUNDARY_CASE_2026_11_19.md`, draft 4 — Separate portfolio inapplicability from failure to complete a reading. a detail of an entry. L2-09b owns portfolio policy. This adds explicit statuses for ineligible methods and failed inference, with opt-in for extrapolative results. (Source line 17.)

- `SOFTWARE_AND_BENCHMARK_REGISTRY.md`, draft 3 — Check TAVERN for the thematic-restatement endpoint. a detail of an entry. S7 names TAVERN for structural evaluation. The proposal adds thematic restatement as a possible endpoint requiring an independent reference. (Source line 76.)

- `USER_RULING_ANALYSIS_SCOPE_AND_ALTERNATIVES_2026_11_18.md`, draft 1 — Declare the portfolio fallback when calibration or eligibility fails. a detail of an entry. L2-09b owns portfolio policy. The outcome contract adds handling for individual failure, absent calibration and an empty applicable set. (Source line 60.)

- `USER_RULING_ANALYSIS_SCOPE_AND_ALTERNATIVES_2026_11_18.md`, draft 2 — Disclose and persist context preferences that affect musical inference. a detail of an entry. L2-10 and T19 cover context preferences. The ruling adds persistence, locks and disclosure of their translation and effects on the leading reading. (Source line 93.)

- `USER_RULING_ANALYSIS_SCOPE_AND_ALTERNATIVES_2026_11_18.md`, draft 3 — Expose all three extents while keeping the selection primary. a detail of an entry. T11 already identifies all three extents. The ruling specifies their inspectability and the conditions for expanding the display. (Source line 21.)

- `USER_RULING_METHOD_AND_RESEARCH_PROVENANCE_2026_11_19.md`, draft 1 — Record inspectable method and component provenance per reading. a detail of an entry. T29 already includes provenance in each reading. Stable route versions, active components, applicability and limits specify the payload. (Source line 8.)

- `AUDIT_REPORT_013_Chen_Su_HarmonyTransformer_2019_2021.md`, draft 1 — Attention conditioned on boundary predictions. not an offer. Source. The quoted sentence reports performance differences from the authors' boundary-conditioned architecture. It supplies evidence for the design but does not itself recommend a project integration. (Source line 112.)

- `AUDIT_REPORT_013_Chen_Su_HarmonyTransformer_2019_2021.md`, draft 2 — Compound chord labels as reconciliation evidence. a detail of an entry. L2-05 covers reconciliation of factorized labels and C1 compares whole labels. The audit adds the independent versus compound contrast as supporting evidence. (Source line 114.)

- `AUDIT_REPORT_057_Filtered_Semi_Markov_CRF_2023.md`, draft 1 — Beat-measured span length. a detail of an entry. T6 already specifies a metric upper bound on admissible spans. The audit applies metric duration to construction of the candidate set. (Source line 113.)

- `AUDIT_REPORT_057_Filtered_Semi_Markov_CRF_2023.md`, draft 2 — Pitch turnover exception for off-beat spans. a detail of an entry. L2-04a and T7 cover pre-ranking span filtering. Pitch turnover sets the exception to the off-beat rejection rule. (Source line 115.)

- `AUDIT_REPORT_057_Filtered_Semi_Markov_CRF_2023.md`, draft 3 — Learned musical inputs to the span filter. a detail of an entry. L2-04a owns the learned span filter. The proposed inputs and common training objective specify its parameterization. (Source line 133.)

- `AUDIT_REPORT_057_Filtered_Semi_Markov_CRF_2023.md`, draft 4 — Tie-crossing span filter. a detail of an entry. T7 covers removal of spans before ranking. The tie, mid-beat and cross-relation examples supply particular rejection criteria whose losses need checking. (Source line 72.)

- `AUDIT_REPORT_057_Filtered_Semi_Markov_CRF_2023.md`, draft 5 — Top-k span protection. a detail of an entry. L2-04a and C0 cover filtering and survival. A conservative threshold or top-k margin is a parameter choice within this comparison. (Source line 150.)

- `AUDIT_REPORT_059_Lieck_Rohrmeier_2020_Pitch_Scapes.md`, draft 1 — Pitch-scape divergence term for candidate key. a detail of an entry. L2-02 owns multiscale tonal evidence. The displayed divergence chooses the emission score and the direction discrepancy with the code needs resolving. (Source line 100.)

- `AUDIT_REPORT_059_Lieck_Rohrmeier_2020_Pitch_Scapes.md`, draft 2 — Named musical scales for pitch-scape queries. a detail of an entry. L2-02 already queries different passage lengths. The proposed beat ranges specify windows and conjectured musical interpretations. (Source line 103.)

- `AUDIT_REPORT_059_Lieck_Rohrmeier_2020_Pitch_Scapes.md`, draft 3 — Cumulative pitch-scape evidence on a sixteenth-note grid. a detail of an entry. L2-02 owns the pitch-scape evidence. The sixteenth-note prefix accumulation specifies an implementation and limits the constant-cost claim to individual queries. (Source line 135.)

- `AUDIT_REPORT_060_Choi_2011_Optimal_Tonality_Segmentation.md`, draft 3 — Sixteen-chord cap in the tonal segmenter sketch. a detail of an entry. L2-03 owns tonal segmentation. The sixteen-chord cap bounds segment support in the sketch and needs checking on long regions. (Source line 170.)

- `AUDIT_REPORT_061_Marsden_2010_Schenkerian_Reduction_Parser.md`, draft 2 — Ten atomic operators for contrapuntal elaboration. a detail of an entry. L2-18 names structural/harmonic relations. The ten operators supply an explicit candidate vocabulary for the polyphonic elaboration grammar. (Source line 230.)

- `AUDIT_REPORT_061_Marsden_2010_Schenkerian_Reduction_Parser.md`, draft 4 — Beam width 32 for polyphonic reduction. a detail of an entry. P-J0 includes structural search. The proposed width fixes a pruning parameter for the reduction chart, outside the L2-21 chord beam. (Source line 232.)

- `AUDIT_REPORT_062_Radicioni_Esposito_2010_BREVE_BaCh_Benchmark.md`, draft 2 — BaCh chorale comparison with explicit baseline and target. a detail of an entry. S1 already names BaCh. The named baseline and performance target add an evaluation condition, contingent on label and split comparability. (Source line 161.)

- `AUDIT_REPORT_002_Masada_Bunescu_2019.md`, draft 1 — BaCh event-level benchmark. a detail of an entry. S1 already names BaCh. The named baseline and performance target add an evaluation condition, contingent on label and split comparability. (Source line 161.)

- `AUDIT_REPORT_063_Jiang_2019_Chord_Structure_Decomposition.md`, draft 2 — Encode a cadential six-four by changing the bass component. a detail of an entry. L2-07 and T24 cover cadential seam representation. Switching the bass component is a proposed encoding variant whose limitations concern resolution timing and function. (Source line 124.)

- `PHASE6_CORPUS_DISCOVERY_HANDOFF_TO_SOFTWARE_PROJECT_2026_11_19.md`, draft 1 — BPSD notated-versus-unfolded boundary fixture. a detail of an entry. NC-08 owns the BPSD lead. The movement and paired notated/unfolded coordinates specify a repeat and rounding test for its adapter. (Source line 45.)

- `PHASE6_CORPUS_DISCOVERY_HANDOFF_TO_SOFTWARE_PROJECT_2026_11_19.md`, draft 2 — S3 score attachment at pickups and meter changes. a detail of an entry. NC-04 owns the S3 lead. Checks at pickups and meter changes specify an attachment test for that corpus. (Source line 71.)

- `PHASE6_FOCUSED_DESIGN_REVIEW_PB0_PJ0_2026_12_02.md`, draft 5 — Structural feedback with an owned observation or explicit prior. a detail of an entry. T5 requires one evidence owner and L2-18 covers structural coupling. This specifies an independently owned observation or explicit structural prior for feedback. (Source line 41.)

- `PHASE6_NON_MUSIC_ALGORITHMIC_TRANSFER_SEARCH_2026_11_18.md`, draft 2 — Nested duration model for tonal regimes above chord spans. a detail of an entry. P-H0 and L2-19a/b already identify chord-duration and tonal-persistence timescales. The nested HSMM specifies their joint implementation. (Source line 24.)

- `PHASE6_PJ0_SOURCE_AND_ANNOTATION_FEASIBILITY_AUDIT_2026_11_19.md`, draft 1 — Ten-example mapping check for a joint structural-harmonic corpus. a detail of an entry. P-J0 requires a verified shared endpoint. Ten examples with protected linear and cadence cases specify the acceptance sample for the mapping. (Source line 86.)

- `PHASE6_PROGRESSION_KNOWLEDGE_IN_PASSAGE_INFERENCE.md`, draft 4 — Distinguish a missing continuation from a completed progression. a detail of an entry. T10 and T11 cover relation status and context extent. This adds a cropped progression example in which the tonic remains expected and unobserved. (Source line 26.)

- `PHASE6_TARGETED_CORPUS_GAP_SEARCH_2026_11_19.md`, draft 1 — Version audit of Dilemmadata’s 84 shared dual-analysis pieces. a detail of an entry. Dilemmadata is already registered as derived alignment infrastructure. The 84-piece paired subset specifies a version-specific disagreement audit. (Source line 72.)

- `SECOND_OPINION_002_Scoped_Constrained_Joint_Inference.md`, draft 3 — Size the joint search without assuming a fixed sparse residual. a detail of an entry. SPEC_PROPOSAL_L2 names contiguous span Viterbi decoding. Varying candidate density and dropping a fixed chorale sparsity assumption specify its sizing test. (Source line 232.)

- `AUDIT_REPORT_001_McLeod_Rohrmeier_2021.md`, draft 1 — Separate boundary filter, score and merge in the comparison. a detail of an entry. P-MB0 and L2-21 identify the modular beam method. The three independent choices specify whether and where the boundary filter, score and merge operate. (Source line 569.)

- `AUDIT_REPORT_002_Masada_Bunescu_2019.md`, draft 2 — Figured-bass and tonality comparator. not an offer. Record. Promotion of a citation into the intake's T2 tier records literature triage. The quoted line does not adopt its algorithm for inference. (Source line 134.)

- `AUDIT_REPORT_002_Masada_Bunescu_2019.md`, draft 3 — Segmental modeling foundation references. not an offer. Record. Moving Kong et al. and Muis and Lu to the T3 reference tier records background bibliography maintenance. (Source line 135.)

- `AUDIT_REPORT_003_Yang_Cwitkowitz_Duan_2023.md`, draft 1 — Chord decomposition study as a comparator. not an offer. Record. The cited intake recommendation concerns the tier assigned to a chord-decomposition study. Its methods may inform L2-05 but this passage does not itself specify a comparison design. (Source line 133.)

- `AUDIT_REPORT_014_Korzeniowski_Widmer_DurationLM_2018.md`, draft 2 — Group symbolic beam paths by recent distinct chords. a detail of an entry. L2-21 names beam search. Grouping by recent distinct chords specifies a diversity key that permits timing variations within one group. (Source line 116.)

- `AUDIT_REPORT_017_Karystinaios_CadenceGNN_2022.md`, draft 1 — Graph neighborhoods in place of manually specified cadence anchors. the quotation does not state it. Model behavior or accuracy cannot demonstrate that learned neighborhoods implement the named cadence anchors. The proposed substitution needs a controlled test. (Source line 153.)

- `AUDIT_REPORT_020_Temperley_Sleator_MeterHarmony_1999.md`, draft 1 — Require weak meter for ornamental dissonance. a detail of an entry. T28 concerns role eligibility. The audit's weak-meter restriction is a proposed extra admissibility rule for ornamental dissonance. (Source line 150.)

- `AUDIT_REPORT_020_Temperley_Sleator_MeterHarmony_1999.md`, draft 2 — Restrict candidate harmony boundaries to the lowest metric level. a detail of an entry. T6 governs permitted boundaries. Restricting them to the lowest metrical level is a particular cutoff for comparison against the project's change-point admission. (Source line 154.)

- `AUDIT_REPORT_047_Rohrmeier_Cross_2008.md`, draft 1 — Import Bach chorale chord transitions as a prior. a detail of an entry. T17 owns transition scoring. The proposed Bach-derived table supplies a particular source and estimation regime for the prior. (Source line 45.)

- `AUDIT_REPORT_047_Rohrmeier_Cross_2008.md`, draft 2 — Match the decoder's boundary grid to beat-based priors. a detail of an entry. T6 governs the boundary grid. Beat-only admission is a concrete grid choice tied to the priors' training representation. (Source line 31.)

- `reading_pass/extracts/de-la-motte-third-relations-igoa.md`, draft 1 — Keep third-relation derivation distinct from passage function. a detail of an entry. L2-12a governs canonical field semantics. Preserving third-relation derivation separately from passage function specifies a particular distinction in those fields. (Source line 41.)

- `reading_pass/extracts/igoa-functional-harmony-2017-2023.md`, draft 1 — Leave expected harmony open at a clipped boundary. a detail of an entry. T10 and T11 cover relation status and extent. The applied target remains expected when the admitted context ends before its resolution. (Source line 20.)

- `reading_pass/extracts/igoa-analisis-musical-i.md`, draft 2 — Keep expected resolution separate from realized chord and established key. a detail of an entry. T10 and T11 cover relation status and extent. The applied target remains expected when the admitted context ends before its resolution. (Source line 20.)

- `reading_pass/extracts/igoa-functional-harmony-2017-2023.md`, draft 3 — Compare six-four readings by span and resolution. a detail of an entry. T24 and T29 govern six-four interpretation and published fields. Matching span and resolution before deciding equivalence specifies a test for this seam family. (Source line 24.)

- `AUDIT_REPORT_051_Cambouropoulos_2006.md`, draft 4 — Use local melodic discontinuities to score harmonic boundaries. a detail of an entry. T13 owns boundary and metrical evidence. The LBDM local profile supplies one feature family for that score. (Source line 113.)

- `reading_pass/extracts/albrecht-shanahan-2013.md`, draft 1 — Track the score gap between the leading keys. a detail of an entry. L2-09a owns method-specific confidence calibration. The top-two global-key score gap specifies a raw diagnostic to check against reliability. (Source line 9.)

- `reading_pass/extracts/blombach_1987_phrase_cadence_study_terminology_definition.md`, draft 1 — Identify distinct fields for phrase and cadence annotation traditions. a detail of an entry. L2-12a and L2-12b govern canonical field distinctions and source-label translation. The proposed fields specialize them for competing phrase and cadence terminologies. (Source line 11.)

- `reading_pass/extracts/carsault-nika-esling-2018-ismir-chord-relationships-ace-assessment.md`, draft 1 — Keep unreduced labels and scoring rules when giving partial credit. a detail of an entry. L2-12b covers source-label translation. Saving the original labels and partial-credit map specifies the audit trail for graded comparison. (Source line 5.)

- `reading_pass/extracts/finkensiep_und_rohrmeier_-_2021_-_modeling_and_inferring_proto-voice_structure_in_fr-dec01-assessment.md`, draft 1 — Give inferred voice relations their own provenance field. a detail of an entry. T27 and T29 cover partner links and provenance. The proposed field identifies a structurally suggested link before role scoring. (Source line 5.)

- `reading_pass/extracts/igoa-analisis-musical-i.md`, draft 1 — Preserve an unresolved modal pair when the chosen extent omits decisive evidence. a detail of an entry. L2-12a covers resolved and unresolved field semantics. Preserving a tradition-specific modal pair specifies the unresolved output for a curtailed excerpt. (Source line 27.)

- `reading_pass/extracts/igoa-chromaticism-and-tonal-dispersion.md`, draft 1 — Keep labelled pitch distributions distinct from dispersion scores. a detail of an entry. L2-02 owns multiscale tonal evidence. A pitch-labelled distribution retains key identity that a transposition-invariant dispersion statistic discards. (Source line 22.)

- `reading_pass/extracts/jiang_2025_versatile_symbolic_music_music_modeling_via.md`, draft 1 — Check which harmonic fields survive pitch-content output. a detail of an entry. L2-12b owns the mapping manifest. The pitch-content output provides a concrete information-loss case for spelling, inversion and function. (Source line 11.)

- `reading_pass/extracts/ju-mec-research-273.md`, draft 1 — Audit figured-bass conversion for onset and continuation. a detail of an entry. L2-12b owns translation checks. Changes of figure on a held bass, altered signs and continuation marks specify concrete converter fixtures. (Source line 5.)

- `reading_pass/extracts/pearce-conklin-wiggins-2005-cmmr-combining-statistical-models-music-assessment.md`, draft 1 — Compare entropy-weighted model combinations only on shared outcomes. a detail of an entry. L2-09b and C5 own portfolio combination. Entropy weights and arithmetic versus geometric mixtures specify candidate policies on shared support. (Source line 5.)

- `reading_pass/extracts/rosner_narmour_1992_music_perception_harmonic_closure.md`, draft 1 — Name the closure evidence available when cadence type remains uncertain. a detail of an entry. T24 and T29 retain rival seam interpretations and published evidence. Recording observed closure cues when the label is unresolved specifies that provenance. (Source line 11.)

- `reading_pass/extracts/uehara-tojo-2025-hierarchical-neural-hsmm.md`, draft 1 — Gate higher-level changes in a hierarchical duration model. the quotation does not state it. The cited activation flag identifies a dependency but supplies no operative rule for when a higher-level transition becomes admissible. Preserve that missing definition as a question. (Source line 12.)

- `reading_pass/extracts/wang_2020_pop909_pop_song_dataset_music_arrangement.md`, draft 1 — Audit how POP909 beat, key and chord references were made. a detail of an entry. The POP909 paired-input draft identifies the collection. Verifying how beat, key and chord references were generated specifies its measurement prerequisites. The corresponding ledger lead is PRIMA and Jiang et al. candidate sources. (Source line 5.)

- `reading_pass/extracts/wingfield-2008-beyond-norms-and-deformations.md`, draft 1 — Compare soft formal expectations across genre and historical period. a detail of an entry. P-J0 explicitly requires repertoire-, genre- and period-stratified formal priors. The proposed comparison varies those axes and retains rivals. (Source line 31.)
