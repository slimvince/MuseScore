# Claude Code and Cowork — standing instructions for this repository

This is the core, kept under 200 lines (Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`). The detailed rules live, unchanged,
in `docs/rules/`; the table below says which file a task reads. A file there governs in its own words; this core points.
Former wordings and history are in git, and in `CLAUDE_ARCHIVE.md` behind the pointers the rule files carry.

## Guiding principles

The standing decision guides for all work here; they override convenience. Their full text, with every amendment,
corollary and provenance, is `docs/rules/guiding_principles.md`; read it before changing or challenging a principle.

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
11. **Regression test cases always in sync with code; regression-test between iterations.**
12. **No information loss.** Negative/exclusion evidence is information ("finding by exclusion") —
    carry a ruled-out possibility at low confidence rather than dropping it, unless the exclusion is
    recomputable from what is kept.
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
    values enter docs only via generated artifacts (the `manifest.json` pattern).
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

Corollaries (full text in `docs/rules/guiding_principles.md`): a constrained optimum records the unconstrained best
alternative; surprises are allowed in explorational runs only (desk-simulate, then read-only probe, then build); a
derived fact is published once on its producing layer's output, consumers read it; designs are chosen for the best
inference first, reuse only breaks ties; research claims are labeled FACT / THEORY / CONJECTURE, and an unfetched
source carries no equation. The order of work is `ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md`
§3 (the phases, their order and each phase's closing act); where the work stands is
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` §4.

## Read when the task touches it

| Task | Read |
|---|---|
| Any open issue, or opening a stage | `OPEN_ITEMS.md` (index) and `docs/rules/open_items_register.md` |
| Any decision, ratification or shelving | `DECISIONS.md` (index) and `docs/rules/decisions_register.md` |
| Building, testing, or running a measurement tool | `BUILD_AND_TEST.md` and `docs/rules/build_and_test.md` |
| Measuring the analysis, gates, thresholds, baselines | `docs/rules/gate_and_preset_policy.md` |
| Scoring logic in `chordanalyzer.cpp` | `docs/scoring_model.md` and `docs/rules/scoring_model_rules.md` |
| The joint estimator's behavior | its section of `ARCHITECTURE.md` and the factorization contract it delegates to |
| Any task involving scores | `docs/score_inventory.md` (`docs/rules/score_corpora.md`) |
| Editing MuseScore's own code, or a dependency update | `docs/rules/local_patches.md` (checked by `tools/audit/local_patches_check.py`) |
| Running bash commands | `docs/rules/bash_rules.md` |
| Writing a specification, design, or decision surface | `cowork_design_doc_template.md` and `docs/rules/conventions.md` |
| Anything about the old analysis (deleted 2026-12-26, tag `pre-deletion-2026-12-25`) | `records/cowork/fix_plan/deleted_in_run14_2026_12_25.md` |
| Changing or challenging any rule | its file above, then `CLAUDE_ARCHIVE.md` at its pointer |

Current state and baselines: `STATUS.md`. Never rely on memory of earlier sessions for them.

## Project context

MuseScore Studio. The active area is the `composing` module (`src/composing/`), harmonic analysis. When working there,
Claude Code is pre-authorized to edit `src/composing/`, `src/notation/internal/notationaccessibility.cpp` and
`ARCHITECTURE.md`, and to build and test without asking. Stop and ask on a regression, on a change outside those
files, or before modifying `chordanalyzer_catalog.musicxml` (ground truth). Full text: `docs/rules/autonomous_operation.md`.

## Build and test

```
# Build — use PowerShell Start-Process (cmd.exe //c fails in MSYS2/Git Bash)
powershell.exe -Command "Start-Process 'C:\s\MS\setup_and_build.bat' -Wait -NoNewWindow"
# Tests (in ninja_build_rel/): composing, notation, pipeline snapshots
cd C:\s\MS\ninja_build_rel && ./composing_tests.exe
cd C:\s\MS\ninja_build_rel && ./notation_tests.exe
cd C:\s\MS\ninja_build_rel && ./pipeline_snapshot_tests.exe
```

Both test suites pass after every code change. Goldens are refreshed (`--update-goldens`) only when the output change
is verified correct. Bash: append `; echo "exit:$?"` to any command that may fail, and redirect large output to a file.

## Conventions

- American English throughout — "analyzer" not "analyser".
- Commit only when explicitly asked.
- Never guess. Never work from memory when a documented source exists: open it and cite it.
- No self-invented labels, abbreviations or jargon. Music-theory words keep their musical meaning; a non-musical use is
  always qualified (*candidate score*, *map key*, *measurement tool*).
- Every design decision carries its defense at its home; where none is recorded, say "derivation not recorded".
- Investigate by default; do not ask whether to investigate.
- Decision surfaces: apply the principles first; where a real choice remains, the whole surface as text first, ending
  with all its questions, which may be answered together, unless it still needs a check after it is presented (then
  the questions in a later turn, after the check, one decision per turn). Full rule: `docs/rules/conventions.md`.
- The Cowork side reads working-tree files with the file tools, not shell text utilities.
- Full conventions, with every ruling: `docs/rules/conventions.md`.

## The self-check after every coding exercise

After every coding exercise — code, scripts, measurement tools and document edits alike — and before reporting it
done: re-read the actual diff of every touched file and check it against the principles, the conventions, the gate
policy and `DEFECT_TYPES.md`. Surface any violation at once (an `OPEN_ITEMS.md` row if it cannot be fixed in scope).
Full text: `docs/rules/self_check.md`.
