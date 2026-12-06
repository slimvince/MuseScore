# Cowork handoff entry 1507 — 2026-12-06 — BATCH 24, SIXTH AND SEVENTH PARTS LANDED WITH THE PART CHECK TOOL; LESSONS FOR THE PROCEDURE'S REDESIGN

**The current entry point.** Entries 1504 to 1506 stand as written; this entry takes over from entry 1506. Entry 1505's
§2 items 1 to 7 and entry 1506's §2 are unchanged and are not repeated here; entry 1506's §3 and §4 are replaced by §3
and §4 below. The rules and the plan in force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`.
**[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]** means this sitting's
inference.

## 1. State

- **Session-start values** [checked by listing, size and modification time]: `STATUS.md` 12,041 / 1795856653795;
  `DECISIONS.md` 120,603 / 1794081137207; `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416. All
  three equal to entry 1505's values, so none was read.
- **Baseline reproduced** [checked]: the landed sorting (`adbfb606…`) and ledger (`7294fb50…`) as entry 1506 left them;
  `gen_research_ledger.py` on a mirror of `C:\s\MS` reproduced `7294fb50…`.
- **Landed by this sitting, not yet in git**, each with the commit tool and proved by staging back and comparing
  SHA-256 [checked]:
  - **Batch 24, sixth part** (Codex's files 26 to 30 of "group 4, part 4"): sorting `60927db6…`, ledger `047879a1…`;
    two new items, N-211 and N-99; `part_check.py run` ended "No STOP." (73 quotation pairs, all found); a fresh ledger
    run on the landed sorting reproduced `047879a1…`.
  - **Batch 24, seventh part** (files 31 to 35): sorting `efd8d6fe…`, ledger `6934955d…`; one new item, N-212;
    `part_check.py run` ended "No STOP." after one explained STOP (finding 3 below); 52 quotation pairs, all found; a
    fresh ledger run on the landed sorting reproduced `6934955d…`.
  - **The standing file**: one Done line in §6, the Next line replaced with its former wording kept, the provenance
    line; and this entry and its log.
- **The ledger now**: 369 entries; 473 research files sorted, 17 indexed, 83 not yet covered [checked, part_check.py
  section 1].
- **No Claude Code run is in progress.** **The model:** `claude-opus-5-5`. Nothing ran in the device shell.

## 2. What this sitting established

1. **Sixth part** [checked; detail in the sorting's batch, cited by identifier only]. N-211: the opening of Chopin's
   Mazurka Op. 17 No. 4 with two published, attributed readings (Noden-Skinner 1984; Thomson 1983, known only through
   file 26 and the research's inventory), a Measurement input with R-1 of `FRAMEWORK.md`. N-99: a melodic alignment
   that may change parts between matched notes while keeping each note's own part, an Alternative path or building
   block beside OQ-L3-5's answer and L3-S23's status (the restatement relation's extension across several voices is
   UNSETTLED there). Codex's label "none" did not hold for files 27 and 28; its T11 match for file 29 did not hold.
2. **Seventh part** [checked]. N-212: falling-fifth motion of the lowest sounding pitch at final cadences counted
   apart from root motion, a Measurement input with S-45 and L3-S16. Ours already publishes both quantities: S-45's
   cue with its register, and L2's chords in L3-S16's cadence features. Codex's label "none" did not hold for file 35
   and held for file 34.
3. **Errors found, and how each is classified** (standing file §2 item 28 B):
   - **I wrote a line number before printing it** (L2-20's "Unless calibrated" text in the component registry: written
     325, printed 326), and with it a line range (64 to 79, printed and corrected to 64 to 80). Both were caught by my
     own check before landing. **Classified, conservatively, as one instance of the tell "asserting a proportion or a
     count you never derived"**: the number was put in the draft as if derived. One tell, so it did not by itself
     trigger the handover.
   - **A search term in quotation marks that the tool read as a quotation** ("negative binomial", which the sources
     spell "negative-binomial"): `part_check.py` STOPped on it as not found. The STOP is explained: the marks named my
     search term, not a quotation. It was fixed by writing the term in the sources' spelling. **Not a tell**: a wording
     slip caught by the check before landing.
   - **A search result first described too narrowly** in the seventh part's "How it was checked" ("geometric" hits
     called other papers' uses of the word). The search had also hit N-57, a row about a progression term with
     duration carried apart, which bears on file 32. Found on reading the hit list again before running the check, and
     corrected by naming N-57 in finding 2. **Not a tell** as the record lists them [reading: it is not a hedged
     assertion about something unexamined; the hit list was in hand and was misread]. It is recorded so a successor
     reads every hit of a search before summarising it.
4. **Why I stopped** [reading]: for capacity, not for tells. One tell was counted. The context spent was large before
   the first part was written, and the remaining parts of "group 4, part 4" and the later groups need a fresh session.

## 3. The next step — for the next Cowork sitting

1. **Codex's draft batch "group 4, part 4" from its file 36**
   (`reading_pass/extracts/pauwels_martens_leman_2011_icme_improving_key_extraction.md`; Codex's
   `reading_pass/external_drafts/codex_file_batches_and_guard_verdicts_2026_12_03/group_4_summaries.md`, under
   `C:\s\MS\`, its fourth `## Draft batch` section, heading at line 664, file rows 36 to 40 at lines 705 to 709 [checked
   at the file]). These are the sorting's **Batch 24, eighth part**, the last of that draft batch. Then group 4's parts
   5 and 6 (headings at lines 867 and 1060 [checked at the file]). Work under standing file §2 items 27, 28 and
   29, by entry 1506 §3 item 1's steps a to e, unchanged, with these practices learnt here:
   - **Print every line number before writing it**, including ranges and the lines of sections the batch cites (§2
     item 3 above).
   - **Write a search term in the spelling the sources use, or describe it without quotation marks**: the tool treats
     every quoted string as a quotation.
   - **Read every hit of a search before summarising what it found.**
   File 36 to 40's labels in Codex's table [checked]: files 36, 37 and 38 "none: a source about a paper"; file 39
   (`pearce-2005-…`) "covered by existing entries", T5; file 40 (`pearce-conklin-wiggins-2005-…`) "offers something not
   in the ledger". Whether Astra's list names any of them is not checked.
2. **Then entry 1448 §3 item 3** (entry 1444 §3 items 3 and 4) [relayed].
3. **The next Claude Code run, whenever it comes,** carries what entry 1506 §3 item 3 names [relayed]. Nothing is given
   to Claude Code now.

**Lessons for the later redesign of this procedure** (the addendum's item 5; no tool is changed for them now):
- **Cost: the staging tool's own results.** Staging the 147 sources once printed every path, size and time back into
  the conversation (the three calls `stage-list` prints, beside two for the tools, the drafts and the specifications); with the device listings it was, by the size of the results returned [reading: not measured in tokens], the
  largest single cost of the session. A listing of `records/cowork/handoff` overflowed the tool limit. The cost is fixed per session and does
  not depend on how many parts follow. *Could be done once, or by a tool:* one staged archive of the ledger's sources
  (needs the device shell, which the opening message bars), or a staging call whose result is a count and a hash list
  instead of the full record.
- **Where each part's cost went** [reading: not measured]: reading the model batch (once per session; the fifth part ran to 98 lines); our statements through
  `gen_spec_index.py` (several searches and `show` calls per finding); checking Codex's covered matches at the
  registry, the atom index and the seed file; writing the part. `part_check.py` itself is cheap to run, and it
  caught one real slip (§2 item 3).
- **What a tool could do per part, not yet done:** print, for each identifier Codex or Astra names, its row at the
  sorting and its source line at the registry, the atom index, the seed file or the bundle map, in one call (today one
  `rows` call and several greps); run the lighter-route stem search over the files labelled "none" and print the hits
  with their line numbers in the batch's own wording; and print each research file numbered, so line numbers are
  always printed before they are written.
- **What could be done once:** the count lines' former-wording paragraph grows by one paragraph per part; a rule that
  keeps only the last former wording beside the count (the rest in a separate corrections file) would stop the
  sorting's head growing [reading: a procedure question for the user, not taken here].

**Carried, for the user, not acted on:** as entry 1471. **Open to the user's correction:** the readings of §2 above
and of the two parts, and those carried by entries 1441 to 1506.

## 4. Who does what

1. **The user connects `C:\s\MS` and `C:\s\ms-antigravity`** to ONE NEW Cowork session before its first message, and
   pastes this as its first message:

   ```
   Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_five_hundred_seven.md: do the first step of its §3 that is not yet done and continue as it says. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, reading_pass\tools\part_check.py, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.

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
