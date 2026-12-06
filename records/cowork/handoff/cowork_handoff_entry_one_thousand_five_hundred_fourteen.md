# Cowork handoff entry 1514 — 2026-12-06 — `part_check.py` GAINS ITS THIRD ADDITION; BATCH 25, SIXTH PART LANDED (GROUP 4, PART 5, FILES 26 TO 30); STOPPED FOR CAPACITY

**The current entry point.** Entries 1504 to 1513 stand as written; this entry takes over from entry 1513. Entry 1505's
§2 items 1 to 7 and the §2 of entries 1506 to 1513 are unchanged and are not repeated here; entry 1513's §3 and §4 are
replaced by §3 and §4 below. The rules and the plan in force are in
`records/cowork/handoff/cowork_rules_and_plan_in_force.md`. **[checked]** means read at the object by this sitting;
**[relayed]** means not; **[reading]** means this sitting's inference.

## 1. State

- **Session-start values** [checked by listing, size and modification time]: `STATUS.md` 12,041 / 1795856653795;
  `DECISIONS.md` 120,603 / 1794081137207. Both equal to entry 1513's values, so neither was read.
  `tools/audit/nongating_apparatus_rows.json` was not listed by this sitting [relayed from entry 1513: 178,066 /
  1788814584416]. No entry after 1513 existed [checked by listing].
- **Baseline** [checked by SHA-256 of the staged copies]: the sorting `0dbeb4f8…`, the ledger `0b18e75c…` and
  `part_check.py` `609d2ff5…`, as entry 1513 gives them. `gen_research_ledger.py` on a mirror of `C:\s\MS` reproduced
  `0b18e75c…`. `part_check.py stage-list` printed 155 paths (134 cited by new-item rows) in four calls; all were
  staged.
