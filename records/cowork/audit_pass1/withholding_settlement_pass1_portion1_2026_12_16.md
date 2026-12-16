# The withholding check of the first blind pass's dispatch over the first portion, and how each hit is settled

> Cowork, 2026-12-16, the session started 13:53 (Stockholm) on `records/cowork/progress.md` ("Next", item 2), model
> `claude-opus-5-5`, at `refs/heads/master` = `5e243cbe10…`. **Algorithm: none.** This record is the Cowork side's;
> it names withheld content, so it is landed only after the pass's freeze commit (kept in the project's files until
> then), and the dispatch does not name it.

## The run

`records/cowork/audit_withholding/withholding_check.py` (blob `3a4b9fb0fe…`, as established) on
`records/cc/instructions/cc_instruction_audit_pass1_portion1_2026_12_16.md`, at commit `5e243cbe10…`, with the
requirements file as amended below. Count line:

`withholding check: required reads 29, freeze marker line 310: ## After the freeze commit, conflicts 133 (read 0,
token 133), pointers 116, review 0, after-freeze 1` (the run after the fresh reader's corrections, which added the L3
specification as a read at statements; the first run, before them, gave 28 reads and 125 conflicts).

**The dispatch's own text has no conflict and no review row**: every one of the 133 is in a required read. The one
after-freeze row is `DEFECT_TYPES.md`, read in the self-check after the freeze commit, as ruled.

## The requirements added for this pass

The requirements file gains 37 path rows: the earlier audits, reviews and findings records at the root of the tree
(`cowork_audit_*.md` but the protocol, the reviews and findings files) and under `docs/` (`duplication_audit.md`,
`layer_architecture_audit.md`, `layer_audit_plan.md`, `format_symbol_audit.md`, `symbol_input_audit.md`,
`chordlist_bug_report.md`). Two of them are named by comments in the portion's code
(`docs/duplication_audit.md`, `docs/layer_architecture_audit.md`): they now print as pointers. The dispatch names
none of them; it also tells the pass to read only §2's reads and to follow no pointer.

## The 133 token conflicts, settled by group

1. **The L0/L1 specification, 40** (`S-9`, `S-10`, `S-13`, `S-43`, `D-034`, `OI-229`). `S-<n>` are the
   specification's own statement identifiers: the standard this pass compares the code with, read whole by ruling.
   What the carried list withholds is the external audit's finding 10, which pairs S-9 with S-43 and S-10 with S-13;
   the specification states its statements, not that finding. **Residue, declared:** the specification's own
   defense of S-43 (line 1258, *"so S-9's bar is respected"*) sets S-9 and S-43 side by side. It is the standard's
   text, read whole by ruling, and says the two agree; it does not carry the external audit's finding. `D-034` (line 1103) is cited for the charter's gates
   for a new layer; the carried item is the decisions-register status of D-034, which the line does not carry.
   `OI-229` (lines 111, 115) is the reserved-word cleanup, documentation only. **Withholds nothing.**
2. **The L2 and axis specifications, 18** (`S-13` 10 times; `D-341`, `D-406` 4 times; `OI-4`, `OI-7`, `OI-174`,
   `OI-271`). Read only at the statements a mixed unit's L2 or axis row touches. `S-13` is the L0/L1 statement they
   consume. `D-341` and `D-406` are quoted as the decisions they rest on; the carried item (Owed item 9) is that
   these two are unsettled, which those lines do not say. The four open-items identifiers are provenance of L2
   statements about ground truth and measurement, none about code of this portion. **Withholds nothing.**
