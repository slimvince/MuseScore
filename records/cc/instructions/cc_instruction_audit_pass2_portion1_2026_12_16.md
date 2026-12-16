# CC instruction — the audit's second pass over its first portion: every catalogue type applied to every row (P8, item 2), then the freeze commit

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** The portion's first pass, written again by Opus, passed
> its sample check (0 disagreements in 120 rows), and its 79 findings are adjudicated and ruled (the rulings log,
> 2026-12-16, 16:35). This is the second of P8's two runs. **It is not blind:** you read the catalogue, the first
> pass's tables and the adjudication. **Use no subagent:** every hit and every reading is written by this session.
>
> **Checked before release by the writer:** the check script was run on made-up tables, one valid and one with
> planted errors, and found every planted error. **Checked by a fresh reader:** yes, 2026-12-16 17:15, before
> landing. It found five points (where the candidate list goes, the arm of rows the settling table lists no unit for,
> hits on records, UNCLEAR as a second-pass word, a MECHANICAL line's rows checked); all five are fixed, in this file
> and the check script. Nothing changed after that but these fixes. Run this instruction only if this banner records a fresh
> reader's check and says which changes, if any, came after it.

## 0. What this pass does, in plain words

The audit's protocol is `cowork_audit_protocol.md`, P1 to P10 (its lines 1 to 176). P8 runs two passes over a
portion: the blind pass first (done), then this one. **This pass applies every type of known problem in the catalogue
`DEFECT_TYPES.md`, DT-1 to DT-26, across all 293 rows of the first portion:** the mechanical types as scripts over all
rows, the review types row by row. Each hit is matched against the findings already made (F-1 to F-79) and either
named as covered by one, or recorded as new. A hit that would change a row's verdict is a disagreement with the first
pass, and goes to the audit's error estimate. Counting how often each branch fires on a corpus (P4) is **not** part
of this pass; it is a separate run that needs a build.

Before the pass, act 1 lands the Cowork side's waiting records in one commit.

**This instruction's path** is `records/cc/instructions/cc_instruction_audit_pass2_portion1_2026_12_16.md`.

## 1. Rules for every act

1. **Nothing in the repository is changed** but: the files act 1 lands (as they are on disk, never edited); the
   sweep script you write, `tools/audit/specaudit/pass2_sweep.py`, new; the five tables of act 5, new, in
   `tools/audit/specaudit/pass2_portion1/`; and the report. No source file, test, golden, other tool, specification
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
   paths (the 14 files of §2 at the rows' lines), and the remainder is derived from that same exclusion by the script,
   never from a list kept by hand. A mismatch is a STOP.
5. **A surprise is a STOP** (#13): where §2's checks do not give what they say, or the code contradicts a premise
   this instruction states, stop, write what you found in the report, make no commit after act 1 but the report's,
   and end.
6. **No table is changed after the freeze commit**, whatever the self-check finds; what it finds goes in the report.
7. **Every number in the report is read at its object** by the tool named beside it (the check script's count line,
   `git rev-parse`, `git hash-object`).
8. **The arm of every hit** is taken from `records/cowork/audit_settling/out/settle_reading_c.csv`, by the unit whose
   lines enclose the hit (`live`, `legacy-only` for a unit settled `exempt`, `unreached`), and `none` for a hit with
   no code place. The joint arm's files (`src/composing/analysis/joint/`) are live where the table has no unit for
   the line (ARCHITECTURE.md: the joint estimator is production on both surfaces). The adjudication record's two
   corrections stand: `detectOnsetSubBoundaries` and `detectBassMovementSubBoundaries` are legacy-only, whatever the
   table says. A line inside a function or type the table does not list is `unreached`; a declaration in a header
   takes the arm of its definition; a file-scope line (an include, a file-scope constant) outside `joint/` takes
   `live` if any unit of its file is live, else `legacy-only` if any is exempt, else `unreached`.

## 2. What you read, and the first checks

**Reads:**
- `CLAUDE.md` and `STATUS.md` (your boot reads), and `CLAUDE.md`'s table "Read when the task touches it" as it
  directs;
- this instruction; `docs/rules/bash_rules.md`; `docs/rules/self_check.md`;
- `cowork_audit_protocol.md` lines 1 to 176, and `DEFECT_TYPES.md` whole (the catalogue: a type's row begins
  `| DT-<n> |`);
- `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2.2 (the audit's five rules);
- `cowork_spec_code_audit_adjudication_method.md` (the seven classes, for a new hit's proposed class);
- the first pass: `tools/audit/specaudit/rewrite1_portion1/` (its five tables) and
  `records/cc/reports/cc_report_audit_rewrite1_portion1_2026_12_16.md`;
- the adjudication: `records/cowork/audit_rewrite1/adjudication_rewrite1_portion1_2026_12_16.md` and its `.csv`, and
  the rulings log's entry of 2026-12-16, 16:35 (`records/cowork/rulings/cowork_rulings_log.md`, its last entry);
- `tools/audit/specaudit/portion1_rows.csv` (the 293 rows) and the specaudit inventory tables beside it
  (`specaudit_*.csv`, `tag_table.csv`, `unit_tag_table.csv`), for the mechanical patterns;
- `records/cowork/audit_settling/out/settle_reading_c.csv` (rule 8);
- `tools/param_manifest.json` (the parameter manifest), for DT-2;
- the specifications, at the statements a hit needs: `cowork_derived_specification_l0_l1_2026_09_03.md` and, beside
  it, the L2 specification;
- the code: the portion's 14 files (`src/composing/analysis/engravingbridge/regiontonecollector.h`,
  `.../engravingbridge/regiontoneprimitives.cpp`, `.../joint/jointdecoder.cpp`, `.../joint/jointdecoder.h`,
  `.../joint/jointfactadapter.cpp`, `.../joint/jointfactadapter.h`, `.../notemodel/note_model.cpp`,
  `.../notemodel/note_model.h`, `.../scoreharvest/metricweights.cpp`, `.../scoreharvest/metricweights.h`,
  `.../section/sectionrecordadapter.cpp`, `.../slicing/slicer.cpp`, `.../slicing/slicer.h`, all under
  `src/composing/analysis/`, and `src/notation/internal/notationcomposingbridgehelpers.h`), and any other file under
  `src/` a hit takes you to.

**First checks, in order; any that fails is a STOP:**
1. **This file's banner** records a fresh reader's check (above). Otherwise STOP before any other act.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `59a4dca7683102710cbbe8c9286f08eff8a6f8c7`, and
   `git remote -v` shows no push URL for `upstream` other than a disabled one.
3. `python tools/audit/size_cap_check.py; echo "exit:$?"` and
   `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"` each exit 0.
4. `git hash-object -w` on this instruction: write its result in the report (this file cannot carry its own hash).
5. `git hash-object` gives these blobs on disk:

   | Path | Blob | State |
   |---|---|---|
   | `records/cowork/rulings/cowork_rulings_log.md` | `12ef71481958007a2d2097a13c56f2ef0fdb05bb` | modified |
   | `records/cowork/progress.md` | `fbe2fe267df55628ce6dec3f1ce8758d34115dae` | modified |
   | `records/cowork/audit_rewrite1/adjudication_rewrite1_portion1_2026_12_16.md` | `c42dc1bb89f3834eda3f6e7c79c1385ca0c6cb49` | untracked |
   | `records/cowork/audit_rewrite1/adjudication_rewrite1_portion1_2026_12_16.csv` | `d7e9bfea678e1dd90167babfc950b3b0f0c7977a` | untracked |
   | `records/cowork/audit_pass2/pass2_check.py` | `deee7840b43fcc0e1bb35d985eb2726bfafb6956` | untracked |
   | this instruction | check 4's blob | untracked |

6. `git ls-files -m -- src/` and `git ls-files -o --exclude-standard -- src/` list nothing, and the folder
   `tools/audit/specaudit/pass2_portion1/` does not exist.
7. Make an empty folder in your scratchpad and run
   `python -I records/cowork/audit_pass2/pass2_check.py --repo . --commit HEAD --out <that folder>; echo "exit:$?"`:
   it exits 2 (no tables), which shows it runs.

## 3. The acts, in order

### Act 1 — land the waiting records

Stage the six paths of check 5's table, each by its own path, and nothing else; `git diff --cached --stat` shows six
files, four of them new. Commit with the subject `record: the adjudication of the first portion's findings, its
rulings of 2026-12-16 16:35, the second pass's check script and dispatch`, push to `origin`, and check that
`git rev-parse HEAD` and `git rev-parse origin/master` agree. Record the commit's hash: it is **the landing commit**.

### Act 2 — read

Read §2's reads, the catalogue whole before the first pass's tables. Write nothing yet.

### Act 3 — the mechanical types, by script

1. For each catalogue type, decide whether it is **MECHANICAL** here (its row says a script finds its candidates, and
   its shape can occur in the portion's code), **REVIEW** (judged row by row), or **NOT-APPLICABLE** (its subject is
   not in this portion: for example a git procedure, a Python instrument, a register, a document's numbers). State the
   reason for each in `catalog.csv`. A type the catalogue marks scriptable but whose script needs a measurement (DT-7,
   DT-14) is NOT-APPLICABLE here, with the reason "P4's separate run".
2. Write `tools/audit/specaudit/pass2_sweep.py`, one script for every MECHANICAL type. It reads the tree with
   `git grep` and `git show` at the landing commit (never the working tree), takes the portion's rows from
   `portion1_rows.csv`, runs each pattern over the portion and over the whole tree (rule 4), and writes
   `patterns.csv` and `remainder.csv` to the tables' folder and its candidate list to your scratchpad. It fails loudly (non-zero exit,
   a message) if any pattern cannot run; it never skips one in silence. `tools/audit/gen_signature_sweep.py` serves
   the earlier layer inventories and is not changed.
3. Read every candidate at its line. A candidate that is a real instance of the type is a hit; one that is not is
   left out, and the count of candidates read and dropped is given per type in the report.

### Act 4 — the review types, row by row

For each REVIEW type, take every one of the 293 rows where the type's shape can occur, read it at the code, and
record in `catalog.csv` how many rows were checked. Every instance is a hit. Where the type's shape cannot occur in a
row (a type about a comparison of scales has nothing to say of an include line), that row is not counted as checked.

### Act 5 — the five tables, and the check

All five in `tools/audit/specaudit/pass2_portion1/`, UTF-8, comma-separated, one header line, fields with a comma
quoted:

- `catalog.csv` — `dt,kind,rows_checked,hits,script,reason`: one line for each of DT-1 to DT-26. `kind` is
  `MECHANICAL`, `REVIEW` or `NOT-APPLICABLE`; `script` is `tools/audit/specaudit/pass2_sweep.py` on a MECHANICAL line
  and `-` otherwise; a MECHANICAL line has `293` rows checked; a NOT-APPLICABLE line has `0` and `0`.
- `hits.csv` — `hit,dt,address,where,text,covered_by,arm,proposed_class`: numbered `H-1`, `H-2`, … in order.
  `address` is the row's address exactly as in the first pass's `verdicts.csv` (`<file>:<line>:<kind>:<n>`), or `-`
  for a hit outside the rows; `where` is one or more `<path>:<line>` joined by `;`, or `-`. `text` is one plain
  sentence a reader who does not know the code can follow. `covered_by` is the finding or findings (`F-12;F-52`) that
  already state this instance, or `NEW`. `arm` by rule 8. `proposed_class` is `-` for a covered hit; for a NEW one,
  the class of the adjudication method (`1` to `7`), `NOT-ADJUDICABLE`, or `APPARATUS` for a hit about the project's
  own tools or records (D-438); such a hit names a place under `src/` or `tools/`, and one whose only place is
  a record or a root document goes in the report, not in the table.
- `patterns.csv` — `pattern,dt,regex,tree_hits,scope_hits,remainder`, numbered `P-1`, `P-2`, …; every MECHANICAL type
  has at least one.
- `remainder.csv` — `pattern,where,disposition`: one line per hit outside the portion, with what it is.
- `disagreements.csv` — `address,rewrite_verdict,pass2_verdict,dt,hit`: one line per row where a hit means the row's
  verdict should be another word of its family (for example a constant the first pass called ESTABLISHED that DT-3
  shows to be a copy agreeing only by history). `rewrite_verdict` as in `verdicts.csv`; `pass2_verdict` is a word of
  the row's family, `UNCLEAR` allowed for a constant or a derived row.

Then run `python -I records/cowork/audit_pass2/pass2_check.py --repo . --commit HEAD --out
tools/audit/specaudit/pass2_portion1 > "<scratchpad>/check.txt" 2>&1; echo "exit:$?"`. Correct every problem it
prints in your tables and run it again, until it exits 0. Its last line is the count line.

### Act 6 — the freeze commit

Commit exactly these paths: `tools/audit/specaudit/pass2_sweep.py` and the five tables. Subject: `audit: the second
pass over the first portion, every catalogue type over 293 rows, frozen before the self-check`. Push, and check the
refs agree.

## After the freeze commit

### Act 7 — the self-check

Carry out `CLAUDE.md`'s self-check (`docs/rules/self_check.md`) on what this pass wrote. **Change no table.** Write what
it finds in the report.

### Act 8 — the report, and its commit

Write `records/cc/reports/cc_report_audit_pass2_portion1_2026_12_16.md`: the start time and the Python version; each
first check's result; the landing commit's and the freeze commit's hashes; per catalogue type its kind, rows checked,
candidates read and dropped, and hits (new and covered); every NEW hit with its proposed class; every disagreement,
and the count of disagreements over 293 rows (it feeds the audit's error estimate, P6); new problem types proposed;
what would go to open-items rows; the check script's last line, verbatim; the self-check; and what did not happen.
Commit the report alone (subject `report: the audit's second pass over the first portion, 2026-12-16`), push, and
check the refs. If a STOP ended the run, the report says where, and it is the only commit after act 1 (or the only
commit, if the STOP came before act 1).

### What this pass does not do

It counts no branch's fires, runs no build, test or measurement, changes no code, specification, catalogue or record
but those named in §1, writes no open-items row, decides no class (it proposes), and certifies nothing: the portion's
certification waits on P4's run and the user.
