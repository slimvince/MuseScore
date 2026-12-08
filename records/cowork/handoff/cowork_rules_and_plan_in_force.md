# The rules and the plan in force — the standing file of ruling 3 of 2026-11-27

> **What this file is.** The one place a Cowork sitting reads for the rules the handoff entries used to carry in their
> "rules in force" section, and for the plan of what comes next. It is updated in place. A sitting that changes a rule, or the plan, updates this file in the same
> act, and keeps the former wording beside the change. Handoff entries no longer carry a "rules in force" section; they
> carry only what a sitting established, its state and its next step (ruling 3 of 2026-11-27, entry 1260 §0 item 3).
>
> **What it is not.** It is a list of pointers in plain words, not a new home for any rule (#6). Each line names the
> rule's home; the home's wording governs. The rules that live in `CLAUDE.md`, in `cowork_audit_protocol.md`, in the
> ruling records and in the user's memory preferences stand at those homes and are not repeated here.
>
> **Labels.** **[checked]** read at the home by the sitting that wrote the line; **[relayed]** taken from a record that
> sitting did not re-read at its home; **[reading]** that sitting's inference, open to the user's overruling.
>
> **No algorithm is defined, decided or changed by this file.** The currently decided L3 method is as §4 gives it.

---

## 1. How this file and the handoff entries are kept

1. **Updated in place, former wordings kept** beside the change, dated (ruling 3 of 2026-11-27) [checked, entry 1260 §0
   item 3].
2. **Handoff entries from now on carry only:** what the sitting established and at which object; its state, including
   the three values of §2 item 6; and the next step with who does what. The user's words to the sitting, the files
   staged and the declared shell use go to a **log file beside the entry**, named as the entry with `_log` before
   `.md` (for example `cowork_handoff_entry_one_thousand_two_hundred_and_ninety_seven_log.md`). The log is kept but is
   not read by default [checked, entry 1260 §0 item 3 and §3 item 6; the name and the log naming as proposed there are
   taken as ruled by Ruling 2 of `records/cowork/rulings/cowork_rulings_2026_11_28_reading_list_sitting.md`, which
   names the file *"as proposed at entry 1260 §3 item 6"* — [reading] for the log naming].
3. **Nothing is written that will need pruning** (the user's words of 2026-11-27, 20:45, entry 1265 §0). So this file
   states a rule once and points at its home. A plan step that is done moves to the plan's *Done* line, named with the
   entry that did it, and its detail stays in that entry [reading: how this sitting fits ruling 3's "former wordings
   kept", which it reads as reaching changed rules, to the 20:45 words].

## 2. Standing rules for every sitting

1. **A message to the user either asks him ONE question or hands over to another session, never both** (entry 1215 §0)
   [relayed through entry 1259 §0].
2. **Who does what.** Cowork writes and checks dispatches and never runs them; the user hands them to Claude Code (the
   user's rule of 2026-09-27, D-252).
   Claude Code does every git act, pushing to the central repository included (entry 1235 §0) [relayed through entry
   1259 §0]. Every handover to Claude Code uses the long opening line of 2026-10-26 (*"Read and execute `<path>`. Your
   first tool call must be one read of that file and nothing else …"*). The instruction to hand a dispatch to Claude
   Code comes only from the sitting that wrote and checked it (the user's rule of 2026-10-26).
3. **A sitting is read only once its handoff entry is landed** (the user's rule of 2026-10-14), unless the user says
   otherwise for that sitting.
4. **Degradation.** A sitting watches for the degradation tells (the user's rule of 2026-08-15) and hands over at a
   verified stop when two appear [relayed through entry 1259 §0].
5. **Capacity is judged out loud** before work whose size is not obvious, and a sitting may split work across sittings,
   handing over at a verified stop (entry 1295 §4 step 2; entry 1296 §3 and §4 step 2) [checked at both].
6. **The session-start read by ruling 2 of 2026-11-27.** Each sitting compares `STATUS.md`, `DECISIONS.md` and the
   gating answer (`tools/audit/nongating_apparatus_rows.json`) by size and modification time with the values in the
   newest handoff entry; a changed file is read in full; every handoff entry records the values it found [checked,
   entry 1260 §0 item 2].
7. **Reading lists hold only what the work needs** (the user's words of 2026-11-27, 20:45, entry 1265 §0 item 1): a
   record or a dispatch is read at the ranges whose words the work quotes or applies, never whole by default. **Boot
   lists are fitted to the next sitting's role**: earlier entries read only where a point they carry is not restated
   (entry 1264 §6 item 3) [checked at both].
8. **Decided context-saving acts are put in place as soon as they fit** (the user's ruling of 2026-11-27, 20:22, entry
   1264 §6) [checked].
9. **Ruling 5 of 2026-11-27:** whenever a different kind of work begins, the standing reads for it are revisited and put
   to the user as a decision surface before that work begins [checked, entry 1260 §0 item 5].
10. **Established scripts** (`tools/audit/stretch_verify/`, one committed tool, Decision 1 of 2026-11-24) are staged and
    run, their fingerprints checked where an order asks for it, not read each time; their negative test belongs to
    establishment only. Bounds of `cowork_handoff.md` and `cowork_audit_protocol.md` are re-read only if their size or
    modification time changed. Handoff entries record what was established and at which object, not lists of files or
    commands (entry 1259 §2 item 6 (b), (d), (e); the user's rule of 2026-09-27) [checked at entry 1259].
11. **The shell.** Each sitting's opening line states what it may run. At present: read-only searches with the container
    shell on staged copies; `gitobj.py` and `blobout.py` of `tools/audit/stretch_verify/` run with `python3 -I` on
    staged copies; `cp` into the container's own folders; and a read-only `python3 -I` reading staged copies; writing
    only in the container, and nothing on the device's disk except through the commit tool. Every later opening line
    carries this (Ruling 1 (1)(c) of `records/cowork/rulings/cowork_rulings_2026_11_29_split_speed_sitting.md`, updated
    2026-11-29, entry 1305) [checked]. Anything beyond the line is asked for first.
    *Former wording, kept (2026-11-29, entry 1305):* "At present: read-only searches with the container shell on staged
    copies, and `gitobj.py` and `blobout.py` of `tools/audit/stretch_verify/` run with `python3 -I` on staged copies,
    writing only in the container; nothing else in any shell (entry 1290 §0; the opening line of entry 1296 §4)
    [checked]."
12. **A file a Cowork sitting lands under `records/cowork/handoff/` or `records/cowork/rulings/` while Claude Code runs a
    batch that lists those folders** (`gen_per_session_reading.py`, `gen_evidence_pin_membership.py`) can trip that
    batch; nothing is written there while such a batch runs (entry 1284 §2, the standing lesson) [checked].
13. **Ruling records are interim carriers**, written at the first ruling and landed in git by the next Claude Code
    dispatch's first act (the P-4 clause, as the banners of the application-approach, reading-list and
    `rebuild.py`-transition ruling records state it) [checked at those three banners].
14. **Carried from older entries, not re-read:** the rules entry 1026 §3 carries (entry 912 §3, the user's ruling "3" of
    entry 957 §2 item 1, Rulings 12 to 14 of the record of 2026-11-15, the user's ruling "A" of entry 1020 §2 item 1)
    [relayed through entries 1259 §0 and 1254 §3; whether any of them still reaches present work was not established].
15. **A landing is proved by staging back and comparing, every time.** The commit tool can write the copy it holds from
    before a rewrite made a moment earlier; it did so twice on 2026-11-29 (entry 1298 §2). If the staged-back copy
    differs, commit again, guarded by the new modification time, and compare again (added 2026-11-29) [checked].
    **If a re-commit from the same container path still lands the old copy, commit from a fresh container filename**
    holding the same content: on 2026-12-02 the tool landed an earlier copy of a just-edited file five times, once on a
    guarded re-commit of the same path, and each of the three copies committed under a new name landed at once (added
    2026-12-02, entry 1396) [checked].
16. **Optimize every change of task character** (the user's rule of 2026-12-02, 00:48, entry 1395): *"whenever the CC or
    cowork task change character, the procedure, the required reading and the LLM-model and ambition should be
    optimized for the task at hand. Optimized = max progress speed, min LLM tokens spent without too much sacrifice in
    regards to prime objective. Maybe the tools we make for handling a task should do the actual work and off-load
    context usage from cowork / CC; "trust the tools"."* What it asks of a sitting [reading, his to correct]: whoever
    writes the handover or dispatch that starts a new kind of work states, for that work, the procedure, the reading
    list, the model, and the ambition, each chosen for speed and token cost with the prime objective kept; mechanical
    work is moved into a tool run in the container, so its output, not the raw material, reaches the context. A tool
    trusted this way is checked once against hand results before it carries load (principle #19), and nothing a tool
    summarises is quoted from its summary: quotations and figures are still read at the source. It sits beside ruling 5
    of 2026-11-27 (item 9), which already asks for the standing reads to be revisited when the work changes kind.
17. **The external research is this project's** (the user's ruling of 2026-12-02, 15:30, Ruling 2 of
    `records/cowork/rulings/cowork_rulings_2026_12_02_research_comparison_procedure_sitting.md`; added by the sitting
    whose handoff entry is 1418) [checked]: *"from now on we take ownership of the external research. If we need to we
    can ask Antigravity to do some more of it, but then under our ownership."* The record's wording governs.
18. **One instruction at a time** (the user's rule of 2026-12-02, recorded in entry 1416's log; moved here from §6 by
    the sitting booted on entry 1418) [relayed from §6's former note of entry 1416]: a sitting gives the user one and
    only one instruction at a time. The log's words govern.
19. **How ambitious the work is now** (the user's direction of 2026-12-01, 23:47 to 23:54, his words in entry 1391 §2;
    and his frame given with the outer-lines ruling of 2026-12-02, entry 1409: the axis draft is to be coherent enough
    to compare with the external research, not final; moved here from §6 by the sitting booted on entry 1418) [relayed
    from §6's former notes of entries 1391 and 1409]. What follows from it [reading, his to correct]: the detail phase
    aims at a coherent baseline, not the best one; a step that cannot yet be filled is left as a bounded gap; the review
    that brings in the external research is where the prime objective is secured. His words at entry 1391 §2 govern.
20. **How reading is done** (the user's words of 2026-12-02 to the sitting booted on entry 1394, *"optimize the usage of
    llm-credits for the task at hand"*, recorded in entry 1395; under item 16; moved here from §6 by the sitting booted
    on entry 1418) [relayed from §6's former note of entry 1395]. The procedure that follows from them, a reading his to
    correct, stands in §6's paragraph *"How reading is now done"* in this file's blob in commit `9a3a154692`: the three
    session-start compares from one staging call; `reading_pass/tools/paper_digest.py` doing the mechanical reading,
    with nothing quoted from its map; papers in batches, capacity judged once per batch; extracts landed when written.
21. **The route for the voice-leading axis's specification** (the user's rulings "B" and "b" of 2026-12-02, 10:05 and
    10:08, Rulings 1 and 2 of `records/cowork/rulings/cowork_rulings_2026_12_02_axis_specification_route_sitting.md`;
    entry 1404; moved here from §6 by the sitting booted on entry 1418) [relayed from §6's former note of entry 1404]:
    "B", the lean route (one new file, object by object, one decision surface per object, one ratification act, Claude
    Code only for landing runs and applier edits to ratified files); "b", the second extraction for the ten CENTRAL
    papers made per load-bearing claim when the statement resting on it is written. The record's words govern; they bind
    until the axis file's ratification act closes [reading].
22. **The ledger comes first** (the user's ruling 1 of 2026-12-02, 23:50, given to the sitting booted on entry 1431;
    procedure only, no algorithm changed; recorded here at his direction, so this file is its home) [checked]: *"Once
    the regeneration run is verified, start the ledger (step 2 of the placement procedure) in the same sitting. It is
    Cowork work on the research folder and needs no Claude Code run. Nothing new is put ahead of it."*
23. **An applier run regenerates what its own application makes stale** (the same day and time, ruling 2) [checked]:
    *"The run that applies an edit list regenerates and commits, in that same run, every derived measurement file that
    its own application commit makes stale. They are no longer left stale for a separate regeneration instruction,
    check sitting and Claude Code run. Change the lighter applier-run instruction to say this before its next use."*
    The change to that instruction is owed (§6, Owed).
24. **Claude Code is used rarely** (the same day and time, ruling 3) [checked]: *"Specification edits that come out of
    the external-research work are gathered and landed together in one Claude Code run every so often, not through a
    full landing, apply and verify chain for each edit."*
25. **How the ledger is sorted** (the user's rulings "C", "C" and "B" of 2026-12-03, 04:27 to 04:28, Rulings 1 to 3 of
    `records/cowork/rulings/cowork_rulings_2026_12_03_sorting_procedure_sitting.md`; procedure only, no algorithm
    changed) [checked]: our side is read through an index tool of the five specification files, checked once against
    a hand search, and only the candidate statements are read, the seed rows T1 to T34 first; research files no ledger
    source indexes are sorted as batches of their own, with a coverage section in the ledger script counting each one
    not yet covered as unsorted; every entry is placed now and its claim about a paper traced before it carries weight.
    The record's words govern.
26. **Research claims are checked against the papers when a specification first rests on them** (the user's idea of
    2026-12-03, 09:49, with the reading he agreed with; Ruling record
    `records/cowork/rulings/cowork_rulings_2026_12_03_research_check_and_build_order_sitting.md` §2; added by the
    sitting booted on entry 1439) [checked]: the check is made by a Cowork sitting when a specification statement first
    comes to rest on a research claim, not by Claude Code at translation time; load-bearing claims first, then where
    research is sparse, then where the research's own summary is our only reading of the paper; a summary of a paper is
    an untrusted source, a pointer, never evidence. It sharpens step 6 of the placement procedure, the theory-grounding
    corollary in `CLAUDE.md` and ruling "b" of 2026-12-02, as the record's §2 says, and restates none of them. The
    record's words govern.
27. **How Codex's file batches and new items are checked and landed** (the user's ruling "B" of 2026-12-05, 09:03,
    Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_05_file_batches_check_sitting.md`; added by the sitting
    booted on entry 1447) [checked]: close reading wherever a line enters the ledger, tool and declared sample for the
    records; a new item enters the ledger as a `| New item |` row of its batch, read by the ledger script as its source
    12. Procedure only. The record's words govern.
    **Lighter treatment for files with no offer** (the user's procedure ruling of 2026-12-05, 17:55, given to the
    sitting booted on entry 1475 and recorded here at his direction, so this file is its home; effective from the next
    part after that sitting's Batch 19 second part; procedure only, no specification text and no algorithm changed)
    [checked]. His words: *"In Codex's draft batches, a file whose "What it offers" cell reads "none: a source about a
    paper", and which Astra's distinct_new_items.md names on no "Drafts:" line (search by the file name in backticks,
    the section "Drafts retained separately by ledger identifier or reason" included), is no longer read whole. It is
    checked by tool and a declared sample, as records already are under Ruling 1 "B" of 2026-12-05:
    1. The tool: a container search of the file for wording that proposes or recommends something (for example propos,
    recommend, should, could, suggest, adopt, offer, test, compare, measure, candidate, our, L2, P-, T<n>).
    2. The sample: the file's headings, its first and last 20 lines, and every line the search hits, read with enough
    surrounding text to judge it.
    3. In the batch, declare for each such file what the search covered and which lines were read, and say what it is in
    one row of the file table.
    4. If the search or the sample finds anything that could be an offer or a match to a ledger entry, the file goes
    back to close reading, and the batch says that Codex's label did not hold.
    5. Codex's covered matches on these files are still checked against their sorting rows, at the line cited.
    6. No claim about a paper is traced for these files unless something in the batch comes to rest on it.
    Close reading stays as it is for every file that carries a new item, a merged draft or any other line Astra names,
    and for every file Codex labels in any other way."* He also asked that capacity for each part be judged in the light
    of it. His words govern.
    *Former wording, kept (2026-12-05, before the ruling of 17:55):* "**How Codex's file batches and new items are
    checked and landed** (the user's ruling "B" of 2026-12-05, 09:03, Ruling 1 of
    `records/cowork/rulings/cowork_rulings_2026_12_05_file_batches_check_sitting.md`; added by the sitting booted on
    entry 1447) [checked]: close reading wherever a line enters the ledger, tool and declared sample for the records; a
    new item enters the ledger as a `| New item |` row of its batch, read by the ledger script as its source 12.
    Procedure only. The record's words govern."
28. **Lighter reading and the handover count** (the user's words of 2026-12-05, 19:42, to the session booted on entry
    1485 after it had handed over: *"Let us do all you recommended suggestions."*; and his addendum of 19:44, given to the
    sitting booted on entry 1487, which states parts A and B below and directs that they be recorded here, so this file
    is their home; procedure only, no specification text and no algorithm changed) [checked]. His addendum's words
    govern; A and B below follow them closely.
    **A. What a sitting doing the ledger work reads.** The handoff entry's §1 and §3; this file's §2 items 27 and 28 and
    §6's Next line; the PREVIOUS part in `reading_pass/research_sorting.md`, as the one model batch; the research files
    of the part; and our statements through `reading_pass/tools/gen_spec_index.py` only. Earlier handoff entries are
    read only at the range a step cites, never whole. This file's §2 items 1 to 26 are read only if a provenance line
    written after entry 1486 says §2 changed in a way other than adding item 28. A file is staged only if it will be
    read or run; the files the ledger script needs are staged and run, not read. Unchanged: the session-start comparison
    of `STATUS.md`, `DECISIONS.md` and the gating file; the quotation check; reading every cited line at its object;
    checking every claim at its statement.
    **B. What counts toward the two-tell handover of item 4.** Only the degradation tells of the ruling of 2026-08-15
    count, as its own wording lists them. That record is
    `records/cowork/rulings/cowork_rulings_2026_08_15_session_length.md`; its lines 15 to 28 state the tells and the
    handover, read at the object by the sitting booted on entry 1487. **Its own wording already settles which errors
    count**: it lists seven kinds and says *"Watch for these, and when two or more appear, stop and tell the user the
    session should hand over"*. So item 4 is not amended; B applies that list. The seven, in the record's words, which
    govern where the addendum's shorter list differs: citing *"a summary or secondary surface instead of the source"*
    (among its examples, *"an earlier message of your own used as evidence"*); asserting *"a proportion or a count you
    never derived"*; *"Glossing a term instead of reading it"*; *"Reaching for a compact technical word where a plain
    phrase exists"*; *"Offering bounds or shortcuts that get refuted in succession"*, where *"one refuted reduction is
    normal; three in a row is the tell"*; *"Hedged assertion"* about something never examined; and *"Revising the same
    claim across successive messages, each version resting on the previous rather than on a source"*. An error of any
    other kind that the sitting's own checks catch before landing (an overstatement, a wording slip, a typo) is
    corrected and recorded in the handoff entry, and does not count. Every error found is recorded in the handoff entry
    and classified: as a tell, naming which one, or as not a tell, saying why. Capacity is still judged out loud before
    and after each part, and a sitting may still hand over for capacity alone.
29. **Rows of `reading_pass/research_sorting.md` are cited by identifier only** (the user's words of 2026-12-05,
    20:03, in his opening message to the sitting booted on entry 1489, which records them here so this file is their
    home; procedure only, no specification text and no algorithm changed) [checked]. His words: *"the sorting file's
    references to its own line numbers go out of date with every part. Each part adds lines near the top, which
    pushes everything below down - so refer to rows in that file by their identifier only"*. His words govern. They
    answer the drift entry 1489 §2 item 7 carried for him. Applied from Batch 21's eighth part on; lines in other
    files (the research files, the specifications, Astra's and Codex's drafts) are still cited by line. Earlier batches'
    citations of the sorting's own lines are not rewritten [reading: a rewrite would add nothing a reader cannot find
    by identifier, and his words name the way of citing, not a correction of the past].
30. **How Academia's work is taken in** (the user's rulings "B", 19:11, and "yes", 19:13, on 2026-12-06, Rulings 1 and 2
    of `records/cowork/rulings/cowork_rulings_2026_12_06_academia_procedure_sitting.md`; added by the sitting booted on
    entry 1524; procedure only, no specification text and no algorithm changed) [checked]: Academia's reports are routed,
    one row each in `reading_pass/research_sorting.md`, from claim tables Academia delivers in a fixed format (one row
    per claim: paper, page, exact sentence, held file), and each claim is checked at the paper when a statement of ours
    first rests on it (item 26); questions to Academia come from the queue file `reading_pass/academia_question_queue.md`,
    each naming what it serves, and ask for the fixed format. The record's words govern.
31. **How the whole-architecture coherence review is carried out** (the user's rulings "A", 22:25, and "yes", 22:26, on
    2026-12-06, Rulings 1 and 2 of `records/cowork/rulings/cowork_rulings_2026_12_06_coherence_review_opening_sitting.md`,
    on the surface `ratification_surfaces/cowork_coherence_review_opening_surface_2026_12_06.md`; added by the sitting
    booted on entry 1532; documentation and order of work only, no algorithm changed) [checked]: procedure A of the
    surface's §5 (a tool sweep first; the surface's §3 items in groups, each answered or placed; then the joint
    ratification with an interface check by tool and each rival chain named with where it went; then the phase's
    retrospective); for every review sitting, the standing reads, model and ambition of the surface's §6. The record's and
    the surface's words govern. **The sweep's route** (the user's ruling "B", 22:40 on 2026-12-06, Ruling 1 of
    `records/cowork/rulings/cowork_rulings_2026_12_06_coherence_review_sweep_route_sitting.md`; added by the sitting that
    wrote entry 1535; order of work only): step (0)'s search is completed by one Claude Code
    Grep-tool search over `records/cowork/handoff/` and, again, `records/cowork/rulings/`, phrases as entry 1534 §2 item 2
    with a line break or hyphen allowed between the words, its hits written to one file and each read at its source by a
    Cowork sitting; not by further staging.
32. **The working method is changed now, not at the retrospective** (the user's words of 2026-12-07, 22:09 and 22:11,
    to the sitting booted on entry 1580, after it had written entry 1581; recorded here at his direction, so this file
    is their home; order of work only, no specification text and no algorithm changed) [checked]. His words of 22:09:
    *"Since we are going progressively slower doing more and more work not progressing I strongly suggest we change
    method asap."* His words of 22:11 say that they overrule entry 1580's §3 and his direction of 16:19 (§6, *"When the
    working method is revised"*), and that before any more of that §3: his words are recorded here; a short decision
    surface on a leaner working method is written, starting from five proposals of the previous session, naming which
    standing rulings each would amend; the question is put in a later turn; and the plan, the edit list included,
    continues under what he rules. He also scrapped entry 1581's handover (§3 and §4). His words govern.
    **Ruled "B"** (22:15; Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_leaner_working_method_sitting.md`,
    on `ratification_surfaces/cowork_leaner_working_method_surface_2026_12_07.md`): the five proposals with the limits
    of the surface's §3 B. Where they meet the items and rulings the surface's §2 names (§2 items 5, 11 and 24, §3 item 7,
    §1 item 1, and the closing, lighter-route and first wordings records), the ruling governs. The record's and the
    surface's words govern.

## 3. Standing rules for the way rulings are now applied to the specifications

1. **The application approach** (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_28_application_approach_sitting.md`,
   the user's word "1") [checked]: each family ruling's record carries an edit list (file, exact current text found
   once, new text, ruling); one applier tool, established by a pilot before anything rests on it; rulings applied family
   by family, or a few at a time, each by a short Claude Code run with a fixed opening line (first checks, land the
   ruling record, run the applier and the guards, commit and push); no ledger, big dispatch, release period or
   per-stretch instruction; each run's commit verified at the objects before the next family's edit list is written
   against the amended text; a generated count table matching each numbered amendment to an edit and a landed site.
2. **The applier is `tools/audit/stretch_verify/apply_edit_list.py`, ESTABLISHED within one declared bound** (entry
   1295 §2 items 2 to 4: Edit 1 of the pilot, the successor, not checked at an object because its base blob is packed)
   [checked at entry 1295]. Its known limits, carried to the standing applier-run instruction (entry 1295 §2 item 5):
   the path rules do not refuse a Windows drive prefix; "refusal is total" does not hold in two places (an error while
   moving the changed files into place after the first has moved; a failure writing the final report after files were
   changed).
   **Since the first applier run** (added 2026-11-30, entry 1355) [relayed from §6's former item 2, entries 1330, 1331
   and 1347]: the drive prefix is refused in code (a colon refused), and the two places where refusal is not total, with
   temporary files that a refusal can leave behind, are stated in the applier's docstring under *LIMITS*. Nothing above
   was removed.
3. **`rebuild.py` stands beside the applier until the first applier run, which removes it** and updates the README's
   applier section, its `rebuild.py` row and its banner in the same commit (Ruling 1 of
   `records/cowork/rulings/cowork_rulings_2026_11_29_rebuild_transition_sitting.md`, "A"; the advance ratification #23
   requires) [checked].
   **Done** (added 2026-11-30, entry 1355) [relayed from §6's former item 2, entry 1347]: removed, with the README
   updated, in commit `d048d8c540`.
4. **`DEFECT_TYPES.md` is read whole, unsplit,** in the self-check after each Claude Code run of this kind of work
   (Ruling 1 of the reading-list record, "1a") [checked].
5. **The reading lists for this kind of work** are those derived in §2 of
   `ratification_surfaces/cowork_reading_list_surface_applier_work_2026_11_28.md` (Claude Code for a later applier run;
   the Cowork edit-list writer; the Cowork verifier). They stand unless the user overrules them; the one standing
   applier-run instruction with a per-run header in each edit-list file is labelled a reading there [checked].
   **They cover the L3 ratification act's edit lists too, so ruling 5 of 2026-11-27 (§2 item 9) asks for no new
   standing-reads surface there** (settled from the record; added 2026-11-29, entry 1328) [reading]: writing edit lists
   and running the applier is the kind of work ruling 5 was already met for; only the source differs. For the act, the
   writer reads the act's ruling records whole (§2.3 item 1) and each act surface at the exact wordings its ruling
   adopted, in place of a family surface's table of rows (§2.3 item 2). Whether the act also writes a line in the
   reading file's §15 (the *"Now first"* item below: *"§15 of the reading file still reads NOTHING"*) is not settled
   here; the writer settles it from the record first. Nothing in this item's earlier wording was removed.
   *(Added 2026-11-30, entry 1355 [relayed from §6's former item 2, entry 1350]: settled, no line in the reading file's
   §15. The *"Now first"* item is now on §6's Done line.)* **Fitted to route C:** item 8 below.
6. **A lesson for every edit list** (entry 1295 §2 item 1) [checked]: its declarations section states any choice about
   how much of a ruling is quoted, not only how a quotation is laid out.
7. **The two pilot-only rulings** — the edit lists' new texts from the wordings ratified at the L3 release
   (`…_2026_11_28_pilot_edit_list_source_sitting.md`, "B"), and the line on a WITHHELD row written as on any other row
   with the heading's mark untouched (`…_2026_11_28_withheld_row_line_sitting.md`) — are scoped by their words to the
   pilot [relayed through entries 1289 and 1290 §0; the two records not re-read]. Whether the ground of the first (the family ruling records carry no exact wordings) also governs where later
   edit lists take their new texts is **UNSETTLED** here; the sitting that writes the first later edit list settles it
   from the record first, and puts it to the user only if a real choice remains [reading].
   **Settled from the record for the L3 ratification act's amendments** (added 2026-11-29, entry 1328) [reading]: their
   new texts are the exact wordings each act surface gives, as its ruling adopted them. The pilot-only ruling's ground,
   that the family ruling records carry no exact wordings, does not hold for this source. Ruling 1 (a) of the
   application-approach record says the user's ruling covers the words themselves. Where an amendment's ruling adopted
   no exact wording, the edit-list writer flags it and does not author words. The sentence above is kept as it stood.
8. **The lighter route for applier runs, ruled "E"** (Ruling 1 of
   `records/cowork/rulings/cowork_rulings_2026_11_30_lighter_applier_route_sitting.md`; surface
   `ratification_surfaces/cowork_lighter_applier_route_surface_2026_11_30.md`; added 2026-11-30, entry 1352) [checked]:
   act 5's line-by-line diff reading is dropped for every run; the second L3-act edit list runs under the present
   standing instruction so corrected; from the list after it, a run lands only its edit list, any ruling records and
   surfaces not yet in git and a modified instruction, the header is cut to H1, H3, H4, a short H5, H7 and H8, the other
   writing-side files go by a landing run the user calls, and verification is the first act of the next writing
   sitting. It amends no earlier ruling; the record's words govern, this is a pointer. Items 1 to 7 above stand.
   **Route C's two instructions, and what the writer settled from the record** (added 2026-11-30, entry 1355; both
   instructions checked, entry 1356):
   - **The instructions:** `records/cc/instructions/cc_instruction_applier_run_lighter_2026_11_30.md` (every later
     applier run; the earlier standing instruction stays as it is, unused) and
     `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md` (handoff entries, logs, this file, and any
     ruling records and surfaces not yet in git). Each carries a short banner; the history of its checks and corrections
     goes to the handoff entries, not the banner.
   - **The surface's §7, settled** [checked at the two tools; reading where marked]: (1) `tools/audit/gen_per_session_reading.py`
     lists `records/cowork/handoff/` from the disk and stops, exit 2, on any file there that no commit added, and
     `tools/audit/gen_evidence_pin_membership.py` lists the ruling records from the disk. So an applier run stops if a
     handoff file is untracked, and the landing run comes first whenever one is; since every writing sitting writes an
     entry, in practice a landing run precedes each applier run [reading]. The landing run also lands ruling records and
     surfaces not yet in git, because a ruling record is landed by the next Claude Code run's first act (§2 item 13).
     Both runs keep the regeneration step. (2) When the landing run is called is the user's; (1) says when it is needed.
     (3) Repairs are not covered: a repair is a dispatch of its own.
   - **The edit-list header under route C:** H1, H3, H4, a short H5 (exit 0, `applied`, C1 to C4 `true`, every edit
     found once), H7 and H8, as the lighter instruction's §0 defines them. A rerun on a landed list needs a rerun check
     recorded in its banner, which makes it a tracked modification the run can find.
   - **The reading lists, fitted** (the reading-list surface §2.2 to §2.4): Claude Code reads what each instruction's §2
     lists, `DEFECT_TYPES.md` whole by ruling "1a" (not put to the user again; at 18,368 bytes, the change is not judged
     worth a question). The edit-list writer reads as §2.3 gives. The verifier, as the first act of the next writing
     sitting (§2.4), reads: the three git reference files; each commit of the run and its trees down to each changed
     path, by `gitobj.py`; a regenerated artifact's two blobs, by `blobout.py`, where the report names a movement; the
     run's report whole; and Claude Code's closing message, treated as unverified. It compares each changed file's blob
     with H4's expected blob and each landed path with the report's list; it does not read the diff line by line. For a
     landing run, it checks that the landing commit holds exactly the paths the report lists and that each landed blob
     equals the file on disk. This departs from §2.4 in two places (added 2026-11-30, entry 1356) [reading]: the count
     table is not read, because it is checked with the edit list before the run; and the trees are walked with
     `gitobj.py` in place of `treediff.py`, which the opening line's shell list does not name.

## 4. The algorithm, as currently decided (stated because a ruling question must say whether it changes it)

Nothing in this file or in any ruling it lists changes an algorithm. The L3 method is `FRAMEWORK.md` §5's L3 block, with
cadence cues at L1 and cadence type at L3, as amended by the 55 L3 family ruling records of 2026-11-02 to 2026-11-08;
those amendments are written into `cowork_derived_specification_l3_2026_11_08.md`, which has since been through the L3
ratification act of 2026-11-29, surface by surface, with L3-S30's Defense sentence on `V6 V65` held out unratified
[checked at that file's banner, 2026-11-30, by the sitting booted on entry 1357]. *Former wording, kept (staleness fix
under the user's rule of 2026-09-22):* "those amendments are written into `cowork_derived_specification_l3_2026_11_08.md`,
not yet ratified (Ruling 1 of the application-approach record, its last paragraph) [checked]." In particular, the cadence mass is L3-S19 as ratified
(Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_03_l3_cadence_mass_sitting.md`): it comes only from the doubt
already carried, never from a product of per-span marginals; mass L2 does not publish is carried as unaccounted; no
cadence type carries a fixed lowering of its confidence; the top note does not nudge the mass [relayed through entry 1295
§0].
*Added 2026-12-07 by the sitting that wrote entry 1545 (a staleness fix under the user's rule of 2026-09-22; the
paragraph above is kept as it stood):* the first sentence above no longer holds without exception. Rulings 1 to 3 of
`records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_10_finding_2_sitting.md` add to L2's
algorithm as its specification defines it: the rule turning candidate scores into masses, one fitted scale, and what a
shortcut must keep for each published quantity. They change no reading L2 commits to, and they enter L2's file only by
the edit list at the coherence review's joint ratification [checked at that record].
*Added 2026-12-07 by the sitting that wrote entry 1547 (a staleness fix under the same rule; the text above is kept as
it stood):* Rulings 1 and 2 of
`records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_10_finding_4_parts_iii_iv_sitting.md`
also add to the algorithm as the specifications define it: L2's rule combining the pair terms at a repeat junction, and
the shape of L3's continuo-grain figure under a held bass note. Neither changes a decision made before; both enter the
files only by the edit list at the coherence review's joint ratification [checked at that record].
*Added 2026-12-07 by the sitting that wrote entry 1548 (a staleness fix under the same rule; the text above is kept as
it stood):* Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_10_finding_4_part_i_sitting.md`
also adds to the algorithm as the specifications define it: in a minor tonality L2's degree counts on the natural-minor
collection, a raised sixth or seventh carrying ♯, and an applied chord's target is read in the mode of its own quality.
It changes no decision made before and enters the files only by the edit list at the joint ratification [checked at
that record].
*Added 2026-12-07 by the sitting that wrote entry 1549 (a staleness fix under the same rule; the text above is kept as
it stood):* Rulings 1 and 2 of
`records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_10_finding_4_part_ii_sitting.md`
also add to the algorithm as the specifications define it: L3 declares three cadence vocabularies (Caplin's typology as
Sears states it; Aldwell, Schachter and Cadwallader 2011; Illescas and others 2007, Table 4), each type a function of
L3-S16's features under six rules. They change no decision made before and enter the files only by the edit list at the
joint ratification [checked at that record].

## 5. Rules scoped to finished work — recorded so they are not mistaken for live ones

The following were scoped by their own words to the L3 application's stretches and Tasks 4 and 5, which closed with
session 41, verified at entry 1286 [checked at that entry's heading] [reading, that each is so scoped, at its words; the
user may overrule]. They are not live for the new
route; where their substance continues, it continues through §3: Ruling 1 (a)–(f) and Ruling 2 of 2026-11-24, with
decision 3's narrowing (entries 1221 and 1241 §0); Rulings A, B and C of 2026-11-27 (entry 1259 §2 item 5) and Ruling A's
extensions to Task 4 and Task 5 (entries 1276 and 1280 §0); ruling 1 of 2026-11-27, Claude Code's stretch reading list
(entry 1260 §0 item 1), and the four protocol orders carried into the stretches (entry 1262 §2 item 2 (i)–(iv)); the
measurement block of entry 1262 §0, ended with Task 3; the Task 4 and Task 5 reading-list rulings (entries 1276 and 1280
§0); the *Open*-pointers ruling (entry 1282 §0); the session-41 resumption ruling (entry 1284 §0); and entry 1259 §2 item
6 (a), the `rebuild.py` extension, overtaken by the applier.

**One point to carry, from those:** the four protocol orders of entry 1262 §2 item 2 — the pin with `git hash-object
-w`; the report's five-item self-check, uncertainty on any comparison included; every number in a report read at its
object with the tool named; and a waiting instruction run only if its banner records its check as made — bind any
Claude Code instruction that does not read the protocol. The sitting that writes the standing applier-run instruction
decides which of them it carries, from the record first [reading].
**Decided from the record: it carries all four** (added 2026-11-29, entry 1328) [reading]. The paragraph above says they
bind any instruction that does not read the protocol, and the reading-list surface §2.1 item 9, kept by §2.2, keeps the
protocol out of an applier run. The pilot dispatch (`records/cc/instructions/cc_instruction_pilot_applier_l3_cadence_mass_2026_11_28.md`)
carried (i) (its §1, the P-2 departure with `git hash-object -w`), (iii) (its §5 item 10) and (iv) (its §1 check 0, the
banner) [checked at those lines]. It carried (ii) only in part: its §5 item 8 checks the principles, the conventions and
`DEFECT_TYPES.md`, but names neither the figure-citation item (D-431), nor the file-tools item (D-253), nor uncertainty on
any comparison (#24) [checked at that item]. So the standing instruction gives (ii)'s five items whole.

## 6. The plan

**Done, so not listed further; the detail stays in the entries named** (moved here 2026-11-30 by the sitting whose
handoff entry is 1355, under §1 item 3; this section's text as it stood up to entry 1353 is in this file's blob in the
landing commit `5e535c4049`, and entry 1354's addition is in entry 1354 §2 and §3) [relayed from this section's former
text]:
- the pilot, the applier established (entry 1295); this standing file (entry 1297);
- the `CLAUDE.md` split of ruling 4 of 2026-11-27: classified, checked, dispatched, run in commits `32579802cc` and
  `500e20b16a`, verified (entries 1298 to 1308);
- the L3 ratification act: its standing reads and granularity ruled, eleven surfaces ruled, the act closed (entries 1309
  to 1327);
- the standing applier-run instruction with the first applier run (surface 9's two fixes, `rebuild.py` removed), after
  the `CLAUDE.md` split's staleness was probed and repaired (entries 1328 to 1347);
- the second L3-act edit list, written, checked and applied, and the lighter route ruled "E" (entries 1348 to 1354);
- route C's two instructions written (entry 1355) and checked, with this file's §3 and §6 (entry 1356);
- the landing run, run in commits `2d42ef4c58` to `a0aa2d0ac9` and verified at the objects (entry 1357);
- what comes next, put to the user on the rewritten surface
  `ratification_surfaces/cowork_next_work_after_l3_cycle_surface_rewrite_2026_11_30.md` and ruled **"A"**: the
  voice-leading axis next, the coherence review after it (Ruling 1 of
  `records/cowork/rulings/cowork_rulings_2026_11_30_next_work_sitting.md`; entry 1359).

**Done since, the same way** (rewritten 2026-12-02 by the sitting booted on entry 1418, under §1 item 3 and the user's
rule of 2026-09-22; the progress notes of entries 1360 to 1417 stand in this file's blob `4b6a3ae150…` in commit
`9a3a154692`, and entry 1418's note is in entry 1418 §2 and §3; the standing rules of the user's that this sitting
found in those notes are now pointers in §2, items 18 to 21, and his rulings on content are on the lines below
with their entries) [checked at that blob]:
- the axis slice's test and population ruled "1a" and "2c", after the withheld-documents question was settled (entries
  1360 and 1361);
- the targeted search, and the papers downloaded by the user into `docs/research_papers/` (entries 1362 and 1363);
- the slice derivation `cowork_axis_slice_derivation_2026_12_01.md` (repository root) written, checked as a whole, and
  the slice of 47 papers put to the user by name (entries 1364 to 1375);
- the reading of the slice in `reading_pass/axis_slice_reading_progress.md`, re-ordered by importance after the overlap
  check `reading_pass/axis_slice_compilation_overlap.md`, ten rows judged CENTRAL, and closed for the axis by the user's
  ruling "c" on the stopping rule (entries 1376 to 1403);
- the axis specification's route ruled "B" and "b" (entry 1404; §2 item 21);
- the axis draft `cowork_derived_specification_voice_leading_axis_2026_12_02.md` (repository root): its shape and the
  consume-line ruling "A" (entry 1405); the accepted melodic phrase, derived, compared and ruled "D" (entries 1406 and
  1407); the stock outer-voice patterns, derived, compared and ruled "A" (entries 1408 and 1409); part-writing and chord
  voicing, derived as bounded gaps, compared and ratified "yes" (entry 1410, the sitting after it, and entry 1411);
- the work after the axis draft ruled "B" at 12:09 (entry 1412); the owed edit list's wordings ratified "yes" and the
  edit list written (entry 1413) and checked with the landing instruction (entries 1414 and 1415); the landing run, the
  repair and the applier run, each verified at its commits and report, `origin/master` at `9a3a154692` (entries 1416 to
  1418);
- the user's word that the external research is finished (15:15), and the comparison's procedure ruled "A" (15:30) with
  the research made this project's (entry 1418; §2 item 17);
- this section rewritten to the form §1 item 3 requires (the sitting booted on entry 1418);
- step 1 (a): the five interface questions answered against our specifications, documentation only, no decision put
  (`cowork_interface_questions_answers_2026_12_02.md` at the repository root; entry 1420);
- step 1 (b): P-X0 and P-A0 compared with our L2, each term sorted as same, design difference or empirical, items 2c
  and 4b taken up, a pointer list of measurement-design inputs made; documentation only, no decision put
  (`cowork_research_methods_comparison_l2_2026_12_02.md` at the repository root; entry 1421);
- the user's rulings on parallel inference paths, on placing everything the research offers and on retirement by
  measurement, recorded (`records/cowork/rulings/cowork_rulings_2026_12_02_parallel_paths_sitting.md`); the placement
  procedure written (`cowork_research_placement_procedure_2026_12_02.md`, repository root); the comparison file's
  verdicts corrected to "our current method rules otherwise" (entry 1421);
- the placement procedure's step 1: no version control found in `C:\s\ms-antigravity`; the user ruled "C", the
  research its own private GitHub repository `slimvince/ms-antigravity` with the papers included, and its Claude Code
  instruction `records/cc/instructions/cc_instruction_research_repository_2026_12_02.md` written, not yet checked or
  run; the procedure's §5 questions 1 and 2 ruled "A" and "4"
  (`records/cowork/rulings/cowork_rulings_2026_12_02_research_protection_sitting.md`; entry 1422).
- the research-repository instruction checked, corrected twice (the second time after its first run stopped at the
  shell guard), handed over, run and verified: `C:\s\ms-antigravity` is a git repository on `main` at
  `8ce517e56fa6b87f7151c21d50586b6301d78eec`, 1,259 files tracked, `temp_pdfs/large_dump.txt` left out, pushed to
  `slimvince/ms-antigravity`; the placement procedure's §5 questions 3, 4 and 5 ruled "yes"
  (`records/cowork/rulings/cowork_rulings_2026_12_02_principle_six_sitting.md`, Rulings 4 to 6; entry 1423).
- the admission statement's home established (`FRAMEWORK.md`, a new §8.7), its wording with Ruling 3's two rules,
  Ruling 4's sentence, C-4 and §7 brought into line, the four L2 notes and the pointer at #6 in `CLAUDE.md` ratified
  "approved", and the three amendment notes "yes"
  (`records/cowork/rulings/cowork_rulings_2026_12_02_admission_statement_sitting.md`, Rulings 7 and 8); the edit list
  `records/cowork/edit_lists/edit_list_admission_statement_2026_12_02.md` written, not yet checked (entry 1424).
- the lighter applier instruction's correction of entry 1418 checked and corrected again, its §2 item 3 now giving the
  route step by step, and the same route added to the landing instruction's §2; the admission-statement edit list
  checked, no correction (entry 1425).
- entry 1425's two corrections checked by a sitting that made neither, no correction (entry 1426).
- the landing run handed over by entry 1426 stopped at its §1 check 4 before landing anything, on the untracked
  research-repository instruction, and committed only its report (`ac7d32ee4f`, verified at the objects); the landing
  instruction corrected to take that instruction and its two reports (entry 1427).
- entry 1427's correction to the landing instruction checked by a sitting that made no part of it, no correction
  (entry 1428).
- the landing run (`18d87997ce` to `f16ecec683`, which also took the files written since `9a3a154692`) and the applier
  run on the admission-statement edit list (`163c5d3982` to `5c5ec2588c`) verified at the objects; the application left
  six derived files out of date, not committed (entry 1429).
- the regeneration dispatch for those six written, a new instruction
  (`records/cc/instructions/cc_instruction_regeneration_after_admission_statement_2026_12_02.md`), not yet checked
  (entry 1430).
- the regeneration dispatch checked by a sitting that wrote no part of it, no correction, and handed to the user for
  Claude Code (entry 1431).
- the regeneration run (`a6826368d5` landing, `aece897ab3` the six files regenerated, `3a57bf4cfd` report) verified at
  the objects; its end-state guard run found `gen_period_stratum_split.py` newly failing, not committed, the cause
  established (entry 1432).
- the placement procedure's step 2, the ledger, first batch: `reading_pass/research_ledger.md`, generated by
  `reading_pass/tools/gen_research_ledger.py` from the method map, the component registry, the internal atom index and
  the 34 seed rows; 95 entries, all not yet sorted; not yet in git (entry 1433).
- the ledger's second and third batches: the identifier families the first batch listed, the corpus candidate
  register, the research inventory's one own proposal and the eight P-X0 owner decisions; 163 entries, all not yet
  sorted, none undefined; not yet in git (entry 1434).
- the sorting's reading, procedure, model and ambition put to the user and ruled "C", "C" and "B" (§2 item 25; entry
  1435).
- the specification index tool `reading_pass/tools/gen_spec_index.py` written and checked against hand counts, and the
  sorting's first batch, the seed rows T1 to T34, in `reading_pass/research_sorting.md`; 34 of 163 entries sorted; not
  yet in git (entry 1435).
- the ledger script's coverage section (Ruling 2): the research repository's tracked files read from its git index,
  papers set aside, the rest marked indexed, sorted or not yet covered; and the sorting's second batch, the method
  map's 17 methods; 51 of 163 entries sorted; not yet in git (entry 1436).
- the sorting's third and fourth batches, the component registry's 21 building blocks and the internal atom index's
  23 parts; 95 of 163 entries sorted; not yet in git (entry 1437).
- the sorting's fifth batch, the protocol's 8 strata and 8 comparisons; 111 of 163 entries sorted; not yet in git
  (entry 1438).
- the sorting's sixth and seventh batches, the corpus register's 29 entries (read with the reconciliation file) and
  the 5 blind spots; 145 of 163 entries sorted; not yet in git (entry 1439).
- the user's three ideas of 2026-12-03 recorded
  (`records/cowork/rulings/cowork_rulings_2026_12_03_research_check_and_build_order_sitting.md`), and the Codex
  instruction for the survey of the uncovered research files written and checked
  (`reading_pass/external_drafts/codex_instruction_research_file_survey_2026_12_03.md`); not yet in git (entry 1440).
- Codex's survey and sorting check, run by the user, checked at the files: both complete; the survey's sampled rows and
  all 45 "full text of a paper" rows hold, and 48 listed files are papers' texts; of the 24 disagreements, 19 hold and
  5 do not (`reading_pass/codex_research_file_survey_check_2026_12_03.md`); the papers rule needs no ruling, a batch
  says what those files are; not yet in git (entry 1441).
- the sorting's eighth batch: the 48 papers' texts the check found (41 distinct papers or theses), each named as a
  paper's text that carries no entry, under three headings, one per folder; the ledger regenerated, 49 research files
  sorted and 507 not yet covered; and a Codex instruction for drafts of the 18 entries not yet sorted and of 14 of the
  19 corrections, written and checked (`reading_pass/external_drafts/codex_instruction_sorting_drafts_2026_12_03.md`);
  not yet in git (entry 1442).
- Codex's sorting drafts (run by Sol 6.2, not Astra 6.2) checked mechanically: both "complete" lines present; all 89
  quotations in its two drafts found word for word at the lines they give (24 run on into the following lines); the
  judgments not yet checked; and a second Codex instruction written and checked, for Astra 6.2: an independent review
  of the drafts' judgments, the sources for the five corrections that change a class or a destination gathered without
  deciding them, and a read-only search for every tool that reads the six files regenerated in `aece897ab3`
  (`reading_pass/external_drafts/codex_instruction_review_and_sources_2026_12_03.md`); not yet in git (entry 1443).
- Astra's review-and-sources run finished (the user's word); a third Codex instruction written and checked, for the
  507 research files not yet covered (what each is and what it offers) and draft verdicts for the five unclassified
  guard scripts (`reading_pass/external_drafts/codex_instruction_file_batches_and_guard_verdicts_2026_12_03.md`); not
  yet in git (entry 1443 §5).
- Sol's third run finished: 507 files drafted, 357 new items among 180 files, five guard verdicts all `POINT`, none
  checked; a fourth Codex instruction written and checked, for Astra 6.2: a review of every new-item draft merged into
  one list of distinct new items, a review of the files called records and covered, and the papers' own passages for
  the ledger entries that rest on a named paper
  (`reading_pass/external_drafts/codex_instruction_review_new_items_and_paper_passages_2026_12_04.md`); not yet in git
  (entry 1443 §6).
- all four Codex outputs found complete (the file batches run by Sol 6.2, not Astra 6.2); every quotation in the second,
  third and fourth outputs found in the file it cites (1,819 anchored: 1,812 at the cited lines, 5 a few lines off,
  2 with a wrong line number, none missing), the fourth output's counts reconciled, no judgment checked; and, on the
  user's request, the academia export placed in the research repository (53 new PDFs in `external_documents/`, 20
  already there, its reports in `academia_chat_2026_12_04/` with `PDF_LOCATIONS.tsv`); not yet in git (entry 1444).
- the first Codex output's judgments checked at their sources, Astra's 11 disputed lines first: of the 26 batch
  lines 15 hold as drafted, 6 hold with a destination added or a conflict flagged, 5 change; of Astra's disputes 5 hold
  and 6 do not; all 14 corrections hold; OD-3a found to conflict with seed row T27 (a)
  (`reading_pass/codex_sorting_drafts_judgment_check_2026_12_05.md`); not yet in git (entry 1445).
- the sorting finished: the five corrections that change a class or a destination settled from the record, no choice
  remaining for the user, and T27 (a) and OD-3a found both to stand; the 19 corrections landed in
  `reading_pass/research_sorting.md` with their former wordings; the 18 entries landed as Batches 9 to 11, so 163 of 163
  ledger entries are sorted; the ledger regenerated and proved; not yet in git (entry 1446).
- the readers of the six files regenerated in `aece897ab3` checked at the code, the user's ruling "B" on how: all 22 of
  Codex's routes hold; only `gen_period_stratum_split.py` and `gen_per_session_reading.py` move on a byte rewrite
  alone; none of the 13 failing guards is a listed reader
  (`reading_pass/codex_readers_of_six_files_check_2026_12_05.md`); not yet in git (entry 1447).
- the check of the third and fourth Codex outputs ruled "B" (§2 item 27); the ledger script given its source 12 for
  new items, checked against its former output and five refusals; the sorting's twelfth batch, group 5's 38 files with
  new items N-104 and N-216; 165 entries, 88 research files sorted, 468 not yet covered; not yet in git (entry 1448).
- group 1 part 1 of Codex's draft batches split for capacity; its first six files landed as the sorting's Batch 13,
  part 1, with twelve new items and five items set aside as restating our own record; 177 entries, 94 research files
  sorted, 462 not yet covered; not yet in git (entry 1449).
- files 7 to 12 of that draft batch landed as the sorting's Batch 13, part 2, with eleven new items and N-125 set
  aside as carried by P-N0's row; 188 entries, 100 research files sorted, 456 not yet covered; not yet in git (entry
  1450).
- files 13 to 21 of that draft batch landed as the sorting's Batch 13, part 3, with six new items, three records
  checked by tool and sample, no offer found; 194 entries, 109 research files sorted, 447 not yet covered; not yet in git (entry
  1451).
- files 22 to 28 of that draft batch landed as the sorting's Batch 13, part 4, with ten new items, no records in the
  part; 204 entries, 116 research files sorted, 440 not yet covered; not yet in git (entry 1452).
- files 29 to 33 of that draft batch, the five P-X0 specification drafts, landed as the sorting's Batch 13, part 5,
  with one new item (N-142), four records checked by tool and sample, no offer found; 205 entries, 121 research files
  sorted, 435 not yet covered; not yet in git (entry 1453).
- files 34 to 37 of that draft batch (selection equivalence, shared evidence, source coverage ledger, tonal context)
  landed as the sorting's Batch 13, part 6, with nine new items and N-144 set aside as C7's own required case; 214
  entries, 125 research files sorted, 431 not yet covered; not yet in git (entry 1454).
- files 38 to 40 of that draft batch (the paper-folder coverage record, the paper intake, the roadmap) landed as the
  sorting's Batch 13, part 7, with five new items (N-149 to N-153), the intake's draft 6 found to be N-119 taken wider,
  two records checked by tool and sample, no offer found; all 40 files of group 1 part 1 sorted; 219 entries, 128
  research files sorted, 428 not yet covered; not yet in git (entry 1455).
- files 1 to 7 of Codex's draft batch "group 1, part 2" (the software registry and five of the research's owner
  rulings; the historical L2 blueprint, sorted in Batch 11, not named again) landed as the sorting's Batch 14, first
  part, with four new items (N-28, N-154, N-155, N-156), the registry's agreement figures found contradicted by our
  own record and not entered; 223 entries, 134 research files sorted, 422 not yet covered; not yet in git (entry
  1456).
- files 8 to 18 of that draft batch (the triage log of 14 November, the nine reference lists under `scratch/`,
  `topics.txt`), all records by both models, landed as the sorting's Batch 14, second part, with no new item and no
  offer found; all of group 1 sorted; 223 entries, 145 research files sorted, 411 not yet covered; not yet in git
  (entry 1457).
- the five guard verdicts ruled, after their standing reads were ruled "A": `gen_l0_l1_outgoing_population.py`,
  `gen_l2_withheld_documents.py`, `gen_l3_outgoing_population.py` and `gen_per_session_reading.py` point-in-time;
  `gen_withheld_family_reading.py` pinned, and live
  (`records/cowork/rulings/cowork_rulings_2026_12_05_guard_verdicts_sitting.md`); not yet in git (entry 1458).
- files 1 to 8 of Codex's draft batch "group 2, part 1" (seven reviews of the research's own drafts, checked by tool
  and a declared sample, no offer found; Astra's corpus-discovery review) landed as the sorting's Batch 15, first part,
  with four new items (N-157 to N-160), all leads for measurement; 227 entries, 153 research files sorted, 403 not yet
  covered; not yet in git (entry 1459).
- files 9 to 13 of that draft batch (the audit reports 013, 052, 057, 058 and 059) landed as the sorting's Batch 15,
  second part, with seven new items (N-3, N-11, N-12, N-29 to N-32), the drafts of 057 and 059 found to be details of
  entries already sorted; 234 entries, 158 research files sorted, 398 not yet covered; not yet in git (entry 1460).
- files 14 to 19 of that draft batch (the audit reports 060 to 065) landed as the sorting's Batch 15, third part, with
  eleven new items (N-13, N-14, N-33 to N-41), six drafts found to be details of entries already sorted, of N-35 and N-36, or of N-146,
  and the section named for two design points in N-3's and N-11's rows corrected (§5's L0 block, not §2); 245
  entries, 164 research files sorted, 392 not yet covered; not yet in git (entry 1461).
- files 20 to 40 of that draft batch (the audit of the research map against our principles, eighteen other records
  checked by tool and a declared sample, the corpus handoff, the design review of P-B0 and P-J0) landed as the
  sorting's Batch 15, fourth part, with four new items (N-42, N-43, N-44, N-161), the offer Astra found in the
  principles audit found to restate our own Ruling 6 of 2026-10-07, three drafts found to be details of NC-08, NC-04
  and P-J0; all of "group 2, part 1" sorted; 249 entries, 185 research files sorted, 371 not yet covered; not yet in
  git (entry 1462).
- files 1 to 6 of Codex's draft batch "group 2, part 2" (the held-corpus manifest audit, the L2–L3 deference
  challenge, the map-language audit, the non-music transfer search, the invented-passage comparison, the P-B0 gap
  search) landed as the sorting's Batch 16, first part, with six new items (N-45 to N-48, N-162, N-163), the two offers
  Astra found in records found already carried (T33 and P-J0; N-23), the transfer search's draft 2 found a detail of
  L2-19a/b and P-H0; 255 entries, 191 research files sorted, 365 not yet covered; not yet in git (entry 1463).
- files 7 to 13 of that draft batch (the grammar, joint and meter–harmony feasibility audits, the P-N0/P-H0 gate
  reviews and the portfolio queue, both records, the priority held-corpus audit, the progression-knowledge comparison)
  landed as the sorting's Batch 16, second and third parts, with ten new items (N-49, N-164 to N-169, N-4, N-50,
  N-51), two drafts merged into N-137 and N-154, two found details of P-J0 and of T10/T11, the offer Astra found in the
  gate reviews found already stated by P-H0's own configuration and our L2-S23, and the held-corpus audit found to
  inspect corpora this project already holds; 265 entries, 198 research files sorted, 358 not yet covered; not yet in
  git (entry 1464).
- files 14 to 29 of that draft batch (six records from the transfer read to the handoff, the targeted corpus gap
  search, the wider decision-preservation audit, the seven worked voice-link checks and the cadential comparison)
  landed as the sorting's Batch 16, fourth and fifth parts, with eight new items (N-115, N-170 to N-176), two drafts
  merged into N-146 and N-127, the Dilemmadata draft a detail of its row, all fourteen covered corpus matches holding,
  and the two offers Astra found (the route conformance standard, the handoff's first comparison) found to be how
  our record is kept and our procedure's own first step; 273 entries, 214 research files sorted, 342 not yet covered;
  not yet in git (entry 1465).
- files 30 to 40 of that draft batch (the three P-X0 decision surfaces, the QA review of audit 066, the execution plan,
  the two intake files, the two second opinions on thematic parallelism and on scoped joint inference, the P-X0 second
  opinion, the P-B0 first-pass findings) landed as the sorting's Batch 16, sixth and seventh parts, with five new items
  (N-15, N-52, N-53, N-54, N-177), two drafts merged into N-7 and N-8, one found a detail of N-115 and L2-04 (a), all
  three covered matches holding, and the nine records' offers found to be decisions and work already sorted; all 40
  files of "group 2, part 2" sorted; 278 entries, 225 research files sorted, 331 not yet covered; not yet in git
  (entry 1466).
- the twelve run logs of Codex's draft batch "group 2, part 3" (the research's session logs of 22, 27 and 30
  October), records by both models, read whole and landed as the sorting's Batch 17, with no new item and no offer
  found; all of group 2 sorted; 278 entries, 237 research files sorted, 319 not yet covered; not yet in git (entry
  1467).
- files 1 to 6 of Codex's draft batch "group 3, part 1" (the audit reports 001 to 006) landed as the sorting's
  Batch 18, first part, with four new items (N-178, N-179, N-55, N-56), the two drafts of 001 found to measure the
  rival method's own settings, N-55 and N-56 found to be shapes our L2-S16 and L2-S23 already rule otherwise, all
  eight covered matches holding, and the sorting's stale count line fixed; 282 entries, 243 research files sorted,
  313 not yet covered; not yet in git (entry 1468).
- files 7 to 12 of that draft batch (the audit reports 007 to 012) landed as the sorting's Batch 18, second part,
  with three new items (N-180, N-181, N-182), two drafts found to merge into N-127 and N-154, all four covered matches
  holding as readings (L2-04's against its row (a)), and 007's grammar result found not to meet DP-O's falsifier;
  285 entries, 249 research files sorted, 307 not yet covered; not yet in git (entry 1469).
- files 13 to 18 of that draft batch (the audit reports 014 to 019) landed as the sorting's Batch 18, third part,
  with seven new items (N-5, N-57, N-58, N-59, N-60, N-183, N-184), 018's draft 2 a detail of N-150, 014's draft 2 a
  detail of L2-21, 017's draft 1 found not an offer, all four covered matches holding as readings, and what 018 and
  019 offer found already in our L2 piece by piece, their shape of deciding tonality apart from the chord being the
  one `FRAMEWORK.md` §S4 (b) excludes; 292 entries, 255 research files sorted, 301 not yet covered; not yet in git
  (entry 1470).
- files 19 to 24 of that draft batch (the audit reports 020 to 025) landed as the sorting's Batch 18, fourth part,
  with eight new items (N-16, N-61, N-62, N-63, N-109, N-185, N-186, N-187), 024's draft 3 a detail of N-185, 020's
  two drafts details of T28 and T6, all seven covered matches holding as readings, and two wordings of ours found
  wider than the papers they cite (the Owed item below); 300 entries, 261 research files sorted, 295 not yet
  covered; not yet in git (entry 1471).
- files 25 to 31 of that draft batch (the audit reports 027, 028 and 030 to 034) landed as the sorting's Batch 18,
  fifth part, with one new item (N-110), all seven read whole, both covered matches holding, and three more
  wordings of ours found not to match the papers they cite (the Owed item below); 301 entries, 268
  research files sorted, 288 not yet covered; not yet in git (entry 1472).
- files 32 to 36 of that draft batch (the audit reports 036, 038, 039, 041 and 042) landed as the sorting's Batch 18,
  sixth part, with three new items (N-64, N-188, N-65), all five read whole, T32's covered match holding and T17's
  not holding as a match, and DP-O's three claims about Tsushima and others checked at the paper, one found wider
  than it (the Owed item below); 304 entries, 273 research files sorted, 283 not yet covered; not yet in git (entry
  1473).
- files 37 to 40 of that draft batch (the audit reports 043, 044, 045 and 047) landed as the sorting's Batch 18,
  seventh part, with three new items (N-189, N-190, N-66), all four read whole, T1's and T15's covered matches holding
  as readings, T17's two not holding as matches by the sixth part's test, 047 found not to match its paper in several
  places, and that draft batch thereby sorted in all its 40 files; 307 entries, 277 research files sorted, 279 not yet
  covered; not yet in git (entry 1474).
- files 1 to 4 of Codex's draft batch "group 3, part 2" (the audit reports 066 and 067, the Harana comparison, the
  Beethoven form check) landed as the sorting's Batch 19, first part, with four new items (N-67, N-68, N-191, N-192),
  two drafts merged into N-133 and N-128, all eight covered matches holding (P-B0's as a reading), the BTC and frog
  papers read at the places the batch rests on, and the sorting's stale count line fixed; 311 entries, 281 research
  files sorted, 275 not yet covered; not yet in git (entry 1475).
- files 5 to 8 of that draft batch (the four worked checks: BWV 846's re-entry, Kosar's phrase closure, melodic phrase
  boundaries in one harmony, BWV 1007's proto-voice line) landed as the sorting's Batch 19, second part, with three new
  items (N-193, N-69, N-194), the Kosar check's draft 1 found to be N-19, landed in Batch 13's second part, all four
  covered matches holding, the two voice checks found to test what our axis declines to do (shape statement 3), and
  the melodic one found to be our axis's shape statement 4; 314 entries, 285 research files sorted, 271 not yet
  covered; not yet in git (entry 1476).
- files 9 to 15 of that draft batch (seven cross-checks of papers: Bharucha's MUSACT, Bharucha and Stoeckig, Bigand
  and Parncutt, Bigand and Pineau, Bigand's tension study, Bonafonte, Castellano and others) landed as the sorting's
  Batch 19, third part, with three new items (N-70, N-71, N-72), files 11 and 12 the first checked under the lighter
  treatment of 17:55, Codex's label holding for both, T5's four covered matches holding as readings and T32's not
  holding as a match, N-71 found to be the limit on masses L2-S36 already records as unsettled; 317 entries, 292
  research files sorted, 264 not yet covered; not yet in git (entry 1477).
- files 16 to 21 of that draft batch (six cross-checks of papers: Finkensiep's proto-voices, Harasim and others'
  rhythm grammar, Karystinaios and others' voice links, Madsen and Widmer, Nápoles López and others, Pauwels) landed as
  the sorting's Batch 19, fourth part, with four new items (N-73, N-74, N-75, N-195), N-73 and N-75 found to be voice
  sources for the methods that infer voices, which ours rules otherwise, N-195's Haydn case traced at the paper, files
  19 and 20 checked under the lighter treatment, Codex's label holding for 19 and not for 20 (a detail of N-154), all
  six covered matches holding (five as readings); 321 entries, 298 research files sorted, 258 not yet covered; not yet
  in git (entry 1478).
- files 22 to 28 of that draft batch (seven cross-checks of papers: PRIMA and Jiang and others' meter proposals,
  Rabinovitch, Sapp, Shmulevich and Yli-Harja, Temperley 1997, Tillmann's two studies) landed as the sorting's Batch
  19, fifth part, with five new items (N-76, N-77, N-78, N-79, N-80), N-76 found ruled otherwise by our read meter,
  N-77 a building block for levels above the bar, N-78 candidate arms for OQ-L2-3, N-79 and N-80 Confirmations, file
  27 checked under the lighter treatment and sent back to close reading (Codex's label not holding; no item), all
  eight covered matches holding (four as readings); 326 entries, 305 research files sorted, 251 not yet covered; not
  yet in git (entry 1479).
- files 29 to 34 of that draft batch (six cross-checks of papers: Uehara's mode recognition and neural HSMM, Uehara
  and Tojo's hierarchical HSMM and note-level graph network, White, Willingham) landed as the sorting's Batch 19,
  sixth part, with one new item (N-81), found met in ours by having no chord reduction and a requirement on any
  parallel method that reduces, file 32's draft found to be N-23, files 31 and 34 checked under the lighter treatment
  and sent back to close reading (Codex's label not holding for either: a detail of P-H0, a bound on "#154
  Willingham"), all three covered matches holding (L2-19a's as a reading); 327 entries, 311 research files sorted,
  245 not yet covered; not yet in git (entry 1480).
- files 35 and 36 of that draft batch (the research's readings of de la Motte's *Armonía* on chords a third apart and
  of Igoa's functional harmony) landed as the sorting's Batch 19, seventh part, with one new item (N-108), found to
  be one tradition's function-label convention, a candidate for DP-O beside T29 (c), not a rival reading in ours;
  the other three drafts details of L2-12a, T10 and T24, as Astra has them; covered matches PM-05 holding and L2-07
  holding as a reading; 328 entries, 313 research files sorted, 243 not yet covered; not yet in git (entry 1481).
- files 37 to 40 of that draft batch (the research's second-pass extracts of Temperley 1997 and of three Uehara
  papers) landed as the sorting's Batch 19, eighth part, and the one file of Codex's "group 3, part 3" (the
  second-pass extract of Uehara and Tojo's note-level graph network) as Batch 20, with no new item: P-T0's covered
  match holding; files 38 to 40 and part 3's file checked under the lighter treatment and sent back to close
  reading, each naming a ledger entry at its line 1 (Codex's label not holding for any: details of P-H0, of P-B0 and P-H0, and of N-23);
  328 entries, 318 research files sorted, 238 not yet covered; not yet in git (entry 1482).
- **Group 4, part 1, files 1 to 4** (four audit reports: Wu, Nakamura and Yoshii; McLeod and others; BACHI;
  Kantarelis and others) landed as the sorting's Batch 21, first part, with four new items (N-196, N-197, N-82,
  N-198); the full-path search found that none of the 20 no-offer files of the draft batch is named on any line of Astra's list; file 4
  sent back to close reading under the lighter treatment (a detail of N-26, Codex's label not holding); L2-05's covered
  match holding; 332 entries, 322 research files sorted, 234 not yet covered; not yet in git (entry 1483).
- **Group 4, part 1, files 5 to 8** (four audit reports: Mauch and Dixon; Chew; Eerola and Schutz; BACHI's
  second audit) landed as the sorting's Batch 21, second part, with two new items (N-83, N-84); T4 and T15 holding
  as readings for file 5, L2-03 holding only as a match of role for file 6, file 8 Astra's second draft of N-82;
  334 entries, 326 research files sorted, 230 not yet covered; not yet in git (entry 1484).
- **Group 4, part 1, files 9 and 10** (two audit reports: Hamanaka, Hirata and Tojo; Cambouropoulos) landed as the
  sorting's Batch 21, third part, with one new item (N-85); file 9's other draft merged into N-53, file 10's four
  drafts found to be N-7, N-54, N-11 and a detail of T13 and I-03 (a), BS-3's covered match holding;
  335 entries, 328 research files sorted, 228 not yet covered; not yet in git (entry 1485).
- **Group 4, part 1, files 11 to 16** (six short assessments, DEC01-01 to DEC01-06: VOISE; texture in symbolic data;
  voice separation in MIDI; multi-strategy melodic segmentation; texture in Renaissance music; Harmonia) landed as the
  sorting's Batch 21, fourth part, with one new item (N-86, a Confirmation beside the axis's MP-3); files 11, 12, 13,
  15 and 16 checked under the lighter treatment and sent back to close reading, each naming ledger entries of the
  research's component registry at its line 7 (Codex's label not holding for any: each bears on L2-11, L2-17, L2-18 or
  L2-20 and adds nothing); 336 entries, 334 research files sorted, 222 not yet covered; not yet in git (entry 1486).
- **Group 4, part 1, files 17 to 22** (six short assessments: Korzeniowski and Widmer 2017; Simonetta and others'
  melody line identification; Kitahara and others' chord voicing; Gray and Bunescu's voice separation; Rodríguez López
  and Volk's segmentation survey; Giraud and others' fugue analysis) landed as the sorting's Batch 21, fifth part, with
  one new item (N-87, an alternative path or building block beside the axis's Shape statement 8); file 17's covered
  matches L2-19a and T17 holding, its point N-57's; files 19 to 22 checked under the lighter treatment and sent back to
  close reading (Codex's label not holding for any, each adding nothing); 337 entries, 340 research files sorted, 216
  not yet covered; not yet in git (entry 1487).
- **Group 4, part 1, files 23 to 25** (three short readings: Le and others' orchestral texture corpus; Maccarini's
  orchestration thesis; Albrecht and Shanahan on the minor mode) landed as the sorting's Batch 21, sixth part, with two
  new items (N-199, the corpus as a measurement input beside Voicing statement VC-2 (c) and Shape statement 8, with no
  consumer at the baseline; N-200, an overlap check before both collections are counted, a condition on N-199's use);
  file 25's draft a detail of L2-09a, already held by FRAMEWORK §8.7 and L2-S22; 339 entries, 343 research files
  sorted, 213 not yet covered; not yet in git (entry 1488).
- **Group 4, part 1, files 26 to 28** (three short readings: Le, Bigo and Keller on byte-pair encoding for phrase
  segmentation; Anzuoni and others on chord embeddings; Bassan and others on melodic prediction errors) landed as the
  sorting's Batch 21, seventh part, with three new items (N-201, a token method's boundaries mapped back to note times
  before comparison, and N-202, a stability check on learned chord-embedding distances, both measurement inputs with no
  consumer at the baseline; N-88, melodic surprise proposing a boundary without forcing a change of harmony, a
  Confirmation beside the axis's MP-4 (i)); 342 entries, 346 research files sorted, 210 not yet covered; not yet in git
  (entry 1489).
- **Group 4, part 1, files 29 to 40** (twelve short readings, closing Codex's draft batch "group 4, part 1") landed
  as the sorting's Batch 21, eighth part, with one new item (N-89, the proposed key, the inferred function and the
  position relative to a cadence kept apart, a Confirmation beside L3-S10 and L3-S12, with L2-S20); file 36's draft
  a detail of L2-12a and L2-12b; six of the ten files labelled "none" sent back to close reading, nothing new in
  them; 343 entries, 358 research files sorted, 198 not yet covered; not yet in git (entry 1490).
- **Group 4, part 2, files 1 to 12** (twelve short readings, from Carsault, Nika and Esling to de Haas, Rohrmeier,
  Veltkamp and Wiering) landed as the sorting's Batch 22, first part, with one new item (N-111, the melody's final and
  its grouping units as evidence for a mode, a New question beside L2-S6's named modal increment); file 1's draft a
  detail of L2-12b; file 11's draft N-81's, already sorted; Codex's covered matches T5, L2-19a, T17 and T29 holding;
  one of the five files labelled "none" (file 9) sent back to close reading, nothing new in it; 344 entries, 370
  research files sorted, 186 not yet covered; not yet in git (entry 1491).
- **Group 4, part 2, files 13 to 20** (eight short readings, from de Haas, Veltkamp and Wiering to Deng and Kwok)
  landed as the sorting's Batch 22, second part, with three new items (N-90, a description of how retained readings
  relate by their tonal distance, a New question beside L2-S41; N-91, section evidence from repetition under each
  harmonic reading, a Confirmation beside L3-S35 and a New question beside L3-S23; N-203, root, extension and bass
  errors counted apart, a measurement input); file 20's draft N-151's, already sorted; Codex's covered match L2-15
  holding; one of the three files labelled "none" (file 15) sent back to close reading, nothing new in it; 347
  entries, 378 research files sorted, 178 not yet covered; not yet in git (entry 1492).
- **Group 4, part 2, files 21 to 29** (nine short readings, from Dong and others' MusPy to Foscarin and others)
  landed as the sorting's Batch 22, third part, with three new items (N-92, phrase-final evidence kept apart from
  chord changes, a Confirmation beside L3-S8 and a rival beside MP-4 (iii) of the voice-leading axis; N-93, a
  dependency-arc tree predicted under each rival reading, a candidate answer to DP-O with N-105; N-204, a tension
  feature tested with and without transpositional equivalence, a measurement input beside L2-S34); file 27's draft a
  detail of N-73; Codex's covered match T5 holding at file 23 and not at file 25; two of the four files labelled
  "none" (files 26 and 28) sent back to close reading, file 26 carrying one point no entry carries (a textural break
  as section-boundary evidence), not landed for want of an identifier and put to the user (entry 1493 §3); 350
  entries, 387 research files sorted, 169 not yet covered; not yet in git (entry 1493).
- **Group 4, part 2, file 30** (the research's first-pass extract of Ganc's 2026 article on functional harmony in
  popular music) landed as the sorting's Batch 22, fourth part, with two new items, both outside our layers (N-218, a
  view of the decided readings in Berklee-derived terms; N-219, a tonal and reharmonisation map that reads the decided
  readings and feeds nothing back); Codex's covered match L2-12a holding; 352 entries, 388 research files sorted, 168
  not yet covered; not yet in git (entry 1494). File 26's point (a textural break as section-boundary evidence) was
  put to the user as a decision surface, the question not yet asked (entry 1494 §3).
- **Group 4, part 2, files 31 to 40** (ten short readings, from Gao and others to Harasim, O'Donnell and Rohrmeier)
  landed as the sorting's Batch 22, fifth part, with two new items (N-94, the musical reason for a partial match
  between two readings kept visible, a Confirmation beside L2-S41 and L2-S45 and a measurement input with N-203;
  N-205, supplied chord and key boundaries moved early and late, a measurement input with N-177 and N-192); Codex's
  covered match T8 not holding at file 36, L2-10 holding as the research's pointer and L2-08 and L2-09 not at file 39,
  L2-14 and L2-18 holding at file 40; three of the six files labelled "none" (files 31, 32 and 35) sent back to close
  reading, nothing landed from them; Codex's draft batch "group 4, part 2" done; 354 entries, 398 research files
  sorted, 158 not yet covered; not yet in git (the sitting booted on entry 1494). The surface on file 26's point was
  re-presented to the user by that sitting; the question not yet asked.
- **File 26's point landed as N-220** on the user's ruling "A" of 2026-12-05, 21:22 (Ruling 1 of
  `records/cowork/rulings/cowork_rulings_2026_12_05_file_26_point_sitting.md`): a textural break, and a change of
  texture after it, weighed as evidence that a phrase end is also a section end, a New question beside L3-S23, with
  shape statement 8 of the voice-leading axis; Batch 22's sixth part; the ledger script's header sentence on the
  N-numbering amended, its former wording kept; 355 entries; not yet in git (the sitting booted on entry 1494).
- **Group 4, part 3, files 1 to 9** (nine short readings, from Harte, Sandler, Abdallah and Gómez to Huang and Yang)
  landed as the sorting's Batch 23, first part, with no new item (Astra's list names none of the nine); Codex's
  covered matches L2-12b holding at file 1, "Beethoven form annotation check" holding as the research's pointer at
  file 3, T28 not holding at file 5; three of the six files labelled "none" (files 6, 7 and 9) sent back to close
  reading, nothing landed from them; 355 entries, 407 research files sorted, 149 not yet covered; not yet in git
  (the sitting booted on entry 1495).
- **Group 4, part 3, file 10** (the research's reading of Igoa's *Análisis musical I*) landed as the sorting's Batch
  23, second part, with one new item, N-95 (in an enharmonic pivot, the sounding pitches, the notated spelling, the
  reading in each region and the available resolution kept apart; a Candidate answer to OQ-L2-17); Codex's covered
  matches PM-05, T5 and P-J0 holding, L2-07 holding at line 29 and not at the line Codex cites; Astra's drafts 1 and 2
  details of T10, T11 and L2-12a; 356 entries, 408 research files sorted, 148 not yet covered; not yet in git (the
  sitting booted on entry 1496).
- **Group 4, part 3, files 11 to 18** (the research's reading of Igoa's studies on chromaticism and tonal dispersion,
  and its seven source notes, inventory 209 to 214 and 310) landed as the sorting's Batch 23, third part, with no new
  item (Astra's list names file 11 once, as a detail of L2-02, and none of the other seven); Codex's covered matches
  S7, L2-12b and Dilemmadata holding, T5 at file 15 and T20 at file 17 not holding; file 14, labelled "none", sent
  back to close reading, nothing landed from it; 356 entries, 416 research files sorted, 140 not yet covered; not yet
  in git (the sitting booted on entry 1497).
- **Group 4, part 3, files 19 to 22** (the research's short readings of Jairazbhoy's *The Rāgs of North Indian
  Music*, Jaques and others' sequence tutor, Javaloy and Valera's RotoGrad, and Jiang and others' hierarchical meter)
  landed as the sorting's Batch 23, fourth part, with one new item, N-112 (what an explicit rāga analysis needs,
  outside our layers; which of its features transfer to the evidence for an admitted mode, a New question beside
  L2-S6's named modal increment, with N-111, N-104 and N-216); Codex's and Astra's placement in the separate workflow
  not holding; Codex's covered matches L2-15 and "PRIMA and Jiang et al. candidate sources" holding at file 22, with
  N-77; files 20 and 21, labelled "none", held under the lighter route; 357 entries, 420 research files sorted, 136
  not yet covered; not yet in git (the sitting booted on entry 1498).
- **Group 4, part 3, files 23 to 27** (the research's readings of Jiang and others' versatile symbolic music
  modelling, Ju's dissertation on ambiguity in chord labelling, and three papers of Ju's programme: figured-bass
  encodings, non-chord-tone identification and chord labelling from figured bass) landed as the sorting's Batch 23,
  fifth part, with two new items from Ju's dissertation: N-206 (which rules a rule-generated reference shares, and
  how many labels each gives, kept apart from analysts' readings), a Measurement input beside L2-S38; and N-96 (a
  reading's successive choices held to one convention), a Confirmation of L2-S35 and L2-S41, Codex's placement in
  the separate workflow not holding; files 23 and 25 details of L2-12b; Codex's covered match T5 not holding at
  files 24, 26 and 27, L2-09 holding at file 24 and L2-12b at file 27; 359 entries, 425 research files sorted, 131
  not yet covered; not yet in git (the sitting booted on entry 1499).
- **Group 4, part 3, files 28 to 33** (the research's readings of Kaneko, Kawakami and Sagayama's functional harmony
  annotation database, three papers of Karystinaios and others (voice separation by link prediction, GraphMuse and
  interactive Roman-numeral analysis), Khadkevich and others' factored language models for chord recognition, and
  Koops and others' data fusion of chord sequences) landed as the sorting's Batch 23, sixth part, with one new item
  from file 28: N-207 (two printed examples of the KS notation as checks that a translation keeps sounding bass,
  root, omitted member, duration and key scope apart), a Measurement input with L2-12b and N-183; Codex's covered
  matches L2-11 (file 29), L2-10 (file 31) and L2-09 (file 33) holding, L2-17 (file 29) and T5 (file 33) not
  holding; supplied analysis at file 31 ruled otherwise by S-2; file 33's caution on shared evidence already
  `FRAMEWORK.md` §8.7's; files 30 and 32, labelled "none", held under the lighter route; 360 entries, 431 research
  files sorted, 125 not yet covered; not yet in git (the sitting booted on entry 1500).
- **Group 4, part 3, files 34 to 40** (the research's readings of Koops and others' chord label personalisation
  (2017 and 2020), annotator subjectivity in popular-music harmony annotations (2019) and thesis on variance in
  harmony (2019), Korzeniowski, Sears and Widmer's language models for chord prediction (2018), Kosar's "But I Don’t
  Hear It That Way!" (2001) and Lahnala and others' chord embeddings (2021)) landed as the sorting's Batch 23, seventh
  part, with no new item; Codex's covered matches L2-10 and L2-09 (file 37), Kosar #155 and T1 (file 39) holding,
  T5 (file 39) not holding, its note on Willingham already in Kosar #155's source; Codex's label "none" not holding
  for files 34, 35, 36 and 38 (L2-10 for file 34; N-186 beside `FRAMEWORK.md` R-1 for file 35; L2-10 and L2-09 for
  file 36; N-57 for file 38) and holding for file 40; group 4, part 3 is now sorted whole; 360 entries, 438 research
  files sorted, 118 not yet covered; not yet in git (the sitting booted on entry 1501).
- **Group 4, part 4, files 1 to 5** (the research's readings of Lazzari and others' pitchclass2vec (2023), Liebel and
  Körner's auxiliary tasks in multitask learning (2018), Cambouropoulos's Local Boundary Detection Model (2001), Long's
  reassessment of the plagal cadence in Byrd and Morley (2022) and Madsen and Widmer's key-finding with interval
  profiles (2007)) landed as the sorting's Batch 24, first part, with two new items: N-208, Long's examples as a
  Measurement input for OQ-L3-14, and N-97, ordered pairs of successive scale degrees within a voice as an Alternative
  path or building block beside L2-S20, carrying Batch 19's detail; file 1 is N-65's second draft, already sorted;
  Codex's label "none" not holding for file 3 (our MP-2 and MP-3 baseline) and holding for file 2; 362 entries, 443
  research files sorted, 113 not yet covered; not yet in git (the sitting booted on entry 1502).
- **Group 4, part 4, files 6 to 15** (the research's readings of Matsunaga and Abe (2005), Mauch and others (2007;
  2015), McFee and Bello (2017), Mearns, Benetos and Dixon (2011), Melkonian and others (2019), Mouton and Pachet
  (1995), Rodríguez López and Volk (2013), Davis (2011) and Carter-Ényì and Rabinovitch (2021)) landed as the
  sorting's Batch 24, second part (files 6 to 10, no new item; Codex's T8 matches for files 9 and 10 not holding) and
  third part (files 11 to 15, two new items: N-113, whether an ending may lead back into the opening, a New question
  beside L2-S18 and L2-S46; N-209, whether the pitch weight of the melodic boundary strength transfers across corpora,
  a Measurement input with MP-2 and L3-S14); 364 entries, 453 research files sorted, 103 not yet covered; not yet in
  git (the sitting booted on entry 1503).
- **Group 4, part 4, files 16 to 25** (the research's readings of Muis and Lu (2016), Murgul and others (2025), Zeng and
  others' MusicBERT (2021), Nápoles López (2017; 2022), Nápoles López, Arthur and Fujinaga (2019), Nápoles López and
  others (2020), Nápoles López and Fujinaga's Harmalysis (2020), Navon and others (2022) and Nikrang, Sears and Widmer
  (2017)) landed as the sorting's Batch 24, fourth part (files 16 to 20, two new items: N-210, positions where neither
  analysis has a label kept out of the agreement count, a Measurement input with L2-S38 and L2-S44; N-98, an
  out-of-vocabulary reading kept unresolved beside a reconstructed one, an Alternative path or building block with
  L2-05 and L2-05b) and fifth part (files 21 to 25, no new item; file 22's draft merged into N-154); 366 entries, 463
  research files sorted, 93 not yet covered; not yet in git (the sitting booted on entry 1504).
- **Group 4, part 4, files 26 to 35** (the research's readings of Noden-Skinner (1984), Paiement, Eck and Bengio
  (2005), Chew and collaborators' Palestrina Pal, Papadopoulos and Peeters (2009), Pardo and Sanghi (2005), Parncutt
  (2024), Pauwels (2016), Pauwels and others (2013; 2019) and Pauwels and Martens (2010)) landed as the sorting's Batch
  24, sixth part (files 26 to 30, two new items: N-211, the opening of Chopin's Mazurka Op. 17 No. 4 with its two
  published readings, a Measurement input with R-1 of `FRAMEWORK.md`; N-99, a melodic alignment that may change parts
  while keeping each matched note's part, an Alternative path or building block beside OQ-L3-5's answer and L3-S23's
  status) and seventh part (files 31 to 35, one new item: N-212, falling-fifth motion of the lowest sounding pitch at
  final cadences counted apart from root motion, a Measurement input with S-45 and L3-S16); 369 entries, 473 research
  files sorted, 83 not yet covered; not yet in git (the sitting booted on entry 1506).
- **Group 4, part 4, files 36 to 40** (the research's readings of Pauwels, Martens and Leman (2011, two papers), Pauws
  (2004), Pearce (2005) and Pearce, Conklin and Wiggins (2005)) landed as the sorting's Batch 24, eighth part, the last
  of that draft batch (no new item; file 40's draft a detail of C5's combination rule, as Astra places it; file 37
  carries one point not in the ledger, a progression term over a longer chord history, carried to the user without a
  row because a number beyond Astra's list needs his ruling); 369 entries, 478 research files sorted, 78 not yet
  covered; not yet in git (the sitting booted on entry 1507).
- **Group 4, part 5, files 1 to 5** (the research's readings of Pearce, Müllensiefen and Wiggins (2010 and 2008),
  Pearce and Wiggins (2004 and 2006) and Peter and others (2024)) landed as the sorting's Batch 25, first part (no new
  item; Codex's T17 and L2-10 hold, its T5 does not; file 2 brings out that no statement of ours says how a pair of
  chords counted zero in L2-S38's frozen tables comes to the finite cost L2-S3 and T17 require, recorded under T17
  without a row); 369 entries, 483 research files sorted, 73 not yet covered; not yet in git (the sitting booted on
  entry 1508).
- **Group 4, part 5, files 6 to 10** (the research's readings of Ponsford, Wiggins and Mellish (1999), Purwins,
  Blankertz and Obermayer (2000), Qu and others (2024) and Quinn and White (2013 and 2017)) landed as the sorting's
  Batch 25, second part (one new item, N-100: a progression term whose counts depend on where the pair of chords
  stands in the bar, phrase or piece; file 10's draft merged into N-148, already sorted; Codex's L2-12a holds); 370
  entries, 488 research files sorted, 68 not yet covered; not yet in git (the sitting booted on entry 1509).
- **Group 4, part 5, files 11 to 15** (the research's readings of Quinn (2010), Rabinovitch (2023), Rohrmeier (2007),
  the RomanText format (2019) and Rosner and Narmour (1992)) landed as the sorting's Batch 25, third part (two new
  items: N-101, pairs of successive sounding states taken before any chord is named as tonality evidence, and N-213,
  the measure where each recomposed variant departs from the written passage; file 15's draft a detail of T29, held
  for cadences at L3-S15 to L3-S17; Codex's L2-08 and L2-12b hold, its T5 does not); 372 entries, 493 research files
  sorted, 63 not yet covered; not yet in git (the sitting booted on entry 1510).
- **Group 4, part 5, files 16 to 20** (the research's readings of Rowe and Tzanetakis (2021), Ruder (2017), Sadek and
  others (2026), Sapp (2007) and Scholz and Ramalho (2008)) landed as the sorting's Batch 25, fourth part (no new
  item; file 16 matches N-151, so Codex's "none" did not hold for it; Codex's L2-20, P-B0 and L2-08 hold); 372
  entries, 498 research files sorted, 58 not yet covered; not yet in git (the sitting booted on entry 1510).
- **Group 4, part 5, files 21 to 25** (the research's readings of Sears (2016), Sears and others (2017), Sears and
  Widmer (2021), Selway and others (2020) and Shmulevich and Coyle (1997)) landed as the sorting's Batch 25, fifth
  part (two new items: N-102, a cadence proposed across intervening events that the reading keeps as harmony, with
  the reading that treats them as structural kept beside it, and N-214, each method's temporal dependence and
  treatment of key distance recorded apart when accounts of a modulation are compared; file 22 is Astra's second
  draft of N-153, already sorted; Codex's L2-12b holds, its T5 does not); 374 entries, 503 research files sorted,
  53 not yet covered; not yet in git (the sitting booted on entry 1511).
- **`reading_pass/tools/part_check.py` gains `search` and `files`** (additions 1 and 2 of the user's direction of
  2026-12-06, 16:34), each established as entry 1513 §2 gives (the search on Batch 25's third part's terms; the file
  list on files 11 to 20 of "group 4, part 5"); landed as `609d2ff5…`; addition 3 (the pointer-shift breakdown in
  `run`) not yet done; not yet in git (the sitting booted on entry 1512).
- **`reading_pass/tools/part_check.py` gains its third addition**: in `run`, after the pointer shift, how the
  shift is made up (the lines the new sorting adds or removes above the lowest moved pointer, listed, with a STOP if
  their number differs from the shift), addition 3 of the user's direction of 2026-12-06, 16:34; established on Batch
  25's sixth part and with its negative test, as entry 1514 §2 gives; landed as `c644b351…`; not yet in git (the
  sitting booted on entry 1513).
- **Group 4, part 5, files 26 to 30** (the research's readings of Shmulevich and Yli-Harja (2000), Sigtia,
  Boulanger-Lewandowski and Dixon (2015), Rafailidis, Cambouropoulos and Manolopoulos (2009), Karydis and others
  (2007) and Cenkerová, Hartmann and Toiviainen (2018)) landed as the sorting's Batch 25, sixth part (no new item;
  Codex's T8 and T27 hold, T27 (b) the nearer row; its "none" did not hold for files 26, 29 and 30, which bear on
  N-79 and N-214, on T27 (b), and on N-69 and row 7 of the axis reading list); with it, the two corrections entry
  1513 §3 items 2 and 3 owed; 374 entries, 508 research files sorted, 48 not yet covered; not yet in git (the sitting
  booted on entry 1513).
- **Group 4, part 5, files 31 to 35** (the research's readings of Smith (2012), Srinivas (1994), and Steedman (1977,
  1984 and 1999)) landed as the sorting's Batch 25, seventh part (no new item; Codex's L2-15, and its P-G0, L2-13 and
  L2-14, hold; its "none" did not hold for files 31, 32 and 35, which bear on N-54, on L2-04 (b) and L2-S36, and on
  P-G0 (a) and L2-13); 374 entries, 513 research files sorted, 43 not yet covered; not yet in git (the sitting booted
  on entry 1515).
- **Group 4, part 5, files 36 to 40** (the research's readings of Takeuchi (1994), Temperley (1997), Tillmann and
  others (1998, two papers) and Tishby and others (1999)) landed as the sorting's Batch 25, eighth part (one new item,
  N-215, whether an index of tonal organisation measures tonal clarity separately from the choice of tonic, measurement
  only; Codex's P-T0 and P-B0 hold; its "none" did not hold for files 38, 39 and 40, which bear on L3-S16, on N-80, and
  on L2-12b and N-203); 375 entries, 518 research files sorted, 38 not yet covered; not yet in git (the sitting booted
  on entry 1516). Group 4, part 5 is finished.
- **Group 4, part 6, files 1 to 5** (the research's readings of Tran, Endo and Oshima (2025), Tsochantaridis and
  others (2004), Tsushima and others (2017) and Uehara (2024, two papers)) landed as the sorting's Batch 26, first part
  (no new item; Astra's N-103 not entered, its point being N-26 (b)'s; Codex's P-H0 and L2-19a hold for file 5; its
  "none" holds for file 1 and did not hold for files 2 and 3, which bear on L2-09 (a), L2-S40 and L2-04 (a), and on
  DP-O and L2-S15); 375 entries, 523 research files sorted, 33 not yet covered; not yet in git (the sitting booted on
  entry 1517).
- **Group 4, part 6, files 6 to 10** (the research's readings of Uehara and Tojo (2025, two papers), McLeod and
  Steedman's voice separation, Höthker, Thom and Spevak's melodic segmentation evaluation, and Wang and others'
  POP909 (2020)) landed as the sorting's Batch 26, second part (no new item; file 7's draft is N-23 and adds nothing
  to its row; Astra's retained drafts for files 6 and 10 are not entered, file 10's being a detail of N-168; Codex's
  P-H0 holds for file 6; its labels did not hold for any of the five files, files 8 and 9 bearing on L2-11 and L2-17,
  and on L3-S13, N-185 (b) and N-69); 375 entries, 528 research files sorted, 28 not yet covered; not yet in git (the
  sitting booted on entry 1518).
- **Group 4, part 6, files 11 to 15** (the research's readings of White (2013, 2014, 2015 and 2018) and White and
  Quinn (2018)) landed as the sorting's Batch 26, third part (no new item; file 13's draft is N-81 and adds nothing to
  its row; Codex's PM-04, L2-13, L2-08, L2-10, L2-01 and L2-12a hold and its T20 does not, file 12's point being
  N-148's); 375 entries, 533 research files sorted, 23 not yet covered; not yet in git (the sitting booted on entry
  1519).
- **Group 4, part 6, files 16 to 20** (the research's readings of Willingham (2013), Wingfield (2008), Yli-Harja,
  Shmulevich and Lemström (1999), Yoshioka and others (2004) and Zaratiana and others (2023)) landed as the sorting's
  Batch 26, fourth part (no new item; file 17's draft is one Astra keeps apart, a detail of P-J0, not entered; Codex's
  #154 Willingham, L2-11, P-J0, L2-10, L2-03, L2-04a and L2-04b hold and its T5 does not; its labels did not hold for
  files 17 and 19, file 19 bearing on L2-04 (a)), with the two corrections to Batch 26's third part that entry 1520 §3
  item 1 names; 375 entries, 538 research files sorted, 18 not yet covered; not yet in git (the sitting booted on entry
  1520).
- **Group 4, part 6, files 21 to 25** (the research's readings of Zhang and others (2023) and Zhao and others (2021),
  and its second readings of Bharucha (1987), Bharucha and Stoeckig (1987) and Bigand and Parncutt (1999)) landed as
  the sorting's Batch 26, fifth part (no new item; all five by the lighter route; Codex's "none" held for files 24 and
  25 and did not hold for files 21 and 22, whose map lines name L2-17, nor for file 23, whose point is N-70's); 375
  entries, 543 research files sorted, 13 not yet covered; not yet in git (the sitting booted on entry 1520).
- **Group 4, part 6, files 26 to 30** (the research's second readings of Bigand and Pineau (1997), Bigand, Parncutt and
  Lerdahl (1996), Bonafonte, Ros and Mariño (1993), Castellano, Bharucha and Krumhansl (1984) and Madsen and Widmer
  (2007)) landed as the sorting's Batch 26, sixth part (no new item; all five by the lighter route, each sent back to
  close reading, so Codex's "none" did not hold for any; their points are N-89's, T5's as a reading, N-71's, N-72's and
  N-97's; file 30's fugue-subject figures recorded as a detail for N-97's measurement); 375 entries, 548 research files
  sorted, 8 not yet covered; not yet in git (the sitting booted on entry 1521).
- **Group 4, part 6, files 31 to 35** (the research's second readings of Nápoles López and others (2020), Pauwels
  (2016), Rabinovitch (2023), Shmulevich and Yli-Harja (2000) and Tillmann, Bigand and Madurell (1998)) landed as the
  sorting's Batch 26, seventh part (no new item; all five by the lighter route, each sent back to close reading, so
  Codex's "none" did not hold for any; their points are N-154's, L2-19a's and L2-19b's, N-213's, N-214's with the row
  #154 Willingham, and the distinction L3-S16 publishes; file 31's two lines recorded as details for N-154's
  measurement; file 34 reports the two-analyst comparison the row #154 Willingham's use of #153 was bounded to); 375
  entries, 553 research files sorted, 3 not yet covered; not yet in git (the sitting booted on entry 1521).
- **Group 4, part 6, files 36 to 38** (the research's second readings of Tillmann, Bigand and Pineau (1998), White
  (2015) and Willingham (2013)) landed as the sorting's Batch 26, eighth part (no new item; all three by the lighter
  route, each sent back to close reading, so Codex's "none" did not hold for any; their points are N-80's, N-81's with
  Batch 26's third part's finding 1, and the row #154 Willingham's with its bound); 375 entries, 556 research files
  sorted, 17 indexed, 0 not yet covered, so Codex's group 4 is closed; not yet in git (the sitting booted on entry 1522).
- **The academia reply to question 1 checked at the papers held** (the *Winterreise* dataset, Henzel and others 2025,
  Koops and others 2019, Willingham 2013): none gives an agreement figure between independent annotators for chord
  root, Roman numeral or local key on Baroque or classical scores, so D-474 stands as worded; the reply's other claims
  kept as pointers, unfetched; questions 2 to 8 not read, kept as pointers; nothing decided; not yet in git (entry
  1524).
- **The axis ratification act begun; surface 1, the shape, ratified whole** (shape statements 2, 3, 6 and 7 with three
  staleness fixes; 1 and 8 as written, so no layers inside the axis in this phase; 4 and 5 with amendments carrying the
  rulings "D" and "A"), written in place in the axis file
  (`records/cowork/rulings/cowork_rulings_2026_12_06_axis_ratification_surface_1_sitting.md`); and the procedure for
  Academia's work ruled (§2 item 30), with Academia's request for claim tables written
  (`reading_pass/academia_request_fixed_format_2026_12_06.md`); not yet in git (entry 1525).
- **Academia's claim tables routed** (the user placed them on 2026-12-06): Batch 27 of `reading_pass/research_sorting.md`,
  one routing row per report and per other piece, no ledger entry and no ledger pointer moved; every quoted sentence and
  cited table or figure on a held PDF checked by script at the cited page, the script established by hand first (one
  quote unverified, two on another page); no contradiction with a ratified statement among those read; the queue file
  `reading_pass/academia_question_queue.md` created and Academia's task-2 request
  `reading_pass/academia_request_task2_fetch_2026_12_06.md` written; not yet in git (entry 1526).
- **Academia's task 2 routed** (the user placed it on 2026-12-06): Batch 28 of `reading_pass/research_sorting.md`, no
  ledger entry; the manifest checked against the 43 papers of lists A and B (33 saved, 10 not available, no sentence
  given for a paper not available); all 182 quoted passages found on the cited pages, 15 of them by hand after the
  script missed them; Academia's claimed Rupprechter table inconsistency found to be wrong at the rendered page;
  entry 1526 §3 item 2 and §4 item 1 corrected on the user's direction; not yet in git (entry 1527).
- **The axis ratification act, surface 2, the accepted melodic phrase, ratified whole** (Rulings 1 to 4 of
  `records/cowork/rulings/cowork_rulings_2026_12_06_axis_ratification_surface_2_sitting.md`): MP-3 (e), MP-6's sentence on
  L3's phrase ends, §5's closing part and §6 confirmed with four staleness fixes; MP-1 and MP-2 ratified, MP-2 with an
  edge rule (a missing neighbour's degree of change counts as 0; row 1, p. 2, prints none); MP-3 and MP-4 as written;
  MP-5 with its count corrected (an interval enters three strengths, not two) and a sentence on the pitch profile at a
  chordal onset; MP-6 as written; written in place in the axis file; the L3 specification's unstated eligibility of voices
  recorded as a finding; not yet in git (entry 1528).
- **The axis ratification act, surface 3, the stock outer-voice patterns, ratified whole** (Rulings 1 to 4 of
  `records/cowork/rulings/cowork_rulings_2026_12_06_axis_ratification_surface_3_sitting.md`): SP-1, open question 3 and
  §8 confirmed with two staleness fixes and six reserved-word fixes; the answer to open question 5 ratified (two
  catalogues, one entry identity); SP-2 with the held-note rule added; SP-3 and SP-4 as written; SP-5 with its equal-share
  wording corrected; SP-6 and §7's closing part as written; written in place in the axis file; the L3 specification's
  lack of a catalog-matching statement of its own recorded as a finding; not yet in git (entry 1529).
- **The axis ratification act, surface 4, part-writing, ratified whole** (Rulings 1 to 4 of
  `records/cowork/rulings/cowork_rulings_2026_12_06_axis_ratification_surface_4_sitting.md`): PW-2's decision-free
  portion, open question 6 and the surface's share of §11 confirmed with six staleness fixes and fourteen reserved-word
  fixes; PW-1 with the voice-pair and relative-motion term rows conformed; PW-2 with its held-note citation corrected (no
  *L1 note model* exists; IC S-50's sounding set does the work) and a completion for onsets with a silent voice or no
  change of pitch, with a falsifier for the baseline; PW-3 with the rule-set term row conformed; PW-4 with its premise
  corrected (L2-S8 admits row 14's four treatments); §9's closing part; written in place in the axis file; whether L1's
  spelled intervals per slice name their notes recorded as a carried point; not yet in git (entry 1530).
- **The axis ratification act, surface 5, chord voicing and arrangement, ratified whole** (Rulings 1 to 3 of
  `records/cowork/rulings/cowork_rulings_2026_12_06_axis_ratification_surface_5_sitting.md`): VC-1's decision-free
  portion, open question 7, C-26 and C-28's last sentence confirmed with seven staleness fixes and one reserved-word fix
  (and VC-2's count of its decisions fixed to its own list of five); VC-1 with its statement completed (L2's assignment
  read in the slice's span of each reading, the member found by L2-S10's spelled membership, the lowest note's member
  read from L3 where L3 publishes it and found by the same lookup otherwise), its octave premise for the spacing and a
  falsifier for the baseline; VC-2, VC-3 and §10's closing section; written in place in the axis file; which of L2's
  readings L3's lowest-note member covers, and whether L1's spelled intervals keep their octave, recorded as carried
  points; not yet in git (entry 1531).
- **The axis ratification act, surface 6, the closing surface, ratified whole, and the act closed** (Rulings 1 to 3 of
  `records/cowork/rulings/cowork_rulings_2026_12_06_axis_ratification_surface_6_sitting.md`): §3's answered items and
  §4's first record confirmed with ten staleness fixes and thirty-seven reserved-word fixes (shape statements 6 and 7's
  non-musical *part* and *rest*, the file's name *closing part*, and five more found by a whole-file sweep); §0 ratified
  with its *Method* row conformed to the ruled use, §1 with its reach corrected to every statement; §3 item 4 and §4 as
  recorded; the banner's status line reads RATIFIED 2026-12-06, so later edits to the axis file go by an edit list and an
  applier run (Ruling 1 ("B") of 2026-12-02, steps (4) and (6)); the verb *rest on* left as it is, open to the user;
  not yet in git (entry 1532).
- **The coherence review opened** (Rulings 1 and 2 of
  `records/cowork/rulings/cowork_rulings_2026_12_06_coherence_review_opening_sitting.md`): the items the record routes to
  the review gathered from the five specification files, the standing file and the records they name, and put with the
  procedure, standing reads, model and ambition on
  `ratification_surfaces/cowork_coherence_review_opening_surface_2026_12_06.md`; procedure A ruled, and §6 of the
  surface ratified as proposed (§2 item 31); not yet in git (entry 1533).
- **The coherence review's step (0) done** (procedure A, §2 item 31): the sweep made by Claude Code's Grep tool (the
  sweep-and-owed run, verified at the objects, entry 1540), every hit read at its source; the surface's §3 amended
  (item 10: the held bass note of finding 4, and the route of the five documentation-only findings settled from the
  record, 9 and B6 here, 10, 11 and 16's L2 half owed as staleness fixes; item 13 added, the boundary contracts), its §2
  item 3 settled (all 375 ledger entries carry a class in the sorting file), its §4 given the sweep's account and bound,
  its status line brought up to date; not yet in git (entry 1541).
- **The coherence review's group A ruled** (procedure A, §2 item 31; Rulings 1 to 4 of
  `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_a_sitting.md`, on
  `ratification_surfaces/cowork_coherence_review_group_a_surface_2026_12_07.md`): item 1 in the user's words (what
  helps the spine is made available to it, or its production investigated), with the cycle and the measurement written
  beside them; item 2 placed (the per-moment coupling to measurement design; L2-S24's loss stays declared); item 3 "B"
  (Ruling 61 governs; stream inference a candidate for measurement design, with the user's addition on Academia and
  Codex); item 4 confirmed. Documentation only; the settlements go into the specifications by an edit list at the joint
  ratification; not yet in git (entry 1542).
- **The coherence review's group B ruled** (procedure A, §2 item 31; Rulings 1 to 4 of
  `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_b_sitting.md`, on
  `ratification_surfaces/cowork_coherence_review_group_b_surface_2026_12_07.md`): item 5 "A" (texture stays off the axis;
  VL-C and row 13 to measurement design as candidates for a texture object; arrangement is the voicing object's); item 6
  ratified (an advisory consumer lives outside the analysis, reading what it publishes); item 7 ratified (a parallel
  method may span several layers, on three conditions); item 8 "A" (the test of what earns a layer written into
  `FRAMEWORK.md` §4.1 for the layers that decide, L1 named the one fact layer; Δ7 and §8.3 amended). Documentation only;
  the settlements go into the specifications by an edit list at the joint ratification; not yet in git (entry 1543).
- **The coherence review's group C item 9 ruled** (procedure A, §2 item 31; Rulings 1 to 3 of
  `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_9_sitting.md`, on
  `ratification_surfaces/cowork_coherence_review_group_c_item_9_surface_2026_12_07.md`): part 1 "A" (L2's figure is the
  bass member only; L2's term-table row brought into line with L2-S28 and L3-S4); part 2 ratified (the `V6 V65` example
  corrected: L2-S14's example becomes `V to V6`, its Defense and L3-S30's held sentence call bar 4 a change of quality,
  and that sentence is ratified with L3-S30); part 3 ratified (B6 scoped to whole readings, with read-off rivals
  excused; it depends on finding 2's score-to-mass rule keeping order). Documentation only, apart from part 1 fixing
  what one published field holds, with no computation of L2's reading changed; the settlements go into the
  specifications by an edit list at the joint ratification; not yet in git (entry 1544).
- **The coherence review's group C item 10, finding 2 ruled** (procedure A, §2 item 31; Rulings 1 to 3 of
  `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_10_finding_2_sitting.md`, on
  `ratification_surfaces/cowork_coherence_review_group_c_item_10_finding_2_surface_2026_12_07.md`): part 1 ratified (a
  whole reading's mass is the exponential of its candidate score divided by the scale, normalised over every admitted
  whole reading of the working span, as in the published semi-Markov models; a span-rival's mass the sum over the
  readings containing it); part 2 "A" (one scale fitted after the frozen weights on held-out music by the likelihood of
  the recorded readings); part 3 ratified (at the top setting the masses are exact sums no winner-safe bound prunes;
  below it, a shortcut is an effort setting and the mass left out is published). Each adds to L2's algorithm; none
  changes which reading L2 commits to; B6 as ruled holds. The settlements go into the specifications by an edit list at
  the joint ratification; not yet in git (entry 1545).
- **The coherence review's group C item 10, finding 13 ruled** (procedure A, §2 item 31; Ruling 1 of
  `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_10_finding_13_sitting.md`, on
  `ratification_surfaces/cowork_coherence_review_group_c_item_10_finding_13_surface_2026_12_07.md`): the derivation
  ratified — *"a real harmony change can never be missed"* narrowed to what the construction proves (no change in the
  sounding set is missed) at the L1 charter, IC-L1 S-26, L2-S11 and L3-S8; the analyst's boundary where nothing begins
  or ends named as the false-negative path; OQ-L2-1 to count such positions apart from unreachable readings;
  `FRAMEWORK.md` Appendix A.3 row 3 left as it stands. Documentation only; no algorithm changed. The settlements go into
  the specifications by an edit list at the joint ratification; not yet in git (entry 1546).
- **The coherence review's group C item 10, finding 4 parts (iii) and (iv) ruled** (procedure A, §2 item 31; Rulings 1
  and 2 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_10_finding_4_parts_iii_iv_sitting.md`,
  on `ratification_surfaces/cowork_coherence_review_group_c_item_10_finding_4_parts_iii_iv_surface_2026_12_07.md`):
  (iii) each adjacency some pass realises carries its own pair term, entering the candidate score once at the same
  weight as every other (L2-S31), averaging declined; an adjacency of the written order no pass realises carries none;
  L2-S46's falsifier names the span a repeat returns to; OQ-L2-8 records the loop a junction closes in the pair terms.
  (iv) a held bass note under changing upper parts carries a succession of continuo-grain figures, one per slice,
  placed and timed by the slice, merging a view (L3-S28). Each adds to the algorithm; nothing decided before changes.
  The settlements go into the specifications by an edit list at the joint ratification; not yet in git (entry 1547).
- **The coherence review's group C item 10, finding 4 part (i) ruled** (procedure A, §2 item 31; Ruling 1 of
  `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_10_finding_4_part_i_sitting.md`,
  on `ratification_surfaces/cowork_coherence_review_group_c_item_10_finding_4_part_i_surface_2026_12_07.md`): in a
  minor tonality L2's degree counts on the natural-minor collection, a raised sixth or seventh carrying ♯; an applied
  chord's target is read in the mode of its own quality; OQ-L3-1 answered. Adds to the algorithm; nothing decided
  before changes. The settlements go into the specifications by an edit list at the joint ratification; not yet in git
  (entry 1548).
- **The coherence review's group C item 10, finding 4 part (ii) ruled, so group C is closed** (procedure A, §2 item 31;
  Rulings 1 and 2 of
  `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_10_finding_4_part_ii_sitting.md`, on
  `ratification_surfaces/cowork_coherence_review_group_c_item_10_finding_4_part_ii_surface_2026_12_07.md`): six rules
  for computing every declared vocabulary's types; three vocabularies declared (Caplin as Sears states it;
  Aldwell–Schachter–Cadwallader; Illescas Table 4), de Clercq's carried; OQ-L3-2 answered. Adds to the algorithm;
  nothing decided before changes. The settlements go into the specifications by an edit list at the joint
  ratification; not yet in git (entry 1549).
- **The coherence review's group D, item 11 ruled, so group D is closed** (procedure A, §2 item 31; Ruling 1 of
  `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_d_item_11_sitting.md`, on
  `ratification_surfaces/cowork_coherence_review_group_d_item_11_surface_2026_12_07.md`): alternative B, record and
  place; Aldwell, Schachter and Cadwallader's four-part rules and voicing types, Sears and Widmer 2021 and Kim and Park
  2023 recorded as candidates at PW-3 and VC-2, not adopted; the *Premise* of shape statements 6 and 7 corrected;
  adoption placed with the measurement-design phase. Documentation only, no algorithm changed. The axis-file sites go
  in by an edit list at the joint ratification; not yet in git (entry 1550).
- **The coherence review's group E split set out and accepted** (procedure A, §2 item 31): the joint ratification
  taken in four sittings (the edit list; the interface check by a new tool, items 12 and 13; the rival chains; the
  closing surface), then one Claude Code run and the retrospective; the user's words, 13:26: *"probably ok, cannot
  judge"*. Order of work only, no algorithm changed; not yet in git (entry 1551).
- **Group E's edit list, part 1: the inventory of owed sites** (procedure A, §2 item 31): every settlement the nine
  group A to D ruling records send to "an edit list at the joint ratification" listed, one row per site, each located in
  its specification file and its source of words named (record, surface, or the wordings surface), in
  `records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md` §A to §C; 56 sites and one
  unsettled, counted by tool; the list judged five parts, by file; the three measurement-design inputs of group A
  Rulings 2 and 3 and group B Ruling 1 written below. Order of work and documentation only, no algorithm changed; not
  yet in git (entry 1552).
- **Group E's edit list, part 2: `FRAMEWORK.md` and the L0/L1 file** (procedure A, §2 item 31): Edits 1 to 9 (sites F-1
  to F-7, L01-1, L01-2) written into the edit list's §1 and §2; their words, and one standard amendment note for every
  place, proposed on `ratification_surfaces/cowork_coherence_review_edit_list_wordings_surface_2026_12_07.md` §3 and §4
  and ratified ("ratified", 13:58 and 14:10; Rulings 1 and 2 of
  `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_edit_list_wordings_sitting.md`). Documentation only,
  no algorithm changed; not yet in git (entry 1553).
- **Group E's edit list, part 3: the L2 file** (procedure A, §2 item 31): Edits 10 to 27 (sites L2-1 to L2-18) written
  into the edit list's §1 and §2, §B item 3 settled as three *Beside* entries; their words proposed on
  `ratification_surfaces/cowork_coherence_review_edit_list_wordings_surface_2026_12_07.md` §9 to §13 and ratified
  ("ratified", 14:38; Ruling 3 of
  `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_edit_list_wordings_sitting.md`). Documentation only;
  the rulings it writes in that add to L2's algorithm were decided when given; not yet in git (entry 1554).
- **Group E's edit list, part 4, first half: the L3 file's sites L3-1 to L3-6** (procedure A, §2 item 31): Edits 28 to
  33 written into the edit list's §1 and §2, part 4 split in two at a verified stop; their words proposed on
  `ratification_surfaces/cowork_coherence_review_edit_list_wordings_surface_2026_12_07.md` §14 to §18, with one
  staleness fix shown (the L3 §0 Chord row's figure), and ratified ("ratified", 14:52; Ruling 4 of
  `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_edit_list_wordings_sitting.md`). Documentation only;
  not yet in git (entry 1555).
- **Group E's edit list, part 4, second half, first portion: the L3 file's sites L3-7 to L3-11** (procedure A, §2 item
  31): Edits 34 to 39 written into the edit list's §1 and §2, part 4's second half split again at a verified stop; their
  words proposed on `ratification_surfaces/cowork_coherence_review_edit_list_wordings_surface_2026_12_07.md` §19 to §23,
  with the Illescas table proposed, and ratified ("ratified", 15:07; Ruling 5 of
  `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_edit_list_wordings_sitting.md`). Documentation only;
  the finding 4 part (ii) rulings it writes in were decided when given; not yet in git (entry 1556).
- **Group E's edit list, part 4, remaining sites: the L3 file's sites L3-12 to L3-18** (procedure A, §2 item 31): Edits
  40 to 46 written into the edit list's §1 and §2, with Edit 47, a staleness fix shown (the banner's list of answered
  open questions gains OQ-L3-1); their words proposed on
  `ratification_surfaces/cowork_coherence_review_edit_list_wordings_surface_2026_12_07.md` §24 to §28 and ratified
  ("ratified", 15:18; Ruling 6 of
  `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_edit_list_wordings_sitting.md`). Every L3 site of
  the inventory now has ratified words. Documentation only; the rulings it writes in were decided when given; not yet in
  git (entry 1557).
- **Group E's edit list, part 5, first portion: the voice-leading axis file's sites AX-1 to AX-5** (procedure A, §2
  item 31): the unsettled site AX-? settled first (C-20's closing sentence, so it is written with AX-10; the edit list's
  §1, part 5, first portion, item 1); Edits 48 to 52 written into the edit list's §1 and §2, with Edit 53, a staleness
  fix shown (shape statement 8's own sentence carrying texture to the review); their words proposed on
  `ratification_surfaces/cowork_coherence_review_edit_list_wordings_surface_2026_12_07.md` §29 to §33 and ratified
  ("yes", 15:36; Ruling 7 of
  `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_edit_list_wordings_sitting.md`). Documentation
  only; no algorithm changed; not yet in git (entry 1558).
- **Group E's edit list, part 5, later portion: the voice-leading axis file's sites AX-6 to AX-11, with AX-?** (procedure A,
  §2 item 31): Edits 54 to 63 written into the edit list's §1 and §2 (AX-10 and AX-? as one edit at C-20; Edit 61 a
  staleness fix shown, §10's closing list); their words proposed on
  `ratification_surfaces/cowork_coherence_review_edit_list_wordings_surface_2026_12_07.md` §34 to §38 and ratified ("yes",
  15:48; Ruling 8 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_edit_list_wordings_sitting.md`).
  Every place of the edit list's inventory now has ratified words. Documentation only; no algorithm changed; not yet in
  git (entry 1559).
- **Group E's edit list, §0** (procedure A, §2 item 31): the run's header written (H1, H3, H4, H5, H7, H8), every H4
  after-blob re-derived by a replay of the 63 edits and equal to the parts' figures. Found with it: the applier as it
  stands refuses the list at Edit 11, seven edits overlapping text earlier edits put in; ruled "B" (15:56; Ruling 1 of
  `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`): the applier is extended, the list left as it is. No algorithm changed;
  not yet in git (entry 1560).
- **Group E's edit list, the check of the whole file** (procedure A, §2 item 31; the lighter applier-run instruction's §1
  check 0): made by a sitting that wrote none of the list and recorded in its banner — §0 at the objects (H4's blobs
  reproduced by an independent replay; H5's seven overlapping edits reproduced), every edit's added words found in the
  wordings surface section ratified for it, §A to §C and the §1 blocks coherent with §2. Two staleness fixes made, in
  §A.7 and §B item 3, their former wordings kept, to be checked by a later sitting before the run. No algorithm changed;
  not yet in git (entry 1561).
- **Group E's edit list, the check of the two staleness fixes** (the lighter applier-run instruction's §1 check 0, after
  the latest correction): §A.7's and §B item 3's last sentences read at the objects they speak of and found to hold;
  the check recorded in the list's banner and status line. Nothing corrected. No algorithm changed; not yet in git
  (entry 1562).
- **Group E's sitting 2, the interface check, first portion:** the edit list's 63 edits replayed by a script written
  afresh, reproducing its §0 H4; the interface-check tool written, with a hand-written alias list and consume
  resolution, and established at the L1-to-L2 boundary against a hand result written before it and a negative test;
  the record at `records/cowork/edit_lists/interface_check_joint_ratification_2026_12_07.md`. The full run not made.
  No algorithm changed; not yet in git (entry 1563).
- **Group E's sitting 2, the interface check, second portion, first part:** the parse at every boundary row, C3 and C4
  checked by hand; the tool amended where the hand check disagreed (nested parentheses; C4 read §3.2's former wording and
  a name inside *"per key area"*), with negative tests for C3 and C4; the full run made and its thirteen findings read at
  their sources, in the record's §5. The per-file list not made. No algorithm changed; not yet in git (entry 1564).
- **Group E's sitting 2, the interface check, second portion, second part:** the per-file list made by a second tool,
  `reading_pass/tools/per_file_list.py`, its rule declared (a sentence naming another layer as a layer, by label or
  role name), checked once by hand on the L0/L1 file (one recall defect found and fixed: the bare word *axis*); 871
  sentences listed over the five files, at `records/cowork/edit_lists/per_file_list_joint_ratification_2026_12_07.md`;
  the record's §6. The listed sentences not yet read. No algorithm changed; not yet in git (entry 1565).
- **Group E's sitting 2, the interface check, the per-file list read for its first two files:** `FRAMEWORK.md` and
  the L0/L1 file read against `FRAMEWORK.md` §5's charters; eight items written up in the record's §7 (among them: L3
  publishing a contradiction its charter does not carry; L0's *Given* line and L1's *Publishes* line narrower than the
  L0/L1 file's S-3 to S-7 and S-50; one L1 fact under three names). The L2, L3 and axis files' rows not yet read. No
  algorithm changed; not yet in git (entry 1566).
- **Group E's sitting 2, the interface check, the per-file list read for the L2 file:** its 107 listed sentences read
  against `FRAMEWORK.md` §5's charters; five items written up in the record's §8 (among them: *notated phrase evidence*
  at two more sites; three lists of another layer's facts at older charter wordings; L1 named as forming chords; the
  declared-mode tag carried at L0 but not on the *Given* line); §7.3's notes for L2 read. The L3 and axis files' rows
  not yet read. No algorithm changed; not yet in git (entry 1567).
- **Group E's sitting 2, the interface check, the per-file list read for the L3 file, part 1:** the list's L3 rows 1
  to 168 (the file's §0 to §2 and faces (a) to (d)) read against `FRAMEWORK.md` §5's charters; five items written up in
  the record's §9 (among them: L3-S9 not carrying the axis profiles L3's consume line reads, its falsifier forbidding
  them; L2's rival objects, ranked whole readings and withheld mass, which L3 reads and the charter's L2 list does not
  name; *notated phrase evidence* at further sites). The L3 file's rows 169 to 343 and the axis file's rows not yet
  read. No algorithm changed; not yet in git (entry 1568).
- **Group E's sitting 2, the interface check, the per-file list read for the L3 file, part 2:** the list's L3 rows 169
  to 343 (faces (e) to (h), §4, the added statements and the notes) read against `FRAMEWORK.md` §5's charters; four
  items written up in the record's §10 (among them: L3-S37 not carrying the axis profiles L3's consume line reads, its
  falsifier forbidding them; L2's tie flag, read by L3 and not on the charter's L2 list; four L1 items read by L3 and not
  on the charter's L1 list); §9.3's D-476 to D-485 note closed for the L3 file. The axis file's rows not yet read. No
  algorithm changed; not yet in git (entry 1569).
- **Group E's sitting 2, the interface check, the per-file list read for the axis file:** the list's axis rows 1 to
  216 read against `FRAMEWORK.md` §5's charters; five items written up in the record's §11 (among them: the axis
  publishing facts its charter names none of; *L3's phrase ends*, a name the L3 file uses and the charter does not;
  L2's principal and rival whole readings, read by the axis; a chords-only mark attributed to L3); §10.3's last note
  and §7.3's note on S-13 closed. The reading of the per-file list, and with it sitting 2, is complete. No algorithm
  changed; not yet in git (entry 1570).
- **Group E's sitting 3, the rival chains:** a tool, `reading_pass/tools/rival_chains.py`, checked against a declared
  hand sample, lists the 158 sorting-file parts classed "Our current method rules otherwise" or "Alternative path or
  building block" with their destinations; every Alternative sits in at least one of the three places; 32 "rules
  otherwise" parts sit in none, read by hand in three groups (two naming `FRAMEWORK.md` §3.3, seven naming a charter
  design point, 23 stating only the difference), in `records/cowork/edit_lists/rival_chains_joint_ratification_2026_12_07.md`
  for sitting 4. No row edited, no algorithm changed; not yet in git (entry 1571).
- **Group E's sitting 4, the closing surface:** `ratification_surfaces/cowork_coherence_review_closing_surface_2026_12_07.md`;
  its §4 derivations ratified (Ruling 1) and order B ruled (Ruling 2) in
  `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_closing_sitting.md`: fix first, then ratify the set
  jointly. The set is not yet ratified. No specification edited, no algorithm changed; not yet in git (entry 1572).
- **Group E, order B's step (1), the 32 rival parts placed:** in `reading_pass/research_sorting.md`, under Ruling 1
  item 5 of the closing sitting: 23 as candidate parallel methods and on the measurement list, 7 attached to the
  design-point question and on the measurement list, 2 kept out with `FRAMEWORK.md` §3.3 as the reason; former wordings
  in its *Corrections of 2026-12-07*; `reading_pass/tools/rival_chains.py` re-run flags none. Documentation only; not
  yet in git (entry 1573).
- **Group E, order B's step (2), kind 3 ruled:** on
  `ratification_surfaces/cowork_coherence_review_kind_3_surface_2026_12_07.md`, the user ruled "A" (Ruling 1 of
  `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_kind_3_sitting.md`): L3 owes a published
  contradiction fact, recorded as an open question in the L3 file and defined by a later derivation; its words go on the
  wordings surface with the second edit list. No specification edited; not yet in git (entry 1574).
- **Group E, order B's step (3), first half, part 1 ratified:** the wordings surface
  `ratification_surfaces/cowork_coherence_review_second_edit_list_wordings_surface_2026_12_07.md` §2 carries the words
  for kinds 2 and 3 (L3-S9 and L3-S37 with their falsifiers; L3's *Publishes* line gains the owed contradiction;
  pointers at §6.8 and §S7; OQ-L3-15 in the L3 file), ratified "Yes" (Ruling 1 of
  `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_second_edit_list_wordings_sitting.md`). No
  specification edited; not yet in git (entry 1575).
- **Group E, order B's step (3), first half, part 2 ratified:** the same wordings surface's §9 carries the words for
  kind 1 (thirteen texts at seven sites in `FRAMEWORK.md`: L0's *Given* line, L1's, L2's and the axis's new *Publishes*
  lines pointing at the statements that list the items, L3's phrase ends within its grouping, §3.2 with L3's four facts
  and the owed contradiction, the spine ↔ axis row with Ruling 62's acyclicity rule), ratified "yes" (Ruling 2 of the
  same record). No specification edited; not yet in git (entry 1576).
- **Group E, order B's step (3), first half, part 3 ratified (kind 4, first half):** the same wordings surface's §16
  carries the words for kind 4's sites in `FRAMEWORK.md` and the L0/L1 file (fourteen texts at eight sites: the L1 fact
  named *notated boundary evidence* in the phrase-reading note and in the L1 → L3 rows of §5 and §S5; R-4's elaboration
  relation; A.5 item 2's melodic phrase; notes beside the quoted Rulings 56 and 57; the sentence beside S-45), ratified
  "yes" (Ruling 3 of the same record). Kind 4 is split; its second half (nineteen sites in the L2, L3 and axis files,
  the surface's §18 item 1) is next. No specification edited; not yet in git (entry 1577).
- **Group E, order B's step (3), first half, part 4 ratified (kind 4, second half, the L2 file):** the same wordings
  surface's §23 carries the words for kind 4's seven sites in the L2 file (nine texts: the Terms row for the layers
  pointing at the charter's L1 line and IC S-50; *L2* in L2-S1's premise; a note beside the quoted pivot-chord ruling at
  L2-S19; L2-S27's chord symbol; L2-S49's list closed by a pointer to L3's charter line; L2-S49's falsifier; a note beside
  the quoted Ruling 2 at L2-S49), ratified "yes" (Ruling 4 of the same record). The L3 file's eight sites and the axis
  file's four (the surface's §25 item 1) are next. No specification edited; not yet in git (entry 1578).
- **Group E, order B's step (3), first half, part 5 ratified (kind 4, second half, the L3 file):** the same wordings
  surface's §30 carries the words for kind 4's eight sites in the L3 file (eight texts: the Terms row for the layers
  pointing at the charter's L1 and L2 lines and IC-L1 S-50; the Terms row for *L3 decision* in the live charter's words;
  the Defenses of L3-S8, L3-S9 and L3-S10 quoting the charter's live phrase paragraph; L3-S9's Defense quoting the
  renamed boundary-table row; L3-S23 (i)'s family renamed; a note beside the quoted modal-counts ruling), ratified
  "ratified" (Ruling 5 of the same record). The axis file's four sites (the surface's §32 item 1) are next. No
  specification edited; not yet in git (entry 1579).
- **Group E, order B's step (3), first half, part 6 ratified (kind 4, second half, the axis file):** the same wordings
  surface's §37 carries the words for kind 4's four sites in the axis file (four texts: SP-6's chords-only mark named as
  carried by the catalog's entries, by D-507; shape statement 2's Defense at its two present-tense sentences put in the
  past tense; §11's opening note declaring the former numbering for C-22 and C-28), ratified "yes" (Ruling 6 of the
  same record). Every part of kind 4, and of the surface, is ratified; the second edit list itself is next. No
  specification edited; not yet in git (entry 1580).
- **Group E, order B's step (3) done: the second edit list written:**
  `records/cowork/edit_lists/edit_list_coherence_review_second_2026_12_07.md`, 61 edits generated by tool from the
  ratified blocks of the wordings surface's §2, §9, §16, §23, §30 and §37, its route C header filled; replayed after the
  first list, it gives the five expected blobs of entry 1580 §3. Edits 22 and 30 build on earlier edits of the same
  list, so the run waits for the applier's extension, as the first list does. Not checked; no specification edited;
  not yet in git (entry 1581).

**Steps still owed, in this order:**
1. **The comparison with the external research compilation**, by its procedure ruled "A" (Ruling 1 of
   `records/cowork/rulings/cowork_rulings_2026_12_02_research_comparison_procedure_sitting.md`, whose §0 states A in
   full): (a) the compilation handoff's five interface questions answered against our specifications; (b) its P-X0 and
   P-A0 methods compared with our L2; the rest deferred; its proposed matched comparison C7 to measurement design. The
   handoff is `C:\s\ms-antigravity\PHASE6_SOFTWARE_PROJECT_HANDOFF_2026_12_02.md`. Model `claude-opus-5-5`.
2. **The axis file's ratification act**, one act, by the route ruling "B" (§2 item 21); its place relative to step 1's
   outcome is not set [reading].
3. **The later applier runs**, family by family, under route C: an edit list written and checked; the landing run if
   any handoff file is untracked; then the applier run; each verified as the first act of the next writing sitting
   before the next edit list is written against the amended text. No family edit list is waiting (settled from the
   record, entry 1357); this step stands for any later ruling that carries an edit list.
   *(Added 2026-12-02, by the sitting booted on entry 1431: for specification edits that come out of the
   external-research work, §2 item 24 sets the rhythm, gathered and landed together in one Claude Code run every so
   often; and §2 item 23 makes each applier run regenerate what it makes stale. The text above is kept as it stood.)*

**When the working method is revised** (the user's direction of 2026-12-07, 16:19, given in his opening message to the sitting booted on entry 1563 and recorded here at his direction, so this file is its home; order of work only, no specification text and no algorithm changed) [checked]: the working method is not revised now. It is revised at the coherence review's retrospective, which comes before the comparison with the external research (step 1 above), and that revision includes checking which work can be offloaded to Antigravity, Codex or Academia. His words govern: *"the working method is not revised now; it is revised at the coherence review's retrospective, before the comparison with the external research, and that revision includes checking which work can be offloaded to Antigravity, Codex or Academia."*
*Overruled 2026-12-07, 22:09 and 22:11, by the user (§2 item 32): the working method is revised now, before any more of
group E. The paragraph above is kept as it stood.*

**Next:** the coherence review's group E is closed on the writing side: the second edit list is written and checked by tool (entry 1581 and the leaner-method ruling, B, 22:15), and the set is ratified jointly (Rulings 1 and 2 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_joint_ratification_sitting.md`, on `ratification_surfaces/cowork_coherence_review_joint_ratification_surface_2026_12_07.md`). **Next: one Claude Code dispatch**, written and checked by a Cowork sitting, that (a) lands every writing-side file not yet in git, and (b) makes the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below) with its tests. A Cowork sitting verifies that run; then one Claude Code run applies both edit lists (`records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md`, then `records/cowork/edit_lists/edit_list_coherence_review_second_2026_12_07.md`), expected to reach the second list's H4 blobs. Then the retrospective. The 55 single-place parts are completed on the sorting's route before the measurement list is used. All under the leaner method (§2 item 32). Nothing goes to Claude Code until that dispatch is written and checked.
*Former wording, kept:* **Next:** the coherence review's group E, under order B (Ruling 2 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_closing_sitting.md`): **sittings 1 to 4 are done (entries 1552 to 1572), step (1), the 32 rival parts placed, is done (entry 1573), step (2), kind 3, is ruled "A" (entry 1574), and step (3)'s wordings surface has part 1, kinds 2 and 3, ratified (entry 1575), part 2, kind 1, ratified (entry 1576), part 3, kind 4's first half, ratified (entry 1577), and part 4, kind 4's second half for the L2 file, ratified (entry 1578), and part 5, kind 4's second half for the L3 file, ratified (entry 1579), and part 6, kind 4's second half for the axis file, ratified (entry 1580), so every part of the wordings surface is ratified, and the second edit list is written (entry 1581); the set is NOT yet ratified.** The closing surface `ratification_surfaces/cowork_coherence_review_closing_surface_2026_12_07.md` §4 (ratified, Ruling 1) and §6 B give the remaining work, in this order [reading: the order is this sitting's; kind 3 first among the specification work because its answer may add edits to the second list]: (2) done: **kind 3** ruled "A" (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_kind_3_sitting.md`); (3) **a second edit list** for kinds 1, 2 and 4 [its wordings surface `ratification_surfaces/cowork_coherence_review_second_edit_list_wordings_surface_2026_12_07.md`: part 1, kinds 2 and 3, ratified (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_second_edit_list_wordings_sitting.md`); part 2, kind 1, ratified (Ruling 2 of the same record; it names the owed contradiction in `FRAMEWORK.md` §3.2, and its §11 item 1 records for step (5) that check C4 is expected to flag the axis's facts no layer reads and §3.2 does not name); part 3, kind 4's first half (`FRAMEWORK.md` and the L0/L1 file), ratified (Ruling 3 of the same record); part 4, kind 4's second half for the L2 file's seven sites, ratified (Ruling 4 of the same record); part 5, kind 4's second half for the L3 file's eight sites, ratified (Ruling 5 of the same record); part 6, kind 4's second half for the axis file's four sites, ratified (Ruling 6 of the same record); every part is ratified; the second edit list is written, `records/cowork/edit_lists/edit_list_coherence_review_second_2026_12_07.md`, its 61 edits taken from the fenced blocks of the surface's §2, §9, §16, §23, §30 and §37 in that order, not yet checked (entry 1581)] (§4 items 1 to 3) and for kind 3's ruling (L3's *Publishes* line gains the contradiction as an owed fact pointing at a new open question in the L3 file, with any pointer the seven passages of the kind 3 surface's §2 need), written against the files as the first edit list leaves them (its H4), its words on a wordings surface ratified before they enter it (§4 item 4); (4) **next:** its check by a Cowork sitting that wrote none of it, recorded in the list (the lighter applier-run instruction's §1 check 0); (5) the interface tool `reading_pass/tools/interface_check.py` run again on the files as both lists leave them; (6) a short closing act on which the set is ratified jointly. Then the one Claude Code run applying both lists, after the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below), made by a Claude Code dispatch and verified by a Cowork sitting before that run; then the retrospective, which includes the revision of the working method recorded in the paragraph above. The 55 single-place parts (§4 item 6) are completed on the sorting's route before the measurement list is used. The reads, model and ambition are the opening surface's §6. Nothing goes to Claude Code yet.

*Added 2026-12-07 by the sitting booted on entry 1582 (entry 1583); the Next line above is kept as it stood:* the dispatch is written and checked by tool, `records/cc/instructions/cc_instruction_applier_extension_and_landing_2026_12_07.md`. It lands every writing-side file not yet in git (both edit lists included), makes the applier's extension with its tests, and carries the Owed regeneration of `tools/audit/defense_share.json`. Running the applier on container copies found that the established applier could not parse the second edit list (a heading line inside the fences of Edits 12, 20, 28 and 37); the list is corrected with no change to any edit's effect, former wording in its banner. **Next:** the user hands the dispatch to Claude Code; a Cowork sitting verifies the run at the objects (#19); then one Claude Code run applies both lists, under an instruction written for that run, since the lighter instruction applies and lands one list and both are landed by this dispatch.
*Added 2026-12-07 by the sitting booted on entry 1583 (entry 1584); the line above is kept as it stood:* the first run of that dispatch STOPPED at §1 check 4 on `ratification_surfaces/cowork_coherence_review_opening_surface_2026_12_06.md`, a tracked surface the sitting booted on entry 1540 had amended and never landed (report commit `96ad49fb51…`). The dispatch is corrected in place (start commit, that surface in the landing set pinned to its blob, the report under a new name), and every other expected value in its §1 and §2 item 3 was rechecked by tool on staged copies. **Next:** the user hands the corrected dispatch to Claude Code; then as above.
*Added 2026-12-07 by the sitting booted on entry 1584 (entry 1585); the lines above are kept as they stood:* the corrected dispatch's rerun committed act 1 (`f5773d1f60…`) and the landing (`a3085e91be…`), then STOPPED at act 3: `tools/audit/l3_outgoing_population.json` and `tools/audit/per_session_reading.json` were already out of date at its start commit, from the OI-384 commit, which its Owed list did not name (report commit `fce85facee…`; verified at the objects). The applier's extension was not made. A resume dispatch is written and checked by tool, `records/cc/instructions/cc_instruction_applier_extension_resume_2026_12_07.md`: it commits the three regenerations already on disk, pinned to their blobs; carries out the earlier dispatch's act 4 and §6 unchanged; lands this sitting's files; and makes the report and the end-state guard run. **Next:** the user hands the resume dispatch to Claude Code; a Cowork sitting verifies that run at the objects (#19); then the instruction for the one run that applies both lists.
*Added 2026-12-07 by the sitting booted on entry 1585 (entry 1586); the lines above are kept as they stood:* the resume dispatch's run STOPPED at act A and committed only its report (`f163efee3e…`; verified at the objects): `tools/audit/gen_per_session_reading.py --check` stops on any handoff entry git has never added, and that dispatch required it to pass before its act C landed entry 1585. A writing-side ordering defect; the stop was correct. A second resume dispatch is written and checked by tool, `records/cc/instructions/cc_instruction_applier_extension_resume_second_2026_12_07.md`; it expects that one stop at act A and lands the handoff files of entries 1585 and 1586 in its act C. **Next:** the user hands it to Claude Code; a new Cowork sitting verifies that run at the objects; then the instruction for the one run that applies both edit lists.

*Added 2026-12-07 by the sitting booted on entry 1586 (entry 1587); the lines above are kept as they stood:* the second resume dispatch's run finished every act, and it holds at the objects: commits `9e26a33a3c…` (the three regenerations), `64af623557…` (the applier's extension with its tests), `d3a355ea38…` (the seven Cowork files landed), `e10ac4ac63…` (`per_session_reading.json` regenerated for that landing, as act C orders), `3eeae8a416…` (the report) and `ca85dd90c0…` (the end-state guard run), each holding only the paths its report names. **Next:** a new Cowork sitting writes, and traces act by act through the code of every generator it orders and every generator the application makes stale, the instruction for the one run that applies both edit lists (§2 item 23 carried); then the user hands it to Claude Code.
*Added 2026-12-07 by the sitting booted on entry 1587 (entry 1588); the lines above are kept as they stood:* the instruction for the one run that applies both edit lists is written and checked by tool, `records/cc/instructions/cc_instruction_coherence_review_application_run_2026_12_07.md`. It lands entries 1587 and 1588 with their logs and this file; applies the first list, then the second, in two commits; checks what the landing and the application make stale and regenerates it under an admission rule (§2 item 23 carried); and runs the end-state guard. The writing side's search found no derived file the application makes stale (entry 1588 §2). **Next:** the user hands it to Claude Code; a new Cowork sitting verifies that run at the objects; then the retrospective.
*Added 2026-12-08 by the sitting booted on entry 1588 (entry 1589); the lines above are kept as they stood:* that instruction's run committed the landing (`723030840c…`) and its report (`297b1c6add…`), verified at the objects, then STOPPED at act 2 (d): the instruction ran `gen_l0_l1_outgoing_population.py --check` as a live check, and that tool, `gen_l3_outgoing_population.py` and `gen_per_session_reading.py` are retired in `tools/audit/guard_state.json` (`historical_records`), their artifacts frozen as committed (#12). A writing-side defect; the stop was correct. The corrected instruction, `records/cc/instructions/cc_instruction_coherence_review_application_run_resumed_2026_12_08.md`, runs only live guards and no retired tool in any form (entry 1589 §2). **Next:** the user hands it to Claude Code; a new Cowork sitting verifies that run at the objects; then the retrospective, which takes entry 1589 §2 item 4.
*Added 2026-12-08 by the sitting booted on entry 1589 (entry 1590); the lines above are kept as they stood:* that run finished every act and holds at the objects: the landing `b5dce771fb…`, list 1 `35549dc3f0…`, list 2 `f1787735cb…` (the five specification files at the blobs Ruling 2 of the joint-ratification record ratified), the report `e40d121e69…` and the end-state guard run `19aa3b9897…`, each changing only the paths ordered. **The coherence review is done.** The retrospective's route is ruled "B" (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_08_retrospective_route_sitting.md`, on `ratification_surfaces/cowork_retrospective_route_surface_2026_12_08.md`): the five items of the surface's §3, this file's §2 whole and the user's preferences of the period; no sweep. **Next:** a new Cowork sitting writes the detail-specification phase's retrospective by that route (reads, model and ambition the surface's §5), delivers it whole, and puts it for joint ratification.
*Added 2026-12-08 by the sitting booted on entry 1590 (entry 1591); the lines above are kept as they stood:* the detail-specification phase's retrospective, `cowork_detail_phase_retrospective_2026_12_08.md` (repository root), is ratified "yes" at 09:32; **the detail-specification phase is closed.** At 09:40 the user added his lessons U-1 and U-2 and ruled "A" (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_08_redesign_first_sitting.md`): the working method is redesigned first; the retrospective's P-2 to P-6 are held until then; P-1 stands. **Next:** a new Cowork sitting starts the redesign as entry 1591 §3 gives it. Nothing goes to Claude Code until the redesign is ruled, unless that sitting's surface proposes it.
*Added 2026-12-07, 22:15, by the sitting booted on entry 1580: entry 1581's §3 and §4 are scrapped by the user, and
the leaner-method surface of §2 item 32 comes before step (4) below; the line above is kept as it stood.*
*Former wording, kept:* **Next:** the coherence review's group E, under order B (Ruling 2 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_closing_sitting.md`): **sittings 1 to 4 are done (entries 1552 to 1572), step (1), the 32 rival parts placed, is done (entry 1573), step (2), kind 3, is ruled "A" (entry 1574), and step (3)'s wordings surface has part 1, kinds 2 and 3, ratified (entry 1575), part 2, kind 1, ratified (entry 1576), part 3, kind 4's first half, ratified (entry 1577), and part 4, kind 4's second half for the L2 file, ratified (entry 1578), and part 5, kind 4's second half for the L3 file, ratified (entry 1579), and part 6, kind 4's second half for the axis file, ratified (entry 1580), so every part of the wordings surface is ratified; the set is NOT yet ratified.** The closing surface `ratification_surfaces/cowork_coherence_review_closing_surface_2026_12_07.md` §4 (ratified, Ruling 1) and §6 B give the remaining work, in this order [reading: the order is this sitting's; kind 3 first among the specification work because its answer may add edits to the second list]: (2) done: **kind 3** ruled "A" (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_kind_3_sitting.md`); (3) **a second edit list** for kinds 1, 2 and 4 [its wordings surface `ratification_surfaces/cowork_coherence_review_second_edit_list_wordings_surface_2026_12_07.md`: part 1, kinds 2 and 3, ratified (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_second_edit_list_wordings_sitting.md`); part 2, kind 1, ratified (Ruling 2 of the same record; it names the owed contradiction in `FRAMEWORK.md` §3.2, and its §11 item 1 records for step (5) that check C4 is expected to flag the axis's facts no layer reads and §3.2 does not name); part 3, kind 4's first half (`FRAMEWORK.md` and the L0/L1 file), ratified (Ruling 3 of the same record); part 4, kind 4's second half for the L2 file's seven sites, ratified (Ruling 4 of the same record); part 5, kind 4's second half for the L3 file's eight sites, ratified (Ruling 5 of the same record); part 6, kind 4's second half for the axis file's four sites, ratified (Ruling 6 of the same record); every part is ratified, and **the second edit list itself is next**, `records/cowork/edit_lists/edit_list_coherence_review_second_2026_12_07.md`, its edits taken from the fenced blocks of the surface's §2, §9, §16, §23, §30 and §37 in that order] (§4 items 1 to 3) and for kind 3's ruling (L3's *Publishes* line gains the contradiction as an owed fact pointing at a new open question in the L3 file, with any pointer the seven passages of the kind 3 surface's §2 need), written against the files as the first edit list leaves them (its H4), its words on a wordings surface ratified before they enter it (§4 item 4); (4) its check by a Cowork sitting that wrote none of it; (5) the interface tool `reading_pass/tools/interface_check.py` run again on the files as both lists leave them; (6) a short closing act on which the set is ratified jointly. Then the one Claude Code run applying both lists, after the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below), made by a Claude Code dispatch and verified by a Cowork sitting before that run; then the retrospective, which includes the revision of the working method recorded in the paragraph above. The 55 single-place parts (§4 item 6) are completed on the sorting's route before the measurement list is used. The reads, model and ambition are the opening surface's §6. Nothing goes to Claude Code yet.


*Former wording, kept:* **Next:** the coherence review's group E, under order B (Ruling 2 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_closing_sitting.md`): **sittings 1 to 4 are done (entries 1552 to 1572), step (1), the 32 rival parts placed, is done (entry 1573), step (2), kind 3, is ruled "A" (entry 1574), and step (3)'s wordings surface has part 1, kinds 2 and 3, ratified (entry 1575), part 2, kind 1, ratified (entry 1576), part 3, kind 4's first half, ratified (entry 1577), and part 4, kind 4's second half for the L2 file, ratified (entry 1578), and part 5, kind 4's second half for the L3 file, ratified (entry 1579); the set is NOT yet ratified.** The closing surface `ratification_surfaces/cowork_coherence_review_closing_surface_2026_12_07.md` §4 (ratified, Ruling 1) and §6 B give the remaining work, in this order [reading: the order is this sitting's; kind 3 first among the specification work because its answer may add edits to the second list]: (2) done: **kind 3** ruled "A" (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_kind_3_sitting.md`); (3) **a second edit list** for kinds 1, 2 and 4 [its wordings surface `ratification_surfaces/cowork_coherence_review_second_edit_list_wordings_surface_2026_12_07.md`: part 1, kinds 2 and 3, ratified (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_second_edit_list_wordings_sitting.md`); part 2, kind 1, ratified (Ruling 2 of the same record; it names the owed contradiction in `FRAMEWORK.md` §3.2, and its §11 item 1 records for step (5) that check C4 is expected to flag the axis's facts no layer reads and §3.2 does not name); part 3, kind 4's first half (`FRAMEWORK.md` and the L0/L1 file), ratified (Ruling 3 of the same record); part 4, kind 4's second half for the L2 file's seven sites, ratified (Ruling 4 of the same record); part 5, kind 4's second half for the L3 file's eight sites, ratified (Ruling 5 of the same record); the axis file's four (the surface's §32 item 1) are next, added to the same surface as a later part, ratified as the next ruling of the same record] (§4 items 1 to 3) and for kind 3's ruling (L3's *Publishes* line gains the contradiction as an owed fact pointing at a new open question in the L3 file, with any pointer the seven passages of the kind 3 surface's §2 need), written against the files as the first edit list leaves them (its H4), its words on a wordings surface ratified before they enter it (§4 item 4); (4) its check by a Cowork sitting that wrote none of it; (5) the interface tool `reading_pass/tools/interface_check.py` run again on the files as both lists leave them; (6) a short closing act on which the set is ratified jointly. Then the one Claude Code run applying both lists, after the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below), made by a Claude Code dispatch and verified by a Cowork sitting before that run; then the retrospective, which includes the revision of the working method recorded in the paragraph above. The 55 single-place parts (§4 item 6) are completed on the sorting's route before the measurement list is used. The reads, model and ambition are the opening surface's §6. Nothing goes to Claude Code yet.

