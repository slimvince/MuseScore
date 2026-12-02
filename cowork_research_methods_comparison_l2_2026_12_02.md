# The external research's two methods, P-A0 and P-X0, compared with our L2 — 2026-12-02

> **STATUS: DOCUMENTATION ONLY.** Step 1 (b) of Ruling 1 "A" (`records/cowork/rulings/cowork_rulings_2026_12_02_research_comparison_procedure_sitting.md`, §0 lines 19–24 and §1 lines 36–40).
> This file adopts nothing from the research and changes no algorithm and no specification. The currently decided
> method is the one the derived L2 specification (`cowork_derived_specification_l2_2026_10_10.md`) and `FRAMEWORK.md`
> state. Written by the Cowork sitting that booted on handoff entry 1420, model `claude-opus-5-5`.
>
> **Corrected the same day (16:27 onwards) on the user's rulings of 16:21–16:26**, recorded in
> `records/cowork/rulings/cowork_rulings_2026_12_02_parallel_paths_sitting.md`: inside the product's one entry to
> inference, parallel methods that give differing or incompatible readings are not forbidden. Where this file said
> "ruled on our side", it now says "our current method rules otherwise": the cited statement governs our current
> method, and the research's alternative stays a candidate parallel method unless a product-wide rule excludes it.
> §0 gains the paragraph saying so, and §9's first paragraph is replaced, its former wording kept beneath it.

## 0. What was compared, and how to read this file

**The two research methods.** Both come from the research now owned by this project (the ruling record, Ruling 2,
lines 44–48). They are a matched pair the research built for one question: does keeping alternative note-role
readings open *while* the harmony is being chosen give better harmony than choosing the harmony first and explaining
the notes afterwards (P-X0 line 30)?

- **P-A0** (`C:\s\ms-antigravity\PHASE6_PA0_C0_BASELINE_CONFIGURATION_REVISION_3_2026_11_23.md`, configuration
  `PA0-C0-B-v1`) is the role-free reference. It ranks whole harmonic readings with a score that may not use note roles
  at all, and only after ranking attaches a fixed, rule-based explanation of each note (P-A0 lines 19 and 123).
- **P-X0** (`C:\s\ms-antigravity\PHASE6_PX0_CANDIDATE_SPECIFICATION_FROZEN_2026_11_23.md`, frozen revision 5) is
  the coupled candidate. It reuses P-A0's harmonic score unchanged and adds a note-role part, so that alternative
  role readings of each note take part in ranking (P-X0 lines 36 and 143).
- The third file, `INDEPENDENT_FREEZE_ACCEPTANCE_PX0_2026_11_23.md`, records that P-X0's text passed review, and
  states that this is not evidence that P-X0 improves inference and that no parameter value has been supplied
  (acceptance line 19).

**Our side.** The derived L2 specification, read at the statement each term needs. In this file "L2-S*n*" is a
statement of that specification; "OQ-L2-*n*" is one of its open questions; DP-N, DP-O and DP-Q are open design points
of `FRAMEWORK.md`'s charter (not read here; named as the L2 specification and the answers file name them).

**The three verdicts** (Ruling 1 "A", ruling record lines 20–21):

- **SAME** — the research term and our statement say the same thing in substance.
- **DESIGN DIFFERENCE** — the two specify different things. Each such row says whether our side has already ruled
  the point (the statement cited) or says nothing about it, in which case the row is marked **UNSETTLED** and is not
  filled in.
- **EMPIRICAL** — the difference is a claim about which choice gives better readings. It goes to the
  measurement-design phase, not to a ruling.

A row can carry more than one verdict when one research term has parts that sort differently.

