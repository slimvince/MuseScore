> Moved here unchanged from `CLAUDE.md` on 2026-12-08 (Ruling 1 of
> `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`, stage 1, R1). The text below is
> the section as it stood in `CLAUDE.md`; references in it to "this file" mean the former whole `CLAUDE.md`. Its
> wording governs; the core `CLAUDE.md` only points here.

## Conventions

- American English throughout — "analyzer" not "analyser"
- No confirmation prompts between analyse → implement → build → test steps
- Commit only when explicitly asked
- never hallucinate or guess, verified facts only - better ask first if unsure.
- **NEVER WORK FROM MEMORY INSTEAD OF DOCUMENTED FACTS (user-directed, 2026-07-28; binds Cowork
  and CC equally).** No assertion, design, decision, dispatch or report may rest on recalled or
  inferred content when a documented source exists. Open the primary source and cite it
  (file:line). This is STRONGER than the no-guessing rule above and is not satisfied by being
  right: correct memory is indistinguishable from incorrect memory without checking, so "I was
  probably right" is not a defence — and the check is what surfaces the parts the memory did not
  contain. **Where the primary source is:** how a layer *should* work → **that layer's section in
  `ARCHITECTURE.md`** (the primary place such decisions are recorded — not exclusively, but
  first); a ruling → the ratified `cowork_*` decision document and its dated amendments (and, once
  it exists, the decisions register, OI-208); current state and baselines → `STATUS.md` and
  `CLAUDE.md` gate block (A); an open issue → the `OPEN_ITEMS.md` INDEX and its detail file;
  what the code does → the code. *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M5-1 — reason: the founding instance of 2026-07-28, where a session reasoned from its memory of the Layer-2 specification without opening it.)* The primary source was more specific than
  the memory of it, which is the general case, not the exception.
- **No self-invented labels, abbreviations, numbering schemes, or jargon** — in documents,
  register rows, commit messages, and conversation alike. Use the name a thing already has
  in the repository; if it has none, describe it in plain words. (User-directed, repeatedly;
  recorded 2026-07-11.)
