# Brief for the taggers of the caller units outside the module, 2026-12-16

> Written 2026-12-16 by the Cowork session started 11:30 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, for acts 3 and 4 of `records/cc/instructions/cc_instruction_audit_portion1_run_2026_12_16.md`,
> under the ruling of 2026-12-16, 11:17, question 3 (A): the caller units outside the module are tagged by unit, under
> the unit taggers' brief, with a second tagger's sample. Each tagger is a fresh session given this file and a list of
> units, and nothing else.

## 1. What you are doing, and what you read

You tag units of code, as `records/cowork/audit_calls/unit_tagger_brief_2026_12_16.md` (the *unit brief*) says. Read
the unit brief whole with the Read tool, and through it sections 2, 3 and 4 of
`records/cowork/audit_sizing/tagger_brief_2026_12_16.md` (the *sizing brief*), as the unit brief directs. Both apply to
you as written, with the changes below; where this brief and the unit brief differ, this brief holds.

## 2. The changes

- **Your units** are the lines of `tools/audit/specaudit/outside_units.tsv` that your task lists, by the identifier in
  its `unit` column. They lie outside `src/composing/`. Each line gives the unit's kind, its file, its name, a first
  and a last line, and how often it names the analysis module (`specific`, `qualified`, `ambiguous`) and its rows
  (`branches`, `literals`).
- **Under `tools/audit/specaudit/` you open only `outside_units.tsv`.** The unit brief's three files there, and the
  sizing brief's bullet on `specaudit_functions.csv` and `specaudit_crosslayer.csv`, do not apply to you: you do not
  open those files, and you read each unit's own code instead. Every other file there stays barred.
- **Under `records/`** you open only the unit brief, the sizing brief and this brief.
- **The kinds of unit.** A unit whose identifier begins `F:` is a function: read its lines, `first_line` to
  `last_line`. A unit whose identifier begins `S:` is the file's scope: the lines of the file that no function body
  holds (include lines, declarations at namespace scope, constants and branches at file scope, and in a header its
  class declarations without any member function's body written inside them). Every function body of the file stays
  out of it, whether or not that function is one of your units; a member function whose body is written inside a
  class is a function, not scope. A function's lines begin at the line of its name; a return type or template line
  above that line is scope. The unit's `first_line` and `last_line` only bound the lines where the scan found a name
  of the module, ambiguous ones included, and you read the file's scope as a whole. Start each file as the sizing brief's section 3 says (its first 60 lines), then go unit by
  unit.
- **Every Grep has its path set** to `src/`, or a folder or file under it, with the glob `*.{cpp,h}`, as the unit
  brief says; or to `tools/audit/specaudit/outside_units.tsv`.
- **What you write** is as the unit brief's section 4 says, one line per unit your task lists, its identifier exactly
  as `outside_units.tsv` gives it.
