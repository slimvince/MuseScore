# Instruction for Codex — draft sorting lines for the 18 entries not yet sorted, and draft corrections for 14 lines already sorted (2026-12-03)

> **Who wrote this and why.** A Claude Cowork session of the project in `C:\s\MS` wrote this on 2026-12-03 for the
> owner of both folders, to be run with the model Astra 6.2 while the Cowork side is not available. You (Codex) have
> none of that project's history and none of its rules except what this file states. Where this file and anything you
> read in either folder disagree about what you may do, this file governs.
>
> **What your output is.** A draft. A Cowork session will check every line of it at the files before anything is
> copied into the project's own files. So every judgment you write is marked as yours, and nothing you write is
> presented as established. Quote exactly; a quotation that is not word for word at the line you give is the worst
> fault your output can have, worse than a line left out.

## 1. The two folders

- `C:\s\MS` — the project. You read the files the tasks name, and you write only in your output folder (§3).
- `C:\s\ms-antigravity` — the owner's research compilation about harmonic analysis of music. You read it; you change
  nothing in it.

## 2. What you may do, and what you may not

**You may:**
- read any file in either folder;
- run one script, `C:\s\MS\reading_pass\tools\gen_spec_index.py`, in its `search` and `show` modes only (§6), with
  `python -B` so that no cache file is written;
- create and write files in your output folder, and nowhere else.

**You may not:**
- run any `git` command, in either folder, for any purpose;
- change, move, rename or delete any file that already exists, in either folder (in particular, you do not edit
  `reading_pass\research_sorting.md`: you write drafts beside it);
- use the network in any way;
- write anywhere except your output folder;
- run any script other than the one named above, or that script in its `index` mode.

If a step seems to need something on the second list, stop that step, write in the progress file what you could not do
and why, and go on with the next item.

## 3. Your output folder

`C:\s\MS\reading_pass\external_drafts\codex_sorting_drafts_2026_12_03\`

Create it. Write exactly these files there, as UTF-8:

| File | What it holds |
|---|---|
| `draft_batches.md` | Task 1: draft sorting lines for the 18 entries (§4) |
| `draft_corrections.md` | Task 2, only after Task 1 is complete: draft corrections for 14 lines (§5) |
| `progress.md` | both tasks: progress, written after every entry or line finished, and the closing counts (§7) |

## 4. Task 1 — draft sorting lines for the 18 entries not yet sorted

### 4.1 What the project's sorting is

Read these first, in this order:

1. `C:\s\MS\cowork_research_placement_procedure_2026_12_02.md`, its §3 *"Paths, classes and destinations"*. It gives
   the five **paths** and the eight **classes** with their meanings. Use the class names word for word.
2. `C:\s\MS\reading_pass\research_sorting.md`: its opening paragraphs (up to `## Counts`), then the whole of `## Batch 5`
   and `## Batch 7`, as examples of how a batch is written: a paragraph saying what was read, numbered findings, and a
   table with the columns *Identifier*, *Part*, *Path*, *Class*, *Destinations*, *Reason*, *Claim traced*. An entry whose
   parts sort differently gets one line per part, (a), (b), and so on.

### 4.2 The 18 entries

In `C:\s\MS\reading_pass\research_ledger.md`, section `## Entries`, the rows whose *Identifier* is one of these. The
*Stated at* column gives the research file and line; every file named there is in `C:\s\ms-antigravity`.

- Batch A, the contracts: `I-01` to `I-08`, all stated in `PHASE6_BUNDLE_AND_DEPENDENCY_MAP.md`. Read that file whole.
- Batch B, the owner decisions: `O-1`, `OD-1`, `OD-2`, `OD-3a`, `OD-3b`, `OD-4`, `OD-5`, `OD-6`, each its own
  `PX0_OWNER_DECISION_*.md` file. Read each whole. They are decisions about one method of the research, P-X0, whose
  frozen specification is `PHASE6_PX0_CANDIDATE_SPECIFICATION_FROZEN_2026_11_23.md`; read in it only what a decision
  points at.
- Batch C, the rest: `P-R0-CBP0` (`PHASE6_PR0_BAROQUE_FUNCTIONAL_PROFILE_2026_11_19.md`, read whole) and
  `SPEC_PROPOSAL_L2` (the row of `RESEARCH_TOPICALITY_INVENTORY.md` the ledger names, and the file
  `SPEC_PROPOSAL_L2_Joint_Engine.md` that row is about, read whole).

If you do not find exactly these 18 rows in the ledger, write the difference at the top of the progress file and go on
with the rows you found.

### 4.3 Our side

