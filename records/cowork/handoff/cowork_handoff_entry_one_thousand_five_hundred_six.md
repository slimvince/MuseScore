# Cowork handoff entry 1506 — 2026-12-06 — THE PART CHECK TOOL: ENTRY 1505's LESSONS MADE INTO ONE SCRIPT, AND THE PROCEDURE THAT USES IT

**The current entry point.** Entries 1504 and 1505 stand as written; this entry takes over from entry 1505. Its §2
items 1 to 7 are unchanged and are not repeated here; its §3 and §4 are replaced by §3 and §4 below. The rules and the
plan in force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. **[checked]** means read at the
object by this sitting; **[relayed]** means not; **[reading]** means this sitting's inference.

## 1. State

- **What happened:** after entry 1505 was landed, the user wrote (12:49): "Do the improvements to our procedure that
  you suggested. Give me full instruction for next cowork." That overrules entry 1505's closing line that the session
  is read only, and the addendum's item 5 ("Do not change any tool for it now"), for this one act [reading].
- **Written by this sitting since entry 1505, not yet in git**, each landed with the commit tool and proved by staging
  back and comparing SHA-256 [checked]: the new file `reading_pass/tools/part_check.py` (`499f1906…`); the standing
  file (the Next line in §6, its former wording kept; the provenance line); this entry and its log.
- **Unchanged** [checked by size and modification time before this act]: `reading_pass/research_sorting.md`
  (`adbfb606…`) and `reading_pass/research_ledger.md` (`7294fb50…`), as entry 1505 left them;
  `reading_pass/tools/gen_research_ledger.py` and `gen_spec_index.py` are not changed.
- **No Claude Code run is in progress.** **The model:** `claude-opus-5-5`. Nothing ran in the device shell.

## 2. What this sitting established

1. **The tool, `reading_pass/tools/part_check.py`** [checked]. It decides nothing and changes no file outside its
   `--out`; it runs `gen_research_ledger.py` (the copy beside it), compares, searches and prints, and ends with "No
   STOP." or with each STOP and exit code 1. Three subcommands, documented at the head of the file:
   - **`stage-list <landed ledger> <sorting>`** prints the Windows paths to stage once per session for the ledger, as
     JSON arrays of at most 50, ready to paste into the staging tool: the sources the landed ledger's header lists, the
     reconciliation file, the research repository's `.git/index` and `.git/HEAD`, and every research file a new-item
     row cites. On the landed files: 147 paths, 126 of them cited by new-item rows, in three calls.
   - **`run <research root> <ms root> <new sorting> <old sorting> <old ledger> --heading <text> --out <new ledger>`**
     does, for one part: (1) builds its own mirror of `C:\s\MS` with the new sorting and the seed file, runs the
     ledger twice, STOPs unless the two are byte-identical, prints the SHA-256; (2) compares old and new ledgers over the
     coverage rows and STOPs unless the only status changes are the part's own research files moving to "sorted", every
     extension is unchanged and every other pointer moves by one and the same amount; it prints the other changed
     lines; (3) runs the quotation check over the part's section of the new sorting (from its `## ` heading to the
     next), STOPping if the old sorting already holds that heading, if the quote marks are odd in number, or if any
     quoted string is not found; (4) counts the lines of the part's research files; (5) prints the batch heading of
     every row the part names.
   - **`rows <sorting> <identifier> …`** prints, for each identifier, the batch heading its row sits under and the
     row's start.
