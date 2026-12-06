# Instruction for Codex — review the drafted sorting lines, gather the sources for five corrections, and list the readers of six files (2026-12-03)

> **Who wrote this and why.** A Claude Cowork session of the project in `C:\s\MS` wrote this on 2026-12-03 for the
> owner of both folders, to be run with the model **Astra 6.2** while the Cowork side has no capacity. You (Codex) have
> none of that project's history and none of its rules except what this file states. Where this file and anything you
> read in either folder disagree about what you may do, this file governs.
>
> **What your output is.** A draft. A Cowork session will check every line of it at the files before anything rests on
> it. So every judgment you write is marked as yours, and nothing you write is presented as established. Quote exactly:
> a quotation that is not word for word at the line you give is the worst fault your output can have, worse than a line
> left out. Never shorten a quotation by leaving words out of its middle.

## 1. The two folders

- `C:\s\MS` — the project. You read files there, and you write only in your output folder (§3).
- `C:\s\ms-antigravity` — the owner's research compilation about harmonic analysis of music. You read it; you change
  nothing in it.

## 2. What you may do, and what you may not

**You may:**
- read any file in either folder;
- search file contents read-only (your own file search, `rg`, or PowerShell `Select-String`), in either folder;
- run one script, `C:\s\MS\reading_pass\tools\gen_spec_index.py`, in its `search` and `show` modes only (§7), with
  `python -B` so that no cache file is written;
- create and write files in your output folder, and nowhere else.

**You may not:**
- run any `git` command, in either folder, for any purpose;
- change, move, rename or delete any file that already exists, in either folder;
- use the network in any way;
- write anywhere except your output folder;
- run any script or program other than the searches above and the one script named, or that script in its `index`
  mode. In particular you do not run any file under `C:\s\MS\tools\`: in Task 3 you only read them.

If a step seems to need something on the second list, stop that step, write in the progress file what you could not do
and why, and go on with the next item.

## 3. Your output folder

`C:\s\MS\reading_pass\external_drafts\codex_review_and_sources_2026_12_03\`

Create it. Write exactly these files there, as UTF-8:

| File | What it holds |
|---|---|
| `review.md` | Task 1 (§4) |
| `five_corrections_sources.md` | Task 2 (§5), only after Task 1 is complete |
| `readers_of_six_files.md` | Task 3 (§6), only after Task 2 is complete |
| `progress.md` | all three tasks: progress, written after every item finished, and the closing counts (§8) |

## 4. Task 1 — an independent review of two drafts written by another model

### 4.1 What is reviewed

An earlier Codex session, run with the model Sol 6.2, wrote two drafts in
`C:\s\MS\reading_pass\external_drafts\codex_sorting_drafts_2026_12_03\`. Its instruction is
`C:\s\MS\reading_pass\external_drafts\codex_instruction_sorting_drafts_2026_12_03.md`; read it whole first, because it
says what the drafts were meant to be. Then:

- `draft_batches.md`: 26 table lines sorting 18 research entries (Batches A, B and C), each with its evidence;
- `draft_corrections.md`: 14 proposed new *Reason* cells for lines of `C:\s\MS\reading_pass\research_sorting.md`.

Every quotation in both drafts has already been checked word for word at its line by the Cowork side, and all hold.
**Do not re-check quotations.** What has not been checked is the **judgment**: whether each line's class, path,
destinations and reason are right, given the sources.

### 4.2 How to review a line of `draft_batches.md`

For each table line (entry and part):

1. Read the research entry at its source in full: the row named in `C:\s\MS\reading_pass\research_ledger.md`,
   section `## Entries`, at its *Stated at* file and line, and the whole file where the instruction told the drafter to
   read it whole.
2. **Before reading the drafter's reason**, write down for yourself which class and which of our statements you would
   choose, using `C:\s\MS\cowork_research_placement_procedure_2026_12_02.md` §3 for the classes and paths, and the
   script (§7) to find our statements. Read every statement of ours you consider, at its lines, including the
   statements the drafter named.
3. Then compare with the drafter's line and give one verdict:
   - **agree** — class, path, destinations and reason all hold;
   - **disagree on class**, **disagree on destinations**, **disagree on path**, or **disagree on reason** — say
     which; more than one may apply;
   - **the reason claims more than its source says** — the reason states something wider or stronger than the
     quotations support (for example *only*, *never*, *all*, *already*, *the same*) — name the word.

### 4.3 How to review a line of `draft_corrections.md`

