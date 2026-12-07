# The rival chains — group E, sitting 3 of the whole-architecture coherence review, 2026-12-07

> **What this is.** The record of sitting 3 of the joint ratification (the standing file's §6 Next line; procedure A of
> `ratification_surfaces/cowork_coherence_review_opening_surface_2026_12_06.md` §5): each rival chain of
> `reading_pass/research_sorting.md` named with where it went. Its result goes to sitting 4's closing surface.
> **Documentation only: nothing here changes a specification text, a sorting row or an algorithm, and nothing is
> ruled.** Written by the Cowork sitting booted on handoff entry 1570, model `claude-opus-5-5`. **[checked]** read or
> run at the object by this sitting; **[reading]** this sitting's inference, open to the user's correction.

## 1. What was checked, and against what

1. **The task, in the plan's words** (the standing file's Next line and its former wording from *"Then sitting 2"*): a
   tool lists the rows of the sorting file classed "Alternative path or building block" or "Our current method rules
   otherwise" with their destinations, and flags any that sit in none of the three places — a declared parallel
   method, kept out with a written reason, measurement — with a declared hand sample [checked].
2. **What each class is owed**, from `cowork_research_placement_procedure_2026_12_02.md` §3 [checked]: "Our current
   method rules otherwise" goes beside our statement as a published alternative, *"as a candidate parallel method
   unless a product-wide rule excludes it; and onto the measurement list"*; "Alternative path or building block" goes
   *"into the specification as a declared parallel method … or into the separate workflow's design if a product-wide
   rule excludes it; and onto the measurement list"*.
3. **Where parallel methods are declared:** `FRAMEWORK.md` §8.7, the admission statement (*"One entry to inference;
   more than one method may stand behind it"*), which says *"At present the only method specified is the one the
   derived L0 to L3 specifications state"* [checked at its lines 846 to 868]. So a destination naming §8.7 is where an
   entry is **to be written**; this check is of the destinations the sorting names, not of writing in the
   specifications, which the procedure's step 4 script checks when that writing is done.
4. **The reads** are the opening surface's §6, which covers every review sitting and was ratified (Ruling 2 of the
   opening record); so ruling 5 of 2026-11-27 needed no new surface before this work [checked at the surface].

## 2. The tool

- `reading_pass/tools/rival_chains.py`, SHA-256 `414751625c313636fd6d7addd1204ec62c30b315d215eed4a962d729d1b99b0a`,
  run with `python3 -I` on a staged copy of the sorting file (SHA-256
  `11097c94dc3e1f083e703f2be0a941d993d5ff540f9f37d62caf32c965835df2`, modification time 1796586281457). Its output is
  `records/cowork/edit_lists/rival_chains_tool_output_2026_12_07.md`, SHA-256
  `a6b25297c16393fa6f42696ab7c1ee226f48d6869abdac58989a66c861f70893`; every count below is read from it (#17f).
- **What it reads:** the live rows of the file's two class-carrying table forms (the ledger-entry form, 7 cells; the
  new-item form, 8 cells), each table from its header to the first line not beginning with `|`. Indented lines, which
  the file uses for former wordings kept (its *Corrections of 2026-12-05*), are not live and are not read. A class
  cell written in parts, *"(a) X; (b) Y"*, is split, and each part takes the destination part with its letter.
