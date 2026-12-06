# Cowork handoff entry 1515 — 2026-12-06 — BATCH 25, SEVENTH PART WRITTEN BUT NOT LANDED; STOPPED AT THE FIRST DEGRADATION TELL

**The current entry point.** Entries 1504 to 1514 stand as written; this entry takes over from entry 1514. Entry 1505's
§2 items 1 to 7 and the §2 of entries 1506 to 1514 are unchanged and are not repeated here; entry 1514's §3 and §4 are
replaced by §3 and §4 below. The rules and the plan in force are in
`records/cowork/handoff/cowork_rules_and_plan_in_force.md`, **not changed by this sitting**: its §6 Next line still
states the next step correctly [checked: it names file 31 as the start of Batch 25's seventh part]. **[checked]** means
read at the object by this sitting; **[relayed]** means not; **[reading]** means this sitting's inference.

## 1. State

- **Session-start values** [checked by listing, size and modification time]: `STATUS.md` 12,041 / 1795856653795;
  `DECISIONS.md` 120,603 / 1794081137207. Both equal to entry 1514's values, so neither was read.
  `tools/audit/nongating_apparatus_rows.json` was not listed by this sitting [relayed from entry 1514: 178,066 /
  1788814584416]. No entry after 1514 existed [checked by listing].
- **Baseline** [checked by SHA-256 of the staged copies]: the sorting `ba96585d…`, the ledger `193f8e82…` and
  `part_check.py` `c644b351…`, as entry 1514 gives them. `gen_research_ledger.py` on the staged copies of `C:\s\MS` and
  `C:\s\ms-antigravity` reproduced `193f8e82…` (374 entries; 508 sorted, 17 indexed, 48 not yet covered).
  `part_check.py stage-list` printed 155 paths (134 cited by new-item rows) in four calls; all were staged.
- **Nothing in the sorting, the ledger or any tool changed.** The last landed part is still Batch 25's sixth part
  (entry 1514).
- **Landed by this sitting, not yet in git**, with the commit tool and proved by staging back and comparing SHA-256
  [checked]: this entry, its log, and
  `cowork_handoff_entry_one_thousand_five_hundred_fifteen_unlanded_part_draft.md` beside them (§2 item 3).
- **No Claude Code run is in progress.** **The model:** `claude-opus-5-5`. Nothing ran in the device shell.

## 2. What this sitting established

1. **Batch 25's seventh part (Codex's files 31 to 35 of "group 4, part 5") was read and written, not landed**
   [checked to the point stated]. `part_check.py files … --batch "group 4, part 5" --from 31 --to 35` printed the same
   rows, labels, identifiers and Codex section lines as entry 1514 §3 item 1 gives; Astra names none of the five. Every
   line of the five files was read; Codex's quoted strings are at the lines they cite; the rows and our statements the
   findings name were read at the objects. The draft's findings, all "nothing new" [reading, unproved by `run`]:
   - file 31 (Smith 2012): Codex's "none" did not hold; a bound beside N-54 and OQ-L3-5's answer, item 5. Entry 1512 §2
     item 4's untrusted note on Smith's line 23 held.
   - file 32 (Srinivas 1994): "none" did not hold; L2-04 (b)'s point, ruled otherwise by L2-S36.
   - file 33 (Steedman 1977): Codex's L2-15 holds; the point is the L0 contract's "Meter is given".
   - file 34 (Steedman 1984): Codex's P-G0, L2-13 and L2-14 hold; its recursive dominant preparation belongs to P-G0 (b)
     on DP-O, not to L2-S5's nested target.
   - file 35 (Steedman 1999): "none" did not hold; bears on P-G0 (a) and L2-13; its Mouton and Pachet lead is already
     sorted (Batch 24's third part, N-113).
2. **The error that stopped the sitting, and how it is classified** (standing file §2 item 28 B):
   - **A count written without being derived.** In the draft's search list I wrote that 82 hits for "destination" were
     the "Destinations" header "of 78 tables". A script count before landing gave 69 headers, 12 lines on placement
     (the file's title and preamble among them) and N-21. **A tell: "asserting a proportion or a count you never
     derived"**, one of the seven kinds. Item 28 B excuses only errors of other kinds caught before landing, so this one
     counts. The addendum's item 4 says to stop at the first warning sign, so the sitting stopped and the part was not
     landed.
   - **Found with it: three hits not read before I said all were.** My compact listing of the 82 hits used a pattern
     that skipped the hits at the sorting's lines 1, 7 and 19, and I first concluded from that listing alone. Read
     afterwards: the file's title and two lines of its preamble, which change nothing. **Classified as not a tell**
     [reading]: an omission caused by my own filter and found by a count; it is not hedged and not revised across
     messages. The user may count it otherwise.
   - No other error was found [reading].
3. **The draft is kept as an untrusted pointer**, beside this entry, with a header saying it was not landed and not
   checked by `run`. The two faults of item 2 are fixed in it; nothing else was changed. It may save the next sitting the
   reading, but nothing in it is to be landed unless checked at its object.

## 3. The next step — for the next Cowork sitting

1. **Codex's draft batch "group 4, part 5" from its file 31, as the sorting's Batch 25, seventh part and on**, exactly
   as entry 1514 §3 item 1 says, unchanged (five files a part; then group 4's part 6, heading at line 1060).
   - The draft beside this entry may be used as an untrusted pointer only. Re-derive every number in it, and run the
     search again with `part_check.py search`.
   - **Added here:** never write a count of search hits that the tool did not print. If a hit list is summarised by
     kind, derive each sub-count with a script and check that the sub-counts add up to the tool's total before writing.
     Do not filter the tool's output with a pattern that can drop hits; if a listing is shortened, compare its number of
     hits with the tool's count first.
2. **Then entry 1448 §3 item 3** (entry 1444 §3 items 3 and 4) [relayed].
3. **The next Claude Code run, whenever it comes,** carries what entry 1506 §3 item 3 names, and `part_check.py`
   (`c644b351…`) with it [relayed]. Nothing is given to Claude Code now.

**Lessons for the later redesign of this procedure** (the addendum's item 5; no tool is changed for them now):
- **Cost: the fixed staging, again** [reading: not measured in tokens]. The four `stage-list` calls returned every
  path, size and time, 155 entries, for files that are only run and not read; and each list had to be printed into
  context first so it could be passed to the staging tool. Entries 1507 to 1514's lesson stands: one archive, or a
  staging call that takes the tool's output file directly and returns a count and a hash list, would remove most of it.
- **Boot reading** [reading]: entry 1514, entries 1506, 1512 and 1513 at their §3, and standing file §2 items 27 to 29
  were needed to assemble steps a to e and the practices layered on them. One consolidated procedure text, kept current
  in the standing file, would replace reading four entries' §3 every sitting.
- **Where this sitting's error came from:** summarising a long search output (82 hits) in words. (a) `search` could
  print, per term, its hits grouped by kind (table header, row identifier, other line) with a count for each, so the
  part pastes counts it never computes; this is entry 1514's lesson (a), now with a failure behind it. (b) A term that
  matches the sorting's own table header (such as "destination") could be flagged by the tool as too broad.
- **What could be done once:** the lighter route's search of standing file §2 item 27 could be one fixed pattern in a
  tool that prints each file's hits by line, so every part declares the same search in the same words.

**Carried, for the user, not acted on:** as entry 1514. **Open to the user's correction:** the readings of §2 above,
including the classification of item 2's second error, and those carried by entries 1441 to 1514.

## 4. Who does what

1. **The user connects `C:\s\MS` and `C:\s\ms-antigravity`** to ONE NEW Cowork session before its first message, and
   pastes this as its first message:

   ```
   Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_five_hundred_fifteen.md: do the first step of its §3 that is not yet done and continue as it says. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, reading_pass\tools\part_check.py, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.

   Addendum (procedure only; no specification text, no algorithm and no tool is changed by it):
   1. Stage the ledger's sources once in this session, with the paths part_check.py stage-list prints, and reuse them for every part. For each later part, stage only the research files of that part and any research file a new new-item row cites.
   2. Land and prove each part separately: the part written, part_check.py run ending in "No STOP.", the part and the ledger landed with the commit tool and proved by staging back and comparing SHA-256. Only then start the next part.
   3. After each part is landed and proved, judge out loud whether another part fits. Name the size of the next part (number of files, their lengths, how many carry new items or merged drafts) and the context already spent.
   4. Stop at the first warning sign or when capacity is doubtful. A warning sign is any degradation tell of standing file §2 item 28 B, or any STOP or check that fails and is not explained. Then write the handoff entry at the last landed part.
   5. In the handoff entry, record any lesson for the later redesign of this procedure: what it cost, where time or context went, and what could be done by a tool or done once instead of per part. Do not change any tool for it now.

   Use the search and files subcommands of part_check.py for every part, and read the lines run prints on how the pointer shift is made up.
   ```

   The addendum is the user's, as he gave it to the sittings booted on entries 1512 to 1514. The last paragraph is
   entry 1514's restatement of what remains of his direction of 16:34; it is not his words, which are quoted in entry
   1513 §3 item 1 and in entry 1512 §3 item 1, and his words govern.

2. **Whenever convenient, and not needed for the step above:** as entry 1444 §4 item 2 [relayed].
3. **Nothing is given to Claude Code now.**

The log beside this entry is `cowork_handoff_entry_one_thousand_five_hundred_fifteen_log.md`, in the same folder.

**This session is read only** once this entry is landed.

**If the user overrules any of this or changes the order, the session follows him.**