- **THE WRITING STANDARDS LIVE IN `cowork_design_doc_template.md` — read it before writing any
  specification, design document, decision surface, or anything presented to the user.** Two
  standards: **predicates must be qualified** (user, 2026-06-24 — every two-place word names its
  argument; the mechanical check is to force the word to be followed by the thing it points at,
  and a phrase the prose cannot supply is a hole), and **defined terms, plain vocabulary, no
  shorthand** (user, 2026-07-02 — a terms table with nothing used before its row; no invented
  synonyms; no insider compression, a jargon handle only after its rule has been stated; inherited
  prose audited as hard as new). That file also carries the fourteen-section document structure,
  the status-banner convention, and the implementation/test locator rule. It is the ONE home for
  writing standards; the entry below sharpens its rule 5 and does not replace it (#6).
- **MUSIC-THEORY WORDS ARE RESERVED FOR THEIR MUSIC-THEORY MEANING (user-directed, 2026-07-28;
  sharpens `cowork_design_doc_template.md` rule 5 of 2026-07-02, whose own examples were *key*,
  *bar* and *measure* — that rule said one declared sense per document; this makes the choice
  mechanical rather than per-document. Binds Cowork and CC equally.)** Any term that coincides even slightly with music theory is used
  ONLY in its musical sense. This is a music-analysis system: an ambiguous domain vocabulary makes
  every document harder to read and every specification easier to misapply. The generalization of
  the "instrument" case — that word means a violin, not a measurement script; say *measurement
  tool*, *check*, *script*, or *generator*. Where a collision already exists in the tree it is NOT
  renamed unilaterally: the pass is scoped and ratified as its own work item (some names carry
  correspondence to the published research the design is grounded in, #1/#2, so the rename is a
  decision surface, not a sweep). But **no NEW collision is introduced**, and **anything written
  for the user avoids the collided sense entirely.** Known collisions in current use, as the
  starting inventory: *instrument*, *score* (numerical vs musical), *key* (map key vs tonality),
  *measure* (to measure vs the bar), *stem* (filename stem vs note stem), *note* (annotation vs
  pitch event), *mode* (operating mode vs musical mode), *tie* (score tie-break vs notated tie),
  *dynamic* (dynamic programming vs dynamics), *register* (issue register vs pitch register),
  *beat* (to defeat vs the pulse), *scale* (to scale vs the collection), *figure* (a reported
  figure vs figuration), *interval* (confidence interval vs pitch interval), *resolution* (of
  detail vs of a dissonance), *sharpen* (to refine vs to raise a pitch), *flat* (a flat profile vs
  the accidental), *root* (root cause vs chord root), *part* (a portion vs a musical part), *rest*
  (the remainder vs the silence).
  **THE DISAMBIGUATION CONVENTION (user-directed, 2026-07-28) — one rule covering every case:
  THE BARE WORD ALWAYS CARRIES THE MUSICAL MEANING; EVERY NON-MUSICAL USE IS EXPLICITLY
  QUALIFIED.** Bare *score* is the music — the numerical sense is always *candidate score* /
  *content score* / *total score*, never bare. Bare *key* is tonality — the other is *map key* /
  *cache key* / *lookup key*. Bare *measure* (noun) is the bar — the gauging sense is
  *measurement* (the verb "to measure" is unambiguous and stays). Bare *note* is a pitch event —
  the other is a *remark* / *annotation* / *entry*. Bare *mode* is the musical mode — the other is
  *operating mode*. Bare *register* is pitch register — the other is *the open-items register*, in
  full. Bare *tie* is the notated tie — the other is *tie-break*, always compound. Bare *dynamics*
  is the musical marking — the other is *dynamic programming*, always in full. Likewise *stem*
  (note stem; the other is *file name* / *piece identifier*), *interval* (pitch; the other is
  *uncertainty range*), *figure* (figuration; the other is *number* / *value*), *resolution*
  (harmonic; the other is *level of detail*), *scale* (the collection; the other is *grows with*),
  *beat* (the pulse; never a verb for "outperformed"), *root* (chord root; the other is
  *underlying cause*), *rest* (the silence; the other is *remainder*), *part* (musical part; the
  other is *portion* / *component*), *flat* (the accidental; the other is *featureless*),
  *instrument* (a violin; the other is *measurement tool* / *check* / *script*). This makes the
  eventual cleanup a BOUNDED job rather than a rename: much of the tree already complies by
  accident (`totalScore`, `content score`, `segmentContentScore` are qualified already), so only
  the BARE uses in a non-musical sense need touching.
  **★ WHAT HAPPENS TO A NAME BORROWED FROM THE PUBLISHED RESEARCH, AND IN WHAT ORDER THE CLEANUP
  RUNS (user-ruled 2026-08-09; the ruling record is `records/cowork/rulings/cowork_rulings_2026_08_09_fifth_stop.md`,
  Ruling 30).** The block above says the existing tree is not renamed unilaterally and that the
  pass is a decision surface rather than a sweep. It does not say what a session does with a term
  that carries correspondence to the research the design is grounded in, and it does not fix the
  order — both are settled here. **A RESEARCH-TIED NAME IS NOT RENAMED (#1/#2), AND IS GOVERNED BY
  TWO TIERS.** *(i)* At the **INTRODUCTION SITE** — where the public research is actually
  discussed, which is expected to be one or very few places — the collision is EXPLAINED and our
  decided synonym STATED; the term standing there with that statement is conformant. *(ii)* **Every
  subsequent use** of the research term outside our own vocabulary carries a **compact inline
  annotation referencing the research**; such a use is conformant if and only if it is annotated,
  and an **unannotated repeat use is a flag**. *Why the second tier is the load-bearing one:* a
  rule stated as *research terms are not renamed* and nothing else reads as a licence to leave them
  bare, which reproduces the ambiguity the whole convention exists against — the reader who meets
  the term at its fiftieth use never meets the introduction site. **AND THE ORDER OF THE CLEANUP IS
  FIXED: NO TREE-WIDE RENAME.** The derived inventory comes first; the user then rules **per-word
  batches**, **governing surfaces first** (`CLAUDE.md`, `ARCHITECTURE.md`, the signed
  specifications), with **code identifiers** and **research-tied names** each a named LATER
  decision. *Why the order rather than a sweep:* it is what makes the pass a scoped decision
  surface, which is the thing the block above already ruled it must be; a single tree-wide pass
  would take every one of those decisions silently and at once. The tracking row is
  `OPEN_ITEMS.md` OI-229, which stays open because the cleanup itself is not done, and the derived
  inventory and its measured limits are at `tools/audit/reserved_word_scanner.json` — no count or
  word list is restated here (#17f, D-431).

- **EVERY DESIGN DECISION CARRIES ITS DEFENSE AT ITS HOME (user-directed, 2026-08-01, at the
  decisions-register ratification review).** Wherever a design decision is recorded — the owning
  layer's specification in `ARCHITECTURE.md` first — the record states WHY the decision was made:
  the published research or algorithm adopted (#1/#2), the measurement that decided it, or the
  constraint that forced it. Every design decision must be defendable, and its defense documented
  where the decision lives. This generalizes `ARCHITECTURE.md` §17.2 (every non-obvious scoring
  weight or threshold must explain its musical reasoning) from scoring values to design decisions
  as a class. The decisions register (`DECISIONS.md`) points at the defense; where a decision's
  derivation is not in the record, the register says **"derivation not recorded"** — the gap is
  stated, never filled in retroactively from memory (a defense written after the fact without a
  source is invention, and the never-work-from-memory rule forbids it). *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M5-2 — reason: the three founding instances of a derivation not recorded.)*
  **★ AND FOR A RULE OF THIS FILE, ITS DEFENSE MAY STAND IN `CLAUDE_ARCHIVE.md` BEHIND A POINTER (2026-11-29;
  ruling 4 of 2026-11-27, with Ruling 1 ("1a") of
  `records/cowork/rulings/cowork_rulings_2026_11_29_claude_md_split_sitting.md` and Ruling 1 of
  `records/cowork/rulings/cowork_rulings_2026_09_08_defense_satellite_sitting.md`).** For a rule of `CLAUDE.md`
  itself, its history and its reasons (a declined alternative, an accepted cost, and the research, measurement or
  constraint that decided it, with its evidence and founding instances) may stand word for word in
  `CLAUDE_ARCHIVE.md`, behind a dated `★ ARCHIVED` pointer at the rule's place. The rule, its scope, every caveat a
  session acts on, and what the rule is FOR stay here. A session that intends to change such a rule reads its
  archived defense first.

- **ISSUE-EXHAUSTION AND SPECIFICATION COMPLETION BEFORE ANY FIX DESIGN (user-directed,
  2026-08-02; sharpens #8, which forbade inference-problem coding before layer completion — this
  forbids fix DESIGN before knowledge completion).**
  **★ THE THREE-PHASE STRUCTURE BELOW IS SUPERSEDED AND ITS TRUTH HALF IS REPLACED (user-ruled
  2026-08-15; the ruling record is `records/cowork/rulings/cowork_rulings_2026_08_15_phase_definition_sitting.md`; the ruled
  definitions' ONE home is `ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md` §3 —
  a pointer, never a copy, #6).** The governing structure is now SIX PHASES — preparation → the pilot
  (on `docs/scoring_model.md`) → the framework → the detail specifications → measurement design → the
  audit — with the fix plan after the audit unchanged: #8's three-clause gate and the
  one-prioritized-fix-plan rule stand exactly as below. Every phase closes with a recorded
  retrospective (lessons of any kind, with evidence, routed to their homes; amendments only by the
  user's ratification). **The rule that replaces the truth half, stated here because it must bind
  even a session that reads nothing else: A DISAGREEMENT BETWEEN SPECIFICATION AND CODE IS EVIDENCE,
  RESERVED FOR THE AUDIT; NO DOCUMENT IS CORRECTED ON THE GROUND THAT THE CODE SAYS OTHERWISE.** The
  COMPLETE half survives as a property, not a program: the detail-specification phase derives
  specifications that are born complete — every decision in its owning specification, with its
  defense. **The former three-phase text below is PRESERVED IN PLACE (#12) and is no longer the
  governing structure.** Its embedded sub-rulings keep their own recorded standing and none is edited
  by this supersession: old phase 2's exhaustion duty (measured coverage, every channel enumerated,
  the bounded trust statement) is inherited by the audit phase; old phase 3 and its family-gate
  qualification are the unchanged fix-plan territory; a sub-ruling whose subject was the superseded
  truth half (D-639's reach test) loses its subject with it, its record untouched and its register
  standing settled at the register's own discharge, not here. The abbreviation HEAD in the preserved
  text below is read under the ruled vocabulary: the current commit of everything, never the code
  alone.
  Three phases, strictly ordered. **Phase 1 —
  the specifications are made COMPLETE and TRUE:** every recorded decision is written into its
  owning specification (the homing acts), with its defense, so that conformance is thereafter
  measured against the specifications themselves — the decisions register remains the status
  ledger (supersession, shelving, the same-commit rule), never the conformance reference; and the
  specification text is corrected wherever it states something false at HEAD (the doc-sync debt),
  because a specification cannot be the compliance standard while it misdescribes the code.
  **★ HOW FAR THE DOC-SYNC HALF REACHES INTO A DOCUMENT'S ACCOUNT OF ITSELF (user-ruled 2026-08-04;
  D-639).** The sentence above says *"states something false at HEAD"*, and a document states things
  about ITSELF as well as about the analysis — a status banner, an as-built marker, a code anchor, a
  missing supersession note. **The doc-sync half reaches a document's account of itself ONLY WHERE
  THAT ACCOUNT CHANGES HOW THE DOCUMENT'S ANALYSIS CONTENT IS READ.** The ruling's own three worked
  examples, which are the test rather than illustrations of it: an **as-built banner over a dormant
  mechanism — IN**; a **missing supersession note on a superseded plan — IN**; a **stale anchor or a
  formatting artifact — OUT**. *Why the line falls there:* the clause states its own reason two lines
  up — *because a specification cannot be the compliance standard while it misdescribes the code* —
  so what the half exists to catch is a document that would make a reader believe something false
  about the system; a coordinate that has drifted misleads nobody about the analysis, and D-307
  already forbids citing code by line number in the first place. **THE FALLBACK, RULED WITH THE TEST
  AND NOT LEFT TO A LATER SESSION:** if the test needs judgment on the first rows it meets, that is
  the *"stable enough to be cited"* failure repeating — a criterion that reads as mechanical and
  resolves case by case — and the fallback is **option (1A): the doc-sync half reaches only the
  account of the ANALYSIS.** A session that finds itself arguing a case applies the fallback and says
  so; it does not stretch the test to reach a verdict. *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M5-3 — reason: the first application of this test, 2026-08-04, at `OPEN_ITEMS.md` OI-332, generated at `tools/audit/decisions/true_half_reach.json`.)*
  **★ AND IT BEARS ON A GATE VERDICT — A POINTER, NOT A RULING (the question is open at
  `OPEN_ITEMS.md` OI-336).** THIS rule decides what PHASE 1 OWES; the non-gating declaration above
  decides what A STAGE WAITS ON. They are different tests with different subjects and neither
  overrides the other. Applying this one at OI-332 surfaced a question about the OTHER: whether that
  row's apparatus classification survives reading the whole of D-438's line rather than its first
  half. **That is not settled here and nothing above settles it** — a non-gating verdict is derived
  from a cut and never hand-added, so it is the user's. Stated and left at OI-336.
  **★ WHEN PHASE 1 IS COMPLETE — THE FINISH LINE IS CUT BY D-438'S TEST, AND THE APPARATUS RESIDUE
  DOES NOT GATE THE COMPLETION (user-ruled 2026-08-11; the ruling record is
  `records/cowork/rulings/cowork_rulings_2026_08_11_fifteenth_stop.md`, Ruling 65).** The clause above says WHAT phase 1
  requires; it does not say which of those requirements the completion WAITS ON, and until this
  ruling the derived finish line waited on all of them. **The finish line is cut by D-438's own
  test — does the item's subject bear on the analysis, on the analysis's inputs, or on a measurement
  tool something depends on — and PHASE 1 COMPLETES WHEN THE INFERENCE-BEARING OBLIGATIONS ARE
  DISCHARGED. The apparatus residue does not gate phase 1's completion.** **THE #19 EXCEPTION STANDS
  INTACT AND IS ENCODED IN THE CUT RATHER THAN REMEMBERED:** an establishment obligation gates
  whatever its subject, because trust in a measurement is trust in the analysis. **THE CUT IS DERIVED
  AND REGENERATED, NEVER HAND-CLASSIFIED** — a gating verdict comes from a cut and is never
  hand-added (**D-436**; the recorded lesson is `OPEN_ITEMS.md` OI-336) — and **the pre-cut
  population is preserved beside the post-cut one (#12)**. **THE FALSIFICATION TEST THE RULING IS
  OWED, RUN ON EVERY REGENERATION: if the cut places into the apparatus class any item or row the
  record elsewhere calls inference-bearing, THE CUT IS WRONG AND HALTS** — without it a declaration
  cannot be told apart from wishful filing. *What it changes, mechanically:* it applies to the finish
  line the non-gating declaration the open-items register section already carries — the one surface
  the record had never applied it to. That declaration governs what a STAGE waits on, and the block
  immediately above says in terms that what PHASE 1 OWES is a different test with a different
  subject; so the finish line's items carried their gate separately, and one of them was explicitly
  the class whose place had not been decided. **That class is now decided.** *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M5-4 — reason: the user's recorded ground for Ruling 65.)* **What it does NOT move:** the three phases and their strict
  order, #8's three-clause gate, the #19 exception, and D-639 immediately above, which still decides
  what the doc-sync half REACHES. It adds nothing to the finish line — it changes how the finish line
  is CUT. No item, verdict or count is restated here (#17f, **D-431**); the cut is derived at
  `tools/audit/phase1_finish_line.json`.
  **Phase 2 — issue-finding is EXHAUSTED with measured coverage:** the remaining audit partitions
  and the blind second pass with its seeded error rate, plus the enumerated discovery channels —
  **enumerated at `cowork_oi200_perspective_inventory.md` §4, which is the ONE home for that list
  (user-ratified 2026-08-03, D-439); that section's own scope ruling states which of its channels
  this clause reaches, and this clause lists none of them itself (#6)** —
  each search reporting its detection power, ending in the bounded trust statement — every
  channel enumerated, every miss rate measured, every finding rowed. **Phase 3 — ONE prioritized
  fix plan over the complete list** — where each fix lives (its proper layer), what it groups
  with (its family), in what order, and what refits it forces — and only then does design begin.
  *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M5-5 — reason: the reason for this ordering.)*
  **★ QUALIFICATION — PHASE 3 WAITS ON THE PHASE-2 ITEMS THAT COULD FIND ANOTHER MEMBER OF THE
  FAMILY BEING DESIGNED FOR, NOT ON ALL OF PHASE 2 (user-ruled 2026-08-03).** For a given family
  design, the phase-2 items it waits on are those whose SEARCH SPACE could contain a statement,
  measurement or code fact about the thing that family is about. For the struck-versus-sounding
  family (`OPEN_ITEMS.md` OI-215, OI-226, OI-227, OI-228, OI-243, OI-244, OI-246, OI-277) that
  question is: **could this item's search space contain a fact about (a) what the decoder or the
  emission READS — struck versus sounding tones, note counting, pitch representation — or (b) how
  candidates are ADMITTED?** Where an item's scope does not settle it, it GATES: the default on
  doubt is to keep waiting. *Why the qualification:* the rule above was ratified so that a family
  is KNOWN before it is designed for — the standing one-fix-per-family rule of 2026-07-28 is what
  it protects — and an item that cannot touch what the model reads or how candidates are admitted
  cannot change what the family is; making the design wait on it buys no protection and spends the
  time the fix plan is owed. **NARROWING THE GATE DOES NOT OPEN IT:** the qualification authorizes
  no fix, no design and no inference change, and phase 1 is not complete. **The partition is a
  PREDICTION and is recorded as one, before the items it classifies run** — the criterion verbatim,
  the per-item verdict with its reason, the per-item check filled in as each item runs, and the
  STOP: **a NON-GATING item that yields a family member falsifies the partition, and the gate
  widens.** It lives at `tools/audit/phase3_gate_partition.json` (generated by
  `tools/audit/gen_phase3_gate_partition.py`, which locates every source quote in the file it
  cites); no verdict or count is restated here (#17f, D-431). **An establishment obligation (#19)
  always gates, whatever its subject** — see the open-items register section's non-gating
  declaration, where that clause is stated once and is not repeated here (#6).
  **★ NOTE ON PHASE 2 — THE ENUMERATION THIS CLAUSE POINTS AT IS RATIFIED (user, 2026-08-03;
  D-439).** `cowork_oi200_perspective_inventory.md` §4 is the ONE home for the enumerated discovery
  channels, and that section carries the user's ruling of which of its channels this clause reaches:
  channel 9 (history mining) is IN; channels 4 and 8 are ALREADY REACHED by what this clause names
  elsewhere (channel 4 is an obligation carried by the other probes and not a search of its own;
  channel 8 is the audit passes and the blind second pass, which the phase-2 clause above names in
  the words immediately preceding its channel half); channel 10 is NOT a discovery channel on its
  own account, its catalog-feeding role noted
  rather than dropped. **What the ratification did NOT do:** the inventory's §6 program is NOT
  adopted, `OPEN_ITEMS.md` OI-200 is not pulled forward, that document's own §9 request stays open
  and untaken, no probe/fix/design/inference change is authorized, and phase 1 is not complete.
  The reading surface the ruling was taken from is
  `ratification_surfaces/cowork_perspective_inventory_ratification.md`; the gap it closed was
  tracked at `OPEN_ITEMS.md` OI-298.
  *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M5-6 — history: the former text of this note, recorded 2026-08-03 at phase 1u, one wave before the D-439 ratification.)*
  **★ A SPECIFICATION CITES ANOTHER PASSAGE BY ITS IDENTIFIER, NOT BY LINE NUMBERS (R-5 of the measurement-design
  phase's retrospective; the rulings log, 2026-12-15, 18:52).** In specification text, a reference to another passage
  names its statement or question identifier (L3-S17, M-S52 (d), DP-P, OQ-M21). Line numbers stand only inside a
  *[checked: …]* label, as the record of where a passage was read at a named blob, and are not re-aimed when the file
  changes; a gathered list carries no re-aim of such a label. *Why:* each edit above a cited line made such a
  citation wrong until it was re-aimed, and four runs of that phase reported such drift. D-639 already puts a stale
  anchor outside the documentation-sync half, and D-307 already forbids citing code by line number.

- **MAKE IT WORK FIRST; COMPROMISE ON PERFORMANCE ONLY IF PERFORMANCE PROVES TO BE A PROBLEM
  (user-directed, 2026-07-28, at the analysis-cost session).** Getting the inference right comes
  first. Runtime speed is traded against it only once slowness has actually turned out to be a
  problem. This does not demote runtime speed, it **sequences** it: work that makes the *same*
  computation faster costs nothing on any principle axis and must therefore be exhausted BEFORE
  anything that trades precision for speed — which puts the effort control (`ARCHITECTURE.md` §2.16)
  and the analysis-extent question **last**, not first. The rule was stated to correct a misreading of
  an earlier remark that "implementation efficiency is not very relevant": that remark meant BUILD
  effort, not runtime.

- **CANDIDATE ADMISSION IS COMPLETION, NOT REFINEMENT — so #8 permits fixing it now (user-ruled
  2026-07-28, at the OI-199 pass-2 session).** The rule that decides which chord classes the joint
  decoder will even consider is a piece that was never finished, not a refinement of something already
  built. #8 — no inference-problem-driven coding until every method sits in its correct layer — therefore
  does NOT block fixing it. The classification is recorded here because it is a ruling about what #8
  permits, and #8 lives here; what the admission rule actually is, and that it has no specified form, is
  in the estimator's own specification (`ARCHITECTURE.md`, the joint estimator's standing rules, (c)) and
  at `OPEN_ITEMS.md` OI-226. The licence is narrow: it permits deriving the correct admission rule from
  the model, NOT loosening a threshold until orchestral scores pass, which is per-case tuning and DT-2
  forbids it.

- **ONE FIX IS DESIGNED ONCE OVER THE WHOLE ENUMERATED FAMILY, NEVER PER SYMPTOM (user-ruled
  2026-07-28, at the OI-199 pass-2 session).** When several observed faults turn out to share a cause,
  the remedy is designed once for all of them together, at the layer that owns the cause; fixing
  whichever fault is currently visible, on its own, is the patch-per-symptom error that #6 (one path per
  concern) and #7 (layer adherence) exist to prevent. A fix is therefore **deferred by design** until
  the family is enumerated. *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M5-7 — reason: the founding instance: `OPEN_ITEMS.md` OI-215, with OI-227 and OI-228.)*

- **THE WHOLE DECISION SURFACE IS DELIVERED AS USER-VISIBLE TEXT BEFORE ANY CHOICE QUESTION (user
  mandate 2026-07-05; homed here 2026-08-02 from `records/cowork/handoff/cowork_handoff.md`, `OPEN_ITEMS.md` OI-266).**
  Never present the user with options before the entire situation has been explained in a message the
  user has actually seen. The decision surface — what is being decided, the background, what each
  option means, the risks both ways, and the recommendation with its reason — is delivered as
  user-visible text FIRST, via the verbatim message channel or as the turn's final response. For a
  **consequential** decision (a ratification, an adoption, a retirement, a checkpoint ruling) the
  choice question goes in a SEPARATE, LATER turn when the surface still needs a check after it is
  presented, and the surface says so at its top; a surface that needs no such check ends with its
  question, and the user answers it directly (the user's rulings of 2026-12-14, 16:52 and 16:53,
  `records/cowork/rulings/cowork_rulings_log.md`). **A decision
  answered blind is voidable** — re-present the surface and re-confirm. *Why:* the mechanism is
  stated with the rule — prose written between tool calls is summarized rather than shown verbatim,
  so an explanation placed "just before" a question widget may never reach the user and the question
  arrives blind. *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M5-8 — reason: the first application, 2026-07-05.)*

- **HOW A DECISION SURFACE IS WRITTEN, AND IN WHAT ORDER ITS RULES APPLY (consolidated here on the
  user's direction, 2026-09-21; each part keeps its own home and is CITED, never copied — #6).** The
  rules governing what is put to the user for a decision live in four register entries homed in four
  documents, and in a run of per-sitting rulings that carry no register entry at all. A session can
  hold every one of them and still apply them in the wrong order, and on 2026-09-21 one did: it
  established the fact that decides which rule governs, and then took the other branch. **This block
  exists for the ORDER.**
  **ONE WORD BEFORE THE LIST, so nothing is read the wrong way round.** The numbered STEPS below are
  this block's own. Where a step cites *clause N*, that means one of the FOUR CLAUSES the user gave
  on 2026-09-21, whose numbering is his — **and the two numberings do not line up**: his clause 1 is
  step 2 here, his clause 2 is step 3, his clause 3 is step 4, and his clause 4 is step 5. **The
  order is:**
  1. **APPLY THE STANDING PRINCIPLES FIRST (D-599).** Where the guiding principles and the ultimate
     objective decide the question, there is no genuine choice for the user, and what remains for him
     is ratifying the derivation rather than picking an option.
  2. **THEN ASK WHETHER ANY REAL CHOICE REMAINS** — valued towards the ultimate objective, towards
     the guiding principles, and by the meta level of the suggested act. **If none remains, say so
     and present NO decision surface** (the user's ruling of 2026-09-21, clause 1, generalising his
     ruling of 2026-08-28: *"There is no choice anymore, B or what?"*). **A bar this side wrote for
     itself is not a question for the user**: check whether the record already answers it before
     escalating it (2026-08-28). **Before a question about how the system behaves is put to the user, and in every Claude Code
     instruction that changes a behavior, the live entries of `DECISIONS.md` and the rulings in
     `records/cowork/rulings/` that bear on it are named and quoted. A question that one of them
     already decides is not asked again: it is reported as decided, and the code is treated as
     conforming to it or not. It is reopened only on new measured evidence against it, presented as
     "reopen D-xxx (or the ruling of <date>) on this evidence?". Where two live entries or rulings
     conflict, the conflict itself is put to the user** (the user's ruling of 2026-12-23, 10:25, Q1 (a)).
     **What the program does for an end user in MuseScore is weighed only on the end user's situation,
     never on what suits this project's tests or measurements** (the user, 2026-12-23, 10:22).
     **Questions go to the user before the Claude Code paste that carries their answers, never with
     it** (the user, 2026-12-23, 10:18).
  3. **WHERE A CHOICE REMAINS, A DECISION SURFACE IS OWED** (2026-09-21, clause 2), **and it presents
     ALL the alternatives** (clause 3).
  4. **EVERY ALTERNATIVE IS WEIGHED ON THREE STANDING GROUNDS** (clause 3, sharpening **D-424** and
     Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_08_31_decision_surface_sitting.md`):
     **towards the ultimate objective** — maximum-precision inference, #4; **towards the guiding
     principles**; and **marked for the META LEVEL of the suggested act** — whether it acts on the
     analysis, on a measurement tool, or on this project's own governance apparatus. The three named
     are the floor and not the ceiling. Every alternative is **fact-based**: a checkable claim about
     our own system is checked before it carries load in a surface (#18), and one that cannot be
     checked is LABELLED a reading rather than stated as a fact. **Every pro and con names the
     principle, rule or gate it rests on (D-424).** Where the objective and the principles conflict,
     the objective takes precedence — **and how far that reaches is RULED (user-ruled 2026-10-07; the
     ruling record is `records/cowork/rulings/cowork_rulings_2026_10_07_l2_chord_tone_membership_sitting.md`,
     Ruling 6)**: the ultimate objective (maximum-precision inference, #4) is the prime objective and
     outranks every design rule in the long run. **It acts through evidence:** a design rule holds while
     there is no reason to suspect that breaking it would improve the inference; when there is such
     reason, the departure is opened up for investigation and is investigated, tested and measured under
     #18, #19 and #20 before it carries load. An asserted benefit by itself overrides nothing. The
     backward edge (D-466) is the user's worked instance. The per-case flag the former wording required
     is no longer owed. *(Former wording ARCHIVED 2026-11-02 → `CLAUDE_ARCHIVE.md`, under Ruling 1 of
     `records/cowork/rulings/cowork_rulings_2026_11_01_pruning_iteration_sitting.md`.)*
  5. **THE SURFACE CARRIES A RECOMMENDATION, ALWAYS, EXPLAINED IN THOSE SAME THREE TERMS**
     (2026-09-21, clause 4). *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M5-9 — reason: the user's words with clause 4.)* **A recommendation given WITHOUT its
     three-ground explanation reopens the hazard the superseded rule existed against** — the user
     ruling on a verdict rather than on a reasoning he can check at its grounds.
  6. **THE WHOLE SURFACE IS DELIVERED AS TEXT THE USER HAS ACTUALLY SEEN, BEFORE ANY CHOICE
     QUESTION (D-249)**, self-contained, **every identifier re-explained from scratch** (2026-08-15).
     A surface that still needs a check after it is presented says so at its top, and its choice
     question goes in a **SEPARATE, LATER turn**, after that check; a surface that needs no such check
     ends with ALL its questions, each with its recommendation, and the user may answer them together
     (2026-12-14, 16:52 and 16:53; R-3, 2026-12-15, 18:52). **ONE DECISION PER TURN** (2026-08-21) holds for
     questions put after a check, and for any question the user asks to take alone. **No multiple-choice widget**
     (2026-09-04). **A decision
     answered blind is voidable** (D-249).
  7. **IT IS WRITTEN IN PLAIN, UNCOMPRESSED ORDINARY ENGLISH**, reasoning on the page rather than
     summarising a reasoning that happened elsewhere, with no vocabulary invented for the occasion,
     and **no rating compressed into a stub** (Ruling 21 of the 2026-08-31 record). The record form
     belongs in the records and not in conversation with the user (2026-08-28). The two writing
     standards of `cowork_design_doc_template.md` bind it: that document states in its own words that
     they are NOT kind-scoped and bind every document and everything written for the user.
  8. **WHERE A QUESTION GENUINELY GOES BACK TO THE USER BECAUSE THE RECORD DOES NOT ANSWER IT, THE
     THREE SURVIVING REQUIREMENTS OF D-658 HOLD**: every claim cited at its source and read in place;
     the records concerned read whole; and anything the record does not settle **marked UNSETTLED
     rather than filled**. **D-658's fourth requirement — no recommendation at all — is SUPERSEDED by
     step 5 above, which is the user's clause 4, and is dead.** It is corrected at D-658's own home in
     `cowork_audit_protocol.md`, the former wording preserved there in place (#12).
  **WHAT THIS BLOCK IS, AND WHAT IT IS NOT.** It states the combined rule and its order. The verbatim
  of each part stays at its own home and is cited here, never copied (#6): **D-249** in this
  Conventions section; **D-424** in `cowork_notation_adoption_increment.md`; **D-599** in
  `cowork_adjudication_dossier.md`; **D-658** in `cowork_audit_protocol.md`. The per-sitting rulings
  of 2026-08-15, 2026-08-21, 2026-08-28, 2026-09-04 and 2026-09-21 live in their handoff entries and
  ruling records, and the ruling of 2026-10-07 that step 4 cites lives in its ruling record; all are
  cited here by their dates. **NO DECISIONS-REGISTER IDENTITY IS ALLOCATED for the 2026-09-21 ruling,
  for the 2026-10-07 ruling or for this block** — that register cannot accept one while its rule (c)
  is suspended, and `cowork_register_rule_c_suspension_2026_08_28.md` is the route. *(Former wording
  ARCHIVED 2026-11-02 → `CLAUDE_ARCHIVE.md`, under Ruling 1 of
  `records/cowork/rulings/cowork_rulings_2026_11_01_pruning_iteration_sitting.md`.)*

- **WORKING-TREE FILES ARE READ WITH THE FILE TOOLS; SHELL ACCESS IS LIMITED TO GIT OBJECT QUERIES BY
  EXPLICIT HASH (user mandate 2026-06-21; homed here 2026-08-02 from `records/cowork/handoff/cowork_handoff.md`,
  `OPEN_ITEMS.md` OI-266).** Local file content, existence, line counts and searches always go
  through the file tools (Read / Grep / Glob), never through shell text utilities — no `cat`, `wc`,
  `grep`, `sed`, `head`, `tail`, `git status` or `git diff` on working-tree files. Shell access is
  permitted **only** for read-only git OBJECT queries named by an explicit commit hash taken from a
  session's own commit report (`git show <sha>:path`, `git show --stat <sha>`, `git cat-file`,
  `git diff <shaA> <shaB>`). A branch tip or index read — `git rev-parse HEAD`, `git status`,
  `git log` — is never trusted for what is current. A `bad object` or missing-object error is a
  **staleness signal: surface it, never guess around it.** *Why:* measured failure — a stale mount
  made the shell path return wrong content and raise a false corruption alarm while the file tools
  read the live disk correctly; the git-object exception survives because content-addressed reads are
  self-verifying, erroring loudly rather than returning silently-wrong content. **Scope, as the
  record states it:** this is a standing rule for the PLANNING side — it is stated under the heading
  "COWORK MUST NOT HALLUCINATE OR ASSUME — VERIFY AT SOURCE", and the role-separation rule beside it
  spells out the same restriction as one of the things "Cowork MAY" do. It is homed here because
  `CLAUDE.md` is where this project's shared standing rules live, not because its scope widens: the
  build, test and measurement commands `BUILD_AND_TEST.md` and the sections above mandate are
  unaffected, and nothing in the record extends the file-tools restriction to them.
  **★ THE RULE COVERS EVERY READ MECHANISM AND EVERY DIALECT (recorded 2026-08-08 on the user's
  direction, at the third measured instance family).** The restriction is on WHAT is read —
  working-tree content through a shell — not on which utility spells the read. A PowerShell
  `Get-Content` / `Select-String` / `Get-ChildItem` aimed at a repository path (the OI-345
  family, CC, 2026-08-07) and a `python -c "open(...)"` in the Cowork sandbox (Cowork,
  2026-08-07/08, self-reported at the user's challenge after repeated use for row statuses,
  guard summaries and artifact fields) are the same violation as `cat`. **THE GUARD WATCHES
  BOTH SPELLINGS WHERE THE HOOK RUNS, AND THE COWORK SANDBOX IS NOT THAT PLACE (corrected
  2026-08-09 on the user's ruling; the former wording, preserved under #12, was *"No guard
  watches either surface"*).** The PowerShell reading family came inside the guard at the
  2026-08-07/08 dialect widening, and interpreter code — `python -c`, `perl -e`, and a heredoc
  body fed to one — at the 2026-08-08 guard-family act, to that act's own stated ceiling:
  interpreter code whose path is COMPUTED carries no literal for the policy to see and is
  admitted. **The correction is a NARROWING and not a discharge**, because the clause's point
  is unchanged: the guard is armed as a hook in THIS project directory, it says nothing about
  any other execution surface, and **its silence on an unwatched surface is not compliance
  (#19)**. The sandbox instance carries the
  rule's own founding hazard undiminished: sandbox reads go through the same mount whose
  measured stale-content failure created this rule, so a sandbox read can be stale in exactly
  the way the rule exists to prevent. The Cowork instance's reads were re-verified through the
  file tools on 2026-08-08 and all reproduced — recorded so the outcome is not mistaken for
  the defense; "it happened to be right" is the argument the never-work-from-memory rule
  already rejects.
  **★ THE COWORK SIDE'S CONTAINER COPIES ARE OUTSIDE THE RULE (R-6 of the measurement-design phase's retrospective;
  the rulings log, 2026-12-15, 18:52; a narrowing of the sandbox clause above, ruled 2026-08-09).** The mount this
  rule guards against is, in today's setup, the device shell's view of the working tree. A file the Cowork side has
  staged into its container is a copy taken at one moment, which the Read tool and a shell utility read from the same
  container file. So shell text utilities may read container files (staged copies and the session's own scratch
  files) and git object output. Working-tree files on the computer are still read only as staged copies, never with a
  shell text utility in the device shell, and a slip of that is still recorded and classed. A staged copy is staged
  again before anything is derived from it if the file on the computer may have changed.

- **INVESTIGATE BY DEFAULT; NEVER ASK THE USER WHETHER TO INVESTIGATE OR PROCEED (user mandate
  2026-06-14; homed here 2026-08-02 from `records/cowork/handoff/cowork_handoff.md`, `OPEN_ITEMS.md` OI-266).** Wherever a
  step could be investigated or measured BEFORE it is committed to, it is measured first — and that
  is not put to the user as a choice. When such a fork is reached, the read-only investigation or
  measurement is written and run directly, byte-identical where possible. *Why:* the user's standing
  answer to "investigate, or go in some direction" is always *investigate*, so asking spends a turn
  to learn nothing; this is the never-guess rule's logical end — gather the cheap evidence before any
  commitment — and it operationalizes principle #5 (investigate when facts may be scarce).

- **THE ORDINARY SESSION-START READ BINDS EVEN WHEN THE OPENING INSTRUCTION NAMES A SINGLE FILE
  (ratified 2026-08-29, Ruling 5 of `records/cowork/rulings/cowork_rulings_2026_08_29_ratification_sitting.md`; the
  framework phase retrospective, P-1).** A single-file opening instruction is not an exemption from
  the standing conventions: the reads rule (a) and the register sections mandate are performed
  before the named file is acted on. *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M5-10 — reason: the evidence for this ruling.)*
