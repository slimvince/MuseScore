# Rulings — three ideas of the user's: a survey of the uncovered research files, checking research claims against the papers, and building in dependency order, 2026-12-03

> **STATUS: RULING RECORD.** Cowork, 2026-12-03 (Stockholm), the sitting booted on handoff entry 1439. An interim
> carrier, landed in git by the next landing run (the standing file §2 item 13). **No act of this sitting is a commit.**
> **[checked]** means read at the object by this sitting; **[relayed]** means taken from a record not re-read at its
> home; **[reading]** means this sitting's inference, open to the user's correction.

## 0. How it arose

The user gave three ideas to a read-only Cowork sitting on 2026-12-03 between 09:43 and 09:53, and at 10:05 asked the
sitting whose handoff entry is 1439 to persist them in this record, with his words verbatim, a pointer from the
standing file (`records/cowork/handoff/cowork_rules_and_plan_in_force.md`), and the record checked first so that what
the record settles is settled from it. His 10:05 message stands word for word in
`records/cowork/handoff/cowork_handoff_entry_one_thousand_four_hundred_thirty_nine_log.md`; that sitting did not take
the task up (two degradation tells) and handed it to this sitting as entry 1439 §3 item 0.

**The source.** The user's words below are quoted from his 10:05 message, which quotes his own earlier words with their
times. The earlier read-only sitting's replies are not a source; where his 10:05 message records his agreement with one
of its readings, that agreement is quoted.

**No decision was put to the user.** For each idea the record settled what it settles (§1 to §3 below); no real choice
remained that the record does not answer, so no decision surface is owed (`CLAUDE.md`, Conventions, the
decision-surface block, steps 1 and 2).

## 1. Idea 1 — a survey of the research files no batch covers, by Codex, while the user's Claude credits are out

