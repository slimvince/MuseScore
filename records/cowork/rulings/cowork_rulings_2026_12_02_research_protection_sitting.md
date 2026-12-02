# Rulings — where the external research is kept safe, the admission of parallel methods into the specification, and how readings from different methods are weighed, 2026-12-02

> **STATUS: RULING RECORD.** Cowork, 2026-12-02 (Stockholm), the sitting that booted on handoff entry 1421. An interim
> carrier, landed in git by the next landing run. **No act of this sitting is a commit.** **[checked]** means read at the
> object by this sitting.

## 0. How it arose

Step 1 of `cowork_research_placement_procedure_2026_12_02.md` asks whether `C:\s\ms-antigravity` is under version
control with an off-machine copy. This sitting found no git repository in the folder [checked: the folder's own
listing, recursive, holds no `.git` and no `.gitignore`]. The user then asked (16:39): "Maybe we should move antigravity
into our own project (s\ms)?"

Facts put to him before he ruled [checked]:
- the folder holds 331 PDFs in `external_documents` (several of them whole textbooks), their full extracted texts
  in `all_extracted`, and the research's own writing; in total 1,259 files, about 1.1 GB;
- `temp_pdfs/large_dump.txt` is 347,203,956 bytes, over GitHub's 100 MB limit for one file; no other file exceeds
  50 MB;
- `CLAUDE.md` records the central repository as `slimvince/MuseScore`, the user's fork of MuseScore, and GitHub's
  documentation states that a fork of a public repository is public and its visibility cannot be changed. So moving the
  folder into `C:\s\MS` under git would publish the papers.

The alternatives surfaced: B, move it into `C:\s\MS` with only the research's own writing in git; C, leave it where it
is as its own private GitHub repository; D, an off-machine copy without git. The recommendation was C: full
protection with history, nothing published, and no reference to `C:\s\ms-antigravity` in either tree goes stale.

## 1. Ruling 1 — the research becomes its own private GitHub repository, papers included

The user's words, verbatim: 16:41 — "C"; 16:41 — "stay in, provate" (to the question whether the PDFs and their
extracted texts go into the private repository or stay out of git); 16:43 —
"https://github.com/slimvince/ms-antigravity   created".

So: `C:\s\ms-antigravity` stays where it is and is put under git, with `https://github.com/slimvince/ms-antigravity`
(private, created empty by the user) as its remote. Everything in the folder is tracked, the papers and extracts
included, except `temp_pdfs/large_dump.txt`, which GitHub cannot accept. The act is ordered to Claude Code by
`records/cc/instructions/cc_instruction_research_repository_2026_12_02.md`.

**Documentation or algorithm.** Neither: this decides where the research is stored. It changes no specification text
and no algorithm.

## 2. Ruling 2 — the admission statement is written into the specification, with three guards

Question 1 of `cowork_research_placement_procedure_2026_12_02.md` §5, put as a decision surface in text and asked in a
later turn. The user's word, verbatim: 16:48 — "A".

The statement to be written:
1. the product has one entry to inference; behind it, several methods or building blocks are admitted, even where their
   readings exclude each other;
2. every published reading carries the name of the method that produced it;
3. until §5 question 2 (how readings from different methods are weighed) is ruled, masses are compared only between
   readings of the same method.
Each method is bound by the product-wide rules (the one met so far: no language model in the product,
`records/cowork/rulings/cowork_rulings_2026_11_07_llm_test_only_sitting.md`, Ruling 1) and by the guiding principles,
and not by another method's own design statements. L2-S35, L2-S36, L2-S38 and L2-S40 of
`cowork_derived_specification_l2_2026_10_10.md` [checked: each read at its statement] each gain a note that they govern
our current method.

Alternatives surfaced and not chosen: B, the same without the method name on each reading; C, wait and write it with
the weighing rule of §5 question 2; D, do not write it.

**Documentation or algorithm.** It changes the algorithm as the specification defines it: what inference publishes is
opened to more than one method. **The exact wording is drafted and shown to the user before it is written** into
`FRAMEWORK.md` or the L2 specification; where in `FRAMEWORK.md` it belongs is not yet established. Left UNSETTLED and not
decided by this ruling: whether a parallel method may span several layers, and how such a method sits with principle
#7.

## 3. Ruling 3 — readings from different methods are shown side by side until a measurement decides how they are weighed

Question 2 of the procedure's §5, put as a decision surface in text and asked in a later turn. The user's words,
verbatim: 16:52 — "Agree, 4 is the only (and good) option."

So: Ruling 2's third guard (masses compared only between readings of the same method) stands until a measurement
decides. Three rival routes go onto the measurement-design phase's list, to be compared on held-out annotated music:
fitting a combination of the methods; calibrating each method first and then combining; never combining, each method's
readings shown side by side. Every future combination must meet two rules: it converts through a fitted, declared map
(rule U3 of `cowork_confidence_contract.md` [checked]); and it accounts for evidence the methods share (the research's
`PHASE6_SOFTWARE_PROJECT_HANDOFF_2026_12_02.md` and `PHASE6_SHARED_EVIDENCE_IN_PASSAGE_RANKING.md` [checked]).

**Documentation or algorithm.** Documentation only: the three routes enter the measurement list and the two rules are
written beside the admission statement. The currently decided method is as Ruling 2 leaves it: each method's readings
are published with its name, masses are compared only within one method, and no weighing across methods is done.

## 4. What these rulings do not do

They do not move the research folder, change no reference to it, and do not decide how `temp_pdfs/large_dump.txt` is
backed up. Ruling 2 writes no specification text yet. They allocate no decisions-register identity.

*Provenance: Cowork, 2026-12-02 (Stockholm), the sitting booted on entry 1421, model `claude-opus-5-5`.*
