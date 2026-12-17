# CC instruction — the audit's second pass over its second portion, run 1: every catalogue type classed and the mechanical ones run by script over all 2,643 rows (P8, item 2), then the freeze commit

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** The portion's blind pass (nine runs) passed its
> sample check (1 disagreement in 120 rows, Wilson upper bound 4.6%), and its 212 findings are adjudicated and ruled
> (the rulings log, 2026-12-17, 22:49). This is the first of the second pass's nine runs (ruled 22:52). **It is not blind:** you read the
> catalogue, the blind pass's tables and the adjudication. **Use no subagent:** every hit and every reading is
> written by this session.
>
> **Checked before release by the writer:** the check script was run on made-up tables, one valid and one with
> planted errors, for this run and for a later run, and found every planted error. **Checked by a fresh reader:**
> see the line below, which the Cowork side fills in. Run this instruction only if that line records the check.
>
> **Fresh reader's check:** RECORDED, 2026-12-17. A fresh reader checked this file against the first portion's second
> pass, the check script, the row list, the blind pass's tables and the settle table, and found two points of the
> first kind (the arm of the two sub-boundary detectors; a leftover finding-id example), both corrected, with three
> wording points (which arm rule wins; a hit in a portion file off a row's line; the rulings named). Nothing changed
> after the check but these corrections.

## 0. What this pass does, in plain words

The audit's protocol is `cowork_audit_protocol.md`, P1 to P10 (its lines 1 to 176). P8 runs two passes over a
portion: the blind pass first (done, in nine runs), then this one. **The second pass applies every type of known
problem in the catalogue `DEFECT_TYPES.md`, DT-1 to DT-27, across all 2,643 rows of the second portion (L2):** the
mechanical types as scripts over all rows, the review types row by row. It is written in runs: **this run, run 1,
classes every type and runs the mechanical ones over all 2,643 rows**; the later runs review the rows batch by
batch (the row list's `batch` column) against the review types. Each hit is matched against the blind pass's
findings (F-<run>-<n>, 212 of them) and either named as covered by one, or recorded as new. A hit that would change
a row's verdict is a disagreement with the blind pass, and goes to the audit's error estimate. Counting how often
each branch fires on a corpus (P4) is **not** part of this pass; it is a separate run that needs a build.

Before the pass, act 1 lands the Cowork side's waiting records in one commit.

**This instruction's path** is `records/cc/instructions/cc_instruction_audit_pass2_portion2_run1_2026_12_17.md`.

## 1. Rules for every act

1. **Nothing in the repository is changed** but: the files act 1 lands (as they are on disk, never edited); the
   sweep script you write, `tools/audit/specaudit/p2_pass2_sweep.py`, new; the five tables of act 5, new, in
   `tools/audit/specaudit/pass2_portion2/run1/`; and the report. No source file, test, golden, other tool, specification
   or record is edited. `STATUS.md` is not updated. No open-items row and no decisions-register entry is written: what
   would go to a row goes in the report. A new problem TYPE (a pattern, not an instance) is proposed in the report;
   `DEFECT_TYPES.md` is not edited.
2. **Never stage** `tools/audit/claude_md_finer_archive.json` (modified, not yours), nor any path that is modified or
   untracked when you start and is not named in act 1. Stage each file by its own path; never `git add -A` or a
   folder.
3. **The working-tree read rule.** Read files with the Read and Grep tools, not with shell text utilities; the shell
   is for `git`, for `python` on your sweep script and the check script, and for `python -c` on the tables you wrote
   (`CLAUDE.md`, its conventions, and `docs/rules/bash_rules.md`). Every command that may return non-zero ends with
   `; echo "exit:$?"`; large output goes to a file in your scratchpad, read with the Read tool.
4. **An enumeration is complete only over the whole tree it answers for** (the audit's rule 3, in
   `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2.2). Every mechanical pattern your script runs over the portion is also run
   over the whole tree its question concerns (`src/`, and `tools/batch_analyze.cpp` where a pattern concerns a caller),
   every hit outside the portion is listed and dispositioned in `remainder.csv`, and `patterns.csv` reconciles the
   counts: the tree's hits less the portion's equal the listed remainder. The portion's exclusion is written on exact
   paths (the 72 files of act 3's table; a hit anywhere in one of them is in scope, whether or not its line is a
   row's), and the remainder is
   derived from that same exclusion by the script, never from a list kept by hand. A mismatch at the code (the
   script's counts do not add up) is a STOP; an error in a table is corrected until the check script passes.
5. **A surprise is a STOP** (#13): where §2's checks do not give what they say, or the code contradicts a premise
   this instruction states, stop, write what you found in the report, make no commit after act 1 but the report's,
   and end.
6. **No table is changed after the freeze commit**, whatever the self-check finds; what it finds goes in the report.
7. **Every number in the report is read at its object** by the tool named beside it (the check script's count line,
   `git rev-parse`, `git hash-object`).
8. **The arm of every hit** is taken from `records/cowork/audit_settling/out/settle_reading_c.csv`, by the unit whose
   lines enclose the hit (`live`, `legacy-only` for a unit settled `exempt`, `unreached`), and `none` for a hit with
   no code place, with the adjudications' readings, which override the table and the rest of this rule, for every line
   of the files named (file-scope lines included):
   - the files under `src/composing/analysis/function/` and `src/composing/analysis/chord/chordslicedecoder.h` and
     `.cpp` are reached by no production path (this portion's adjudication, §1): `legacy-only` where the table says
     `exempt`, otherwise `unreached`;
   - `src/composing/analysis/key/keymodesequence.*`, `src/composing/analysis/section/jointkeydecision.*`,
     `src/composing/analysis/section/localmodulationdetector.*` and `src/composing/analysis/section/cadencekeyanchor.*`
     are `legacy-only`;
   - `detectOnsetSubBoundaries` and `detectBassMovementSubBoundaries` (`engravingbridge/regiontoneprimitives.cpp`,
     with their local types) are `legacy-only` (the first portion's adjudication, correction 2);
   - the joint arm's files (`src/composing/analysis/joint/`) are `live` where the table has no unit for the line.
   Elsewhere: a line inside a function or type the table does not list is `unreached`; a declaration in a header takes the arm
   of its definition; a file-scope line (an include, a file-scope constant) outside `joint/` takes `live` if any unit
   of its file is live, else `legacy-only` if any is exempt, else `unreached`.

## 2. What you read, and the first checks

**Reads:**
- `CLAUDE.md` and `STATUS.md` (your boot reads), and `CLAUDE.md`'s table "Read when the task touches it" as it
  directs;
- this instruction; `docs/rules/bash_rules.md`; `docs/rules/self_check.md`;
- `cowork_audit_protocol.md` lines 1 to 176, and `DEFECT_TYPES.md` whole (the catalogue: a type's row begins
  `| DT-<n> |`);
- `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2.2 (the audit's five rules);
- `cowork_spec_code_audit_adjudication_method.md` (the seven classes, for a new hit's proposed class);
- the blind pass: `tools/audit/specaudit/portion2/batch1/` to `batch9/` (its tables) and its nine reports,
  `records/cc/reports/cc_report_audit_portion2_batch1_2026_12_17.md` to `…_batch9_2026_12_17.md`;
- the adjudication (landed by act 1): `records/cowork/audit_portion2/adjudication_portion2_2026_12_17.md` and its
  `.csv`, the P6 record beside it, and the rulings log's entries of 2026-12-17, 22:49
  and 22:52 (`records/cowork/rulings/cowork_rulings_log.md`, its last two entries);
- `tools/audit/specaudit/portion2_rows.csv` (the 2,643 rows) and the specaudit inventory tables beside it
  (`specaudit_*.csv`, `tag_table.csv`, `unit_tag_table.csv`, `outside_unit_tag_table.csv`), for the mechanical
  patterns;
- `records/cowork/audit_settling/out/settle_reading_c.csv` (rule 8);
- `tools/param_manifest.json` (the parameter manifest), for DT-2, and `tools/batch_analyze.cpp` where a pattern
  concerns a caller;
- the specifications, at the statements a hit needs: `cowork_derived_specification_l2_2026_10_10.md`, and beside it
  the L0/L1 and L3 specifications;
- the code: the portion's 72 files, listed in act 3, and any other file under `src/` a hit takes you to.

**First checks, in order; any that fails is a STOP:**
1. **This file's banner** records a fresh reader's check (above). Otherwise STOP before any other act.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `0fc996936a8d2ce019436ef07cb54f16f7fc87ce`, and
   `git remote -v` shows no push URL for `upstream` other than a disabled one.
3. `python tools/audit/size_cap_check.py; echo "exit:$?"` and
   `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"` each exit 0.
4. `git hash-object -w` on this instruction: write its result in the report (this file cannot carry its own hash).
5. `git hash-object` gives these blobs on disk, each in its own call:

   | Path | Blob | State |
   |---|---|---|
   | `records/cowork/rulings/cowork_rulings_log.md` | `0dd41686d1af088d1e12707b4a19643caded0f12` | modified |
   | `records/cowork/progress.md` | `3502cae58b4a9857cd46e58246b07e2623e825bc` | modified |
   | `records/cowork/audit_portion2/adjudication_portion2_2026_12_17.md` | `d4638a911a4a99a8727deed2542312d7578d2885` | untracked |
   | `records/cowork/audit_portion2/adjudication_portion2_2026_12_17.csv` | `32838b5e3511e39e4a3537a1d35a4722901c9b37` | untracked |
   | `records/cowork/audit_portion2/p6_sample_check_portion2_2026_12_17.md` | `5ced7fcdfba4e0abcae82cdf787174f219ab30c5` | untracked |
   | `records/cowork/audit_portion2/p6_sample_check_portion2_2026_12_17.csv` | `bcb5ab4cb5f96f733116ec2557abaac2ade6310b` | untracked |
   | `records/cowork/audit_portion2/p6_sample_addresses_seed_27182818.txt` | `e7d4b15a54ad9aedf2154bd37a100ef122c8f230` | untracked |
   | `records/cowork/audit_portion2/withholding_settlement_batch9_2026_12_17.md` | `4c8b07c79a3c642ebc072b7efc0e56978f06c490` | untracked |
   | `records/cowork/audit_portion2/p2_pass2_check.py` | `d6d0349888e57ea50248baa5edf88fec00795346` | untracked |
   | this instruction | check 4's blob | untracked |

6. `git ls-files -m -- src/` and `git ls-files -o --exclude-standard -- src/` list nothing, and
   `git ls-files -- tools/audit/specaudit/pass2_portion2/` lists nothing.
7. Make an empty folder in your scratchpad and run
   `python -I records/cowork/audit_portion2/p2_pass2_check.py --repo . --commit HEAD --run 1 --out <that folder>; echo "exit:$?"`:
   it exits 2 (no tables), which shows it runs.

## 3. The acts, in order

### Act 1 — land the waiting records

Stage the ten paths of check 5's table, each by its own path, and nothing else; `git diff --cached --stat` shows ten
files, eight of them new. Commit with the subject `record: the second portion's P6 check and adjudication, its rulings
of 2026-12-17 22:49 and 22:52, run 9's withholding record, and the second pass's check script and first dispatch`, push to `origin`, and check that
`git rev-parse HEAD` and `git rev-parse origin/master` agree. Record the commit's hash: it is **the landing commit**.

### Act 2 — read

Read §2's reads, the catalogue whole before the blind pass's tables. Write nothing yet.

### Act 3 — the mechanical types, by script

**The portion's 72 files** (rule 4's scope):

| # | File |
|---|---|
| 1 | `src/composing/analysis/chord/analysisutils.h` |
| 2 | `src/composing/analysis/chord/chordanalyzer.cpp` |
| 3 | `src/composing/analysis/chord/chordanalyzer.h` |
| 4 | `src/composing/analysis/chord/chorddiagnose.cpp` |
| 5 | `src/composing/analysis/chord/chordpostpasses.cpp` |
| 6 | `src/composing/analysis/chord/chordslicedecoder.cpp` |
| 7 | `src/composing/analysis/chord/chordslicedecoder.h` |
| 8 | `src/composing/analysis/chord/postscoringgates.cpp` |
| 9 | `src/composing/analysis/decode/chordpathdecoder.h` |
| 10 | `src/composing/analysis/engravingbridge/regiontonecollector.cpp` |
| 11 | `src/composing/analysis/engravingbridge/regiontoneprimitives.cpp` |
| 12 | `src/composing/analysis/engravingbridge/spellingview.cpp` |
| 13 | `src/composing/analysis/engravingbridge/spellingview.h` |
| 14 | `src/composing/analysis/function/forwardoverride.cpp` |
| 15 | `src/composing/analysis/function/forwardoverride.h` |
| 16 | `src/composing/analysis/function/functionprogression.cpp` |
| 17 | `src/composing/analysis/function/functionprogression.h` |
| 18 | `src/composing/analysis/function/functionrelationallabel.cpp` |
| 19 | `src/composing/analysis/function/functionrelationallabel.h` |
| 20 | `src/composing/analysis/function/functionresolver.cpp` |
| 21 | `src/composing/analysis/function/functionresolver.h` |
| 22 | `src/composing/analysis/function/harmonicfunctionlayer.cpp` |
| 23 | `src/composing/analysis/function/harmonicfunctionlayer.h` |
| 24 | `src/composing/analysis/function/tonicizationlabeler.cpp` |
| 25 | `src/composing/analysis/function/tonicizationlabeler.h` |
| 26 | `src/composing/analysis/harmony/harmonicsegmenter.cpp` |
| 27 | `src/composing/analysis/harmony/harmonicsegmenter.h` |
| 28 | `src/composing/analysis/joint/jointadapter.cpp` |
| 29 | `src/composing/analysis/joint/jointadapter.h` |
| 30 | `src/composing/analysis/joint/jointdecoder.cpp` |
| 31 | `src/composing/analysis/joint/jointdecoder.h` |
| 32 | `src/composing/analysis/joint/jointembeddedartifacts.cpp` |
| 33 | `src/composing/analysis/joint/jointembeddedartifacts.h` |
| 34 | `src/composing/analysis/joint/jointnotationrecord.h` |
| 35 | `src/composing/analysis/joint/jointprimitives.cpp` |
| 36 | `src/composing/analysis/joint/jointprimitives.h` |
| 37 | `src/composing/analysis/joint/jointtables.cpp` |
| 38 | `src/composing/analysis/joint/jointtables.h` |
| 39 | `src/composing/analysis/joint/jointweights.cpp` |
| 40 | `src/composing/analysis/joint/jointweights.h` |
| 41 | `src/composing/analysis/joint/labelclass.cpp` |
| 42 | `src/composing/analysis/joint/labelclass.h` |
| 43 | `src/composing/analysis/key/keymodeanalyzer.cpp` |
| 44 | `src/composing/analysis/key/keymodeanalyzer.h` |
| 45 | `src/composing/analysis/key/keymodesequence.cpp` |
| 46 | `src/composing/analysis/key/keymodesequence.h` |
| 47 | `src/composing/analysis/key/keyresolver.cpp` |
| 48 | `src/composing/analysis/key/keyresolver.h` |
| 49 | `src/composing/analysis/key/modepriorpresets.cpp` |
| 50 | `src/composing/analysis/key/modepriorpresets.h` |
| 51 | `src/composing/analysis/region/harmonicrhythm.h` |
| 52 | `src/composing/analysis/region/regionanalyzer.cpp` |
| 53 | `src/composing/analysis/region/regionanalyzer.h` |
| 54 | `src/composing/analysis/region/sparsechordrefinement.cpp` |
| 55 | `src/composing/analysis/region/sparsechordrefinement.h` |
| 56 | `src/composing/analysis/scoreharvest/metricweights.cpp` |
| 57 | `src/composing/analysis/scoreharvest/metricweights.h` |
| 58 | `src/composing/analysis/section/cadencekeyanchor.cpp` |
| 59 | `src/composing/analysis/section/cadencekeyanchor.h` |
| 60 | `src/composing/analysis/section/jointkeydecision.cpp` |
| 61 | `src/composing/analysis/section/jointkeydecision.h` |
| 62 | `src/composing/analysis/section/localmodulationdetector.cpp` |
| 63 | `src/composing/analysis/section/localmodulationdetector.h` |
| 64 | `src/composing/analysis/section/sectionanalyzer.cpp` |
| 65 | `src/composing/analysis/section/sectionanalyzer.h` |
| 66 | `src/composing/analysis/section/sectionrecordadapter.cpp` |
| 67 | `src/composing/analysis/section/sectionrecordadapter.h` |
| 68 | `src/composing/analysis/types/analysistypes.h` |
| 69 | `src/composing/analyzed_section.h` |
| 70 | `src/notation/internal/notationcomposingbridge.cpp` |
| 71 | `src/notation/internal/notationcomposingbridge.h` |
| 72 | `src/notation/internal/notationcomposingbridgehelpers.cpp` |

1. For each catalogue type, decide whether it is **MECHANICAL** here (its row says a script finds its candidates, and
   its shape can occur in the portion's code), **REVIEW** (judged row by row, in the later runs), or
   **NOT-APPLICABLE** (its subject is not in this portion: for example a git procedure, a Python instrument, a
   register, a document's numbers). State the reason for each in `catalog.csv`. A type the catalogue marks scriptable
   but whose script needs a measurement (DT-7, DT-14) is NOT-APPLICABLE here, with the reason "P4's separate run".
   The first portion's second pass classed the types too (`tools/audit/specaudit/pass2_portion1/catalog.csv`); you
   may read it, and where you class a type otherwise here, say why in its reason.
2. Write `tools/audit/specaudit/p2_pass2_sweep.py`, one script for every MECHANICAL type. It reads the tree with
   `git grep` and `git show` at the landing commit (never the working tree), takes the portion's rows from
   `portion2_rows.csv`, runs each pattern over the portion and over the whole tree (rule 4), and writes
   `patterns.csv` and `remainder.csv` to the tables' folder and its candidate list to your scratchpad. It fails loudly (non-zero exit,
   a message) if any pattern cannot run; it never skips one in silence. `tools/audit/gen_signature_sweep.py` serves
   the earlier layer inventories and is not changed; the first portion's `tools/audit/specaudit/pass2_sweep.py` may
   be read and its patterns reused, and is not changed.
3. Read every candidate at its line. A candidate that is a real instance of the type is a hit; one that is not is
   left out, and the count of candidates read and dropped is given per type in the report.

### Act 4 — the review types, classed only

This run reviews no row. For each REVIEW type, write its `catalog.csv` line with `0` rows checked and `0` hits, and
in its reason the shape it looks for in this portion's rows, so that the later runs apply the same test. The later
runs review the rows batch by batch.

### Act 5 — the five tables, and the check

All five in `tools/audit/specaudit/pass2_portion2/run1/`, UTF-8, comma-separated, one header line, fields with a comma
quoted:

- `catalog.csv` — `dt,kind,rows_checked,hits,script,reason`: one line for each of DT-1 to DT-27. `kind` is
  `MECHANICAL`, `REVIEW` or `NOT-APPLICABLE`; `script` is `tools/audit/specaudit/p2_pass2_sweep.py` on a MECHANICAL
  line and `-` otherwise; a MECHANICAL line has `2643` rows checked; a REVIEW or NOT-APPLICABLE line has `0` and `0`.
- `hits.csv` — `hit,dt,address,where,text,covered_by,arm,proposed_class`: numbered `H-1-1`, `H-1-2`, … in order.
  `address` is the row's address exactly as in the blind pass's `verdicts.csv` (`<file>:<line>:<kind>:<n>`), or `-`
  for a hit outside the rows; `where` is one or more `<path>:<line>` joined by `;`, or `-`. `text` is one plain
  sentence a reader who does not know the code can follow. `covered_by` is the finding or findings that
  already state this instance (`F-2-9;F-8-3`, ids of the blind pass), or `NEW`. `arm` by rule 8. `proposed_class` is `-` for a covered hit; for a NEW one,
  the class of the adjudication method (`1` to `7`), `NOT-ADJUDICABLE`, or `APPARATUS` for a hit about the project's
  own tools or records (D-438); such a hit names a place under `src/` or `tools/`, and one whose only place is
  a record or a root document goes in the report, not in the table.
- `patterns.csv` — `pattern,dt,regex,tree_hits,scope_hits,remainder`, numbered `P-1`, `P-2`, …; every MECHANICAL type
  has at least one.
- `remainder.csv` — `pattern,where,disposition`: one line per hit outside the portion, with what it is.
- `disagreements.csv` — `address,pass1_verdict,pass2_verdict,dt,hit`: one line per row where a hit means the row's
  verdict should be another word of its family (for example a constant the blind pass called ESTABLISHED that DT-3
  shows to be a copy agreeing only by history). `pass1_verdict` as in the blind pass's `verdicts.csv`;
  `pass2_verdict` is a word of the row's family (`UNCLEAR` allowed for a derived row, never for a constant: the
  ruling of 2026-12-16, 20:39). The adjudication's corrections (its §1 and §4) are already recorded and are not
  repeated here.

Then run `python -I records/cowork/audit_portion2/p2_pass2_check.py --repo . --commit HEAD --run 1 --out
tools/audit/specaudit/pass2_portion2/run1 > "<scratchpad>/check.txt" 2>&1; echo "exit:$?"`. Correct every problem it
prints in your tables and run it again, until it exits 0. Its last line is the count line.

### Act 6 — the freeze commit

Commit exactly these paths: `tools/audit/specaudit/p2_pass2_sweep.py` and the five tables. Subject: `audit: the
second pass over the second portion, run 1, every catalogue type classed and the mechanical ones over 2,643 rows,
frozen before the self-check`. Push, and check the
refs agree.

## After the freeze commit

### Act 7 — the self-check

Carry out `CLAUDE.md`'s self-check (`docs/rules/self_check.md`) on what this pass wrote. **Change no table.** Write what
it finds in the report.

### Act 8 — the report, and its commit

Write `records/cc/reports/cc_report_audit_pass2_portion2_run1_2026_12_17.md`: the start time and the Python version; each
first check's result; the landing commit's and the freeze commit's hashes; per catalogue type its kind, rows checked,
candidates read and dropped, and hits (new and covered); every NEW hit with its proposed class; every disagreement,
and the count of disagreements over 2,643 rows (it feeds the audit's error estimate, P6); new problem types proposed;
what would go to open-items rows; the check script's last line, verbatim; the self-check; and what did not happen.
Commit the report alone (subject `report: the audit's second pass over the second portion, run 1, 2026-12-17`), push, and
check the refs. If a STOP ended the run, the report says where, and it is the only commit after act 1 (or the only
commit, if the STOP came before act 1).

### What this pass does not do

It counts no branch's fires, runs no build, test or measurement, changes no code, specification, catalogue or record
but those named in §1, writes no open-items row, reviews no row against a REVIEW type (the later runs
do), decides no class (it proposes), and certifies nothing: the portion's certification waits on the later runs,
P4's run and the user.
