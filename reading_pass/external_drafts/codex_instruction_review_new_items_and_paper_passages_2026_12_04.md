# Instruction for Codex — review the drafts for the 507 research files, merge the new items, and gather the papers' passages for the ledger entries (2026-12-04)

> **Who wrote this and why.** A Claude Cowork session of the project in `C:\s\MS` wrote this on 2026-12-04 for the
> owner of both folders, to be run with the model **Astra 6.2** while the Cowork side has no capacity. The drafts it
> reviews were written by Sol 6.2; a different model reviews them so that the review is not the drafter checking
> itself. You (Codex) have none of the project's history and none of its rules except what this file states. Where
> this file and anything you read in either folder disagree about what you may do, this file governs.
>
> **What your output is.** A draft. A Cowork session will check it at the files before anything rests on it. So every
> judgment you write is marked as yours, and nothing you write is presented as established. Quote exactly: a quotation
> that is not word for word at the line you give is the worst fault your output can have, worse than a line left out.
> Never shorten a quotation by leaving words out of its middle.
>
> **This is long work.** Keep the progress file current after every item (§7), so that if you stop, a later Codex
> session continues exactly where you stopped.

## 1. The two folders

- `C:\s\MS` — the project. You read files there, and you write only in your output folder (§3).
- `C:\s\ms-antigravity` — the owner's research compilation about harmonic analysis of music ("the research"). You read
  it; you change nothing in it.

## 2. What you may do, and what you may not

**You may:**
- read any file in either folder;
- search file contents read-only (your own file search, `rg`, or PowerShell `Select-String`), in either folder;
- run one script, `C:\s\MS\reading_pass\tools\gen_spec_index.py`, in its `search` and `show` modes only (§6), with
  `python -B` so that no cache file is written;
- create and write files in your output folder, and nowhere else.

**You may not:**
- run any `git` command, in either folder, for any purpose;
- change, move, rename or delete any file that already exists, in either folder;
- use the network in any way;
- write anywhere except your output folder;
- run any other script or program, or that script in its `index` mode.

If a step seems to need something on the second list, stop that step, write in the progress file what you could not do
and why, and go on with the next item.

## 3. Your output folder

`C:\s\MS\reading_pass\external_drafts\codex_review_new_items_and_paper_passages_2026_12_04\`

Create it. Write exactly these files there, as UTF-8:

| File | What it holds |
|---|---|
| `review_new_items.md` | Task 1, part A |
| `distinct_new_items.md` | Task 1, part B |
| `review_records.md` | Task 1, part C |
| `review_covered.md` | Task 1, part D |
| `paper_passages.md` | Task 2, only after Task 1 is complete |
| `progress.md` | both tasks (§7) |

Do not change any file in the other folders under `C:\s\MS\reading_pass\external_drafts\`.

## 4. Task 1 — review the drafts

### 4.1 What you read first

1. `C:\s\MS\cowork_research_placement_procedure_2026_12_02.md`, whole. Its §0 says what counts as something the
   research offers; its §3 gives the five **paths** and the eight **classes**.
2. `C:\s\MS\reading_pass\research_ledger.md`: the section `## Entries` (163 things already listed, each with an
   *Identifier* and a *Stated at* file and line).
3. The instruction the drafter followed, whole:
   `C:\s\MS\reading_pass\external_drafts\codex_instruction_file_batches_and_guard_verdicts_2026_12_03.md`. Its §4.3
   defines the four answers to *What it offers*, and the line that matters most: *what a paper says is a source; what
   the research itself proposes, from a paper or not, is an offer.*
4. The drafts, in
   `C:\s\MS\reading_pass\external_drafts\codex_file_batches_and_guard_verdicts_2026_12_03\`: the five `group_*.md`
   files and `progress.md`. Each group file has sections headed `## Draft batch — …`, a table with one line per
   research file, and under it, per file, the matched ledger identifiers and the numbered drafts of new items.

The drafter's own counts (from its `progress.md`): 507 files; 135 "a source about a paper", 121 "a record of the
research's own work", 71 "covered by existing entries", 180 "offers something not in the ledger", with 357 drafted new
items. If your counts differ, write the difference in the progress file and go on.

### 4.2 Part A — every drafted new item

For each of the 357 numbered drafts, in the order of the group files: read the research file at the lines the draft
quotes and around them, and read every ledger entry and every statement of ours the draft names. Then give one or more
verdicts, all marked as your judgment:

- **agree** — it is a distinct thing the research offers, no ledger entry covers it, and the path, class and
  destination hold;
- **already an entry** — a ledger entry covers it; name the identifier and quote the entry's research line (at most
  40 words) showing it;
- **a detail of an entry** — it is a finer point of what a ledger entry already lists (a sub-rule, a parameter, a
  variant of the same thing); name the identifier and say what the detail adds;
- **not an offer** — it reports what a paper says (a source), or records the research's own working (a record);
  say which;
- **the same as another draft** — the same thing drafted from another file; name that file and draft number;
- **disagree on path**, **on class**, or **on destination** — say what you would write and why, with a quotation
  from our statement (at most 40 words, with file and line) where it decides it;
- **the quotation does not state it** — the quoted research passage does not say what the draft says it offers.

In `review_new_items.md`: at the top, the line *"Every verdict below is Codex's own judgment, made by Astra 6.2 on
drafts written by Sol 6.2; none is established."* Then one section per group, one line per draft:

| Research file | Draft no. | Draft name | Verdict | What you would write instead, and the evidence |
|---|---|---|---|---|

For **agree**, the last column says in one sentence what you checked. End each group's section with its counts by
verdict.

### 4.3 Part B — the distinct new items (only after part A is complete)

Many drafts will name the same thing found in several research files (for example, successive revisions of one
specification). Make one list of the **distinct** things that remain after part A: every draft whose verdict is
**agree**, **the same as another draft**, or a **disagree on …** verdict, merged where they are the same thing.
Leave out drafts you judged **already an entry**, **a detail of an entry**, **not an offer**, or **the quotation does
not state it**; list those separately at the end, by identifier or reason, so that nothing is lost.

In `distinct_new_items.md`: at the top, the same line as part A. Then one section per distinct item, numbered N-1,
N-2, …:

1. a short plain name (no invented abbreviation);
2. every draft it merges (research file and draft number);
3. the research file and line that states it most completely, and one quotation from it, at most 60 words;
4. where the research files disagree about it (a later revision changing an earlier one), the latest version, with
   its file and line, and what changed;
5. the path, class and destination you would draft, and the statement of ours they rest on, quoted (at most 40 words,
   file and line), or the words you searched with where none was found.

Order the sections by class, in the procedure's §3 order of classes.

### 4.4 Part C — the files the drafter called records (groups 1 and 2 only)

The drafter judged 24 files in group 1 and 60 in group 2 to be "a record of the research's own work". A record can still
state a decision or a rule the research adopted. For each of these 84 files, read it whole, or enough to decide, and
give one verdict: **agree** (it records work and offers nothing a later file does not state), or **hides an offer**
(quote the passage, at most 40 words, with line; say whether a ledger entry or a part-B item covers it).

In `review_records.md`: the same top line, one table line per file, and the counts.

### 4.5 Part D — the files the drafter called covered

For each of the 71 files judged "covered by existing entries": read each matched identifier's ledger line and the
file's quoted line, and give one verdict per identifier: **holds**, or **does not hold** (say why). Then one verdict
for the file: **nothing else offered**, or **also offers** (quote the passage, at most 40 words, with line).

In `review_covered.md`: the same top line, one table line per file and identifier, and the counts.

## 5. Task 2 — the papers' own passages for the ledger entries (only after Task 1 is complete)

### 5.1 What it is for

The research was compiled largely by language models, and its summaries of papers may be wrong. The project will
check a research claim against the paper itself when one of our specification statements first rests on it. This task
gathers the passages for that later check, in advance. **You do not decide whether our specifications should rely on
any claim.**

### 5.2 Which entries

Every one of the 163 ledger entries in `## Entries` of `research_ledger.md`. For each, read its *Stated at* line in the
research and the paragraph around it. If it attributes the thing, or a claim about how well the thing works, to one or
more named papers, it is in scope; otherwise write **no paper named** and go on.

### 5.3 Where the papers' texts are

In `C:\s\ms-antigravity`:
- `all_extracted\` — text extracted from the papers, one `*_extract.txt` per paper, mostly named by authors and year;
- the files listed in the three `## Batch 8` sections of `C:\s\MS\reading_pass\research_sorting.md` — papers' texts
  kept elsewhere;
- `external_documents\` — the papers themselves, mostly PDF. Use a PDF only where no text file is held, and only if
  your own tools can read it; say so where you did.

Find the paper by its authors, year and title. An extracted text is an extraction, not the paper: where its text is
garbled around the passage, say so.

### 5.4 What you write in `paper_passages.md`

At the top: *"Every passage below was gathered by Codex; every verdict is Codex's own; nothing is decided."* Then, per
entry in the ledger's order:

1. the identifier;
2. the research's claim about the paper, quoted from the research file (at most 40 words), with file and line;
3. the paper (authors, year, title, as the text file gives them) and the text file read, or **no text held**;
4. the passage of the paper that bears on the claim, quoted (at most 60 words), with file and line; more than one
   where needed;
5. one verdict: **the paper states it**, **the paper states part of it** (say which part is missing), **not found in
   the paper** (give the words searched with), **the paper says otherwise** (quote it), or **no text held**.

End with the counts by verdict.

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

`progress.md` is overwritten after every item finished, and at the end. It holds:

1. the line *"Every judgment in this folder is Codex's own; none is established."*;
2. the model that wrote it, its effort setting if known, and the date and time;
3. which task and part is running, how many items are finished, and the last one finished;
4. **how to resume:** a later Codex session reads this file and the output files, and continues with the next item
   after the last one finished, in this file's order. It does not redo or change what is finished, except to finish
   an item that was cut off, which it replaces whole. Part B is written only once part A is complete; if part B was
   cut off, it is rewritten whole;
5. any difference found in §4.1's counts;
6. when each part is complete, the line *"Part X complete"* with its counts; when each task is complete, *"Task N
   complete"*.

## 8. When you finish

Write nothing outside the output folder, and do not report success for a part or task whose "complete" line is not in
the progress file. Your last message names the files written and gives the "complete" lines, or says where you stopped
and why.

*Written 2026-12-04 by the Cowork session booted on handoff entry 1442 of the project in `C:\s\MS`, after its handoff
entry 1443 and that entry's addendum were landed, on the owner's lifting of that session's read-only state for this one
instruction.*