*Former wording, kept:* **Next:** the coherence review's group E, under order B (Ruling 2 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_closing_sitting.md`): **sittings 1 to 4 are done (entries 1552 to 1572), step (1), the 32 rival parts placed, is done (entry 1573), step (2), kind 3, is ruled "A" (entry 1574), and step (3)'s wordings surface has part 1, kinds 2 and 3, ratified (entry 1575), part 2, kind 1, ratified (entry 1576), part 3, kind 4's first half, ratified (entry 1577), and part 4, kind 4's second half for the L2 file, ratified (entry 1578); the set is NOT yet ratified.** The closing surface `ratification_surfaces/cowork_coherence_review_closing_surface_2026_12_07.md` §4 (ratified, Ruling 1) and §6 B give the remaining work, in this order [reading: the order is this sitting's; kind 3 first among the specification work because its answer may add edits to the second list]: (2) done: **kind 3** ruled "A" (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_kind_3_sitting.md`); (3) **a second edit list** for kinds 1, 2 and 4 [its wordings surface `ratification_surfaces/cowork_coherence_review_second_edit_list_wordings_surface_2026_12_07.md`: part 1, kinds 2 and 3, ratified (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_second_edit_list_wordings_sitting.md`); part 2, kind 1, ratified (Ruling 2 of the same record; it names the owed contradiction in `FRAMEWORK.md` §3.2, and its §11 item 1 records for step (5) that check C4 is expected to flag the axis's facts no layer reads and §3.2 does not name); part 3, kind 4's first half (`FRAMEWORK.md` and the L0/L1 file), ratified (Ruling 3 of the same record); part 4, kind 4's second half for the L2 file's seven sites, ratified (Ruling 4 of the same record); the L3 file's eight sites and the axis file's four (the surface's §25 item 1) are next, added to the same surface as later parts, each ratified as the next ruling of the same record] (§4 items 1 to 3) and for kind 3's ruling (L3's *Publishes* line gains the contradiction as an owed fact pointing at a new open question in the L3 file, with any pointer the seven passages of the kind 3 surface's §2 need), written against the files as the first edit list leaves them (its H4), its words on a wordings surface ratified before they enter it (§4 item 4); (4) its check by a Cowork sitting that wrote none of it; (5) the interface tool `reading_pass/tools/interface_check.py` run again on the files as both lists leave them; (6) a short closing act on which the set is ratified jointly. Then the one Claude Code run applying both lists, after the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below), made by a Claude Code dispatch and verified by a Cowork sitting before that run; then the retrospective, which includes the revision of the working method recorded in the paragraph above. The 55 single-place parts (§4 item 6) are completed on the sorting's route before the measurement list is used. The reads, model and ambition are the opening surface's §6. Nothing goes to Claude Code yet.