Each proposed cell was meant to change the current *Reason* cell as little as possible, so that it carries a
qualifier or condition the current wording dropped. Which qualifier was dropped is stated, line by line, in
`C:\s\MS\reading_pass\codex_research_file_survey_check_2026_12_03.md` §3, the paragraph that begins
*"Holds, a qualifier or condition dropped"*. For each of the 14 lines, read that statement of the dropped qualifier, the
current cell (in `research_sorting.md`), the source passage, and the proposed cell, and give one verdict:

- **agree** — the proposed cell carries the dropped qualifier, changes nothing else that it need not change, and adds
  nothing the source does not say;
- **does not carry the qualifier** — say what is still missing;
- **adds something** — quote the added words and say why the source does not support them;
- **class or destinations would also have to change** — the drafter said this applies to none of the 14; say so where
  you think it does, with the reason.

### 4.4 What you write in `review.md`

At the top, the line: *"Every verdict below is Codex's own judgment, made by Astra 6.2 on drafts written by Sol 6.2;
none is established."* Then two sections, `## Batches` and `## Corrections`. For each line reviewed:

- the batch, identifier and part;
- the verdict, in the words of §4.2 or §4.3;
- for **agree**: one sentence saying what you checked;
- for **every other verdict**: what you would write instead (the class, the destinations, or the reason cell), and
  the evidence for it: one or more quotations, each at most 40 words, each with file and line, from the research
  file or from our statement — whichever decides it.

End with a count of verdicts by kind for each section.

## 5. Task 2 — the sources for five corrections, gathered, not decided (only after Task 1 is complete)

### 5.1 Which lines

The same check file, `C:\s\MS\reading_pass\codex_research_file_survey_check_2026_12_03.md` §3, the paragraph that
begins *"Holds, and changes what the line says or where it points (5)"*, names five lines of `research_sorting.md`:
**T27 (b)**, **T30 (b)**, **NC-04 (b)**, **T19**, **T3 (b)**. For each it says what is wrong and names the passages that
show it. **You do not decide these.** You gather every passage a decision needs, so that the Cowork side can decide by
reading your file and the lines it points to.

### 5.2 What to gather, for each of the five

1. The line of `research_sorting.md`, quoted whole, word for word, with its line number.
2. The research row it sorts: the row in `research_ledger.md` and the research file and line its *Stated at* column
   gives, quoted (at most 60 words) with file and line.
