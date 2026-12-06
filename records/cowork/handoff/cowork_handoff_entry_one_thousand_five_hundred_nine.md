# Cowork handoff entry 1509 — 2026-12-06 — BATCH 25, FIRST PART LANDED (GROUP 4, PART 5, FILES 1 TO 5); STOPPED FOR CAPACITY

**The current entry point.** Entries 1504 to 1508 stand as written; this entry takes over from entry 1508. Entry 1505's
§2 items 1 to 7, entry 1506's §2, entry 1507's §2 and entry 1508's §2 are unchanged and are not repeated here; entry
1508's §3 and §4 are replaced by §3 and §4 below. The rules and the plan in force are in
`records/cowork/handoff/cowork_rules_and_plan_in_force.md`. **[checked]** means read at the object by this sitting;
**[relayed]** means not; **[reading]** means this sitting's inference.

## 1. State

- **Session-start values** [checked by staging, size and modification time]: `STATUS.md` 12,041 / 1795856653795;
  `DECISIONS.md` 120,603 / 1794081137207; `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416. All
  three equal to entry 1508's values, so none was read.
- **Baseline reproduced** [checked]: the landed sorting (`6460a7a5…`) and ledger (`2c6b11ce…`) as entry 1508 left them;
  `gen_research_ledger.py` on a mirror of `C:\s\MS` reproduced `2c6b11ce…`. `part_check.py stage-list` printed 150
  paths (129 cited by new-item rows) in three calls; all were staged.
- **Landed by this sitting, not yet in git**, each with the commit tool and proved by staging back and comparing
  SHA-256 [checked]:
  - **Batch 25, first part** (Codex's files 1 to 5 of "group 4, part 5"): sorting `4d8a51b2…`, ledger `06e482e2…`; no
    new item; `part_check.py run` ended "No STOP." with no STOP on the way; 30 quotation pairs, all found; the five
    files moved to "sorted", every other changed coverage row moved by 4 (494 rows; the shift is the one line the count
    list grew by and the three-line former wording, both above those rows [reading: from the diff of the two
    sortings]); a fresh ledger run on the landed sorting reproduced `06e482e2…`.
  - **The standing file**: one Done line in §6, the Next line replaced with its former wording kept, the provenance
    line; and this entry and its log.
- **The ledger now**: 369 entries; 483 research files sorted, 17 indexed, 73 not yet covered [checked, part_check.py
  section 1].
- **No Claude Code run is in progress.** **The model:** `claude-opus-5-5`. Nothing ran in the device shell.

## 2. What this sitting established

1. **First part of Batch 25** [checked; detail in the sorting's batch, cited by identifier only]. File 2: Codex's T17
   holds, as Batch 22's first part held it for Chen's smoothing study. File 3: Codex's L2-10 holds, ours ruling
   otherwise through `FRAMEWORK.md` §3.3. File 4: Codex's T5 does not hold (a caution about counting two research
   papers as independent, as file 39 of the eighth part was); its contrast of expectancy and discontinuity is N-69's
   subject. File 1: Codex's "none" did not hold; it matches N-69 and adds nothing. File 5: Codex's "none" held.
2. **One gap in our own text, recorded under T17 and not landed as a row** [checked at L2-S3, L2-S34 and L2-S38, and by
   the searches the batch lists; reading]. L2-S38 counts the term tables "from annotated music, once, and frozen", L2-S3
   and T17 forbid excluding any chord or transition, and no statement of ours found says how a pair of chords never
   seen in that music, counted zero, comes to a finite cost. File 2's mechanisms (treatment of unseen events,
   interpolated smoothing) are candidate forms of that step. It is written into the batch's finding 1 so that the
   specification-edit run and measurement design find it through T17. Whether it should be an Owed wording item for
   the specification-edit run is not decided here [reading: it bears on completeness of L2-S38, not on the algorithm's
   shape].
3. **A pointer for the user's open question from entry 1508 §2 item 2** [checked at N-57's row; reading]. N-57's row
   (Batch 18, third part) already records that the paper behind it "conditions on the whole compressed history, ours
   on the adjacent pair", and that "the draft offers the compression, not the order". So the ledger does carry the
   difference in how many chords a progression term reads, inside N-57's reason, though no row is about it. Entry
   1508's search (trigram, n-gram, bigram, chord history, higher-order, second-order) did not reach that wording. This
   does not change entry 1508's conclusion that the point has no row; it is recorded so the user's question is put
   with this row in view.
4. **Errors found, and how each is classified** (standing file §2 item 28 B):
   - **A search summary attributed to the wrong term**: the draft said a search for same piece and adapt found N-59's
     row; the printed hits show same piece found only N-186 and the batch where it is read, and adapt found N-59 among
     others. Caught by my own check before running the tool, and corrected. **Not a tell**: the hits had been printed
     and read; the slip was in summarising which term produced which hit, a wording error caught before landing.
   - **A wrong breakdown of the pointer shift in the draft of this entry**: I first wrote that the shift of 4 was made
     up of the part's own section, the new count line and the former wording; the part sits below the rows whose
     pointers moved, so it cannot be part of the shift. Caught on re-reading this entry before landing, and corrected
     to the breakdown the diff shows (1 + 3). **Not a tell**: the count itself came from the tool, and the correct
     breakdown had been read from the diff; the slip was in writing it down.
   - **No other error found.** Every line number and batch number in the part was printed before it was written
     (entry 1508's practice); no search term was written in quotation marks; every hit of each search was read before
     it was summarised.
5. **Why I stopped** [reading]: no warning sign appeared. I stopped for capacity, which the addendum's item 4 allows.
   The next part (files 6 to 10) is heavier than this one: Codex labels files 6 and 10
   (`ponsford-wiggins-mellish-1999-harmonic-movement.md`, `quinn-white-2017-key-profiles.md`) "offers something not in
   the ledger", and Astra's list names each of them on two lines (searched by name, not read); file 9 is "covered by
   existing entries" (L2-12a), files 7 and 8 "none" [checked at Codex's table, lines 878 to 882]. Their lengths are not
   checked (not staged). With the session's fixed staging cost spent and two possible new items ahead, finishing that
   part and still writing this entry with full checks was doubtful.

## 3. The next step — for the next Cowork sitting

1. **Codex's draft batch "group 4, part 5" from its file 6**
   (`reading_pass/extracts/ponsford-wiggins-mellish-1999-harmonic-movement.md`; Codex's
   `reading_pass/external_drafts/codex_file_batches_and_guard_verdicts_2026_12_03/group_4_summaries.md`, under
   `C:\s\MS\`, its fifth `## Draft batch` section, heading at line 867, file rows 6 to 10 at lines 878 to 882, Codex's
   sections for files 6, 9 and 10 at lines 926, 934 and 938 [checked at the file]), as the sorting's **Batch 25, second
   part and on**, five files a part; then group 4's part 6 (heading at line 1060 [relayed from entry 1508]). Work
   under standing file §2 items 27, 28 and 29, by entry 1506 §3 item 1's steps a to e, unchanged, with the `--heading`
   text of step c changed to the new part's (for example "part 5, second part:"; it must match exactly one heading),
   and with entry 1508 §3 item 1's three practices (print every line number, batch number and count before writing
   it; write no search term in quotation marks; read every hit of a search before summarising it), to which this
   sitting adds: **write each search's hits per term**, not one sentence for several terms (§2 item 4).
   - Files 6 and 10 carry Astra's drafts: read Astra's lines for each at the object (search `distinct_new_items.md` by
     the file name in backticks), and stage any research file a new new-item row would cite (the addendum's item 1).
   - The model batch for the next sitting is Batch 25's first part (the previous part).
2. **Then entry 1448 §3 item 3** (entry 1444 §3 items 3 and 4) [relayed].
3. **The next Claude Code run, whenever it comes,** carries what entry 1506 §3 item 3 names [relayed]. Nothing is given
   to Claude Code now.

**Lessons for the later redesign of this procedure** (the addendum's item 5; no tool is changed for them now):
- **Cost: the fixed per-session staging, again the largest single cost** [reading: not measured in tokens]. The three
  `stage-list` calls each returned every staged path, size and time (about 150 entries), and they came before any part.
  Entry 1507's and 1508's lesson stands: one archive staged in one call, or a staging result that is a count and a hash
  list, would remove most of it.
- **Cost per part, here** [reading: not measured]: moderate. The files are short (7 to 11 lines). Most of the part's
  cost went to the sorting searches (which rows already hold smoothing, phrase boundaries, performance MIDI) and to
  reading the rows found; one search loop with a bad pattern printed error text into the conversation and had to be
  redone with a short script.
- **What a tool could do:** entry 1508's item (c) — a search subcommand that runs a list of terms over the sorting and
  prints, per term, each hit's identifier and batch heading — would have prevented this sitting's one slip (§2 item
  4) and the bad-pattern loop; it is the most useful single addition [reading]. Also, `part_check.py run` could print
  how the pointer shift is made up (which inserted lines lie above the coverage rows), so the shift of 4 here, against
  3 in the eighth part, is explained by the tool rather than by hand.
- **What could be done once:** the same as entry 1508's: the user's ruling on whether a point found in a file and
  absent from Astra's list may be given a number by the sitting; this sitting met one such point (§2 item 2) and
  recorded it under T17 without a row.

**Carried, for the user, not acted on:** as entry 1471; entry 1508 §2 item 2's point from file 37, with §2 item 3 above
beside it; and §2 item 2 above. **Open to the user's correction:** the readings of §2 above and of Batch 25's first
part, and those carried by entries 1441 to 1508.

## 4. Who does what

1. **The user connects `C:\s\MS` and `C:\s\ms-antigravity`** to ONE NEW Cowork session before its first message, and
   pastes this as its first message:

   ```
   Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_five_hundred_nine.md: do the first step of its §3 that is not yet done and continue as it says. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, reading_pass\tools\part_check.py, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.

   Addendum (procedure only; no specification text, no algorithm and no tool is changed by it):
   1. Stage the ledger's sources once in this session, with the paths part_check.py stage-list prints, and reuse them for every part. For each later part, stage only the research files of that part and any research file a new new-item row cites.
   2. Land and prove each part separately: the part written, part_check.py run ending in "No STOP.", the part and the ledger landed with the commit tool and proved by staging back and comparing SHA-256. Only then start the next part.
   3. After each part is landed and proved, judge out loud whether another part fits. Name the size of the next part (number of files, their lengths, how many carry new items or merged drafts) and the context already spent.
   4. Stop at the first warning sign or when capacity is doubtful. A warning sign is any degradation tell of standing file §2 item 28 B, or any STOP or check that fails and is not explained. Then write the handoff entry at the last landed part.
   5. In the handoff entry, record any lesson for the later redesign of this procedure: what it cost, where time or context went, and what could be done by a tool or done once instead of per part. Do not change any tool for it now.
   ```

2. **Whenever convenient, and not needed for the step above:** as entry 1444 §4 item 2 [relayed].
3. **Nothing is given to Claude Code now.**

The log beside this entry is `cowork_handoff_entry_one_thousand_five_hundred_nine_log.md`, in the same folder.

**This session is read only** once this entry is landed.

**If the user overrules any of this or changes the order, the session follows him.**