*Former wording, kept:* **Next:** the coherence review's group E, under order B (Ruling 2 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_closing_sitting.md`): **sittings 1 to 4 are done (entries 1552 to 1572), step (1), the 32 rival parts placed, is done (entry 1573), step (2), kind 3, is ruled "A" (entry 1574), and step (3)'s wordings surface has part 1, kinds 2 and 3, ratified (entry 1575), part 2, kind 1, ratified (entry 1576), and part 3, kind 4's first half, ratified (entry 1577); the set is NOT yet ratified.** The closing surface `ratification_surfaces/cowork_coherence_review_closing_surface_2026_12_07.md` §4 (ratified, Ruling 1) and §6 B give the remaining work, in this order [reading: the order is this sitting's; kind 3 first among the specification work because its answer may add edits to the second list]: (2) done: **kind 3** ruled "A" (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_kind_3_sitting.md`); (3) **a second edit list** for kinds 1, 2 and 4 [its wordings surface `ratification_surfaces/cowork_coherence_review_second_edit_list_wordings_surface_2026_12_07.md`: part 1, kinds 2 and 3, ratified (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_second_edit_list_wordings_sitting.md`); part 2, kind 1, ratified (Ruling 2 of the same record; it names the owed contradiction in `FRAMEWORK.md` §3.2, and its §11 item 1 records for step (5) that check C4 is expected to flag the axis's facts no layer reads and §3.2 does not name); part 3, kind 4's first half (`FRAMEWORK.md` and the L0/L1 file), ratified (Ruling 3 of the same record); kind 4's second half (the L2, L3 and axis files, the surface's §18 item 1) is next, added to the same surface and ratified as Ruling 4 of the same record] (§4 items 1 to 3) and for kind 3's ruling (L3's *Publishes* line gains the contradiction as an owed fact pointing at a new open question in the L3 file, with any pointer the seven passages of the kind 3 surface's §2 need), written against the files as the first edit list leaves them (its H4), its words on a wordings surface ratified before they enter it (§4 item 4); (4) its check by a Cowork sitting that wrote none of it; (5) the interface tool `reading_pass/tools/interface_check.py` run again on the files as both lists leave them; (6) a short closing act on which the set is ratified jointly. Then the one Claude Code run applying both lists, after the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below), made by a Claude Code dispatch and verified by a Cowork sitting before that run; then the retrospective, which includes the revision of the working method recorded in the paragraph above. The 55 single-place parts (§4 item 6) are completed on the sorting's route before the measurement list is used. The reads, model and ambition are the opening surface's §6. Nothing goes to Claude Code yet.

