# Decision surface (short form) — the first portion's one mixed outside unit, and the wordings of the audit's five rules, 2026-12-16

> **STATUS: RULED *"as recommended"* by the user, 2026-12-16, 13:07: question 1 A, question 2 A
> (`records/cowork/rulings/cowork_rulings_log.md`, the two entries of that time). As presented, the surface had blob
> `b1105f78d9…`; this line is the only change since.**
>
> Written 2026-12-16 by the Cowork session started 12:22 (Stockholm), `claude-opus-5-5`, on `records/cowork/progress.md`
> ("Next", item 2), at the current commit `8448d7d714…` (`master` and `origin/master` the same [checked: `git rev-parse`
> on the device]). Short form (the standing file §1 item 22): no algorithm changes; one real choice remains about the
> first portion's edge, and ruling (4) of 2026-12-16, 01:39 sends its wordings to the user with their edit list. It
> needs no check after it is presented, so it ends with both its questions; the user may answer them together, or say
> *as recommended*. Added text checked by `records/cowork/edit_lists/added_text_check.py`: no bare reserved word and no
> British spelling in the five wordings or the list's new texts (one bare *rests*, in the sense of *depends*, rewritten
> before the check passed; run over this whole surface, its four hits are words named as words, here and in §4). Its
> fresh readers' findings and their answers: §4.

## 0. Where this stands

**The first portion's run is verified at the objects** [checked, on the device, by `git log`, `git show --stat`,
`git ls-tree` and `git show <commit>:<path>`]:

- four commits on top of `2bcb585bb3`, each the child of the one before: Y1 `1e52fe90ed` (24 files, 21 created, as
  §2 check 7 of the dispatch lists), Y2 `41aadb4e2f` (the five files under `tools/audit/specaudit/`), Y3 `d9d66a2039`
  (`portion1_rows.csv`), the report `8448d7d714`; no Y1b, and `evidence_pin_membership.json` and `guard_state.json`
  at their start blobs;
- every one of the 24 landed files at the blob the dispatch's table gives, and the dispatch itself at its pin
  `076dd2483e…`; `outside_units.tsv` at `7ba992a62e…`, as act 2 expects;
- the second tagger: 16 of 20 units agree in `outside_unit_second_agreement.csv` (the declared floor, met exactly; the
  95% Wilson uncertainty range 0.584 to 0.919, recomputed);
- the row list: 293 rows, `A-L0L1` 226 (L0 104, L1 122), `A-mixed` 64, `outside` 3, every row's address (file, line,
  kind, `n`) unique; the three session-start comparison files unchanged since `2bcb585bb3`.

**One of the four disagreements touches the first portion's edge:** the file scope of
`notationcomposingbridgehelpers.cpp` is tagged `outside` by the first tagger and `L0` by the second. It holds no branch
and no literal (`outside_unit_tag_table.csv`), so only its `unit` row is at stake, and its lines outside function
bodies are includes, one using-declaration and three namespace aliases [checked: the file at `8448d7d714`, lines 60 to
75], which bear out `outside`. The first tagging is the table of record; the unit stays out. No question is put on
it.

**Ruling (1)'s withholding script is written and checked once against a hand check**
(`records/cowork/audit_withholding/`, its record beside it). It is not a question here. **What it already shows for
the first pass:** the boot itself conflicts. `STATUS.md`, which says Claude Code reads it at the start of every
session, names open-items identifiers six times (three identifiers), and lines 1 to 176 of
`cowork_audit_protocol.md`, the audit's method, nine times (five). The writer of the first pass's dispatch settles both before release (rule 1 below), and puts a real choice to
the user if one remains.

## 1. Question 1 — the one outside unit tagged `mixed` with an L0 or L1 charter

The run placed one outside unit in the first portion: the file scope of
`src/notation/internal/notationcomposingbridgehelpers.h` (lines 44 to 187), tagged `mixed` with the charters L0, L1,
L2 and write-back by both taggers; 3 rows (its `unit` row and two literals, at lines 121 and 136). It is there by the
dispatch writer's reading: ruling (3) of 11:17 names *"their L0 and L1 units"*, and a mixed outside unit was placed as
ruling (2) places the module's mixed units.

