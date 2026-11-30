# Decision surface — a lighter route for applier runs (2026-11-30)

> **STATUS: WRITTEN AND CHECKED, NOT RULED.** Cowork, 2026-11-30 (Stockholm), the sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_fifty_one.md`, doing its §3 B on the user's
> word of 16:07 (quoted in that entry's log). The check, made as a turn of its own after writing, is recorded in §8.
> **[checked]** means read at the object by this sitting; **[reading]** means this sitting's inference, open to the
> user's overruling; **[prediction]** means an expected value, not measured.

## 0. What this decides, and what it does not

It decides how a ruled wording travels from an edit list into the specifications: what a Claude Code applier run does,
what an edit list's header must carry, and when the writing side's own files (handoff entries, their logs, ruling
records, the standing file) are put into git.

**It changes no algorithm, and decides nothing about one.** Every alternative below is documentation and working
procedure only. For the record, the currently decided L3 method, as the standing file §4 states it [checked]: L3 is
`FRAMEWORK.md` §5's L3 block, with cadence cues at L1 and cadence type at L3, as amended by the 55 L3 family ruling
records of 2026-11-02 to 2026-11-08; the cadence mass comes only from the doubt already carried, never from a product of per-span marginals; mass L2 does not
publish is carried as unaccounted; no cadence type carries a fixed lowering of its confidence; the top note does not
nudge the mass. Since that paragraph was written, the L3 ratification act's rulings have also been ruled, several of
them changing the algorithm as the specification defines it; the second edit list writes them in, each named in its
header H1 [checked at H1]. Nothing here touches them.

What is kept under every alternative, because the user's proposal keeps it and no reason was found to drop it: the
reviewable edit list; a checker that is not its writer; Cowork never committing; Claude Code doing every git act,
pushing included, and running the guards; the applier as established; each run's commits verified at the objects before
the next edit list is written.

## 1. The proposal, in the user's terms

From the user's words of 16:07 [checked at entry 1351's log]: keep the reviewable edit list, a checker other than its
writer, and Claude Code committing, pushing and running the guards; drop most of the per-run ceremony, so that a run
lands only its edit list and applies it, the header carries little beyond the expected results, and the writing side's
files are landed in occasional batches, not in every run.

## 2. The ground, counted at the entries

Entries 1329 to 1351 are twenty-three sittings. Each was classified by its heading and, where the heading did not settle
it, by its §2 [checked at the twenty-three staged entries]:

| What the sitting did | Entries | Sittings |
|---|---|---|
| Ruled how the act's amendments are cut into lists | 1329 | 1 |
| Wrote edits (the first list with the standing instruction; the second list, over three sittings) | 1330, 1348, 1349, 1350 | 4 |
| Checked an edit list and the instruction | 1331, 1351 | 2 |
| The `CLAUDE.md` split's staleness: the stopped first run verified, a probe, a repair, its two stops, their corrections and checks, the final verification | 1332 to 1344 | 13 |
| Corrected the header and the instruction for the rerun, and checked that | 1345, 1346 | 2 |
| Verified the run that succeeded | 1347 | 1 |

So four of the twenty-three wrote edits. Two facts weigh against reading the whole remainder as the cost of ceremony:

1. **The thirteen staleness sittings had a cause outside this route.** The first run stopped because the `CLAUDE.md`
   split commit `500e20b1…` had left guards and artifacts stale, not because of anything the landing changed (entry
   1332 §2 item 4) [checked there]. Those guards were red whatever route was used, and a repair was owed under any of
   the alternatives below.
2. **But six of those thirteen went to two stops where the repair instruction's own expectation was wrong or
   incomplete, not the files it repaired** [checked at entries 1338 and 1341 §2]: once on a first check expecting that
   no tool imports a module, whose stated reason did not hold for any of the three importers (entry 1338 §2 items 3 and
   4); once on a downstream artifact the instruction had not listed (entry 1341 §2 items 4 and 5), which did need
   regenerating. Each stop cost a verification, a correction and a check (1338 to 1340; 1341 to 1343). And the two rerun
   sittings (1345, 1346) went to run-specific items of the header and rules of the instruction that had gone out of date: the
   expected start commit had moved; the first run's landing had already put the edit list and the instruction into git,
   so the list of files to land and the rule for finding the edit list no longer fitted; and the rerun's report would
   have been written over the first (entry 1345 §2 item 1) [checked].

**The fact §3 B item 2 of entry 1351 asks to be weighed:** under a lighter route that still runs the guards, the split's
staleness would still have been met, but at the end of the run (act 8, which reports a red guard and does not commit the
guard state) instead of at act 3 before the application. The application itself would have gone in; the repair would
then have run beside the edit-list work instead of in front of it [reading].

## 3. The reasons the route exists, each read at its home, and what the alternatives do to each

1. **Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_28_application_approach_sitting.md`** (the user's word
   "1") [checked]: each ruling's edit list applied by one established applier, *"each by a short Claude Code run with a
   fixed opening line: first checks, land the ruling record, run the applier and the guards, commit and push. There is
   no ledger, no big dispatch, no release period and no per-stretch instruction. Each run's commit is verified at the
   objects before the next family's edit list is written against the amended text."* The ruling asks for a short run.
   Its one landing step is **the ruling record**; it does not ask for handoff entries, logs or the standing file to be
   landed in each run.
