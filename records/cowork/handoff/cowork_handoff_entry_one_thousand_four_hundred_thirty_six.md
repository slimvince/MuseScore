# Cowork handoff entry 1436 — 2026-12-03 — THE COVERAGE SECTION LANDED; THE METHOD MAP SORTED

**The current entry point.** Entry 1435 stands as written; this entry takes over from it. The rules and the plan in
force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. The user's words and the files staged are in
the log beside this entry. **[checked]** means read at the object by this sitting; **[relayed]** means not;
**[reading]** means this sitting's inference.

## 1. State

- **Session-start values** [checked at the staging listing]: `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md`
  120,603 / 1794081137207; `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416 (all equal to entry
  1435 §1).
- **The connected folders:** `C:\s\MS` and `C:\s\ms-antigravity`, both connected before the first message.
  **Correction to entry 1435 §1:** the sorting files and tools are under `C:\s\MS\reading_pass`, not a separate
  `C:\s\reading_pass` [checked at the folder listing]; the opening line's `reading_pass\...` paths are relative to
  `C:\s\MS`.
- **Git:** not re-read; analysis repository as entry 1435 §1 [relayed]. Research repository: its `.git/index` read
  (version 2, 1,259 paths), `.git/HEAD` `ref: refs/heads/main` [checked]; its commit not resolved.
- **Written by this sitting, not yet in git**, each landed with the commit tool and proved by staging back and
  comparing [checked]: `reading_pass/tools/gen_research_ledger.py`; `reading_pass/research_ledger.md` (regenerated);
  `reading_pass/research_sorting.md` (twice); the standing file (one Done line, the Next line, the provenance line);
  this entry and its log.
- **Still not in git from earlier sittings:** as entry 1435 §1.
- **No Claude Code run is in progress.** **The model:** `claude-opus-5-5`. Nothing ran in the device shell.

## 2. What this sitting established

1. **The coverage section of Ruling 2** [checked]. `gen_research_ledger.py` reads the research repository's tracked
   files from its `.git/index`, sets papers aside, and lists every other file as indexed (one of the ledger's 17
   source files), sorted (named in backticks on a `## Batch` heading of `research_sorting.md`) or not yet covered,
   with counts; it stops if a source is untracked or a batch heading names a file it cannot find. **Which files count
   as papers, settled from the record** [reading, open to the user]: everything under `external_documents/` and
   `all_extracted/` (the research-protection record's papers and their extracted texts) and every `.pdf` or `.png`
   elsewhere; a paper's text kept as `.txt` outside those folders is still listed until a batch says what it is. The
   result: 1,259 tracked, 686 papers, 573 listed, 17 indexed, 556 not yet covered. Checked against hand results
   (#19): 594 tracked files outside the two folders by an independent count, less 4 PDFs and 17 PNGs, is 573; the
   entry part of the ledger reproduces the landed one; a test sorting file marked two files sorted and a bad name
   stopped the script. The landed tool reproduces the landed ledger byte for byte. Not listed: `temp_pdfs/large_dump.txt`
   (outside git by the protection record's Ruling 1) and any file added since the index was written.
2. **The sorting's second batch, the method map's 17 methods** (`PHASE6_LEGAL_ASSEMBLY_GRAPH.md` §4 and its composite
   rule; for P-H0 to P-J0 also their rows of `PHASE6_DEFERRED_PATH_NORMALIZATION_2026_11_19.md` §2) [checked]: 24
   lines; every map identifier present, every class one of the procedure's, every L2 statement named found by the
   index, DP-A and DP-O and §8.7 found in `FRAMEWORK.md`. A whole method our specifications do not contain goes to
   `FRAMEWORK.md` §8.7 and the measurement list; a difference from one of our statements is named beside it. 51 of
   163 entries sorted.
3. **Two findings of batch 2** [checked]: P-J0 (L2 with L3) and P-M0 (meter with harmony) are the first concrete cases
   of §8.7's open question, whether a parallel method may span several layers; and eight of the methods are, in the
   research's words, not yet comparison arms, P-B0 incomplete.
4. **Degradation and capacity, judged out loud:** one tell seen and corrected before landing (a paraphrase of L2-S36
   written where its words should have been quoted; both L2-S36 and L2-S5 are now quoted). The next batch (the
   component registry and the atom index, 44 entries) is large for what context is left; handing over at this
   verified stop.

## 3. The next step

1. **The sorting's next batches by research file**, each landed and proved, capacity judged out loud after each, as
   entry 1435 §3 item 2 and the standing file §2 item 25 give them. The ledger's sources first [reading]: the
   component registry (21) and the internal atom index (23), which may go as one batch or two; then the protocol (16),
   the corpus register (29), the contracts (8), the blind spots (5), the owner decisions (8), the profile and the
   inventory's proposal. A batch heading names its research file in backticks so the coverage section counts it.
   Model `claude-opus-5-5`.
2. **Owed, not now:** as entry 1433 §3 item 3.

**Carried, for the user, not acted on:** as entry 1424. **Open to the user's correction:** the papers rule of §2
item 1.

## 4. Who does what

1. **THE USER opens ONE NEW Cowork session** on `C:\s\MS`, with `C:\s\ms-antigravity` **also connected before the
   first message**, and pastes this as its first message, exactly:

   ```
   Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_four_hundred_thirty_six.md: do the first step of its §3 that is not yet done and continue as it says. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

2. **Nothing is given to Claude Code now.**

**This session is read only** once this entry is landed.

**If the user overrules any of this or changes the order, the session follows him.**