*Former wording, kept:* **Next:** the coherence review's group E, under order B (Ruling 2 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_closing_sitting.md`): **sittings 1 to 4 are done (entries 1552 to 1572), step (1), the 32 rival parts placed, is done (entry 1573), step (2), kind 3, is ruled "A" (entry 1574), and step (3)'s wordings surface has part 1, kinds 2 and 3, ratified (entry 1575), and part 2, kind 1, ratified (entry 1576); the set is NOT yet ratified.** The closing surface `ratification_surfaces/cowork_coherence_review_closing_surface_2026_12_07.md` §4 (ratified, Ruling 1) and §6 B give the remaining work, in this order [reading: the order is this sitting's; kind 3 first among the specification work because its answer may add edits to the second list]: (2) done: **kind 3** ruled "A" (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_kind_3_sitting.md`); (3) **a second edit list** for kinds 1, 2 and 4 [its wordings surface `ratification_surfaces/cowork_coherence_review_second_edit_list_wordings_surface_2026_12_07.md`: part 1, kinds 2 and 3, ratified (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_second_edit_list_wordings_sitting.md`); part 2, kind 1, ratified (Ruling 2 of the same record; it names the owed contradiction in `FRAMEWORK.md` §3.2, and its §11 item 1 records for step (5) that check C4 is expected to flag the axis's facts no layer reads and §3.2 does not name); the part for kind 4 is next, added to the same surface and ratified as Ruling 3 of the same record] (§4 items 1 to 3) and for kind 3's ruling (L3's *Publishes* line gains the contradiction as an owed fact pointing at a new open question in the L3 file, with any pointer the seven passages of the kind 3 surface's §2 need), written against the files as the first edit list leaves them (its H4), its words on a wordings surface ratified before they enter it (§4 item 4); (4) its check by a Cowork sitting that wrote none of it; (5) the interface tool `reading_pass/tools/interface_check.py` run again on the files as both lists leave them; (6) a short closing act on which the set is ratified jointly. Then the one Claude Code run applying both lists, after the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below), made by a Claude Code dispatch and verified by a Cowork sitting before that run; then the retrospective, which includes the revision of the working method recorded in the paragraph above. The 55 single-place parts (§4 item 6) are completed on the sorting's route before the measurement list is used. The reads, model and ambition are the opening surface's §6. Nothing goes to Claude Code yet.

