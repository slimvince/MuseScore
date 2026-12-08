# Decision surface — how the detail-specification phase's retrospective is carried out, 2026-12-08

> **STATUS: WRITTEN 2026-12-08 by the Cowork sitting booted on handoff entry 1589, model `claude-opus-5-5`. RULED "B", 09:20
> (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_08_retrospective_route_sitting.md`).** (was: "NOT RULED.")
> It asks nothing; the question comes in a later turn. **[checked]** read at the object by this sitting; **[reading]**
> this sitting's inference, yours to correct. **Documentation and order of work only: no specification text and no
> algorithm is changed by anything on this surface.**

## 1. What is being decided

The detail-specification phase is at its end. Its five specification files (`FRAMEWORK.md`, the L0/L1, L2 and L3
specifications, and the voice-leading axis file) now stand at the blobs your joint ratification approved, verified at
the git objects today [checked: commits `35549dc3f0…` and `f1787735cb…`, each changing exactly those five files].
What closes the phase is its **retrospective**. This surface asks **how** that retrospective is done: what it draws
on, who does the mechanical part, what is read, which model, and how ambitious it is.

**Why a surface is owed at all.** The standing file §2 item 9 (ruling 5 of 2026-11-27) says that when a different
kind of work begins, its standing reads go to you as a decision surface first. The leaner-method ruling of 2026-12-07
did not amend that item [checked: the surface's §2 lists the items it amends; item 9 is not among them]. A
retrospective is a different kind of work from the review sittings: it reads how we worked, not the specifications.

## 2. What is already settled, so not asked

1. **That there is a retrospective, and that it covers the whole phase.** Ruling 1 of
   `records/cowork/rulings/cowork_rulings_2026_11_30_next_work_sitting.md` (your word "A"): the axis, then the
   coherence review, *"then the phase's retrospective"* [checked].
2. **What a retrospective is.** `ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md` §3.9, ruled
   2026-08-15 [checked], from your words *"a phase should also at end include a retrospective > lessons (of any kind)
   learned - that might influence way-of-working, phases, target architecture etc..."*. It asks what the phase taught
   that should change how we work, what the phases are, or what the target architecture is. Each lesson carries its
   evidence. Each lesson is routed to its home. **It proposes; only your ratification moves anything.** It lands on
   disk and is named in the handover.
3. **Its form, by precedent.** The framework phase's retrospective was one file,
   `cowork_framework_phase_retrospective_2026_08_29.md`, holding six numbered proposals, each with its evidence and its
   named home. It was delivered whole and ratified in one ruling with the word "ratified" (Ruling 5 of
   `records/cowork/rulings/cowork_rulings_2026_08_29_ratification_sitting.md`) [checked]. The proposals were carried
   to their homes by later acts.
4. **The working method has already been revised once in this phase.** Your words of 2026-12-07, 22:09 and 22:11,
   moved that revision forward, and you ruled the leaner method "B" at 22:15 (the standing file §2 item 32). The
   retrospective does not reopen that ruling [reading].

## 3. What the record already carries to the retrospective

These are known without any search. Each would enter as a candidate lesson with its evidence.

1. **Frozen records regenerated after their tools were retired** (entry 1589 §2 item 4) [relayed from entry 1589,
   checked there at the standing file]. Four point-in-time tools were retired on 2026-12-06. Yet two dispatches of
   2026-12-07 regenerated two of their frozen artifacts (`l3_outgoing_population.json` and `per_session_reading.json`),
   because each dispatch copied its list of checks from the one before and no sitting compared that list with the
   retired tools' list in `tools/audit/guard_state.json`. Whether those two files go back to their frozen contents is
   an open question for the retrospective.
2. **Four Claude Code runs stopped on mistakes in the instruction before the edit lists went in** [checked at the
   standing file's dated lines under its Next line]: a surface amended and never committed (report commit
   `96ad49fb51…`); two files already out of date at the start commit that the instruction did not name
   (`fce85facee…`); a check run before the file it needed was committed (`f163efee3e…`); and retired tools run as live
   checks (`297b1c6add…`). Each stop was correct; each mistake was on the writing side. Between the third and fourth
   stops one run went through (the applier's extension, ending at `ca85dd90c0…`); today's run, the sixth of the
   series, applied both edit lists. Your words on the last stop, in entry 1589's log: *"fourth fifth time?"*
3. **The automatic check of new wording did not cover the writing conventions** [checked at today's report,
   `records/cc/reports/cc_report_coherence_review_application_run_resumed_2026_12_08.md` §7, not yet at the
   specification text]. The applied text, ratified word by word, contains British spellings (*labelled*, *analysed*,
   *neighbouring*) and four words that are also music terms, used bare in their everyday sense (*scale*, *tie*,
   *part*, *note*). The tools checked that the words equalled the ratified wording, but not that the wording kept the
   conventions. The fixes themselves are documentation only and go into the next edit list, under your rule of
   2026-09-22 and the leaner method's point (2). The lesson is about the check.
4. **The pace of the work**, the evidence for your words of 22:09 (*"we are going progressively slower doing more and
   more work not progressing"*): 63 edits took eleven sittings, and 61 took seven
   (`ratification_surfaces/cowork_leaner_working_method_surface_2026_12_07.md` §1) [relayed from that surface].
5. **Handing work to other tools.** Your direction of 2026-12-07, 16:19, said the revision of the working method
   *"includes checking which work can be offloaded to Antigravity, Codex or Academia"* [checked at the standing file
   §6]. Your words of 22:11 overruled that direction's timing. **UNSETTLED:** whether the offloading check survives as
   part of the retrospective. The leaner-method surface did not take it up [checked]. [Reading: it survives, because
   22:11 moved the revision earlier and said nothing against the check; you may say otherwise.]

## 4. The choice that remains: where the retrospective's lessons come from

**A — the carried items plus one mechanical sweep of the phase's record.** One Claude Code batch extracts into a
single file, from every handoff entry, log and ruling record of the phase, three things: your recorded words that
correct or redirect the work; every Claude Code stop and the cause the record gives for it; and every line set aside
"for the retrospective". A Cowork sitting then groups the extract into lessons. *Size:* the handoff folder holds 1,510
entries (about 19.2 MB) and 293 logs (about 0.6 MB) [checked by listing; the listing's dates cannot separate this
phase's entries from earlier ones, so the share that is this phase's is not established]. That is too large to read
in Cowork, so under the leaner method's point (5) the extraction would be a Claude Code batch.
- *Towards the ultimate objective (maximum-precision inference):* the most thorough route to lessons that may change
  the target architecture, but it delays the measurement-design phase by one dispatch cycle, and the last dispatch
  cycle took five runs.
- *Towards the guiding principles:* best on #5 (investigate when facts may be scarce) and #12 (nothing lost);
  the extraction tool would be new, so its output is not established (#19) until it is checked.
- *Meta level:* acts on the governance apparatus, at the heaviest of the three.

**B — the carried items plus the rules this phase already wrote down.** The retrospective sitting reads §3's five
items at their sources and the standing file §2 whole (32 items: the way-of-working rules and rulings the phase
accumulated, each at its home), and your memory preferences of the period. No sweep. Lessons about the target
architecture come from the specifications' own open questions, which the next phase reads anyway.
- *Towards the ultimate objective:* the fastest route to the measurement-design phase. Its risk: a lesson that was
  never written down as a rule, a stop or a carried item is missed.
- *Towards the guiding principles:* keeps #12 (nothing is deleted; anything missed can still be found later in the
  record) and #19 (no new tool); weaker on #5.
- *Meta level:* acts on the governance apparatus, at the lightest of the three.

**C — every entry of the phase read by Cowork sittings.** The most complete, but at a pace of many sittings, which
runs against the leaner method you ruled on 2026-12-07.
- *Towards the ultimate objective:* the slowest; it delays measurement design the longest.
- *Towards the guiding principles:* strongest on #5 and #12.
- *Meta level:* acts on the governance apparatus, at very high cost.

**Recommendation: B.** Many way-of-working lessons of this phase were turned into rules as they arose, and those sit
in one place (the standing file §2) [reading: how many lessons were never written down is not established]. The newest and most costly lessons (§3 items 1 to 3) are already in
hand with their evidence. The target-architecture lessons are carried by the specifications themselves. B gets the
phase closed and the measurement-design phase open soonest, which is what serves the ultimate objective now, and it
adds no new tool to establish. If the retrospective sitting finds the carried material thin on some question, it says
so and proposes a targeted search for that question alone, rather than a full sweep.

## 5. Reads, model and ambition — proposed for you to ratify or overrule

These follow from the work, so they are not offered as a choice [reading].

**Standing reads for the retrospective sitting.**
1. The session-start comparison of `STATUS.md`, `DECISIONS.md` and the gating file (§2 item 6).
2. The newest handoff entry's §1 and §3; this surface and its ruling.
3. The standing file §2 whole, and its §6 Next line with the dated lines under it.
4. §3's five items at their sources, at the cited lines only.
5. The phase definition surface §3.9, and the framework retrospective file as the model of form.
6. `CLAUDE.md`'s decision-surface block and conventions.
7. `DEFECT_TYPES.md`, its list of rows only, when a proposal is routed there.
- Not read: the specification files, except at a line a proposal cites; earlier handoff entries, except at a cited
  range.

**Model.** `claude-opus-5-5`. Fable is not proposed: on 2026-11-12 you judged its cost far too high. Nothing so far
suggests Opus is not enough for this work.

**Ambition.** One file, `cowork_detail_phase_retrospective_2026_12_<day>.md`, with numbered proposals, each with its
evidence, its named home, and a line saying whether it changes only documentation or also the algorithm. It is
delivered whole and ratified jointly, as the framework phase's was. The offloading check (§3 item 5) is one section of
it, unless you rule it out. Out of scope: re-deriving any specification, measuring anything, and fixing the text
findings of §3 item 3 (they go to the next edit list).

## 6. The question, put in a later turn

*"Which route for the retrospective's sources: A, B or C?"* The reads, model and ambition of §5 are ratified with that
answer unless you overrule them.

## 7. What this surface does not do

It decides nothing, writes no dispatch, edits no specification, and changes no algorithm. It allocates no
decisions-register identity (rule (c) is suspended).