**The user's words, verbatim.** (09:43): *"My credits for using you will run out later today and not be reset until
late friday. I have some credits in Codex/chatGPT (Sol 6.2, Astra 6.2, Terra 6.1, Luna 6) that maybe could be put to
some use in the meantime?"* (09:44): *"Mechanical work like "a survey of the 556 research files no one has looked at".
Sounds good. But - did not the external research read all (at least tiers 1, 2, 3 and most of 4) already - and
categorize/summarize them?"* (10:05, on what the survey is for): *"The survey is to give me the facts for that
correction. Its output is a draft that a Claude sitting checks before anything rests on it (#19)."*

**What the record settles** [checked]:
1. **The number is now 555, not 556.** The ledger's section "Coverage of the research files" of
   `reading_pass/research_ledger.md` counts 573 research files listed, 17 indexed, 1 sorted and 555 not yet covered;
   the one sorted is `PHASE6_CORPUS_DISCOVERY_RECONCILIATION_2026_11_20.md`, read with batch 6. The survey takes its
   list from that section and does not rebuild it (his 10:05 words).
2. **What "that correction" is.** The papers rule of entry 1436 §2 item 1, open to his correction [relayed]: the
   ledger script treats every file under `external_documents/` and `all_extracted/`, and every `.pdf` or `.png`
   elsewhere, as a paper, and lists every other tracked file (the ledger's coverage section states it so) [checked].
   The previous sitting's reading, which his 10:05 message states as not established, is that many of the 555 are the
   research's own one-paper summaries and cross-checks, which sit outside those two folders and so are counted. The
   survey is to give him the facts for that correction; it decides nothing.
3. **Its standing.** The survey's output is an untrusted draft. Nothing rests on it until a Claude sitting has checked
   it at the files (#19); that check is the first step of the sitting after his credits return (handoff entry 1440 §3).
4. **Where its instruction lives, and why that folder is safe.** `reading_pass/external_drafts/`. Checked at the tools:
   no tool under `tools/audit/`, `tools/audit/decisions/`, `tools/audit/stretch_verify/` or `reading_pass/tools/` lists
   the folder `reading_pass/` from the disk, as `tools/audit/gen_per_session_reading.py` lists
   `records/cowork/handoff/`. Two tools name files inside it by path (`gen_derivation_boot_pack.py`, files under
   `reading_pass/extracts/`; `gen_research_ledger.py`, the file `reading_pass/research_sorting.md`); two walk the whole
   tree (`check_reference_map.py`, a one-off check of a report of 2026-09-16; `gen_artifact_inventory.py`, whose list of
   untracked files its own `--check` leaves out). The tools in the other folders under `tools/` were not searched.
5. **Which model.** The record says nothing about Sol 6.2, Astra 6.2, Terra 6.1 or Luna 6, so the choice is his, and the
   instruction says so.

**Where it lands.** The standing file §6, as a plan item: the instruction is written and checked by this sitting; the
user runs Codex; the next Claude sitting checks the output first.

**Documentation or algorithm.** Neither: work ordered. It writes no specification text and changes no algorithm.

## 2. Idea 2 — research claims checked against the papers themselves, when a specification first rests on them

**The user's words, verbatim** (09:49): *"At some point, maybe when writing the most detailed version of a specific
specification (or let claude code do it when translating spec to code? probably worse.), we should quality check what
we believe that far with what the research actually said (if we aer in doubt or in a part of implementation where
research is sparse). A lot of the extraction of klnowledge from the actual papers were done with LLM:s probably not as
good at this as Opus 5.5."*

**The reading he agreed with, as his 10:05 message records it:** *"the check is made when a specification statement
first comes to rest on a research claim (the most detailed specification work, and the premise ledger of #17 in
measurement design), not by Claude Code at translation time. It is made first for load-bearing claims, where research
is sparse, and where the research's own summary is our only reading of a paper. The research's summaries are an
untrusted source, a pointer to where to look, never evidence."*

**How it sits with the three rules he named, each read at its home** [checked]:
1. **Step 6 of the placement procedure** (`cowork_research_placement_procedure_2026_12_02.md` §2): *"A claim the
   research makes about a paper is checked against the paper with `reading_pass\tools\paper_digest.py` before it
   carries weight; the entry records whether that was done."* Ruling 3 of
   `records/cowork/rulings/cowork_rulings_2026_12_03_sorting_procedure_sitting.md` places that check "when the entry is
   about to carry weight", read there as "in practice at the measurement-design phase or the coherence review
   [reading]". **This idea sharpens both on three points:** WHEN, the moment a specification statement first comes to
   rest on the claim (the most detailed specification work, or a #17 premise ledger); WHO, a Cowork sitting, never
   Claude Code at translation time; and IN WHAT ORDER, load-bearing claims first, then where research is sparse, then
   where the research's own summary is our only reading of the paper. It widens the check from a claim the research
   makes about a paper to "what we believe that far", where it rests on a paper.
2. **The theory-grounding corollary in `CLAUDE.md`** (after principle #24): a load-bearing claim is FACT only if
   *"stated or measured in a paper actually fetched and read"*, and central sources are extracted independently by two
   or three passes and cross-checked. **This idea sharpens it at one point:** a summary written by the research's
   language models, or any summary of a paper, is not the paper read; it is an untrusted source, a pointer to where to
   look, and a claim resting on it alone is not FACT. It does not narrow the corollary, and changes nothing in it.
3. **Ruling "b" of 2026-12-02** (Ruling 2 of
   `records/cowork/rulings/cowork_rulings_2026_12_02_axis_specification_route_sitting.md`): for the voice-leading
   axis's derivation, the second extraction is made per load-bearing claim when the statement resting on it is
   written, from a fresh reading of the page. **This idea agrees with it in timing and in the page as the object; it does
   not extend ruling "b"'s narrowing beyond that axis** [reading]. Ruling "b" narrowed the corollary for one axis;
   this idea sets an order of priority ("first") and narrows nothing, so outside the axis the corollary stands as
   written.

**Where it lands.** The standing file §2, as a standing rule, pointing here. It restates none of the three rules (#6).

**Documentation or algorithm.** Neither: procedure only. It writes no specification text and changes no algorithm.

## 3. Idea 3 — building in dependency order, each block specified, built, tested and proved before the next

**The user's words, verbatim** (09:53): *"Also, I think we should do the implementation layer by layer (or in terms of
Antigravity's map and atomci building blocks - block by block) in a dependency order - start with extracting facts from
score, then go on to next piece of logic that depends on it etc. We spec, build, test each step and prove t before we
move to next atomic software building block."*

**What the record settles: it is a sharpening of how the fix plan is carried out, not a new route** [checked at each
home, reading where marked]:
1. **The phase structure** (the user's ruling of 2026-08-15; `ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md`
   §3.6 and §3.7, which `CLAUDE.md`'s Conventions name as the ruled definitions' home): the audit comes first, and no
   fix is designed during it; then *"ONE prioritized fix plan over the complete list — each fix at its proper layer,
   grouped with its family, ordered, refits named — and only then design and build"*. The plan is to be "ordered" but
   the record does not say by what. **This idea gives the order (dependency order, starting from the facts taken from
   the score) and the step for each block (specified, built, tested, proved before the next).** It moves neither the
   audit nor the fix-plan gate [reading: his words do not say the audit is skipped; if he meant a block-by-block
   rebuild in place of the audit, that would be a new route, and is his to say].
2. **#8 and the firewall line (D-593, homed at `cowork_l1l4_completion_ledger.md`, its "STANDING FIREWALL" block):**
   build-it-right is allowed, tuning accuracy on hard cases is not, until the build is finished. Building block by
   block in dependency order is build-it-right; it does not open accuracy tuning.
3. **What "finished" means for a layer (D-592, the same file's purpose block):** *"restructured + built + dead-code
   resolved + legacy retired + regression/reachable-branch tested, specs synced to as-built, nothing left"*. **"Prove it
   before we move to the next" adds a proof to that bar at each block**, and the proof differs by kind [reading]: for
   the facts taken from the score (L0, L1), exact agreement with the score; for a fitted layer, a held-out measurement
   with its uncertainty (#20, #21, #24). Each layer's proof criterion is stated when its most detailed specification
   is written.
4. **The delegation to `cowork_engage_arc_plan.md`** (`CLAUDE.md`, the *Delegation pointer* paragraph closing the
   guiding principles): that plan already ruled a dependency order for audit certification (its EG-7, 2026-07-10:
   *"an E4 step may not open until every layer it DEPENDS ON — not merely touches — has passed its exhaustive
   premise+fact audit"*, layer by layer from L1). **This idea carries the same dependency order from certifying into
   building.**
5. **What a building block is, for our method** [checked at the statements]: L2 is one joint decision. L2-S11 decides
   the boundaries *"together with the tonality, the chord and the assignments, in the one decision"*, and L2-S23 makes
   the assignments *"part of the one decision"*. So for our method the unit at L2 is the layer; it cannot be split into
   separately built and proved parts. The research's atom index calls its parts *"map documentation"* that creates *"no
   software components"* [relayed from batch 4 of `reading_pass/research_sorting.md`]. Block by block applies to
   parallel methods under `FRAMEWORK.md` §8.7, where *"A building block two methods share is implemented once"*
   [checked].
6. **The existing production joint estimator** is unaffected until the audit: under the decision-neutrality corollary
   in `CLAUDE.md`, what exists either serves the chosen design or retires, and that is the audit's and the fix plan's
   finding, not this record's.

**Where it lands.** The standing file §6, under the work after the L3 cycle, as the way the fix plan is carried out.

**Documentation or algorithm.** Neither: it orders future work. It writes no specification text and changes no
algorithm.

## 4. The currently decided method, unchanged by this record

As the standing file §4 states it: L0/L1, L2 and L3 as their derived specifications state them, L3 ratified on
2026-11-29 except L3-S30's Defense sentence on `V6 V65`; the voice-leading axis as its draft stands, not ratified.

## 5. What this record does not do

It writes no specification text, allocates no decisions-register identity (the register cannot accept one while
`cowork_register_rule_c_suspension_2026_08_28.md` is the route), and edits none of the rules it sharpens; they stand at
their homes.

*Provenance: Cowork, 2026-12-03 (Stockholm), the sitting booted on entry 1439, model `claude-opus-5-5`. The user's
words: 09:43, 09:44, 09:49 and 09:53, as quoted in his message of 10:05.*
