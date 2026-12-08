# Rulings log: every ruling of the user's, one dated entry each, appended in order

> **What this file is.** From 2026-12-08 the user's rulings are recorded here, one dated entry per ruling, instead of
> one ruling-record file per sitting (R4 of the working-method redesign, ruled under Ruling 1 "B" of
> `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`). The per-sitting ruling
> records written before this file stay where they are and are cited as before. **No algorithm is defined, decided or
> changed by this header.**
>
> **How it is kept.** Append only: a new entry goes at the end, and an earlier entry is never edited. A correction is a
> new entry that names the entry it corrects. Git keeps the file's history.
>
> **The form of an entry.** A heading of the form *"## 2026-12-09, 10:15: the subject in plain words"*; then the
> question as it was put, or the surface it was put on; **the user's words**, verbatim, in italics; **what is ruled**,
> in plain words; **algorithm:** whether the ruling only files or amends documentation, or also changes the algorithm
> as the specification defines it; and a paragraph opening *Provenance:* (in italics, as the per-sitting records write
> it) that names the surface or document ruled from and, for a generated document, the commit it was ruled at, written
> as the words "at commit" followed by the hash in backticks. That paragraph is where
> `tools/audit/gen_evidence_pin_membership.py` reads what a ruling was taken from, as it does in the per-sitting
> records; it does not read a quoted block that stands below a heading.

## Entries

## 2026-12-08, 22:23: R5, how the files Cowork writes get into git

The question, put in plain text after the surface and the benefits and drawbacks had been given: Option 1, Claude Code
does all the git work and commits and pushes at the end of every step; or Option 2, Cowork may run `git add` and
`git commit` on the files it wrote, which needs the user's delete permission for `C:\s\MS` and skips the guard pass.
Cowork recommended Option 1.

**The user's words:** *"ok, go with your recommendation"*

**What is ruled:** Option 1. Claude Code keeps every git act, committing and pushing at the end of every step; Cowork
gets no device-shell git act and no delete permission. Files Cowork writes are landed by the next Claude Code run's
first act, as before.

**Algorithm:** none. This files and amends working-method documentation only.

*Provenance:* R5 of `ratification_surfaces/cowork_working_method_redesign_surface_2026_12_08.md` (a hand-written
surface, not a generated one), under Ruling 1 "B" of
`records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`.
