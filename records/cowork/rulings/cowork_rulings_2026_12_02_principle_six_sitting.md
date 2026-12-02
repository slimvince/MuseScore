# Rulings — how principle #6 reads beside parallel methods, what the separate workflow is, and what its second opinion reads, 2026-12-02

> **STATUS: RULING RECORD.** Cowork, 2026-12-02 (Stockholm), the sitting that booted on handoff entry 1422. An interim
> carrier, landed in git by the next landing run. **No act of this sitting is a commit.** **[checked]** means read at the
> object by this sitting; **[relayed]** means not.

## 0. How it arose

Question 3 of `cowork_research_placement_procedure_2026_12_02.md` §5. Ruling 2 ("A") of
`records/cowork/rulings/cowork_rulings_2026_12_02_research_protection_sitting.md` admitted parallel methods behind the
product's one entry to inference, each reading carrying the name of the method that produced it [checked]. Principle #6
of `CLAUDE.md` reads *"Total unification — no duplication of any code. One path per concern."* [checked], and the record
applies it as "one producer per fact" — the fact-publication corollary of `CLAUDE.md` (every derived analytical fact is
published exactly once, on the producing layer's output surface; consumers read, never re-derive) [checked], cited as
"#6, D-100" at `FRAMEWORK.md` (the figure term's amendment) and in `cowork_derived_specification_l2_2026_10_10.md`
(OQ-L2's structural-bass answer, where L2 computing the lowest sounding pitch itself was declined as "one named fact
with two producers") [checked at both; D-100's own entry relayed through them]. No statement in the record said how #6
sits with parallel methods.

The derivation put to the user (17:12), from those two rulings: because every reading carries its method's name, two
methods' readings are two facts with one producer each, so parallel methods do not break "one producer per fact"; what
#6 and D-100 still forbid is a parallel method re-deriving a fact a lower layer publishes, and a building block coded
twice. Alternatives surfaced and falling away: recording only that #6 does not forbid parallel methods (leaves the
re-derivation point open, which the record has decided against twice); letting a parallel method re-derive lower-layer
facts (breaks D-100; under the user's rule of 2026-10-07 a design rule holds until there is reason to suspect breaking
it improves inference, and none is known; if such reason appears, it goes to measurement); writing nothing (leaves the
risk the procedure named).

## 1. Ruling 4 — the reading of principle #6, recorded beside the admission statement, with a pointer at #6

The user's word, verbatim: 17:13 — "yes" (to the question whether the derivation is ratified as set out, with the
one-line pointer at principle #6 in `CLAUDE.md`).

So the sentence to be written beside the admission statement of Ruling 2, in the same drafting step as that
statement's wording, is:

*"Parallel methods are compatible with #6. Each method's named reading is its own fact. A parallel method reads the
facts the lower layers publish and does not re-derive them. A building block two methods share is implemented once."*

And principle #6 in `CLAUDE.md` gains a one-line pointer to that sentence's home (a pointer, never a copy). The wording
of the pointer is drafted with the admission statement's wording and shown to the user before it is written.

**Documentation or algorithm.** Documentation only: it records how an existing principle reads. The currently decided
method is as Rulings 2 and 3 of the research-protection record leave it: one entry to inference; parallel methods
admitted, each reading carrying its method's name; masses compared only within one method; no weighing across methods;
the only method specified is ours, as the derived L0 to L3 specifications state it.

## 1a. Ruling 5 — the separate workflow: its purpose, its guard, what the term means, and where its design lives

Question 4 of the procedure's §5. Before it was put, the user gave these facts (17:20), verbatim: *"llm- triage is both
stale and separate from what we do. It took a score, asked an llm to de the inference, that could then be compared to
our inference. Another "separate workflow" we had for a while was an old obsolete to be discontinued path in the
intended shipped product that existed until a new path was built - it remained so we vculd compare the two, and make
sure nothing was lost. Also we have had (or still have) a workflow where we directly read musicxml and annotations, and
do inference. IIRC the inference in that workflow illegaly had its own inference implemenation leading to all sorts of
misunderstandings and questions about "but did we not fix this bug already" and "how come the inference in the batch
flow differs from in musescore studio"."* Checked against the record: `CLAUDE.md`'s gate block (A) records the legacy
notation path as compiled and dormant, kept for comparison, awaiting deletion at the OI-180 retirement map [checked];
`docs/llm_triage_design.md` (2026-04-23, "Discussion only") records that `batch_analyze` "duplicates several pieces of
bridge logic", the `ARCHITECTURE.md` Rule 10 violations [checked at the triage document; `ARCHITECTURE.md` not opened].
Whether duplicate inference code survives in the batch flow today was not established.

The user's word, verbatim: 17:24 — "yes", to:
1. **Purpose.** A development tool: an independent second opinion on hard cases where there is no ground truth, so the
   product can be improved (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_07_llm_test_only_sitting.md`).
2. **The guard.** It never contains its own implementation of our inference. Our readings always come from the
   product's one entry to inference, the same code that runs in MuseScore Studio. The workflow itself holds only the
   second opinion and the comparison that flags disagreements.
3. **What the term means.** "Separate workflow" means only this. An old path kept beside a new one during a rebuild is
   a migration under principle #23; a flow with its own copy of our inference is a violation of principle #6.
4. **Where its design lives.** A new design file, created the first time a research item needs it. The old
   language-model triage document is noted only as earlier background.

A research item that serves only stand-alone analysis of scores is kept in the ledger, classed outside this purpose,
with the reason written (#12).

**Documentation or algorithm.** Documentation only. The product's currently decided method is unchanged (§1).

## 1b. Ruling 6 — the second opinion reads the score itself

Question 5 of the procedure's §5. Put as settled by derivation, not as a menu (17:25): after Ruling 5's guard, nothing
of our inference lives in the workflow, so the "avoids duplication" ground for feeding it our L0/L1 publication has
gone; what is left is what the second opinion reads, and given our L0/L1 publication it would inherit those layers'
errors and could never catch them, which defeats its purpose; reading the score itself keeps it independent, and the
comparison lines the two readings up by position in the score, which needs nothing from our layers; D-100 does not
stand in the way, because an outside source reading the score is not our code re-deriving a fact. The user's word,
verbatim: 17:26 — "yes".

So: the separate workflow's second opinion reads the score directly; our side comes only from the product's one entry
to inference. **Documentation only.**

## 2. What this ruling does not do

It writes no specification text yet and does not edit `CLAUDE.md` yet; both wait for the admission statement's drafting
(the plan's next step). It allocates no decisions-register identity.

*Provenance: Cowork, 2026-12-02 (Stockholm), the sitting booted on entry 1422, model `claude-opus-5-5`.*
