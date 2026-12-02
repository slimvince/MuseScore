# EXTRACT — Finkensiep & Rohrmeier, "Modeling and Inferring Proto-Voice Structure in Free Polyphony" — the voice-leading axis's slice, row 16, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ WHOLE AT THE OBJECT (2026-12-02), IN THE LEAN FORM.** Written under
> `cowork_reading_pass_commission_2026_08_30.md` §4 (read at §4 in this sitting) for the voice-leading axis's reading
> slice (`cowork_axis_slice_derivation_2026_12_01.md`, row 16, read at its row in this sitting), in the order the user
> was given on 2026-12-02 (`records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6, the progress note added by
> entry 1392) [reading, his to overrule]. **The lean form** is the user's direction of 2026-12-01 as that section
> records it: the method, its inputs and outputs, its measured results with their test sets, quotations checked at the
> page, and no bibliographic forensics unless a specification claim rests on them. The form of the sections below
> follows row 150's extract, read at its banner and *Centrality* only.
>
> **The grade.** The PDF has 8 pages, established at the tool (`pdfinfo`: "Pages: 8"). The paper is printed as pages
> 189 to 196 of the *Proceedings of the 22nd ISMIR Conference, Online, November 7-12, 2021* (the running head on pages
> 190 to 196); references on pp. 195–196. All 8 pages were rendered as page images in the container and read. The text
> layer (`pdftotext`) was used only to check the quotations below, each found once. **No relay, no web-fetch read.**
> Page numbers below are the printed proceedings pages.
>
> **Page 1 confirms the file:** the title, the two authors (both École Polytechnique Fédérale de Lausanne), and the
> attribution line naming *Proc. of the 22nd Int. Society for Music Information Retrieval Conf., Online, 2021*. The
> paper is licensed CC BY 4.0 (p. 189).
>
> **Independence.** No earlier extract of this paper exists in `reading_pass/extracts/` or
> `reading_pass/extracts_second_pass/` (both listings read in this sitting). The research compilation at
> `C:\s\ms-antigravity` holds no entry for it (entry 1392 §3 step 3; the overlap file
> `reading_pass/axis_slice_compilation_overlap.md`, not re-read) [relayed]. No other extract was opened before this
> paper was read. `FRAMEWORK.md` was **not** opened in this sitting; no statement below is made about it.
>
> **This extract derives no specification statement, amends no document, opens no code and writes no open-items row or
> decisions-register entry.**

## Identity

- **Authors:** Christoph Finkensiep, Martin Rohrmeier (EPFL).
- **Venue:** ISMIR 2021 (online), proceedings pp. 189–196.
- **Reference implementation:** a parser in Haskell, `https://github.com/DCMLab/protovoices-haskell/tree/ismir2021`
  (p. 193, footnote 7). **Not opened.**

## Claims, labeled

### Purpose (abstract, §1, pp. 189–190)

- FACT (p. 189): the paper presents a model of **proto-voices** — "voice-like structures that encode sequential and
  vertical relations between notes without the need to assume explicit voices" — built by recursively combining
  primitive operations (neighbor and passing notes, repetitions, horizontalization of simultaneous notes), giving "a
  grammar-like hierarchical system" inferred with a chart-parsing algorithm.
- FACT (p. 189): the authors contrast it with the view of free polyphony as parallel independent auditory streams
  inferred from the surface by connecting notes into sequences: here free polyphony is a **network of lines that can be
  connected to each other**, built by a **generative** process and inferred by inverting it (parsing), with connections
  following from **elaboration** of existing structure, top-down rather than left-to-right.
- FACT (p. 189): proto-voices "connect notes to sequential lines but cannot be themselves implicitly polyphonic".
- FACT (p. 190): the model "does not yet account for other musical aspects such as rhythm and meter, harmony, form, or
  motivic and thematic material"; it "could potentially serve as a module in a more complete system".
- FACT (p. 190): related to formalizations of Schenkerian analysis and grammatical models; it inherits most notably the
  interval-replacement method of Yust (ref. [25]).

### The inner structure: notes and edges (§2.1, p. 190)

- FACT: a step is taken to be **a diatonic second**, "for the purpose of modeling tonal music in the diatonic
  tradition"; the authors note the notion of a step depends on style.
- FACT: a piece is a graph with one vertex per note, a beginning vertex and an end vertex, and two edge kinds:
  **regular edges** (sequential connections usable for further elaboration; the interval along one is always within a
  step unless an end vertex is involved) and **passing edges** (connections over more than a step, introducing a new,
  subordinate proto-voice, which must be filled with passing notes until only stepwise connections remain).
- FACT: generation starts from the empty piece (beginning → end) and applies elaboration rules (Eqs. 1–12):
  single-sided — `repeat-before`, `repeat-after`, `left-neighbor`, `right-neighbor`; double-sided — `root-note`,
  `full-repeat`, `repeat-before'`, `repeat-after'`, `full-neighbor`; passing — `passing-left`, `passing-right`,
  `passing-final`.
- FACT: neighbor notes must be a step from their parents, disregarding octave; passing notes must be a step from the
  parent(s) they connect to and lie within the interval both parents span. None of these rules produces passing edges;
  those come from the outer structure (§2.2).

### The outer structure: slices and transitions (§2.2, pp. 190–192)

- FACT (pp. 190–191): simultaneity is modeled by **slices**, "segments of a piece in which the same notes sounds" [sic];
  a slice is a multiset of pitches. A note simultaneous with several non-simultaneous notes is split among the
  corresponding slices but stays connected by edges, so each surface note comes from one generation process.
- FACT (p. 191): a **transition** `t = (s_l, e, s_r)` relates two slices and a configuration of edges: a set of regular
  edges (each to be used at least once by a later operation) and a multiset of passing edges (each used exactly once).
  Long-distance edges live in latent transitions and "vanish" when a transition is replaced.
- FACT (pp. 191–192): three outer operations — **split** (Eq. 13: insert a new slice into a transition, each edge and
  adjacent note elaborable by inner operations; resulting edges kept or discarded), **spread** (Eq. 14: horizontalize a
  slice into two child slices, under the restriction of Eqs. 15–16 that one side inherits all instances of a given
  pitch; passing edges may be introduced between arbitrary note pairs and regular edges between same-pitch notes; it
  replaces the slice in both neighbouring transitions, which makes it **context-sensitive**), and **freeze** (Eq. 17:
  mark a transition terminal, allowed only when it holds only repetition edges, which become ties).

### Parsing (§3, pp. 192–193)

- FACT (p. 192): a derivation is represented as a list of rule applications in a leftmost-derivation order, adapted
  because `spread` breaks the independence a context-free grammar has: the context is the two leftmost non-terminal
  transitions, with ordering restrictions (right `split`s only after left `split`s or `freeze`s; no `split` on a child
  transition of a `spread`) stated to remove redundant equivalent derivations without restricting the generative power
  with respect to proto-voice structure.
- FACT (p. 193): further restrictions (excluding a `split` that only repeats on one side; strictly left- or
  right-branching `spread`s) "exclude some derivations with slightly different semantics", so "it depends on the use
  cases whether such restrictions are appropriate".
- FACT (p. 193): bottom-up chart parsing with a **transition chart** and a **verticalization chart** (the core of a
  `spread`: parent slice and middle transition); chart items are tuples `(t, σ, I_l, I_r)` with a score σ standing for
  the set of leftmost derivations from the transition to the surface it covers, computed bottom-up and represented
  symbolically (footnote 5). Algorithm 1 iterates over surface coverage n.
- FACT (p. 193): "it is not known whether it reduces the overall complexity of the parser from exponential to
  polynomial in the number of input slices."
- FACT (p. 193): the inner structure is parsed by inverting each operation over all possible inputs; for `split`, all
  parent transitions that generate every note in the new slice using all mandatory edges.

### Discussion (§4, p. 194)

- FACT: ambiguity is the stated cost of the model's generative power: the suspension sequence of Fig. 4 has **131 valid
  derivations**; the first half measure (with upbeat) of the Bach example of Fig. 1 has **119,940**; "any non-trivial
  piece takes far too long to parse exhaustively in practice".
- CONJECTURE (the authors'): the first problem "can be solved" by a probabilistic variant weighting derivations
  (refs. [32], [28]); the second "might be resolved by a heuristic parser that does not guarantee globally optimal
  solutions". Neither is built or measured here.
- FACT: operations the model does not provide — Schenkerian unfolding of whole progressions into one line — would need
  a progression treated as one entity, or operations on non-entity contexts.
- FACT: the authors set the model beside MOP-based approaches and Marsden's slice grammar (ref. [27]); what is new is
  stated to be the separation of surface adjacency from adjacency in a line, made explicit in the graph. "Put bluntly,
  there is no such thing as a monophonic melody."
- FACT: the two structural principles are elaboration and recursion; the primitives are stepwise insertion of notes and
  horizontalization of simultaneities, stated as "the lowest level of musically meaningful relations".
- FACT, as illustration only: Fig. 4 derives a 2-3 suspension; Fig. 2 derives an initial ascent D to F with I–V7–I.
  Both are hand derivations shown as figures; no automatic recognition of a schema is reported.
- FACT: the primitives "do not account for musical parameters such as harmony and key, timbre, or rhythm and meter"; the
  set is not claimed exhaustive; the model "can be considered as a module of a more comprehensive model".

## Measured results, as the paper states them

**None.** The paper reports no evaluation on any corpus, no accuracy, and no runtime figure. Its only numbers are the
two derivation counts above (131 for one constructed example; 119,940 for half a measure of BWV 812 I), which measure
ambiguity, not performance.

## Coupling facts (mandatory)

- **Assumes upstream** [FACT, pp. 190–193]: notes with pitch and timing, segmented into surface slices where the same
  notes sound; notes spanning several slices are split and tied. A step is a diatonic second. **Not stated by the
  paper:** whether pitch must be spelled (a diatonic second needs letter names to be decided) — CONJECTURE that spelled
  pitch is needed, not established here; how slices are cut from a score beyond the one-line definition; how octave is
  handled outside neighbor notes (Fig. 2 merges octaves "to simplify the graph").
- **Hands downstream** [FACT]: the set of derivations of the input, each a leftmost list of rule applications, which
  determines a proto-voice graph (notes; regular and passing edges) and a hierarchy of latent slices and transitions
  (the reduction). No single preferred derivation is chosen, because nothing in this paper scores one above another.
- **Stated scope and limits** [FACT]: no rhythm or meter, harmony or key, form, motive, timbre; Western tonal diatonic
  steps (footnote 1 notes other styles); exhaustive parsing infeasible beyond small excerpts; complexity class unknown.

## What the voice-leading axis's detail specification could adopt, adapt, or must argue against

[reading, open to the user]

- **Could adopt, as representation:** voices as a network of lines with explicit line adjacency separated from surface
  adjacency — which covers implied polyphony (group 7) without first separating streams, and keeps every admissible
  derivation as a rival, matching how the axis is to publish rivals rather than collapse them (#12, DP-K).
- **Must argue against, or bound:** as published here the method has no way to choose among derivations and no
  tractable inference for a whole piece, so on its own it cannot deliver a voice assignment for the analysis. Under the
  user's direction of 2026-12-01, that is either filled by a later source (the probabilistic variant and the heuristic
  parser the authors name) or recorded as a **bounded gap**: input surface slices with spelled pitches; output a ranked
  set of proto-voice graphs; the decision to make is which derivations to keep; stand-in unknown.
- **Coupling with the harmony axis:** the model is explicitly harmony-free and offered as a module; its relation to our
  chord and key layers would have to be designed, not taken from this paper.
- **The stock patterns (group 3):** the paper offers proto-voices as a foundation for voice-leading schemata and shows two
  hand derivations, but reports no recognition method and no test.

## ★ Findings, routed and not applied

- **No measured claim, so nothing to verify against a figure and no falsifier; no STOP.**
- **The question row 16 leaves for the axis** [reading]: how one derivation, or a ranked few, is chosen, and how a
  whole piece is parsed in practical time. The derivation's row 17 (Finkensiep, *The Structure of Free Polyphony*,
  doctoral thesis, EPFL, 2023) is described there as including "the full generative model of note-level structure" and
  a case study on recognising voice-leading schemata [checked at the derivation's row 17; the thesis itself not
  opened]. **So the condition in entry 1392 §3 step 4 for reading row 17 next is met** [reading].
- **Citation numbering, recorded so it is not mistaken:** the paper's reference [9] is Temperley 2009, *A Unified
  Probabilistic Model for Polyphonic Music Analysis*; the slice's row 9 is a different paper (Le, Bigo & Keller, on
  byte-pair encoding) [checked at the derivation's row 9]. Its references [11] and [13] are Cambouropoulos on voice
  separation (2006, 2008), not row 1's LBDM paper.

## Centrality

**CENTRAL** [reading, open to the user]. Of the rows read so far (the progress file's §3 table: rows 1, 2, 3, 5, 6, 7, 8,
62, 67, 150, all on melodic segmentation by their titles), it is the only one that models voices in free polyphony as
structure rather than streams, and its representation would carry load in the axis's specification for implied
polyphony and for the stock patterns. **The doubt, stated:** it has no evaluation and no selection among derivations,
and row 17 is by the description the fuller version of the same model; if row 17 is read and found to contain this
paper's model whole, the load would rest on row 17 and this row could be re-graded NOT CENTRAL. Until then a second
independent extraction is owed under the commission's §4, as a separate later act — or, under the lean direction, the
user may judge it unnecessary.

## What this extract does NOT do

It derives no specification statement, amends no document, opens no code (the Haskell implementation included), touches
no measurement tool, corpus or golden, writes no open-items row and allocates no decisions-register identity. It does
not follow the paper's references.