*Former wording, kept:* **Next:** the coherence review's group E, under order B (Ruling 2 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_closing_sitting.md`): **sittings 1 to 4 are done (entries 1552 to 1572), step (1), the 32 rival parts placed, is done (entry 1573), step (2), kind 3, is ruled "A" (entry 1574), and step (3)'s wordings surface has part 1, kinds 2 and 3, ratified (entry 1575); the set is NOT yet ratified.** The closing surface `ratification_surfaces/cowork_coherence_review_closing_surface_2026_12_07.md` §4 (ratified, Ruling 1) and §6 B give the remaining work, in this order [reading: the order is this sitting's; kind 3 first among the specification work because its answer may add edits to the second list]: (2) done: **kind 3** ruled "A" (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_kind_3_sitting.md`); (3) **a second edit list** for kinds 1, 2 and 4 [its wordings surface `ratification_surfaces/cowork_coherence_review_second_edit_list_wordings_surface_2026_12_07.md`: part 1, kinds 2 and 3, ratified (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_second_edit_list_wordings_sitting.md`); the parts for kind 1 and kind 4 are next, each added to the same surface and ratified as the next ruling of the same record, and the kind 1 part weighs naming L3's owed contradiction in `FRAMEWORK.md` §3.2 (that surface's §4 item 1)] (§4 items 1 to 3) and for kind 3's ruling (L3's *Publishes* line gains the contradiction as an owed fact pointing at a new open question in the L3 file, with any pointer the seven passages of the kind 3 surface's §2 need), written against the files as the first edit list leaves them (its H4), its words on a wordings surface ratified before they enter it (§4 item 4); (4) its check by a Cowork sitting that wrote none of it; (5) the interface tool `reading_pass/tools/interface_check.py` run again on the files as both lists leave them; (6) a short closing act on which the set is ratified jointly. Then the one Claude Code run applying both lists, after the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below), made by a Claude Code dispatch and verified by a Cowork sitting before that run; then the retrospective, which includes the revision of the working method recorded in the paragraph above. The 55 single-place parts (§4 item 6) are completed on the sorting's route before the measurement list is used. The reads, model and ambition are the opening surface's §6. Nothing goes to Claude Code yet.

*Former wording, kept:* **Next:** the coherence review's group E, under order B (Ruling 2 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_closing_sitting.md`): **sittings 1 to 4 are done (entries 1552 to 1572), step (1), the 32 rival parts placed, is done (entry 1573), and step (2), kind 3, is ruled "A" (entry 1574); the set is NOT yet ratified.** The closing surface `ratification_surfaces/cowork_coherence_review_closing_surface_2026_12_07.md` §4 (ratified, Ruling 1) and §6 B give the remaining work, in this order [reading: the order is this sitting's; kind 3 first among the specification work because its answer may add edits to the second list]: (2) done: **kind 3** ruled "A" (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_kind_3_sitting.md`); (3) **a second edit list** for kinds 1, 2 and 4 (§4 items 1 to 3) and for kind 3's ruling (L3's *Publishes* line gains the contradiction as an owed fact pointing at a new open question in the L3 file, with any pointer the seven passages of the kind 3 surface's §2 need), written against the files as the first edit list leaves them (its H4), its words on a wordings surface ratified before they enter it (§4 item 4); (4) its check by a Cowork sitting that wrote none of it; (5) the interface tool `reading_pass/tools/interface_check.py` run again on the files as both lists leave them; (6) a short closing act on which the set is ratified jointly. Then the one Claude Code run applying both lists, after the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below), made by a Claude Code dispatch and verified by a Cowork sitting before that run; then the retrospective, which includes the revision of the working method recorded in the paragraph above. The 55 single-place parts (§4 item 6) are completed on the sorting's route before the measurement list is used. The reads, model and ambition are the opening surface's §6. Nothing goes to Claude Code yet.

*Former wording, kept:* **Next:** the coherence review's group E, under order B (Ruling 2 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_closing_sitting.md`): **sittings 1 to 4 are done (entries 1552 to 1572), and step (1), the 32 rival parts placed, is done (entry 1573); the set is NOT yet ratified.** The closing surface `ratification_surfaces/cowork_coherence_review_closing_surface_2026_12_07.md` §4 (ratified, Ruling 1) and §6 B give the remaining work, in this order [reading: the order is this sitting's; kind 3 first among the specification work because its answer may add edits to the second list]: (2) **kind 3** (`FRAMEWORK.md` §6.8, B5 and §8.4 against L3's charter and the L3 file: whether L3 publishes a contradiction) **on a small decision surface of its own**; (3) **a second edit list** for kinds 1, 2 and 4 (§4 items 1 to 3), written against the files as the first edit list leaves them (its H4), its words on a wordings surface ratified before they enter it (§4 item 4); (4) its check by a Cowork sitting that wrote none of it; (5) the interface tool `reading_pass/tools/interface_check.py` run again on the files as both lists leave them; (6) a short closing act on which the set is ratified jointly. Then the one Claude Code run applying both lists, after the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below), made by a Claude Code dispatch and verified by a Cowork sitting before that run; then the retrospective, which includes the revision of the working method recorded in the paragraph above. The 55 single-place parts (§4 item 6) are completed on the sorting's route before the measurement list is used. The reads, model and ambition are the opening surface's §6. Nothing goes to Claude Code yet.

*Former wording, kept:* **Next:** the coherence review's group E, under order B (Ruling 2 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_closing_sitting.md`): **sittings 1 to 4 are done (entries 1552 to 1572); the set is NOT yet ratified.** The closing surface `ratification_surfaces/cowork_coherence_review_closing_surface_2026_12_07.md` §4 (ratified, Ruling 1) and §6 B give the work, in this order [reading: the order is this sitting's; kind 3 first among the specification work because its answer may add edits to the second list]: (1) **the 32 unplaced "rules otherwise" parts placed** in `reading_pass/research_sorting.md`'s destination cells (§4 item 5), each read at its row, from the list in `records/cowork/edit_lists/rival_chains_joint_ratification_2026_12_07.md` §4 item 3; (2) **kind 3** (`FRAMEWORK.md` §6.8, B5 and §8.4 against L3's charter and the L3 file: whether L3 publishes a contradiction) **on a small decision surface of its own**; (3) **a second edit list** for kinds 1, 2 and 4 (§4 items 1 to 3), written against the files as the first edit list leaves them (its H4), its words on a wordings surface ratified before they enter it (§4 item 4); (4) its check by a Cowork sitting that wrote none of it; (5) the interface tool `reading_pass/tools/interface_check.py` run again on the files as both lists leave them; (6) a short closing act on which the set is ratified jointly. Then the one Claude Code run applying both lists, after the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below), made by a Claude Code dispatch and verified by a Cowork sitting before that run; then the retrospective, which includes the revision of the working method recorded in the paragraph above. The 55 single-place parts (§4 item 6) are completed on the sorting's route before the measurement list is used. The reads, model and ambition are the opening surface's §6. Nothing goes to Claude Code yet.

*Former wording, kept:* **Next:** the coherence review's group E: **sitting 1, the edit list, is written, ratified and checked, its two staleness fixes checked too (entries 1552 to 1562); sitting 2, the interface check (items 12 and 13), is done (entries 1563 to 1570, the record's §5 to §11); sitting 3, the rival chains, is done (entry 1571). Sitting 4, the closing surface, is next.** Its inputs are the interface-check record `records/cowork/edit_lists/interface_check_joint_ratification_2026_12_07.md` (§5.4 and §7 to §11) and the rival-chains record `records/cowork/edit_lists/rival_chains_joint_ratification_2026_12_07.md` (§4 and §5), with the edit list `records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md`; on it the set is ratified jointly, as the former wording below from *"Sitting 4"* says. The applier run on the list also waits for the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below), made by a Claude Code dispatch and verified by a Cowork sitting before that run [reading: whether the extension goes in the one Claude Code run after sitting 4 or in a run before it is the dispatch writer's]. Then the Claude Code work and the retrospective, as the former wordings below say; the retrospective includes the revision of the working method recorded in the paragraph above. Nothing goes to Claude Code yet.

*Former wording, kept:* **Next:** the coherence review's group E: **sitting 1, the edit list, is written, ratified and checked, its two staleness fixes checked too (entries 1552 to 1562); sitting 2, the interface check (items 12 and 13), is done: its tool work (entries 1563 to 1565), and the per-file list read for `FRAMEWORK.md` and the L0/L1 file (entry 1566, the record's §7), the L2 file (entry 1567, §8), the L3 file in two parts (entries 1568 and 1569, §9 and §10) and the axis file (entry 1570, §11). Sitting 3, the rival chains, is next.** The record `records/cowork/edit_lists/interface_check_joint_ratification_2026_12_07.md` carries the interface check's findings (§5.4) and the list's items (§7 to §11), for sitting 4's closing surface. **Sitting 3, the rival chains**, as the former wording below from *"Then sitting 2"* says: a tool lists the rows of `reading_pass/research_sorting.md` classed "Alternative path or building block" or "Our current method rules otherwise" with their destinations, and flags any that sit in none of the three places (declared parallel method, kept out with a written reason, measurement), with a declared hand sample; its reads, model and ambition are the opening surface's §6 (§2 item 31) [reading: so ruling 5 of 2026-11-27 (§2 item 9) is met by that surface, and no new decision surface on the reads is owed before it; the sitting checks this at the surface first]. The applier run on the list also waits for the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below), made by a Claude Code dispatch and verified by a Cowork sitting before that run [reading: whether the extension goes in the one Claude Code run after sitting 4 or in a run before it is the dispatch writer's]. Then sitting 4, the closing surface, the Claude Code work and the retrospective, as the former wordings below say; the retrospective includes the revision of the working method recorded in the paragraph above. Nothing goes to Claude Code yet.

*Former wording, kept:* **Next:** the coherence review's group E: **sitting 1, the edit list, is written, ratified and checked, its two staleness fixes checked too (entries 1552 to 1562); sitting 2, the interface check (items 12 and 13), is under way: its first portion and both parts of its second portion's tool work are done (entries 1563 to 1565), and the per-file list is read for `FRAMEWORK.md` and the L0/L1 file (entry 1566, the record's §7), for the L2 file (entry 1567, the record's §8), and for the L3 file, in two parts (entries 1568 and 1569, the record's §9 and §10); what remains of it is reading the axis file's 216 rows.** The list `records/cowork/edit_lists/per_file_list_joint_ratification_2026_12_07.md` (871 sentences, generated by `reading_pass/tools/per_file_list.py` over the files as the edit list leaves them; the record `records/cowork/edit_lists/interface_check_joint_ratification_2026_12_07.md` §6) is read, one file or more per Cowork sitting as capacity allows, judged out loud: each listed sentence read at its lines in container copies the replay `reading_pass/tools/replay_edit_list.py` makes, against the charters in `FRAMEWORK.md` §5, and placed as one of: names a fact under its charter name and consistently; names a fact under a name the charter does not carry; names a fact or a read the source's charter does not publish or the reader's consume line does not carry; or names a layer and no fact of it. Only the sentences in the second and third classes are written up, each with its lines and what the charter says; the record's §5.4 items 3, 5 and 7 and its *Seen in passing* paragraph are read with the file they concern. The results go to the record, as §11 onward (§7.3's note on S-13's census stance, §5.4 item 7, the second half of its *Seen in passing* and §10.3's last note read with the axis file), and then to sitting 4's closing surface. The applier run on the list also waits for the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below), made by a Claude Code dispatch and verified by a Cowork sitting before that run [reading: whether the extension goes in the one Claude Code run after sitting 4 or in a run before it is the dispatch writer's]. Then sittings 3 and 4, the Claude Code work and the retrospective, as the former wordings below say; the retrospective includes the revision of the working method recorded in the paragraph above. Nothing goes to Claude Code yet.

*Former wording, kept:* **Next:** the coherence review's group E: **sitting 1, the edit list, is written, ratified and checked, its two staleness fixes checked too (entries 1552 to 1562); sitting 2, the interface check (items 12 and 13), is under way: its first portion and both parts of its second portion's tool work are done (entries 1563 to 1565), and the per-file list is read for `FRAMEWORK.md` and the L0/L1 file (entry 1566, the record's §7), for the L2 file (entry 1567, the record's §8), and for the L3 file's rows 1 to 168 (entry 1568, the record's §9); what remains of it is reading the L3 file's rows 169 to 343 and the axis file's rows.** The list `records/cowork/edit_lists/per_file_list_joint_ratification_2026_12_07.md` (871 sentences, generated by `reading_pass/tools/per_file_list.py` over the files as the edit list leaves them; the record `records/cowork/edit_lists/interface_check_joint_ratification_2026_12_07.md` §6) is read, one file or more per Cowork sitting as capacity allows, judged out loud: each listed sentence read at its lines in container copies the replay `reading_pass/tools/replay_edit_list.py` makes, against the charters in `FRAMEWORK.md` §5, and placed as one of: names a fact under its charter name and consistently; names a fact under a name the charter does not carry; names a fact or a read the source's charter does not publish or the reader's consume line does not carry; or names a layer and no fact of it. Only the sentences in the second and third classes are written up, each with its lines and what the charter says; the record's §5.4 items 3, 5 and 7 and its *Seen in passing* paragraph are read with the file they concern. The results go to the record, as §10 onward (§7.3's, §8.3's and §9.3's notes for the later sittings read with them), and then to sitting 4's closing surface. The applier run on the list also waits for the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below), made by a Claude Code dispatch and verified by a Cowork sitting before that run [reading: whether the extension goes in the one Claude Code run after sitting 4 or in a run before it is the dispatch writer's]. Then sittings 3 and 4, the Claude Code work and the retrospective, as the former wordings below say; the retrospective includes the revision of the working method recorded in the paragraph above. Nothing goes to Claude Code yet.

*Former wording, kept:* **Next:** the coherence review's group E: **sitting 1, the edit list, is written, ratified and checked, its two staleness fixes checked too (entries 1552 to 1562); sitting 2, the interface check (items 12 and 13), is under way: its first portion and both parts of its second portion's tool work are done (entries 1563 to 1565), and the per-file list is read for `FRAMEWORK.md` and the L0/L1 file (entry 1566, the record's §7) and for the L2 file (entry 1567, the record's §8); what remains of it is reading the list's rows for the L3 and axis files.** The list `records/cowork/edit_lists/per_file_list_joint_ratification_2026_12_07.md` (871 sentences, generated by `reading_pass/tools/per_file_list.py` over the files as the edit list leaves them; the record `records/cowork/edit_lists/interface_check_joint_ratification_2026_12_07.md` §6) is read, one file or more per Cowork sitting as capacity allows, judged out loud: each listed sentence read at its lines in container copies the replay `reading_pass/tools/replay_edit_list.py` makes, against the charters in `FRAMEWORK.md` §5, and placed as one of: names a fact under its charter name and consistently; names a fact under a name the charter does not carry; names a fact or a read the source's charter does not publish or the reader's consume line does not carry; or names a layer and no fact of it. Only the sentences in the second and third classes are written up, each with its lines and what the charter says; the record's §5.4 items 3, 5 and 7 and its *Seen in passing* paragraph are read with the file they concern. The results go to the record, as §9 onward (§7.3's and §8.3's notes for the later sittings read with them), and then to sitting 4's closing surface. The applier run on the list also waits for the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below), made by a Claude Code dispatch and verified by a Cowork sitting before that run [reading: whether the extension goes in the one Claude Code run after sitting 4 or in a run before it is the dispatch writer's]. Then sittings 3 and 4, the Claude Code work and the retrospective, as the former wordings below say; the retrospective includes the revision of the working method recorded in the paragraph above. Nothing goes to Claude Code yet.

*Former wording, kept:* **Next:** the coherence review's group E: **sitting 1, the edit list, is written, ratified and checked, its two staleness fixes checked too (entries 1552 to 1562); sitting 2, the interface check (items 12 and 13), is under way: its first portion and both parts of its second portion's tool work are done (entries 1563 to 1565), and the per-file list is read for `FRAMEWORK.md` and the L0/L1 file (entry 1566, the record's §7); what remains of it is reading the list's rows for the L2, L3 and axis files.** The list `records/cowork/edit_lists/per_file_list_joint_ratification_2026_12_07.md` (871 sentences, generated by `reading_pass/tools/per_file_list.py` over the files as the edit list leaves them; the record `records/cowork/edit_lists/interface_check_joint_ratification_2026_12_07.md` §6) is read, one file or more per Cowork sitting as capacity allows, judged out loud: each listed sentence read at its lines in container copies the replay `reading_pass/tools/replay_edit_list.py` makes, against the charters in `FRAMEWORK.md` §5, and placed as one of: names a fact under its charter name and consistently; names a fact under a name the charter does not carry; names a fact or a read the source's charter does not publish or the reader's consume line does not carry; or names a layer and no fact of it. Only the sentences in the second and third classes are written up, each with its lines and what the charter says; the record's §5.4 items 3, 5 and 7 and its *Seen in passing* paragraph are read with the file they concern. The results go to the record, as §8 onward (§7.3's notes for the later sittings read with them), and then to sitting 4's closing surface. The applier run on the list also waits for the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below), made by a Claude Code dispatch and verified by a Cowork sitting before that run [reading: whether the extension goes in the one Claude Code run after sitting 4 or in a run before it is the dispatch writer's]. Then sittings 3 and 4, the Claude Code work and the retrospective, as the former wordings below say; the retrospective includes the revision of the working method recorded in the paragraph above. Nothing goes to Claude Code yet.

