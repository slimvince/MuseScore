> Moved here unchanged from `CLAUDE.md` on 2026-12-08 (Ruling 1 of
> `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`, stage 1, R1). The text below is
> the section as it stood in `CLAUDE.md`; references in it to "this file" mean the former whole `CLAUDE.md`. Its
> wording governs; the core `CLAUDE.md` only points here.

## Guiding principles

The standing decision guides for all work in this repository. Every design, build, and
measurement choice is checked against them; they are the guide for making decisions and
override convenience.

1. **Fact- and theory-based coding only.** Build only on established fact and theory —
   published research, public algorithms, public software. Fact-finding (investigative)
   coding is allowed.
2. **Specific research over general.** Most research so far has been general or on
   already-handled topics; target the specific open question.
3. **An unexpected finding means we have failed #1** (and possibly #2, #4, #6). Surprise
   signals that the fact/theory basis was incomplete — treat it as a failure to diagnose,
   not a curiosity.
4. **Long-term goal: maximum-precision inference.**
5. **Investigate when facts may be scarce.** If we are unsure whether facts are scarce,
   gather more facts.
6. **Total unification — no duplication of any code.** One path per concern.
   *How #6 reads beside parallel methods behind the one entry to inference is homed at `FRAMEWORK.md` §8.7 (Ruling 4
   of `records/cowork/rulings/cowork_rulings_2026_12_02_principle_six_sitting.md`; a pointer, never a copy).*
7. **Adhere to layers.** Enhance a layer only with algorithms/methods that belong to it,
   nothing else. Worst case, this forces a layer redesign rather than a cross-layer patch.
8. **No inference-problem-driven coding until the refactoring, the architectural design and the
   algorithmic completion are done.** Build-it-right comes BEFORE tune-precision, strictly. All
   three must be finished, not the last alone: every method and algorithm implemented in its
   correct layer, the architecture designed, and the refactoring carried out.
   *★ ARCHIVED 2026-08-17 → `CLAUDE_ARCHIVE.md`: 11 line(s), `preserved-former-wording`, opening "**★ WIDENED HERE 2026-08-04 ON THE USER'S RULING; THIS IS NO…"*
   **★ THIS PRINCIPLE POINTS AT ITS OPERATIONAL HALF — D-592 AND D-593 (written 2026-08-04 on the
   user's ruling; a POINTER, never a copy, because both are already homed, #6).** The three clauses
   above say WHEN inference work may start. They do not say when a layer counts as FINISHED, and
   they do not say what may still be fixed while the gate holds — so the principle is not readable
   without the two entries that do. **D-592** is the standing bar for what finished means for a
   layer. **D-593** is the line inside the build-it-right firewall: which work is allowed now and
   which is not. Read both at their homes; neither is restated here.
   *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M1-1 — history: which register entry this principle keeps (D-172, with D-557 recorded superseded into it), and the true date of its three-clause width.)*
