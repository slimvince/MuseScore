# Cowork handoff entry 1520 — 2026-12-06 — BATCH 26, THIRD PART LANDED (GROUP 4, PART 6, FILES 11 TO 15; NO NEW ITEM; FILE 13'S DRAFT IS N-81); TWO OVERSTATEMENTS IN IT OWED; STOPPED FOR CAPACITY

**The current entry point.** Entries 1504 to 1519 stand as written; this entry takes over from entry 1519. Entry 1505's
§2 items 1 to 7 and the §2 of entries 1506 to 1519 are unchanged and are not repeated here; entry 1519's §3 and §4 are
replaced by §3 and §4 below. The rules and the plan in force are in
`records/cowork/handoff/cowork_rules_and_plan_in_force.md`. **[checked]** means read at the object by this sitting;
**[relayed]** means not; **[reading]** means this sitting's inference.

## 1. State

- **Session-start values** [checked by listing, size and modification time]: `STATUS.md` 12,041 / 1795856653795;
  `DECISIONS.md` 120,603 / 1794081137207. Both equal to entry 1519's values, so neither was read.
  `tools/audit/nongating_apparatus_rows.json` was not listed by this sitting [relayed from entry 1519: 178,066 /
  1788814584416]. No entry after 1519 existed [checked by listing].
- **Baseline** [checked by SHA-256 of the staged copies]: the sorting `6cc2a665…`, the ledger `40387151…` and
  `part_check.py` `c644b351…`, as entry 1519 gives them. `gen_research_ledger.py` (through `part_check.py`'s own
  ledger routine) on the staged copies reproduced `40387151…`. `part_check.py stage-list` printed 156 paths (135 cited
  by new-item rows) in four calls; all were staged.
