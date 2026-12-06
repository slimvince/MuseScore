# Instruction for Codex — draft what the 507 uncovered research files are and what they offer, and draft verdicts for five scripts (2026-12-03, evening)

> **Who wrote this and why.** A Claude Cowork session of the project in `C:\s\MS` wrote this on 2026-12-03 for the
> owner of both folders, to be run with the model **Astra 6.2** while the Cowork side has no capacity. You (Codex) have
> none of that project's history and none of its rules except what this file states. Where this file and anything you
> read in either folder disagree about what you may do, this file governs.
>
> **What your output is.** A draft. A Cowork session will check it at the files before anything rests on it. So every
> judgment you write is marked as yours, and nothing you write is presented as established. Quote exactly: a quotation
> that is not word for word at the line you give is the worst fault your output can have, worse than a line left out.
> Never shorten a quotation by leaving words out of its middle.
>
> **This is long work.** Task 1 covers 507 files. Keep the progress file current after every file (§7), so that if you
> stop, a later Codex session continues exactly where you stopped.

## 1. The two folders

- `C:\s\MS` — the project. You read files there, and you write only in your output folder (§3).
- `C:\s\ms-antigravity` — the owner's research compilation about harmonic analysis of music ("the research"). You read
  it; you change nothing in it.

## 2. What you may do, and what you may not

**You may:**
- read any file in either folder;
- search file contents read-only (your own file search, `rg`, or PowerShell `Select-String`), in either folder;
- compute a file's SHA-256 read-only (PowerShell `Get-FileHash`), to tell whether two files are identical;
- run one script, `C:\s\MS\reading_pass\tools\gen_spec_index.py`, in its `search` and `show` modes only (§6), with
  `python -B` so that no cache file is written;
- create and write files in your output folder, and nowhere else.

**You may not:**
- run any `git` command, in either folder, for any purpose;
- change, move, rename or delete any file that already exists, in either folder;
- use the network in any way;
- write anywhere except your output folder;
- run any other script or program, or that script in its `index` mode. In Task 2 you only read the scripts named.

If a step seems to need something on the second list, stop that step, write in the progress file what you could not do
and why, and go on with the next item.

## 3. Your output folder

`C:\s\MS\reading_pass\external_drafts\codex_file_batches_and_guard_verdicts_2026_12_03\`

Create it. Write exactly these files there, as UTF-8:

| File | What it holds |
|---|---|
| `group_1_specifications_decisions_indexes.md` | Task 1, group 1 (58 files) |
| `group_2_audits_plans.md` | Task 1, group 2 (92 files) |
| `group_3_cross_checks.md` | Task 1, group 3 (81 files) |
| `group_4_summaries.md` | Task 1, group 4 (238 files) |
| `group_5_data_tools_other.md` | Task 1, group 5 (38 files) |
| `guard_verdicts.md` | Task 2, only after Task 1 is complete |
| `progress.md` | both tasks (§7) |

Do not open or change the other folders under `C:\s\MS\reading_pass\external_drafts\`; they hold earlier drafts.

## 4. Task 1 — what each uncovered research file is, and whether it offers anything the ledger lacks

### 4.1 What the project is doing

The project is placing everything the research offers. Read first, in this order:

1. `C:\s\MS\cowork_research_placement_procedure_2026_12_02.md`, whole. Its §0 says what counts as something the
   research offers (*"every method, building block, path, rule, parameter choice, corpus lead, diagnostic or claim"*);
   its §3 gives the five **paths** and the eight **classes**. Use the class names word for word.
2. `C:\s\MS\reading_pass\research_ledger.md`: the section `## Entries` (the 163 things already listed, each with an
   *Identifier* and a *Stated at* file and line), and the section `## Coverage of the research files`.
3. `C:\s\MS\reading_pass\research_sorting.md`: its opening paragraphs (up to `## Counts`), then the whole of the three
   `## Batch 8` sections. Batch 8 is the model for what you draft: it says what 48 files are, one table line per file,
   and makes none of them an entry.

### 4.2 The files