2. **The header's present size is not ruled.** The reading-list surface §2.2
   (`ratification_surfaces/cowork_reading_list_surface_applier_work_2026_11_28.md`) derived the one standing
   instruction and a *"short header"* of four items — the ruling record to land, the expected start commit, the three
   session-start values, the expected list of changed files — and labelled that a reading the user may overrule
   [checked at its lines 171 to 182]. The present header has eight items, two of them sixty lines long (H5, H5a).
3. **Cowork makes no commits; Claude Code does every git act and runs the guards** (the standing file §2 item 2, the
   user's rule of 2026-09-27, D-252) [checked]. Kept under every alternative.
4. **The commit tool once wrote stale copies** (the standing file §2 item 15) [checked]. That is guarded where the
   writing happens: every landing on the device is proved by staging back and comparing, and Claude Code pins the
   instruction and the edit list with `git hash-object -w` and proves them unmoved before it commits them. Both stay under every alternative; neither
   depends on landing writing-side files in each run [reading].
5. **Ruling records are interim carriers, landed in git by the next Claude Code dispatch's first act** (the standing
   file §2 item 13, the P-4 clause as the ruling-record banners state it) [checked at the standing file; the banners
   relayed]. Alternative B delays that to a batch and so amends it; C keeps it.
6. **§1 check 5 of the standing instruction stops on any untracked file in the record folders that the header does not
   name** [checked]. It exists because those files accumulate between runs. Under B and C it goes, because batching makes
   such files normal; what it guarded (nothing unintended gets landed) moves to the batch landing.
7. **The four protocol orders carried by the instruction** (the standing file §5) [checked]: the pin, the report's
   five-item self-check, every number in a report read at its object, and a waiting instruction run only after its check. All four are
   cheap for Claude Code and cost no Cowork sitting; every alternative keeps them [reading].
8. **Verification before the next list.** The reading-list surface §2.4 already makes the verification *"the first act
   of the next ruling sitting"* [checked], not a sitting of its own; in practice it has been a sitting of its own (1332,
   1335, 1338, 1341, 1344, 1347). B and C return it to §2.4's form.

## 4. The alternatives

Every alternative acts on the project's governance apparatus, not on the analysis or on a measurement tool. None moves
the quality of an applied edit: under all of them the applier refuses an edit whose current text is not found exactly
once, checks that only the listed sites changed (Ruling 1 (b)), and each changed file must hash to the expected blob a
checked replay gave. So **towards the ultimate objective** (maximum-precision inference, #4) they differ only in how soon
ruled wordings reach the specifications that the inference work is later built and audited against, and in how much
capacity is left for that work.

**Common to every alternative, on the user's word after delivery** ("include fixing this in your proposals"): **act 5's
line-by-line reading of the diff at H5's or H5a's lines is dropped.** Once each changed file hashes to its expected blob,
that reading adds nothing, because the expected blob came from a replay that a second sitting checked [reading]. Kept:
the hash check, the applier's own checks, act 5 (c)'s enumeration of changed paths, and the diff itself, which Claude
Code still writes into its report for the verifying sitting to read; it is no longer compared with header lines and is
no longer a STOP. H5a stays in the second list as orientation for the verifying sitting, no longer an expected value.
For runs under the present instruction this is a correction of its act 5, made and checked as §5 says.

**(A) Keep the route as it is.** A run lands every writing-side file named in H6, regenerates what that landing turns red
(act 3), applies, reports, runs the guards; the header keeps H1 to H8, H5 in full, with the diff reading dropped as
above.
- Towards the objective: slowest per run. Any stop moves the tip, and any handoff entry written meanwhile changes H6,
  so a rerun needs a header correction and its check (entries 1345, 1346).
- Towards the principles: #14 and #16 fully met (every commit carries its ruling records and the writing side's account
  at the same commit); #15 met (blob equality and the applier's checks);
  #19 met (the instruction is checked and has run once). #6: one instruction, kept.