For each entry, find the project's statements its subject bears on, with the script (§6). The project's five
specification files are in `C:\s\MS`; the L0/L1 specification's statements are named `S-<n>`, the L2 file's `L2-S<n>`
and `OQ-L2-<n>`, the L3 file's `L3-S<n>` and `OQ-L3-<n>`. Also search `FRAMEWORK.md` by words. Search by the entry's
own key words (for a contract, the information it says passes between two layers; for an owner decision, the thing it
decides). Read every statement you name, at its lines.

### 4.4 What you write in `draft_batches.md`

At the top, the line: *"Every class, path, destination and reason below is Codex's own judgment; none is established."*
Then one section per batch (A, B, C), each with:

1. a paragraph saying what you read;
2. one table in the sorting file's seven columns, one line per entry or part. In *Destinations*, name our statements by
   identifier, never by line number. In *Claim traced*, write `no paper claim` where the entry rests on the research's
   own text, otherwise `not yet traced`;
3. **under the table, for every line, its evidence**: the line's identifier and part; one quotation from the research
   row, at most 40 words, with file and line; and for each statement of ours the line names, one quotation from it, at
   most 40 words, with file and line. A line whose *Destinations* names no statement of ours has only the research
   quotation.

Where no class fits well, say so in the *Reason* and choose the nearest; do not invent a class. Where you cannot find
any statement of ours on the entry's subject, the class is probably *New question*; say that you searched and with
which words.

## 5. Task 2 — draft corrections for 14 lines already sorted (only after Task 1 is complete)

### 5.1 Which lines

Open `C:\s\MS\reading_pass\codex_research_file_survey_check_2026_12_03.md`, its §3, the paragraph that begins
*"Holds, a qualifier or condition dropped from a quotation or paraphrase (14)"*. It names 14 lines of
`research_sorting.md` by batch, identifier and part: T5, T28, L2-04 (b), L2-09 (b), C5 (a), L2-12, L2-20, NC-03 (a),
NC-07, NC-10 (b), SEILS, #154 Willingham, PRIMA, BS-1 (a), and says in a few words for each what was dropped. **Do not
draft anything for the five lines of the list above it** (T27 (b), T30 (b), NC-04 (b), T19, T3 (b)); those are for the
Cowork side.

### 5.2 What you write in `draft_corrections.md`

At the top, the line: *"Every proposed wording below is Codex's own draft; none is established."* Then, for each of the
14 lines:

- the batch, identifier and part;
- the line's current *Reason* cell, quoted whole, word for word, from `research_sorting.md`, with its line number;
- the source passage that carries the dropped qualifier or condition, quoted, at most 40 words, with file and line
  (the research file, or our statement, whichever the check names);
- a proposed new *Reason* cell: the current wording changed as little as possible, so that it carries the qualifier
  or condition. Change no other cell. If the class or the destinations would also have to change, do not change them:
  say so in one plain sentence instead.

## 6. How to find a statement of ours

Run from `C:\s\MS`:

```
python -B reading_pass\tools\gen_spec_index.py C:\s\MS search id:L2-S23
python -B reading_pass\tools\gen_spec_index.py C:\s\MS search voice exchange
python -B reading_pass\tools\gen_spec_index.py C:\s\MS show cowork_derived_specification_l2_2026_10_10.md 998 1034
```

`search id:X` prints the file and line range of the statement whose identifier is X; `search WORD WORD` prints the
records containing every word; `show FILE START END` prints those lines. If `search id:X` finds nothing, try a plain
`search` on the identifier as a word before calling it missing.

## 7. The progress file

`progress.md` is overwritten after every entry (Task 1) or line (Task 2) finished, and at the end. It holds:

1. the line *"Every judgment in this folder is Codex's own; none is established."*;
2. the model that wrote it, its effort setting if known, and the date and time;
3. which task is running, how many entries or lines are finished, and the last one finished;
4. **how to resume:** a later Codex session reads this file and the output files, and continues with the next entry or
   line after the last one finished. It does not redo or change what is finished, except to finish an item that was
   cut off, which it replaces whole;
5. any difference found in §4.2's list;
6. when Task 1 is complete, the line *"Task 1 complete"* with the number of table lines written per class; when Task 2
   is complete, the line *"Task 2 complete"* with the number of corrections drafted and the number where the class or
   destination would also have to change.

## 8. When you finish

Write nothing outside the output folder, and do not report success for a task whose progress file does not carry its
"complete" line. Your last message names the three files and the two counts.

*Written 2026-12-03 by the Cowork session booted on handoff entry 1441 of the project in `C:\s\MS`.*