- **Landed by this sitting, not yet in git**, with the commit tool and proved by staging back and comparing SHA-256
  [checked]:
  - **Batch 26, third part** (Codex's files 11 to 15 of "group 4, part 6"): sorting
    `e472b96ba4b81296fe1c3ab9723222967f6215dada967ad79abfff3bc7346dcb`, ledger
    `1e65c19120e742d8f4f99508a633a6c85ed0e8b482a1dceae9f52bd6fa9a1dd3`. No new item. `part_check.py run` ended
    "No STOP." with no STOP on the way; 42 quotation pairs, all found. The five files moved to "sorted"; every other
    changed coverage row moved by 3 (544 rows). How the shift is made up, as `run` printed it: the lowest moved pointer
    is old line 370, and the 3 lines are the three-line former wording at new lines 87 to 89; the count line it also
    lists (line 78) was changed inside its own line. A fresh ledger run on the landed sorting reproduced `1e65c191…`.
  - **The standing file**: one Done line in §6, the Next line replaced with its former wording kept, the provenance
    line; and this entry and its log.
- **The ledger now**: 375 entries; 533 research files sorted, 17 indexed, 23 not yet covered [checked, `run` section 1].
- **No Claude Code run is in progress.** **The model:** `claude-opus-5-5`. Nothing ran in the device shell.

## 2. What this sitting established

1. **Batch 26's third part** [checked; detail in the sorting's batch, cited by identifier only]:
   - file 13 (White 2015, corpus-sensitive tonal analysis): its draft is N-81, and the file adds nothing to N-81's row,
     which already holds the narrower condition the file names (a seventh, bass or voice leading that might tell the
     readings apart); Codex's PM-04 (the same paper's printed Mozart example) and L2-13 hold. The research's corpus
     register names the paper's author as Quinn, file 13 as White; nothing rests on it [reading];
   - file 11 (White 2013, alphabet reduction): Codex's L2-08 holds; its point is also N-81's;
   - file 12 (White 2014, changing styles): Codex's L2-10 holds and its T20 does not (T20 is fitted against hand-set
     weights, as Batch 23's third part found for two other files); its point is N-148's, whose row already quotes White
     2014; that the repertoire a weight was fitted on is kept with the fit record (L2-S38's Falsifier) and not printed
     beside each reading is recorded as a detail of N-148 and L2-10 [reading, open to the user's correction];
   - file 14 (White 2018, feedback and feedforward key models): Codex's L2-01 holds; reciprocal chord and key inference
     is met in ours by L2-S1 and L2-S20;
   - file 15 (White and Quinn 2018, chord context and harmonic function): Codex's L2-12a holds, as for Quinn and White's
     2013 abstract in Batch 25's second part.
2. **Errors found, and how each is classified** (standing file §2 item 28 B):
   - **Two overstatements in the landed part, found by this sitting's own sweep for absolute words after landing.**
     (a) Finding 1 says "(a) ours reduces nothing". N-81's row and Batch 19's sixth part's finding 1 say only that the
     five specification files name no reduction of chords before a tonality is decided; other reductions exist (SP-2's
     reduction of each outer line to structural tones, C-12's top line). (b) Finding 3 says "the file does not speak of
     how weights are set"; file 12 does mention a numerical weight ("The example supplies no numerical weight for an
     end-user style preference.", line 5), only not whether weights are fitted or set by hand. **Classified as not a
     tell** [reading]: an overstatement is not one of the seven kinds; but each was caught after landing, not before, so
     each is owed as a correction (§3 item 1). Both weighed in the decision to stop (item 3).
   - **A tooling slip:** my first printout of section starts matched some batch headings by too loose a pattern
     (for example "part 2, first part" matched Batch 14). I reprinted each by the line of the hit before writing any
     placement. **Not a tell**: caught before writing.
   - No other error was found [reading].
3. **Why the sitting stopped** [reading]: after landing, I judged the next part out loud. It is files 16 to 20
   (`part_check.py files` printed: file 16 `reading_pass/extracts/willingham-2013.md`, row 1081, covered, "#154
   Willingham" and L2-11, Codex's section at line 1179; file 17 `reading_pass/extracts/wingfield-2008-beyond-norms-and-deformations.md`,
   row 1082, "offers something not in the ledger", P-J0 and L2-10, line 1185, Astra's line 1955 under "## Drafts
   retained separately by ledger identifier or reason"; file 18 `reading_pass/extracts/yli-harja-shmulevich-lemstrom-1999.md`,
   row 1083, covered, L2-03 and T5, line 1197; file 19 `reading_pass/extracts/yoshioka-et-al-2004-concurrent-chord-transcription.md`,
   row 1084, "none: a source about a paper", no section, no Astra line; file 20
   `reading_pass/extracts/zaratiana_2023_filtered_semi_markov_crf.md`, row 1085, covered, L2-04a and L2-04b, line
   1203). No new item, one retained draft, one lighter-route file. The context already spent was very large, mostly on
   assembling the procedure from ten entries, the fixed staging, the model batch and one search output; with the two
   post-landing errors of item 2, capacity was doubtful, so the addendum's item 4 applies.

## 3. The next step — for the next Cowork sitting

1. **Codex's draft batch "group 4, part 6" from its file 16**, as the sorting's **Batch 26, fourth part and on**, five
   files a part; by entry 1514 §3 item 1's procedure, unchanged, with the added rules of entries 1515 to 1519 §3 item 1,
   and with the `--heading` text of step c changed to the new part's, for example "part 6, fourth part:".
   - The five files, as `part_check.py files … --from 16 --to 20` printed them for this sitting, are in §2 item 3
     [checked].
   - File 17's draft is one Astra keeps apart (line 1955): read that line whole and P-J0's row. File 19 takes the
     lighter route of standing file §2 item 27. For file 18's T5, read the seed file's row (line 74) first, since Batch
     23's third part found T5 not to hold for two other files.
   - **With the fourth part's landing, correct Batch 26's third part's two overstatements in place**, each inside its
     own line, the former wording kept in the sorting's corrections section, under the user's rule of 2026-09-22 that
     apparent errors are fixed without asking (§2 item 2):
     - the line reading "N-81's row places the item in two parts: (a) ours reduces nothing, reading every chord with
       its full quality and": "(a) ours reduces nothing" becomes "(a) ours makes no reduction of chords before a
       tonality is decided";
     - the line reading "the file does not speak of how weights are set, so T20 does not hold. N-148's row already
       carries this paper's point,": "how weights are set" becomes "whether weights are fitted or set by hand".
     Since both are changed inside their own lines, `run`'s shift stays one amount; read its listing of the changed
     lines to confirm.
   - **Added here:** after writing a part and before `run`, sweep it for absolute words (nothing, none, never, every,
     all, only, no) and check each against the object that established it (the user's rule of 2026-09-12). This
     sitting did that sweep only after landing.
2. **Then entry 1448 §3 item 3** (entry 1444 §3 items 3 and 4) [relayed].
3. **The next Claude Code run, whenever it comes,** carries what entry 1506 §3 item 3 names, and `part_check.py`
   (`c644b351…`) with it [relayed]. Nothing is given to Claude Code now.

**Lessons for the later redesign of this procedure** (the addendum's item 5; no tool is changed for them now):
- **Cost: the fixed staging, again the largest single cost** [reading: not measured in tokens]. The four `stage-list`
  arrays, 156 paths, were printed into context and passed back to the staging tool, whose replies list every path,
  size and time again. Entries 1507 to 1519's lesson stands: one archive, or a staging call that takes the tool's
  output file and returns a count and a hash list, would remove most of it.
- **Boot reading** [reading]: the procedure had to be assembled from entries 1519, 1514 (whole), 1515 to 1518, 1512,
  1513, 1506 and 1448 at their §3, and standing file §2 items 27 to 29 and §6's Next line: ten entries for one
  procedure. One procedure text kept current in the standing file would replace them; every sitting since entry 1515
  has recorded this.
- **Search output** [checked]: one run, 13 terms, 99 output lines after a short container script cut each batch heading
  to its short name; the counts were checked to add up to the tool's 42. Where a hit sits inside its batch still had to
  be printed by a second script for each batch; `search` could print the batch's short name and the section of the batch
  each hit sits in, which entries 1518 and 1519 also asked for. With it, the sharpened rule of entry 1519 would cost
  nothing.
- **Full rows**: `rows` cuts each row short, so every row the findings name had to be printed again by a text search.
  A `--full` option would remove that step.
- **Absolute words**: a check in `run` that lists the part's absolute words (nothing, none, never, every, all, only)
  with their lines would put the sweep of the user's rule of 2026-09-12 before landing, where it belongs (§2 item 2).
- **What could be done once:** the lighter route's search (standing file §2 item 27) remains a hand-written command;
  this part needed none, but the next does (file 19).

**Carried, for the user, not acted on:** as entry 1514. **Open to the user's correction:** the readings of §2 above,
including the classifications of item 2, file 12's detail recorded under N-148 and L2-10, and the research register's
naming of file 13's author; and those carried by entries 1441 to 1519.

## 4. Who does what

1. **The user connects `C:\s\MS` and `C:\s\ms-antigravity`** to ONE NEW Cowork session before its first message, and
   pastes this as its first message:

   ```
   Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_five_hundred_twenty.md: do the first step of its §3 that is not yet done and continue as it says. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, reading_pass\tools\part_check.py, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.

   Addendum (procedure only; no specification text, no algorithm and no tool is changed by it):
   1. Stage the ledger's sources once in this session, with the paths part_check.py stage-list prints, and reuse them for every part. For each later part, stage only the research files of that part and any research file a new new-item row cites.
   2. Land and prove each part separately: the part written, part_check.py run ending in "No STOP.", the part and the ledger landed with the commit tool and proved by staging back and comparing SHA-256. Only then start the next part.
   3. After each part is landed and proved, judge out loud whether another part fits. Name the size of the next part (number of files, their lengths, how many carry new items or merged drafts) and the context already spent.
   4. Stop at the first warning sign or when capacity is doubtful. A warning sign is any degradation tell of standing file §2 item 28 B, or any STOP or check that fails and is not explained. Then write the handoff entry at the last landed part.
   5. In the handoff entry, record any lesson for the later redesign of this procedure: what it cost, where time or context went, and what could be done by a tool or done once instead of per part. Do not change any tool for it now.

   Use the search and files subcommands of part_check.py for every part, and read the lines run prints on how the pointer shift is made up.
   ```

   The addendum is the user's, as he gave it to the sittings booted on entries 1512 to 1519. The last paragraph is
   entry 1514's restatement of what remains of his direction of 16:34; it is not his words, which are quoted in entry
   1513 §3 item 1 and in entry 1512 §3 item 1, and his words govern.

2. **Whenever convenient, and not needed for the step above:** as entry 1444 §4 item 2 [relayed].
3. **Nothing is given to Claude Code now.**

The log beside this entry is `cowork_handoff_entry_one_thousand_five_hundred_twenty_log.md`, in the same folder.

**This session is read only** once this entry is landed.

**If the user overrules any of this or changes the order, the session follows him.**