- **A — it stays in the first portion, each row compared there with every charter of its unit**, as ruling (2) does
  for the module's six. *Objective:* the bridge's L0 and L1 content is audited with L0 and L1; its two literals are
  default arguments of functions that feed L1 (`threshold = 0.25` at line 121, `minGapTicks = 2 * DIVISION` at line
  136). *Principles:* P10 at
  unit grain; one treatment for mixed units inside and outside the module (#6). *Meta level:* order. *Cost:* none.
- **B — it comes out of the first portion**, read literally as ruling (3)'s *"L0 and L1 units"*, and goes to the
  portion of its next charter, L2. *Objective:* its L0 and L1 content is audited late. *Principles:* departs from
  ruling (2)'s treatment of the same kind of unit. *Meta level:* order. *Cost:* the committed row list
  `portion1_rows.csv` changes, 293 rows to 290.

**Recommendation: A.**

## 2. Question 2 — the five rules of how the audit is run, as worded

Ruling (4) of 01:39 (B) makes DT-20, DT-21, DT-26, C31's half (a) and C40's method half rules of the audit, each
stated without its recorded instances, and leaves the wordings to the user with the edit list that writes them into
`PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2. The edit list is
`records/cowork/edit_lists/edit_list_audit_rules_2026_12_16.md`: a new §2.2 holding the rules below, and the
documentation that follows in §3, §4 and §5 (rows P-1 to P-3 answered, P-4 kept pending); a dry run of the applier on
a copy applied all fourteen edits. In the file, each rule's title is followed by its source in parentheses; a blind
pass's dispatch carries the rules' bodies only, without those parentheses, and does not require the file as a read,
since the identifiers in them are what rule 1's script withholds. Rule 4 extends C31's lesson from residual errors
to the audit's findings, since findings are what the audit groups. Rule 2's outward case (a unit tagged outside a
portion that belongs in it) applies where a portion's work meets such a unit; it does not re-check every tag outside
the portion each time one opens.

1. **A dispatch does not leak what its pass withholds** (from DT-20; a constraint). Before any pass of the audit is
   dispatched, every read and every act it requires, those its boot files make mandatory included, and the
   dispatch's own text are checked against every withholding or independence requirement of that pass and against
   every precondition. A read, an act or a passage that carries what the pass withholds, or that a precondition
   defeats, is a conflict, resolved before the dispatch is released. For a blind pass the reads and the text are
   checked by the withholding script `records/cowork/audit_withholding/withholding_check.py`, once that script has
   been checked against a hand check; the acts, and every read the script reports only as a pointer, are checked by
   the dispatch's writer.
2. **A row's layer is taken only from a tag checked at the code** (from DT-21; a constraint). When a portion of the
   audit opens, every layer or unit tag it inherits is checked again at the code. A unit tagged outside the portion
   that the code shows belongs to it, where the portion's work meets one, is a finding and joins the portion; a row in the portion whose tag names the
   wrong layer or concern is a finding and goes to the portion of its layer; neither is dispositioned under the wrong
   tag.
3. **An enumeration is complete only over the whole tree it answers for** (from DT-26; a stop rule). Every
   enumeration the audit relies on for completeness (its inventory, a caller scan, a sweep for a pattern) is run
   over the whole tree its question concerns. Where a narrower scope is used, the same pattern is also run over the
   whole tree, every hit outside the scope is listed and dispositioned, and the counts are reconciled: the whole
   tree's hits less the scope's equal the sum of the listed remainder. A mismatch is a STOP; a hit of the remainder
   left unexplained is a finding. The reconciliation is kept in the artifact the enumeration produces. The scope's
   exclusion is written on exact paths, and the listed remainder is derived from that same exclusion, never from a
   list kept by hand.
4. **A group named for a cause is not a division by cause** (from C31's half (a); a constraint). Where the audit's
   residual errors, or its findings, are grouped under a named cause, the grouping is not reported as a division of
   them by cause until each member has been read at its object against that cause. Until then the group is reported
   as sorted by an assumed cause, and a member found to have another cause is moved and recorded.
5. **A predicted benefit is graded against its whole prediction** (from C40's method half; a constraint). Where a
   verdict or a finding depends on a benefit predicted from the structure of the code or of the design, the
   prediction is written before it is measured and states both the size of the benefit and the way the mechanism is
   expected to fail. The outcome is graded against both, and a miss on either is recorded as a miss.

- **A — adopted as written.** *Objective:* the five lessons bind the first pass from its dispatch on. *Principles:*
  ruling (4) carried out; #19 and #13 in rules 1 and 3. *Meta level:* the governance record. *Cost:* one applier run.
- **B — amended**, by the user's words on any rule; the list is rebuilt on them. *Cost:* one more turn.

**Recommendation: A.**

## 3. The questions

1. **The mixed outside unit `notationcomposingbridgehelpers.h`:** A (stays in the first portion) or B (comes out)?
   *Recommended: A.*
2. **The five rules' wordings:** A (adopted as written) or B (amended)? *Recommended: A.*

## 4. The fresh reader

**The first reader** (a fresh subagent given this surface, the edit list, the withholding script with its record, the
rulings, the sources and a clone at `8448d7d714`) reproduced §0's facts, the applier's dry run and the hand checks,
and made fourteen findings, all upheld and corrected:

- *First kind (six).* (1) Rule 1 checked reads only, not required acts, the boot's mandatory reads or preconditions,
  as DT-20 asks: widened. (2) Rule 2 let a tag pass unchecked and missed the direction of a unit tagged outside a
  portion that belongs in it: rewritten on DT-21's *"re-verify … before inheriting"*. (3) The rules' source labels
  and the §2.2 bullet on DT-17 and DT-22 carry identifiers rule 1's script withholds, so a blind dispatch could not
  quote them: §2.2 now says a blind dispatch carries the bodies only and does not require the file. (6) §0 based
  the `notationcomposingbridgehelpers.cpp` decision on rule 2, which cannot reach a unit in no portion: it now depends
  on the unit's own content, read at the code. (7) Question 1's option B named no destination and left out the
  change to the committed row list: both stated; A now says what its two literals are. (10) The script left out
  `STATUS.md`, which is read at every session's start and holds withheld identifiers: made a boot read; the hand
  check redone (the record's second round).
- *Second kind (eight).* Rule 4 echoed C31's instance (*"or the opposite one"*, dropped) and its extension to
  findings is now said (§2); rule 3 now keeps the STOP for a mismatch, makes an unexplained hit a finding, and keeps
  the reconciliation in the artifact, as DT-26 does; five sentences of the file's §3 and §5 left stale by the edits
  now have edits of their own (edits 3, 4, 5, 10, 13); P-1 to P-3 are dated *routed* at 01:39 and *worded* at the
  adopting ruling, and H7's placeholder is named; this surface's P-1 to P-4 slip corrected; the freeze marker could
  be met early (now anchored, and two markers refused); device, rooted and relative paths and folders without a
  slash were missed (now recognized; a path with a space stays a stated limit); a git failure exited 1 (now 2); two
  bare reserved words (*part*, *root*) rewritten.

**The second reader** (fresh, given the corrections only) reproduced the dry run, the record's second round and §0's
code facts, and made nine findings, all upheld and corrected; the work then comes to this surface whatever it found
(the standing file §1 item 27). *First kind (two):* rule 1 left the reads the boot makes mandatory, which the script
reports only as pointers, to no one: now the writer's; rule 2's outward case had no trigger: now it applies where a
portion's work meets such a unit, said in §2 so the user sees which is meant. *Second kind (seven):* the script's
colon, added for device paths, lost the `path:line` form and eighteen source files of the first portion's dispatch
(corrected, and the record's third round compares required reads as a set); H7 still said P-1 to P-4; §3's new
heading hard-coded a date; *register* and *rested* stood bare; §0 counted occurrences as identifiers; one more stale
sentence of the file's §3 (on DT-20 and DT-26) gets an edit of its own (edit 10).