3. **The protocol, 30**, of which **9 inside lines 1 to 176** (five identifiers), the only range read: `OI-84` (lines 4, 147, 161, 174:
   the plan of the July layer audits), `OI-89` and `OI-222` (103, 104: earlier blinding failures and the row that
   tracks the rule), `OI-199` (99, 151: that a July blind pass's findings leaked, and that P9 does not shield the
   joint estimator module), `OI-272` (163: where P10 was homed). None says what any finding was; `OI-199` says only
   that the joint estimator module was reviewed, which the portion's file paths say as well. The 21 past line 176 are
   not read. **Residue, declared:** lines 99 to 102 and 149 to 152 together tell the pass that an earlier blind review
   of the joint estimator module, whose code is in this portion, had three sealed findings. None is named; the
   protocol is the audit's ratified method and is read as it stands. **Withholds no finding.**
4. **`FRAMEWORK.md`, 5**: `S-43` at line 425, inside the range read, is the L0/L1 statement (group 1); `DT-20` (51,
   1879) and `Δ7` (1776, 1791) lie outside lines 353 to 857 and are not read. **Withholds nothing.**
5. **`STATUS.md`, 6** (`OI-222` 4, `OI-379`, `OI-205`): the boot read. `OI-222` is the pointer convention, `OI-379`
   the status file's batch-bound tool, `OI-205` the archive sweep; all concern the documentation's own upkeep, none
   the code. The dispatch tells the pass to open none of the rows or records it names. **Withholds nothing.** (This is
   the conflict the withholding check's record named as the boot's own; settled by reason, not by a copy.)
6. **`docs/implementation_roadmap.md`, 10** (`OI-165`, `OI-178`, `OI-284`, `OI-286`, `dcml_parser`): all outside lines
   180 to 187, the only range read (the retirement map). **Withholds nothing**, provided the range is kept.
7. **The L3 specification, 8** (`S-9`, `S-10`, `S-43` 2, `D-033` 2, `D-472` 2), read only at the statements the
   four rows of `analyzeSectionFromRecord` (charters L1, L2, L3) touch. `S-<n>` are L1's statements L3 consumes
   (group 1). `D-033` (lines 2305, 2339) and `D-472` (line 1882) are quoted as decisions the L3 specification adopts or
   supersedes. `D-033` (line 2305) is quoted as LIVE: **withholds nothing.** **Residue, declared (found by the
   corrections reader):** line 1882 says that D-472's decisions-register status *"is for the decisions register's own
   route"*, which is the carried item itself, and a Grep for key areas (the fourth row's unit computes them) prints
   it. It concerns the register's record of a design decision, not the code; the pass grades code against the
   specification and is not asked to find register states, so its recall is not measured on it. Bounding the read
   past Grep's reach would cost a copy of the L3 file (#6). Declared, not removed.
8. **The withholding script, 1** (`DT-20` in its docstring): named only inside rule 1's body, which the dispatch
   carries as ruled; the dispatch says the script is not a read of the pass. **Not read.**
9. **The portion's code, 15** (`OI-173`, `OI-180`, `OI-182`, `OI-184`, `OI-193`, `OI-194`, `OI-204` in comments of
   `jointdecoder.cpp`, `jointdecoder.h`, `jointfactadapter.cpp`, `jointfactadapter.h`, `note_model.h`,
   `sectionrecordadapter.cpp`). The code is the audit's subject (P1) and cannot be withheld from it. The dispatch makes
   a comment part of the code's own claim, audited like the code, and forbids opening what a comment names. **The one
   residue, declared:** a comment such as *"never re-derives from pitch content (OI-173's lesson)"* tells the pass that
   an earlier lesson stands behind the line. That is the code's own text, and P5 bars the instruction, not the
   subject, from naming prior findings.

## The 116 pointers, and the acts the boot makes mandatory