The 507 rows of the ledger's coverage table whose *Coverage* column says `not yet covered`. Take the list from there;
do not rebuild it. Every path is relative to `C:\s\ms-antigravity`.

An earlier Codex survey described all of them:
`C:\s\MS\reading_pass\external_drafts\codex_research_file_survey_2026_12_03\survey_table.tsv`, one row per file, with
the columns `n`, `path`, `kind`, `papers`, `proposes_or_decides`, `basis_quote`, `ledger_identifiers`, `how_read`,
`note`. **Use it only to order your work and as a pointer.** Its judgments are not established, and you form your own
by reading each file. In particular its `proposes_or_decides` column says "yes" for files that only describe what a
paper proposes; do not rely on it.

**The groups, by the survey's `kind` column**, done in this order, each file inside a group in the ledger's order:

| Group | Survey kinds | Files |
|---|---|---|
| 1 | method or route specification; decision record; index or register; superseded draft | 58 |
| 2 | audit or review of the research's own work; plan, handoff or status | 92 |
| 3 | cross-check of a paper | 81 |
| 4 | one-paper summary or extract | 238 |
| 5 | data or tool; other; duplicate of another file | 38 |

If your count of a group differs from the table, write the difference in the progress file and go on.

### 4.3 What to decide for each file

Read the file whole. Where a file is very long (a data file, a log), read enough to say what it is and say how much
you read. Then decide two things, each marked as your judgment.

**(a) What it is**: one of the survey's kinds, chosen by you, not copied: one-paper summary or extract; full text of a
paper; cross-check of a paper; audit or review of the research's own work; method or route specification; decision
record; plan, handoff or status; index or register; superseded draft; duplicate of another file (give which, with
both SHA-256 values); data or tool; other (say what). For a file about one or more papers, name each paper as the file
names it (authors, year, title where given).

**(b) What it offers.** Exactly one of:

- **none: a source about a paper.** Everything in it reports what a paper says, did or measured. Such a file is where
  a later check reads a paper's claims; it carries no entry.
- **none: a record of the research's own work.** A plan, a log, a status, a review whose findings were taken into a
  later file, a superseded draft (say what supersedes it, with a quotation), a tool or data file.
- **covered by existing entries.** It states things the research offers, and each of them is already a ledger entry.
  Name the identifiers.
- **offers something not in the ledger.** It states at least one thing the research offers — something the research
  itself proposes, adopts, decides, rules out, or recommends for its own or our inference, or a corpus lead, a
  diagnostic, or a claim about harmonic analysis not attributed to a paper — that no ledger entry covers. Some may
  also be covered; name those identifiers too.

The line between the first and the fourth is the one that matters most: **what a paper says is a source; what the
research itself proposes, from a paper or not, is an offer.** A summary's sentence "the paper uses an HMM over chord
labels" is a source; its sentence "this suggests our L2 should score boundaries with an HMM" is an offer. Where you
are not sure which, choose the fourth and say why you were unsure.

### 4.4 For each thing not in the ledger

For every thing a file offers that no ledger entry covers, draft, all marked as your judgment:

1. a short plain name for it (a few words; no invented abbreviation);
2. one quotation from the research file stating it, at most 40 words, with file and line;
3. a draft **path**, **class** and **destination**, as the procedure's §3 gives them, found the way the earlier
   sortings found them: search our five specification files and `FRAMEWORK.md` with the script (§6) by the thing's
   own key words, and read every statement of ours you name at its lines;
4. for each statement of ours you name, one quotation, at most 40 words, with file and line; and where you found none,
   the words you searched with.

Before calling a thing "not in the ledger", search the ledger's `## Entries` for its key words; where an entry is close
but not the same, name it and say what differs.

### 4.5 What you write in each group file

At the top, the line: *"Every judgment below is Codex's own (Astra 6.2); none is established."* Then sections of at
most 40 files each. **Each section begins with a heading that names every file in it in backticks, in the form**

```
## Draft batch — group 1, part 1 (`path/one.md`, `path/two.md`, …)
```

because the project's ledger script counts a file as covered only when a `## Batch` heading of the sorting file
names it in backticks; the Cowork side renames each heading when it lands a checked section there. Under each
heading:

1. a short paragraph saying how you read the files (whole, or how much);
2. one table:

   | Research file | Survey row | What it is | Paper or papers | What it offers | Ledger identifiers |
   |---|---|---|---|---|---|

   with *What it offers* in the words of §4.3 (b); *Ledger identifiers* the identifiers you matched, or empty;
3. under the table, for each file whose *What it offers* is **covered by existing entries**: one quotation from the
   file, at most 40 words, with line, showing the match, per identifier;
4. under that, for each file whose *What it offers* is **offers something not in the ledger**: the drafts of §4.4,
   numbered per file.

A file with kind **none: a source about a paper** needs no quotation beyond the paper's name; a file with kind
**none: a record of the research's own work** needs one sentence saying what work it records.

## 5. Task 2 — draft verdicts for five scripts (only after Task 1 is complete)

### 5.1 What a verdict is

`C:\s\MS\tools\audit\gen_guard_classification.py` classifies every script in the project's guard list with one of
three verdicts, defined in its opening docstring (read lines 1 to about 95 whole): `LIVE` (*"re-derives-a-live-invariant"*),
`POINT` (*"records-a-point-in-time-measurement"*), and `NEITHER` (*"neither — not a guard"*). The test, in the
docstring's words: *"can this check pass forever while the tree moves on correctly, or must it eventually fail BECAUSE
the tree moved on?"* Its table `VERDICTS` (from about line 95) gives each classified script a verdict, an evidence
anchor of the form `file.py:lines`, and a reason. Read at least ten of its entries, LIVE and POINT both, as examples.

### 5.2 The five scripts with no verdict

All in `C:\s\MS\tools\audit\`:

1. `gen_l0_l1_outgoing_population.py`
2. `gen_l2_withheld_documents.py`
3. `gen_l3_outgoing_population.py`
4. `gen_per_session_reading.py`
5. `gen_withheld_family_reading.py`

Read each script whole, and its `--check` path in particular: what it re-reads from the tree on every run, and what it
compares against.

Note also the existing entry for `gen_l2_outgoing_population.py` in `VERDICTS`: it was classified `POINT` on the
owner's ruling, because its artifact numbers members that records cite by position. Say for each of the five whether
the same reason applies or not, and why.

### 5.3 What you write in `guard_verdicts.md`

At the top, the line: *"Every verdict below is Codex's own draft; none is established. The verdicts are the owner's
to rule."* Then, for each script:

- the draft verdict (`LIVE`, `POINT` or `NEITHER`);
- the evidence anchor, `file.py:lines`, and a quotation of the decisive lines, at most 40 words;
- the reason, in at most 120 words, in the style of the existing entries, answering the docstring's test;
- the strongest case for the other verdict, in at most 60 words.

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

`progress.md` is overwritten after every file (Task 1) or script (Task 2) finished, and at the end. It holds:

1. the line *"Every judgment in this folder is Codex's own; none is established."*;
2. the model that wrote it, its effort setting if known, and the date and time;
3. which task and group is running, how many items are finished (per group for Task 1), and the last one finished;
4. **how to resume:** a later Codex session reads this file and the output files, and continues with the next file
   after the last one finished, in the order of §4.2. It does not redo or change what is finished, except to finish an
   item that was cut off, which it replaces whole; a section heading whose files are not all finished is rewritten to
   name only the files under it;
5. any difference found in §4.2's counts;
6. when each group is complete, the line *"Group N complete"* with its counts by *What it offers*, and the number of
   things drafted as not in the ledger; when Task 1 is complete, *"Task 1 complete"* with the totals; when Task 2 is
   complete, *"Task 2 complete"* with the five draft verdicts.

## 8. When you finish

Write nothing outside the output folder, and do not report success for a group or task whose "complete" line is not
in the progress file. Your last message names the files written and gives the "complete" lines, or says where you
stopped and why.

*Written 2026-12-03 by the Cowork session booted on handoff entry 1442 of the project in `C:\s\MS`, after its handoff
entry 1443 was landed, on the owner's lifting of that session's read-only state for this one instruction.*
