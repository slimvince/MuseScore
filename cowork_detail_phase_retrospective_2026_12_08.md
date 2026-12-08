# The detail-specification phase's retrospective (§3.9): lessons with evidence, each routed to its home

> **Retrospective (Cowork writing side, 2026-12-08, model `claude-opus-5-5`), RATIFIED "yes", 09:32 (Ruling 1 of
> `records/cowork/rulings/cowork_rulings_2026_12_08_retrospective_ratification_sitting.md`).** (was: "NOT RATIFIED.")
> **Amended 09:40 by the user's ruling "A"** (Ruling 1 of
> `records/cowork/rulings/cowork_rulings_2026_12_08_redesign_first_sitting.md`): his lessons U-1 and U-2 added (§2a);
> **P-2 to P-6 are HELD, not applied, until the redesign of the working method is ruled**; P-1 stands. Written by route "B"
> (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_08_retrospective_route_sitting.md`, on
> `ratification_surfaces/cowork_retrospective_route_surface_2026_12_08.md` §5). Its sources are the five items that
> surface's §3 carries, read at their own sources; the standing file `records/cowork/handoff/cowork_rules_and_plan_in_force.md`
> §2 whole and its §6 Next line with the dated lines under it; and the user's preferences of the period. No sweep of
> the record was made. Ruled by `ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md` §3.9: every phase
> closes with a recorded retrospective, each lesson carrying its evidence and routed to its home. **This document
> PROPOSES; only the user's ratification moves anything.** **[checked]** read at the object by this sitting;
> **[relayed]** taken from a record this sitting did not re-read at its own source; **[reading]** this sitting's
> inference, the user's to correct.
>
> **Algorithm: none.** No proposal here changes the analysis method as the specifications define it. Every proposal is
> documentation, records or order of work only, and each says so on its own line.

## 0. The phase, in one paragraph

The detail-specification phase re-derived the analysis specifications inside the framework's charter. Its outputs are
the five specification files (`FRAMEWORK.md`, the L0/L1, L2 and L3 specifications and the voice-leading axis file),
which now stand at the blobs the coherence review's joint ratification approved: list 1 at commit `35549dc3f0…` and
list 2 at `f1787735cb…`, each changing exactly those five files, verified at the git objects by the sitting that wrote
handoff entry 1590 [relayed: entry 1590 §2 item 1]. The current commit is `19aa3b9897…`, `origin/master` the same
[checked at the refs]. What remains of the phase is this retrospective's ratification. The next phase is measurement
design (`ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md` §3.5).

## 1. What worked, kept as practice, nothing owed

- **Claude Code stopping on the first unexpected state.** Four runs stopped on defects in the instruction, and every
  stop was correct [checked: the standing file §6, the dated lines of
  2026-12-07 and 2026-12-08 under the Next line]. Principle #13 did its work; the cost was on the writing side (P-3).
- **Word equality proved by tool.** The second edit list's 61 edits were generated from the ratified blocks and
  replayed by tool to the expected blobs, which is what let the leaner method fold that check into the writing sitting
  [checked: the leaner-method surface §4; the standing file §6, the "second edit list written" line].
- **Verification at the git objects.** Each run was verified by reading its commits, trees and blobs with
  `tools/audit/stretch_verify/gitobj.py`, not by trusting Claude Code's closing message [relayed: entries 1589 and 1590
  §2 item 1; the user's rule of 2026-09-03].
- **Ruling records written at the first ruling.** The rulings this sitting traced each have their record on disk
  [checked at the ruling records this sitting read; the framework retrospective's P-4, ratified 2026-08-29].
- **Changing the method when the user saw the pace.** The leaner method was written, ruled and in use within the same
  evening (22:09 to 22:15 on 2026-12-07), and the next steps were taken under it [checked: the standing file §2 item 32].

## 2. Lessons that propose a change, each with its evidence and its home

**P-1. The two frozen records that the dispatches of 2026-12-07 regenerated go back to the blobs they held when their
tools were retired.**
*Evidence:* `tools/audit/guard_state.json` lists `gen_l3_outgoing_population.py` and `gen_per_session_reading.py` under
`historical_records`, and says of every such record: *"The artifact is PRESERVED exactly as the wave that produced it
wrote it"* [checked]. Yet commit `9e26a33a3c…` regenerated `tools/audit/l3_outgoing_population.json` and
`tools/audit/per_session_reading.json`, and `e10ac4ac63…` regenerated `per_session_reading.json` again [relayed: entry
1589 §2 item 4, which checked the commits at the standing file, not at git]. A reader of either file today reads a
later state under the label of a frozen record.
*The alternative:* leave them; git history keeps the frozen versions, so by #12's own recomputable clause nothing is
lost. Against it: the file on disk would go on stating something its own label says it does not.
*Home:* the next Claude Code run, as one commit, each file pinned to its frozen blob, which the writer of that run
establishes from the git objects. *Documentation and records only; no algorithm.*
*Why it is put to you rather than fixed as staleness:* each file records a measurement, and your rule of 2026-09-22
does not reach a measured value.

**P-2. A dispatch's list of checks is taken from the guard's live list, and a frozen record cannot move silently.**
*Evidence:* each dispatch of 2026-12-07 copied its list of checks from the one before, and no sitting compared that
list with `historical_records` [relayed: entry 1589 §2 item 4]. That copying produced P-1's regenerations and the fourth
stop (`297b1c6add…`, where retired tools were run as live checks) [checked: the standing file §6, the Added line of
2026-12-08 by the sitting booted on entry 1588]. The ruling of 2026-08-08 already says that a frozen record is guarded
by *"a STOP on the snapshot's own bytes"* (`cowork_audit_protocol.md`, the section on frozen generated records)
[checked]; the retirements of 2026-12-06 froze the records by leaving them as committed, with no such stop, so the
regenerations succeeded quietly [reading: from the `historical_records` text, which names no blob].
*The proposal, two halves:* (a) a dispatch writer lists the checks a run will make from `runs` in
`tools/audit/guard_state.json` at the start commit, by a container script over the staged file, and never by copying
an earlier dispatch; (b) `historical_records` gains each frozen record's blob, and the guard stops when a frozen record
differs from it.
*The alternative:* (a) alone, a writing rule without a mechanism. Against it: #19, a promise in prose is what the
2026-08-08 ruling refused to rely on.
*Home:* (a) `cowork_audit_protocol.md`, the dispatch protocol, beside the section on a dispatch's declared start state;
(b) `tools/audit/gen_guard_state.py` and `tools/audit/guard_state.json`, made and established by a Claude Code run.
*Documentation and tooling only; no algorithm.*

**P-3. Every dispatch opens with a check of its whole start state that commits nothing, and it reports every
difference at once.**
*Evidence:* four Claude Code runs stopped on instruction defects, each about the state of the repository at the start
commit: a surface amended and never committed (`96ad49fb51…`); two derived files already out of date that the
instruction did not name (`fce85facee…`); a check run before the file it needed was committed (`f163efee3e…`); retired
tools run as live checks (`297b1c6add…`) [checked: the standing file §6, the Added lines of 2026-12-07 and 2026-12-08].
Two of the stops came after commits had already been made (the run behind `fce85facee…` after act 1 and the landing;
the run behind `297b1c6add…` after the landing) [checked: the same lines]. In the fourth, act 2 would have stopped again at two more
retired tools [relayed: entry 1589 §2 item 2]. The user's words on that stop: *"fourth fifth time?"* [checked: entry
1589's log]. The section on a dispatch's declared start state (`cowork_audit_protocol.md`, ruled 2026-08-18) already
requires the writer to state the start state correctly [checked]; what failed is that the writer states it by
reasoning, and the container cannot run the repository's checks.
*The proposal:* the dispatch's first act runs, at the start commit, every check the dispatch will later rely on, plus
`changed_paths.py`, compares each result with the declared start state, and on any difference stops having committed
nothing, listing all the differences in one report. The third stop's defect is also recorded as an instance at
`DEFECT_TYPES.md` DT-20 (an instruction whose own precondition defeats one of its requirements).
*The alternative:* more checking on the Cowork side before handover. Against it: the container holds staged copies,
not a working tree, so it cannot see a modified tracked file or run a generator's `--check`; P-2 (a) is the portion
of that alternative the container can do.
*Home:* `cowork_audit_protocol.md`, the section on a dispatch's declared start state, as an added clause; DT-20's
instance by a later Claude Code act. *Documentation and order of work only; no algorithm.*

**P-4. New wording is checked against the writing conventions by tool before it is put to you.**
*Evidence:* the applied text, ratified word by word, contains British spellings (*labelled*, *analysed*,
*neighbouring*) and bare *scale*, *tie*, *part* and *note* in their everyday sense [checked: the run's report
`records/cc/reports/cc_report_coherence_review_application_run_resumed_2026_12_08.md` §7 (2); not yet at the
specification text]. The tools proved the words equal to the ratified wording, not that the wording kept the
conventions. It was reported by Claude Code's self-check after application, when you had already ratified the wording [reading:
 no earlier report is known to this sitting].
*The proposal:* the sitting that writes a wordings surface or an edit list runs a convention check over every new
sentence before the surface goes to you: American spelling, and the bare reserved words of `CLAUDE.md`'s list. The
check is a small container script, established once against a hand search (#19), and added to the shell allowance of
the standing file §2 item 11.
*The alternative:* rely on the writer's own reading. Against it: that is what happened, over two edit lists.
*Home:* the standing file §3 (the rules for applying rulings to the specifications) and §2 item 11. The fixes
themselves are already carried to the next edit list (entry 1590 §3 item 2) and are not asked here. *Documentation
and tooling only; no algorithm.*

**P-5. A ruling that amends standing rules is written into each rule it amends, at that rule's place.**
*Evidence:* the leaner method (Ruling 1, 2026-12-07, 22:15) amends the standing file §1 item 1, §2 items 5, 11 and 24,
and §3 item 7, but §2 item 32 only says *"the ruling governs"*; the items themselves still read as before [checked:
the standing file §2]. Three consequences followed. Entries 1588 and 1589 each recorded the missing out-loud capacity
judgment as a departure from item 5, which the ruling amends *"in practice"* [checked: entry 1589 §2 item 5]. The
standing file, in git since before the landing `b5dce771fb…` [relayed: entry 1590 §2 item 1, which found that landing
modifying it], still stacks every former Next line and adds each new one with *"the lines above are kept as they
stood"*, which is what the ruling's point (3) ended for files in git; the file is now 355,162 bytes [checked: lines
1372 to 1386 of the staged file; size at staging]. And its *"Steps still owed"* list still names the comparison with
the external research and the axis file's ratification act as owed, although its *Done* list records both as done
(entries 1420, 1421 and 1532) [checked].
*The proposal:* the sitting that records a ruling amending a standing rule rewrites that rule at its place in the same
act, keeping a pointer to the ruling; the former wording lives in git where the file is in git.
*Home:* the standing file §1, as a new item. *Documentation only; no algorithm.*

**P-6. Each handoff entry states the progress of its step, in work done per sitting, and a falling rate is reported
unprompted.**
*Evidence:* your words of 22:09 on 2026-12-07: *"we are going progressively slower doing more and more work not
progressing"* [checked: the standing file §2 item 32]. The first edit list took eleven sittings for 63 edits, the
second seven for 61 [checked: the leaner-method surface §1]. Your yardstick for speed is *"number of work done per number
of sittings"* (2026-11-29), you asked on 2026-12-05 to hear *"after each session how we are progressing"*, and on
2026-09-26 you asked to be told unprompted if the correction mechanisms became over-ambitious for the work [checked:
your preferences of the period]. **UNSETTLED:** whether any sitting before 22:09 reported the slowdown. The material of
route B does not settle it; a targeted search would (see §3, item 4).
*The proposal:* each entry's §1 carries one line: the step in hand, how much of it is done in its own units (edits,
batches, acts), and how many sittings it has taken; when the rate falls from one sitting to the next, the sitting says
so to you in its closing message.
*The alternative:* none on top of your 2026-12-05 ask. Against it: that ask names no yardstick, and the slowdown was
seen by you first.
*Home:* the standing file §1 item 2 (what an entry carries). *Documentation and order of work only; no algorithm.*

## 2a. The user's lessons (added 09:40), which govern over §2

**U-1. Every procedure step progressively deteriorates and creates more meta overhead, and Cowork never warned of it,
though instructed to; it was always the user.** *Evidence:* his words of 09:39 (the ruling record above); his
instruction of 2026-09-26 to be told unprompted; and this retrospective itself, whose P-2 to P-6 each add procedure.

**U-2. The procedures most likely cost more than they deliver** (cost being LLM credits and time, both money); too
little is offloaded to tools; revision history was long kept inside documents instead of git; and much is probably to
be gained by redesigning the procedures wholesale, drawing on published experience of using LLMs economically.
*Evidence:* his words of 09:39. *Home:* the redesign of the working method, the next work.

## 3. The offloading check: which work can go to Antigravity, Codex or Academia

Your direction of 2026-12-07, 16:19, asked that the revision of the method include this check [checked: the standing
file §6]; the route ruling keeps it as one section here. What stays with Claude in every case: decision surfaces and
your ratifications; writing and checking dispatches, which you hand to Claude Code (D-252); Claude Code's git acts;
verification at the git objects (#19); and the check of anything another tool delivers, since a summary of a paper is
an untrusted source (the standing file §2 item 26). Fable is not proposed; Opus stays the model here.

1. **Academia: literature questions for measurement design.** The next phase decides what ground truth is and how it
   is graded, and `CLAUDE.md` #21 records that no published per-axis agreement exists for this repertoire, with two
   corpora whose duplicate or dual annotations exist uncomputed [checked: `CLAUDE.md` #21]. Questions of that kind fit
   Academia's fixed claim format and the queue file (the standing file §2 item 30). Each claim is still checked at the
   paper when a statement of ours first rests on it (item 26). [Reading: this is where the offloading saves most Claude
   capacity in the coming phase.]
2. **Codex, Sol 6.2: mechanical passes.** Your words of 2026-12-03: *"For mechanical work Sol 6.2 is sufficient"*
   [checked: your preferences]. Candidates: the convention check of P-4 run over whole files; the "55 single-place
   parts" still to complete on the sorting's route [checked: the standing file §6 Next line], as Codex's file batches
   were taken in before (item 27, with its lighter treatment for files with no offer); and the targeted search of item
   4 below. Its output is checked under item 27's procedure.
3. **Codex, Astra 6.2: first drafts only where Claude would otherwise draft from many sources**, such as a first
   inventory of the ruled grading conventions for measurement design. Checked by close reading before anything rests on
   it. [Reading: lower value than items 1 and 2, because the conventions sit in one place, `CLAUDE.md`'s gate block.]
4. **The targeted search for P-6's unsettled question**, if you want it settled: one search over entries 1552 to 1581
   for any line reporting the pace or invoking your rule of 2026-09-26, hits written to one file and read at their
   source. It fits Sol or a Claude Code search. **UNSETTLED:** whether Codex can read the repository folder; if not, it
   is a Claude Code act. [Reading: P-6 does not depend on the answer, so the search is optional.]
5. **Antigravity: held in reserve.** The research is this project's, and more of it can be asked for under our
   ownership (item 17). Since Academia answers in a fixed format we already take in, a new compilation from Antigravity
   is proposed only where Academia's answers prove thin.

*Documentation and order of work only; no algorithm.*

## 4. Owed under rulings already made, so not asked

1. **The standing file rewritten under the leaner method's point (3):** the Next line stated as the present state,
   the stacked former wordings and Added lines dropped (git keeps them), and the stale *"Steps still owed"* list
   corrected (a staleness fix, your rule of 2026-09-22). Done by the next writing sitting, landed by the next Claude
   Code run.
2. **The convention fixes in the five specification files** go into the next edit list as documentation-only fixes
   (entry 1590 §3 item 2; the leaner method's point (2)).
3. **The axis's six facts read by no layer** get a reader named, or are declared dormant with a future reader, at the
   measurement-design phase (the standing file §6, Owed) [checked].

## 5. Carried forward deliberately, not retrospective business

Lessons about the target architecture come from the specifications' own open questions, which the measurement-design
phase reads (the route ruling). The material of route B carried no lesson about what the phases are [reading: the
phase grew stages by ruling (the axis, the research ledger and comparison, the coherence review) that §3.4 did not
name, but the phase is closing, so recording them in §3.4 would change nothing ahead]. The ground-truth ceiling
(`OPEN_ITEMS.md` OI-179) opens with measurement design, desk simulation first, as `CLAUDE.md` #21 records.

## 6. What ratifying this retrospective would do

Move P-1 to P-6 to their named homes by later acts: P-1 and P-2 (b) by a Claude Code run; P-2 (a), P-3, P-4 and P-5
as edits to `cowork_audit_protocol.md` and the standing file; P-6 from the next handoff entry on; and take section 3
as the guide for what goes to Academia and Codex in the next phase. It closes the detail-specification phase and opens
measurement design, whose standing reads go to you as a decision surface first (the standing file §2 item 9).
**Until then, nothing moves.**

*Provenance: Cowork writing side, 2026-12-08, the sitting booted on handoff entry 1590. Sources read through the file
tools on staged copies this sitting: entries 1589 and 1590 with their logs; the route surface and its ruling record;
the standing file (§2 whole; §6's Next line, the Added lines under it, the Done lines 455 to 470, the steps still owed
and the Owed list); the run's report §5 to §7; the leaner-method surface; the phase definition surface §3.5 and §3.9;
the framework retrospective; `tools/audit/guard_state.json` (`historical_records`, `summary`);
`cowork_audit_protocol.md`'s sections on declared start states and frozen records; `DEFECT_TYPES.md`'s rows; the
git reference files; the user's project preferences and profile. No device-shell call was made.*
