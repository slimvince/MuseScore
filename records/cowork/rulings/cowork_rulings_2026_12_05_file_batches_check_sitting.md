# Rulings — how the third and fourth Codex outputs are checked and landed in the sorting, 2026-12-05

> **STATUS: RULING RECORD.** Cowork, 2026-12-05 (Stockholm), the sitting that booted on handoff entry 1447. An interim
> carrier, landed in git by the next landing run. **No act of this sitting is a commit.** **[checked]** means read at the
> object by this sitting; **[reading]** means this sitting's inference.

## 0. How it arose

Entry 1447 §3 item 1 named the next step: the sections of Codex's third output (Sol 6.2's drafts for the 507 research
files no ledger source covers, `reading_pass/external_drafts/codex_file_batches_and_guard_verdicts_2026_12_03/`) and
fourth output (Astra 6.2's review and its list of 219 distinct new items,
`reading_pass/external_drafts/codex_review_new_items_and_paper_passages_2026_12_04/`) checked at their files and landed.
It is a different kind of work from the sitting before, so under ruling 5 of 2026-11-27 and the user's rule of
2026-12-02 on optimizing each change of task (the standing file §2 items 9 and 16), its procedure was put to the user
as a decision surface, in text, before the choice question, which was put in a later turn.

Facts put with the surface [checked, on staged copies]: the 507 files hold about 3.2 MB; Sol's verdicts were 135 "a
source about a paper" (about 193 KB, no second review), 121 "a record of the research's own work" (about 1.49 MB; Astra
reviewed the 84 in groups 1 and 2: 75 agree, 9 hide an offer), 71 "covered by existing entries" (about 125 KB; Astra:
104 matches, 78 hold, 26 do not), 180 "offers something not in the ledger" (about 1.44 MB, merged by Astra into 219
distinct items). Astra's draft classes for the 219, counted from each item's placement line: 103 Measurement input, 88
Alternative path or building block, 11 Our current method rules otherwise, 5 Confirmation, 5 New question, 4 Candidate
answer, 3 Outside our layers. One of the 507, `SPEC_PROPOSAL_L2_Joint_Engine.md`, was already covered by Batch 11.

Settled from the record and stated on the surface, not put as choices:
- **How a new item enters the ledger** (the question entry 1443 §5 item 3 left to the sitting that lands the first new
  item). Ruling 2 of `records/cowork/rulings/cowork_rulings_2026_12_03_sorting_procedure_sitting.md` says a file batch's
  entries are "added to the ledger as each is read"; the ledger script's header says its table is never edited by hand;
  the placement procedure's step 2 lets the sitting that builds the ledger set its form. So a new item is a row of a
  table headed `| New item |` in its `## Batch` section of `reading_pass/research_sorting.md`, giving its identifier,
  research file and line, and placement, and `reading_pass/tools/gen_research_ledger.py` reads those rows as its source
  12, stopping on an identifier given twice, an untracked file, a file its batch heading does not name, or a line past
  the end of the file.
- **The identifiers** are the numbers N-1 to N-219 of the distinct list, which this project's own instruction created;
  no new label is invented.
- **The model** is `claude-opus-5-5`; the user called Fable's cost disqualifying on 2026-11-12.
- **The ambition** is the standing file §2 item 19's: a coherent baseline, nothing lost.

## 1. Ruling 1 — the check: close reading wherever a line enters the ledger, tool and sample for the rest

The user's word, verbatim: 09:03 — "B".

So: read at the research file and at our statement every one of the 219 distinct items, the 26 covered matches Astra
says do not hold, and the 9 records Astra says hide an offer; read all of the 135 files called a source about a paper
and all of the 71 called covered; check the files called records where both models agree, and the 37 records of group
5 no second model reviewed, by tool and by a declared sample read in each batch, a hidden offer found in a sample
sending that batch's records back to be read. Landed batch by batch, the ledger regenerated and proved, capacity judged
out loud after each. Codex's drafts and review stay untrusted pointers; agreement between the two models is not a
verification.

Alternatives surfaced and not chosen: A, read every one of the 507 files whole before landing it; C, land every draft
as written, marked unchecked, and check each when it is about to carry weight.

**Documentation or algorithm.** Neither: procedure only. It changes no specification text and no algorithm. The
currently decided method is as the standing file §4 states it.

## 2. What this ruling does not do

It writes no specification text (destinations are written later in one Claude Code run, the user's ruling 3 of
2026-12-02, 23:50); allocates no decisions-register identity; changes none of the procedure's classes, paths, gate or
spot-check; and settles nothing about the five guard verdicts in the third output, which go to the user one per turn
after they are checked (entry 1443 §5).

*Provenance: Cowork, 2026-12-05 (Stockholm), the sitting booted on entry 1447, model `claude-opus-5-5`.*
