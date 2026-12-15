# The measurement-design phase's retrospective (§3.9): lessons with evidence, each routed to its home

> **Retrospective, RATIFIED "ratified", 2026-12-15, 18:52, as written** (the rulings log, the entry of that time; was:
> "NOT RATIFIED"). Cowork, 2026-12-15 (Stockholm), the session started 18:36 on
> `records/cowork/progress.md` ("Next", item 1), model `claude-opus-5-5`, at `refs/heads/master` = `8f4c24d687…`.
> Written by route C (the rulings log, 2026-12-15, 18:19; surface
> `ratification_surfaces/cowork_measurement_design_close_surface_2026_12_15.md`, whose §3 is the agenda and §4 the
> reads). Ruled by `ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md` §3.9: every phase closes with
> a recorded retrospective, each lesson carrying its evidence and routed to its home. **This document PROPOSES; only
> the user's ratification moves anything.**
>
> **Algorithm: none.** No proposal here changes the analysis method as the specifications define it. Every proposal is
> documentation, records, tooling or order of work, and each says so on its own line. The method currently decided is
> the one §3 of `records/cowork/handoff/cowork_rules_and_plan_in_force.md` (the standing file) states.
>
> **Labels**, on claims that carry a proposal: [checked] read at the object by this session; [relayed] taken from a
> record this session did not re-read at its own source; [reading] this session's inference, the user's to correct.
> A *fresh reader* is a new subagent or session given only the artifact and the question (the standing file §1 item 24).

## 0. The phase, in one paragraph