9. **Test and measure only on corpora known to be non-stale and accurate.**
10. Documentation is kept in sync with code **so that code can always be compared against its
    specification, and so that the specification is as correct and complete as possible — in order
    that the code may be as correct and complete as possible.** That purpose is the test of what is
    worth fixing. **An issue is WORTH FIXING when leaving it unfixed risks either (a) something
    being built that does not serve maximum-precision inference, or (b) code no longer being
    comparable against a correct and complete specification. An issue bearing on neither is
    recorded as DISCARDED — the finding, its date, and the reason — and is not an open obligation:
    no row, no gate, no capacity.** Two carve-outs: **an establishment obligation (#19) is never
    discarded, whatever its subject**; and where the consequence can neither be named nor cheaply
    established, **it is looked at once, cheaply (#5)** — being unable to imagine a consumer is not
    evidence there is none.
    *★ ARCHIVED 2026-08-17 → `CLAUDE_ARCHIVE.md`: 14 line(s), `preserved-former-wording`, opening "**★ #10 GAINED ITS SECOND HALF HERE, AND THIS IS THE RULE'S …"*
    **★ WHAT IT SUPERSEDES — A POINTER, NEVER A COPY (#6).** R3's clause that an apparatus
    finding's row is **mandatory** no longer holds for a finding the worth test above discards.
    **R3 is otherwise untouched** — it still decides whether a finding is surfaced or rowed, and
    its own #19 sentence is reinforced rather than weakened. R3's home is `cowork_audit_protocol.md`
    (register entry **D-641**), where the supersession is recorded at the clause itself and is not
    restated here.
    *★ ARCHIVED 2026-08-17 → `CLAUDE_ARCHIVE.md`: 8 line(s), `defense-and-declined-alternatives`, opening "**★ THE THREE ALTERNATIVES DECLINED, recorded because an exc…"*
    *★ ARCHIVED 2026-08-17 → `CLAUDE_ARCHIVE.md`: 5 line(s), `defense-and-declined-alternatives`, opening "**★ THE COSTS THE USER ACCEPTED, stated before the ruling an…"*
    **★ WHAT IT DOES NOT DO.** It authorizes no fix, no design and no inference change. It moves
    neither **D-231**'s phases nor #8's three-clause gate. It touches no measured value, no golden,
    no corpus of scores and nothing under `tools/robust_stop/`. And **it does not retroactively
    discard the open population** — it states the test; what the test does to rows already on the
    books is a separate act.
11. **Regression test cases always in sync with code; regression-test between iterations.**
12. **No information loss.** Negative/exclusion evidence is information ("finding by exclusion") —
    carry a ruled-out possibility at low confidence rather than dropping it, unless the exclusion is
    recomputable from what is kept.
    **★ THE RECOMPUTABLE CLAUSE ABOVE REACHES EVERY COLLAPSE, NOT ONLY AN EXCLUSION (2026-07-06;
    the record states no ratifier).** The *unless* is written for exclusion evidence; it holds for
    **any** collapse of several values into one. A collapse is a loss only when the several cannot
    be got back: where the collapsed value is derived deterministically from something still
    carried, or is regenerable from it, nothing has gone and the collapse is not a defect. *Why
    this is stated rather than left to the reader:* it is the guard against over-flagging, and
    without it a sweep conducted under this principle reports every summary as a fault, which is
    the opposite of what the principle is for. *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M1-2 — reason: the two cases this clause was established on.)*
13. **Surface a surprise as a STOP before building around it** (the operational form of #3).
14. **Every behavior change is user-ratified as one revertible, provenance-stamped commit.**
15. **Verify at objects/data on the full output surface, never at assertion** (winner *and*
    carry, not the winner alone).
16. **Reproducibility.** Every measurement is stamped to corpus-hash + instrument-commit;
    snapshot the outgoing reference before any re-baseline.
17. **The Premise Gate.** Before any inference-affecting design is built or probed:
    (a) a **premise ledger** — every load-bearing causal claim explicitly labeled **FACT**
    (citation to code/measurement), **THEORY** (citation to published research answering the
    *specific* question, #2), or **ASSUMPTION**; (b) a **written quantitative prediction per
    assumption** (fire-rate, magnitude, direction, population) recorded *before* measuring —
    no prediction, no build; (c) a **desk simulation** — trace the mechanism by hand through
    the intended architecture on 3–5 real corpus cases drawn from the known failing sets,
    answering FIRST "does the mechanism FIRE on this case?" (control flow — ratified sharpening
    2026-07-10, the EG-2 desk-sim lesson), THEN "which term moves, by how much?" (arithmetic);
    (d) every **proxy→target
    link is itself a ledger premise** (a structural proxy never stands in for a behavioral
    quantity unvalidated); (e) every **insulation claim** ("X cannot affect Y") must enumerate
    the false-negative path explicitly; (f) **no hand-transcribed measurement numbers** —
    measured values enter docs only via generated artifacts (the `manifest.json` pattern).
    **★ WHAT A DESK SIMULATION'S TABLE VALUES ARE, AND WHAT THEY MAY NEVER BECOME (user-ratified
    2026-07-19).** Every table value a desk simulation under (c) uses is **PROVISIONAL** — declared
    before use, each labeled with its provenance class, and hand-declared stand-ins whose only job
    is to let the mechanism be traced. **No value declared that way survives into any fit**;
    fitting happens only under the fit gates, which are a separate act. And a verdict that would
    flip within the plausible range of a provisional value is reported as a **NEAR-TIE with the
    sensitive cell named**, never as a win. *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M1-3 — reason: the evidence for this rule in the traces it governs.)* Without the rule a hand-declared number
    silently becomes a measurement tool, which is the defect the catalog names DT-2.
    **★ EVERY DESK-SIMULATION TRACE RUNS AT IDENTITY WEIGHTS (user-ratified 2026-07-19).** A trace
    under (c) runs the generative product with every weight at one — exactly the mandatory ablation
    baseline the design already carries. The desk simulation therefore tests the structure and the
    tables, not the weight layer. *Why:* identity weights ARE that ablation baseline, so the choice
    imports no new premise, and running at anything else would confound a structural verdict with a
    weighting one.
18. **Unverified causal premises are FORBIDDEN (Class A).** No design may carry load on a
    causal claim about our own system or data that is checkable but unchecked.
    Class A reaches a causal claim only where that claim is checkable, which is this
    principle's recorded ground. A claim about the conditions under which a session ran — its
    boot, its context, what reached it — is not checkable from outside that session, and is
    therefore declared, not established.
19. **Unestablished instruments are FORBIDDEN (Class B).** An instrument, corpus, gate, or
    recorded value is trusted only after being *positively established* (oracle cross-check,
    derivation of what the measurement unit actually measures, reproduce-check) — never
    because it is merely unfalsified.
    The objects of this principle are the four it names and no others — a measurement tool, a
    corpus, a gate, a recorded value — and each is an inspectable, re-runnable artifact,
    because each of the three establishment methods named here requires one. A session, a
    person or a conversation is never the object of a Class B demand.
20. **Fit/evaluation separation.** No value is graded on data that helped fit it. Every fit
    event declares its held-out data (split or k-fold) and its capacity budget (parameter
    count, regularization, justified against corpus size) BEFORE fitting; the headline claim
    is the held-out measured value. A fitted-and-self-measured number is not established (#19).
21. **Ground truth is an instrument too.** The accuracy of ground truth is itself a measured
    quantity — per-axis annotator agreement, not an assumed binary (sharpens #9's "accurate").
    Every precision target and every "irreducible residual" verdict is interpreted against
    that measured ceiling; without it, structural error and annotator disagreement are
    indistinguishable in the residual.
    **★ THE CEILING CANNOT BE CITED FROM THE LITERATURE; MEASURING IT HERE IS THE ONLY ROUTE
    (recorded 2026-08-04 on the user's ruling with the read-wave-3 ratification; D-474).** A
    dedicated search established a FACT-of-absence: no published study reports per-axis
    inter-annotator agreement for Roman-numeral or key annotation of Baroque/classical symbolic
    music. TAVERN released duplicate annotations but published no such number; ABC split its pieces
    between annotators with no overlap by design; the Mozart-sonatas corpus is consensus-built, so
    agreement cannot be recovered after the fact; *When in Rome* states in its own words that the
    variance is unmeasured; Dilemmadata (2026) identifies dual-annotated pieces and computes
    nothing. **So a session may not satisfy this principle by citation — there is nothing to cite.**
    The obligation is tracked at `OPEN_ITEMS.md` OI-179, which is therefore not "a measurement not
    yet built" among others but **the only available route to the quantity this principle demands**.
    *Why this belongs at the principle rather than only on that row:* the principle's own sentence
    above is that without the ceiling, structural error and annotator disagreement are
    indistinguishable in the residual — so the absence of a citable number bears on what may be
    claimed about ANY residual, on any axis, not on one open item. The quantified agreement bounds
    that do exist are off-domain (rock symbolic-by-ear; pop audio) and are recorded with D-474; they
    are **not** a ceiling for this repertoire and may not be used as one, however convenient the
    invariant they share.
    **★ AND THE MEASUREMENT IS NOW COMMISSIONED, IN TWO HALVES, WITH THE RULE THAT ENDS THE CONTACT
    ROUTE (user-ruled 2026-08-09; the ruling record is `records/cowork/rulings/cowork_rulings_2026_08_09_return.md`,
    Ruling 10).** The block above establishes that this principle cannot be satisfied by citation.
    What follows is the route to satisfying it, and both halves are recorded here because each
    settles something a later session would otherwise re-decide. **(a) THE LABORATORY CONTACT IS THE
    USER'S ACT** — the one act no session can perform, and the longest lead — **and it is
    PERFORMED**: a public issue on the annotating laboratory's own repository, asking annotator count
    and background, the validation and review procedure, any unpublished duplicate or superseded
    readings, and errata. **A reply is recorded on the tracking row when it arrives; SILENCE AFTER A
    REASONABLE WAIT IS RECORDED AS THE ROUTE EXHAUSTED**, which makes the declared status of what the
    published record holds FINAL rather than provisional — #19 closed by exhaustion rather than left
    open forever. *Why the exhaustion clause is part of the commissioning:* without it a contact
    route never ends, and an obligation that cannot end is one that never closes, so the absence of a
    reply would go on reading as work outstanding rather than as an answer. **(b) THE CEILING
    MEASUREMENT ITSELF IS COMMISSIONED AND OPENS WITH PHASE 2, DESK SIMULATION FIRST (#17c).** No
    measurement tool is built before phase 2 opens: the standing scope rule is that an addition to
    the phase-1 finish line is a user ruling, and this is that ruling for this addition — it
    commissions the measurement and it does not pull the work forward. *Why the commissioning is
    recorded at the principle rather than only on the row:* the principle DEMANDS a quantity the
    literature does not hold, so a reader meeting the demand must also meet the route to it and the
    condition under which that route is finished.
    **★ AND THE CONTACT ROUTE CLOSED BY ANSWER, NOT BY SILENCE — WITH THE ANSWER THAT THE ONE
    LOCALLY HELD CANDIDATE CANNOT SUPPLY THE QUANTITY EITHER (user-ruled 2026-08-11).** Clause (a)
    provides for the laboratory contact closing by silence after a reasonable wait. **It closed by
    answer.** *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M1-4 — reason: the laboratory's answer: one annotator, no independent annotation, no duplicate or superseded readings.)* **So BCMH joins the class this principle already names for the
    Mozart-sonatas corpus — consensus-built, so agreement cannot be recovered after the fact** — and
    inter-annotator agreement inside it is not unpublished but nonexistent.
    **The consequence for this principle, stated at the width the D-474 block above uses.** What is
    absent is a **published** per-axis agreement value, and that absence is unchanged. What is **not**
    absent is computability: the block above already records two corpora whose duplicate or dual
    annotations exist and were never computed, and no corpus's standing is restated here (#6). **So
    the ceiling is not obtainable from inside any corpus of OUR GATE REPERTOIRE** — BCMH and the
    Mozart sonatas are consensus-built and can never yield it, and ABC has no overlap by design —
    **while within the wider enumerated set it is computable by us, off-repertoire or of unchecked
    domain.** OI-179's design surface — a Cowork reading surface, **not ratified** — classes TAVERN's
    duplicates as within-corpus, true inter-annotator and off-repertoire, and Dilemmadata's domain as
    still to be checked at the data; **neither computable route is established (#19)**, and neither
    has been checked at its data. **That is why OI-179's on-repertoire leg is a comparison BETWEEN
    annotation traditions and therefore a PROXY, and why the off-repertoire legs bracket it rather
    than replace it.** The choice this leaves — the right quantity on the wrong music against a proxy
    quantity on the right music — is a **phase-2 design decision and is not settled here.**
    *NOT claimed:* that no corpus anywhere could supply it; that either computable route will yield a
    usable value; or that the domain caveats have been discharged.
    *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M1-5 — history and reason: the narrower paragraph the one above replaced, why it was replaced, and the two alternatives declined (user-ruled 2026-08-11; `OPEN_ITEMS.md` OI-375).)* *The errata limb of the contact was RE-ASKED
    2026-08-11 and AWAITS REPLY; clause (a)'s reasonable-wait clock runs from that date.*
22. **Every hard gate carries a pre-declared protocol for the largest change it will face.**
    A gate written only for incremental change must not be amended under the pressure of a
    live diff — the exceptional-event variant (e.g. architecture-scale adoption: aggregate
    criterion + explained diff + snapshot + ratification) is written and ratified before such
    a change is on the table.
23. **End-state principles need lawful transitions.** When a planned change must temporarily
    violate an end-state principle (e.g. #6, one path per concern, during a parallel build),
    the violation is declared, bounded, and pre-ratified with a retirement map — migration is
    a first-class state, never an undeclared exception.
24. **Every reported value carries its uncertainty.** Sampling noise on the measurement
    corpus is quantified; a difference within the uncertainty is not a finding, and no
    decision rests on one. (The companion of #16: reproducibility bounds instrument error,
    this bounds sampling error.)
    Every reported result carries its uncertainty. Where a condition of a result's production
    cannot be established at an inspectable object, that condition is DECLARED as a bound and
    the result stands with the bound attached. A declared bound discharges an establishment
    demand that has no inspectable object. It does not discharge one that has.

*Ledger corollary to #17 (ratified with #20–#24):* when a decision selects a **constrained
optimum** (a design chosen for methodology-compliance rather than raw measured performance),
the ledger records what the unconstrained best known alternative is and why it is excluded —
so a future reader can re-test whether the constraint still binds.

*Scope of surprise (ratified with #17–19):* surprises are **allowed in explorational runs**
whose purpose is to eliminate ignorance (#5 fact-finding); they are **NOT allowed when building
actual inference code** — there, a surprise is a STOP (#13) and evidence the Premise Gate was
not satisfied. The stage funnel: **desk-simulate (hours) → read-only probe (a session) → build
(an arc)** — each stage kills bad premises before the next pays for them.

*Fact-publication corollary to #6/#7/#12 (ratified by the user, 2026-07-10):* every derived
analytical fact is **published exactly once, on the producing layer's output surface;
consumers read, never re-derive.** A fact consumed by no one is either **declared dormancy**
(its future consumer named) or **waste** (removed). *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M1-6 — reason: the evidence for why this needs stating.)*
*Amendment (user, 2026-07-12, at the evidence-inventory discussion):* for EVIDENCE-class
facts (hints/clues a layer discovers that downstream inference could conceivably use —
the `cowork_evidence_inventory.md` catalog), **publish broadly even without a named
consumer** — the user's rationale: a visible smörgåsbord of evidence lets a future design
RECOGNIZE useful facts it would never have thought to request. Guardrails: each published
evidence fact carries its **establishment status** on the surface (established vs
unvalidated — a consumer may not put an unvalidated fact under load, #19); publication is
the in-memory surface (serialization stays selective); and the inventory + the
`ARCHITECTURE.md` layer specifications are kept in sync as facts are adopted (OI-146).

*Decision-neutrality of the existing implementation (corollary to #4/#6/#19; user-ratified
2026-07-26):* Designs are chosen from the principles and the ultimate objective — enabling the
best possible inference — alone. In that choice: **(a)** the value of reusing existing code, and
the cost of making existing code obsolete, are SECONDARY — they may break ties between designs
equal under the principles and the objective, and reuse counts only as carried-forward
establishment (#19), never as sunk cost or saved effort; **(b)** downstream implementation
impact — whether and how many consumers must change — carries NO weight; **(c)**
end-user-visible behavior change carries NO weight (the 2026-07-26 unshipped-scoping ruling),
while every behavior change remains ratification-gated (#14) and verification-gated (#15/#19)
exactly as before. The best-possible-inference design is chosen first; what exists then either
serves it or retires. (This does not weaken #6 — one path per concern is an END-STATE structural
principle, not a preservation claim for the existing path; nor #19 — establishment must still
exist before trust.)

*Theory-grounding corollary to #1/#2 (2026-07-19; the record states no ratifier):* where published
research is used to justify a design, **every load-bearing claim is labeled FACT** (stated or
measured in a paper actually fetched and read), **THEORY** (established published theory), or
**CONJECTURE**. The central sources are extracted **independently by two or three passes each and
cross-checked** for agreement, and **a source that could not be fetched is flagged with no equation
carried out of it** — the gap is stated instead of filled. *Why:* it follows from #1 itself. A
citation to a paper nobody read is not a fact basis, and an equation reconstructed from a snippet is
an assumption wearing a citation. This SHARPENS #17(a) rather than restating it: #17(a) requires the
FACT / THEORY / ASSUMPTION labels on a design's own premises; the unfetched-source rule and the
independent cross-extraction are what this adds, and they bind on the reading of the literature
rather than on the ledger.

*Provenance: principles 1–11 are the user's standing list; #12 (no information loss) and
#13–16 were ratified by the user on 2026-07-06; #17–19 (the Premise Gate + the Class-A/Class-B
prohibitions) and the surprise-scope rule were ratified by the user on 2026-07-10 — analysis
and evidence in `cowork_premise_gate_reflection.md`; #20–#24 (evaluation statistics, the
ground-truth ceiling, gate/transition governance) and the constrained-optimum ledger corollary
were ratified by the user on 2026-07-18 at the joint-estimator plan review — analysis in
`cowork_joint_estimator_architecture.md` §6/§7, operational rows OI-176…OI-181; the
decision-neutrality corollary was ratified by the user on 2026-07-26 at the notation-layer
adoption increment's decision surface — analysis in `cowork_notation_adoption_increment.md` §2. Companion standing rules elsewhere: the
⛔ TOTAL UNIFICATION rule (`records/cowork/handoff/cowork_handoff.md`), the MEASURE-BEFORE-BUILD gate
(`cowork_engage_arc_plan.md`, now the middle stage of the #17 funnel), and the doc-sync,
layer, and gate policies below.*

**Delegation pointer (the fifth home case; written 2026-08-03 on the user's direction, the OI-293
write list).** The ratified contract for the ORDER OF WORK from here to the precision phase — the
arc sequence, the MEASURE-BEFORE-BUILD gate, and the Stage-4 rules — is `cowork_engage_arc_plan.md`
(RATIFIED by the user, 2026-07-07) — D-278, D-279, D-311 — which this file points at and does not
restate. *(The naming in the paragraph above is a citation inside a list, which rule (i) does not
admit as a delegation; and rule (j) records that a document being a SOURCE of delegations does not
make it a delegation TARGET. This paragraph is what makes it one.)*
