# Instruction for Codex — a survey of the research files no one has sorted yet, and an independent check of the sorting done so far (2026-12-03)

> **Who wrote this and why.** A Claude Cowork session of the project in `C:\s\MS` wrote this on 2026-12-03 for the
> owner of both folders. You (Codex) have none of that project's history and none of its rules except what this file
> states. This file states what you need for both tasks. Where this file and anything you read in either folder
> disagree about what you may do, this file governs.
>
> **What your output is.** A draft. It will be checked by another reader at the files themselves before anything is
> built on it. So every judgment you write is marked as yours, and nothing you write is presented as established.

## 1. The two folders

- `C:\s\MS` — the project. You read the files in it that the tasks below name, and you write only in your output
  folder inside it (§3).
- `C:\s\ms-antigravity` — the owner's research compilation about harmonic analysis of music. It holds papers,
  extracted texts of papers, the research's own summaries and cross-checks of papers, plans, decision records,
  indexes, data and scripts. You read it; you change nothing in it.

## 2. What you may do, and what you may not

**You may:**
- read any file in either folder;
- run one script, `C:\s\MS\reading_pass\tools\gen_spec_index.py`, in its `search` and `show` modes only (§5), with
  `python -B` so that no cache file is written;
- create and write files in your output folder, and nowhere else.

**You may not:**
- run any `git` command, in either folder, for any purpose (no status, no log, no diff, nothing);
- change, move, rename or delete any file that already exists, in either folder;
- use the network in any way (no web search, no download, no package install);
- write anywhere except your output folder;
- run any script other than the one named above, or that script in its `index` mode.

If a step seems to need something on the second list, stop that step, write in the progress file what you could not do
and why, and go on with the next row.

## 3. Your output folder