The measurement-design phase wrote down how the analysis is compared with human analyses. It opened with the ruling of
2026-12-09, 09:33 and wrote one specification file in six chapters,
`cowork_derived_specification_measurement_design_2026_12_09.md`, every chapter ratified and applied at the git objects
(the standing file §4 item 3) [checked at the standing file]. On the way, four changes to an analysis algorithm as its
specification defines it were ruled, each found while writing what a measurement grades [reading]: the instant L3
publishes as a phrase end (2026-12-11, 19:32 and 21:01), a fourth cadence vocabulary at L3, DCML's (2026-12-11, 21:05,
its act 2026-12-12, 17:45), Simple Picker's threshold in the voice-leading axis (2026-12-14, 13:29 and 13:46) and the
owed L3 act on OQ-M26 and OQ-M27 (2026-12-15, 17:06 to 17:09) [checked: the standing file §3; the log's headings]. The
postcondition of §3.5 is met (the close surface §0) [relayed]. Next is the audit (§3.6), its standing reads put to the
user first.

## 1. What this retrospective looked at, and what it could not see

**Route C's four extracts, read whole** (`records/cowork/measurement_design_retrospective/`): (i) the heading and the
user's words of every rulings-log entry from 2026-12-09, 09:33; (ii) the classed-errors lines of every committed version
of the progress file since then; (iii) the stops, causes and findings of the phase's 23 Claude Code reports; (iv) the
lines of those reports and of the phase's 14 surfaces that set something aside for a later act. `git rev-parse HEAD`
equals `sources_commit.txt`, so they were read as made, not re-run [checked]. The previous session checked each by hand
counts on a sample [relayed: the progress file, *State*]. This session checked by script, printing counts only, that the
quoted lines equal their sources: extract (i), 244 lines equal to the staged log, 0 unequal; (ii), 104 lines equal to
their lines at the progress file's git objects, 0 unequal; (iii), 527 lines of the twelve reports staged here equal, 0
unequal; (iv), 54 lines of the files staged here equal, 0 unequal [checked].

**What could not be seen.** The progress file is overwritten each sitting and enters git only when a Claude Code run
commits it, so a sitting whose version was overwritten first left no record of its classed errors. No committed
version is dated 2026-12-10, the day of 41 log entries [checked: `sources_progress_versions.txt`, 23 versions, none of
that date]. Extract (iv) is a pattern search, so it holds noise and may miss set-asides worded in ways its patterns do
not match [relayed: the progress file's account of its widening]. These limits are stated, not repaired: closing them
would add a step to every sitting for the benefit of one retrospective [reading].

## 2. What worked, kept as practice, nothing owed

- **Claude Code runs rarely stopped, and the one stop was right.** Of the 23 reports, one is headed as stopped: the
  landing run of `1d95f0dc8b` (2026-12-12), which found `tools/audit/evidence_pin_membership.json` already stale at its
  start commit and refused the movement under its admission rule [checked: the report, lines 1 and 44 to 49; the
  other 22 headings relayed from extract (iii)]. In the
  detail-specification phase's last two days, four runs stopped on defects in their instructions (its retrospective,
  §1) [checked at that file].
- **The start-state run is in place for application runs.** Application runs of the phase ran the guard runner at
  their start commit and compared the end run with it (for example: *"The end run equalled the start run"*; *"No check
  passed at the start and failed at the end"*) [checked: the chapter 5 second-portion report line 95; the second
  gathered run's report line 16; the other reports not re-read for it]. This is the mechanism of the 2026-12-08
  retrospective's P-3, absorbed for those runs (§3).
- **Fresh readers found what changed decisions, and the rule of 2026-12-14, 16:46 bounded the series.** Under it, the
  owed L3 act's surface had three readers and one limited reader: the first found three findings of the first kind,
  the second two, the third four; the limited reader none [checked: that surface §6, lines 331 to 346]. Before the rule,
  chapter 5's third portion had six readers, with findings at derived rules running 9, 5, 6 and 7 over the last four
  rounds (the log, 2026-12-13, 09:21) [checked], and the voice-leading portion nine and a last one (the standing file
  §4 item 3) [checked].
- **The degradation tells were caught before landing each time they were recorded.** Four sittings handed over under
  the degradation rule, each on a count or a claim written before it was derived or examined, each caught and corrected
  before landing (versions `9fcebe1730`, `2985e2ca4c`, `8838d640f0`, `f978eba6f8`) [checked: extract (ii), its lines
  equal to the git objects].
- **Cowork raised the cost of its own procedure, twice, without being asked.** On 2026-12-13, 09:21 it judged the
  checking of chapter 5's third portion over-ambitious under the user's instruction of 2026-09-26; on 2026-12-14 it
  pointed out that a separate question turn added only a round trip, which led to the rulings of 16:52 and 16:53
  [checked: the log at both entries]. That is the warning whose absence the user's lesson U-1 recorded.

## 3. The 2026-12-08 retrospective's held proposals (P-2 to P-6), judged against what the redesign put in place

**P-2 (a)**, a dispatch's checks taken from the guard's live list: **absorbed.** The standing file §2 item 8 carries the
rule [checked], and no stop of this phase came from a copied list of checks (§2) [checked].
**P-2 (b)**, a frozen record's blob kept in `historical_records`, the guard stopping when the record differs:
**proposed for discard under #10.** The two records it was written for were restored in commit `f5a66a862e`
(2026-12-08, *"P-1, the two frozen records restored"*) and neither path has changed since [checked: `git log` on both
paths]. Leaving the mechanism unbuilt risks neither (a) nor (b) of #10: the frozen records are records of the working
method, which nothing in the analysis or its specifications reads [reading].
**P-3**, every dispatch opening with a check of its whole start state: **absorbed for application runs (§2); not for
the standing landing run.** The one stop of the phase (§2) came after the landing commit, because the standing landing
run runs `gen_evidence_pin_membership.py --check` in act 2, and its report shows no such check before the landing
commit [checked: that report, lines 5 to 49]. See R-9.
**P-4**, new wording checked against the writing conventions by tool before it goes to the user: **revived, narrowed.**
See R-1.
**P-5**, a ruling that amends a standing rule written into the rule at its place: **absorbed** by the standing file's
present-state form (R2 of the redesign). Example: the rulings of 2026-12-14, 16:52 and 16:53 were written into §1 item
22, `docs/rules/conventions.md` and `CLAUDE.md` the same day [checked: the standing file §1 item 22; the log, 16:53].
**P-6**, each handover states the progress of its step in work per sitting: **proposed, in a lighter form.** See R-2.
**U-1 and U-2** (the user's lessons): they stand as the yardstick for the proposals below. None of R-1 to R-11 adds a
fresh reader or a sitting of its own; R-1, R-3, R-4, R-5, R-6 and R-9 remove recurring work or move a check to where
it costs less [reading].

## 4. Lessons that propose a change, each with its evidence and its home

**R-1. New text of a surface's wordings or an edit list is checked against the writing conventions by a script before
it goes to the user (P-4, narrowed to added text).**
*Evidence:* four Claude Code reports found convention breaches inside wordings the user had already ratified: British
spellings and a bare *measure* in the research lines (the research-lines report, lines 135 to 138, 159 to 160 and 165 to
169, 2026-12-11); *side A* and *side B* undefined and *block* and *figures* in a non-musical sense (the census-placement
report, lines 73 to 78, 2026-12-12); *log score* and *figure* for a number (the chapter 5 third-portion report, lines
116 to 121, 2026-12-13); a bare *note* for a remark (the owed L3 act's report, lines 88 to 92, 2026-12-15) [checked:
each line equal at its file]. Each cost a later act: the rulings of 2026-12-14, 21:27, 21:30 and 21:42, the five
sittings of the word *figure* (R-8), and Owed item 21 [checked: the log's headings; the standing file]. The ruling of
21:27 binds the convention on new text only, so a check of added text is the check that ruling implies [reading].
*The proposal:* the sitting that writes a wordings surface or an edit list runs, before the user sees it, a container
script over the text the list adds: British spellings, and bare uses of the words in the known-collisions list of
`docs/rules/conventions.md` (lines 50 to 59), each hit read by the writer and either qualified or kept as musical. The
script is checked once against a hand search (#19). This lifts, for added text only, the hold the standing file §1
item 24 puts on P-4; the whole-file checker stays held.
*The alternative:* the writer's own reading. Against it: that is what produced the four.
*Home:* the standing file §2, as a new item; the script beside `records/cowork/edit_lists/`. *Documentation and
tooling only; no algorithm.*

**R-2. The progress file carries one line on the pace of the step in hand, and a slower pace is said in the closing
message.**
*Evidence:* the word *figure* took five sittings for documentation-only edits (the 2026-12-14 sessions started 21:04
and 22:23, the 2026-12-15 sessions started 08:28, 10:09 and 17:52) [relayed: the close surface §1 item 6, which
checked them at the log]. The first record this session read that states that cost is the close surface itself;
whether an earlier sitting told the user is not established. The user asked on 2026-12-05 to hear *"after each session
how we are progressing"*, and his yardstick is work per sitting (2026-11-29) [checked: his saved preferences]. The
yardstick of the redesign (6 to 9 edits per sitting, the standing file §1 item 20) was measured once, on two
documentation sittings of 18 and 8 edits (§4 item 2), and has no unit for derivation work [checked].
*The proposal:* the progress file's *State* carries one line: the step in hand, its units done of its units in all
(edits, statements, questions, as fits the step) and the sittings it has taken; when that rate falls from one sitting
to the next, the closing message says so. The line is overwritten each sitting, so nothing needs pruning.
*The alternative:* the user's request of 2026-12-05 as it stands. Against it: it names no unit, and the cost of the
word *figure* reached the user at the phase's close, not while it was being spent.
*Home:* the progress file's opening rules. *Documentation and order of work only; no algorithm.*

**R-3. A surface with several questions that needs no check after it is presented ends with all of them, and the user
may answer them together.**
*Evidence:* the user answered several questions in one message, by his own choice, three times in this phase: five
questions on 2026-12-12, 17:45 (*"I agree with all of your recommendations"*), six on 2026-12-13, 13:15, and two
decisions on 2026-12-14, 13:29 [checked: the log at each]. The rule of one decision per turn was given on 2026-08-21 so
that Claude does not exceed its context [checked: his saved preferences]; once the surface is written, the questions are
already in the context, so the reason does not reach that case [reading]. The rulings of 2026-12-14, 16:52 and 16:53
kept *"One decision per turn"* [checked].
*The proposal:* when a surface carries several questions and needs no check after it is presented, it ends with all
its questions, each with its recommendation; the user answers any or all, or says *as recommended*; any question he
wants to take alone is then put alone. A surface that still needs a check keeps today's form.
*The alternative:* one decision per turn as now. Against it: on the evidence above it is a round trip per question
that the user has three times chosen to skip.
*Home:* the standing file §1 item 22, `docs/rules/conventions.md` (the decision-surface order) and `CLAUDE.md`'s line
on decision surfaces. It changes a ruling of the user's of 2026-08-21, so it is his to rule. *Documentation only; no
algorithm.*

**R-4. Before the audit opens, every owed item and every report finding is placed: in a run on the plan, discarded
under #10, or carried to the audit with its reason.**
*Evidence:* the standing file's Owed item 1 still names P-1 as owed, though commit `f5a66a862e` did it on 2026-12-08
[checked: `git log`; corrected in the standing file as staleness by this session, under the user's rule of 2026-09-22].
Items 6, 14, 15, 17 and 18 wait on a run of a kind the plan does not hold (*"the next Claude Code run that edits a
tool"*, *"the next correction of that file"*, *"a later Claude Code run"*), and items 7 and 8 have had no placement
since handoff entries 1548 and 1418, written before this log began [checked: the standing file §4, Owed]. The tool
failure behind item 17 recurs: `gen_retirement_caller_check.py --check` fails with a `KeyError`, and its error output is
not stable between two runs, in reports of 2026-12-11 and 2026-12-14 (the chapter 4 report, lines 161 to 165; the
2026-12-14 landing report, lines 74 to 78, *"one of the 13 failing runs"*) [checked]. Some report findings have no
placement this session could find, for example the research-lines report's finding 4 (published study values written
into the specifications by hand, against #17 (f), lines 161 to 164) [checked at the report; its placement not
established].
*The proposal:* the writer of the next gathered list of documentation fixes, already placed before the audit (the
standing file §4 item 3), also (a) takes extract (iii) as a checklist and places each finding not yet placed, and (b)
places each Owed item: into the same pre-audit Claude Code cycle (the tool fixes of items 14 and 17; item 15's
correction with R-9), discarded under #10 with its reason, or carried to the audit as a known gap. A conditional
placement (*"the next run that …"*) is not used.
*The alternative:* leave the list as it is. Against it: items wait whole phases, and one done item was carried as owed.
*Home:* the standing file §4 (the plan's item 3 and the Owed list). *Documentation and order of work only; no
algorithm.*

**R-5. A specification cites a passage of another specification by its statement identifier, not by line numbers.**
*Evidence:* four runs reported line citations made stale by edits elsewhere: L3 grew by six lines and other citations
were not searched (the chapter 5 second-portion report, lines 89 to 93); *"lines 787 to 796"* for rules now at 795 to
804 (the DCML vocabulary report, lines 92 to 95); a line range of `FRAMEWORK.md` that *"will drift with the next edit
above it"* (the second gathered run's report, lines 133 to 134); two citations re-aimed by the *figure* list (its run's
report, line 110) [checked]. The rules already put a stale anchor outside the doc-sync half (D-639) and forbid citing
code by line number (D-307) [checked: `docs/rules/conventions.md` lines 158 to 169]. So each re-aim is work the doc-sync
rule does not ask for, and each drift is a wrong pointer until it is done [reading].
*The proposal:* in specification text, a reference to another passage names its identifier (L3-S17, M-S52 (d),
DP-P); line numbers stay only inside a *[checked: …]* label, as the record of where a passage was read at a named blob,
and are not re-aimed. A gathered list carries no re-aim of such a label.
*The alternative:* keep re-aiming. Against it: the cost recurs with every edit above a cited line.
*Home:* `docs/rules/conventions.md`, beside D-307. *Documentation only; no algorithm.*

**R-6. The Cowork read rule reaches the device's working tree, not the container's own copies.**
*Evidence:* eight of the 23 committed progress versions class a slip of the read rule on container copies or on git
output, none recording a wrong result: `b8d63f78ac`, `f978eba6f8`, `257e3212d8`, `8838d640f0`, `25ae32fc8a`,
`8052ee558f`, `814ec4c41b`, `48949408fd` [checked: extract (ii), equal at the git objects]; this session made one more
(§6). (`25ae32fc8a`, `2985e2ca4c` and `c5a7b12c25` also class slips on working-tree files on the computer, which stay
slips under this proposal.) The rule's stated reason is a stale mount, which made the shell return wrong content while
the file tools read the disk correctly (`docs/rules/conventions.md` lines 384 to 387); its clause on the Cowork sandbox
rests on sandbox reads going through that mount (lines 410 to 413) [checked]. In today's setup the mount is the device
shell's `$HOME/mnt/`; a staged copy is a point-in-time copy in the container, read by the Read tool and by `cat` from
the same container file [reading].
*The proposal:* shell text utilities may read container files (staged copies, the session's own scratch files) and
git object output; on the device, working-tree files are still read only as staged copies, as now. Slips of the
narrowed rule are still classed.
*The alternative:* keep the rule as the progress file states it (*"container copies included"*). Against it: it
produces a classed slip in about a third of the phase's committed versions and protects no read. This is raised under
the user's instruction of 2026-09-26 to be told when a correction mechanism has become over-ambitious.
*Home:* `docs/rules/conventions.md` lines 394 to 416 (a narrowing of a clause the user ruled on 2026-08-09) and the
progress file's opening rules. *Documentation only; no algorithm.*

**R-7. `CLAUDE.md` names the phase surface and the standing file as the order of work.**
*Evidence:* `CLAUDE.md` says *"The order of work is `cowork_engage_arc_plan.md`"* [checked: its corollaries
paragraph]. That plan, ratified 2026-07-07, calls itself *"The standing reference for the order of work from here to
the precision phase"* (its lines 3 to 4) [checked]. The phases were ruled on 2026-08-15, and the phase surface never
names the plan [checked: a script search, no hit]. The previous session looked for this phase's closing act in the
rulings log and the standing file, not in the phase surface, where it is (the close surface §0) [checked]. D-639 puts
*"a missing supersession note on a superseded plan"* inside the doc-sync half (`docs/rules/conventions.md` line 164)
[checked].
*The proposal:* `CLAUDE.md`'s sentence names `ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md` §3
(the phases, their order and each phase's closing act, §3.9) and the standing file §4 (where the work stands) as the
order of work. The engage-arc plan's banner gets a supersession line for the order of work only; its placement rules
(lines 10 to 17) are not touched. Whether the plan is superseded on order is not stated in any record this session
read, so it is the user's to rule.
*The alternative:* leave both. Against it: a session that follows `CLAUDE.md` reads a plan made before the phases.
*Home:* `CLAUDE.md`; the plan's banner. *Documentation only; no algorithm.*

**R-8. The OI-229 cleanup continues only after each remaining word is counted in the specifications.**
*Evidence:* the word *figure* took three rulings (2026-12-14, 21:32 and 22:39; 2026-12-15, 08:58), an inventory of 708
occurrences sorted by sense and checked by a fresh reader, a regenerated edit list checked by a second reader, one
Claude Code run and five sittings [checked: the log at each entry; relayed for the sittings]. It left five
decisions-register quotes off their homes (Owed item 20) and rewrote a history line of `ARCHITECTURE.md` into the new
word (the *figure* run's report, line 108) [checked]. Nineteen other words stand in the known-collisions list
(`docs/rules/conventions.md` lines 50 to 59) [checked]; whether any of them was cleaned before is not checked here.
The cost of *figure* is one case, not a rate for the others [reading]. Ruling 30 fixes the order (an inventory,
then per-word batches chosen by the user, governing surfaces first) [checked: lines 94 to 103].
*Alternatives, rated:* **A, continue as ruled, word by word.** Towards the objective: a collided word in a
specification can mislead the audit and the build, so each cleaned file serves (b) of #10. Towards the principles:
Ruling 30 as it stands. Meta level: the heaviest, unbounded until counted. **B, count first.** A script over the git
objects of the six specification files counts the bare uses of each remaining word, unsorted by sense (sorting is the
costly step); the user then chooses which words and which files, with the counts in hand. Towards the objective: the
same as A where it matters, decided on facts (#5). Towards the principles: inside Ruling 30, whose first step is an
inventory. Meta level: one script run before any further word. **C, discard the cleanup of existing text under #10**,
the convention binding new text (as ruled for spellings on 2026-12-14, 21:27). Towards the objective: leaves known
collisions in the specifications the audit reads. **D, pause until after the audit.** Leaves the audit's standard as it
is.
*Recommendation:* B, before the next gathered list, so that any word the user chooses can go into that list's run.
Choosing the word stays the user's.
*Home:* `OPEN_ITEMS.md` OI-229 and the standing file §4. *Documentation only; no algorithm.*

**R-9. The standing landing run checks, at its start commit, every generated file its act 2 will check.**
*Evidence:* the phase's one stop (§2): the stale file was found in act 2, after the landing commit, and the run
then needed a second, finishing run (`cc_report_landing_run_finish_1d95f0dc8b.md`) [checked: the stopped report;
the finishing report's heading relayed from extract (iii)].
Owed item 15 already holds a correction of the same instruction for its next revision, which needs its check by
another sitting [checked].
*The proposal:* at that correction, act 0 also runs, at the start commit, each `--check` act 2 runs, and stops before
the landing commit on any failure, listing them all.
*Home:* `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`, with Owed item 15. *Documentation and order
of work only; no algorithm.*

**R-10. A date window given to `git log` always carries a time.**
*Evidence:* the close surface's counts in §2 were wrong because `git log --since=2026-12-09` without a time reads as
that date at the current time of day, which left out the morning of 2026-12-09 [checked: the progress file, *State*;
the close surface §2 still carries 20, 12 and 20 where the extract sources hold 23, 14 and 23]. The counts did not
decide the route (C covers more under either count) [reading].
*The proposal:* one sentence in `docs/rules/bash_rules.md`: a `--since` or `--until` names a time as well as a date.
*Home:* `docs/rules/bash_rules.md`. *Documentation only; no algorithm.*

**R-11. Where each open question of the measurement-design file goes.**
*Evidence:* §C1.3 to §C6.15 of the measurement-design file, read at each entry [checked: lines 529 to 538, 1044 to
1048, 2015 to 2024, 2529 to 2539, 3047 to 3052, 3642 to 3667, 4665 to 4711, 5646 to 5669 and 6603 to 6634].
*Answered or settled, nothing owed:* OQ-M1 (M-S15), OQ-M5 (M-S39), OQ-M13, OQ-M20, OQ-M23 (*not now*), OQ-M26, OQ-M27,
OQ-M32.
*To the audit, as ruled:* the remainder of OQ-M3, with audit question A3 (the log, 2026-12-09, 15:33, *"A"*: OQ-M3
*"stays open and goes to the audit phase together with A3"*) [checked: the log, lines 213 to 228].
*To the build of the value or corpus they concern* (most entries say they are needed when a value is built or a corpus
acquired; the others are read so here [reading]): OQ-M2, OQ-M4, OQ-M6 to OQ-M12, OQ-M14 to OQ-M16, OQ-M22, OQ-M24,
OQ-M25, OQ-M28 to OQ-M31 and OQ-M33. Of these, OQ-M6 names a route that is the user's act (asking the PeARL
laboratory), and OQ-M12, OQ-M30, OQ-M31 and OQ-M33 are acquisitions the user places.
*To Academia's queue:* OQ-M34, which its entry names for that route.
*L2 and L3 questions for the user:* OQ-M17, OQ-M18, OQ-M19 and OQ-M21, and the classes L3-S30 publishes at a boundary
beside an augmented sixth (the standing file, Owed item 16). Two destinations are open. **(a) To the audit's opening
surface, as known gaps of its standard, settled at the fix plan's block for their layer.** Towards the objective: the
audit classes a disagreement at one of them against a question already on record, instead of finding it again.
Towards the principles: the audit's own class *"something is missing entirely"* (§3.6) receives them; no algorithm is
decided before a measurement exists to inform it (the user's rule of 2026-10-07). Meta level: no act now. **(b) Settled
before the audit opens**, each by an act like the owed L3 act (a surface, its readers, a ruling, an edit list and a
Claude Code run). Towards the objective: the audit's standard is complete at these points. Meta level: the heaviest,
about one session and one run each, as the owed L3 act took [reading].
*Recommendation:* (a).
*Home:* the audit's opening surface; the measurement-design file's open-questions sections are not edited. *Order of
work only; no algorithm.*

## 5. The remaining agenda items, recorded

1. **The pending rows of `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §3** (four rows, pending since 2026-08-28, through three
   phases) [checked: that section]. Proposed routing, for the audit's opening surface: DT-17, DT-20, DT-21, DT-22 and
   DT-26, whose detection column names a review of specification against code, a dispatch review, the opening of a
   layer audit or a sweep over the whole module tree (`DEFECT_TYPES.md` lines 29, 32, 33, 34 and 39), and C31's half
   (a), on a residual bucket named for an assumed cause, which bears on how the audit classes disagreements
   (`cowork_empirical_findings_candidates.md` lines 1056 to 1061), each put there as a proposed constraint or stop rule
   of the audit [checked]. C40's method half (*"the failure mode must be predicted too"*, its lines 1248 to 1251) is
   close to #17 (b)'s written prediction, which does not name how the mechanism fails [checked]: proposed for the
   same surface. C45's reading three (*diagnose whether an error is a search failure or a model failure before widening
   the search*) bears on tuning, which #8 places after the fix plan: proposed to stay pending until then [reading]. The
   other DT rows bind through the self-check, which reads `DEFECT_TYPES.md` after every coding exercise (`CLAUDE.md`,
   its last section) [checked]: proposed as absorbed. Each of these is the user's to rule.
2. **The order of work as the record writes it:** R-7.
3. **The OI-229 cleanup:** R-8.
4. **The series of fresh readers:** the rule of 2026-12-14, 16:46 did its work on the one act run under it (§2).
   Nothing proposed.
5. **Pace against the redesign's yardstick:** not established; the record has no unit count per sitting for derivation
   work (R-2). Recorded as context only, with no rate drawn: the phase ran from 2026-12-09, 09:33 to 2026-12-15, 18:19,
   with 23 committed progress versions and 23 Claude Code reports [checked: the source lists].
6. **The offloading guide of 2026-12-08:** Academia was used. Its claims are cited in the file (MD2-Q1 claims at
   M-S13; MD5 and MD6 claims in OQ-M9, OQ-M25, OQ-M30, OQ-M33 and OQ-M34), the check of its routing rows by a fresh
   reader was ruled (the log, 2026-12-10, 18:36), and the routing of its delivery of 2026-12-13 was placed before
   chapter 5's third-portion surface (the log, 2026-12-13, 09:21) [checked].
   Codex is named in no log entry of the phase [checked: a script search of the log from 2026-12-09, 09:33]. Proposed:
   the audit's opening surface says which of the audit's mechanical passes, if any, go to Codex with Sol 6.2, since the
   user wants such work handed there when Claude credits run low (his profile, 2026-12-03) [checked].
7. **Where each open question goes:** R-11.
8. **What the phases are.** Four algorithm changes were found while writing what a measurement grades (§0). That is
   the sequencing of §3.5 working as a check of the analysis specifications, not a breach of its constraint: the
   changes came from what a measurement must grade and from the sources it cites, not from measured values, so nothing
   measured reached the analysis outside the fact-gate [reading]. Nothing proposed. The audit is likely to find more
   such gaps; R-11 (a) gives them a place.

## 6. Errors of this session, classed

(1) A slip of the read rule as the progress file states it: `wc` on the staged rulings log and `cat` on the staged
`sources_commit.txt`, in the container; nothing rests on them (R-6). (2) One staging call carried a path that does not
exist and failed whole; nothing was staged by it, and the call was repeated with the real paths. (3) `git log` was used
on the device for the history of two paths, as the close surface used it; it is a history query, not a read of what is
current. No degradation tell of the seven.

## 7. What ratifying this retrospective would do

Move R-1 to R-11 and the routings of §5 to their named homes by later acts: R-1, R-3, R-5, R-6, R-7 and R-10 as edits
in the next gathered list of documentation fixes; R-2 from the next progress file on; R-4 and R-8's count by the writer
of that list, before it is written; R-9 with Owed item 15; R-11 and §5 items 1 and 6 by the audit's opening surface.
P-2 (b) is discarded, and P-2 (a), P-3 (for application runs) and P-5 are recorded as absorbed. Where a proposal
names alternatives (R-8, R-11) or says it is the user's to rule (R-3, R-6, R-7, §5 item 1), ratifying the file adopts
its recommendation unless the user rules otherwise on that item. It closes the
measurement-design phase; the audit's standing reads then go to the user as a decision surface first (the standing
file §1 item 9). **Until then, nothing moves.**

*Provenance: Cowork, 2026-12-15, the session started 18:36. Read through the file tools on staged copies: the progress
file; the close surface; the rulings log at the cited entries and lines 3508 to 3565; the standing file whole; the
phase surface lines 318 to 417; the 2026-12-08 retrospective; `PHASE_CONSTRAINTS_AND_STOP_RULES.md`; the four extracts
and the three source lists; `docs/rules/conventions.md` lines 40 to 109, 155 to 174 and 372 to 419; `DEFECT_TYPES.md`
lines 28 to 47; the candidates file at C31 and C40; the engage-arc plan lines 1 to 30; the owed L3 act's surface lines
324 to 347; the landing report of `1d95f0dc8b`; the measurement-design file at the open-questions lines of R-11; the
user's saved preferences. Device shell: `stat`, `git rev-parse HEAD`, `git log` on two paths, and the comparison script
of §1 over `git show` output.*