- Meta level: the highest. The two rerun sittings, the separate verification sittings and the header corrections after
  each stop are this apparatus's cost (§2).
- Kept: everything. Lost: capacity.

**(B) The proposal as stated.** A run commits only its edit list and the files it changes, runs the guards, commits and
pushes. The header carries H1 (the rulings carried out, for the commit's provenance), H3 (three lines, which spare Claude
Code reading `STATUS.md` and `DECISIONS.md` whole), H4 (each file with its start and expected blob), a short H5 (exit
code, outcome, every edit found once), H7 (the subject) and H8. Dropped: H2 (for the files the run changes, H4's start blobs prove the base exactly [reading]),
H5's per-edit lines, H5a and the diff reading (as above), H6 with `<N>` and act 1's subject, acts 1 to 3, and §1 check 5's
untracked-file STOP. All writing-side files, ruling records included, are landed by a separate short landing run when
the user calls it.
- Towards the objective: fastest. A stop needs no header correction unless a target file moved.
- Towards the principles: **#14 weakened** — an application commit can name a ruling record that is not yet in git at
  that commit, so the provenance it cites is not in the repository until the batch lands. #6 kept (one applier
  instruction, one landing instruction, each for one concern). #15 and #19 met (blob equality is verification at the
  object; the new instruction must be checked before it runs). #12: nothing is lost, but writing-side files sit only on
  the device until a batch, without the off-machine copy a push gives.
- Meta level: the lowest.
- **Amends earlier rulings:** Ruling 1 (c) of 2026-11-28 (its "land the ruling record" step in each run) and the P-4
  interim-carrier clause (the standing file §2 item 13).

**(C) The proposal, with ruling records still landed by the next run.** As B, except that a run's first commit also
lands every ruling record and ratification surface not yet in git (found by Claude Code's enumeration and listed in its
report, not named in advance by Cowork, so no `<N>` and no header correction), and a modified standing instruction if
there is one. Handoff entries, their logs and the standing file wait for the landing run.
- Towards the objective: as fast as B in practice; the extra commit costs Claude Code minutes, not a sitting.
- Towards the principles: #14 kept (the rulings an application cites, and the surfaces they were ruled on, are in git
  when it is applied); otherwise as B.
- Meta level: the lowest but one.
- **Amends no earlier ruling** [reading]: Ruling 1 (c)'s steps and the P-4 clause stand as written; what changes is the
  instruction, the header (whose present form is a reading, §3 item 2) and the standing file's account of the route.
- **One point not established** (§7 item 1): whether landing ruling records and surfaces turns any guard red. If it
  does, a run that carries new ones keeps a regeneration step like today's act 3.

**(D) Keep the landing in each run, cut the header to its expected results** (the intermediate entry 1351 §3 B names).
- Towards the objective: little gain. The landing is what makes H6, `<N>`, the untracked-file STOP, act 2 and act 3
  necessary, so most of the per-run cost stays. With the diff reading now dropped under every alternative, D differs
  from A only by a short H5, so it nearly collapses into A.
- Towards the principles: as A.
- Meta level: high, barely lower than A.
- Amends no earlier ruling.

**(E) C as the route, starting with the list after the second one.** The second list, already written and almost fully
checked, runs under the present instruction (A, with act 5 corrected as above); the lighter instruction is written and checked after that run is
verified, and every later run uses it.
- Towards the objective: the ratified L3 wordings reach the specification soonest (§5), and every later run is lighter.
- Towards the principles: as A for one run, then as C.
- Meta level: as A once, then as C.
- Amends no earlier ruling [reading], as C.

## 5. What changes for the second edit list and the standing instruction

Under every alternative, entry 1351's Edit 60 correction (its opening words, with H4's new after-blob) still needs a
check by a sitting that did not make it [checked at the list's banner]. Its other correction, H5a with act 5's reading
at H5a's lines, needs none as an expected value, because the diff reading is dropped under every alternative (§4). The
sitting counts below are **[prediction]**.

- **(A) and (E):** after the ruling, this sitting corrects act 5 of the present instruction (the diff written into the
  report, no longer read at header lines or a STOP), the former wording kept, and marks H5a in the list as orientation
  only. Then one sitting checks that correction and entry 1351's Edit 60 correction, names `<N>` for H6 (which then covers this sitting's
  handoff entry and its own), and adds to H6 the ruling record this question produces, without which §1 check 5 stops
  the run, and this surface if it is to be landed; the user hands the run over; a sitting verifies it. **One Cowork
  sitting before the run.**