**What "our current method rules otherwise" means** (added on the user's ruling of 16:24, see the banner). The cited
L2 statement decides how our current method works. It does not shut the research's alternative out of the product:
inside the one entry to inference, a parallel method that yields differing or incompatible readings is admitted
unless a rule that applies to the whole product excludes it. The one such rule met in this file's subject is that no
language model runs in the product (`records/cowork/rulings/cowork_rulings_2026_11_07_llm_test_only_sitting.md`,
Ruling 1); neither P-A0 nor P-X0 uses one. Where each alternative is placed is decided by the placement procedure,
`cowork_research_placement_procedure_2026_12_02.md`.

**Citations.** Every line number below is the line read in place by this sitting. "P-A0 *n*", "P-X0 *n*" and
"acceptance *n*" are lines of the three research files; "L2 *n*" is a line of our L2 specification. **[reading]**
marks this sitting's inference rather than something a cited line says.

---

## 1. The overall design

| # | Research term | Research says | Our L2 says | Verdict |
|---|---|---|---|---|
| T1 | Note roles in ranking | P-A0: roles can neither rerank nor alter harmony; explanations run after ranking (P-A0 19, 123). P-X0: role readings stay open during decoding and are pooled into harmonic mass (P-X0 30, 36, 224). | Assignments are part of the one decision, made inside the candidate score, never by a detector that runs first (L2 998–999). The ruling on the pedal reading: a reader choosing among stored alternatives after the decode "does not carry into L2's specification" (L2 1019–1026). | **Against P-X0: SAME in principle** — both decide note roles inside the score. **Against P-A0: DESIGN DIFFERENCE: our current method rules otherwise** (L2-S23 and its pedal ruling). **EMPIRICAL:** whether coupling gives better harmony is exactly the research's question (P-X0 30) and the subject of its comparison C7. |
| T2 | What is ranked: harmony pooled over roles | P-X0 ruling P2: distinct harmonic readings ("harmonic signatures") ranked by mass summed over all their role assignments; role readings ranked only inside each harmonic reading (P-X0 21, 243–244). Roles are kept out of the harmonic signature (P-X0 237). | A reading has four parts, the fourth being an assignment for every sounding event; the search's unit is the whole reading (L2 120–125). Mass is normalised over whole readings (L2 1470–1471). A span-rival's mass is the total mass of the whole readings containing that span "with that start, that end and that reading of it" (L2 1687–1689). Ranked whole readings are published (L2 1739–1740). | **DESIGN DIFFERENCE.** As written, our L2 ranks whole readings that include their assignments [reading: S1 makes the assignments part of the reading, so two readings differing only in one note's assignment are two readings]. Whether L2 also publishes a harmony-only mass summed over assignments is **UNSETTLED**: no statement read asks for it or bars it. |
| T3 | Alternative spellings and ties from Layer 0, with a notation prior p(z), summed over | Each reading is weighted by a prior over Layer-0 spelling/tie alternatives, applied outside the harmonic score and summed over (P-A0 36–38, 135; weights pending, P-A0 172; P-X0 38). | An event is a chord tone only if its spelled pitch class is in the chord (L2 497): one spelling per event. An enharmonic allowance for chord-tone membership is open as OQ-L2-1 (L2 513). L2 never re-derives an L1 fact (L2 2031). | **DESIGN DIFFERENCE as far as L2 shows.** Whether our L0 or L1 publishes spelling alternatives was not read (outside this step's reading limit): **UNSETTLED** at that layer. |

## 2. Inputs, boundaries and search

| # | Research term | Research says | Our L2 says | Verdict |
|---|---|---|---|---|
| T4 | Inputs from L0 and L1 | Layer-0 notes, spellings, ties, voices, bass evidence; Layer-1 event boundaries, boundary evidence, metric status (P-A0 26–27). | A boundary is one of L1's change points (L2 541). Metric strength class enters as a term (L2 561–563). Notated boundary evidence enters as terms (L2 594–596). Voice-leading evidence comes from L1's per-voice relations (L2 1035–1038). | **SAME** in substance. |
| T5 | One owner for each piece of evidence | Each score part has exactly one evidence owner; metric evidence only in the metric part, duration only in the duration part (P-A0 50, 86). Metric observations carry no extra credit in the role part, "ensuring zero duplicate scoring" (P-X0 164). | Metric strength enters the boundary term (L2 561); duration and metric position enter assignments as terms (L2 1074–1075); the span content term has duration-weighted and metric-weighted forms (L2 1337–1339). All weights are fitted together, discriminatively (L2 1586–1588). | **DESIGN DIFFERENCE.** Our L2 lets the same metric evidence enter several terms. A rule of single ownership is **UNSETTLED** on our side: no statement read requires or bars it. [reading: for the research the rule serves attributing a C7 difference to one cause (P-X0 296).] |
| T6 | Which boundary sets are allowed; maximum span length | Candidate spans lie between grid boundaries, under a maximum extent (P-A0 56); the maximum is 16 quarter notes (P-A0 163). | Any subset of L1's change points may be a reading's boundary set; a maximum span length is admitted only for tractability and is set no shorter than the longest span any annotation of the grading repertoire writes (L2 401–405). | **SAME** in form. **EMPIRICAL:** whether 16 quarter notes meets L2-S7's condition was not checked. |
| T7 | A learned span filter before ranking | P-A0 removes candidate spans with a learned conservative filter; it must publish what it loses (P-A0 59, 65; type at 168). | The search is exact, or prunes only by a bound that provably cannot discard a reading that could beat a kept one; no beam on partial scores (L2 1493–1496). No reading is discarded before the whole working span has been scored (L2 1827). | **DESIGN DIFFERENCE: our current method rules otherwise** (L2-S36, L2-S43; where exactness is unaffordable, OQ-L2-8, L2 1495–1496). P-A0's unfiltered reference arm (P-A0 58) is the one that matches our rule [reading]. **EMPIRICAL:** how much a filter loses is what the research's comparison C0 measures (P-A0 65). |
| T8 | Loss reporting | Exactness is stated relative to the support searched; filtering loss, search loss and unshown mass are reported separately and never renormalised away (P-A0 141–145; P-X0 301). | Below the top effort setting the cut-off and the withheld mass per span are published with the rivals (L2 1771–1772). A loop stopped by the safety cap is marked truncated (L2 930–931). | **SAME** in principle: losses are published, not hidden. |
| T9 | A bounded search for note-role partners: a time horizon W and a capacity V | Partners are looked for only within a horizon W counted in metric beats, with a same-voice fallback (P-X0 260–261). Open obligations are limited by a capacity V; an obligation not admitted closes as overflow and loses its credit, without failing the harmony (P-X0 272, 280). | The elaboration term reads an anchor in the adjacent span's reading (L2 1367–1370); its premise is that elaborations cross at most one boundary, with a long pedal point named as the false-negative path (L2 1382). The following note of an event is read from the next onset's relation in the same voice (L2 1038–1039). | **DESIGN DIFFERENCE.** Our L2 reads an elaboration's partner from the adjacent span, on the premise that elaborations cross at most one boundary; it states no metric horizon. A limit on the number of open obligations is **UNSETTLED** on our side: no statement read speaks of one. **EMPIRICAL:** which bound loses fewer true relations. |
| T10 | Status of a relation: observed, censored, unreached within the horizon, absent, overflow | Five exclusive status tokens per relation; any required relation absent, overflowed or unreached fails the role and annuls all its credit (P-X0 167–176). P-A0 reports a cadential six-four's resolution as observed, censored, absent or contested (P-A0 115–118). | L2 asks for more music at the edge of the working span until its in-span publication stops changing (L2 924–929). Every published item carries its establishment status (L2 1934). | **DESIGN DIFFERENCE.** At the edge, our L2 enlarges the context where the research marks a relation censored [reading: the research's context C is fixed, ours grows]. A per-relation status vocabulary for assignments is **UNSETTLED** on our side. |
| T11 | Extents: the selected span S, the inference context C, the display extent D | Moving S with C fixed changes no score (P-A0 41; P-X0 41–44). D is the smallest interval holding S and the evidence for the reading's claims (P-X0 239). | The publication covers exactly the working span, and the result after any sequence of enlargements equals one fresh run over the final span (L2 2067–2068). | **SAME** in purpose (the answer does not depend on how the analysis got there). **DESIGN DIFFERENCE** in frame: ours has no fixed C (T10). A display extent D is **UNSETTLED** on our side: no statement read defines one. |
| T12 | Age caps on spans, phases and keys | None (P-X0 267). | No cap stated beyond L2-S7's tractability maximum (L2 403–405). | **SAME.** |

## 3. The score

The research's harmonic score is a sum of nine named parts (P-A0 74–83); P-X0 multiplies in a role prior and a
role increment (P-X0 134, 139–140). Our candidate score is a sum of span terms and adjacent-pair terms (L2
1282–1286). **Additive form: SAME.** The parts, one by one:

| # | Research term | Research says | Our L2 says | Verdict |
|---|---|---|---|---|
| T13 | `boundary`, `metric`, `duration` | Boundary placement, metric alignment and span-length preference as separate parts (P-A0 90, 95–96). | Boundary evidence and metric class as terms (L2 561, 594); regularities of harmonic rhythm or span length are terms, never admission rules (L2 401–403). | **SAME** in role (for the single-owner rule, see T5). |
| T14 | `construction`: fit of the sounding notes to the chord | A sum over sounding note occurrences of a role-neutral fit (P-A0 103–105). | The span content term counts what sounds and does not belong (purity) and what belongs and does not sound (coverage), coverage being a cost, never a requirement (L2 1336–1340). | **DESIGN DIFFERENCE:** ours also charges missing chord members; the research's construction part, as defined at P-A0 103, sums only over notes that sound. **EMPIRICAL:** whether the coverage cost helps. |
| T15 | `bass` | Agreement of bass evidence with the proposed root and inversion, with an inversion preference (P-A0 92). | The figure is decided in the reading as the structural bass, with a term relating it to each slice's lowest sounding pitch, weighted by duration and metric strength (L2 1168–1171). | **SAME** in role. |
| T16 | `tonal_context` and the key vocabulary | Local key compatibility (P-A0 93); 24 keys, 12 major and 12 minor (P-A0 160). | Tonality vocabulary: spelled tonics in two modes, major and composite minor (L2 332–333). Tonality terms read the proposed chords and a recency-weighted account of sounded degrees, not a global profile (L2 849–851). Tonality persistence, tonality–chord cost and progression terms (L2 1404–1408). | **SAME** in role. **DESIGN DIFFERENCE: our current method rules otherwise**, in the vocabulary (L2-S6: spelled tonics, where the research's 24 keys carry no spelling). |
| T17 | `transition` and open transitions | Compatibility of consecutive states (P-A0 94); every transition admitted and weighted, none excluded (P-A0 162; P-X0 159). | No chord is excluded under any tonality; foreign chords cost more (L2 206–207). A progression term on adjacent chords read as degrees (L2 1407–1408). | **SAME.** |
| T18 | The written key signature | No key-signature part is listed among the nine (P-A0 74–83). | The key signature is one term, a weak prior acting at the start and at each signature change, never a constraint (L2 696–699). | **DESIGN DIFFERENCE: our current method rules otherwise** (L2-S17). |
| T19 | `user_prior` | Present but fixed at zero (P-A0 98; P-X0 154). | No user-prior term in the statements read. | **SAME** in effect. |
| T20 | Where the weights come from | P-X0's role prior shares are set by hand: equal shares within each row as the primary configuration, and a hand-judged set as a locked sensitivity check (P-X0 104, 116–124). The cadential six-four licence is a declared constant (P-A0 97). | Every weight is fitted from annotated music, not set by hand; the combination weights are fitted discriminatively to the graded measure (L2 1586–1589). | **DESIGN DIFFERENCE: our current method rules otherwise** (L2-S38). **EMPIRICAL:** whether fitted shares beat equal ones. |
| T21 | A sign constraint on the role credit | The role increment is constrained never to be negative (P-X0 162). | Weights fitted, with no constraint on sign stated (L2 1586–1590). | **UNSETTLED** on our side. **EMPIRICAL:** whether the constraint helps. |
| T22 | Credit for an elaboration whose partner lies across a boundary | Relation credit for observed preparation, resolution, approach and departure (P-X0 164). | The elaboration term reads the adjacent span's reading, so the score is not the "weak" semi-Markov form (L2 1367–1370). | **SAME** in purpose. |
| T23 | Parallel copies of one relation in several voices | Shared evidence counted once; surviving parallel copies divide the credit (P-X0 181–185). | Nothing in the statements read. | **UNSETTLED** on our side. |

## 4. The cadential six-four

| # | Research term | Research says | Our L2 says | Verdict |
|---|---|---|---|---|
| T24 | One "licensed seam" or two rival readings | P-A0's profile S-A reads a licensed cadential six-four as one span carrying both the surface chord (I6/4) and its function (V) (P-A0 112), charged once for duration (P-A0 95). The 4–3 and 6–5 motion earns nothing in the harmonic score (P-A0 46, 97); in P-X0 it is credited only through the role part (P-X0 193–195), the fourth and sixth taking the role "seam-displacement" (P-X0 72). | Admitted under at least two readings carried as rivals: a tonic chord in second inversion, and a dominant with the sixth and fourth above its bass as elaborations. Which is principal is not decided; the charter records it as underived (DP-N) (L2 1220–1223). | **DESIGN DIFFERENCE:** our L2 carries two rival readings where the research has one reading carrying both labels. [reading: P-X0's seam-displacement roles match, in substance, the elaborations of our second rival.] Which theory is principal is already open as DP-N: not a new question. |

## 5. The elaborations (note roles)

| # | Research term | Research says | Our L2 says | Verdict |
|---|---|---|---|---|
| T25 | The inventory of roles | chord-support, passing, neighbour, suspension, anticipation, pedal, seam-displacement, appoggiatura, retardation, unknown (P-X0 66–75). Escape tone is evaluated but only as a diagnostic, reported as unknown, with no share and no credit (P-X0 78). | Passing, neighbour, suspension, anticipation, appoggiatura, escape tone, pedal point, and an explicit unclassified elaboration; retardation is a suspension that resolves upward (L2 429–431). | **SAME** in name and outline for passing, neighbour, suspension, anticipation, appoggiatura and pedal (the detailed definitions were not compared). Retardation: **SAME** in substance, named differently. Escape tone: **DESIGN DIFFERENCE: our current method rules otherwise** (L2-S8 admits it). Seam-displacement: see T24. [reading: P-X0's `unknown` is also the fallback for a failed role (P-X0 75), which our "unclassified elaboration" is not stated to be; the two are close but not the same.] |
| T26 | Step and leap measured on the spelled scale | Step and leap counted in spelled diatonic degrees; a same-letter chromatic inflection reports as unknown (P-X0 52–56). | Per-voice relations carry the spelled melodic interval (L2 1037). | **SAME** in input. How a chromatic inflection is classified is **UNSETTLED** on our side. |
| T27 | How the partner note is found | Fixed lookups per role, including "a phase change alone supplies no pedal link" (P-X0 59–63). | The following note is the next onset's preceding-note relation in the same voice; where a voice is chordal, L2 has no successor and does not construct one (OQ-L2-9) (L2 1038–1041). | **SAME** in purpose. Our known gap is already open as OQ-L2-9. |
| T28 | Admissibility rows: which roles a note may take, by whether it is attacked or carried and whether it is a chord member | Seven rows K1–K5 fixed before any role is drawn; for example an attacked chord member may only be chord-support or unknown (P-X0 94–101, 108). | An event is a chord tone only if its spelled pitch class is in the chord (L2 497). A reading type some analyst writes and the rule does not admit is excluded only by a named ruling carrying its ceiling cost (L2 162–166). | **DESIGN DIFFERENCE.** The research restricts roles by occurrence type; our L2 states no such restriction, and under L2-S2 any restriction of what is admitted would need a named ruling carrying its ceiling cost. Rows as such are **UNSETTLED** on our side. |

## 6. What is published

| # | Research term | Research says | Our L2 says | Verdict |
|---|---|---|---|---|
| T29 | The fields of a published reading | P-A0: spans, construction, root, bass and inversion, local key, function, seam account, provenance, search-bound status, unshown mass (P-A0 41). P-X0 per displayed reading: harmonic reading and its mass, the lead role reading and its mass, other role readings, unshown mass, provenance and search diagnostics (P-X0 246–252). | L2 publishes the segmentation, tonality and chord per span, assignments per event, rivals with mass, the cut-off and withheld mass, the tie flag and rule, and provenance; no term value, weight or partial score crosses (L2 1927–1933). L2 decides degree, quality, figure and applied target and publishes no chord symbol (root, quality, bass note): that is L3's read-off (L2 1150–1152). | **SAME** for the content both have. **DESIGN DIFFERENCE: our current method rules otherwise**, in where the root and chord symbol are produced (L2-S27: at L3). A function label beyond degree is already open as DP-O (answers file §3, item 3a). Role readings ranked inside one harmonic reading: **UNSETTLED** on our side (with T2). |
| T30 | Ties | Broken for presentation by fewest costed boundaries, then a canonical order; ties reported as ties (P-X0 245). | Equal scores get equal mass; the principal is chosen by a declared deterministic rule that the publication names, and the tie is flagged (L2 1828–1830). | **SAME** in principle. Which rule ours declares is not fixed in the statement: the research's rule is one candidate. |
| T31 | No complete reading | If no complete connected reading exists in the searched support, the result is `no_complete_reading` (P-A0 126). | No chord is excluded under any tonality (L2 206) and any subset of change points may be a boundary set (L2 401). An empty sounding set is handled by extending the neighbour or a "silent" chord field (L2 1871–1873). "No chord" for a sounding span is open as DP-Q (L2 1873–1875). | **DESIGN DIFFERENCE** [reading: under L2-S3 and L2-S7 a complete reading always exists, so ours has no counterpart failure; the research's arises from its finite vocabulary and its filter]. DP-Q already open. |
| T32 | What mass means | Nothing is fitted or validated (P-X0 299; acceptance 19). | Until a reliability map is fitted, mass is a model quantity, not a calibrated probability, comparable only within one publication (L2 1689–1691). | **SAME.** |
| T33 | Layer 3 may not rerank | L3 claims may not rerank (P-A0 48); L3 may explain but not silently rerank (P-X0 45). | L2 consumes nothing L3 publishes; the dependency is one-way (L2 2105–2107). | **SAME.** |
| T34 | The chord vocabulary | 35 spelled roots; nine qualities (four triads, five sevenths); four bass positions; Roman-numeral classes I–VII plus applied V and V7 to every degree whose triad is major or minor, other than I (P-A0 157–161). | At least the four triads on every diatonic and altered degree, the five sevenths on every degree, the Neapolitan, the three augmented sixths, every figure (L2 233–237); the applied target is a chain of any depth up to a ceiling ruling (L2 314–316). | **DESIGN DIFFERENCE: our current method rules otherwise** (L2-S4, L2-S5). [reading: a reading that uses a Neapolitan or an augmented sixth is outside P-A0's vocabulary, which L2-S2's admission test would count as a ceiling cost.] |

---

## 7. The answers file's items 2c and 4b

These two were passed to this step by `cowork_interface_questions_answers_2026_12_02.md` §3 (lines 212 and 215).

- **2c — a per-reading record of supporting evidence, other than L2's scoring quantities.** What the research has:
  when a role attempt fails, its family, each relation's status and the horizon-unreached provenance are still kept
  in the explanation record (P-X0 176), and each displayed reading carries its role readings,
  provenance and search diagnostics (P-X0 246–252). What we have: assignments per event, each published item with its
  establishment status, and no term value or partial score crossing (L2 1927–1934). [reading: a per-assignment record
  of which partner note supports it, and with what status, is evidence about the music rather than a scoring quantity,
  so L2-S45's bar would not stop it.] Whether L2 publishes such a record is **UNSETTLED**. It is a design question
  (see §9). It is related to T2, T10 and T29.
- **4b — publishing and comparing several methods.** The research runs six arms over one common support (P-X0
  218–224), and keeps a secondary ordering for inspection (P-X0 252). Our masses may be compared only within one
  working span's publication (L2 1690–1691). Publishing several methods' readings side by side is **UNSETTLED**. It
  arises only if more than one method is run, so it belongs to the measurement-design phase first (§8), and becomes a
  design question only if more than one method is shipped.

---

## 8. Pointer list of measurement-design inputs

Pointers only, and nothing is adopted. The P-A0, P-X0 and acceptance lines were read; the handoff lines were located
by search and not read in full. "Handoff *n*" is a line of
`C:\s\ms-antigravity\PHASE6_SOFTWARE_PROJECT_HANDOFF_2026_12_02.md`, located by a search of that file's headings and
of the words corpus, C7 and the method names.

1. **C7, the matched comparison of P-X0 against P-A0 and its other arms.** P-X0 34–36 (the arms in outline), 218–224
   (the six arms R0–R4), 296 (when a difference may be attributed to coupling), 299–301 (prerequisites: a frozen
   parameter artifact, separated training, development and test corpora, loss reporting). The handoff's conditions
   before C7 runs: handoff 33–35 and 86. Parameters still pending: acceptance 19.
2. **C0, the filtered-against-unfiltered comparison of P-A0.** P-A0 58–65 (the two arms, the single difference, the
   filter's required recall reports).
3. **Caution for C7's reading.** Pooled harmonic masses differ between a suspension and a seam-displacement because
   their prior shares differ (P-X0 198).
4. **The deterministic single-assignment arm R2 and its precedence order** (P-X0 226–234): an arm of the comparison,
   not part of our L2 or of P-X0's main method.
5. **The six protected diagnostic cases** the search must log (P-X0 283–289).
6. **The corpus leads.** The handoff's corpus section, handoff 50–59, with its links at line 59; the known limits on
   C7 and the corpus, handoff 86.
7. **The other methods.** Handoff 41–45 (P-AF, P-AK, P-AP, P-AN, P-B0, P-J0, P-M0, P-N0, P-H0, P-T0, P-R0, P-G0 and
   the L2-18 formal cue), with links at line 48; their compatibility notes against FRAMEWORK, handoff 67–71; their
   known gaps, handoff 87.
8. **The empirical rows of this file**, as hypotheses a measurement could test: T1 (coupling), T6 (the maximum span),
   T7 (filter loss), T9 (horizon against adjacency), T14 (coverage cost), T20 (fitted against hand-set shares), T21
   (the sign constraint).

---

## 9. For the user: the design differences, sorted by whether our record already answers them

**No algorithm or specification change is proposed or decided by this file.** The currently decided method is as
the derived L2 specification states it.

**Where our current method rules otherwise** (the research differs from the statement cited): T1 against P-A0
(L2-S23 and its pedal ruling), T7 (L2-S36, L2-S43), T16's key vocabulary (L2-S6), T18 (L2-S17), T20 (L2-S38), T25's
escape tone (L2-S8), T29's chord symbol at L3 (L2-S27), T34 (L2-S4, L2-S5). Each statement stands for our current
method. Each research alternative is a candidate parallel method in the product's inference, since no product-wide
rule excludes it (§0). The research offers no measured result for any of them (acceptance 19), so none replaces our
current method; where each goes is decided by the placement procedure, and a building block or path is retired only
by the measured test that procedure states.

*Former wording of this paragraph, kept (#12):* **Already ruled on our side** (the research differs; our statement stands): T1 against P-A0 (L2-S23 and its pedal ruling), T7 (L2-S36, L2-S43), T16's key vocabulary (L2-S6), T18 (L2-S17), T20 (L2-S38), T25's escape tone (L2-S8), T29's chord symbol at L3 (L2-S27), T34 (L2-S4, L2-S5). The research offers no measured result for any of these: its own acceptance says it is not evidence that P-X0 improves inference (acceptance 19). [reading: under the standing rule of 2026-10-07, a design rule holds until there is reason to suspect that breaking it would improve inference, and then it is tested by measurement; so these need no ruling now, and where they carry an EMPIRICAL verdict they are on the pointer list, §8 item 8.]

**Already open, not new:** T24 (DP-N), T29's function label (DP-O), T31 (DP-Q), T27 (OQ-L2-9), T7's unaffordable
case (OQ-L2-8).

**UNSETTLED on our side — the real design questions this comparison found:**

1. **T2 with 2c and T29:** whether L2 publishes, beside its ranked whole readings, a harmony-only mass summed over
   assignments, role readings ranked inside each harmony, and a per-assignment record of its supporting partner and
   relation status.
2. **T5:** whether one piece of evidence (for example metric strength) may enter several terms, or must have one
   owner.
3. **T9 and T10:** whether partner search has a limit on open obligations, and whether assignments carry a
   per-relation status vocabulary.
4. **T28:** whether roles are restricted by occurrence type (attacked or carried, member or not); under L2-S2 that
   would need a named ruling carrying its ceiling cost.
5. **Smaller:** T11's display extent, T21's sign constraint, T23's parallel copies, T26's chromatic inflection, T30's
   tie rule, T3 at L0/L1.

6. **Raised by the user's ruling of 16:24:** the specification statement admitting parallel methods behind the
   one entry to inference, how readings from different methods are weighed against each other, and a sentence on
   principle #6. These are set out in `cowork_research_placement_procedure_2026_12_02.md` §5.

[reading, the user's to overrule: none of these blocks anything now. Items 1 and 3 decide what L3 can explain and
what C7 could compare, so they are the first to need a ruling when the measurement-design phase opens; the others
can wait for the phase that needs them.]

---

*Written 2026-12-02 by the Cowork sitting that booted on handoff entry 1420, model `claude-opus-5-5`.*
