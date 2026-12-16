# Brief for the unit taggers of the code audit, 2026-12-16

> Written 2026-12-16 by the Cowork session started 09:08 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, for acts 5 and 6 of `records/cc/instructions/cc_instruction_audit_calls_and_units_run_2026_12_16.md`,
> under the ruling of 2026-12-16, 09:05, question 5 (B): units of some of the module's files are tagged by layer,
> under the brief the sizing run's taggers used, with a second tagger's sample. Each tagger is a fresh session given
> this file and a list of files or units, and nothing else.

## 1. What you are doing

Each file of your list has been cut into **units**: each function, each type declared in a header, and the rest of the
file's scope (everything outside those: its include lines, namespace-scope declarations, file-scope constants and
branches, and types declared outside a header). You give each unit **one tag**, with a reason, by reading its code
against the layer charters of `FRAMEWORK.md`. Your table sizes a later audit of the code and becomes that audit's
input. So it says **what the code is**, never what may be wrong with it.

## 2. What you read, and what you do not open

Read `records/cowork/audit_sizing/tagger_brief_2026_12_16.md`, its sections 2, 3 and 4 only. They give the lines of
`FRAMEWORK.md` you read, how you read code, and the tags; they apply to you as written, with the five changes below.
Its section 5 (the status) and section 6 (what you write) do not apply to you; this brief's section 4 replaces them.
You do not need the roadmap lines it names.

The changes:
- **Under `tools/audit/specaudit/` you open only** `units.tsv`, `specaudit_functions.csv` and
  `specaudit_crosslayer.csv`. Every other file there is barred to you.
- **Under `records/`** you open only that brief and this one. You do not open `tools/audit/specaudit_units.py`.
- **Tag a unit, not a file.** Where that brief says *"file"*, read *"unit"*, except in its section 3's first sentence,
  which tells you how to start on a file.
- **Its section 3's sentence *"Read function bodies only where those do not decide"* is replaced** by this brief's
  section 3: you read each unit's lines.
- **Every Grep has its path set**: to `src/`, or a folder or file under it, with the glob `*.{cpp,h}` so that it reads
  code only (as that brief allows, for example to see who calls a function); or to one of the three files of
  `tools/audit/specaudit/` named above. Never a Grep without a path, at the repository's root, or anywhere else: such
  a search prints lines of files you may not open, and it counts as opening them.

Every bar of that brief's section 2 stands: you open none of the files it lists there.

## 3. Your units, and how you read each one

Your units are the lines of `tools/audit/specaudit/units.tsv` whose `file` column is one of your files (the Grep tool,
with the file's path as the pattern). If your task lists units instead of files, your units are exactly those, and
you tag only them; start on each unit's file as below all the same. Each line gives the unit's identifier (the `unit`
column), its kind, its name, the
first and last line its rows lie on, and its rows per kind.

- **A function** (`kind` `function`, identifier beginning `F:`): read its lines, `first_line` to `last_line`.
- **A type** (`kind` `type`, identifier beginning `T:`): read the type's declaration in the header (its fields and
  member declarations lie between `first_line` and `last_line`). Tag it by the layer whose published facts the type
  carries, or whose computation it serves.
- **The file's scope** (`kind` `file-scope`, identifier beginning `S:`): everything of the file outside its
  functions and its header types (include lines, namespace-scope declarations, file-scope constants and branches, and
  in a `.cpp` file its types). Tag it by what they serve in this file.

Start each file as that brief's section 3 says (its first 60 lines), then go unit by unit.

**One tag per unit.** Use `mixed` only when the unit's own code answers two or more charters, and name them in the
*charters* column (two or more of `L0`, `L1`, `L2`, `L3`, `voice-leading`, `measurement`, `write-back`, `outside`,
separated by commas). Tag what the unit's code is.

## 4. What you write

One tab-separated file at the path your task gives, in UTF-8, its first line exactly:

```
unit	tag	charters	reason
```

then one line per unit of your files, each with four fields separated by single tabs: the unit's identifier exactly
as `units.tsv` gives it; the tag; the charters (empty unless the tag is `mixed`); the reason. The reason is one line,
at most 300 characters, in plain words: the charter it rests on (for example *"L1 Publishes: the slices"*) and the
code's evidence (function, type, field or include names). It never names a suspicion, a defect, a numbered row, a test
result, or a judgment of quality. No tab inside a field. Every unit of yours gets exactly one line.

Write nothing else, and edit no file of the repository. The self-check that `CLAUDE.md` asks after a coding exercise is
not yours: you make no coding exercise, and you read no file this brief does not name.