`C:\s\MS\reading_pass\external_drafts\codex_research_file_survey_2026_12_03\`

Create it if it does not exist. Write exactly these files there:

| File | What it holds |
|---|---|
| `survey_table.tsv` | Task 1: one row per research file (§4) |
| `survey_progress.md` | Task 1: progress, written after every 25 rows, and the closing counts (§4.5) |
| `sorting_check_disagreements.md` | Task 2, only if Task 1 is complete: the disagreements found (§5) |
| `sorting_check_progress.md` | Task 2: progress, written after every 25 lines checked (§5.4) |

The table is tab-separated, not Markdown, because the quotations it carries can contain the `|` character. In every
cell replace a tab or a line break with a single space. Write all files as UTF-8.

## 4. Task 1 — the survey

### 4.1 The list of files to survey

Open `C:\s\MS\reading_pass\research_ledger.md`. Find its section headed `## Coverage of the research files`. Its table
has the columns *Research file*, *Kind*, *Coverage*, *Batch heading at*. **Your list is every row of that table whose
Coverage cell reads `not yet covered`**, in the order the table gives them. (That table's *Kind* column is only
the file's extension; your own `kind` column, §4.4, is a different thing.) The section's own count line says how many
there are (on 2026-12-03 it read 555); check that your list has that many rows, and if not, write the difference at the
top of the progress file and go on with the rows you found. Take the list from there; do not rebuild it from the
folder. Each path in that table is relative to `C:\s\ms-antigravity`.

### 4.2 The identifiers you match against

In the same ledger file, the section headed `## Entries` has a table whose first column, *Identifier*, holds the
identifiers of everything the research proposes that the project has listed (163 of them on 2026-12-03, for example
`P-A0`, `L2-04b`, `NC-03`, `OD-3a`, `T12`). Collect that column as it stands. For each file you survey, record every
one of these identifiers that occurs in the file **as the exact string**, with the characters on both sides not a
letter, a digit or a hyphen. This is a string match, not a judgment that the file is about that entry; say nothing
more about it. Short identifiers such as `C1`, `S2` or `T3` will match by accident in some files; record them all the
same.

### 4.3 One row per file

`survey_table.tsv` starts with this header line, the columns in this order, separated by tabs:

`n	path	kind	papers	proposes_or_decides	basis_quote	ledger_identifiers	how_read	note`

| Column | What goes in it |
|---|---|
| `n` | the row's number in your list, from 1 |
| `path` | the path exactly as the ledger's table gives it, without the backticks |
| `kind` | one value from the fixed list in §4.4 |
| `papers` | the paper or papers the file concerns, as author(s), year and short title, separated by `; `; empty if none |
| `proposes_or_decides` | `yes`, `no` or `unclear`: does the file propose or decide something of its own (a method, a rule, a parameter, a choice, a plan), as opposed to only reporting what a paper says or what another file says? |
| `basis_quote` | one short quotation from the file, at most 25 words, in double quotes, that is your basis for the previous column, followed by ` @ line N` with the line where it starts; empty only if the file has no readable text |
| `ledger_identifiers` | the identifiers of §4.2 found in the file, separated by `, `, in the order they first occur; empty if none |
| `how_read` | `whole`, or `opening part to line N` |
| `note` | anything else a checker needs, in one short plain sentence; empty if nothing |

Every value in `kind`, `papers` and `proposes_or_decides` is your own judgment. You need not repeat that in every row;
§4.5 states it once for the whole table.

**How much to read.** Read the whole file when you can. If a file is too long to read whole, read at least its first
300 lines and every heading you can find, write `opening part to line N`, and give the line you stopped at. A file that
is not text (a binary, an image, a compressed archive) is not read: give it a row with `kind` as best its name and
extension allow, `how_read` as `not read: not text`, and list it in the closing section of the progress file.

### 4.4 The fixed list of kinds

Use one of these, word for word. Choose the one that best describes what the file mainly is.

1. `one-paper summary or extract` — the research's own summary of, or extract from, a single paper
2. `full text of a paper` — a paper's text, extracted or copied (for example a `.txt` of a whole article)
3. `cross-check of a paper` — a check of an earlier summary or extract against the paper itself
4. `audit or review of the research's own work` — a review of the research's methods, plans or files, by any author
5. `method or route specification` — a specification of a method, an algorithm, a building block or a route
6. `decision record` — a record of a decision taken, by the research's owner or its agents
7. `plan, handoff or status` — a plan, a handover note, a status or progress record
8. `index or register` — a list, map, index or register of other files or items
9. `superseded draft` — a file that says, or whose successor says, that it is replaced by another file
10. `duplicate of another file` — the same content as another file you have seen (name that file in `note`)
11. `data or tool` — data (tables, JSON, CSV, scores) or a script or program
12. `other` — none of the above; say in `note` what it is

### 4.5 The progress file

`survey_progress.md` is written (overwritten in full) after every 25 rows, and at the end. It holds:

1. one line: *"Every value in the survey table's columns kind, papers and proposes_or_decides is Codex's own judgment;
   none is established."*;
2. the model that wrote it, and the date and time;
3. the number of rows written so far, and the path of the last row written;
4. **how to resume:** a later Codex session reads this file and the table, and continues with the next file in the list
   after the last row written. It does not redo or change rows already written, except to finish a row that was cut
   off mid-line, which it replaces whole;
5. any difference found in §4.1's count;
6. **when the task is complete**, and only then: the line *"Task 1 complete"*; the count of rows per kind (all twelve
   kinds, zeros included); the count of rows per value of `proposes_or_decides`; and the list of files you could not
   read, each with the reason.

## 5. Task 2 — an independent check of the sorting done so far (only after Task 1 is complete)

### 5.1 What is checked

`C:\s\MS\reading_pass\research_sorting.md` holds seven batches (its headings `## Batch 1` to `## Batch 7`), which
together sort 145 of the 163 ledger entries, in about two hundred table lines. Each table line has the columns
*Identifier*, *Part*, *Path*, *Class*, *Destinations*, *Reason*, *Claim traced*. Check every table line of the seven
batches. If the file holds more batches by the time you run, check only the first seven.

Before checking a batch's lines, read the paragraphs under its heading: they say which files and which rows were
read for that batch (Batch 6, for example, takes some rows' dispositions from a second file it names, and Batch 1's
research side is a comparison file of the project's, not the research). Check each line against what its batch says
was read.

For each line, check two things:

1. **The research side.** Find the entry's research row: the ledger's `## Entries` table gives, in its column *Stated
   at*, the file and line where it is stated (for Batch 1, the file is
   `C:\s\MS\cowork_research_methods_comparison_l2_2026_12_02.md` and the row is the one starting `| T<n> |`; every
   other file named there is in `C:\s\ms-antigravity`). Read the row there, and the text around it as far as you need.
   Does it say what the line's *Reason* says it says?
2. **Our side.** The *Destinations* cell names statements of the project's specifications by identifier (for example
   `L2-S23`, `S-14`, `OQ-L2-13`, `L3-S14`, `DP-D`, or a section such as `FRAMEWORK.md §8.7`). Find each one with the
   script (§5.2) and read it. Does each statement exist, and does it say what the line's *Reason* says it says?

A line whose *Destinations* names no statement (for example only "measurement list" or "standing file §6") has only
its research side checked.

### 5.2 How to find a statement of ours

The project's five specification files are in `C:\s\MS`. The script indexes them. Run it from `C:\s\MS`:

```
python -B reading_pass\tools\gen_spec_index.py C:\s\MS search id:L2-S23
python -B reading_pass\tools\gen_spec_index.py C:\s\MS show cowork_derived_specification_l2_2026_10_10.md 998 1034
```

`search id:X` prints the file and line range of the statement whose identifier is X; `search WORD WORD` prints the
records containing every word; `show FILE START END` prints those lines. If `search id:X` finds nothing, try a plain
`search` on the identifier as a word, and search the five files for it by hand, before you call it missing. A section
such as `§8.7` is found by searching for its words.

### 5.3 What you write

`sorting_check_disagreements.md` lists **only the disagreements**. For each:

- the batch, the identifier and the part, as the line gives them;
- which side disagrees (research side, or our side, naming the statement);
- what the line says, quoted from the line;
- what the source says, quoted from the source with its file and line, at most 40 words;
- in one plain sentence, what the difference is.

Mark the whole file at the top: *"Every entry below is Codex's own judgment; none is established."* End it with the
number of lines checked, the number of disagreements, and the lines you could not check with the reason.

A line you agree with is not listed. Do not judge whether the sorting's class or destination is the *best* one; check
only whether the line's statements about the research row and about our statements are true of the text.

### 5.4 The progress file for Task 2

`sorting_check_progress.md` is overwritten after every 25 lines checked and at the end, with the same parts as §4.5
items 1 to 4 (its first line saying the same of the disagreements file), and at the end the line *"Task 2 complete"*.

## 6. Which model

The project's records say nothing about the four models available (Sol 6.2, Astra 6.2, Terra 6.1, Luna 6), so the
choice of model is the owner's. Write the model's name in both progress files.

## 7. When you finish

Write nothing outside the output folder, and do not report success for a task whose progress file does not carry its
"complete" line. Your last message names the four files and the two counts of completed rows or lines.

*Written 2026-12-03 by the Cowork session booted on handoff entry 1439 of the project in `C:\s\MS`.*