- **Its marks per in-scope part:** **P** — a destination item (the cell split at `;`) *begins* with
  "`FRAMEWORK.md` §8.7", "§8.7" or "candidate parallel method"; **M** — the destination names "measurement list";
  **K** — a kept-out wording by pattern ("no candidate parallel method", "kept out", "product-wide rule", "separate
  workflow"), a candidate for reading, not a verdict. **Flagged:** none of the three.
- **Its population was checked before it carried load** [checked]: the 158 in-scope parts it finds equal a count of
  the class cells made before the tool was written (81 and 77). The occurrences of the two class names outside its
  tables were each looked at: one paragraph of prose (Batch 26) and three indented former wordings (the corrections
  section); none is a live row.

## 3. The hand sample (#19)

- **Declared before the tool was written:** every in-scope part of Batch 1 (T1 to T34); N-7, N-25 and N-131 (cells in
  parts); T30 (b) (a destination that states why it has no parallel-method or measurement place); N-77 and N-87 (long
  destinations); and the last in-scope row in file order (N-102). Each was marked by hand at its row.
- **Result:** the tool agreed with the hand at every one of these parts [checked].
- **A rule corrected by a check of its own.** The tool's first rule credited P wherever §8.7 was named. Every in-scope
  destination item naming §8.7 or "parallel" was then listed and read; two did not declare the entry a parallel
  method: I-01 (*"a guiding-principle ground which under `FRAMEWORK.md` §8.7 binds a parallel method too"*, beside
  *"attached to the question `FRAMEWORK.md` §8.7 leaves open"*) and I-02 (b) (the same attachment, and *"whether the
  charter's design point "Meter is given" binds a parallel method is part of that question"*). The rule was changed to
  the item-start rule above; those two now read M only, as their rows say, and nothing else moved. **Limit, stated:**
  the exclusion of *"the question … §8.7 leaves open"* was written after T27 (b) had been read, so T27 (b) does not
  test it independently; the read of every §8.7 item is what tests it.

## 4. What the tool found

Read from the output: **158 in-scope parts — 81 "Our current method rules otherwise", 77 "Alternative path or building
block".**

1. **Every "Alternative path or building block" part sits in at least one of the three places**: 47 with P and M, 16
   with P only, 14 with M only; none flagged.
2. **32 parts are flagged, all "Our current method rules otherwise"**: their destinations are only *"beside"* our
   statements (published alternatives), with no parallel-method place, no measurement-list place and no kept-out
   wording. One further part, T30 (b), is K: its destination states why it has neither (*"a tie order changes no
   mass"*). 23 "rules otherwise" parts carry P and M; 25 carry M only.
3. **The 32 flagged parts, read at their rows, Reason cells included** [checked; the grouping is a reading]:
   - **(a) 2 name a rule I read as product-wide: `FRAMEWORK.md` §3.3** — *"It does not depend on any style identity, on
     any preset a user may have chosen, or on any presentation concern"* [checked at its lines 242 to 246]: **L2-10**
     and **N-109**. §8.7 binds every method by the product-wide rules; if §3.3 is one, as its place under *"Context and
     scope — the external view"* suggests [reading], these two are kept out with a written reason, and only their
     destination cell lacks the words.
   - **(b) 7 name a charter design point or behavioural statement** — *"Spelling is given, not inferred"* (T3 (a),
     BS-2 (b), N-14), *"Meter is given"* (S6 (b), BS-3 (b)), DP-A (P-GNN0 (b)), §S4 (b) (N-60 (b)). §8.7 says a method
     is bound by the product-wide rules and the guiding principles *"and not by another method's own design
     statements"*. Whether such a point binds a parallel method is what the sorting's rows I-01 and I-02 (b)
     call *"the question `FRAMEWORK.md` §8.7 leaves open"* — the sorting's phrase; §8.7's own *Left open* note names a
     different question (whether a parallel method may span several layers, and how it sits with #7) [checked at its
     lines 867 and 868] — and those two rows are attached to that question and put on the measurement list. **These
     seven are neither.**
   - **(c) 23 state only how our method differs**, with no ground for keeping the method out: T2 (a), T9 (a),
     T10 (a), T14 (a), T16 (b), T18, T20 (a), T24 (a), T25 (b), T29 (b), T31 (a), T34, P-MB0 (b), L2-05 (b),
     L2-07 (a), L2-04b (b), PM-05 (b), BS-1 (c), BS-4 (c), N-25 (a), N-59 (b), N-16 (b), N-84 (a). By the procedure's
     §3 each is owed a candidate-parallel-method place and the measurement list, unless a product-wide rule excludes
     it, and none names one.
4. **Where the flags concentrate** [checked by the rows' batches]: 12 of the 23 in (c) are Batch 1's seed rows, which
   that batch mapped from the comparison file's DESIGN DIFFERENCE verdicts (its *"How this batch was sorted"*); the
   batch's prose gives no reason for their bare destinations. T1 (b) and T7 (a) of the same batch carry both places.
5. **Seen, not judged:** the Path cell of 18 of the 32 flagged parts reads *"product, as a parallel method"* [counted
   from the output's table], while their destinations name no parallel-method place; the plan judges by destinations,
   so the path is reported, not counted.
6. **Facts, not flags:** parts with P but no M (16, all Alternatives) and with M but no P (39: 14 Alternatives, 25
   "rules otherwise") are listed by identifier in the tool's output. The procedure's §3 owes both classes both places,
   save the product-wide-rule exception; they were not read one by one here.

## 5. For sitting 4's closing surface

- Item 3 (b): the sorting itself attaches the design-point question to §8.7 at I-01 and I-02 (b); the seven rows meet
  the same question without that attachment or a measurement-list place.
- Items 3 (a), 3 (c), 4 and 6 concern destinations in the sorting file, which is written by hand and whose row edits
  belong to the sorting's own route; what, if anything, the closing surface does with them is that surface's question.
  This record proposes no edit.

## 6. Not done

No sorting row, specification or ledger entry edited; no claim about a paper traced (none came to rest on one); no
rival adopted or rejected; no measurement.
