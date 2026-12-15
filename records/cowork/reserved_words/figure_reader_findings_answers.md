# Answers to the fresh reader's findings on the *figure* inventory

The inventory: `figure_inventory_sorted.tsv` in this folder, written by `figure_inventory.py` and
`figure_inventory_sort.py` from the git objects of commit `70537e52715a3f0f95234c34bebb8a503518c493`.
The check: one fresh reader, 2026-12-14, given only the inventory, the eleven documents and the
question; its findings are `figure_reader_findings.md` in this folder. The step is the one ruled
2026-12-14, 21:32 (the rulings log): *figure* as the next word of the OI-229 cleanup, an inventory
by script, sorted by sense, checked by a fresh reader, then a surface.

**The kind of every finding** (the standing file §1 item 27): the inventory decides which rows a
later edit changes, and only the rows of the sense *number* are changed. A finding is of the first
kind when it moves a row into or out of that sense. **No finding does**: every one moves a row
between senses that are all left as written, or adds a row inside a file name, which no
documentation edit changes. So all are of the second kind; each is corrected below without another
reader.

| Finding | Upheld? | Kind, with its reason | Correction |
|---|---|---|---|
| §1: sixteen rows (F0106, F0117, F0283, F0286, F0287, F0315, F0497 to F0500, F0607, F0612, F0614, F0615, F0640, F0660) are a name or phrase the text discusses, not a use | Upheld: each quoted text shows a quoted phrase, a list of term names or a class label [checked: the rows' full lines in the .tsv] | Second: musical and word-named are both left as written | Moved to word-named |
| §2: the conventions entry sorts "a reported figure" word-named and "figuration" musical | Upheld | Second, for the same reason | F0032 and F0034 moved to word-named, so the entry's five rows are handled one way |
| §2: glossary headwords (ten rows) could be word-named | Not upheld: a headword uses the term it defines, in its musical sense; the conventions passages are different, because they name the word in order to rule on it | Second | None |
| §2: F0659, "the *root* and *figure* classes" | Not upheld: the reader reads it as a use, and so does the writer | Second | None |
| §2: eight element, event and file-name rows (F0225, F0302, F0306, F0521, F0533, F0535, F0546, F0570) | Upheld as a rule: a name is not a use, and the hyphen-joined file name was handled unlike the underscore-joined ones | Second: a name is never edited by this cleanup (Ruling 30 of `records/cowork/rulings/cowork_rulings_2026_08_09_fifth_stop.md`: code identifiers are a later decision) | A new sense, *name*, for these eight |
| §2: F0625's flag can be cleared | Upheld: line 2653 names the counts as counts of written label figures | Second | Note replaced |
| §3 (a): 18 occurrences missed, all inside underscore-joined file names (16 in `cowork_rulings_2026_11_03_l3_figured_bass_sitting.md`, 2 in `census_figures_2026_12_11.tsv`) | Upheld [checked: 708 at the git objects with the token not preceded by a letter, 690 with `\b`] | Second: file names are not edited; the two in the number sense are a file's name, not a use in the text | A second pass of `figure_inventory.py` adds them as F0691 to F0708, pre-sorted *name* (R-NAME), so the first 690 ids do not move |
| §3 (b): nothing counted twice | Confirmed | — | None |

Outside the question, recorded: *unfigured* (10 times) is the same musical word and is not in the
inventory's pattern; it is musical in every use the reader lists, so no row would change.

**After the corrections** (the sort script's output at that commit): 708 occurrences; musical 435,
number 211, word-named 27, name 26, publication 8, verb 1. The 211 number rows are the rows the
reader read and did not dispute.
