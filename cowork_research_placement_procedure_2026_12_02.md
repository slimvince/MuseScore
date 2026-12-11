# The procedure for placing everything the external research offers — 2026-12-02

> **STATUS: PROCEDURE, written on the user's instruction** (Ruling 1 of
> `records/cowork/rulings/cowork_rulings_2026_12_02_parallel_paths_sitting.md`). It is applied from the next
> sitting. It changes no specification text and no algorithm. The questions in §5 are the user's to rule, one per
> turn; until he rules, the currently decided method is the one the derived specifications and `FRAMEWORK.md` state.
> Written by the Cowork sitting that booted on handoff entry 1420, model `claude-opus-5-5`.

## 0. What it is for

The research at `C:\s\ms-antigravity` is this project's (Ruling 2 of
`records/cowork/rulings/cowork_rulings_2026_12_02_research_comparison_procedure_sitting.md`). It was made for the prime
objective, maximum-precision inference. This procedure makes sure that nothing it offers is lost: every method,
building block, path, rule, parameter choice, corpus lead, diagnostic or claim, and every confirmation, disagreement or
unproven alternative found when it is compared with our record, ends up in a proper place where later work will meet
it. A missed item is meant to make a check stop, not to slip through.

## 1. The two places where inference runs (Ruling 2 of the parallel-paths record)

1. **The software product.** One entry to inference. Behind it, parallel methods are not forbidden, even where their
   readings are mutually exclusive or incompatible. Their differing results are kept and weighed where possible. A
   rule that applies to the whole product still binds every method; the one this sitting met is that no language
   model runs in the product (`records/cowork/rulings/cowork_rulings_2026_11_07_llm_test_only_sitting.md`, Ruling 1).
2. **A separate workflow** that looks at scores and is not part of the shipped product. Language models belong only
   here.

A rule of the derived specifications governs our current method; it does not by itself exclude another method from
the product.

## 2. The steps