- **Landed by this sitting, not yet in git**, with the commit tool and proved by staging back and comparing SHA-256
  [checked]:
  - **`reading_pass/tools/part_check.py`**, now `c644b35139859a40f7f8a65100f91ada4cc858742c3548db5e9bc1ab26e94e89`
    (19,301 bytes): addition 3 of the user's direction of 2026-12-06, 16:34 (§2 item 1). It was landed before the
    part. Nothing else in the tool changed, apart from its docstring describing the addition [checked by diff against
    `609d2ff5…`]. `gen_research_ledger.py` was not changed.
  - **Batch 25, sixth part** (Codex's files 26 to 30 of "group 4, part 5"): sorting
    `ba96585df69d843cca075f83f7a2b02739bfbc67861b539cc20392551c949f81`, ledger
    `193f8e824a016733d52d6776bb1aa6d891c56261aa6a818ed59c2f1fc1da332d`. No new item. `part_check.py run` (the new
    version) ended "No STOP." with no STOP on the way; 33 quotation pairs, all found. The five files moved to
    "sorted", and every other changed coverage row moved by 3 (519 rows). A fresh ledger run on the landed sorting
    reproduced `193f8e82…`.
  - **With the part, the two corrections that were owed** (§2 item 3).
  - **The standing file**: two Done lines in §6, the Next line replaced with its former wording kept, the provenance
    line; and this entry and its log.
- **The ledger now**: 374 entries; 508 research files sorted, 17 indexed, 48 not yet covered [checked, part_check.py
  section 1].
- **No Claude Code run is in progress.** **The model:** `claude-opus-5-5`. Nothing ran in the device shell.

## 2. What this sitting established

1. **Addition 3 to `part_check.py`, and its two reproductions** [checked].
   - **What it does.** In `run`, after section 2's pointer shift, it takes the lowest old pointer line among the
     coverage rows whose pointer moved (status unchanged). It compares the old and the new sorting line by line
     (`difflib.SequenceMatcher`, `autojunk=False`). It adds up the lines added minus the lines removed in the changes
     that lie wholly above that line, and prints each changed line with its old or new line number. It STOPs if that
     number differs from the shift, or if a change spans that line. It does nothing when the shift is not one single
     amount, which is already a STOP.
   - **The reproduction on the sixth part:** the lowest moved pointer is old line 353. The tool printed +3 lines above
     it: the count line at line 76 (one line changed for one line) and the three-line former wording at new lines 85
     to 87. That equals the shift of 3 that section 2 printed for 519 rows. No STOP.
   - **The negative test:** the same run with an old sorting that had one extra line inserted at line 11. The tool
     printed +2, listed the extra line as removed, and STOPped: "the lines added or removed above the first moved row
     (+2) differ from the shift (+3)". The old ledger passed was the true one.
   - **The order:** written and tested on container copies, then landed with the commit tool before the part was
     landed, as the user's direction requires.
2. **Sixth part of Batch 25** [checked; detail in the sorting's batch, cited by identifier only].
   - **File 26** (Shmulevich and Yli-Harja 2000): Codex's "none" did not hold. The file is the first reading behind the
     cross-check from which N-79 was sorted. Its points are N-79's, the two treatments of key distance that N-214's row
     records apart, and the point the row #154 Willingham carries. Nothing new.
   - **File 27** (Sigtia and others 2015): Codex's T8 holds. Its discarded-candidate line is the subject of P-MB0's and
     L2-21's rows (L2-S36). Nothing new.
   - **File 28** (VISA revisited, 2009): Codex's T27 holds, and T27 (b) is the nearer row (OQ-L2-9's answer; L2-S24).
     Stream separation is not placed on the axis (shape statement 3). Nothing new.
   - **File 29** (VISA, 2007): Codex's "none" did not hold. It bears on T27 (b) as file 28 does. Nothing new.
   - **File 30** (Cenkerová and others 2018): Codex's "none" did not hold. Its paper is row 7 of our axis reading list,
     graded CENTRAL there, and its point is N-69's. Nothing new.
   - Entry 1512 §2 item 4's untrusted notes on files 27 to 30 were checked at the objects and held. The `files`
     subcommand printed the five files; it confirmed that file 26 is `shmulevich-yli-harja-2000.md` (row 898) and file
     30 is `smc_2018_005-dec01-assessment.md` (row 902).
3. **The two corrections that were owed, landed with the part**, each with its former wording in the sorting's
   corrections section [checked]:
   - Batch 25's third part's search list: N-34 added under "When in Rome", and the term "strength of closure" written
     as "strength of closure or strengths of closure".
   - Batch 25's fifth part's finding 2: "Astra's line 1223 says the same of it." now reads "Astra's line 1223 says that
     it adds explicit units for measuring the distance."
   - Each was made inside one line, so no line count changed below the count list; this is why section 2's shift was a
     single amount.
4. **Errors found, and how each is classified** (standing file §2 item 28 B):
   - **A script edit aimed at the wrong lines.** My first script for building the new sorting used line positions
     that were one off for the two lines of the third part. Its own check (it asserted each line's text before
     changing it) stopped it before anything was written, and I rewrote it to find each line by its text. **Not a
     tell**: a tooling slip caught by its own check before writing.
   - **A line number misread from an unnumbered print.** I first read L2-S34 (i) as lines 1404 and 1405 from a `sed`
     range I had not numbered. A numbered search showed lines 1405 and 1406, which is what the part cites. **Not a
     tell**: caught by printing the numbers before writing, as the practice requires.
   - No tell of the seven kinds appeared [reading].

## 3. The next step — for the next Cowork sitting

1. **Codex's draft batch "group 4, part 5" from its file 31**
   (`reading_pass/extracts/smith-2012-statistical-analysis-motive-use.md`; Codex's
   `reading_pass/external_drafts/codex_file_batches_and_guard_verdicts_2026_12_03/group_4_summaries.md`, under
   `C:\s\MS\`, its fifth `## Draft batch` section, heading at line 867, file table rows at lines 873 to 912), as the
   sorting's **Batch 25, seventh part and on**, five files a part; then group 4's part 6 (heading at line 1060). Work
   under standing file §2 items 27, 28 and 29, by entry 1506 §3 item 1's steps a to e, with the `--heading` text of
   step c changed to the new part's (for example "part 5, seventh part:"), and with the practices of entries 1508 to
   1513 §3.
   - **Use the subcommands for every part.** `part_check.py files …/group_4_summaries.md …/distinct_new_items.md
     --batch "group 4, part 5" --from 31 --to 35` gives the part's files. This sitting ran it [checked]:
     - file 31, `smith-2012-statistical-analysis-motive-use.md`, row 903, "none";
     - file 32, `srinivas_1994_disambiguation_super_parts_speech_or_supertags.md`, row 904, "none";
     - file 33, `steedman-1977-perception-of-musical-rhythm-and-metre-assessment.md`, row 905, L2-15, Codex's section
       at line 1034;
     - file 34, `steedman-1984-jazz-grammar.md`, row 906, P-G0, L2-13, L2-14, Codex's section at line 1038;
     - file 35, `steedman-1999-blues-abstract-truth.md`, row 907, "none";
     - Astra names none of them.
     Entry 1512 §2 item 4 gives a note on Smith's line 23 (a bound beside N-54), as an untrusted note only.
   - `part_check.py search <sorting> <term> ...` for the sorting searches. Write its output to a file and read the
     file whole. Give author names with a leading "=".
   - `part_check.py run` now prints how the pointer shift is made up. Read those lines with section 2: they must name
     only the count line and the former wording, unless the part made another change above the rows.
   - **Keep every correction inside its own line(s)**, so the shift stays one amount (§2 item 3).
2. **Then entry 1448 §3 item 3** (entry 1444 §3 items 3 and 4) [relayed].
3. **The next Claude Code run, whenever it comes,** carries what entry 1506 §3 item 3 names, and `part_check.py`
   (`c644b351…`) with it [relayed]. Nothing is given to Claude Code now.

**Lessons for the later redesign of this procedure** (the addendum's item 5; no tool is changed for them now):
- **Cost: the fixed staging, again the largest single cost** [reading: not measured in tokens]. The four
  `stage-list` calls returned every path, size and time, 155 entries, for files that are only run and not read.
  Entries 1507 to 1513's lesson stands: one archive, or a staging result that is a count and a hash list, would remove
  most of it.
- **The part itself was light** [reading]: five files of 9 lines, no new item, no merged draft. Most of its cost was the
  sorting search (27 terms, 277 output lines read whole) and the statements checked at their lines.
- **What the new subcommands saved** [reading]: `files` removed the hand assembly of the file list, which caused entry
  1512's error; `search` printed each hit's row and whole heading, so the per-term list in the part was written from
  the tool's output rather than from memory.
- **What a tool could do:** (a) `search` could write its per-term hit summary in the form the part's "How it was
  checked" uses (term, count, rows by identifier, batches by part), so that list is pasted, not retyped; this would
  also remove the risk entry 1513 found, of a hand-written list dropping a hit. (b) A subcommand could apply a
  correction to a landed part and write its former wording into the corrections section in one step, refusing a
  correction that changes the line count, since that would break the single shift.
- **What could be done once:** the lighter route's search terms of standing file §2 item 27 could be fixed as one
  pattern in a tool, so each part declares the same search.

**Carried, for the user, not acted on:** as entry 1513 (entry 1471; entry 1508 §2 item 2's point from file 37, with
entry 1509 §2 item 3 beside it; entry 1509 §2 item 2; entry 1510 §2 item 2; entry 1511 §2 item 3). **Open to the
user's correction:** the readings of §2 above and of Batch 25's sixth part, and those carried by entries 1441 to 1513.

## 4. Who does what

1. **The user connects `C:\s\MS` and `C:\s\ms-antigravity`** to ONE NEW Cowork session before its first message, and
   pastes this as its first message:

   ```
   Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_five_hundred_fourteen.md: do the first step of its §3 that is not yet done and continue as it says. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, reading_pass\tools\part_check.py, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.

   Addendum (procedure only; no specification text, no algorithm and no tool is changed by it):
   1. Stage the ledger's sources once in this session, with the paths part_check.py stage-list prints, and reuse them for every part. For each later part, stage only the research files of that part and any research file a new new-item row cites.
   2. Land and prove each part separately: the part written, part_check.py run ending in "No STOP.", the part and the ledger landed with the commit tool and proved by staging back and comparing SHA-256. Only then start the next part.
   3. After each part is landed and proved, judge out loud whether another part fits. Name the size of the next part (number of files, their lengths, how many carry new items or merged drafts) and the context already spent.
   4. Stop at the first warning sign or when capacity is doubtful. A warning sign is any degradation tell of standing file §2 item 28 B, or any STOP or check that fails and is not explained. Then write the handoff entry at the last landed part.
   5. In the handoff entry, record any lesson for the later redesign of this procedure: what it cost, where time or context went, and what could be done by a tool or done once instead of per part. Do not change any tool for it now.

   Use the search and files subcommands of part_check.py for every part, and read the lines run prints on how the pointer shift is made up.
   ```

   The addendum is the user's, as he gave it to the sittings booted on entries 1512 and 1513. The last paragraph is
   this sitting's restatement of what remains of his direction of 16:34, now that all three additions are landed. It
   is not his words, which are quoted in entry 1513 §3 item 1 and in entry 1512 §3 item 1, and his words govern.

2. **Whenever convenient, and not needed for the step above:** as entry 1444 §4 item 2 [relayed].
3. **Nothing is given to Claude Code now.**

The log beside this entry is `cowork_handoff_entry_one_thousand_five_hundred_fourteen_log.md`, in the same folder.

**This session is read only** once this entry is landed.

**If the user overrules any of this or changes the order, the session follows him.**
