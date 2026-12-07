# Rulings of 2026-12-07 — the applier and the coherence review edit list's edits that build on one another

> **Interim carrier** (the standing file §2 item 13): written at the ruling by the Cowork sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_fifty_nine.md`, whose handoff entry is
> **1560**, model `claude-opus-5-5`, and landed in git by the next Claude Code dispatch's first act. There was no
> surface file: the decision surface was delivered whole in the conversation, as text that asked nothing, and its
> substance is restated under the ruling below.

## Ruling 1 — the applier is extended; the edit list stays as it is apart from its §0

- **The finding the ruling answers** [checked at the objects by the sitting that wrote this record]. The edit list
  `records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md` has 63 edits. The established
  applier, `tools/audit/stretch_verify/apply_edit_list.py`, refuses an edit whose current text overlaps text that an
  earlier edit in the same run put into the same file. Its docstring lists this among the things it refuses, and its
  code raises the refusal in the loop that applies the edits. Seven edits of the list do this, in eight overlaps (Edit 12 overlaps both earlier edits): Edits 11 and 12 take the
  L2 file's §0 *Chord* row as Edit 10 (and then 11) left it; the current texts of Edits 17 and 18 are the last lines
  of the entry Edit 16 (and then 17) put beside L2-S24; that of Edit 21 the last lines of Edit 20's entry beside
  L2-S35; those of Edits 38 and 39 the last lines of the text Edit 37 (and then 38) put beside L3-S17. As written, a run would be refused at Edit 11. Edits 10 to 12
  and Edit 21 could be cut so that they no longer overlap. Edits 16 to 18 and Edits 37 to 39 cannot: each run puts
  three new entries at one place, and only two passages there occur once in the file, the end of the paragraph before
  and the start of the paragraph after (the blank line between them occurs many times). Found by an independent re-implementation of the applier's rule, run on
  copies; the applier itself was not run (it is not on that sitting's list of allowed tools).
- **The alternatives put**, none of which changes a word of the final specification text: **A**, restructure the list,
  merging each run of three edits into one and renumbering the edits after them, with the edit numbers cited in the
  wordings ruling record, the wordings surface and the list itself corrected; **B**, extend the applier so that it
  admits such edits, leaving the list as it is apart from its §0; **C**, split the work into two lists and two applier
  runs, which also renumbers. The recommendation was B: the three are equal towards the ultimate objective, since no
  specification word changes; B leaves every ratified record as it was ratified, where A would rewrite the
  cross-references in the records that carry the rulings; B's cost, the re-establishment of a tool, is bounded and
  checkable; and the list's own §B item 2 shows that edits which build on one another are how the writing side naturally
  writes. All three act on this project's apparatus for applying documentation, not on the analysis.
- **The user's word** (15:56): **"B"**, given after the surface was delivered and before a question was put.
- **What is ruled:** the applier is extended so that an edit whose current text lies inside, or across, text that
  earlier edits in the same run put into the same file is admitted, the edits concerned being treated as one combined
  change measured from the file's text before the run, and checks C1 to C4 applied to that combined change; every other
  refusal stands. The edit list is left as it is apart from its §0 and the record of this finding in its §1.
- **What follows from it** [reading, his to correct]: the change is a repair, which the lighter applier-run instruction
  says it does not cover (its §0), so it is made by a Claude Code dispatch of its own, with a test that every existing
  refusal still fires and a test on the seven edits above; a Cowork sitting verifies it at the objects before it carries
  load (#19); only then does the applier run on this list. The dispatch may carry the other owed items of the standing
  file's Owed list.
- **Algorithm:** none. No specification text and no part of the algorithm is decided or changed; the ruling concerns
  the tool that writes ratified words into the specification files.
- **Where it goes:** the edit list's §0 (H5 states the dependency); the standing file's Owed list and Next line.
  Nothing else is edited by this record.