1. **Protect the research first.** Establish whether `C:\s\ms-antigravity` is under version control with an
   off-machine copy. If it is not, the user is told, and bringing it under the central repository is proposed before
   any sorting. Established 2026-12-02: not under version control; the user ruled it its own private GitHub repository
   (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_02_research_protection_sitting.md`).
2. **One ledger of everything the research offers.** A file listing each distinct thing the research proposes, each
   with a short identifier and the research file and line where it is stated. It is built by a script from the
   research's own indexes (its method map, building-block registry and inventory, which its handoff links), not by
   hand. It is seeded with the 34 rows (T1–T34) of `cowork_research_methods_comparison_l2_2026_12_02.md`. Its place
   and form are set by the sitting that builds it.
3. **Every entry gets a path, a class and a destination** (§3). An entry that bears on several places gets a pointer
   at each.
4. **Pointers in both directions, checked by a script.** Every destination carries the entry's identifier; every
   entry names its destinations. The script stops if an entry has no class, if a destination does not contain its
   identifier, or if an identifier in the record is missing from the ledger; it reports the count of unsorted
   entries. It runs at every landing run.
5. **A gate.** The measurement-design phase does not open while any entry is unsorted, unless the user has ruled to
   defer that entry, with the reason recorded.
6. **Claims traced.** A claim the research makes about a paper is checked against the paper with
   `reading_pass\tools\paper_digest.py` before it carries weight; the entry records whether that was done.
7. **An independent spot-check.** A sitting that did not do the sorting re-checks a sample of placements against the
   research text. A wrong placement found sends its whole batch back for re-checking. (The script catches items never
   placed; it cannot catch an item placed in the wrong class.)
8. **Sorting in batches, sized for credits.** Steps 1 and 2 can be one sitting. Sorting goes by research file; after
   each batch is landed and proved, the sitting judges out loud whether another fits (the user's rule of 2026-11-10
   applied here). The checking script and the gate go into a Claude Code instruction, written and checked by a Cowork
   session.

**Nothing is ever deleted.** An entry ruled out, or retired under §4, stays in the ledger with the ruling or the
measurement that put it there (#12).

## 3. Paths, classes and destinations

**Path** — one of: the product's inference (as a parallel method, or as a change to our current method); the separate
workflow; both; measurement only; outside our layers.

| Class | Meaning | Destination |
|---|---|---|
| Confirmation | The research agrees with our statement | Beside that statement in the derived specification, as independent support |
| Our current method rules otherwise | Our statement decides differently, unmeasured | Beside our statement, as a published alternative; as a candidate parallel method unless a product-wide rule excludes it; and onto the measurement list |
| Alternative path or building block | Possibly better or worse, not known | Into the specification as a declared parallel method (once §5 item 1 is ruled), or into the separate workflow's design if a product-wide rule excludes it; and onto the measurement list |
| Candidate answer | Bears on a question already open (an OQ-L2 question, a charter design point, a statement that leaves a rule undeclared) | Attached to that open question |
| New question | Our specification is silent | Proposed to the user as a new open question in the owning specification |
| Measurement input | A corpus, protocol, diagnostic or comparison design | Into the measurement-design phase's inputs in `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6 |
| Outside our layers | Not about what our layers do | Kept in the ledger, the reason written |
| Not yet sorted | Not yet read | Counted; blocks the gate of step 5 |

*Staleness fix, 2026-12-10 (the user's rule of 2026-09-22), the table above kept as it stood:* for the writing of the
sorted rows into the specifications, the row "Alternative path or building block" is overtaken by the ruling of
2026-12-09, 22:21, which adopted "alternatives as candidate parallel methods": such a row is listed in `FRAMEWORK.md`
§8.7 as a candidate, not admitted, and admitting one is a separate ruling that changes the algorithm. The form of the
written lines is the ruling of 2026-12-10, 15:55 (`records/cowork/rulings/cowork_rulings_log.md`).

## 4. Retirement (Ruling 3 of the parallel-paths record)

A building block, or a whole path of them, is scrapped when it is shown never to do inference better than the
alternatives. The test, as written here for the user to correct:

1. **Measured, not judged.** Until measured, it stays (the user's rule of 2026-10-07).
2. **Better nowhere.** It is better on no part of the measurement corpus (no repertoire, style or kind of passage),
   with every difference read against the measurement's uncertainty (#24); being worse on average is not enough.
3. **Judged by what it adds to the pool.** Because readings from all methods are pooled, the test is whether removing
   it leaves the pooled result no worse anywhere: a method that loses every head-to-head comparison can still supply
   the right reading as a rival the others miss.

A retired item leaves the product, not the record: it stays in the ledger with the measurement that retired it.

## 5. Questions for the user, each in its own turn

1. **The admission statement.** The specification statement that the product's one entry to inference admits
   parallel methods, and that every reading carries the name of the method that produced it. *Changes the algorithm
   as the specification defines it.* Ruled "A" 2026-12-02 (Ruling 2 of the research-protection record).
2. **How readings from different methods are weighed against each other.** L2-S40 says our masses are the model's
   own and not calibrated probabilities, comparable only within one publication, so masses from two methods cannot
   simply be compared. Routes seen so far: show each method's masses side by side with the method named; fit a
   combination of the methods; calibrate each method first, then combine. Ruled "4" 2026-12-02: side by side until a
   measurement decides, the routes compared in the measurement-design phase (Ruling 3 of the research-protection record).
3. **Principle #6** ("one path per concern"). [reading: each method is a different source of alternatives, and pooling
   them is the one path for that concern, so #6 does not forbid parallel methods; its wording does not say so.] A
   sentence recording the reading, so no later session uses #6 to block a parallel method. *Documentation only.*
   Ruled "yes" 2026-12-02, sharpened by the derivation put with it: each method's named reading is its own fact; a
   parallel method reads what the lower layers publish and does not re-derive it (D-100); a shared building block is
   implemented once; a pointer at #6 in `CLAUDE.md` (Ruling 4 of
   `records/cowork/rulings/cowork_rulings_2026_12_02_principle_six_sitting.md`).
4. **The separate workflow's purpose and home.** Development only, to improve the product (as the language-model
   ruling says), or also analysis of scores for its own sake? Its existing design for language models is
   `docs/llm_triage_design.md` (named in `records/cowork/rulings/cowork_rulings_2026_11_07_llm_correction_sitting.md`,
   derivation 3); it was not read by this sitting. Asked at 16:21; not yet answered.
   Ruled "yes" 2026-12-02: a development tool giving an independent second opinion; never its own implementation of
   our inference (our readings come from the product's one entry); the term means only this; its design goes in a new
   file created when first needed, the triage document being stale background (Ruling 5 of
   `records/cowork/rulings/cowork_rulings_2026_12_02_principle_six_sitting.md`).
5. **Whether the separate workflow reads our L0/L1 publication or reads the score independently.** Reading ours avoids
   duplication; reading independently gives a truer second opinion, our errors not being passed on. Ruled "yes"
   2026-12-02, as settled by derivation: the second opinion reads the score directly; our side comes only from the
   product's one entry (Ruling 6 of `records/cowork/rulings/cowork_rulings_2026_12_02_principle_six_sitting.md`).

## 6. Not yet established

- The form of the research's indexes the ledger script would read (step 2).
  *Established 2026-12-02 for the first batch (entry 1433): the method map's §4 table and its composite rule, the
  component registry's §2 table, and the internal atom index's rows; the script is
  `reading_pass/tools/gen_research_ledger.py`, its output `reading_pass/research_ledger.md`. The research inventory and
  the other identifier families the script lists are the next batch. The line above is kept as it stood.*
  *Second and third batches, 2026-12-02/03 (entry 1434): the falsification protocol's strata and comparisons, the
  blind-spot register, the interface contracts, the P-R0-CBP0 profile, the corpus candidate register (candidates,
  paper micro-cases, exclusions, paper examples), the research inventory's one own proposal, and the eight P-X0
  owner decisions; 163 entries. The inventory's rows for papers are sources for step 6, not entries [reading]. Research
  files that no source the script reads indexes are not yet covered.*

## 7. How it sits with the rulings already made

- **Ruling 1 "A" of the comparison procedure** (2026-12-02) still governs the order of the comparison work; this
  procedure decides where its results land.
- **The placement ruling of 2026-11-29** (`records/cowork/rulings/cowork_rulings_2026_11_29_antigravity_placement_sitting.md`,
  Ruling 1 "B") [checked]: the research is considered at the coherence review that closes the detail-specification
  phase, and its empirical comparisons go to the measurement-design phase. This procedure is consistent with it.

*Written 2026-12-02 by the Cowork sitting booted on handoff entry 1420, model `claude-opus-5-5`.*