- **(B) and (C):** one sitting writes the lighter instruction (a new file; the present one kept as it stands, #12),
  cuts the second list's header (H2, H5's per-edit lines, H5a, H6 and act 1's subject dropped; H1, H3, H4, a short H5,
  H7 and H8 with its §5 kept), writes the landing-run instruction, and checks entry 1351's Edit 60 correction (it made
  none of them); a second sitting checks all of that. **Two Cowork sittings before the run.**
- **(D):** one sitting cuts the header, corrects act 5 and checks entry 1351's Edit 60 correction; a second checks the
  cut and the correction and names `<N>`.
  **Two sittings before the run**, with the per-run cost of A afterwards.

So for the second list alone, A and E are about one sitting cheaper than B and C; the gain of B and C comes on every run
after it, and the plan has more to come (the standing file §6 item 3: the later applier runs, family by family).

## 6. Recommendation: (E)

- **Towards the ultimate objective:** E puts the L3 act's ratified wordings into the specification soonest, since the
  second list needs one more sitting under the present instruction and two under a new one [prediction]; and from the
  next list on it removes the per-run work behind the two rerun sittings, the separate verification sittings and the
  header corrections after each stop (§2).
- **Towards the guiding principles:** it keeps #14 whole, which B does not (§4 B); it keeps #15 and #19 (blob equality
  at the object; the new instruction checked before it runs); #6 holds (one instruction per concern). Its one cost is the
  off-machine copy of handoff entries, which then waits for a landing run (#12 kept, as nothing is lost).
- **Meta level:** all of this is governance apparatus. E spends one more run's worth of the present apparatus and then
  reduces it, rather than spending two sittings on the apparatus before the second list can run.

**What the choice changes in the record.** E, C and D only change how the route is documented: the standing
instruction (a new lighter file for later runs), the edit-list header, the standing file §3 and §6, and a short landing
instruction. None of them amends an earlier ruling [reading]. B also amends two: Ruling 1 (c) of 2026-11-28 and the P-4
interim-carrier clause.

**Said unprompted, as the user's instruction of 2026-09-26 asks:** this sitting believes two parts of the applier
run's apparatus have become over-ambitious relative to the work. It makes no such claim about source-checks or
preserved former wordings. *(★ Corrected 2026-11-30 by this sitting on the user's word "Fix this", after delivery: the
former paragraph said the checks on the edits are kept by every alternative, which B, C and D contradict by dropping the
diff reading, and it said the header went stale "each time the tip moved", wider than §2 shows. Former wording, kept
(#12): "this sitting does believe the per-run checking had become over-ambitious relative to the work. Three exact checks
were stacked on one result (blob equality, the applier's own checks, a sixty-line diff reading), and the header's
run-specific items went stale each time the tip moved or another handoff entry was written [reading, from §2]. That is
not a judgment on the checking of the edits themselves, which every alternative keeps.")*
1. **One result is checked three ways at act 5:** each changed file's hash against the expected blob, the applier's own
   checks, and a line-by-line reading of the diff at the lines H5 or H5a gives. Once the hash matches, the diff reading
   adds nothing, because the expected blob came from a replay that a second sitting checked [reading]. Every
   alternative now drops the diff reading (§4); the hash check and the applier's checks stay under all of them.
   *(Corrected on the user's word "include fixing this in your proposals". Former words, kept: "B, C and D drop the diff
   reading; A keeps it, and E keeps it for the second list only. The hash check and the applier's checks stay under
   every alternative.")*
2. **Header items that belong to one run went out of date** when the tip moved (H2) and when handoff entries were
   written before the run (H6 and `<N>`); correcting them took the rerun sittings 1345 and 1346 [checked at entry 1345
   §2 item 1].

## 7. Not established, and left to the sitting that writes the lighter instruction

1. **Whether landing ruling records, or the edit list alone, turns any guard red.** On the rerun of the first list, the
   landing of three handoff entries, their logs and three tracked files moved only `tools/audit/per_session_reading.json`,
   every moved field traced to the handoff entries (entry 1347 §2 item 1) [checked there]. The edit list was one of the
   three tracked files landed, and only that one artifact was regenerated, so the other five act-3 tools passed their
   checks [reading]. That suggests an edit list alone turns none red [reading]; it was not searched in the tools, and
   ruling records and surfaces were not in that landing.
2. **How often the landing run is called.** The user's call; a natural moment is the end of a working day, which also
   gives the off-machine copy [reading].
3. **The repairs.** This surface covers applier runs. A repair like the split's is a dispatch of its own and is not made
   lighter by it; the over-specified expectations of §2 item 2 belong to how such dispatches are written.

## 8. The check, made as a turn of its own

Checked after writing for coherence, completeness, correctness and words that claim too much, against entry 1351 §3 B
items 1 to 6, the standing file §2 to §6, the application-approach ruling record, the reading-list surface §2.2 and §2.4,
the standing instruction, the second list's banner and §0 and §5, and entries 1329 to 1350 at their headings (and 1332,
1338, 1341, 1345, 1347 at their §2). Corrections made in place, before landing, nine in all:
1. §0's statement of the decided method had an added clause on the ratification act's rulings under a [checked] label
   that covered only the standing file §4; the clause now stands apart, labelled at H1.
2. §2 item 2 called the six sittings *"stops caused by the instructions' own exact expectations"*; the second stop
   (entry 1341) was a real downstream artifact that needed regenerating, so it now reads *"wrong or incomplete"* and
   says so; *"about half"* became the counted six.
3. §2 item 2 said the rerun sittings were *"caused by the landing alone"*; the start commit had also moved by the
   repair's commits, and the report-overwrite point was a third cause; corrected to the three causes entry 1345 gives.
4. §3 item 4 said the pins are made *"before using them"*; the instruction reads them first and pins after, as a
   declared departure; corrected to *"proves them unmoved before it commits them"*.
5. §4 (A)'s meta line said most sittings outside the split went to this apparatus; of the ten, four wrote edits, so
   that claimed too much; it now names the sittings that are this apparatus's cost.
6. §6's objective line carried the same over-wide claim; corrected the same way, and its sitting counts marked
   [prediction].
7. §4 (C) landed ruling records without the surfaces they were ruled on, which left #14's provenance half in git; C now
   lands untracked surfaces with the records, and §7 item 1 says that was not tested either.
8. §5 (A) and (E) said H6 must gain this sitting's handoff entry; `<N>` already covers it; what H6 must gain is the
   ruling record this question produces, which §1 check 5 would otherwise stop on.
9. Words: *"figures"* (bare, non-musical) became *"every number in a report"*; *"the rest"* became *"the remainder"*;
   bare *"parts"* became *"over three sittings"* and *"items"*; *"whenever anything else moved"* narrowed to what §2
   shows.
Found to hold: every quotation against its object (Ruling 1 (c)'s sentence; the reading-list surface's four header
items and its *reading* label; entry 1351's log); the twenty-three entries' classification and the total; the
second list's header items as §4 and §5 describe them; §3 B items 1 to 6 of entry 1351 each answered (§1; §2; §3; §4;
§5; §6). Principles touched: #6, #12, #14, #15, #16, #19, conforming; no comparison of measured quantities, so #24 does
not arise. Degradation: one tell appeared, a proportion asserted before it was derived (corrections 5 and 6), caught before landing.

**Corrected after delivery, on the user's word of 16:25 ("include fixing this in your proposals").** Dropping act 5's
diff reading is now common to every alternative: a paragraph added at the head of §4; A's description and its #15 line
(former: *"the header keeps H1 to H8 with H5 and H5a"*; *"#15 met, with redundancy (blob equality, the applier's checks,
and a line-by-line diff reading)"*); B's dropped items, shortened to point at §4 (former: *"H5's per-edit lines, H5a and
act 5's line-by-line diff reading (blob equality already proves the exact result; the diff still goes into the report
for the verifying sitting)"*); D, which nearly collapses into A (former: *"only H5's per-edit lines and H5a go"*; *"as
A, with the redundant diff reading dropped"*; *"high, slightly lower than A"*); E's first sentence; §5's opening and its
A/E, B/C and D items (former opening: *"entry 1351's two corrections still need a check by a sitting that did not make
them (Edit 60's opening words with H4's new after-blob; H5a with act 5)"*; former B/C ending: *"H5a's correction then
needs no check, because H5a and the diff reading it serves are dropped."*; former A/E and D openings: *"one sitting
checks the two corrections, names"* and *"one sitting cuts the header and checks entry 1351's corrections; a second
checks the cut and names"*); and §6 item 1, marked at its place. The sitting counts and the recommendation are unchanged.

## 9. The question, put alone in a later turn

Which route: A, B, C, D or E?

*Provenance: Cowork, 2026-11-30 (Stockholm), the sitting booted on entry 1351. Objects read: entry 1351 and its log;
the standing file whole; the application-approach ruling record; the standing instruction whole; the second edit list's
banner, §0 and the opening of §5; entries 1329 to 1350 at their headings, and 1332, 1338, 1341, 1345 and 1347 at §2;
the reading-list surface §2.2 to §2.4. Session-start values compared by size and modification time, equal to entry 1351
§1, so not read in full.*
