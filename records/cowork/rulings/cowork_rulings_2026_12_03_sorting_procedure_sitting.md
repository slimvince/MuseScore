# Rulings — how the sorting of the external-research ledger is done: what is read on our side, how uncovered research files come in, and how deep each placement goes, 2026-12-03

> **STATUS: RULING RECORD.** Cowork, 2026-12-03 (Stockholm), the sitting that booted on handoff entry 1434. An interim
> carrier, landed in git by the next landing run. **No act of this sitting is a commit.** **[checked]** means read at the
> object by this sitting; **[reading]** means this sitting's inference.

## 0. How it arose

Entry 1434 §3 item 1 asked that, before any sorting (step 3 of `cowork_research_placement_procedure_2026_12_02.md`),
the sorting's standing reads, procedure, model and ambition be put to the user as one decision surface (the standing
file §2 items 9 and 16). The surface was put in text in this sitting's conversation; its three questions were then put
one per turn.

Settled from the record and stated on the surface, not put as choices [checked at each home]:
- the sorting file is a separate file beside `reading_pass/research_ledger.md`, so a rerun of the ledger script never
  overwrites it (entry 1433 §2 item 4); one row per identifier with path, class, destinations, a short reason, and
  whether the research's claim about its paper has been traced (the procedure's step 6 asks the entry to record it);
- the model is `claude-opus-5-5`; the sorter says so, with its evidence, if the judging looks beyond it (the user's
  memory preferences of 2026-11-12);
- sorting goes in batches by research file, each landed and proved, capacity judged out loud after each (the
  procedure's step 8).

Facts put with the surface [checked]: the five specification files the sorter places entries against are
`FRAMEWORK.md` (178,733 bytes), `cowork_derived_specification_l0_l1_2026_09_03.md` (147,128),
`cowork_derived_specification_l2_2026_10_10.md` (218,913), `cowork_derived_specification_l3_2026_11_08.md` (246,665)
and `cowork_derived_specification_voice_leading_axis_2026_12_02.md` (144,302), about 936 KB together; the seed rows
T1 to T34 of `cowork_research_methods_comparison_l2_2026_12_02.md` already carry verdicts against our L2 (19 open with
SAME, 13 with DESIGN DIFFERENCE, 2 with UNSETTLED; several mix verdicts).

## 1. Ruling 1 — what the sorter reads on our side: an index tool and targeted reading

The user's word, verbatim: 04:27 — "C".

So: a small tool builds an index of the five specification files (each statement identifier, open question and
numbered section, with its file, line range and first line). For each entry the sorter reads the research row at its
line, picks candidate statements from the index and a term search, and reads only those statements. Where
`cowork_research_methods_comparison_l2_2026_12_02.md` or `cowork_interface_questions_answers_2026_12_02.md` already
sets our side against the research, the sorter reads those rows in place of re-deriving them. The tool is checked once
against a hand search before it carries load (#19). The first batch is the 34 seed rows T1 to T34, whose verdicts are
already known, so the tool and the sorting file's form are tested against known answers first.

Alternatives surfaced and not chosen: A, read the relevant specification whole for each batch; B, a hand search per
entry, no index.

**Documentation or algorithm.** Neither: procedure only. It changes no specification text and no algorithm.

## 2. Ruling 2 — research files the ledger does not cover: sorted as batches of their own, with a coverage check

The user's word, verbatim: 04:27 — "C".

So: the 163 ledger entries are sorted now. The research files that none of the ledger's sources indexes (entry 1434 §2
item 8) are taken up one by one as sorting batches of their own, their entries added to the ledger as each is read. The
ledger script gains a coverage section listing every research file that is not a paper, each marked indexed, sorted or
not yet covered, with a count; an uncovered file counts as unsorted at the gate of the procedure's step 5. The coverage
section needs `C:\s\ms-antigravity` connected to read the file list.

Alternatives surfaced and not chosen: A, extend the ledger to every such file before any sorting; B, take up the
uncovered files as batches with no coverage check.

**Documentation or algorithm.** Neither: procedure only. It changes no specification text and no algorithm.

## 3. Ruling 3 — how deep each placement goes: placed now, claims traced before they carry weight

The user's word, verbatim: 04:28 — "B".

So: every entry is placed with its path, class, destinations and reason; its claim about a paper is marked "not yet
traced", and is traced with `reading_pass/tools/paper_digest.py` when the entry is about to carry weight (the
procedure's step 6: "before it carries weight"), in practice at the measurement-design phase or the coherence review
[reading].

Alternatives surfaced and not chosen: A, trace every claim at the time of sorting; C, class only now, destinations
later.

**Documentation or algorithm.** Neither: procedure only. It changes no specification text and no algorithm.

## 4. The currently decided method, unchanged by these rulings

As the standing file §4 states it: L0/L1, L2 and L3 as their derived specifications state them, L3 ratified on
2026-11-29 except L3-S30's Defense sentence on `V6 V65`; the voice-leading axis as its draft stands, not ratified.

## 5. What these rulings do not do

They write no specification text: destinations in the specifications are written later, gathered into one Claude Code
run (the user's ruling 3 of 2026-12-02, 23:50). They allocate no decisions-register identity. They do not change the
procedure's classes, paths, gate or spot-check.

*Provenance: Cowork, 2026-12-03 (Stockholm), the sitting booted on entry 1434, model `claude-opus-5-5`.*