2. **The tool is established by reproduction, not assumed (#19)** [checked]:
   - on Batch 24's fourth part (new sorting = the sorting before the fifth part, old = before the fourth, old ledger =
     `6a7541e6…`): ledger `26b5f5d2…`, the five files of the part moving to "sorted", every other changed coverage row
     moved by 4 (469 rows), N-98 and N-210 the only new entries, 59 quotation pairs all found, line counts 9, 9, 9, 17,
     19 — each equal to what entry 1505 recorded from the manual checks;
   - on the fifth part: ledger `7294fb50…`, 474 rows moved by 4, 49 pairs all found, line counts 11, 19, 7, 9, 9 —
     equal to entry 1505;
   - **negative tests:** the old sorting passed as the new (STOP: the old sorting already holds the part's heading);
     one word changed inside a quotation and the wrong old ledger passed (STOP on that quotation, and STOP on each of
     the five files of the other part moving to "sorted"); a heading text matching seven parts (STOP: not exactly one).
   - **Found while establishing it:** the first version did not count Astra's list among the sources, because the part
     names it by its bare file name, and it reported one quotation of the fifth part as not found ("This distinguishes
     the origin of each reference"); the string is in Astra's list (found once), so the landed part was right and the
     tool was short. The tool now takes every staged `.md` file under `reading_pass/external_drafts` as a source. A
     second fix: identifiers inside our statement names (the "S4" of "L2-S4") are no longer taken for the protocol's
     rows.
3. **What the tool does not do** [reading]: it does not read a research file for its content, judge a file's route,
   check a claim about our specifications, or decide whether a line number is right; those stay with the sitting. Its
   quotation check takes the old sorting as one source, so a quotation that only an earlier row of the sorting
   carries is found there and not at the research file; when that matters, print the line at the research file. It
   cannot shorten the staging tool's own results, which remain the largest single cost (entry 1505 §2 item 8); one
   archive staged in one call would need the device shell, which the opening message bars.

## 3. The next step — for the next Cowork sitting

1. **Codex's draft batch "group 4, part 4" from its file 26**
   (`reading_pass/extracts/noden-skinner-1984-tonal-ambiguity.md`; Codex's
   `reading_pass/external_drafts/codex_file_batches_and_guard_verdicts_2026_12_03/group_4_summaries.md`, under
   `C:\s\MS\`, its fourth `## Draft batch` section, heading at line 664, file table rows at lines 670 to 709, file 26 at
   line 695; Codex's per-file sections for files 26 and 30 at lines 811 and 825 [checked]) as the sorting's **Batch 24,
   sixth part and on**, then group 4's parts 5 and 6 (headings at lines 867 and 1060 [relayed from entry 1502 §3]),
   **under standing file §2 items 27, 28 and 29**: read as item 28 A lists, count tells as item 28 B says, cite the
   sorting's rows by identifier only, by the procedure entry 1448 §3 item 1 gives, with these steps:
   - **a. Once per session.** Stage `C:\s\MS\reading_pass\research_ledger.md`, `research_sorting.md`, the three tools
     in `C:\s\MS\reading_pass\tools\` (`gen_research_ledger.py`, `gen_spec_index.py`, `part_check.py`), Codex's
     `group_4_summaries.md` and Astra's
     `C:\s\MS\reading_pass\external_drafts\codex_review_new_items_and_paper_passages_2026_12_04\distinct_new_items.md`,
     `FRAMEWORK.md` and the four derived specifications. Copy the tools into one container folder. Run
     `python3 -I <tools>/part_check.py stage-list <staged ledger> <staged sorting>` and stage the paths it prints, in
     the calls it prints. Keep a copy of the staged sorting and ledger as "old"; reproduce the baseline ledger
     (`7294fb50…`) with `gen_research_ledger.py` on a mirror of `C:\s\MS` holding the sorting and the seed file (the
     `run` subcommand repeats this for each part).
   - **b. For each part (five files, as before).** Stage the part's research files. Search Astra's list by each
     file's name; read Codex's section for each file at the file. Read the files (whole if Codex labels them other than
     "none"; the lighter route of §2 item 27 if "none"). Check each claim about our specifications at its statement
     (`gen_spec_index.py`), printing lines numbered before writing a number. Use `part_check.py rows <sorting> <ids>`
     for where each row the findings name sits. Write the part in a container file, insert it into a copy of the
     sorting before `## Corrections of 2026-12-05`, and bring the count lines up to date with their former wording
     kept, as Batch 24's fifth part did.
   - **c. Check.** Run `python3 -I <tools>/part_check.py run <research root> <ms root> <new sorting> <old sorting>
     <old ledger> --heading "part 4, sixth part:" --out <new ledger>` (the heading text must match exactly one heading;
     the research root is the staged `C:\s\ms-antigravity`, the ms root the staged `C:\s\MS`). It must end with "No
     STOP."; any STOP not explained is a warning sign (the addendum's item 4). Read its section 2 lines and section 5
     headings against what the part says.
   - **d. Land and prove.** Commit the new sorting and the new ledger with the commit tool, with `expectedMtimeMs`
     from the last staging; stage both back and compare SHA-256; run the ledger once more on the landed sorting. The
     new sorting and ledger become "old" for the next part.
   - **e. Judge capacity out loud** after each part (the next part's files, their lengths, how many carry new items
     or merged drafts, the context spent), and stop at the first warning sign.
2. **Then entry 1448 §3 item 3** (entry 1444 §3 items 3 and 4) [relayed].
3. **The next Claude Code run, whenever it comes,** carries what entry 1458 §3 item 3 names, and `part_check.py`
   joins the files that run commits; nothing is given to Claude Code now. The specification-edit run that §2 item 24
   gathers carries the Owed wording items of entries 1471, 1472 and 1473, and N-220's proposed open question with the
   other New question rows, N-113's among them [relayed from entry 1505 §3 item 3].

**Carried, for the user, not acted on:** as entry 1471. **Open to the user's correction:** the readings of entry 1505
§2 and of this entry's §2 item 3, and those carried by entries 1441 to 1505.

## 4. Who does what

1. **The user connects `C:\s\MS` and `C:\s\ms-antigravity`** to ONE NEW Cowork session before its first message, and
   pastes this as its first message (the allowed list now names `part_check.py`):

   ```
   Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_five_hundred_six.md: do the first step of its §3 that is not yet done and continue as it says. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, reading_pass\tools\part_check.py, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.

   Addendum (procedure only; no specification text, no algorithm and no tool is changed by it):
   1. Stage the ledger's sources once in this session, with the paths part_check.py stage-list prints, and reuse them for every part. For each later part, stage only the research files of that part and any research file a new new-item row cites.
   2. Land and prove each part separately: the part written, part_check.py run ending in "No STOP.", the part and the ledger landed with the commit tool and proved by staging back and comparing SHA-256. Only then start the next part.
   3. After each part is landed and proved, judge out loud whether another part fits. Name the size of the next part (number of files, their lengths, how many carry new items or merged drafts) and the context already spent.
   4. Stop at the first warning sign or when capacity is doubtful. A warning sign is any degradation tell of standing file §2 item 28 B, or any STOP or check that fails and is not explained. Then write the handoff entry at the last landed part.
   5. In the handoff entry, record any lesson for the later redesign of this procedure: what it cost, where time or context went, and what could be done by a tool or done once instead of per part. Do not change any tool for it now.
   ```

2. **Whenever convenient, and not needed for the step above:** as entry 1444 §4 item 2 [relayed].
3. **Nothing is given to Claude Code now.**

**This session is read only** once this entry is landed.

**If the user overrules any of this or changes the order, the session follows him.**