None is made mandatory before the freeze commit. **`CLAUDE.md`'s table "Read when the task touches it"** would send a
task touching the joint estimator to the architecture document's section on it, which names an open-items row of a
departure of the facts the portion's adapter computes (found by the fresh reader; the architecture document is in
no requirement, so the script did not print it). The dispatch now says that table is not followed before the freeze
commit and that §2's list replaces it, naming that section, the scoring documents and the two indexes without their
file names: a file name written in the dispatch would make it a required read of the script. `CLAUDE.md`'s table sends an open issue to `OPEN_ITEMS.md`; the
dispatch says the pass's findings go to its tables only and that index is not read (§1 item 2). `CLAUDE.md`'s
self-check reads `DEFECT_TYPES.md` and may write an open-items row; the dispatch puts the self-check after the freeze
commit and sends what it finds to the report. Every other pointer is provenance in a read the dispatch says not to
follow.

## The writer's own reading for P5

The dispatch read whole for suspects described in words no pattern matches: it names the portion's units and files
(the inventory), the ruled absence of a write-back charter (a fact of the charter, ruled 2026-12-16, 09:05, question
4), and that P4's counting is a separate batch. It names no earlier finding and no kind of fault to look for.

## The fresh reader's findings, and what was done

A fresh reader (a subagent given the dispatch, the check script with its made-up tables, this record, the
requirements, the script's output and the rulings at the clone) reproduced the script's output byte for byte and the
check script's results. **Of the first kind (they change what the pass reads, grades or withholds), all corrected:**
L1, `CLAUDE.md`'s table would send the pass to the architecture document's joint-estimator section (above); L2, this
record named withheld content and could have been landed before the freeze (now landed after it); F1, the L3 charter
of `analyzeSectionFromRecord` had no comparison (L3's charter and specification added, `L3 <statement>` in
`compared`); F2, a row with a wrong tag was graded here although rule 2 sends it to its layer's portion (now its verdict
is `-` unless the code answers to L0 or L1; the script enforces it); F3, `PUBLISHED` excluded a published fact not yet
read, against P2's ratified rule (now included); F4, `UNFIT` would grade a constant whose measurement the pass may not
open (now `UNCLEAR`); E1, the instruction could not carry its own pin (now its hash is written in the report and
compared by the Cowork side); E2, Grep was confined to `src/` though the L2 and axis specifications are searched (now
allowed on the specification files named); E3, the report's counts had no permitted tool (the script prints `COUNT`
lines; `python -c` allowed); E4, whole-`src/` searches had no bound on the remainder (one remainder line per file with
its hit count; the pattern is the code's own names for the fact; a search past 40 outside files is followed by an
exacter one).
**Of the second kind, corrected:** this record's count in group 3 (9 hits, not 6) and the two residues declared in
groups 1 and 3; the script's docstring (five tables), a check that exactly one `CHARTER` finding exists when
write-back rows do, and a check that `NONE` names no disagreement; the `CHARTER` finding written once for the whole
audit; the follow-up of an `OUTSIDE-UNIT` finding named; the `file_status` column said to be checked, not followed;
the writer's readings marked as such (kind to family, the words' meanings, `UNCLEAR` as an extension, P4 owed); the
instruction's own path stated. **Not changed:** the script does not re-run the searches (it checks their
arithmetic; re-running a Grep is the pass's own act); `python` is the name the landing runs used. **The sample
seed** for the 120 rows Opus checks is not the order seed; it is recorded in the progress file only.

## The corrections reader, and what was done

One fresh reader checked the corrections only (the standing file §1 item 27): every listed correction is made, the
withholding output reproduced byte for byte, the check script's three made-up tables give the results stated. **Of the
first kind:** group 7's claim about line 1882 was wrong (now declared as a residue, above); a `mixed` row whose code
answers to a layer its charters leave out had no tag value but `WRONG`, which sent L0/L1 code away (now `ADD:<layer>`,
which keeps the verdict and asks a `TAG` finding; the script accepts and checks it). **Of the second kind, corrected:**
an away row's `NONE` is now enforced and its `compared` said; first check 5 may use `mkdir`; `PUBLISHED`'s wider
reading of P2 is now marked as applied beyond the information-loss sweep. Under item 27 no further reader runs.
