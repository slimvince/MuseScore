# Log beside cowork handoff entry 1504 — 2026-12-06

**The user's words to this sitting** (09:03, the first message, verbatim; it ends where it reached the sitting):

> Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_five_hundred_three.md: do the first step of its §3 that is not yet done and continue as it says. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
>
> Addendum (procedure only; no specification text, no algorithm and no tool is changed by it):
> 1. Stage the ledger's sources once in this session (the files entry 1503 §3 item 1 lists for the ledger) and reuse them for every part. For each later part, stage only the research files of that part and any research file a new new-item row cites.
> 2. Land and prove each part separately: the part written, the ledger regenerated and proved by a second run, the old and new ledgers compared by script, the quotation check run, the part and the ledger landed with the commit tool and proved by staging back and comparing SHA-256. Only then start the next part.
> 3. After each part is landed and proved, judge out loud whether another part fits. Name the size of the next part (number of files, their lengths, how many carry new items or merged drafts) and the context already spent.
> 4. Stop at the first warning sign or when capacity is doubtful. A warning sign is any degradation tell of standing file §2 item 28 B, or any check that fails and is not explained. Then write the handoff entry at the last landed part.
> 5. In the handoff entry, record any lesson for the later redesign of this procedure: what it cost, where time or context went, and what could be done by a tool or done once instead of per part. Do not change any tool for it now.
> 6. When the Codex ledger work is nearly finished (group 4's part 6 is reached, or fewer than about 40 files remain not yet covered), and before the Academia step (entry 1448 §3 item

**Folder access:** no folder was connected at the device-info call, made first. The sitting requested `C:\s\MS` and
then `C:\s\ms-antigravity` with the folder-access tool; the user granted both.

**Files staged** (read, or run by the ledger script):
- From `C:\s\MS`: entry 1503 and its log, entry 1448; the standing file; `STATUS.md`, `DECISIONS.md` and
  `tools/audit/nongating_apparatus_rows.json` (size and modification time only); `reading_pass/research_sorting.md` and
  `reading_pass/research_ledger.md` (and both again after each landing); `reading_pass/tools/gen_spec_index.py` and
  `reading_pass/tools/gen_research_ledger.py`; Codex's `group_4_summaries.md` and Astra's `distinct_new_items.md`;
  `FRAMEWORK.md` and the four derived specifications (L0/L1, L2, L3, the voice-leading axis); the seed file
  `cowork_research_methods_comparison_l2_2026_12_02.md`.
- From `C:\s\ms-antigravity`: the nine research indexes, the eight owner-decision files and the reconciliation file;
  `.git/index` and `.git/HEAD`; the 122 research files the sorting's new-item rows cited before this sitting (listed by
  a script over those rows); files 6 to 15 of Codex's "group 4, part 4", all read.
- No folder was listed.

**Shell use:** none on the device. In the container: `gen_spec_index.py` and `gen_research_ledger.py` run with
`python3 -I` on staged copies; short `python3 -I` scripts for the list of cited files, the edits of copies, the ledger
comparison, the quotation check and the batch headings of sorting rows; `grep`, `sed -n`, `cat -n`, `awk`, `wc`, `cmp`,
`diff`, `sha256sum` on staged copies; `cp` into the container's own folders.

**Landed with the commit tool:** `reading_pass/research_sorting.md` and `reading_pass/research_ledger.md` (twice: after
part 2 and after part 3), the standing file, entry 1504 and this log.
