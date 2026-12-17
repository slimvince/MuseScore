# The withholding check of the second portion's first run (batch 1), and how each hit is settled

> Cowork, 2026-12-17, the session started 07:14 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, at `refs/heads/master` = `15693d1622…`. **Algorithm: none.** This record and the amended
> requirements name withheld content (the first portion's records, a finding's function name), so both are landed only
> after run 1's freeze commit, and the dispatch names neither.

## The run

`records/cowork/audit_withholding/withholding_check.py` (as established) on
`records/cc/instructions/cc_instruction_audit_portion2_batch1_2026_12_17.md`, at a local commit of the clone that is
`15693d1622` plus the row list (`tools/audit/specaudit/portion2_rows.csv`, blob `1a8b205142…`), with the requirements
file as amended below. Count line:

`withholding check: required reads 16, freeze marker line 284: ## After the freeze commit, conflicts 134 (read 0,
token 134), pointers 112, review 2, after-freeze 1`

**The dispatch's own text has no conflict.** The one after-freeze row is `DEFECT_TYPES.md`, read in the self-check
after the freeze commit, as ruled.

## The requirements added for this portion

Fifteen rows: the first portion's tables (`rewrite1_portion1/`, `pass2_portion1/`, `p4_portion1/`), its Cowork
records (`audit_rewrite1/`, `audit_pass2/`, `audit_p4/`, `audit_settling/`), its second pass's and P4's dispatches,
this portion's own run tables (`tools/audit/specaudit/portion2/`, so a later run does not read an earlier one's), the
folder-name token, the second pass's hit ids (`H-<n>`), the first portion's finding ids (`F-<n>`, not followed by a
hyphen: this portion's ids are `F-<run>-<n>`), the P4 finding's function and wording, and a review row for "first
portion". A first draft withheld the bare word *fermata*; it hit 61 times in the specifications and tag tables,
where it is the musical term the standard itself uses, so the token was narrowed to the finding's own words.

## The 134 token conflicts

All are in required reads; none is in the dispatch.
1. **The specifications, the protocol, `FRAMEWORK.md` and `STATUS.md`** (L0/L1 40, protocol 30, voice-leading axis
   10, L3 8, L2 8, `FRAMEWORK.md` 5, `STATUS.md` 6): the same files at the same blobs, and the same counts, as the
   first portion's rewrite settled (`records/cowork/audit_rewrite1/withholding_settlement_rewrite1_portion1_2026_12_16.md`,
   its groups 1 to 7). **Settled as there**, with its declared residues. The L2 specification is now read whole, not
   at statements: its 8 hits (OI-4, OI-7, OI-174, OI-271, D-341, S-13 three times) are provenance identifiers and the
   L0/L1 statement numbers it cites; the pass opens no record they name (§2), and a statement number is not a finding.
2. **`docs/implementation_roadmap.md`, 25**: 10 as settled before (OI ids, `dcml_parser`), and 15 of the new `F-<n>`
   token. Every one is the roadmap's own label for the July architecture review's or stage 1.6's findings (lines 225
   to 465), not a finding of this audit, and all lie outside lines 180 to 187, the only lines the pass reads.
   **Withholds nothing the pass reads.**
3. **The batch's code, 2**: `analysistypes.h:81` (OI-135) and `analyzed_section.h:122` (OI-173), identifiers in
   comments. The dispatch says a comment is audited as the code's own claim and that an identifier it names is not
   opened. **Residue, declared:** the comment's own words are read, as the code is.

## The two review rows

Line 25 says the first portion, the code that answers to L0 and L1, is done; line 123 says its tables and records are
not read. Neither names a verdict, a finding or a row. **Withholds nothing.**

## The writer's own reading for P5

Read whole for suspects in words no pattern matches. New against the first portion's rewrite, all method:
1. The from-the-other-side case of rule 2: a row tagged with another layer whose code answers to L2 keeps its verdict
   as `WRONG:L2`.
2. A field of a shared type is judged by who writes it and who reads it, by Grep over the whole of `src/`.
3. Write-back's absent charter is said to be recorded already, and no finding is written for it (ruling of
   2026-12-16, 09:05, question 4, which this pass would otherwise repeat).
4. Rows of other batches are not this run's.
A first draft also told the pass to write a copied literal as a finding; that is a catalogue type the first pass does
not see (P8), so it was removed. **Residue, declared:** none beyond the first portion's.

## The check script

`records/cowork/audit_portion2/p2_batch_check.py` (blob `4107e606d5…`) is the first portion's check with the run
number added: runs 1 to 8 check `verdicts.csv` and `findings.csv` for their batch, run 9 checks the statements,
searches and remainder; ids carry the run's number; the CHARTER kind is gone. On made-up tables at the local commit:
batch 1 valid, `rows 381 of 381, … problems 0`; batch 1 with seven planted errors (a word not of its family, a
missing row, a disagreement with no finding, a row sent to L0 keeping its verdict, a finding named and not written,
an id with another run's number, a CHARTER finding), every one caught (10 problems); run 9 valid, `statements 49 of
49, … problems 0`; run 9 with five planted errors (a missing statement, a LOCATED with no place, an ABSENT with no
finding, an unreconciled search, a remainder place inside the portion), every one caught (6 problems); an empty
folder exits 2.

## The fresh reader's findings, and what was done

A fresh reader (a subagent given both dispatches, both scripts, the made-up tables, the requirements, the script's
output, this record and the first portion's models at `15693d1622`) reproduced the row list (stdout and blob), the
check script's results and the withholding output, and found the cut right row for row. **Of the first kind,
corrected:** (1) the dispatch allowed `UNCLEAR` for a constant, against the ruling of 2026-12-16, 20:39; now a
constant never takes it, a value tied to a record the pass may not open takes `ESTABLISHED` with a reason beginning
`cited, not opened:`, and the check script refuses `UNCLEAR` on a constant (planted and caught); (2) the row list's
`part` column marks the 3 rows `from-P1`, which tells the pass that the first portion's tag check sent them to L2.
**Residue, declared:** that the three rows were moved is the consequence rule 2 itself requires, and the pass must
audit them; the column says nothing of why or of any other finding. They belong to run 3; (3) the placeholders and
banner lines, filled. **Of the second kind, corrected:** the cut's earliest-charter rule labeled the writer's
reading in the script; the write-back sentence now cites the ruling rather than the first portion's outcome; the
threshold sentence; the start time and Python version added as check 0; the blobs read at `HEAD` and on disk; runs 1
to 8 refuse `REMAINDER` (planted and caught). **Kept, recorded:** the report's file name and subject carry the date
2026-12-17 (as the first portion's did); the amended requirements and this record stay out of the device's tree until
run 1's freeze, as intended above.