*Former wording, kept:* **Next:** the coherence review's group E: **sitting 1, the edit list, is written, ratified and checked, its two staleness fixes checked too (entries 1552 to 1562); sitting 2, the interface check (items 12 and 13), is under way: its first portion and both parts of its second portion's tool work are done (entries 1563 to 1565); what remains of it is reading the per-file list.** The list `records/cowork/edit_lists/per_file_list_joint_ratification_2026_12_07.md` (871 sentences, generated by `reading_pass/tools/per_file_list.py` over the files as the edit list leaves them; the record `records/cowork/edit_lists/interface_check_joint_ratification_2026_12_07.md` §6) is read, one file or more per Cowork sitting as capacity allows, judged out loud: each listed sentence read at its lines in container copies the replay `reading_pass/tools/replay_edit_list.py` makes, against the charters in `FRAMEWORK.md` §5, and placed as one of: names a fact under its charter name and consistently; names a fact under a name the charter does not carry; names a fact or a read the source's charter does not publish or the reader's consume line does not carry; or names a layer and no fact of it. Only the sentences in the second and third classes are written up, each with its lines and what the charter says; the record's §5.4 items 3, 5 and 7 and its *Seen in passing* paragraph are read with the file they concern. The results go to the record, as §7 onward, and then to sitting 4's closing surface. The applier run on the list also waits for the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below), made by a Claude Code dispatch and verified by a Cowork sitting before that run [reading: whether the extension goes in the one Claude Code run after sitting 4 or in a run before it is the dispatch writer's]. Then sittings 3 and 4, the Claude Code work and the retrospective, as the former wordings below say; the retrospective includes the revision of the working method recorded in the paragraph above. Nothing goes to Claude Code yet.

*Former wording, kept:* **Next:** the coherence review's group E: **sitting 1, the edit list, is written, ratified and checked, its two staleness fixes checked too (entries 1552 to 1562); sitting 2, the interface check (items 12 and 13), is under way: its first portion and the first part of its second portion are done (entries 1563 and 1564), and the per-file list is next.** The tool `reading_pass/tools/interface_check.py` is now established at every row and for C1 to C4 and GAP, and its thirteen findings are read at their sources (the record `records/cowork/edit_lists/interface_check_joint_ratification_2026_12_07.md` §5). A new Cowork sitting, on container copies the replay `reading_pass/tools/replay_edit_list.py` makes, writes the per-file list of statements in each of the five specification files that name another layer's facts, by a second small tool checked once by hand before it carries load (§2 item 16, #19), and reads each listed statement at its source against the charters in `FRAMEWORK.md` §5; the record's §5.4 items 3, 5 and 7 and its *Seen in passing* paragraph are inputs to it. It judges its capacity out loud before reading and may split at a verified stop. The applier run on the list also waits for the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below), made by a Claude Code dispatch and verified by a Cowork sitting before that run [reading: whether the extension goes in the one Claude Code run after sitting 4 or in a run before it is the dispatch writer's]. Then sittings 3 and 4, the Claude Code work and the retrospective, as the former wordings below say; the retrospective includes the revision of the working method recorded in the paragraph above. Nothing goes to Claude Code yet.

*Former wording, kept:* **Next:** the coherence review's group E: **sitting 1, the edit list, is written, ratified and checked, its two staleness fixes checked too (entries 1552 to 1562); sitting 2, the interface check (items 12 and 13), is under way: its first portion is done (entry 1563), and its second portion is next.** The replay `reading_pass/tools/replay_edit_list.py` reproduces the edit list's §0 H4, and the tool `reading_pass/tools/interface_check.py` is established at the L1-to-L2 boundary only (the record is `records/cowork/edit_lists/interface_check_joint_ratification_2026_12_07.md`, its §2 saying what is and is not established). A new Cowork sitting, on container copies the replay makes, checks by hand the parse at every other row of the boundary table and checks C3 and C4 before any of their findings carries load (§2 item 16, #19); runs the full check; reads each finding at its source; and writes the per-file list of statements naming another layer's facts, as the former wording of entry 1551's Next line below gives it from *"Then sitting 2"* on. It judges its capacity out loud before reading and may split again at a verified stop. The applier run on the list also waits for the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below), made by a Claude Code dispatch and verified by a Cowork sitting before that run [reading: whether the extension goes in the one Claude Code run after sitting 4 or in a run before it is the dispatch writer's]. Then sittings 3 and 4, the Claude Code work and the retrospective, as the former wordings below say. Nothing goes to Claude Code yet.

*Former wording, kept:* **Next:** the coherence review's group E: **sitting 1, the edit list, is written, ratified and checked, its two staleness fixes checked too (entries 1552 to 1562); sitting 2, the interface check (items 12 and 13), is next**, as the former wording of entry 1551's Next line below gives it from *"Then sitting 2"* on, on container copies that carry the edit list (its 63 edits replayed from its own text; the five after-blobs are its §0's H4). The applier run on the list also waits for the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below), made by a Claude Code dispatch and verified by a Cowork sitting before that run [reading: whether the extension goes in the one Claude Code run after sitting 4 or in a run before it is the dispatch writer's]. Then sittings 3 and 4, the Claude Code work and the retrospective, as the former wordings below say. Nothing goes to Claude Code yet.

*Former wording, kept:* **Next:** the coherence review's group E: **sitting 1, the edit list, is written, ratified and checked (entries 1552 to 1561); sitting 2, the interface check (items 12 and 13), is next**, as the former wording of entry 1551's Next line below gives it from *"Then sitting 2"* on, on container copies that carry the edit list (its 63 edits replayed from its own text; the five after-blobs are its §0's H4). That sitting, or any later Cowork sitting other than the one that wrote entry 1561, first checks the two staleness fixes entry 1561 made in the edit list (§A.7's last sentence and §B item 3's last sentence) and records the check in the list's banner (the lighter applier-run instruction's §1 check 0 asks for a check after the latest correction). The applier run on the list also waits for the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below), made by a Claude Code dispatch and verified by a Cowork sitting before that run [reading: whether the extension goes in the one Claude Code run after sitting 4 or in a run before it is the dispatch writer's]. Then sittings 3 and 4, the Claude Code work and the retrospective, as the former wordings below say. Nothing goes to Claude Code yet.

*Former wording, kept:* **Next:** the coherence review's group E, sitting 1, the edit list: **its §0 is written (entry 1560), so the check of the whole file is next.** A Cowork sitting that wrote none of `records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md` checks the whole file and records its check in its banner (`records/cc/instructions/cc_instruction_applier_run_lighter_2026_11_30.md` §1 check 0), with §0 checked at the objects as that §0 states. The run itself also waits for the applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`; the Owed item below), made by a Claude Code dispatch of its own and verified by a Cowork sitting before the applier run [reading: the order]. Then sittings 2 to 4, the Claude Code work and the retrospective, as the former wordings below say. Nothing goes to Claude Code yet.

*Former wording, kept:* **Next:** the coherence review's group E, sitting 1, the edit list: **every part is written and ratified, so §0 of the edit list is next, then the check of the whole file.** Parts 1 to 5 are landed (entries 1552 to 1559) in `records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md`, and the words of parts 2 to 5 and the standard amendment note are ratified (Rulings 1 to 8 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_edit_list_wordings_sitting.md`). A new Cowork sitting writes the list's §0, the run's header under route C (H1, H3, H4, a short H5, H7 and H8, as `records/cc/instructions/cc_instruction_applier_run_lighter_2026_11_30.md` §0 defines them, read at that §0), against the five specification files as they then stand: it stages them, checks each against the modification time the list's §A records, and re-derives each expected blob of H4 by replaying the list's own edits on copies (the figures each part's §1 block records are the comparison: part 2 item 7 for `FRAMEWORK.md` and the L0/L1 file; part 3 item 7 for L2; part 4's remaining sites item 7 for L3; part 5's later portion item 8 for the axis file, blob `6ff375c61716f4d7637d3ecd6c0b5b4b4efc3b12`). It judges its capacity out loud before reading, checks §0 as a pass of its own and lands it. Then a Cowork sitting that wrote none of the list checks the whole file and records its check there (that instruction, §1 check 0). Then sittings 2 to 4, one Claude Code run and the retrospective, unchanged, as the former wordings below say. Nothing goes to Claude Code yet.
*Former wording, kept:* **Next:** the coherence review's group E, sitting 1, the edit list, continues: **part 5's later portion is next, the voice-leading axis file's sites AX-6 to AX-11 of the inventory, with AX-? written at C-20 together with AX-10** (AX-? was settled by entry 1558's sitting; the edit list's §1, part 5, first portion, item 1). Parts 1 to 4 and part 5's first portion (AX-1 to AX-5, Edits 48 to 53) are landed (entries 1552 to 1558) in `records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md`, and the words of parts 2 to 4, of part 5's first portion and the standard amendment note are ratified (Rulings 1 to 7 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_edit_list_wordings_sitting.md`). A new Cowork sitting reads the edit list's §A.5, §B, §C and §1's block for part 5's first portion (as the model), the wordings surface's §3 and §29's opening paragraphs and one of its places (as the model of a section) and its §31 (three sentences found for this portion: VC-2 (c) at line 1297, §10's closing list at line 1330, PW-3's *Premise* at line 1195), and the records and surfaces only at the lines and sections the rows of §A.5 cite (the group B and group D records; B's surface §2.3 A and §3.2; D's surface §5 items 3 to 5); re-locates each site through `reading_pass/tools/gen_spec_index.py` (all five specification files staged) or a container search for a section; the axis file is not yet edited on disk, so its current texts are found in the file as staged, with Edits 48 to 53 replayed first from the edit list's own text (the replay gives blob `cfb1f79e4c5a221dfd073c10d80a42df97a338da`); writes the edits into the edit list's §2 under a heading *Part 5 — the voice-leading axis file, later portion*, numbered on from Edit 54, and its proposed words, filled into the ratified note form, into the wordings surface as a section of its own from §34, the words to be Ruling 8 of the wordings record. It judges its capacity out loud before reading; the portion may be split at a verified stop. It checks both as a pass of its own, lands them, and delivers that section whole as text that asks nothing; the question follows in a later turn. When part 5 is ratified, §0 of the edit list is written and a Cowork sitting that wrote none of it checks the whole file. Then sittings 2 to 4, one Claude Code run and the retrospective, unchanged, as the former wordings below say. Nothing goes to Claude Code yet.
*Former wording, kept:* **Next:** the coherence review's group E, sitting 1, the edit list, continues: **part 5 is next, the voice-leading axis file (sites AX-1 to AX-11 of the inventory, and the one unsettled site, AX-?, settled first)**. Parts 1 to 4 are landed (entries 1552 to 1557) in `records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md`, and the words of parts 2 to 4 and the standard amendment note are ratified (Rulings 1 to 6 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_edit_list_wordings_sitting.md`; the note form is the wordings surface's §3). A new Cowork sitting reads the edit list's §A.5, §B, §C and §1 (the declarations of part 4's remaining sites, as the model), the wordings surface's §3 and §24's opening paragraphs and one of its places (as the model of a part's section), and the records and surfaces only at the lines and sections the rows of §A.5 cite (the group A, group B and group D records, and their surfaces' §4.3 B, §2.3 A, §3.2, §7 and §5; for AX-?, the opening surface's §3 item 6); settles AX-? first, from B's surface §7 and the opening surface's §3 item 6, and declares it; re-locates each site through `reading_pass/tools/gen_spec_index.py` (one `id:` term per search; it needs all five specification files staged) or a container search for a section; no earlier part edits the axis file, so its current texts are found in the file as staged at §A's modification time; writes the edits into the edit list's §2 under a heading *Part 5 — the voice-leading axis file*, numbered on from Edit 48, and its proposed words, filled into the ratified note form, into the wordings surface as a section of its own from §29, the words to be Ruling 7 of the wordings record. It judges its capacity out loud before reading; the part may be split at a verified stop. It checks both as a pass of its own, lands them, and delivers that section whole as text that asks nothing; the question follows in a later turn. When part 5 is ratified, §0 of the edit list is written and a Cowork sitting that wrote none of it checks the whole file. Then sittings 2 to 4, one Claude Code run and the retrospective, unchanged, as the former wordings below say. Nothing goes to Claude Code yet.
*Former wording, kept:* **Next:** the coherence review's group E, sitting 1, the edit list, continues: **part 4's remaining sites are next, the L3 file's sites L3-12 to L3-18 of the inventory**. Parts 1 to 3 and part 4's sites L3-1 to L3-11 are landed (entries 1552 to 1556) in `records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md`, and the words of parts 2 and 3, of part 4's first half (Edits 28 to 33), of its second half's first portion (Edits 34 to 39, sites L3-7 to L3-11) and the standard amendment note are ratified (Rulings 1 to 5 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_edit_list_wordings_sitting.md`; the note form is the wordings surface's §3). A new Cowork sitting reads the edit list's §A.4 (rows L3-12 to L3-18), §B, §C and §1 (the declarations of part 4's second half, first portion, as the model), the wordings surface's §3 and §19's opening paragraphs and one of its places (as the model of a part's section), and the records and surfaces only at the lines and sections the rows L3-12 to L3-18 of §A.4 cite; re-locates each site through `reading_pass/tools/gen_spec_index.py` (one `id:` term per search; it needs all five specification files staged); replays Edits 28 to 39 from the edit list's own text onto a copy of the L3 file (blob `c2dc2766fd4e626dada1fc014a92d7a3c36b2543` after them, the list's §1) so each new current text is found in the file as those edits leave it; writes the edits into the edit list's §2 under a heading *Part 4 — the L3 file, second half, remaining sites (L3-12 to L3-18)*, numbered on from Edit 40, and its proposed words, filled into the ratified note form, into the wordings surface as a section of its own from §24, the words to be Ruling 6 of the wordings record. L3-15 carries the item 9 record's lines 44 and 45, which the banner sentence ratified at Edit 28 depends on; L3-16 follows the item 1 settlement's ratified words (§4.3, as fitted at §9.7); L3-18 writes into OQ-L3-2 the two carried candidates that Edit 39 points at (de Clercq's vocabulary and the inverted-dominant convention attributed to Kostka and Payne). It judges its capacity out loud before reading; checks both as a pass of its own, lands them, and delivers that section whole as text that asks nothing; the question follows in a later turn. After landing it judges out loud whether part 5 fits. Then part 5, and sittings 2 to 4, one Claude Code run and the retrospective, unchanged, as the former wordings below say. Nothing goes to Claude Code yet.
*Former wording, kept:* **Next:** the coherence review's group E, sitting 1, the edit list, continues: **part 4's second half is next, the L3 file's sites L3-7 to L3-18 of the inventory**. Parts 1 to 3 and part 4's first half are landed (entries 1552 to 1555) in `records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md`, and the words of parts 2 and 3, of part 4's first half (Edits 28 to 33, sites L3-1 to L3-6) and the standard amendment note are ratified (Rulings 1 to 4 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_edit_list_wordings_sitting.md`; the note form is the wordings surface's §3). A new Cowork sitting reads the edit list's §A.4, §B, §C and §1 (part 4 first half's declarations, as the model), the wordings surface's §3 and §14's opening paragraphs and one of its places (as the model of a part's section), and the records and surfaces only at the lines and sections the rows L3-7 to L3-18 of §A.4 cite; re-locates each site through `reading_pass/tools/gen_spec_index.py` (one `id:` term per search; it needs all five specification files staged); writes the edits into the edit list's §2 under a heading *Part 4 — the L3 file, second half*, numbered on from Edit 34, and its proposed words, filled into the ratified note form, into the wordings surface as a section of its own, the words to be Ruling 5 of the wordings record. L3-15 carries the item 9 record's lines 44 and 45, which the banner sentence ratified at Edit 28 depends on; L3-16 follows the item 1 settlement's ratified words (§4.3, as fitted at §9.7). It judges its capacity out loud before reading: the half may be split again at a verified stop, the finding 4 part (ii) sites L3-7 to L3-11 being the heavy ones. It checks both as a pass of its own, lands them, and delivers that section whole as text that asks nothing; the question follows in a later turn. After landing it judges out loud whether part 5 fits. Then part 5, and sittings 2 to 4, one Claude Code run and the retrospective, unchanged, as the former wordings below say. Nothing goes to Claude Code yet.
*Former wording, kept:* **Next:** the coherence review's group E, sitting 1, the edit list, continues: **part 4 is next, the L3 file (sites L3-1 to L3-18 of the inventory)**. Parts 1 to 3 are landed (entries 1552 to 1554) in `records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md`, and the words of parts 2 and 3 and the standard amendment note are ratified (Rulings 1 to 3 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_edit_list_wordings_sitting.md`; the note form is the wordings surface's §3). A new Cowork sitting reads the edit list's §A.4, §B, §C and §1 (part 3's declarations, as the model), the wordings surface's §3 and §9's opening paragraphs and one of its places (as the model of a part's section), and the records and surfaces only at the lines and sections the rows of §A.4 cite; re-locates each site through `reading_pass/tools/gen_spec_index.py` (it needs all five specification files staged); writes the part's edits into the edit list's §2 under a heading *Part 4*, numbered on from Edit 28, and its proposed words, filled into the ratified note form, into the wordings surface as a section of its own, the words to be Ruling 4 of the wordings record. L3-6 follows F-7's ratified words (§4.2), and L3-16 the item 1 settlement's ratified words (§4.3, as fitted at §9.7). It checks both as a pass of its own, lands them, and delivers that section whole as text that asks nothing; the question follows in a later turn. After landing a part it judges out loud whether the next part fits. Then part 5, and sittings 2 to 4, one Claude Code run and the retrospective, unchanged, as the former wordings below say. Nothing goes to Claude Code yet.
*Former wording, kept:* **Next:** the coherence review's group E, sitting 1, the edit list, continues: **part 3 is next, the L2 file (sites L2-1 to L2-18 of the inventory)**. Parts 1 and 2 are landed (entries 1552 and 1553) in `records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md`, and part 2's words and the standard amendment note are ratified (Rulings 1 and 2 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_edit_list_wordings_sitting.md`; the note form is the wordings surface's §3). A new Cowork sitting reads the edit list's §A.3, §B, §C and §1 (part 2's declarations, as the model), the wordings surface's §3 and §4.1 (as the model of a part's section), and the records and surfaces only at the lines and sections the rows of §A.3 cite; re-locates each site through `reading_pass/tools/gen_spec_index.py`; writes the part's edits into the edit list's §2 under a heading *Part 3*, numbered on from Edit 10, and its proposed words, filled into the ratified note form, into `ratification_surfaces/cowork_coherence_review_edit_list_wordings_surface_2026_12_07.md` as a section of its own, the words to be Ruling 3 of the wordings record; settles §B item 3 (the notes beside L2-S24) and declares it; checks both as a pass of its own, lands them, and delivers that section whole as text that asks nothing; the question follows in a later turn. After landing a part it judges out loud whether the next part fits. Then parts 4 and 5, and sittings 2 to 4, one Claude Code run and the retrospective, unchanged, as the former wordings below say. Nothing goes to Claude Code yet.
*Former wording, kept:* **Next:** the coherence review's group E, sitting 1, the edit list, continues: **part 2 is next, `FRAMEWORK.md` and the L0/L1 file (sites F-1 to F-7, L01-1 and L01-2 of the inventory)**. Part 1, the inventory of every owed site with its location and its source of words, is landed (entry 1552) in `records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md`; its §C gives the five parts (2: `FRAMEWORK.md` and L0/L1; 3: L2; 4: L3; 5: the axis file, its one unsettled site settled first) and how each is done. A new Cowork sitting reads that file's §A.1, §A.2, §B and §C, and the nine records and their surfaces only at the lines and sections the rows cite; re-locates each site through `reading_pass/tools/gen_spec_index.py`; writes the part's edits into the edit list's §2 and its proposed words, with the one standard amendment-note form (§B item 1), into `ratification_surfaces/cowork_coherence_review_edit_list_wordings_surface_2026_12_07.md` as a section of its own; checks both as a pass of its own, lands them, and delivers that section whole as text that asks nothing; the questions follow one per turn. After landing a part it judges out loud whether the next part fits. Then, unchanged: sitting 2, the interface check (items 12 and 13); sitting 3, the rival chains; sitting 4, the closing surface; one Claude Code run; the retrospective, as the former wording below says from *"Then sitting 2"* on. Nothing goes to Claude Code yet.
*Former wording, kept:* **Next:** the coherence review's group E is under way: its split across sittings was set out to the user on 2026-12-07 and accepted (his words, 13:26: *"probably ok, cannot judge"*; entry 1551). Order of work only, following procedure A's reason that the chain is checked as it will stand. **Sitting 1 is next: the edit list.** A new Cowork sitting gathers every edit the nine group A to D ruling records (`records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_*_sitting.md`) send to "an edit list at the joint ratification", with the wordings their surfaces propose (`ratification_surfaces/cowork_coherence_review_*_surface_2026_12_07.md`, about 205 KB together, read only at the ranges the records cite), into one edit-list file under `records/cowork/edit_lists/`, on the model of `edit_list_axis_consume_and_profiles_2026_12_02.md`: each site found through `reading_pass/tools/gen_spec_index.py`, exact wording given, each former wording kept (#12). Where a record says the wording is fixed only in the edit list, those wordings go to a wordings surface for ratification, as on 2026-12-02. It judges its capacity out loud before reading; the list may be split by specification file across two sittings. It checks the list as a pass of its own, lands it, and delivers the wordings surface whole as text that asks nothing; the questions follow one per turn. **Then sitting 2, the interface check (items 12 and 13)**, by a new small tool run on container copies that carry the edit list: it reads the bold consumed and published facts of the charters in `FRAMEWORK.md` §5 and its boundary table, and checks that every fact in a table row is published by that row's source layer; that every layer reads only from layers with a row to it; that no fact is published by two layers, read per parallel method where one is declared (Ruling 3 of the group B record); and that every published fact is read or declared an end product; it also lists, per specification file, the statements naming another layer's facts, to be read at the source. A short alias list is written by hand; the tool is checked once against a hand result for the L1-to-L2 boundary before it carries load (§2 item 16, #19); the boundary contracts themselves are a subject of the same surface. **Sitting 3, the rival chains**: a tool lists the rows of `reading_pass/research_sorting.md` classed "Alternative path or building block" or "Our current method rules otherwise" with their destinations, and flags any that sit in none of the three places (declared parallel method, kept out with a written reason, measurement), with a declared hand sample; it may join sitting 2 if capacity allows. **Sitting 4, the closing surface**: the set ratified jointly. **Then one Claude Code run** applying the edit list and carrying the Owed items below, and [reading] the staleness fixes of audit findings 10, 11 and 16's L2 half; then the phase's retrospective. The reads, model and ambition are the opening surface's §6. Nothing goes to Claude Code yet.
*Former wording, kept:* **Next:** the coherence review's group D is closed: item 11 is ruled (entry 1550; Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_d_item_11_sitting.md`). By procedure A (§2 item 31), **group E is next: the opening surface's §3 items 12 and 13 — the specification set ratified jointly, the chosen chain against rival chains, with the interface check by tool; and the boundary contracts of `FRAMEWORK.md` §5 as a subject of the review**. Item 12 also gathers every edit list the group A to D rulings owe into the specifications. Before writing, a new Cowork sitting reads the opening surface's §2 items 1 to 4, §3 items 12 and 13 and §5 (procedure A's joint ratification and interface check), judges out loud how the joint ratification is to be split across sittings and what tool the interface check needs (the standing file §2 item 16), and puts that split, as a plain account with no menu unless a real choice remains, before any surface. The reads, model and ambition are the opening surface's §6. Nothing goes to Claude Code for this yet. The next Claude Code dispatch, whatever it is, carries the `defense_share.json` regeneration and the grading-tool row (the Owed items below).
*Former wording, kept:* **Next:** the coherence review's group C is closed: finding 4's part (ii) is ruled (entry 1549; Rulings 1 and 2 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_10_finding_4_part_ii_sitting.md`). By procedure A (§2 item 31), **group D is next: the opening surface's §3 item 11, part-writing's and chord voicing's remaining gaps** (their *Premise* says no read source gives a usable procedure; the leads named are the rule set's source at PW-3 (b) and Quick and Hudak 2012, at the axis file's shape statements 6 and 7, PW-3 and VC-2; surface 6 §4 sends Quick and Hudak to the comparison with the research compilation). A new Cowork sitting reads item 11 at the opening surface and its homes at the cited lines only, through `reading_pass/tools/gen_spec_index.py`, checks the ledger and sorting rows by identifier first (§2 item 26 and item 5 of the opening surface's §6), lists `C:\s\ms-antigravity\external_documents\` to find the papers held, judges its capacity out loud before writing (the research reads included), and writes, checks as a pass of its own, lands and delivers the surface whole as text that asks nothing; the questions follow one per turn. The reads, model and ambition are the opening surface's §6. Nothing goes to Claude Code for this. The next Claude Code dispatch, whatever it is, carries the `defense_share.json` regeneration and the grading-tool row (the Owed items below).
*Former wording, kept:* **Next:** the coherence review's group C item 10, finding 4 part (i) is ruled (entry 1548; Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_10_finding_4_part_i_sitting.md`). By procedure A (§2 item 31), **finding 4's last convention is next: (ii) which cadence vocabularies are declared, with each one's definitions (OQ-L3-2, answered in part; home L3-S17, with the rows its *Beside* entries mark ADOPTED — proposed, each wording to be written from its source when its vocabulary is declared)**. It can be settled only against each candidate vocabulary's own definitions, written from sources actually read (OQ-L3-2's answer); L3-S17's Defense names de Clercq's chorale vocabulary, Caplin's typology through Sears and others 2018, Illescas and others' rule-based set, and the American textbook convention (Kostka and Payne, not fetched). Those reads follow §2 item 26 and item 5 of the opening surface's §6 (the ledger and sorting rows by identifier first); the papers held are in `C:\s\ms-antigravity\external_documents\`, which a sitting lists to find them. A new Cowork sitting reads the audit's finding 4 (report lines 37 to 45, its second row at line 43) and the homes at the cited lines only, through `reading_pass/tools/gen_spec_index.py`, judges its capacity out loud before writing (the research reads included; the vocabularies may be split across sittings), and writes, checks as a pass of its own, lands and delivers the surface whole as text that asks nothing; the questions follow one per turn. The reads, model and ambition are the opening surface's §6. Nothing goes to Claude Code for this. The next Claude Code dispatch, whatever it is, carries the `defense_share.json` regeneration and the grading-tool row (the Owed items below).
*Former wording, kept:* **Next:** the coherence review's group C item 10, finding 4 parts (iii) and (iv) are ruled (entry 1547; Rulings 1 and 2 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_10_finding_4_parts_iii_iv_sitting.md`). By procedure A (§2 item 31), **finding 4's last two conventions are next: (i) which pitch an unaltered VI or VII denotes in minor (OQ-L3-1, open; homes L2-S21, L3-S2, and IC-L2 §0's Chord row); (ii) which cadence vocabularies are declared, with each one's definitions (OQ-L3-2, answered in part; home L3-S17)**, on one decision surface or split by convention. Both can be settled only against sources that must first be read: for (i), the numeral conventions of the grading corpora and of the exemplars; for (ii), each candidate vocabulary's own definitions, written from sources actually read (OQ-L3-2's answer). Those reads follow §2 item 26 (a claim checked at the paper when a statement first rests on it) and item 5 of the opening surface's §6 (the ledger and sorting rows by identifier first). What the L3 ratification act touched of finding 4 is already checked (the finding 2 surface's §9). A new Cowork sitting reads the audit's finding 4 (report lines 37 to 45) and the homes at the cited lines only, through `reading_pass/tools/gen_spec_index.py`, judges its capacity out loud before writing (the research reads included), and writes, checks as a pass of its own, lands and delivers the surface whole as text that asks nothing; the questions follow one per turn. The reads, model and ambition are the opening surface's §6. Nothing goes to Claude Code for this. The next Claude Code dispatch, whatever it is, carries the `defense_share.json` regeneration (the Owed item below).
*Former wording, kept:* **Next:** the coherence review's group C item 10, finding 13 is ruled (entry 1546; Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_10_finding_13_sitting.md`). By procedure A (§2 item 31), **item 10's last finding is next: finding 4, four musical conventions the audit says still change a published label — (i) which pitch an unaltered VI or VII denotes in minor (OQ-L3-1, open; homes L2-S21, L3-S2); (ii) which cadence vocabularies are declared, with each one's definitions (OQ-L3-2, answered in part; home L3-S17); (iii) the rule that combines repeat-junction contributions (UNSETTLED beside L2-S46); (iv) whether a held bass under moving upper parts carries one continuo figure or a succession (L3-S28; point 1 of the face (e) record, lines 50 to 51)**, on one decision surface or split by convention, finding 4 being heavy. What the L3 ratification act touched of finding 4 is already checked (the finding 2 surface's §9). A new Cowork sitting reads the audit's finding 4 (report lines 37 to 44) and the homes at the cited lines only, through `reading_pass/tools/gen_spec_index.py`, judges its capacity out loud before writing, and writes, checks as a pass of its own, lands and delivers the surface whole as text that asks nothing; the questions follow one per turn. The reads, model and ambition are the opening surface's §6. Nothing goes to Claude Code for this. The next Claude Code dispatch, whatever it is, carries the `defense_share.json` regeneration (the Owed item below).
*Former wording, kept:* **Next:** the coherence review's group C item 10, finding 2 is ruled (entry 1545; Rulings 1 to 3 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_10_finding_2_sitting.md`). By procedure A (§2 item 31), **item 10's remaining findings are next: finding 13 (*"A real harmony change can never be missed"*; its homes `FRAMEWORK.md`'s L1 charter, IC-L1 S-26 and L2-S2) and finding 4 (VI and VII in minor, OQ-L3-1; the declared cadence vocabularies, OQ-L3-2; the repeat-junction rule beside L2-S46; and the held bass note of L3-S28; its homes also L2-S21, L3-S2 and L3-S17)**, on one decision surface or split by finding, finding 4 being heavy. What the L3 ratification act touched of finding 4 is already checked (the finding 2 surface's §9: face (e) left the held bass note with this review; surface 11's second part kept OQ-L3-1 open). A new Cowork sitting reads the homes at the cited lines only, through `reading_pass/tools/gen_spec_index.py`, judges its capacity out loud before writing, and writes, checks as a pass of its own, lands and delivers the surface whole as text that asks nothing; the questions follow one per turn. The reads, model and ambition are the opening surface's §6. Nothing goes to Claude Code for this. The next Claude Code dispatch, whatever it is, carries the `defense_share.json` regeneration (the Owed item below).
*Former wording, kept:* **Next:** the coherence review's group C item 9 is ruled (entry 1544; Rulings 1 to 3 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_9_sitting.md`). By procedure A (§2 item 31), **item 10 of group C is next: the external audit's findings 2 (the rule for turning candidate scores into masses), 4 (VI and VII in minor, the declared cadence vocabularies, the repeat-junction rule, and point 1, the held bass note of L3-S28) and 13 (*"A real harmony change can never be missed"*)**, on one decision surface or split by finding, item 10 being heavy. A new Cowork sitting first checks which parts of findings 2 and 4 the L3 ratification act already touched, then reads the homes at the cited lines only, through `reading_pass/tools/gen_spec_index.py` (the list is in the item 9 surface's §9), judges its capacity out loud before writing, and writes, checks as a pass of its own, lands and delivers the surface whole as text that asks nothing; the questions follow one per turn. B6 as ruled depends on finding 2's rule keeping the order of candidate scores (Ruling 3 of the item 9 record). The reads, model and ambition are the opening surface's §6. Nothing goes to Claude Code for this. The next Claude Code dispatch, whatever it is, carries the `defense_share.json` regeneration (the Owed item below).
*Former wording, kept:* **Next:** the coherence review's group B is ruled (entry 1543; Rulings 1 to 4 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_b_sitting.md`). By procedure A (§2 item 31), **group C is next: the opening surface's §3 items 9 and 10 (text held out or found wrong in ratified files: L3-S30's held-out Defense sentence on `V6 V65` with audit finding 9, and B6; the external audit's findings 2, 4, with point 1 of finding 4, the held bass note, and 13), as item 10 was amended at step (0)**, on one decision surface or per item where an item is heavy. A new Cowork sitting reads the items' homes at the cited lines only, through `reading_pass/tools/gen_spec_index.py` (the opening surface's §6, item 4), judges its capacity out loud before writing, and writes, checks as a pass of its own, lands and delivers the surface whole as text that asks nothing; the questions follow one per turn. The reads, model and ambition are the opening surface's §6. Nothing goes to Claude Code for this. The next Claude Code dispatch, whatever it is, carries the `defense_share.json` regeneration (the Owed item below).
*Former wording, kept:* **Next:** the coherence review's group A is ruled (entry 1542; Rulings 1 to 4 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_a_sitting.md`). By procedure A (§2 item 31), **group B is next: the opening surface's §3 items 5 to 8 (what earns a place in the architecture: texture and arrangement's home; the home of an advisory consumer of the axis's facts; whether a parallel method may span several layers, beside #7; Δ7, what earns a layer)**, on one decision surface or per item where an item is heavy. A new Cowork sitting reads the items' homes at the cited lines only, through `reading_pass/tools/gen_spec_index.py` (the opening surface's §6, item 4), judges its capacity out loud before writing, and writes, checks as a pass of its own, lands and delivers the surface whole as text that asks nothing; the questions follow one per turn. The reads, model and ambition are the opening surface's §6. Nothing goes to Claude Code for this. The next Claude Code dispatch, whatever it is, carries the `defense_share.json` regeneration (the Owed item below).
*Former wording, kept:* **Next:** the coherence review's step (0) is done (entry 1541); the surface `ratification_surfaces/cowork_coherence_review_opening_surface_2026_12_06.md` now lists thirteen items in §3. By procedure A (§2 item 31), the items are next taken in their groups, one decision surface per group or per item where an item is heavy, each answered or placed with a reason: **group A first, items 1 to 4 (the spine and the voice-leading axis)**. A new Cowork sitting reads the surface's §3 group A and its homes at the cited lines only, through `reading_pass/tools/gen_spec_index.py` (the surface's §6, item 4), judges its capacity out loud before writing, and writes, checks as a pass of its own, lands and delivers the group A surface whole as text that asks nothing; the questions follow one per turn. The reads, model and ambition are the surface's §6. Nothing goes to Claude Code for this. The next Claude Code dispatch, whatever it is, carries the `defense_share.json` regeneration (the Owed item below).
*Former wording, kept:* **Next:** the coherence review's step (0) continues, by procedure A (§2 item 31): the sweep-and-owed run is done and was verified at the objects by the sitting that wrote entry 1540 (current commit `150296de71…`). A new Cowork sitting stages the hits file `records/cc/reports/cc_coherence_review_sweep_hits_2026_12_06.txt` (61 files with hits: 25 ruling records, 36 under the handoff folder), reads every hit at its source, and adds all new items (entry 1534 §2 item 2's (a) and (b) included) to the surface's §3 by one amendment it records (`ratification_surfaces/cowork_coherence_review_opening_surface_2026_12_06.md`); then, from the record, which route the five documentation-only audit findings took (the surface's §3 item 10), and whether every ledger entry carries a class in `reading_pass/research_sorting.md` (its §2 item 3). It judges its capacity out loud before reading the hits. The reads, model and ambition are the surface's §6. The next Claude Code dispatch, whatever it is, carries the `defense_share.json` regeneration (the Owed item below).
*Former wording, kept:* **Next:** the user gives the dispatch `records/cc/instructions/cc_instruction_sweep_and_owed_run_2026_12_06.md` to ONE NEW Claude Code session, with the opening line of the user's rule of 2026-10-26. It was checked whole at the objects by the sitting that wrote entry 1539, which corrected five steps in place (Task 1 step 3, Task 3 step 1, Task 4 step 3, Task 5 step 1, Task 7 step 8) and rewrote the banner to COMPLETE AND CHECKED; READY TO BE RUN. From the hand-over until Claude Code's closing message, no Cowork sitting edits that file or writes under `records/cowork/handoff/` or `records/cowork/rulings/` (the dispatch's §0). After the run, a Cowork sitting first reads Claude Code's report and closing message in full and verifies the run at the objects (the user's ruling of 2026-09-03); then as the former wording below says from *"After the run"* on.
*Former wording, kept:* **Next:** check the dispatch `records/cc/instructions/cc_instruction_sweep_and_owed_run_2026_12_06.md` whole at the objects. All its tasks are written: Task 7 (the reach gap of `gen_evidence_pin_membership.py` as open-items row OI-384, its index row and detail file given verbatim, the gating place left to the derivation, with the two derived artifacts that move admitted field by field) by the sitting that wrote entry 1538. Its banner reads COMPLETE, BEING CHECKED, which Claude Code is told to STOP on. The next Cowork sitting checks the whole file at the objects (the user's rulings of 2026-09-05 and 2026-10-26), rewrites the banner in place, and only then tells the user to give it to Claude Code. After the run: as the former wording below says from *"After the run"* on.
*Former wording, kept:* **Next:** finish and check the dispatch `records/cc/instructions/cc_instruction_sweep_and_owed_run_2026_12_06.md`, still a DRAFT. Its Tasks 0 to 6 and 8 are written (Task 6, the pin of Ruling 6 of the guard-verdicts record of 2026-12-05, by the sitting that wrote entry 1537, its six edits tested on a copy; it pins the commits that hold each reading file as ruled, the record's own reading, declared and open to the user's correction). Task 7 (the reach gap of `gen_evidence_pin_membership.py` as an open-items row) is not yet written. The next Cowork sitting writes Task 7, rewrites the banner in place, checks the whole file at the objects, and only then tells the user to give it to Claude Code. After the run: as the former wording below says from *"After the run"* on.
*Former wording, kept:* **Next:** finish and check the dispatch `records/cc/instructions/cc_instruction_sweep_and_owed_run_2026_12_06.md`. It was written by the sitting that wrote entry 1536, as a DRAFT, its Tasks 0 to 5 and 8 written and their two code edits tested on copies, its Task 6 (the pin of Ruling 6 of the guard-verdicts record of 2026-12-05) and Task 7 (the reach gap of `gen_evidence_pin_membership.py` as an open-items row) not yet written. The next Cowork sitting writes Tasks 6 and 7 in that file, rewrites its banner in place, checks the whole file at the objects, and only then tells the user to give it to Claude Code. After the run: as the former wording below says from *"After the run"* on.
*Former wording, kept:* **Next:** the coherence review's step (0), by procedure A (§2 item 31), now by the route ruled "B" on 2026-12-06 (§2
item 31, last sentence): the next Cowork sitting writes and checks one Claude Code dispatch whose task is a Grep-tool
search, case-insensitive, over every file under `records/cowork/handoff/` and `records/cowork/rulings/` for *coherence
review*, *whole-architecture* / *whole architecture*, *rival chain*, *ratified jointly* / *jointly ratified* and *joint
ratification*, any whitespace or a hyphen allowed between the words, writing its hits (file, line, matched text) to one
output file and changing nothing else; that sitting, and no other, tells the user what to give Claude Code. The
dispatch also carries what the next Claude Code run already owes: landing the untracked records, the readers check
file's §4 (entry 1447 §3), the five guard verdicts (the Owed item below) and `reading_pass/tools/part_check.py`
(`c644b351…`). After the run, a Cowork sitting stages the hits file, reads every hit at its source, and adds all new
items (entry 1534 §2 item 2's (a) and (b) included) to the surface's §3 by one amendment it records
(`ratification_surfaces/cowork_coherence_review_opening_surface_2026_12_06.md`); then, from the record, which route the
five documentation-only audit findings took (the surface's §3 item 10), and whether every ledger entry carries a class in
`reading_pass/research_sorting.md` (its §2 item 3). Already searched by staging, with no new item: the 322 ruling records
(entry 1534) and entries 1435 to 1534 (entry 1535); both are searched again by the tool. The reads, model and ambition are
the surface's §6. Nothing from Academia is waiting.
*Former wording, kept:* **Next:** the coherence review's step (0) continues, by procedure A (§2 item 31). Its ruling-record half is done: the
322 records under `records/cowork/rulings/` were searched by tool and two items were found, which are not yet added to the
surface (entry 1534 §2). What remains of the sweep: every handoff entry, the handoff logs, and the two combined files
`cowork_handoff.md` and `cowork_handoff_archive.md` under `records/cowork/handoff/`, searched by tool on staged copies.
About 1,700 files, staged 50 per call, so it is split across sittings, each judging its capacity out loud. Then all hits,
entry 1534's two included, go into the surface's §3 by one amendment the sitting records
(`ratification_surfaces/cowork_coherence_review_opening_surface_2026_12_06.md`). Then, from the record, which route the
five documentation-only audit findings took (the surface's §3 item 10), and whether every ledger entry carries a class in
`reading_pass/research_sorting.md` (its §2 item 3). The reads, model and ambition are the surface's §6. Nothing from
Academia is waiting. The next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3),
the five guard verdicts (the Owed item below) and `reading_pass/tools/part_check.py` (`c644b351…`).
*Former wording, kept:* **Next:** the coherence review, by procedure A (§2 item 31), its step (0): a tool sweep of every ruling record under
`records/cowork/rulings/` and every handoff entry for anything routed to the review, its hits added to the surface's §3
(`ratification_surfaces/cowork_coherence_review_opening_surface_2026_12_06.md`); then, from the record, which route the
five documentation-only audit findings took (the surface's §3 item 10) and whether every ledger entry carries a class in
`reading_pass/research_sorting.md` (its §2 item 3). The reads, model and ambition are the surface's §6. Nothing from
Academia is waiting. The next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3),
the five guard verdicts (the Owed item below) and `reading_pass/tools/part_check.py` (`c644b351…`).
*Former wording, kept:* **Next:** step 2 above is done: the axis file is ratified and the act closed (entry 1532). By Ruling 1 ("A") of
`records/cowork/rulings/cowork_rulings_2026_11_30_next_work_sitting.md`, the whole-architecture coherence review follows
the axis, then the phase's retrospective. The review is a new kind of work, so before it begins its standing reads are
put to the user as a decision surface (ruling 5 of 2026-11-27, §2 item 9), with its procedure, model and ambition
(§2 item 16); the items carried to it are those the axis file, the L2 and L3 specifications and the ruling records route
there [reading: the next Cowork sitting gathers them from the record]. Nothing from Academia is waiting. The next Claude
Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3), the five guard verdicts (the Owed
item below) and `reading_pass/tools/part_check.py` (`c644b351…`).
*Former wording, kept:* **Next:** step 2 above continues: the axis ratification act's surface 6, the closing surface (§0, §1, §3 and §4 of the
axis file, with the reserved-word fixes carried for it from surfaces 4 and 5: shape statements 6 and 7's non-musical
*part* and *rest*, and the file's own name *closing part*), by the procedure of entry 1525 §2 item 1 (six surfaces in
the file's order; surfaces 1 to 5 done); it closes the act. Nothing from Academia is waiting. The next Claude Code
dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3), the five guard verdicts (the Owed item
below) and `reading_pass/tools/part_check.py` (`c644b351…`).
*Former wording, kept:* **Next:** step 2 above continues: the axis ratification act's surface 5, chord voicing and arrangement (§10, with §11's
C-26 and C-28's last sentence; §11's closing part was confirmed whole on surface 4), by the procedure of entry 1525 §2
item 1 (six surfaces in the file's order; surfaces 1 to 4 done). Nothing from Academia is waiting. The next Claude Code
dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3), the five guard verdicts (the Owed item
below) and `reading_pass/tools/part_check.py` (`c644b351…`).
*Former wording, kept:* **Next:** step 2 above continues: the axis ratification act's surface 4, part-writing (§9 with its part of §11), by the
procedure of entry 1525 §2 item 1 (six surfaces in the file's order; surfaces 1 to 3 done). Nothing from Academia is
waiting. The next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3), the five
guard verdicts (the Owed item below) and `reading_pass/tools/part_check.py` (`c644b351…`).
*Former wording, kept:* **Next:** step 2 above continues: the axis ratification act's surface 3, the stock outer-voice patterns (§7 with its
comparison §8), by the procedure of entry 1525 §2 item 1 (six surfaces in the file's order; surfaces 1 and 2 done).
Nothing from Academia is waiting. The next Claude Code dispatch, whatever it is, carries the readers check file's §4
(entry 1447 §3), the five guard verdicts (the Owed item below) and `reading_pass/tools/part_check.py` (`c644b351…`).
*Former wording, kept:* **Next:** step 2 above continues: the axis ratification act's surface 2, the accepted melodic phrase, by the procedure of
entry 1525 §2 item 1 (six surfaces in the file's order; surface 1 done). Academia's tasks 1 and 2 are routed (Batches
27 and 28; entries 1526 and 1527); nothing from Academia is waiting. The next Claude Code dispatch, whatever it is,
carries the readers check file's §4 (entry 1447 §3), the five guard verdicts (the Owed item below) and
`reading_pass/tools/part_check.py` (`c644b351…`).
*Former wording, kept:* **Next:** step 2 above continues: the axis ratification act's surface 2, the accepted melodic phrase, by the procedure of
entry 1525 §2 item 1 (six surfaces in the file's order; surface 1 done). Academia's work is routed (entry 1526); its
task 2 waits on the user sending the request, and its answers enter by the routing step. The next Claude Code dispatch,
whatever it is, carries the readers check file's §4 (entry 1447 §3), the five guard verdicts (the Owed item below) and
`reading_pass/tools/part_check.py` (`c644b351…`).
*Former wording, kept:* **Next:** step 2 above continues: the axis ratification act's surface 2, the accepted melodic phrase, by the procedure of
entry 1525 §2 item 1 (six surfaces in the file's order; surface 1 done). When Academia's claim tables arrive, the
routing batch of §2 item 30 (entry 1525 §3 item 2); neither waits on the other. The next Claude Code dispatch, whatever
it is, carries the readers check file's §4 (entry 1447 §3), the five guard verdicts (the Owed item below) and
`reading_pass/tools/part_check.py` (`c644b351…`).
*Former wording, kept:* **Next:** step 2 above, the axis file's ratification act, by the route of §2 item 21, as entry 1524 §3 item 1 gives
it: a change of task, so the sitting that takes it chooses its procedure, reading and model and says what it chose;
it settles from the record (§2 items 2 and 24) whether a Claude Code landing run for the work not yet in git comes
first, and puts that to the user only if a real choice remains. The academia replies are done as far as the record
gives them a use (entry 1524). The next Claude Code dispatch, whatever it is, carries the readers check file's §4
(entry 1447 §3), the five guard verdicts (the Owed item below) and `reading_pass/tools/part_check.py` (`c644b351…`).
*Former wording, kept:* **Next:** entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies (§2 item 22:
pointers only; a source is fetched and read before use, a claim matching no fetchable paper is discarded; for
principle 21's missing ceiling, the candidates entry 1444 §3 item 3 names are checked for real independent annotations
as an input to measurement design, not acted on), and entry 1444 §3 item 4's owed items. The ledger work over Codex's
file batches comes before them and is done: after Batch 26's eighth part the ledger counts no research file as not
yet covered, and group 5 was sorted as Batch 12 [reading: by the ledger's count and Batch 12's heading]. The model and
the reading for that work are chosen for it by the sitting that takes it, under the user's rule of 2026-12-02. The
next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3), the five guard
verdicts (the Owed item below) and `reading_pass/tools/part_check.py` (`c644b351…`).
*Former wording, kept:* **Next:** a Cowork sitting finishes Codex's draft batch "group 4, part 6" (`group_4_summaries.md`, its sixth and last
`## Draft batch` section, heading at line 1060, file table rows at lines 1066 to 1103, 38 files) with its files 36 to
38 (`reading_pass/extracts_second_pass/tillmann-1998-148.md`, `white-2015-corpus-sensitive-tonal-analysis.md` and
`willingham-2013.md`, table rows 1101 to 1103) as the sorting's Batch 26, eighth part (Codex labels all three "none: a
source about a paper", and Astra names none of them, so all three take the lighter route; they are the last 3 research
files the ledger counts as not yet covered), under §2 items 27, 28 and 29, as entry 1448 §3 item 1 gives the procedure,
with the steps and the tool `reading_pass/tools/part_check.py` (`c644b351…`) of entry 1506 §3 item 1 as entries 1507 to
1522 §3 adjust them, using the `files` and `search` subcommands, capacity judged before and after the part; then entry
1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude
Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed
item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 6" (`group_4_summaries.md`, its sixth
`## Draft batch` section, heading at line 1060, file table rows at lines 1066 to 1103, 38 files) from its file 26
(`reading_pass/extracts_second_pass/bigand-pineau-1997-expectancy.md`, table row 1091) as the sorting's Batch 26, sixth
part and on, five files a part (Codex labels files 26 to 30 "none: a source about a paper", and Astra names none of
them, so all five take the lighter route), under §2 items 27, 28 and 29, as entry 1448 §3 item 1 gives the procedure,
with the steps and the tool `reading_pass/tools/part_check.py` (`c644b351…`) of entry 1506 §3 item 1 as entries 1507 to
1521 §3 adjust them, using the `files` and `search` subcommands for every part, capacity judged before and after each
part; then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work.
The next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard
verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 6" (`group_4_summaries.md`, its sixth
`## Draft batch` section, heading at line 1060, file table rows at lines 1066 to 1103, 38 files) from its file 16
(`reading_pass/extracts/willingham-2013.md`, table row 1081) as the sorting's Batch 26, fourth part and on, five files a
part (Codex labels files 16, 18 and 20 as covered, file 17 as offering something, with a draft Astra keeps apart, and
file 19 "none"), with the two corrections to Batch 26's third part that entry 1520 §3 item 1 names landed with that
part, under §2 items 27, 28 and 29, as entry 1448 §3 item 1 gives the procedure, with the steps and the tool
`reading_pass/tools/part_check.py` (`c644b351…`) of entry 1506 §3 item 1 as entries 1507 to 1520 §3 adjust them, using
the `files` and `search` subcommands for every part, capacity judged before and after each part; then entry 1448 §3
item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code
dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed
item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 6" (`group_4_summaries.md`, its sixth
`## Draft batch` section, heading at line 1060, file table rows at lines 1066 to 1103, 38 files) from its file 11
(`reading_pass/extracts/white-2013-alphabet-reduction.md`, table row 1076) as the sorting's Batch 26, third part and
on, five files a part (Codex labels files 11, 12, 14 and 15 as covered and file 13 as offering something; file 13's
draft is merged into N-81), under §2 items 27, 28 and 29, as entry 1448 §3 item 1 gives the procedure, with the steps
and the tool `reading_pass/tools/part_check.py` (`c644b351…`) of entry 1506 §3 item 1 as entries 1507 to 1519 §3
adjust them, using the `files` and `search` subcommands for every part, capacity judged before and after each part;
then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The
next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard
verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 6" (`group_4_summaries.md`, its sixth
`## Draft batch` section, heading at line 1060, file table rows at lines 1066 to 1103, 38 files) from its file 6
(`reading_pass/extracts/uehara-tojo-2025-hierarchical-neural-hsmm.md`, table row 1071) as the sorting's Batch 26,
second part and on, five files a part (Codex labels its files 6, 7 and 10 as offering something; file 7's draft is
merged into N-23), under §2 items 27, 28 and 29, as entry 1448 §3 item 1 gives the procedure, with the steps and the
tool `reading_pass/tools/part_check.py` (`c644b351…`) of entry 1506 §3 item 1 as entries 1507 to 1518 §3 adjust them,
using the `files` and `search` subcommands for every part, capacity judged before and after each part; then entry
1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next
Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts
(the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting starts Codex's draft batch "group 4, part 6" (`group_4_summaries.md`, its sixth
`## Draft batch` section, heading at line 1060, file table rows at lines 1066 to 1103, 38 files) from its file 1
(`reading_pass/extracts/tran-endo-oshima-2025-quantum-curriculum-learning.md`, table row 1066) as the sorting's
Batch 26, first part and on, five files a part (its file 4 carries Astra's N-103), under §2 items 27, 28 and 29, as
entry 1448 §3 item 1 gives the procedure, with the steps and the tool `reading_pass/tools/part_check.py` (`c644b351…`)
of entry 1506 §3 item 1 as entries 1507 to 1517 §3 adjust them, using the `files` and `search` subcommands for every
part, capacity judged before and after each part; then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4:
the academia replies come after the ledger work. The next Claude Code dispatch, whatever it is, carries the readers
check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 5" (`group_4_summaries.md`, its fifth
`## Draft batch` section, heading at line 867, file table rows at lines 873 to 912) from its file 36
(`reading_pass/extracts/takeuchi_1994_perception_psychophysics_mkc_tonal_structure.md`, table row 908, which carries
Astra's N-215) as the sorting's Batch 25, eighth part and on, then group 4's part 6 (heading at line 1060), under §2
items 27, 28 and 29, as entry 1448 §3 item 1 gives the procedure, with the steps and the tool
`reading_pass/tools/part_check.py` (`c644b351…`) of entry 1506 §3 item 1 as entries 1507 to 1516 §3 adjust them,
using the `files` and `search` subcommands for every part, capacity judged before and after each part; then entry
1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next
Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts
(the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 5" (`group_4_summaries.md`, its fifth
`## Draft batch` section, heading at line 867, file table rows at lines 873 to 912) from its file 31
(`reading_pass/extracts/smith-2012-statistical-analysis-motive-use.md`, table row 903) as the sorting's Batch 25,
seventh part and on, then group 4's part 6 (heading at line 1060), under §2 items 27, 28 and 29, as entry 1448 §3
item 1 gives the procedure, with the steps and the tool `reading_pass/tools/part_check.py` (now `c644b351…`, all
three of the user's additions of 2026-12-06, 16:34 landed) of entry 1506 §3 item 1 as entries 1507 to 1514 §3
adjust them, using the `files` and `search` subcommands for every part, capacity judged before and after each part;
then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work.
The next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five
guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting first adds the third of the three additions to `reading_pass/tools/part_check.py` (in
`run`, a breakdown of the pointer shift), establishing it on the part it sorts next and with its negative test, as
entry 1513 §3 item 1 gives in the user's words of 2026-12-06, 16:34 (the `search` and `files` subcommands are landed,
`609d2ff5…`, entry 1513); then it continues Codex's draft batch "group 4, part 5" (`group_4_summaries.md`, its fifth
`## Draft batch` section, heading at line 867, file table rows at lines 873 to 912) from its file 26
(`reading_pass/extracts/shmulevich-yli-harja-2000.md`, table row 898) as the sorting's Batch 25, sixth part and on,
using the `files` and `search` subcommands for every part and making the two corrections entry 1513 §3 items 2 and 3
owe, then group 4's part 6 (heading at line 1060), under §2 items 27, 28 and 29, as entry 1448 §3 item 1 gives the
procedure, with the steps and the tool `reading_pass/tools/part_check.py` of entry 1506 §3 item 1 as entries 1507 to
1513 §3 adjust them, capacity judged before and after each part; then entry 1448 §3 item 3, which is entry 1444 §3
items 3 and 4: the academia replies come after the ledger work. The next Claude Code dispatch, whatever it is, carries
the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting first adds three things to `reading_pass/tools/part_check.py` (a `search` subcommand, a
`files` subcommand, and in `run` a breakdown of the pointer shift), establishes and lands them, as entry 1512 §3 item
1 gives in the user's words of 2026-12-06, 16:34; then it continues Codex's draft batch "group 4, part 5"
(`group_4_summaries.md`, its fifth
`## Draft batch` section, heading at line 867, file table rows at lines 873 to 912) from its file 26
(`reading_pass/extracts/shmulevich-yli-harja-2000.md`, table row 898) as the sorting's Batch 25, sixth part and on,
then group 4's part 6 (heading at line 1060), under §2 items 27, 28 and 29, as entry 1448 §3 item 1 gives the
procedure, with the steps and the tool `reading_pass/tools/part_check.py` of entry 1506 §3 item 1 as entries 1507 to
1512 §3 adjust them, capacity judged before and after each part; then entry 1448 §3 item 3, which is entry 1444 §3
items 3 and 4: the academia replies come after the ledger work. The next Claude Code dispatch, whatever it is, carries
the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 5" (`group_4_summaries.md`, its fifth
`## Draft batch` section, heading at line 867, file table rows at lines 873 to 912) from its file 26
(`reading_pass/extracts/shmulevich-yli-harja-2000.md`, table row 898) as the sorting's Batch 25, sixth part and on,
then group 4's part 6 (heading at line 1060), under §2 items 27, 28 and 29, as entry 1448 §3 item 1 gives the
procedure, with the steps and the tool `reading_pass/tools/part_check.py` of entry 1506 §3 item 1 as entries 1507 to
1512 §3 adjust them, capacity judged before and after each part; then entry 1448 §3 item 3, which is entry 1444 §3
items 3 and 4: the academia replies come after the ledger work. The next Claude Code dispatch, whatever it is, carries
the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 5" (`group_4_summaries.md`, its fifth
`## Draft batch` section, heading at line 867, file table rows at lines 873 to 912) from its file 21
(`reading_pass/extracts/sears-2016-mcgill-phd-thesis-classical-cadence-closing-schema-assessment.md`) as the sorting's
Batch 25, fifth part and on, then group 4's part 6 (heading at line 1060), under §2 items 27, 28 and 29, as entry 1448
§3 item 1 gives the procedure, with the steps and the tool `reading_pass/tools/part_check.py` of entry 1506 §3 item 1
as entries 1507 to 1511 §3 adjust them, capacity judged before and after each part; then entry 1448 §3 item 3, which
is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code dispatch,
whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 5" (`group_4_summaries.md`, its fifth
`## Draft batch` section, heading at line 867, file table rows at lines 873 to 912) from its file 11
(`reading_pass/extracts/quinn2010-research-274.md`) as the sorting's Batch 25, third part and on, then group 4's part 6
(heading at line 1060), under §2 items 27, 28 and 29, as entry 1448 §3 item 1 gives the procedure, with the steps and
the tool `reading_pass/tools/part_check.py` of entry 1506 §3 item 1 as entries 1507 to 1510 §3 adjust them, capacity
judged before and after each part; then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia
replies come after the ledger work. The next Claude Code dispatch, whatever it is, carries the readers check file's §4
(entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 5" (`group_4_summaries.md`, its fifth
`## Draft batch` section, heading at line 867, file table rows at lines 873 to 912) from its file 6
(`reading_pass/extracts/ponsford-wiggins-mellish-1999-harmonic-movement.md`) as the sorting's Batch 25, second part
and on, then group 4's part 6 (heading at line 1060), under §2 items 27, 28 and 29, as entry 1448 §3 item 1 gives the
procedure, with the steps and the tool `reading_pass/tools/part_check.py` of entry 1506 §3 item 1 as entries 1507,
1508 and 1509 §3 adjust them, capacity judged before and after each part; then entry 1448 §3 item 3, which is entry
1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code dispatch, whatever it
is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting begins Codex's draft batch "group 4, part 5" (`group_4_summaries.md`, its fifth
`## Draft batch` section, heading at line 867) from its file 1 as the sorting's Batch 25, in parts, then group 4's part
6 (heading at line 1060), under §2 items 27, 28 and 29, as entry 1448 §3 item 1 gives the procedure, with the steps
and the tool `reading_pass/tools/part_check.py` of entry 1506 §3 item 1 as entries 1507 and 1508 §3 adjust them,
capacity judged before and after each part; then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the
academia replies come after the ledger work. The next Claude Code dispatch, whatever it is, carries the readers check
file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 4" (`group_4_summaries.md`, its fourth
`## Draft batch` section, heading at line 664, file table rows at lines 670 to 709) from its file 36 (`reading_pass/extracts/pauwels_martens_leman_2011_icme_improving_key_extraction.md`) as
the sorting's Batch 24, eighth part and on, then group 4's parts 5 and 6 in their order, under §2 items 27, 28 and 29,
as entry 1448 §3 item 1 gives the procedure, with the steps and the tool `reading_pass/tools/part_check.py` of entry
1506 §3 item 1 as entry 1507 §3 adjusts them, capacity judged before and after each part; then entry 1448 §3 item 3,
which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code
dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed
item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 4" (`group_4_summaries.md`, its fourth
`## Draft batch` section, heading at line 664, file table rows at lines 670 to 709) from its file 26 (`reading_pass/extracts/noden-skinner-1984-tonal-ambiguity.md`) as
the sorting's Batch 24, sixth part and on, then group 4's parts 5 and 6 in their order, under §2 items 27, 28 and 29,
as entry 1448 §3 item 1 gives the procedure, with the steps and the tool `reading_pass/tools/part_check.py` of entry
1506 §3 item 1, capacity judged before and after each part; then entry 1448 §3 item 3,
which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code
dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed
item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 4" (`group_4_summaries.md`, its fourth
`## Draft batch` section, heading at line 664, file table rows at lines 670 to 709) from its file 26 (`reading_pass/extracts/noden-skinner-1984-tonal-ambiguity.md`) as
the sorting's Batch 24, sixth part and on, then group 4's parts 5 and 6 in their order, under §2 items 27, 28 and 29,
as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part; then entry 1448 §3 item 3,
which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code
dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed
item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 4" (`group_4_summaries.md`, its fourth
`## Draft batch` section, heading at line 664, file table rows at lines 670 to 709) from its file 16 (`reading_pass/extracts/muis_2016_weak_semi_markov_crfs_noun_phrase.md`) as
the sorting's Batch 24, fourth part and on, then group 4's parts 5 and 6 in their order, under §2 items 27, 28 and 29,
as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part; then entry 1448 §3 item 3,
which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code
dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed
item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 4" (`group_4_summaries.md`, its fourth
`## Draft batch` section, heading at line 664, file table rows at lines 670 to 709) from its file 6 (`reading_pass/extracts/matsunaga-abe-2005-key-perception.md`) as
the sorting's Batch 24, second part and on, then group 4's parts 5 and 6 in their order, under §2 items 27, 28 and 29,
as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part; then entry 1448 §3 item 3,
which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code
dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed
item below).
*Former wording, kept:* **Next:** a Cowork sitting begins Codex's draft batch "group 4, part 4" (`group_4_summaries.md`, its fourth
`## Draft batch` section, heading at line 664, file table rows at lines 670 to 709) from its file 1 (`reading_pass/extracts/lazzari_2023_pitchclass2vec_symbolic_music_structure_segmentation_chord.md`) as
the sorting's Batch 24, in parts, then group 4's parts 5 and 6 in their order, under §2 items 27, 28 and 29,
as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part; then entry 1448 §3 item 3,
which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code
dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed
item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 3" (`group_4_summaries.md`, its third
`## Draft batch` section, heading at line 451) from its file 34 (`reading_pass/extracts/koops-de-haas-bransen-volk-2017-dlm-chord-label-personalization-assessment.md`) as
the sorting's Batch 23, seventh part and on, then group 4's parts 4 to 6 in their order, under §2 items 27, 28 and 29,
as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part; then entry 1448 §3 item 3,
which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code
dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed
item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 3" (`group_4_summaries.md`, its third
`## Draft batch` section, heading at line 451) from its file 28 (`reading_pass/extracts/kaneko-kawakami-sagayama-2010-functional-harmony.md`) as
the sorting's Batch 23, sixth part and on, then group 4's parts 4 to 6 in their order, under §2 items 27, 28 and 29,
as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part; then entry 1448 §3 item 3,
which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code
dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed
item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 3" (`group_4_summaries.md`, its third
`## Draft batch` section, heading at line 451) from its file 23 (`reading_pass/extracts/jiang_2025_versatile_symbolic_music_music_modeling_via.md`) as
the sorting's Batch 23, fifth part and on, then group 4's parts 4 to 6 in their order, under §2 items 27, 28 and 29,
as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part; then entry 1448 §3 item 3,
which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code
dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed
item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 3" (`group_4_summaries.md`, its third
`## Draft batch` section, heading at line 451) from its file 19 (`reading_pass/extracts/jairazbhoy_1971_rags_of_north_indian_music_faber_lokvirsa_reprint.md`) as
the sorting's Batch 23, fourth part and on, then group 4's parts 4 to 6 in their order, under §2 items 27, 28 and 29,
as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part; then entry 1448 §3 item 3,
which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code
dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed
item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 3" (`group_4_summaries.md`, its third
`## Draft batch` section, heading at line 451) from its file 11 (`reading_pass/extracts/igoa-chromaticism-and-tonal-dispersion.md`) as
the sorting's Batch 23, third part and on, then group 4's parts 4 to 6 in their order, under §2 items 27, 28 and 29,
as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part; then entry 1448 §3 item 3,
which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code
dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed
item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 3" (`group_4_summaries.md`, its third
`## Draft batch` section, heading at line 451) from its file 10 (`reading_pass/extracts/igoa-analisis-musical-i.md`) as
the sorting's Batch 23, second part and on, then group 4's parts 4 to 6 in their order, under §2 items 27, 28 and 29,
as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part; then entry 1448 §3 item 3,
which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code
dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed
item below).
*Former wording, kept:* **Next:** a Cowork sitting takes Codex's draft batch "group 4, part 3" (`group_4_summaries.md`, its third `## Draft
batch` section, heading at line 451) as the sorting's Batch 23, in parts, then group 4's parts 4 to 6 in their order,
under §2 items 27, 28 and 29, as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part;
then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The
next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard
verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting first puts the user the one question on file 26's point (entry 1494 §3 item 1; its
surface was re-presented to him by the sitting booted on entry 1494, which recommended landing it as N-220); then
takes Codex's draft batch "group 4, part 3" (`group_4_summaries.md`, its third `## Draft batch` section, heading at line
451) as the sorting's Batch 23, in parts, then group 4's parts 4 to 6 in their order, under §2 items 27, 28 and 29, as
entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part; then entry 1448 §3 item 3,
which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code dispatch,
whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting first puts the user the one question on file 26's point (entry 1494 §3 item 1: its
decision surface was delivered by the sitting booted on entry 1493, which recommended landing it as N-220); then
continues Codex's draft batch "group 4, part 2" from its file 31 (`reading_pass/extracts/gao-research-334.md`;
`group_4_summaries.md`, its second `## Draft batch` section, heading at line 242, file table from line 246) as the
sorting's Batch 22, in parts, then group 4's parts 3 to 6 in their order, under §2 items 27, 28 and 29, as entry 1448
§3 item 1 gives the procedure, capacity judged before and after each part (entry 1494 §3); then entry 1448 §3 item 3,
which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code dispatch,
whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 2" from its file 30
(`reading_pass/extracts/ganc-2026-functional-harmony-popular-music.md`; `group_4_summaries.md`, its second
`## Draft batch` section, heading at line 242, file table from line 246) as the sorting's Batch 22, in parts, then
group 4's parts 3 to 6 in their order, under §2 items 27, 28 and 29, as entry 1448 §3 item 1 gives the procedure,
capacity judged before and after each part (entry 1493 §3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3
and 4: the academia replies come after the ledger work. The next Claude Code dispatch, whatever it is, carries the
readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 2" from its file 21
(`reading_pass/extracts/dong_2020_muspy_toolkit_symbolic_music_generation.md`; `group_4_summaries.md`, its second
`## Draft batch` section, heading at line 242, file table from line 246) as the sorting's Batch 22, in parts, then
group 4's parts 3 to 6 in their order, under §2 items 27, 28 and 29, as entry 1448 §3 item 1 gives the procedure,
capacity judged before and after each part (entry 1492 §3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3
and 4: the academia replies come after the ledger work. The next Claude Code dispatch, whatever it is, carries the
readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 2" from its file 13
(`reading_pass/extracts/de-haas-veltkamp-wiering-2008-tonal-pitch-step-distance.md`; `group_4_summaries.md`, its
second `## Draft batch` section, heading at line 242, file table from line 246) as the sorting's Batch 22, in parts,
then group 4's parts 3 to 6 in their order, under §2 items 27, 28 and 29, as entry 1448 §3 item 1 gives the
procedure, capacity judged before and after each part (entry 1491 §3); then entry 1448 §3 item 3, which is entry 1444
§3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code dispatch, whatever it is,
carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting starts Codex's draft batch "group 4, part 2" from its file 1
(`reading_pass/extracts/carsault-nika-esling-2018-ismir-chord-relationships-ace-assessment.md`;
`group_4_summaries.md`, its second `## Draft batch` section, heading at line 242, file table from line 246) as the
sorting's Batch 22, in parts, then group 4's parts 3 to 6 in their order, under §2 items 27, 28 and 29, as entry 1448
§3 item 1 gives the procedure, capacity judged before and after each part (entry 1490 §3); then entry 1448 §3 item 3,
which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code dispatch,
whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 1" from its file 29
(`reading_pass/extracts/bello-pickens-2005-ismir-robust-mid-level-representation-harmonic-content-assessment.md`;
`group_4_summaries.md`, its first `## Draft batch` section, file table from line 7), in parts, then group 4's parts 2
to 6 in their order, under §2 items 27 and 28, as entry 1448 §3 item 1 gives the procedure, capacity judged before
and after each part (entry 1489 §3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia
replies come after the ledger work. The next Claude Code dispatch, whatever it is, carries the readers check file's §4
(entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 1" from its file 26
(`reading_pass/extracts/analyzing_byte-pair_encoding_on_monophonic_and_polyphonic_2410.01448v1-dec01-assessment.md`;
`group_4_summaries.md`, its first `## Draft batch` section, file table from line 7), in parts, then group 4's parts 2
to 6 in their order, under §2 items 27 and 28, as entry 1448 §3 item 1 gives the procedure, capacity judged before
and after each part (entry 1488 §3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia
replies come after the ledger work. The next Claude Code dispatch, whatever it is, carries the readers check file's §4
(entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 1" from its file 23
(`reading_pass/extracts/2022-dlfm-corpus-orchestral-texture-dec01-assessment.md`; `group_4_summaries.md`, its first `## Draft batch` section, file
table from line 7), in parts, then group 4's parts 2 to 6 in their order, under §2 item 27, as entry 1448 §3 item 1
gives the procedure, capacity judged before and after each part (entry 1487 §3); then entry 1448 §3 item 3, which is
entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code dispatch, whatever
it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 1" from its file 17
(`reading_pass/extracts/1702.00178v2-assessment.md`; `group_4_summaries.md`, its first `## Draft batch` section, file
table from line 7), in parts, then group 4's parts 2 to 6 in their order, under §2 item 27, as entry 1448 §3 item 1
gives the procedure, capacity judged before and after each part (entry 1486 §3); then entry 1448 §3 item 3, which is
entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code dispatch, whatever
it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 1" from its file 11
(`reading_pass/extracts/000097-dec01-assessment.md`; `group_4_summaries.md`, its first `## Draft batch` section, file
table from line 7), in parts, then group 4's parts 2 to 6 in their order, under §2 item 27, as entry 1448 §3 item 1
gives the procedure, capacity judged before and after each part (entry 1485 §3); then entry 1448 §3 item 3, which is
entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code dispatch, whatever
it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 1" from its file 9
(`AUDIT_REPORT_050_Hamanaka_Hirata_Tojo_2007.md`; `group_4_summaries.md`, its first `## Draft batch` section, file
table from line 7), in parts, then group 4's parts 2 to 6 in their order, under §2 item 27, as entry 1448 §3 item 1
gives the procedure, capacity judged before and after each part (entry 1484 §3); then entry 1448 §3 item 3, which is
entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code dispatch, whatever
it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 4, part 1" from its file 5
(`AUDIT_REPORT_046_Mauch_Dixon_2010.md`; `group_4_summaries.md`, its first `## Draft batch` section, file table from
line 7), in parts, then group 4's parts 2 to 6 in their order, under §2 item 27, as entry 1448 §3 item 1 gives the
procedure, capacity judged before and after each part (entry 1483 §3); then entry 1448 §3 item 3, which is entry 1444
§3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code dispatch, whatever it is,
carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting takes Codex's draft batch "group 4, part 1" (`group_4_summaries.md`, its first `## Draft
batch` section, 40 files from `AUDIT_REPORT_029_Wu_Nakamura_Yoshii_2020.md`), in parts, then group 4's parts 2 to 6
in their order, under §2 item 27, as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each
part (entry 1482 §3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come
after the ledger work. The next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry
1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 3, part 2" from its file 37
(`reading_pass/extracts_second_pass/temperley-1997-algorithm-for-harmonic-analysis.md`), its last four files, then
group 3's part 3 and group 4 in their order, under §2 item 27, as entry 1448 §3 item 1 gives the procedure, capacity
judged before and after each part (entry 1481 §3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4:
the academia replies come after the ledger work. The next Claude Code dispatch, whatever it is, carries the readers
check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 3, part 2" from its file 35
(`reading_pass/extracts/de-la-motte-third-relations-igoa.md`), in parts, then group 3's part 3 and group 4 in their
order, under §2 item 27, as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part
(entry 1480 §3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after the
ledger work. The next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and
the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 3, part 2" from its file 29
(`reading_pass/cross_checks/uehara-2024-automatic-mode-recognition-harmonic-analysis.md`), in parts, then group 3's
part 3 and group 4 in their order, under §2 item 27, as entry 1448 §3 item 1 gives the procedure, capacity judged
before and after each part (entry 1479 §3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the
academia replies come after the ledger work. The next Claude Code dispatch, whatever it is, carries the readers check
file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 3, part 2" from its file 22
(`reading_pass/cross_checks/prima-and-jiang-2022-metrical-proposals-source-recheck.md`), in parts, then group 3's part 3
and group 4 in their order, under §2 item 27, as entry 1448 §3 item 1 gives the procedure, capacity judged before and
after each part (entry 1478 §3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies
come after the ledger work. The next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry
1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 3, part 2" from its file 16
(`reading_pass/cross_checks/finkensiep-2021-2023-proto-voice-and-l2-11.md`), in parts, then group 3's part 3 and group
4 in their order, under §2 item 27, as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each
part (entry 1477 §3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after
the ledger work. The next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and
the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 3, part 2" from its file 9
(`reading_pass/cross_checks/bharucha-1987-musact.md`), in parts, then group 3's part 3 and group 4 in their order, under
§2 item 27, as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part (entry 1476 §3);
then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The
next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard
verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 3, part 2" from its file 5
(`PHASE6_WORKED_CHECK_BWV846_VOICE_REENTRY.md`), in parts, then group 3's part 3 and group 4 in their order, under §2
item 27, as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part (entry 1475 §3);
then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The
next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard
verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting takes Codex's draft batch "group 3, part 2" (`group_3_cross_checks.md`, its second
`## Draft batch` section, 40 files), in parts, then group 3's part 3 and group 4 in their order, under §2 item 27, as
entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part (entry 1474 §3); then entry 1448
§3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code
dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed
item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 3, part 1" from its file 37
(`AUDIT_REPORT_043_Burgoyne_et_al_2007.md`), its last four files, then group 3's parts 2 and 3 and group 4 in their
order, under §2 item 27, as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part
(entry 1473 §3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after the
ledger work. The next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the
five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 3, part 1" from its file 32
(`AUDIT_REPORT_036_Granroth_Wilding_Steedman_2012.md`), in parts, then group 3's parts 2 and 3 and group 4 in their
order, under §2 item 27, as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part
(entry 1472 §3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after the
ledger work. The next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the
five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 3, part 1" from its file 25
(`AUDIT_REPORT_027_Raphael_Stoddard_2003.md`), in parts, then group 3's parts 2 and 3 and group 4 in their order,
under §2 item 27, as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part (entry 1471
§3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work.
The next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard
verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 3, part 1" from its file 19
(`AUDIT_REPORT_020_Temperley_Sleator_MeterHarmony_1999.md`), in parts, then group 3's parts 2 and 3 and group 4 in
their order, under §2 item 27, as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part
(entry 1470 §3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after the
ledger work. The next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the
five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 3, part 1" from its file 13
(`AUDIT_REPORT_014_Korzeniowski_Widmer_DurationLM_2018.md`), in parts, then group 3's parts 2 and 3 and group 4 in
their order, under §2 item 27, as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part
(entry 1469 §3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after the
ledger work. The next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the
five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 3, part 1" from its file 7
(`AUDIT_REPORT_007_GranrothWilding_2013_PhD.md`), in parts, then group 3's parts 2 and 3 and group 4 in their order,
under §2 item 27, as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part (entry 1468
§3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work.
The next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard
verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting takes Codex's draft batch "group 3, part 1" (`group_3_cross_checks.md`, its first
`## Draft batch` section: 40 files from `AUDIT_REPORT_001_McLeod_Rohrmeier_2021.md`), in
parts, then group 3's parts 2 and 3 and group 4 in their order, under §2 item 27, as entry 1448 §3 item 1 gives the
procedure, capacity judged before and after each part (entry 1467 §3); then entry 1448 §3 item 3, which is entry 1444
§3 items 3 and 4: the academia replies come after the ledger work. The next Claude Code dispatch, whatever it is,
carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting takes Codex's draft batch "group 2, part 3" (the twelve run logs under `run_logs/`), in
parts, then groups 3 and 4 in their order, under §2 item 27, as entry 1448 §3 item 1 gives the procedure, capacity
judged before and after each part (entry 1466 §3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the
academia replies come after the ledger work. The next Claude Code dispatch, whatever it is, carries the readers check
file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 2, part 2" from its file 30
(`PX0_OD3_RENEWED_DECISION_SURFACE_2026_11_21.md`), in parts, then that group's "part 3", then groups 3 and 4
in their order, under §2 item 27, as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each
part (entry 1465 §3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after
the ledger work. The next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3)
and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 2, part 2" from its file 14
(`PHASE6_PX0_A_PRIORITY_TRANSFER_READ_2026_11_18.md`), in parts, then that group's "part 3", then groups 3 and 4
in their order, under §2 item 27, as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each
part (entry 1464 §3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after
the ledger work. The next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3)
and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 2, part 2" from its file 7
(`PHASE6_PG0_GRAMMAR_ROUTE_FEASIBILITY_AUDIT_2026_11_19.md`), in parts, then that group's "part 3", then groups 3 and 4
in their order, under §2 item 27, as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each
part (entry 1463 §3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after
the ledger work. The next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3)
and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting takes Codex's draft batch "group 2, part 2" (40 files, from
`PHASE6_HELD_CORPUS_MANIFEST_AUDIT_2026_11_19.md` to `reading_pass/pb0_candidate_first_pass_findings_2026_11_18.md`),
in parts, then that group's "part 3", then groups 3 and 4 in their order, under §2 item 27, as entry 1448 §3 item 1 gives the procedure, capacity
judged before and after each part (entry 1462 §3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4:
the academia replies come after the ledger work. The next Claude Code dispatch, whatever it is, carries the readers
check file's §4 (entry 1447 §3) and the five guard verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 2, part 1" from its file 20
(`AUDIT_RESEARCH_MAP_AGAINST_GUIDING_PRINCIPLES_2026_11_26.md`), then the rest of groups 2, 3 and 4 in their order,
under §2 item 27, as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part (entry 1461
§3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work.
The next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard
verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 2, part 1" from its file 14
(`AUDIT_REPORT_060_Choi_2011_Optimal_Tonality_Segmentation.md`), then the rest of groups 2, 3 and 4 in their order,
under §2 item 27, as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part (entry 1460
§3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work.
The next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard
verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting continues Codex's draft batch "group 2, part 1" from its file 9
(`AUDIT_REPORT_013_Chen_Su_HarmonyTransformer_2019_2021.md`), then the rest of groups 2, 3 and 4 in their order,
under §2 item 27, as entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part (entry 1459
§3); then entry 1448 §3 item 3, which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work.
The next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard
verdicts (the Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting sorts Codex's draft batches for groups 2, 3 and 4 in their order under §2 item 27, as
entry 1448 §3 item 1 gives the procedure, capacity judged before and after each part; then entry 1448 §3 item 3,
which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work (entry 1458 §3). The next Claude
Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3) and the five guard verdicts (the
Owed item below).
*Former wording, kept:* **Next:** a Cowork sitting takes the five guard verdicts (entry 1448 §3 item 2): they are a different kind of work
from the sorting, so their standing reads are first put to the user under ruling 5 of 2026-11-27 (§2 item 9); then
each verdict, checked at its script, goes to the user one per turn. Codex's draft batches for groups 2, 3 and 4 are
then sorted in their order under §2 item 27, as entry 1448 §3 item 1 gives the procedure; then entry 1448 §3 item 3,
which is entry 1444 §3 items 3 and 4: the academia replies come after the ledger work (entry 1457 §3). The next Claude
Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3).
*Former wording, kept:* **Next:** a Cowork sitting lands Batch 14's second part, files 8 to 18 of Codex's draft batch "group 1, part 2" (the
triage log of 14 November, the nine reference lists under `scratch/`, `topics.txt`; all records by both models), under
§2 item 27, as entry 1448 §3 item 1 gives the procedure, capacity judged before and after (entry 1456 §3); then entry
1448 §3 items 2 and 3; the next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447
§3). The academia replies come after the ledger work (entry 1444 §3).
*Former wording, kept:* **Next:** a Cowork sitting lands the next of Codex's draft batches, "group 1, part 2" (18 files), under §2 item 27,
as entry 1448 §3 item 1 gives the procedure, capacity judged before and after (entry 1455 §3); then entry 1448 §3 items
2 and 3; the next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3). The
academia replies come after the ledger work (entry 1444 §3).
*Former wording, kept:* **Next:** a Cowork sitting lands Batch 13 part 7, the remaining 3 files of Codex's draft batch "group 1, part 1"
(the paper intake, the paper-folder coverage record, the roadmap) under §2 item 27, capacity judged before and after
(entry 1454 §3); the next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3).
The academia replies come after the ledger work (entry 1444 §3).
*Former wording, kept:* **Next:** a Cowork sitting lands Batch 13 part 6, the remaining 7 files of Codex's draft batch "group 1, part 1"
under §2 item 27, capacity judged before and after (entry 1453 §3); the next Claude Code dispatch, whatever it is,
carries the readers check file's §4 (entry 1447 §3). The academia replies come after the ledger work (entry 1444 §3).
*Former wording, kept:* **Next:** a Cowork sitting lands Batch 13 part 5 onward, the remaining 12 files of Codex's draft batch "group 1,
part 1" under §2 item 27, capacity judged before and after each part (entry 1452 §3); the next Claude Code dispatch,
whatever it is, carries the readers check file's §4 (entry 1447 §3). The academia replies come after the ledger work
(entry 1444 §3).
*Former wording, kept:* **Next:** a Cowork sitting lands Batch 13 part 4 onward, the remaining 19 files of Codex's draft batch "group 1,
part 1" under §2 item 27, capacity judged before and after each part (entry 1451 §3); the next Claude Code dispatch,
whatever it is, carries the readers check file's §4 (entry 1447 §3). The academia replies come after the ledger work
(entry 1444 §3).
*Former wording, kept:* **Next:** a Cowork sitting lands Batch 13 part 3 onward, the remaining 28 files of Codex's draft batch "group 1,
part 1" under §2 item 27, capacity judged before and after each part (entry 1450 §3); the next Claude Code dispatch,
whatever it is, carries the readers check file's §4 (entry 1447 §3). The academia replies come after the ledger work
(entry 1444 §3).
*Former wording, kept:* **Next:** a Cowork sitting lands Batch 13 part 2 onward, the remaining 34 files of Codex's draft batch "group 1,
part 1" under §2 item 27, capacity judged before and after each part (entry 1449 §3); the next Claude Code dispatch,
whatever it is, carries the readers check file's §4 (entry 1447 §3). The academia replies come after the ledger work
(entry 1444 §3).
*Former wording, kept:* **Next:** a Cowork sitting lands the next of Codex's draft batches under §2 item 27, group 1 part 1 first, capacity
judged after each (entry 1448 §3); the next Claude Code dispatch, whatever it is, carries the readers check file's §4
(entry 1447 §3). The academia replies come after the ledger work (entry 1444 §3).
*Former wording, kept:* **Next:** a Cowork sitting checks the third and fourth outputs' sections at their files and lands them (entry 1444 §3
items 2 to 4); the next Claude Code dispatch, whatever it is, carries the readers check file's §4 (entry 1447 §3). The
academia replies come after the ledger work (entry 1444 §3).
*Former wording, kept:* **Next:** a Cowork sitting checks the readers' list at the code for the next Claude Code dispatch (entry 1443 §3 item
4), its standing reads put to the user first under ruling 5 of 2026-11-27 (§2 item 9); then the third and fourth
outputs' sections are checked at their files and landed (entry 1443 §5 and §6). The academia replies come after the
ledger work (entry 1444 §3) (entry 1446 §3).
*Former wording, kept:* **Next:** a Cowork sitting settles the five corrections that change a class or a destination from the record (with
T27 (a) against OD-3a), and lands the 19 corrections and the 18 entries' batches as the check file of 2026-12-05 gives
them, the ledger regenerated and proved (entry 1445 §3 item 1); the readers' list goes to the next Claude Code
dispatch; then the third and fourth outputs' sections are checked at their files and landed (entry 1443 §5 and §6).
The academia replies come after the ledger work (entry 1444 §3).
*Former wording, kept:* **Next:** a Cowork sitting checks the first Codex output's judgments at their sources, the review's disputed lines
first, settles the five corrections from the record with the gathered sources, and lands the 19 corrections and the
batches for the 18 entries, as entry 1443 §3 items 2 and 3 give them; the readers' list goes to the next Claude Code
dispatch; then the third and fourth outputs' sections are checked at their files and landed (entry 1443 §5 and §6;
their quotations already hold, entry 1444 §2 item 2). The academia replies come after the ledger work (entry 1444 §3).
*Former wording, kept:* **Next:** Codex, with Astra 6.2, runs the review-and-sources instruction; then a Cowork sitting checks its output at
the files, uses the review to check the drafts' judgments, settles the five corrections from the record with the
gathered sources, and lands the 19 corrections and the batches for the 18 entries, as entry 1443 §3 gives them; the
readers' list goes to the next Claude Code dispatch. The third Codex output is checked next and its sections used
for the sorting's later batches (entry 1443 §5), the new items landed from the fourth output's distinct list (§6).

**Owed, not yet placed in that order:**
- **The axis's six unread facts** (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_joint_ratification_sitting.md`,
  "A", 22:18): the melodic-phrase boundaries, stock-pattern instances, relative motion, vertical intervals, voicing and
  stand-in are published by the axis, read by no layer and not named in `FRAMEWORK.md` §3.2. At the measurement-design
  phase each gets its reader named, or is declared dormant with its future reader named (the fact-publication
  corollary in `CLAUDE.md`). Added 2026-12-07 by the sitting booted on entry 1580.
- **`tools/audit/defense_share.json` left out of date by the OI-384 commit `110383e4b0…`**: it records the whole
  session-start read as 229,962, and `gen_defense_share.py` re-derives that read through the imported
  `gen_session_start_read_size`, which now gives 229,975 because the list of gating rows grew. The end-state guard run
  of that run found it newly failing and committed nothing. The next Claude Code dispatch, whatever it is, regenerates
  it (admitted: the whole-read denominator and the shares that follow from it), then runs the guard and commits
  `tools/audit/guard_state.json` (entry 1540 §2 item 7) [checked: both values and the import at the objects].
  *(Carried by the same dispatch, act 1, entry 1583; not yet run.)*
  *(Done 2026-12-07 by act 1 of that dispatch's rerun, commit `f5773d1f60…` [checked at the objects, entry 1585]. The
  same commit left `tools/audit/l3_outgoing_population.json` and `tools/audit/per_session_reading.json` out of date as
  well; the rerun stopped on them at act 3. Their regeneration, and the guard run this item names, are carried by
  `records/cc/instructions/cc_instruction_applier_extension_resume_2026_12_07.md`, acts A and E; not yet run. Added by
  the sitting booted on entry 1584; the text above is kept.)*
  *(That run stopped at act A and did neither. Carried now by
  `records/cc/instructions/cc_instruction_applier_extension_resume_second_2026_12_07.md`, which points at the first resume
  dispatch's acts A and E; not yet run. Added by the sitting booted on entry 1585; the text above is kept.)*
  *(Done 2026-12-07 by that run: the three regenerations in commit `9e26a33a3c…`, and the end-state guard run in
  commit `ca85dd90c0…`, whose summary equals the start's (run 78, passing 65, failing 13, the same failing tools) with
  no unclassified candidate [checked at the objects, entry 1587]. Added by the sitting booted on entry 1586; the text
  above is kept.)*
- **Two wordings of ours wider than the papers they cite, found at the papers by Batch 18's fourth part** (entry 1471
  §2), for the next gathered specification-edit run (§2 item 24): (1) `FRAMEWORK.md` §S2 says Koops and others found
  systems above human agreement "on the same data" and "conclude" they fit one annotator; the paper compares with
  datasets that only overlap its own and says this "suggests" it (PDF pp. 3, 18); DP11 and the line beside it at §S7
  rest on it; (2) Och's 12.2 against 19.6, cited unqualified in `FRAMEWORK.md` DP-P and DP16 and in L2-S38's Defense,
  is the development-corpus figure (Table 2); the held-out one is 11.3 against 17.2 (Table 3). Wording only; no
  algorithm changes [checked at the papers; reading: that both are corrections, not rulings].
- **Three more wordings of `FRAMEWORK.md` that do not match the papers they cite, found by Batch 18's fifth part**
  (entry 1472 §2), for the same gathered specification-edit run (§2 item 24): (1) the tonality–chord boundary
  condition gives to "Catteau and colleagues" a sentence that is Rocher and others' 2010 (PDF p. 3), as L2-S3's
  Defense already has it; (2) Raphael and Stoddard "could not" add voices (at present `FRAMEWORK.md` lines 350–351,
  without their names, and 1842–1843), where the paper chose to begin without them and assumes voiced data (PDF p. 5);
  (3) DP-O states two findings as fact without naming their sources, which DP15 names (Harasim and colleagues,
  Tsushima and colleagues). Wording only; no algorithm changes [checked at the papers and at `FRAMEWORK.md`; reading:
  that all three are corrections, not rulings].
- **One more wording of `FRAMEWORK.md` wider than the paper it cites, found by Batch 18's sixth part** (entry 1473
  §2), for the same gathered specification-edit run (§2 item 24): DP-O and DP15 say Tsushima and others' induced
  categories correspond to textbook harmonic functions "only while the models are small"; the paper says they "often"
  do "when the model size is small" (PDF pp. 2 and 18) and that larger models use different states for different
  contexts (p. 17). The italic "*often perform no better*" is not the paper's wording ("worked at most equivalently
  and often worse", p. 15), its substance holding. Wording only; no algorithm changes [checked at the paper; reading:
  that it is a correction, not a ruling].
- **Why the shell guard admitted `Get-Item` in the two landing runs of 2026-12-02** is still not established (entry
  1418 §2 item 5; entry 1425 §2). *(Updated 2026-12-02, entry 1426; this item also named entry 1425's two corrections
  as owed a check, now made.)*
- **`tools/audit/period_stratum_split.json` left out of date by the regeneration commit `aece897ab3`**: it records the
  SHA-256 of `tools/audit/specification_document_set.json`, which that commit rewrote, so its `--check` now gives 1
  and the guard stands at 69 passing, 14 failing. Regenerated by the next Claude Code dispatch before its other acts,
  with a search of the tools for every other reader of the six regenerated files (entry 1432 §2 items 3 and 4, §3
  item 2) [checked: the cause at the tool and the two blobs; relayed: the guard counts, from Claude Code's
  closing message]. *(Done 2026-12-06, commit `dcc4f95953…`, with the readers search; verified at the objects by the
  sitting that wrote entry 1540.)*
- **The lighter applier-run instruction changed to carry §2 item 23** (regenerate and commit, in the same run, every
  derived measurement file its own application commit makes stale), before its next use (the user's ruling 2 of
  2026-12-02, 23:50) [checked].
- **The applier extended to admit edits that build on one another** (the user's ruling "B" of 2026-12-07, 15:56; Ruling 1
  of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`): an edit whose current text lies inside or across text earlier edits
  in the same run put in is admitted as one combined change checked by C1 to C4, every other refusal standing; by a
  Claude Code dispatch of its own, with a test that each existing refusal still fires and a test on the coherence
  review edit list's seven overlapping edits (11, 12, 17, 18, 21, 38, 39), then verified by a Cowork sitting (#19),
  before the applier run on that list (entry 1560) [checked: the refusal at the applier's code; reading: the order].
  *(Carried by `records/cc/instructions/cc_instruction_applier_extension_and_landing_2026_12_07.md`, written and checked
  by tool 2026-12-07, entry 1583; not yet run.)*
  *(Its rerun stopped at act 3, before the extension was made. Carried by
  `records/cc/instructions/cc_instruction_applier_extension_resume_2026_12_07.md`, act B, which carries out the earlier
  dispatch's act 4 and §6 unchanged; not yet run. Added by the sitting booted on entry 1584; the text above is kept.)*
  *(That run stopped at act A, before act B. Carried now by
  `records/cc/instructions/cc_instruction_applier_extension_resume_second_2026_12_07.md`, which points at the first resume
  dispatch's act B unchanged; not yet run. Added by the sitting booted on entry 1585; the text above is kept.)*
  *(Done 2026-12-07 by that run, commit `64af623557…`, and verified at the objects by the sitting booted on entry 1586
  (entry 1587): the three tool files at their pinned blobs; the tests rerun on container copies, 34 of 34 on the
  extended applier and 27 of 34 on the applier as it was, failing exactly the seven chained cases; both edit lists
  applied in turn to copies of the five specification files, reaching the second list's five expected blobs. Added by
  the sitting booted on entry 1586; the text above is kept.)*
- **The five guard verdicts, ruled 2026-12-05, carried into the tools by the next Claude Code run** (entry 1458; the
  ruling record of that date §7): the verdicts into `tools/audit/gen_guard_classification.py`, the four point-in-time
  tools into `gen_guard_state.HISTORICAL` after the reader enumeration of Ruling 1 of 2026-10-14, the pin of Ruling 6,
  and the reach gap of `gen_evidence_pin_membership.py` recorded as a finding [checked]. *(Done 2026-12-06, commits
  `8cd378df4f…`, `ce5461eae4…` and `110383e4b0…` (OI-384); verified at the objects by the sitting that wrote entry
  1540.)*
  *Former wording, kept:* "**The five verdicts missing from `tools/audit/gen_guard_classification.py`**
  (`gen_l0_l1_outgoing_population.py`, `gen_l2_withheld_documents.py`, `gen_l3_outgoing_population.py`,
  `gen_per_session_reading.py`, `gen_withheld_family_reading.py`), each a judgment under the user's ruling R4 of
  2026-08-04 (entry 1337) [reading]."
- **The British spelling *"summarises"*** in two new texts of the L3 file (Edits 33 and 37 of the second list, both the
  face (h) surface's wording, the second inside a quotation), with the file's other British spellings: the sitting that
  next writes against the L3 file settles from the record whether they are fixed or recorded as discarded (entry 1354
  §2 item 6) [reading]. The applier run of 2026-12-02 raised the same kind of point (British spellings, *tension*, bare
  *register*), carried to the reserved-word cleanup (OI-229) and a spelling sweep, not patched (entry 1418 §2 item 4).
- **Carried by the L3 ratification act's close, owed, not placed** (added 2026-11-29, entry 1327) [reading, from the
  surface 11 part 2 §4]: the catalog's final content, which catalog rows (among them 46.14 and 57.453) wait on, *"confirmed
  at the ratification act"* though the L3 file holds none to confirm, where it is confirmed UNSETTLED; D-406 and D-341,
  sent *"by L2 Ruling 1 to the ratification act"*, which act UNSETTLED; the register status of D-033 and D-034 (with
  D-472's) for the register's own route; Δ7 (what earns a layer) for the coherence review.
- **After the L3 application's close, owed:** the documentation-only corrections of entry 1254 §2 item 3
  (findings 9, 10, 11 and 16), as staleness fixes in a dispatch of their own, with the reading file's missing §10 entry
  for Row 3.5 (iii)'s remainder (the granularity surface §3 (ii); added 2026-11-29, entry 1311); and B6, with the L3 ratification act's
  decision on L3-S6 (entry 1254 §3 step 3) [relayed: carried by pointer through entries 1260 §3 item 8 and 1276 §3 step
  3, and not named since; whether they are done was not re-checked]. The external audit report is at
  `ratification_surfaces/external_audit_report_2026_11_27.md`; its links to `FRAMEWORK.md` give line numbers of
  2026-11-27, so a passage is found by its words (entry 1312) [relayed].
  *Corrected 2026-12-07 (entry 1541), a staleness fix under the user's rule of 2026-09-22:* the record has since split
  these. `ratification_surfaces/cowork_next_work_after_l3_cycle_surface_rewrite_2026_11_30.md` §2 items 3 and 4
  [checked]: findings 10, 11 and the L2 half of 16, with the Row 3.5 (iii) entry, go by a Claude Code dispatch of their
  own as staleness fixes; finding 9 and B6 go to the coherence review, where the surface's §3 item 10 now carries them.
  **Still owed:** the three staleness fixes and the Row 3.5 (iii) entry; at the current files the three wordings stand
  as the audit found them [checked by search, 2026-12-07]; the Row 3.5 (iii) entry not checked. Edits to ratified files
  go by an edit list and an applier run (§6 step 3) [reading]. The text above is kept as it stood.
- **The grading tool's reading of a sharp before a lower-case vi or vii in minor** (found by the sitting that wrote
  entry 1548, the part (i) surface's §3; not ruled): `tools/dcml_parser.py`, `_compute_root_pc`, reads numerals under
  the quality setting and applies a written sharp on top, so by its own comment a minor-key `#viio` is rooted on the
  tonic, where the DCML labels read and RomanText's stated default make it the leading-tone chord. The next Claude Code
  dispatch, whatever it is, carries an open-items row for it (index row and detail file, its gating place left to the
  derivation) with a read-only check: how music21 roots `#viio` in a minor key under each of RomanText's four settings,
  and whether any file under the gate's ground truth writes `#vi` or `#vii` in lower case in a minor key. No fix and no
  re-measurement [checked at the tool's code; reading: that the labels mean the leading-tone chord].
  *(Not carried by the application run's instruction of 2026-12-07 (entry 1588 §2 item 5): the row's text is this
  side's to write, and a new row changes `OPEN_ITEMS.md`, from which derived files are built that a row left out of
  date once already that day (the OI-384 row, entry 1585). It goes by a dispatch of its own, written with the row's
  text. Added by the sitting booted on entry 1587; the text above is kept.)*

**After the L3 cycle** (entry 1259 §2 item 4; entry 1254 §3 step 4) [checked at those entries]: the whole-architecture
coherence review that ends the detail phase; the measurement-design phase; the voice-leading second axis, *"with its own
layers"*, *"not ready"*; the boundary contracts. The plan does not say how many sittings these take.
**How the fix plan is carried out** (idea 3 of the user's, 2026-12-03, 09:53; §3 of
`records/cowork/rulings/cowork_rulings_2026_12_03_research_check_and_build_order_sitting.md`; added by the sitting
booted on entry 1439) [checked at the record]: after the audit, the fix plan is carried out in dependency order,
starting from the facts taken from the score; each block is specified, built, tested and proved before the next, with
each layer's proof criterion stated when its most detailed specification is written. For our method the unit at L2 is
the layer, L2 being one decision; block by block applies to parallel methods under `FRAMEWORK.md` §8.7. A sharpening of
the fix plan of 2026-08-15, not a new route; the audit and #8's gate are unmoved. The record's words govern.
**One input to the coherence review from the L3 ratification act** (added 2026-11-30, entry 1356) [checked at the
record]: L3-S30's Defense sentence on `V6 V65` stays as written and goes with audit finding 9 to that review (Ruling 1
of `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_f_sitting.md`). The audit's findings that go
there are in entry 1254 §2 item 3.
**Inputs to the coherence review from the axis draft** (moved here from §6's former note of the sitting after entry
1410) [relayed]: the advisory's home (C-20) and the outgoing texture classifier against shape statement 8 (C-27), both
in the axis file's §11; and, from the melodic-phrase ruling, that L3's input of the axis's per-voice profiles is settled.
**Input to the coherence review, and a routing to the measurement-design phase** (the user's ruling "Agree with B",
22:42 on 2026-11-29, recorded in `records/cowork/rulings/cowork_rulings_2026_11_29_antigravity_placement_sitting.md`;
added 2026-11-29 by the sitting booted on entry 1323) [checked at the record]: the research compilation at
`C:\s\ms-antigravity` is considered at the whole-architecture coherence review that closes the detail-specification
phase, triggered by the compilation's own handover with its research-map ↔ software-architecture compatibility
appendix, and read through that handover. Its empirical comparisons go to the measurement-design phase, each measured
before anything is adopted (the user's rule of 2026-10-07). It is a placement only: it changes no algorithm and pauses
nothing; the L3 ratification act continues. Declined: A (now, pausing the act) and C (after measurement design).
*Former wording of this paragraph, kept (2026-11-29, entry 1323): the paragraph ended at "The plan does not say how
many sittings these take." and named no input to the coherence review.*
**For the measurement-design phase** (Ruling 3 of the face (a) record, 2026-11-29, entry 1313) [checked]: test whether
publishing, as the principal chord symbol, the merged symbol with the greatest total mass would improve chord-symbol
accuracy. It may not be adopted before it is measured (#18 to #20).
Also for that phase (added 2026-11-29, entry 1323) [reading]: key-areas Ruling 2's named later route, a nested, weighed
key-area grouping, *"a question opened by measurement, not decided"* (the 2026-11-03 key-areas record §2b) [checked at
the record].
Also for that phase (added 2026-12-02, entry 1422) [checked at the record]: the three rival routes for weighing
readings of different inference methods (a fitted combination; calibrating each method, then combining; never
combining) compared on held-out annotated music (Ruling 3 of
`records/cowork/rulings/cowork_rulings_2026_12_02_research_protection_sitting.md`).
Also for that phase (added 2026-12-06, entry 1524) [checked at the papers]: for principle 21's ceiling (OI-179), the
candidate brackets the academia reply to question 1 led to, each with its limits as entry 1524 §2 item 3 states them:
Willingham's three researcher-against-expert κ values on five Bach chorales (chord-symbol labels, independence not
stated) and Koops and others' pairwise agreement by chord-label granularity (popular music, by ear from audio). The
*Winterreise* local keys are not independent, by the dataset paper's own words. Nothing is decided.
Also for that phase (added 2026-12-07, entry 1550) [checked at the record]: whether to adopt Aldwell, Schachter and
Cadwallader's four-part rules (2011, pp. 93 to 110) as PW-3 (b)'s rule set and their close, open and keyboard positions
as VC-2 (b)'s voicing types, measured on the part-writing validation data of the user's ruling of 2026-07-04 (Ruling 1
of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_d_item_11_sitting.md`).
Also for that phase (added 2026-12-07, entry 1552) [checked at the record]: whether any axis fact that a spine layer
could read without a cycle improves that layer's reading on held-out data, the per-moment coupling (Ruling 2 of
`records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_a_sitting.md`).
Also for that phase (added 2026-12-07, entry 1552) [checked at the record]: stream inference as a candidate method
aimed at L2-S24's declared loss, typed as a stream under D-389, entering only if a held-out measurement shows it
improves the reading, with the user's addition that Academia or Codex might find research on it (Ruling 3 of the same
record).
Also for that phase (added 2026-12-07, entry 1552) [checked at the record]: VL-C's texture classifier (outgoing design
§5.3) and row 13's layer taxonomy as candidate methods for a possible texture object (Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_b_sitting.md`).

**Open with the user, not ruled** [relayed, through entries 1211 §3 step 2, 1192 §3 step 3 and 1218 §2 item 5; not
re-checked whether each still stands]: entry 1185 §3 step 4; the four overrulable choices of entry 1191 §2 item 3;
session 2's §L.15 amendment 4 (session 8's report §6 item 3); the settlements of entry 1205 §2 item 2, entry 1208 §2 item
2 and entry 1210 §2 item 2; and whether to remove the untracked duplicate
`records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` (byte-identical to
session 18's instruction; entry 1218 §2 item 5). Added by the rewrite [relayed from §6's former notes]: the centrality
verdicts of the slice's rows, each a reading open to him (entries 1376 to 1403), and row 16's re-grading now that the
thesis reprints it (entry 1394).

---

*Provenance: written by the Cowork sitting booted on entry 1296, 2026-11-29 (Stockholm), from entry 1259 §0 and entry
1260 §0 as its starting content (entry 1260 §3 item 6; the reading-list surface §4). Updated in place since by the
sittings booted on entries 1297 to 1417, each change recorded in that sitting's handoff entry; the account of each
update to the one recorded in entry 1404 stands in this file's blob `4b6a3ae150…` in commit `9a3a154692` (the sittings
whose entries are 1405 to 1417 added no line here; their changes are in their entries), and the changes of the sitting
whose entry is 1418 (§2 item 17, a §6 progress note) are in entry 1418 §1 to §3. Updated by the sitting booted on entry 1418,
2026-12-02: §6 rewritten to the form §1 item 3 requires — one Done line per finished step naming its entries, the steps
still owed, one Next line; the standing rules of the user's found in §6's progress notes moved to §2 as pointers (items 18
to 21) and two carried inputs to the coherence review and two open points placed; §1, §3, §4 and §5 and §2 items 1 to 17
unchanged; the former text is in the blob named above. Updated by the sitting booted on entry 1424,
2026-12-02: one Done line added in §6, the Next line replaced, and the first "Owed" item updated in place; nothing else
changed. Updated by the sitting booted on entry 1425, 2026-12-02: the same three changes; nothing else changed.
Updated by the sitting booted on entry 1426, 2026-12-02: one Done line added in §6 and the Next line replaced; nothing
else changed. Updated by the sitting booted on entry 1427, 2026-12-02: the same two changes; nothing else changed.
Updated by the sitting booted on entry 1428, 2026-12-02: one Done line added in §6, the Next line replaced, one Owed
item removed as done (now on that Done line) and one added; nothing else changed. Updated by the sitting booted on
entry 1429, 2026-12-02: one Done line added in §6 and the Next line replaced; nothing else changed. Updated by the
sitting booted on entry 1430, 2026-12-02: the same two changes; nothing else changed. Updated by the sitting booted on
entry 1431, 2026-12-02: one Done line added in §6, the Next line replaced, one Owed item removed as done (now on that
Done line) and one added; then, on the user's three rulings of 23:50, §2 items 22 to 24 added, a note added under
§6 step 3, the Next line replaced again and one Owed item added; then one Done line added for the ledger's first
batch and the Next line replaced; nothing else changed. Updated by the sitting booted on entry 1433, 2026-12-03: one
Done line added in §6 and the Next line replaced; nothing else changed. Updated by the sitting booted on entry 1434,
2026-12-03: §2 item 25 added, two Done lines added in §6 and the Next line replaced; nothing else changed. Updated by
the sitting booted on entry 1435, 2026-12-03: one Done line added in §6 and the Next line replaced; nothing else
changed. Updated by the sitting booted on entry 1436, 2026-12-03: the same two
changes; nothing else changed. Updated by the sitting booted on entry 1437, 2026-12-03: the same two changes; nothing
else changed. Updated by the sitting booted on entry 1438, 2026-12-03: the same two changes; nothing else changed.
Updated by the sitting booted on entry 1439, 2026-12-03: §2 item 26 added; in §6 one Done line, one Owed item and one
paragraph under the work after the L3 cycle added, and the Next line replaced; nothing else changed.
Updated by the sitting booted on entry 1440, 2026-12-03: one Done line added in §6, the Next line replaced, and one Owed
item replaced by its successor; nothing else changed. Updated by the sitting booted on entry 1441, 2026-12-03: one
Done line added in §6 and the Next line replaced; nothing else changed. Updated by the sitting booted on entry 1442,
2026-12-03: the same two changes; nothing else changed; then, after the user lifted its read-only state, one more
Done line and a sentence added to the Next line; nothing else changed; on 2026-12-04, the same again. Updated by the sitting booted on entry 1443, 2026-12-05: one Done line added in §6 and
the Next line replaced, its former wording kept beside it; nothing else changed. Updated by the sitting booted on entry
1444, 2026-12-05: the same two changes; nothing else changed. Updated by the sitting booted on entry 1445, 2026-12-05:
one Done line added in §6, the Next line replaced, its former wording kept beside it, and one Owed item removed as done
(now on that Done line); nothing else changed. Updated by the sitting booted on entry 1446, 2026-12-05:
one Done line added in §6 and the Next line replaced, its former wording kept beside it; nothing else changed.
Updated by the sitting booted on entry 1447, 2026-12-05: §2 item 27 added; one Done line added in §6 and the Next
line replaced, its former wording kept beside it; nothing else changed. Updated by the sitting booted on entry 1448,
2026-12-05: one Done line added in §6 and the Next line replaced, its former wording kept beside it; nothing else
changed. Updated by the sitting booted on entry 1449, 2026-12-05: the same two changes; nothing else changed. Updated by
the sitting booted on entry 1450, 2026-12-05: the same two changes; nothing else changed. Updated by the sitting booted
on entry 1451, 2026-12-05: the same two changes; nothing else changed. Updated by the sitting booted on entry 1452,
2026-12-05: the same two changes; nothing else changed. Updated by the sitting booted on entry 1453, 2026-12-05:
the same two changes; nothing else changed. Updated by the sitting booted on entry 1454, 2026-12-05: the same two
changes; nothing else changed. Updated by the sitting booted on entry 1455, 2026-12-05: the same two changes; nothing
else changed. Updated by the sitting booted on entry 1456, 2026-12-05: the same two changes; nothing else changed.
Updated by the sitting booted on entry 1457, 2026-12-05: one Done line added in §6, the Next line replaced, and one
Owed item replaced by its successor, each former wording kept; nothing else changed. Updated by the sitting booted on entry
1458, 2026-12-05: one Done line added in §6 and the Next line replaced, its former wording kept; nothing else
changed. Updated by the sitting booted on entry 1459, 2026-12-05: the same two changes; nothing else changed. Updated by the
sitting booted on entry 1460, 2026-12-05: the same two changes; nothing else changed. Updated by the sitting booted on
entry 1461, 2026-12-05: the same two changes; nothing else changed. Updated by the sitting booted on entry 1462,
2026-12-05: the same two changes; nothing else changed. Updated by the sitting booted on entry 1463, 2026-12-05: the
same two changes; nothing else changed. Updated by the sitting booted on entry 1464, 2026-12-05: the same two
changes; nothing else changed. Updated by the sitting booted on entry 1465, 2026-12-05: the same two changes; nothing
else changed. Updated by the sitting booted on entry 1466, 2026-12-05: the same two changes; nothing else changed. Updated by
the sitting booted on entry 1467, 2026-12-05: the same two changes; nothing else changed. Updated by the sitting booted
on entry 1468, 2026-12-05: the same two changes; nothing else changed. Updated by the sitting booted on entry 1469,
2026-12-05: the same two changes; nothing else changed. Updated by the sitting booted on entry 1470, 2026-12-05: one
Done line added in §6, the Next line replaced, its former wording kept, and one Owed item added; nothing else changed. Updated by the sitting booted on entry 1471, 2026-12-05: the same
three changes; nothing else changed. Updated by the sitting booted on entry 1472, 2026-12-05: the same three
changes; nothing else changed. Updated by the sitting booted on entry 1473, 2026-12-05: one Done line added in §6
and the Next line replaced, its former wording kept; nothing else changed. Updated by the sitting booted on entry 1474, 2026-12-05: the
same two changes; nothing else changed. Updated by the sitting booted on entry 1475, 2026-12-05: the same two
changes; nothing else changed. Then, at the user's ruling of 17:55: §2 item 27 given the lighter treatment
for files with no offer, its former wording kept; nothing else changed. Updated by the sitting booted on entry 1476,
2026-12-05: one Done line added in §6 and the Next line replaced, its former wording kept; nothing else changed.
Updated by the sitting booted on entry 1477, 2026-12-05: the same two changes; nothing else changed.
Updated by the sitting booted on entry 1478, 2026-12-05: the same two changes; nothing else changed.
Updated by the sitting booted on entry 1479, 2026-12-05: the same two changes; nothing else changed.
Updated by the sitting booted on entry 1480, 2026-12-05: the same two changes; nothing else changed.
Updated by the sitting booted on entry 1481, 2026-12-05: the same two changes; nothing else changed.
Updated by the sitting booted on entry 1482, 2026-12-05: the same two changes; nothing else changed.
Updated by the sitting booted on entry 1483, 2026-12-05: the same two changes; nothing else changed.
Updated by the sitting booted on entry 1484, 2026-12-05: the same two changes; nothing else changed.
Updated by the sitting booted on entry 1485, 2026-12-05: the same two changes; nothing else changed.
Updated by the sitting booted on entry 1486, 2026-12-05: the same two changes; nothing else changed.
Updated by the sitting booted on entry 1487, 2026-12-05, at the user's addendum of 19:44: §2 item 28 added; §2 item 4
left unchanged, because the ruling record of 2026-08-15 already settles which errors count; nothing else changed.
Then, by the same sitting: one Done line added in §6 and the Next line replaced, its former wording kept; nothing else
changed.
Updated by the sitting booted on entry 1488, 2026-12-05: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1489, 2026-12-05, at the user's words of 20:03: §2 item 29 added; §2 items 1 to
28 unchanged. Then, by the same sitting: one Done line added in §6 and the Next line replaced, its former wording kept;
nothing else changed.
Updated by the sitting booted on entry 1490, 2026-12-05: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1491, 2026-12-05: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1492, 2026-12-05: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1493, 2026-12-05: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1494, 2026-12-05: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed. Then, by the same sitting, at the user's ruling of 21:22: a second
Done line added in §6 and the Next line replaced again, its former wording kept; nothing else changed.
Updated by the sitting booted on entry 1495, 2026-12-05: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1496, 2026-12-05: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1497, 2026-12-05: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1498, 2026-12-05: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1499, 2026-12-05: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1500, 2026-12-06: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1501, 2026-12-06: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1502, 2026-12-06: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1503, 2026-12-06: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1504, 2026-12-06: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated again by the same sitting, 2026-12-06, on the user's direction of 12:49: the Next line replaced to name the
procedure's new tool (entry 1506), its former wording kept; nothing else changed.
Updated by the sitting booted on entry 1506, 2026-12-06: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1507, 2026-12-06: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1508, 2026-12-06: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1509, 2026-12-06: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1510, 2026-12-06: two Done lines added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1511, 2026-12-06: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated again by the same sitting, 2026-12-06, on the user's direction of 16:34: the Next line replaced to name
the three additions to `part_check.py` (entry 1512 §3 item 1), its former wording kept; nothing else changed.
Updated by the sitting booted on entry 1512, 2026-12-06: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1513, 2026-12-06: two Done lines added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1515, 2026-12-06: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1516, 2026-12-06: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1517, 2026-12-06: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1518, 2026-12-06: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1519, 2026-12-06: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1520, 2026-12-06: two Done lines added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1521, 2026-12-06: two Done lines added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1522, 2026-12-06: one Done line added in §6 and the Next line replaced, its
former wording kept; nothing else changed.
Updated by the sitting booted on entry 1523, 2026-12-06: one Done line and one measurement-design line added in §6 and
the Next line replaced, its former wording kept; nothing else changed.
Updated by the sitting booted on entry 1524, 2026-12-06: §2 item 30 added; one Done line added in §6 and the Next line
replaced, its former wording kept; nothing else changed.
Updated by the sitting booted on entry 1525, 2026-12-06: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting booted on entry 1526, 2026-12-06: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting booted on entry 1527, 2026-12-06: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting booted on entry 1528, 2026-12-06: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting booted on entry 1529, 2026-12-06: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting booted on entry 1530, 2026-12-06: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting booted on entry 1531, 2026-12-06: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting booted on entry 1532, 2026-12-06: §2 item 31 added; one Done line added in §6 and the Next line
replaced, its former wording kept; nothing else changed.
Updated by the sitting booted on entry 1533, 2026-12-06: the Next line replaced, its former wording kept; nothing else
changed.
Updated by the sitting that wrote entry 1535, 2026-12-06: §2 item 31 given one sentence (the
sweep's route); the Next line replaced, its former wordings kept; nothing else changed.
Updated by the sitting that wrote entry 1536, 2026-12-06: the Next line replaced, its former wording kept; nothing else
changed.
Updated by the sitting that wrote entry 1537, 2026-12-06: the Next line replaced, its former wording kept; nothing else
changed.
Updated by the sitting that wrote entry 1538, 2026-12-06: the Next line replaced, its former wording kept; nothing else
changed.
Updated by the sitting that wrote entry 1539, 2026-12-06: the Next line replaced, its former wording kept; nothing else
changed.
Updated by the sitting that wrote entry 1540, 2026-12-07: the Next line replaced, its former wording kept; two Owed items
marked done and one Owed item added; nothing else changed.
Updated by the sitting that wrote entry 1541, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; one Owed item given a dated correction, its text kept; nothing else changed.
Updated by the sitting that wrote entry 1542, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1543, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1544, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1545, 2026-12-07: one dated sentence added in §4; one Done line added in §6 and
the Next line replaced, its former wording kept; nothing else changed.
Updated by the sitting that wrote entry 1546, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1547, 2026-12-07: one dated sentence added in §4; one Done line added in §6 and
the Next line replaced, its former wording kept (the new line gives the audit's finding 4 as report lines 37 to 45, the
range checked at the report, where the former line gave 37 to 44); nothing else changed.
Updated by the sitting that wrote entry 1548, 2026-12-07: one dated sentence added in §4; one Done line added in §6, the
Next line replaced, its former wording kept, and one Owed item added; nothing else changed.
Updated by the sitting that wrote entry 1549, 2026-12-07: one dated sentence added in §4; one Done line added in §6 and
the Next line replaced, its former wording kept; nothing else changed.
Updated by the sitting that wrote entry 1550, 2026-12-07: one Done line added in §6, the Next line replaced, its former
wording kept, and one measurement-design input added; nothing else changed.
Updated by the sitting that wrote entry 1551, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1552, 2026-12-07: one Done line added in §6, the Next line replaced, its former
wording kept, and three measurement-design inputs added; nothing else changed.
Updated by the sitting that wrote entry 1553, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1554, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1555, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1556, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1557, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1558, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1559, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1560, 2026-12-07: one Done line and one Owed item added in §6 and the Next line
replaced, its former wording kept; nothing else changed.
Updated by the sitting that wrote entry 1561, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1562, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1563, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting booted on entry 1563, 2026-12-07: one paragraph added in §6 before the Next line, recording the
user's direction of 16:19 on when the working method is revised; nothing else changed.
Updated by the sitting that wrote entry 1564, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1565, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1566, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1567, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1568, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1569, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1570, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1571, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1572, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1573, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1574, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1575, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1576, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1577, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1578, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1579, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1580, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated by the sitting that wrote entry 1581, 2026-12-07: one Done line added in §6 and the Next line replaced, its former
wording kept; nothing else changed.
Updated again by the same sitting, 2026-12-07, at the user's direction of 22:11: §2 item 32 added; one note added after
§6's 16:19 paragraph and one after the Next line, each keeping the text above it; nothing else changed.
Then, after the ruling of 22:15: §2 item 32 gains the ruling; nothing else changed.
Then, after the ruling of 22:18: one Owed item added in §6; nothing else changed.
Then, after the ruling of 22:20: the Next line replaced, its former wording kept; nothing else changed.
Updated by the sitting that wrote entry 1585, 2026-12-07: one Added line under the Next line and two dated notes on two Owed items, each keeping the text above it; nothing else changed.
Updated by the sitting that wrote entry 1586, 2026-12-07: one Added line under the Next line and two dated notes on two Owed items, each keeping the text above it; nothing else changed.
Updated by the sitting that wrote entry 1587, 2026-12-07: one Added line under the Next line and two dated notes on two Owed items, each keeping the text above it; nothing else changed.
Updated by the sitting that wrote entry 1588, 2026-12-07: one Added line under the Next line and one dated note on one Owed item, each keeping the text above it; nothing else changed.
Updated by the sitting that wrote entry 1589, 2026-12-08: one Added line under the Next line, keeping the text above it; nothing else changed.
Updated by the sitting that wrote entry 1590, 2026-12-08: one Added line under the Next line, keeping the text above it; nothing else changed.
Updated by the sitting that wrote entry 1591, 2026-12-08: one Added line under the Next line, keeping the text above it; nothing else changed.*