3. **Every passage the check file names for that line**, each found at its object and quoted (at most 60 words) with
   file and line. As a guide to where they are (find each by its words, which may run across two lines; line numbers in these notes are not
   promised):
   - **T27 (b):** OQ-L2-9 and the text beside it saying it is answered, in
     `C:\s\MS\cowork_derived_specification_l2_2026_10_10.md`.
   - **T30 (b):** L2-S43 and the declared tie order beside it ("fewer spans first …") in the same L2 file; D-565 —
     its row in `C:\s\MS\DECISIONS.md` and its full entry in the group file `C:\s\MS\decisions\group_<letter>.md`
     linked from the section heading above that row.
   - **NC-04 (b):** L2-S38 in the L2 file and L3-S14 in `C:\s\MS\cowork_derived_specification_l3_2026_11_08.md`:
     each statement's Defense (the sentence with "only on public-domain, CC0 and CC-BY music") **and each statement's
     Falsifier**; D-292, its row in `DECISIONS.md` and its full entry in the group file linked from
     the section heading above that row.
   - **T19:** `C:\s\MS\FRAMEWORK.md` §3.3, the sentence with "any preset a user may have chosen", and the paragraph
     it stands in; and L2-S31, which the line currently names.
   - **T3 (b):** L2-S10 in the L2 file and, beside it, the ruling of 2026-10-07 that declined "Alternative C (a
     weighed-spelling cost …)"; OQ-L2-1, which the line currently names. If the text beside L2-S10 names a ruling
     record under `C:\s\MS\records\cowork\rulings\`, quote the passage in that record that declines Alternative C.
4. Any other passage of ours that you find bears on the line's class or destination, quoted the same way, marked
   *"found by Codex, not named by the check"*.
5. One paragraph, marked *"Codex's reading, not a decision"*: what the passages show about the current line — what it
   says that the passages contradict, and what it leaves out. Do **not** choose a class or a destination, and do not
   draft a new line.

### 5.3 What you write in `five_corrections_sources.md`

At the top, the line: *"Every passage below was gathered by Codex; every reading is Codex's own; nothing is
decided."* Then one section per line, in the order above, with items 1 to 5.

## 6. Task 3 — which tools read six files (only after Task 2 is complete)

### 6.1 The six files

These six files, all in `C:\s\MS\tools\audit\`, were rewritten on 2026-12-02 by the project's tools:

| File | Written by |
|---|---|
| `specification_document_set.json` | `gen_specification_document_set.py` |
| `l0_l1_outgoing_population.json` | `gen_l0_l1_outgoing_population.py` |
| `l3_outgoing_population.json` | `gen_l3_outgoing_population.py` |
| `session_start_read_size.json` | `gen_session_start_read_size.py` |
| `defense_share.json` | `gen_defense_share.py` |
| `per_session_reading.json` | `gen_per_session_reading.py` |

One reader is already known: `C:\s\MS\tools\audit\gen_period_stratum_split.py` reads
`specification_document_set.json` and records its SHA-256 (a hash of the file's bytes), so a rewrite of that file makes
its `--check` fail. The project needs to know **every** reader of each of the six, so that the next run that rewrites
them also re-runs what they make out of date.

### 6.2 How to search

Search every file under `C:\s\MS\tools\` (all subfolders; `.py` files first, then any other text file), read-only:

1. for each of the six file names, with and without `.json`, and with the folder written as `tools/audit/` and as
   `tools\audit\`;
2. for each of the six generator scripts' module names without `.py` (for example `gen_defense_share`), to find any
   script that **imports** a generator and so computes the same measurement itself;
3. for a name built from parts at run time (for example `"defense_share" + ".json"`, or a path joined from a constant):
   search for the shorter stems (`document_set`, `outgoing_population`, `read_size`, `defense_share`,
   `per_session_reading`) as well.

Skip the six writers themselves for the file each one writes, but **do** list a writer that reads one of the other
five (for example, the two outgoing-population scripts read `specification_document_set.json`).

For every hit, open the file and read the code around it until you can say what the script does with the file.

### 6.3 What you write in `readers_of_six_files.md`

At the top, the line: *"Every finding below is Codex's own reading of the code; none is established, and no script was
run."* Then one table:

| Reading script | File it reads | How it reads it | What it does with it | Is it a guard? | Evidence |
|---|---|---|---|---|---|

- *How it reads it*: by literal path, by a constant (name the constant), by a built path, or by importing the
  generator.
- *What it does with it*: one of **records its hash**, **copies values into its own output**, **compares against its
  own output**, **selects a population by it**, **imports the generator's measurement**, or **other** (say what).
- *Is it a guard?*: whether `C:\s\MS\tools\audit\gen_guard_state.py` runs this script. Search `gen_guard_state.py` for
  the script's name and say **yes** (with file and line) or **not found**.
- *Evidence*: one quotation of the code line that names the file or the import, at most 40 words, with file and line.

Under the table: a list of every hit you set aside as **not a reader** (a comment, a docstring, a printed message, a
file in a list of documents that is never opened), each with file, line and one line saying why. Then the search terms
you used, so the search can be repeated.

## 7. How to find a statement of ours

Run from `C:\s\MS`:

```
python -B reading_pass\tools\gen_spec_index.py C:\s\MS search id:L2-S23
python -B reading_pass\tools\gen_spec_index.py C:\s\MS search voice exchange
python -B reading_pass\tools\gen_spec_index.py C:\s\MS show cowork_derived_specification_l2_2026_10_10.md 998 1034
```

`search id:X` prints the file and line range of the statement whose identifier is X; `search WORD WORD` prints the
records containing every word; `show FILE START END` prints those lines. If `search id:X` finds nothing, try a plain
`search` on the identifier as a word before calling it missing.

## 8. The progress file

`progress.md` is overwritten after every item finished, and at the end. It holds:

1. the line *"Every judgment in this folder is Codex's own; none is established."*;
2. the model that wrote it, its effort setting if known, and the date and time;
3. which task is running, how many items are finished, and the last one finished (Task 1: 26 batch lines and 14
   corrections; Task 2: 5 lines; Task 3: 6 files);
4. **how to resume:** a later Codex session reads this file and the output files, and continues with the next item
   after the last one finished. It does not redo or change what is finished, except to finish an item that was cut
   off, which it replaces whole;
5. when each task is complete, the line *"Task N complete"*, with: for Task 1, the verdict counts by kind for each
   section; for Task 2, the number of lines gathered; for Task 3, the number of readers found and the number of hits
   set aside.

## 9. When you finish

Write nothing outside the output folder, and do not report success for a task whose progress file does not carry its
"complete" line. Your last message names the four files and gives the three "complete" lines, or says where you
stopped and why.

*Written 2026-12-03 by the Cowork session booted on handoff entry 1442 of the project in `C:\s\MS`.*
