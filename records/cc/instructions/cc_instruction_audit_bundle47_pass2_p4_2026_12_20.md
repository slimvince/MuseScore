# CC instruction: the audit's paste 2 over its portions 4 to 7: the catch-up rows' blind verdicts, the second pass over every row, and P4 over every branch, in parallel waves with two freeze commits

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** Verdicts and hits are written by Opus (the user's
> ruling of 2026-12-16, 09:05); the P4 run's mechanical pieces run on Sonnet (`model: sonnet`) as that ruling allows.
> **Parallel by design** (the user's rule of 2026-12-18, 22:28, and the user's approval of 2026-12-19, 22:49, to put
> more work in each dispatch): this session writes no verdict, hit or prediction itself. It lands the waiting records
> and the catch-up row list (act 1), then runs **phase I**: 37 subagents in four waves of at most ten (seven catch-up
> batches give blind verdicts, the sweep runs the catalogue's mechanical types by script, 28 batches review the row
> list's rows, and the P4 drivers piece lists the drivers); **freeze 1**. Then **phase II**: seven catch-up review
> batches with the Python predictions; then the C++ predictions and the wraps; the predictions commit; the counter's
> proof and commit; the counts, as K processes at once; **freeze 2**; the counter removed. Pieces share no file they write, so none waits for another; only steps
> that truly depend on each other are in sequence, and each place where one writer must stay alone says why.
>
> **Partly blind.** The seven catch-up blind batches (phase I, act 2) are a blind pass: they read only this file's
> §C (its line range is in act 2's brief), the blind dispatch's lines 1 to 771, and what that dispatch's §2 allows.
> Everything else in this run reads the catalogue, the blind tables, the adjudication and the rulings.
> **Read this file in two parts:** lines 1 to the line before the heading "After freeze 2" first, and the rest
> only after act 12's commit (freeze 2).
>
> **Checked before release by the writer:** the catch-up row script was run on a clone of the repository at the start
> commit, with the fixed generator in its working tree, and gave the expected output and blob; every check script
> (the catch-up blind check, the second pass's check for the sweep, a row batch, a portion-7 batch, a catch-up batch
> and `all`, and the P4 check) was run on made-up tables, one valid set and one with planted errors, and found every
> planted error; the P4 branch counter was run under Python 3.14 on a toy file (every count verified by hand) and on
> two of the tools' own tests; the driver runner and the merge script were run with a stand-in for batch_analyze.
> **Checked by fresh readers:** see the record below, which the Cowork side fills in. Run this instruction only
> if the first records the check and the second does not read `PENDING`.
>
> **Fresh reader's check:** RECORDED, 2026-12-20. A first fresh reader checked every blob, count, line range, path
> and cited code place against a clone at the start commit, ran the catch-up script (same output and blob) and the
> checks on made-up tables, and found eleven points of the first kind (batch_analyze's dump reading a destroyed
> counter, rule 5 sending a STOP to a section not yet read, act 2's line range, act 3 and act 7 looser than the P4
> check, Windows paths in driver commands, blind batches sharing a scratchpad, portion 1's L0 rows losing their
> verdict, three owed items feeding the error estimate, a comment matched to the wrong finding, the counter's cache
> size, and two steps in sequence without a reason) and sixteen wording points; all were corrected.
> Second reader: RECORDED, 2026-12-20. A second fresh reader checked the corrections only and found two first-kind points (batch_analyze's standard path bypasses atexit, so the count dump is also written by hand before the hard exit; P and Q pieces read drivers.csv and the audit tables with the Read tool) and six smaller points; all were corrected and the changed scripts re-tested.

## 0. What this run does, in plain words

The audit's protocol is `cowork_audit_protocol.md`, P1 to P10 (its lines 1 to 176). The blind pass over portions 4
to 7 (P8 item 1) is frozen at `0e3ad0b416` (7,070 rows in 28 row batches, 101 statements in batches 4.S and 7.S,
370 findings `F-<batch>-<n>`), its P6 samples passed, and the user ruled its adjudication on 2026-12-20, 09:05 (the
rulings log). This run does the rest of the four portions' audit but the user's sign-off:

1. **The catch-up rows' blind verdicts.** Act 1's script lists **682 catch-up rows** in
   `tools/audit/specaudit/bundle47_catchup_rows.csv`, in seven batches `<portion>.C1`: the 175 Python literals
   0.0 and 1.0 the inventory generator skipped until its fix (ruled 2026-12-20, 09:05; part `float`); rows the blind
   pass sent to another of the four portions, and rows the adjudication moves from the certified portions (part
   `moved`); rows the blind pass sent back to L1, L2 or L3 (part `back`, portions 1, 2, 3); and the rows of eight
   units the settling step had exempted (part `unit`). Each batch gives every row a blind verdict, as the blind pass
   did (§C).
2. **The second pass (P8 item 2, the catalogue)** over the row list's 7,070 rows (the sweep and 28 review batches,
   phase I) and over the 682 catch-up rows (seven catch-up review batches, phase II, after their blind verdicts are
   frozen). Each instance of a catalogued problem type is a **hit**, matched against the findings and either named
   as covered or recorded as new; a hit that changes a row's verdict is a **disagreement**, which feeds the error
   estimate (P6).
3. **P4: how often each branch fires.** 3,200 branch rows: **799 C++ rows under `src/`** (786 of the row list and 13
   of the catch-up part `unit`), counted on the Bach chorales (A) and the large scores (B) through the in-app paths,
   and on the drivers (D) through the counter compiled into batch_analyze; **699 C++ rows of
   `tools/batch_analyze.cpp`**, counted on the drivers (D); and **1,702 Python rows** of the measurement tools,
   counted on the drivers (D) by a branch counter under Python 3.14's `sys.monitoring`
   (`records/cowork/audit_p4/p4_pybranch.py`). The drivers are standard runs of the tools, listed by one piece in
   `drivers.csv` and run K at once. The predictions are committed before anything is counted. (The 121 rows of
   `emitImplodedChordTrack` that part `moved` takes from the third portion were counted by that portion's P4 on code
   unchanged since, and are not counted again; the rows of parts `moved` and `back` that come from the row list are
   counted under their address there.)

**The catalogue's classing for this run** (the check script holds it): **MECHANICAL (8), the sweep:** DT-3, DT-4,
DT-5, DT-12, DT-16, DT-26, DT-27, DT-32 (DT-32, old layer numbering, and DT-26's widening to "tests only" claims
made without searching the batch tool, were added on 2026-12-19, 10:58). **REVIEW (15), every review batch:** DT-1,
DT-2, DT-6, DT-8, DT-9, DT-10, DT-17, DT-19, DT-21, DT-22, DT-23, DT-28, DT-29, DT-30, DT-31; **and in the batches of
portion 7 (7.1 to 7.18 and 7.C1) also** DT-15, DT-24 and DT-25, whose subjects are instruments, which portion 7's rows
are. **NOT-APPLICABLE (6):** DT-7 and DT-14 (this run's P4 counts them), DT-11, DT-13, DT-18, DT-20 (their subjects
are documents, registers, git procedures or instructions).

**This instruction's path** is `records/cc/instructions/cc_instruction_audit_bundle47_pass2_p4_2026_12_20.md`.

## 1. Rules for every act (they bind the session and every subagent)

1. **Nothing in the repository is changed** but: act 1's files, as they are on disk, never edited; the catch-up row
   list act 1 writes; the sweep's script `tools/audit/specaudit/bundle47_pass2_sweep.py`, new; the tables this
   instruction names, new, in `tools/audit/specaudit/bundle47_catchup/<p>.C1/`, `tools/audit/specaudit/pass2_bundle47/<piece>/`
   and `tools/audit/specaudit/p4_bundle47/`; from act 7 to act 14 only, the counter (pieces W and T, §6.4 and §6.5, and
   the session's fixes of a wrap the build refuses, each listed in the report), all of it removed in act 14; and the
   report. No other source file, test, golden, tool, specification or record is
   edited. `STATUS.md` is not updated. No open-items row and no decisions-register entry is written: what would go to
   a row goes in the report. A new problem TYPE is proposed in the report; `DEFECT_TYPES.md` is not edited.
2. **Never stage** `tools/audit/claude_md_finer_archive.json` (modified, not yours), nor any path that is modified or
   untracked when you start and is not named here. Stage each file by its own path; never `git add -A` or a folder.
3. **The working-tree read rule.** Read files with the Read and Grep tools, not with shell text utilities; the shell
   is for `git`, for `python` on this run's scripts (and `python -c` read-only on tables, this run's and the blind
   pass's committed ones; where a hook refuses one, use the Read tool), for builds, tests and the counts as acts 7 to
   14 say, for `date` and `mkdir`, and for the copies and deletions the acts name (the copies of `drivers.csv` and
   `driver_runs.csv`, the smoke folders, the new header on a STOP), each done with `python -c` and `shutil` or `os`
   on the exact paths named, never on a folder pattern (`CLAUDE.md`, its conventions, and
   `docs/rules/bash_rules.md`). Every command
   that may return non-zero ends with `; echo "exit:$?"`; large output goes to a file in the scratchpad, read with
   the Read tool. Grep under `tools/` excludes `tools/audit/` only with the glob `!tools/audit/**` where a rule asks
   for that exclusion.
4. **A claim that nothing else does X** (no other caller, no consumer, no second copy) is checked over the whole tree
   it answers for: `src/`, and `tools/` outside `tools/audit/` where it concerns a caller, a reader or a writer (the
   audit's rule 3, `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2.2). A hit that rests on such a claim names, in its `text`,
   the search that settled it.
5. **A surprise is a STOP** (#13): a first check that does not give what it says, a test that fails with the counter
   off, a count that cannot be produced, a score that crashes a production path, two processes that disturb each
   other, a driver that writes into the working tree, or code that contradicts a premise this instruction states.
   Stop, write what you found in the report, and end. If the counter is committed when you stop, first remove it as
   act 14 does (you may read act 14 by its heading for this, before freeze 2): `git revert --no-edit <the instrument
   commit>`, push, and check that `git diff <the start commit> HEAD -- src/ tools/batch_analyze.cpp` prints nothing;
   if you stop after act 7's wraps began and before the counter's commit, restore every changed file under `src/` and
   `tools/batch_analyze.cpp` with `git checkout -- <path>`, each by its own path, and delete the new header. A
   subagent that meets a STOP returns it to the session and changes nothing more. An error in a table is not a
   surprise: it is corrected until its check passes.
6. **No table is changed after its freeze commit**, whatever the self-checks find; what they find goes in the report.
7. **Every number in the report is read at its object** by the tool named beside it (a check script's count line,
   `git rev-parse`, `git hash-object`, `git diff`).
8. **The arm of every hit** is the arm of the code it concerns: `live`, `legacy-only`, `unreached`, or `none` for a
   hit with no code place. **What production is:** for portions 4 to 6 and the catch-up batches 1.C1 to 6.C1, the
   in-app notation surface at its defaults, and in the batch tool `--joint-inference` and the joint diagnostic
   options (`tools/batch_analyze.cpp`), as the second portion's adjudication §1 (ruled 2026-12-17, 22:49) counts
   them; other diagnostic options and the tests are not production (reading C, 2026-12-16, 11:17); code reached only
   on the legacy arm (the record flag off) is `legacy-only`; code with no production caller is `unreached`. **For
   portion 7 and batch 7.C1** (the measurement tools), production is any option of any tool or any test: code reached
   by none is `unreached`. Take a unit's arm from `records/cowork/audit_settling/out/settle_reading_c.csv` (`live`
   where it says `live`, `legacy-only` where it says `exempt`) and from the adjudication's readings
   (`records/cowork/audit_bundle47/adjudication_bundle47_2026_12_20.md` and its `.csv`); **the settle table has
   gaps** (units missing, and units marked live only because an unrelated name matches): where it has no unit for the
   code, or its witness is not a real call, trace the code's callers as rule 4 says and say so in the hit's `text`.
   A traced arm wins over every default. A field, a field's default, an include or a file-scope constant takes the
   arm of its readers (`live` if any live unit reads it, else `legacy-only` if a legacy unit does, else `unreached`).
   A declaration in a header takes the arm of its definition.
9. **Words.** Write American English (`neighbor`, `behavior`, `normalized`). Name a function, type or field only after
   reading its declaration, and as the code spells it.
10. **Subagents.** Start each with the Agent tool and the model its act names, at most ten in one message. Give each
    only its brief: it reads this instruction itself (a catch-up blind batch only §C, rule 11). A subagent writes only
    in its own folder (the sweep also writes its script; a P4 piece only the files its brief names), opens no other
    piece's folder, does not commit, and returns only its check script's last line (where it has one), any STOP, and
    its notes for the report. **Each piece has its own scratch folder** `<scratchpad>/<piece>/` (`<piece>` its name:
    `1.C1`, `sweep`, `4.1`, `D`, `P1`, `Q2`, `W5` and so on), made by the session before the piece starts; the piece
    keeps its working notes there or in its context, writes the output file its brief names there, and opens no
    other piece's scratch folder. A piece's repository folder holds its tables and nothing else. Give every subagent
    the absolute path of its own scratch folder, never of the whole scratchpad, and the landing commit's hash. Do not start a subagent for work this instruction gives the session.
11. **The catch-up blind batches are blind.** They read only §C of this file (by its line range, with the Read
    tool's offset and limit), the blind dispatch
    `records/cc/instructions/cc_instruction_audit_bundle47_blind_2026_12_20.md` lines 1 to 771, and what that
    dispatch's §2 allows, with §C's substitutions. They open nothing under `tools/audit/specaudit/bundle47/`,
    `tools/audit/specaudit/pass2_bundle47/` or `tools/audit/specaudit/p4_bundle47/`, nothing under `records/` but
    those two instructions, no other line of this file, and no scratch folder but their own `<scratchpad>/<B>/`.
    The session gives them nothing else.

## 2. What is read, and the first checks

**Reads (every piece but the catch-up blind batches, before its work):**
- `CLAUDE.md` and `STATUS.md` (the boot reads), and `CLAUDE.md`'s table "Read when the task touches it" as it directs;
- this instruction (up to the heading "After freeze 2"); `docs/rules/bash_rules.md`; `docs/rules/self_check.md`;
- `cowork_audit_protocol.md` lines 1 to 176, and `DEFECT_TYPES.md` whole (a type's row begins `| DT-<n> |`);
- `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2.2 (the audit's five rules);
- `cowork_spec_code_audit_adjudication_method.md` (the seven classes, for a new hit's proposed class);
- the blind pass: its tables `tools/audit/specaudit/bundle47/<batch>/` (`verdicts.csv`, `findings.csv`; for 4.S and
  7.S `statements.csv`, `searches.csv`, `remainder.csv`) and its report
  `records/cc/reports/cc_report_audit_bundle47_blind_2026_12_20.md`, **its self-check sections above all** (their
  points are owed to this pass, §5 item 6);
- the adjudication `records/cowork/audit_bundle47/adjudication_bundle47_2026_12_20.md` and its `.csv`, the four P6
  records `records/cowork/audit_bundle47/p6_sample_check_portion<N>_2026_12_20.md`, the harvest
  `records/cowork/audit_bundle47/harvest_bundle47_2026_12_20.md`, and the rulings log's entries of 2026-12-16, 13:07
  and 20:39, of 2026-12-17, 22:49, of 2026-12-19, 09:22 and 10:58, and of 2026-12-20, 01:26 and 09:05
  (`records/cowork/rulings/cowork_rulings_log.md`);
- for the sweep: the third portion's sweep, read only as a model (`tools/audit/specaudit/p3_pass2_sweep.py` and
  `tools/audit/specaudit/pass2_portion3/sweep/`), never copied as a result;
- the row list `tools/audit/specaudit/bundle47_rows.csv`, the catch-up row list
  `tools/audit/specaudit/bundle47_catchup_rows.csv`, and the specaudit tag tables beside them (`tag_table.csv`,
  `unit_tag_table.csv`, `outside_unit_tag_table.csv`), for DT-19 and DT-21;
- `records/cowork/audit_settling/out/settle_reading_c.csv` (rule 8); `tools/param_manifest.json`, for DT-2;
- the specifications, at the statements a hit needs: `FRAMEWORK.md` §5 (lines 353 to 857),
  `cowork_derived_specification_voice_leading_axis_2026_12_02.md`, `cowork_derived_specification_measurement_design_2026_12_09.md`
  (chapters 1 to 6, the statements M-S1 to M-S74), and the L0/L1, L2 and L3 specifications;
- the code: the piece's files, and any file under `src/` or `tools/` a hit takes you to.
The P4 pieces' reads are in their briefs.

**First checks, by the session, in order; any that fails is a STOP:**
0. `date -Iseconds; echo "exit:$?"`; `python --version; echo "exit:$?"` (it must be 3.14 or later: the branch
   counter needs `sys.monitoring`'s BRANCH_LEFT and BRANCH_RIGHT); `python -m pytest --version; echo "exit:$?"` (if
   pytest is missing, `python -m pip install --user pytest; echo "exit:$?"` once, and record it).
1. **This file's banner** records the first fresh reader's check, and its line `Second reader:` does not read
   `PENDING`; line 463 begins `## C. The brief of a catch-up blind batch` and line 515 begins `## 4.` (else the
   line ranges below are stale). Otherwise STOP before any other act.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `f3aeb751303a6fc48fca6d8d09f9e1725982320d`, `git log
   -1 --format=%s` begins `record: the third portion's P4 judgment and sign-off`, and `git remote -v` shows no push
   URL for `upstream` other than a disabled one. Write the commit in the report: it is **the start commit**.
3. `python tools/audit/size_cap_check.py; echo "exit:$?"` and
   `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"` each exit 0.
4. `git hash-object -w` on this instruction: write its result in the report (this file cannot carry its own hash).
5. `git hash-object` gives these blobs on disk, each in its own call:

| Path (on disk, as act 1 lands it) | Blob |
|---|---|
| `records/cowork/audit_bundle47/adjudication_bundle47_2026_12_20.csv` | `7f8bd2a194470702760296236cdaf1caf9ac8f47` |
| `records/cowork/audit_bundle47/adjudication_bundle47_2026_12_20.md` | `5ea1e3ef8bb9b8bbd6a93e3cb5e58b6cfc49bf10` |
| `records/cowork/audit_bundle47/bundle47_check.py` (committed; the catch-up check loads it) | `6f8922e006e93c1a5ce1bf2a60813961a1393b13` |
| `records/cowork/audit_bundle47/bundle47_catchup_check.py` | `d9a381325951839f6d3f4dc490cf8d68a627b804` |
| `records/cowork/audit_bundle47/bundle47_pass2_check.py` | `ef91d11626f5c47a23dd2646e4d49123566eb162` |
| `records/cowork/audit_bundle47/expected_bundle47_catchup_rows_stdout_2026_12_20.txt` | `77c33d614ad6833f1e07eb762dec4b5b28bc3528` |
| `records/cowork/audit_bundle47/harvest_bundle47_2026_12_20.md` | `fe5822aba714eb6103f5d68dc794759c50c207bc` |
| `records/cowork/audit_bundle47/p6_sample_check_portion4_2026_12_20.md` | `36edaf31c5c28df14502efaaaad7992ff506f4a8` |
| `records/cowork/audit_bundle47/p6_sample_check_portion5_2026_12_20.md` | `032870c2c0df7fb70fcea671e9992c2772e99094` |
| `records/cowork/audit_bundle47/p6_sample_check_portion6_2026_12_20.md` | `7227fdd70e98a436be7d253e05f9ad663f4b4ec7` |
| `records/cowork/audit_bundle47/p6_sample_check_portion7_2026_12_20.md` | `3e167e80ce4555f9dd145ee8404d41e1d434fd42` |
| `records/cowork/audit_bundle47/scripts/bundle47_catchup_rows.py` | `aaba621b0b2fc23d73b6d6ead831255951c148ae` |
| `records/cowork/audit_p4/p4_check_bundle47.py` | `6c5d1d568a27fe3da9fd43556837be90ac350399` |
| `records/cowork/audit_p4/p4_merge_bundle47.py` | `433b15e43fe0eb94fd7cd8193a299e62dcf776a1` |
| `records/cowork/audit_p4/p4_pybranch.py` | `7de931ccd66efd24494e69a38532741efaa11f91` |
| `records/cowork/audit_p4/p4_rows_bundle47.py` | `64f9f038ccfb5030f0eabcb5ac8f5d43b29db6ab` |
| `records/cowork/audit_p4/p4_run_drivers.py` | `df4f93c1e156a734a6f24a2294a88b76adb0ee19` |
| `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `d3f12f007690b9e99e6d465a7dae7b38d4c472d1` |
| `records/cowork/progress.md` | `c3859a94b244252f0f6947e1151b9392e4bd1c22` |
| `records/cowork/rulings/cowork_rulings_log.md` | `ad6a0b8027c3faf684d976bec7d2e8634127ea87` |
| `tools/audit/gen_inventory.py` | `517d84bda32fd467e7133769da63519c501db837` |

6. `git ls-files -m -- src/ tools/` lists nothing but `tools/audit/gen_inventory.py` (act 1's) and
   `tools/audit/claude_md_finer_archive.json` (not yours); `git ls-files -o --exclude-standard -- src/` lists nothing;
   and `git ls-files -- tools/audit/specaudit/bundle47_catchup/ tools/audit/specaudit/pass2_bundle47/ tools/audit/specaudit/p4_bundle47/`
   and `git ls-files -o -- tools/audit/specaudit/bundle47_catchup_rows.csv tools/audit/specaudit/bundle47_pass2_sweep.py`
   list nothing.
7. **The processor count:** `echo "$NUMBER_OF_PROCESSORS"`. **K** is that number less 2, at least 1 and at most 8.
   Write both in the report.
8. **The build is current and green before you touch anything:** build `composing_tests`, `pipeline_snapshot_tests`
   and `batch_analyze` (as `BUILD_AND_TEST.md` says; from Git Bash the earlier P4 runs built through a scratch `.bat`
   that calls `vcvars64.bat` and then the same `ninja` targets, as `setup_and_build.bat` does, because the plain line
   fails without the compiler's environment: do the same). Then run, all at once, each in the background with its
   output to its own scratchpad file: `composing_tests.exe`; `pipeline_snapshot_tests.exe` as K processes
   (`GTEST_TOTAL_SHARDS=K GTEST_SHARD_INDEX=i`, i from 0 to K−1); and `python tools/test_batch_analyze_regressions.py
   --batch-analyze ninja_build_rel/batch_analyze.exe --repo-root .`. Record `composing_tests`' pass line, each
   shard's pass line and their sum (**the snapshot pass line**), and the regression script's last line (it prints
   `batch_analyze regressions passed`). A failure here is a STOP.

## 3. The acts, in order

### Act 1 — land the waiting records and the catch-up row list (the session)

Run `python -I records/cowork/audit_bundle47/scripts/bundle47_catchup_rows.py tools/audit/specaudit/bundle47_catchup_rows.csv;
echo "exit:$?"`, with its output saved to a file in the scratchpad by the Bash tool's `>` redirection. It exits 0;
`git hash-object --path records/cowork/audit_bundle47/expected_bundle47_catchup_rows_stdout_2026_12_20.txt <the saved
file>` gives the expected output's blob of first check 5 (`--path` makes git end the lines as the repository does);
and `git hash-object tools/audit/specaudit/bundle47_catchup_rows.csv` gives ``0c96812bc8af293e17a9836285a896804f5c02bc``. Any difference is a
STOP. Then stage the paths of first check 5's table but `bundle47_check.py` (already committed, unchanged), this
instruction and the catch-up row list, each by its own path, and nothing else; `git diff --cached --stat` shows them and no other file. Commit with the subject `record: the 09:05 ruling, the 09:58 plan entry,
the adjudication, P6 records and harvest of portions 4 to 7, the generator's fix, the catch-up rows, and paste 2's
dispatch and scripts`, push to `origin`, and check that `git rev-parse HEAD` and `git rev-parse origin/master`
agree. Record the commit's hash: it is **the landing commit**. Then make an empty folder outside the repository and
run, each once: `python -I records/cowork/audit_bundle47/bundle47_catchup_check.py --repo . --commit HEAD --batch
1.C1 --out <that folder>; echo "exit:$?"` (it exits 2, its error naming `verdicts.csv`) and `python -I
records/cowork/audit_bundle47/bundle47_pass2_check.py --repo . --commit HEAD --piece 4.1 --out <that folder>; echo
"exit:$?"` (it exits 2, its error naming `missing table`). Any other error line is a STOP.

### Act 2 — phase I: 37 subagents in four waves (the session starts them)

Make the empty folders `tools/audit/specaudit/bundle47_catchup/<p>.C1/` for p from 1 to 7, and
`tools/audit/specaudit/pass2_bundle47/sweep/` and `tools/audit/specaudit/pass2_bundle47/<batch>/` for the 28 row
batches (`4.1`, `4.2`, `5.1` to `5.3`, `6.1` to `6.5`, `7.1` to `7.18`), and each piece's scratch folder
`<scratchpad>/<piece>/` (rule 10). Then start the subagents with the Agent tool, each with `model: opus`, **at most ten
in one message**, in these waves:
- wave 1: the catch-up blind batches `1.C1` to `7.C1`, the sweep, `4.1`, `4.2`;
- wave 2: `5.1`, `5.2`, `5.3`, `6.1` to `6.5`, `7.1`, `7.2`;
- wave 3: `7.3` to `7.12`;
- wave 4: `7.13` to `7.18`, and **piece D, the drivers** (it reads no table of this run and writes only its scratch
  folder, so it needs nothing of phases I or II and takes a free slot here).
Start a wave when the one before it has returned. The briefs:

> **A catch-up blind batch B** (`1.C1` to `7.C1`): You are catch-up batch B of the audit's blind pass over its
> portions 4 to 7. Read `records/cc/instructions/cc_instruction_audit_bundle47_pass2_p4_2026_12_20.md` **only at lines
> 463 to 513** (its §C), with the Read tool's offset and limit, and then
> `records/cc/instructions/cc_instruction_audit_bundle47_blind_2026_12_20.md` lines 1 to 771 only; do batch B as §C
> says. Your scratch folder is `<scratchpad>/B/`; open no other. Write only in
> `tools/audit/specaudit/bundle47_catchup/B/`. Do not commit. When the check exits 0 on your folder, return its last
> line verbatim, and a list of any file you opened outside what §C allows, any text loaded into your context that
> you did not ask for, and any STOP.

> **The sweep, or a row batch N:** You are piece P of the audit's second pass over its portions 4 to 7. Read
> `records/cc/instructions/cc_instruction_audit_bundle47_pass2_p4_2026_12_20.md` up to the heading "After freeze 2",
> and do piece P as its §4 (the sweep) or §5 (a review batch) says, under its banner, §0, §1 and §2. Your scratch
> folder is `<scratchpad>/<P>/`. Write only in `tools/audit/specaudit/pass2_bundle47/<sweep or N>/` (the sweep also
> writes its script). Do not commit. When the check script exits 0 on your folder, return its last line verbatim, any
> STOP, and the problems you noticed in files another piece covers.

> **Piece D:** You are piece D of the P4 run of the audit's portions 4 to 7. Read
> `records/cc/instructions/cc_instruction_audit_bundle47_pass2_p4_2026_12_20.md` up to the heading "After freeze 2",
> and do piece D as its §6.1 says, under its banner, §0, §1 and §2. Your scratch folder is `<scratchpad>/D/`. Write
> only `<scratchpad>/D/drivers.csv`. Do not commit and run no driver. Return the file's path, any STOP, and your
> notes.

### Act 3 — the checks of phase I (the session)

Run, ten at once (one shell call each, in one message): for each catch-up blind batch, `python -I
records/cowork/audit_bundle47/bundle47_catchup_check.py --repo . --commit HEAD --batch <p>.C1 --out
tools/audit/specaudit/bundle47_catchup/<p>.C1; echo "exit:$?"`; for the sweep and each row batch, `python -I
records/cowork/audit_bundle47/bundle47_pass2_check.py --repo . --commit HEAD --piece <sweep|N> --out
tools/audit/specaudit/pass2_bundle47/<sweep|N>; echo "exit:$?"`. Each must exit 0. Where one exits 1, start one fresh
subagent (`model: opus`) for that piece with the brief "Read the instruction as your piece's brief in act 2 says
(a catch-up blind batch only §C and the blind dispatch's lines 1 to 771). Correct the form of piece P's tables in
<its folder> until the check exits 0; change no verdict's word and no hit's judgment unless a problem line names it,
and then judge it by the rubric; return the check's last line", with the problem lines; then run the check again.
Where a piece stopped early (an exit 2 naming a missing table, or rows without a line), start one fresh subagent with
act 2's brief for that piece, told to keep every line already written and go on from where it stopped; the report
says where the second writer began. Any other exit 2 is a STOP; a second incomplete return is a STOP. Start these
second subagents ten at most in one message.

**Piece D's file.** Read `<scratchpad>/D/drivers.csv` with Python's `csv` module and check (the checks below, which include
`p4_check_bundle47.py`'s at act 11): the header `driver,kind,command,after,minutes,covers,reason`; names unique;
kind `python` or `exe`; `command` and `reason` not empty; **no backslash in `command`**; `minutes` a number; every
name in `after` a driver of the file, and no cycle; every entry of `covers` (`;`-joined) a Python file that has rows
in the two row lists, or `tools/batch_analyze.cpp`, **and no file under `src/`**; `tools/batch_analyze.cpp` covered;
and the sum of `minutes` divided by K at most 240. A fault goes back to a fresh piece D once (rule 10); a second fault
is a STOP. Copy the file to `tools/audit/specaudit/p4_bundle47/drivers.csv` (make the folder; rule 3's means).

### Act 4 — freeze 1 (the session)

Commit exactly the sweep's script and the tables of the seven catch-up blind folders, the sweep's folder and the 28
batch folders, nothing else; `git diff --cached --stat` shows those files and no other. Subject: `audit: the catch-up
rows' blind verdicts (682 rows) and the second pass over portions 4 to 7 (7,070 rows: the sweep and 28 review
batches), frozen before the catch-up review and P4`. Push, and check that the refs agree. Record its hash:
**freeze 1**.

### Act 5 — phase II, wave 5: the catch-up review and the Python predictions

Make the empty folders `tools/audit/specaudit/pass2_bundle47/<p>.C1/` for p from 1 to 7, and the scratch folders of
this act's and act 7's pieces. Start, in one message, ten subagents: the seven catch-up review batches (`model:
opus`), each with the brief of a review batch in act 2 with P = `<p>.C1` (it is a §5 batch, its blind verdicts the
catch-up batch's, frozen at freeze 1), and the Python predictions pieces Q1, Q2 and Q3 (`model: sonnet`, §6.3), each
with act 7's brief for a piece X. The catch-up review batches start now because their blind verdicts are frozen; the
Q pieces start with them because they read the code at freeze 1 with `git show` and the drivers file, which act 3
fixed. **No wrap starts before this wave has returned:** the review batches read the code in the working tree, which
the W pieces change.

### Act 6 — the checks of wave 5 (the session)

Run the second pass's check on the seven catch-up review folders (`--piece <p>.C1`, `--commit <freeze 1>`), seven at
once, and handle each as act 3 says. The Q pieces' files are checked in act 7 with the rest.

### Act 7 — phase II, waves 6 and 7: the C++ predictions and the wraps

Start, in one message (`model: sonnet`), wave 6: the predictions pieces P1, P2, P3, P4, P5a and P5b (§6.2) and the
wrap pieces W1, W2, W3 and W4 (§6.4). When those have returned, start wave 7: W5. The predictions are read from the
code at freeze 1 with `git show`, never from the working tree that the W pieces change, so the two kinds run at once.
While they run, you write piece T (§6.5): the counter's header and the in-app test at once, since the test file and
the build are yours, and **the batch tool's dump only after W5 has returned**, since W5 and the dump both edit
`tools/batch_analyze.cpp` (the one place where one writer must wait for another). Each piece's brief:

> **Piece X** (P1 to P4, P5a, P5b, Q1 to Q3, W1 to W5): You are piece X of the P4 run of the audit's portions 4 to
> 7. Read `records/cc/instructions/cc_instruction_audit_bundle47_pass2_p4_2026_12_20.md` up to the heading "After
> freeze 2", and do piece X as its §6 says (§6.2 for P, §6.3 for Q, §6.4 for W), under its banner, §0, §1 and §2.
> Freeze 1 is `<freeze 1>`; your scratch folder is `<scratchpad>/<X>/`. Write only the file your section names in
> your scratch folder (a W piece: only its group's files in the working tree). A P or Q piece reads source code
> under `src/` and `tools/` (outside `tools/audit/`) only through `git show <freeze 1>:<path>` and `git grep
> <freeze 1>`, never with the Read or Grep tool, which see the wrapped working tree; it reads
> `tools/audit/specaudit/p4_bundle47/drivers.csv` (in the working tree, unchanged since act 3; not in freeze 1), the
> row lists and the blind tables with the Read tool (the last two are also at freeze 1). Do not commit and do not build. Return the file's path (a W piece: its list of
> wraps), any STOP, and your notes for the report.

When all are back (the Q pieces from act 5 included):
1. **Build once** `composing_tests`, `pipeline_snapshot_tests` and `batch_analyze` (first check 8's way). A build is
   not a count, so a wrap the compiler refuses is found here, before anything is committed. A refused wrap you fix
   in place by the wrap rules of §6.4 (an initializer, a `static_cast<bool>`) and list in the report; one those rules
   cannot fix sends its group's W piece back once (rule 10; its files restored first with `git checkout -- <path>`,
   each by its own path); a second refusal, or one in a `constexpr` function, is a STOP.
2. Concatenate the nine predictions files (`<scratchpad>/<X>/pred_<group>.csv`, one header) into
   `tools/audit/specaudit/p4_bundle47/predictions.csv`, with Python's `csv` module and LF line ends, and check it
   with a short script that imports `records/cowork/audit_p4/p4_rows_bundle47.py`: the header exact; every line four
   fields; the (address, population) pairs exactly the rows × their populations (`POPS`), each once; the word one of
   its kind's (C++: `DEAD`, `ALWAYS-TRUE`, `ALWAYS-FALSE`, `MIXED`, and `NOT-DRIVEN` for A and B only; Python:
   `DEAD`, `ONE-WAY`, `MIXED`, `NO-DRIVER`); for a Python row, `NO-DRIVER` exactly when no line of `drivers.csv`
   covers its file (every row of an uncovered file is `NO-DRIVER`, and no row of a covered file is); the reason not
   empty. Then run the P4 check's pre-check, which applies the same rules to `predictions.csv` and `drivers.csv`:
   `python -I records/cowork/audit_p4/p4_check_bundle47.py --repo . --commit HEAD --pre --out
   tools/audit/specaudit/p4_bundle47; echo "exit:$?"` must exit 0. A fault is corrected by a redo of that piece
   (rule 10), before the predictions commit.
3. Generate `tools/audit/specaudit/p4_bundle47/sites.csv` (`address,site`, LF) by a short script that finds each C++
   row's address, quoted, in the wrapped files as saved, and writes the `<file>:<line>` of the line that holds it;
   every address is found exactly once, otherwise the W piece of its group is redone (rule 10, its files restored
   first with `git checkout -- <path>`, each by its own path).

### Act 8 — the predictions commit, before any count

Stage `tools/audit/specaudit/p4_bundle47/predictions.csv` and `tools/audit/specaudit/p4_bundle47/drivers.csv`, each
by its path, and nothing else; `git diff --cached --stat` shows those two files and no other; commit (subject
`audit: P4 predictions and drivers for portions 4 to 7 (3,200 branch rows), written before any count`), push, check
the refs. Record its hash: **the predictions commit**.

### Act 9 — prove the counter changes nothing, and commit it

1. **Build** `composing_tests`, `pipeline_snapshot_tests` and `batch_analyze` (act 7 built them once; this build only
   confirms the tree is current; a failure here is a STOP).
2. Then, all at once, each in the background with its output to its own scratchpad file:
   - **the proof:** `composing_tests.exe`, `pipeline_snapshot_tests.exe` as K shards, and the regression script,
     exactly as first check 8, with the counter compiled in and off (no `AUDIT_P4_FIRE_OUT` in the environment);
     `composing_tests`' pass line, the snapshot pass line and the regression script's last line must equal first
     check 8's, the snapshot goldens byte-identical; the count of disabled tests rises by one and is not compared;
   - **the smoke run:** create a scratch folder and run the new test once as shard `0/40` into it
     (`AUDIT_P4_SHARD=0/40`, `AUDIT_P4_OUT="$(cygpath -m <that folder>)"`; about ten chorales and B's first score):
     its tables must have one fires line per src row and population A and B (1,598 lines) and one line per score of
     the shard, every one loaded; and run `batch_analyze.exe` on the first `.mscx` file of
     `tools/dcml/bach_chorales/MS3/` in sorted order with `--joint-inference "$(cygpath -am tools/joint_estimator)"`
     and an output file in a scratch folder (its second positional argument, `[output.json]` in its usage line) twice, each timed (`date +%s.%N` before and after): once without `AUDIT_P4_FIRE_OUT` (the counter off), and once
     with `AUDIT_P4_FIRE_OUT="$(cygpath -m <another scratch folder>)"`. The second must exit 0 and leave one
     `ba_<pid>.csv` there with its header and at least one data line; its time must be at most three times the
     first's (the counter's lookups must not push the drivers past their time limits). Record both times. Delete both
     folders after (rule 3's means).
   Any difference or failure is a STOP.
3. **The instrument commit:** stage the header, the wrapped files (every file of §6.4's groups that W changed),
   `tools/batch_analyze.cpp` and the test file, each by its path; `git diff --cached --stat` shows those files and no
   other; commit (subject `audit: default-off P4 fire counter
   on portions 4 to 7's 1,498 C++ branches, the DISABLED sharded in-app sweep and batch_analyze's count dump; removed
   again at the end of this run`), push. Record its hash: **the instrument commit**.

### Act 10 — count: the in-app sweep, then the drivers

The sweep and the drivers run one after the other because each already fills the K cores it is given: run together
they would only halve each one's speed and push the drivers toward their time limits (twice their `minutes`).

1. Make `<scratchpad>/p4shards/`. Start K processes at once, process `k` for k from 0 to K−1:
   `AUDIT_P4_SHARD=k/K AUDIT_P4_OUT="$(cygpath -m <scratchpad>/p4shards)" pipeline_snapshot_tests.exe
   --gtest_also_run_disabled_tests --gtest_filter='*AuditBundle47Fire*' > "<scratchpad>/p4shard_k.txt" 2>&1; echo
   "exit:$?" >> "<scratchpad>/p4shard_k.txt"`, each in the background, and wait for all K (expect hours; do not stop
   them). Each must end with its pass line and `exit:0`.
2. Then run the drivers: `python -I records/cowork/audit_p4/p4_run_drivers.py --drivers
   tools/audit/specaudit/p4_bundle47/drivers.csv --scratch "$(cygpath -m <scratchpad>/p4drivers)" --k K --ba "$(cygpath -am
   ninja_build_rel/batch_analyze.exe)" > "<scratchpad>/p4_drivers.txt" 2>&1; echo "exit:$?"`. It exits 0, and its
   last line ends `working tree unchanged`; an exit 3 (a driver wrote into the working tree) is a STOP (do act 14
   first). A driver's own non-zero exit or time-out is not a STOP: the report lists it, with its log's last lines. A
   driver that runs past twice its `minutes` is stopped with every process it started (`taskkill /T`, so a
   batch_analyze a Python driver runs does not run on into the merge); a stopped driver leaves no `py.csv` and may
   leave no `ba_<pid>.csv`, so the merge takes no count from it: the report lists every driver with `timed_out` 1 in
   `driver_runs.csv`. Copy `<scratchpad>/p4drivers/driver_runs.csv` to `tools/audit/specaudit/p4_bundle47/` (rule
   3's means).
3. Merge: `python -I records/cowork/audit_p4/p4_merge_bundle47.py --repo . --commit HEAD --shards
   "$(cygpath -m <scratchpad>/p4shards)" --k K --drivers "$(cygpath -m <scratchpad>/p4drivers)" --out tools/audit/specaudit/p4_bundle47 >
   "<scratchpad>/p4_merge.txt" 2>&1; echo "exit:$?"`. It writes `fires.csv` and `scores.csv`. An exit other than 0 is
   a STOP.

### Act 11 — the check of P4 and the second pass's total

1. `python -I records/cowork/audit_p4/p4_check_bundle47.py --repo . --commit HEAD --instrument <the instrument
   commit> --predictions <the predictions commit> --out tools/audit/specaudit/p4_bundle47 >
   "<scratchpad>/p4_check.txt" 2>&1; echo "exit:$?"`. A problem in `sites.csv` you correct and run again; a problem in
   `predictions.csv`, `drivers.csv` or the counts is a STOP (the count is wrong, not the table).
2. `python -I records/cowork/audit_bundle47/bundle47_pass2_check.py --repo . --commit <freeze 1> --piece all --out
   tools/audit/specaudit/pass2_bundle47; echo "exit:$?"`. It runs against freeze 1, which holds the catch-up blind
   verdicts and both row lists, and reads every piece's folder on disk, the catch-up review folders included.
   It exits 0 and prints NOTE lines (repeats, and rows two pieces both give a disagreement) and one total line. The
   NOTE lines are not corrected: they go in the report.

### Act 12 — freeze 2

Commit the tables of the seven catch-up review folders and `tools/audit/specaudit/p4_bundle47/sites.csv`,
`fires.csv`, `scores.csv` and `driver_runs.csv`, nothing else; `git diff --cached --stat` shows those files and no
other. Subject: `audit: the catch-up review (682 rows) and P4
fire counts of portions 4 to 7 (3,200 branch rows on the chorales, the large scores and the drivers), frozen`. Push,
check the refs. Record its hash: **freeze 2**.

### Act 13 — the session reads on

Read the rest of this file, from the heading "After freeze 2".

## C. The brief of a catch-up blind batch B (1.C1 to 7.C1): a verdict for every catch-up row

You are a blind batch. Read nothing of this file but this section (rule 11): its other sections speak of the second
pass, which you do not see. If your context is compacted, re-read what the blind dispatch says to re-read, and this
§C again by the line range your brief gives. **Do your batch exactly as the blind dispatch's §4 does a row batch**
(`records/cc/instructions/cc_instruction_audit_bundle47_blind_2026_12_20.md`, lines 1 to 771: its banner, §0, §1 and
§2's reads, and its §4, with the session's first checks and acts not yours), **with these substitutions**, which win
where they differ from that dispatch:

1. **The row list** is the catch-up row list `tools/audit/specaudit/bundle47_catchup_rows.csv` (same columns as the
   blind pass's row list), wherever that dispatch says `tools/audit/specaudit/bundle47_rows.csv`. Read only your
   batch's lines of it (the Read tool's offset and limit; the header is line 1). The blind pass's row list, and
   everything under `tools/audit/` but the catch-up row list and the three tag tables that dispatch's §2 names, are
   not read.
2. **Your folder** is `tools/audit/specaudit/bundle47_catchup/B/`, wherever that dispatch says
   `tools/audit/specaudit/bundle47/B/`; you write only `verdicts.csv` and `findings.csv` there, in that dispatch's §4
   form. **Finding ids** are `F-B-<n>` (as `F-5.C1-3`).
3. **The check** is `python -I records/cowork/audit_bundle47/bundle47_catchup_check.py --repo . --commit HEAD --batch
   B --out tools/audit/specaudit/bundle47_catchup/B`, run until it exits 0 (it is the blind pass's check, pointed at
   the catch-up row list; its last line reads as that dispatch's act 3 says for a row batch).
4. **Your batch, its portion's layer and its standard:**

| B | Rows | Lines of the catch-up row list | Files | The portion's layer (§4's "portion's layer") | Standard the rows are compared with |
|---|---|---|---|---|---|
| 1.C1 | 11 | 2 to 12 | 1 | `L1` (the first portion, L0 and L1) | the L0/L1 specification `cowork_derived_specification_l0_l1_2026_09_03.md`, and `FRAMEWORK.md` §5's charters of L0 and L1 |
| 2.C1 | 14 | 13 to 26 | 1 | `L2` | the L2 specification `cowork_derived_specification_l2_2026_10_10.md`, and `FRAMEWORK.md` §5's charter of L2 |
| 3.C1 | 2 | 27 to 28 | 1 | `L3` | the L3 specification `cowork_derived_specification_l3_2026_11_08.md`, and `FRAMEWORK.md` §5's charter of L3 |
| 4.C1 | 55 | 29 to 83 | 2 | `voice-leading` | as the blind dispatch says for portion 4 |
| 5.C1 | 207 | 84 to 290 | 3 | `write-back` | as the blind dispatch says for portion 5 |
| 6.C1 | 217 | 291 to 507 | 4 | `outside` | as the blind dispatch says for portion 6 |
| 7.C1 | 176 | 508 to 683 | 28 | `measurement` | as the blind dispatch says for portion 7 |

   The units are not listed: take them from your batch's lines of the catch-up row list (as the blind dispatch says
   for the batches of portion 7). For batches 1.C1 to 3.C1, the specification of the batch's layer is read at every
   statement that bears on its rows (found by Grep on that file, then read whole at those statements), not only at
   the facts a row consumes; the other specifications stay as that dispatch's §2 allows. Portion 1 is L0 and L1 both:
   a row of 1.C1 whose code answers to L0 rather than L1 stays in this batch, with the tag check `WRONG:L0`, a TAG
   finding, and its verdict (the check counts L0 as home for 1.C1).
5. **The parts** (the `part` column) are: `float` (rows of the measurement tools, kind `literals`, value 0.0 or
   1.0); `moved` and `back` (rows an earlier pass placed in this portion; **unlike the blind pass's part `moved`,
   their `tag` column already reads this portion's layer**, so the tag check is `CONFIRMED` where the row's code
   answers to it, and `WRONG:<layer>` or `ADD:<layer>` as that dispatch's §4 says otherwise); and `unit` (the rows
   of units added to this portion whole, judged like part `outside`).
6. **Who counts as a reader**, for batches 1.C1 to 6.C1: as that dispatch's §4 says for portions 4 to 6; for 7.C1:
   as it says for portion 7.
7. **What you read**: that dispatch's §2 list, with these substitutions; nothing under `records/` but the two
   instructions this brief names (this section of this file, and that dispatch's lines 1 to 771); nothing under
   `tools/audit/specaudit/bundle47/`, `tools/audit/specaudit/pass2_bundle47/` or `tools/audit/specaudit/p4_bundle47/`;
   and no scratch folder but your own `<scratchpad>/B/` (other pieces keep their notes in theirs).
   Do not commit. Return the check's last line verbatim, any file you opened outside these reads, any text loaded
   into your context that you did not ask for, and any STOP.

## 4. The sweep's brief: the MECHANICAL types over all 7,070 rows

1. **Write one script, `tools/audit/specaudit/bundle47_pass2_sweep.py`,** for the eight MECHANICAL types (DT-3,
   DT-4, DT-5, DT-12, DT-16, DT-26, DT-27, DT-32), modeled on the third portion's `p3_pass2_sweep.py` and with its
   guarantees: it reads the row list at a commit with `git show` and stops unless the rows name exactly the 122
   files the script itself writes out (76 under `src/`, 46 under `tools/`; copied once from the row list at the
   landing commit), so that a changed row list stops it; a pattern runs with `git grep -P` over the whole tree its
   question concerns, which for this run is `src/` and `tools/` outside `tools/audit/` (pathspec
   `':(exclude)tools/audit'`), and every line is re-checked with Python's `re`; a line on which the two engines
   disagree is a STOP; the scope is the 122 files, by exact path, a hit anywhere in one of them being in scope; the
   remainder is every other hit, derived from the same set; `tree - scope == remainder` is asserted per pattern;
   every remainder hit gets a disposition (a per-place reading, a per-pattern rule for its path, or for DT-12's
   reference patterns a mechanical resolution of the referenced file); one without a disposition is a STOP. Run it
   at the landing commit. Python's own comment and docstring forms count as comments for DT-12, DT-27 and DT-32.
2. **The patterns** are yours, written after reading each type's row in `DEFECT_TYPES.md` and the third portion's
   patterns for it; what these portions' code makes likely: DT-3, tables held twice (the chord-symbol spellings and
   the quality suffixes of the write-back, the tuning ratios and cent tables of the intonation headers, the
   numeral and root tables the measurement tools each keep for themselves, constants copied between
   `tools/batch_analyze.cpp` and the Python tools); DT-4, a published field overwritten after it is set; DT-5,
   published fields no one reads (the voice-leading outputs, the configuration's settings); DT-12, `file:line`
   anchors and referenced paths in comments and docstrings; DT-16, raw score reads outside the fact layer (the
   emitters and the tuning bridge); DT-26, completeness claims proven inside a scope, **including a claim that code
   is reached by tests only, made without searching the batch tool** (DT-26's widening of 2026-12-19, 10:58); DT-27,
   comments carrying a reach word (DORMANT, dormant, live, production, legacy, unused, no caller, tests only)
   compared with rule 8's arms; DT-32, layers named by a superseded numbering ("Layer 5", "L6", "Layers 3/5").
3. **Each instance in scope is a hit** (`H-S-<n>`), matched against the blind pass's findings (all thirty batches'
   `findings.csv`): one already stated by a finding is covered by it. A hit that changes a row's verdict also goes in
   `disagreements.csv` (§7's rules).
4. **The tables**, in `tools/audit/specaudit/pass2_bundle47/sweep/`: `catalog.csv` (one line for each of the eight
   types, `kind` `MECHANICAL`, `rows_checked` `7070`, `script` `tools/audit/specaudit/bundle47_pass2_sweep.py`),
   `hits.csv`, `patterns.csv` (`pattern,dt,regex,tree_hits,scope_hits,remainder`, patterns `P-1`, `P-2`, …),
   `remainder.csv` (`pattern,where,disposition`, one line per remainder hit) and `disagreements.csv`, in §7's form.
   Check with `--piece sweep` against the landing commit.

## 5. The brief of a review batch N: the REVIEW types over the batch's rows

**The batches.** The 28 row batches are the blind pass's (the row list's `batch` column); the seven catch-up review
batches `<p>.C1` review the catch-up rows, against their blind verdicts frozen at freeze 1
(`tools/audit/specaudit/bundle47_catchup/<p>.C1/`), with `--commit <freeze 1>` for their check.

| N | Rows | Lines of its row list | Its files, most rows first |
|---|---|---|---|
| 4.1 | 207 | 2 to 208 | `chordvoicing.cpp`, `textureclassifier.cpp`, `textureclassifier.h`, and three more |
| 4.2 | 239 | 209 to 447 | `textureclassifierreference.h`, `voiceleadingprofiles.h`, `voiceleadingprofiles.cpp`, `voicelinearview.*` |
| 5.1 | 324 | 448 to 771 | `chordsymbolformatter.cpp`, `chordanalyzer.h` |
| 5.2 | 304 | 772 to 1075 | `chordsymbolformatter.cpp`, `keymodeformatting.cpp`, `notationcomposingbridge.cpp`, and nine more |
| 5.3 | 72 | 1076 to 1147 | `notationimplodebridge.cpp`, `notationinteraction.cpp`, `notationcontextmenumodel.cpp`, and one more |
| 6.1 | 212 | 1148 to 1359 | `paramoverride.cpp`, `harmonicvocabulary.cpp`, `paramoverride.h`, and eight more |
| 6.2 | 160 | 1360 to 1519 | `composingconfiguration.cpp` |
| 6.3 | 205 | 1520 to 1724 | `composingconfiguration.h`, `composingmodule.cpp`, `composingmodule.h` |
| 6.4 | 317 | 1725 to 2041 | `icomposinganalysisconfiguration.h`, `just_intonation.h`, `pythagorean.h`, and seven more |
| 6.5 | 240 | 2042 to 2281 | `notationtuningbridge.cpp`, `tuning_utils.h`, `werckmeister.h`, and nine more |
| 7.1 | 242 | 2282 to 2523 | `analysistypes.h`, `keycollectionprobe.h`, `jointdecoder.cpp`, and twelve more |
| 7.2 | 320 | 2524 to 2843 | `a8_rebaseline_measure.py`, `analyze_inversion_errors.py`, `batch_analyze.cpp` |
| 7.3 to 7.5 | 305, 303, 192 | 2844 to 3643 | `batch_analyze.cpp` |
| 7.6 | 259 | 3644 to 3902 | `batch_analyze.cpp`, `c1_reliability.py`, `bir_false_baseline.json`, and one more |
| 7.7 | 319 | 3903 to 4221 | `cc_eg2_probe.py`, `calibration_fit.py`, `characterise_bir_false.py`, and two more |
| 7.8 | 264 | 4222 to 4485 | `classify_key_disagreement.py`, `check_parity.py` |
| 7.9 | 247 | 4486 to 4732 | `compare_analyses.py` |
| 7.10 | 319 | 4733 to 5051 | `compare_rn.py`, `compare_omnibook.py` |
| 7.11 | 272 | 5052 to 5323 | `dcml_parser.py`, `inject_m21_rn.py`, `conformal_check.py`, and two more |
| 7.12 | 270 | 5324 to 5593 | `measure_joint_probe.py`, `mode_grading_adjudication_probe.py`, `measure_fanout.py` |
| 7.13 | 248 | 5594 to 5841 | `music21_batch.py`, `oracle_root_metric.py`, `open_items_split_check.py`, and two more |
| 7.14 | 316 | 5842 to 6157 | `run_bach_preset.py`, `robust_stop_diff.py`, `run_validation.py`, and three more |
| 7.15 | 317 | 6158 to 6474 | `stage5_fit_driver.py`, `test_batch_analyze_regressions.py`, `status_archive_sweep_check.py`, and one more |
| 7.16 | 227 | 6475 to 6701 | `test_metric_primitives_l0l1.py`, `test_cross_language_constants.py`, `test_dcml_parser_figbass_pedal.py` |
| 7.17 | 266 | 6702 to 6967 | `test_metric_scripts.py`, `test_oracle_root_metric.py`, `test_snapshot_sources.py` |
| 7.18 | 104 | 6968 to 7071 | `theta_fit.py` |
| 1.C1 | 11 | 2 to 12 of the catch-up list | `phraseboundaryview.cpp` (carried back to L1) |
| 2.C1 | 14 | 13 to 26 | `jointfactadapter.cpp` (carried back to L2) |
| 3.C1 | 2 | 27 to 28 | `phraseboundaryview.h` (carried back to L3) |
| 4.C1 | 55 | 29 to 83 | `phraseboundaryview.cpp`, `phraseboundaryview.h` (eight units the settling step had exempted) |
| 5.C1 | 207 | 84 to 290 | `notationimplodebridge.cpp` (`emitImplodedChordTrack`), `chordvoicing.cpp`, `notationcomposingbridge.cpp` |
| 6.C1 | 217 | 291 to 507 | `textureclassifierreference.h`, `textureclassifier.cpp`, `textureclassifier.h`, `notationcontextmenumodel.cpp` |
| 7.C1 | 176 | 508 to 683 | the 175 Python literals 0.0 and 1.0 in 27 tool files, and one include row of `harmonicfunctionlayer.cpp` (28 files) |

1. Take each of the batch's rows (its address `<file>:<line>:<kind>:<n>` as in its blind `verdicts.csv`) and read it
   at its code. For each REVIEW type of the batch (fifteen; eighteen in the batches of portion 7, with DT-15, DT-24
   and DT-25), ask whether the row shows that type's shape as `DEFECT_TYPES.md` states it. A type whose shape cannot
   occur in the row's family is answered by that fact; the catalog line's `reason` says, in one sentence, what the
   review found, and the report gives per type how many rows needed reading at the code. A row the blind pass sent
   to another layer (verdict `-`) is reviewed too; where that row is also a catch-up row (parts `moved` and `back`),
   a change to its verdict is the catch-up batch's disagreement, not the row batch's.
2. **Each instance is a hit** (`H-N-<n>`). One about a row carries that row's address; one instance spanning several
   rows is one hit on its first row naming the others in `where`, **unless it changes the verdict of several rows:
   then it is written once per row so changed**. An instance in a batch file off every row's line goes in with
   address `-` and its place. **A problem noticed in a batch file is a hit, never only a note**; one in a file no
   row of the batch covers is returned to the session for the report. **Where two batches share a file** (row batches
   5.1 and 7.1 share `chordanalyzer.h`; 5.1 and 5.2 `chordsymbolformatter.cpp`; 5.2 and 6.5
   `notationcomposingbridge.cpp` and `notationcomposingbridgehelpers.cpp`; 5.3 and 6.5 `notationinteraction.cpp`; 7.2
   to 7.6 `tools/batch_analyze.cpp`; and every catch-up batch's files are also files of row batches), each batch
   writes hits on its own rows only, and an off-row instance (address `-`) is the hit of the lowest-numbered row
   batch holding rows of that file (row batches before catch-up batches); another batch that notices one returns it to the session as a note, the one
   exception to the rule above.
3. **An instance of a MECHANICAL type** met in review (a copy, a stale anchor, a wrong-arm comment, a field no one
   reads, an old layer number) is a hit too, under its own type. The sweep runs at the same time; a repeat is not an
   error, and act 11's `all` check lists repeats for the adjudication.
4. **Matching:** each hit against the blind pass's findings (all thirty batches, and for a catch-up batch also its
   own blind findings `F-<p>.C1-<n>`); one already stated by a finding is covered by it (`covered_by`), else `NEW`
   with a proposed class.
5. **DT-21 (the tag):** read each row's tag (its row list's `tag` column) again at the code, against the blind
   pass's `tag_check`. Where you would write another tag, the hit's `text` begins `tag: <the blind pass's value> ->
   <yours>.`; a tag is not a verdict, so it goes in no line of `disagreements.csv`, **with one exception**, the 6.5
   item of item 6(b), where the tag change also changes the verdict (`-` to `DEAD`). One tag change over many rows of
   one mechanism is one hit naming the rows' range.
6. **Owed to the batches.** (a) The points of the blind pass's self-checks (its report, by batch) that are
   instances of a catalogue type are hits of the batch whose files they name, matched like any other; points of
   batches 4.S and 7.S (the statements, which no piece reviews) go to the row batch whose files they name; those
   naming files of two batches, or no batch's file, go back to the session for the report. (b) **These items,
   recorded by the Cowork side** (the adjudication and the P6 records), each as a hit of the batch named:
   - **6.4:** `src/composing/intonation/just_intonation.h:66:literals:1`, blind `ESTABLISHED`, is `UNFIT` (P6
     portion 6): a disagreement line on a hit whose `text` begins `P6 2026-12-20:` and gives the reason in the P6
     record (`p6_sample_check_portion6_2026_12_20.md`);
   - **7.11:** `tools/dcml_parser.py:524:branches:1`, blind `ASSUMPTION`, is `FACT` (P6 portion 7): a disagreement
     line on a hit whose `text` begins `P6 2026-12-20:`, from `p6_sample_check_portion7_2026_12_20.md`; and the DCML
     root bug in `_compute_root_pc` (its lines 141 to 159, the minor-key vi and vii block; the adjudication's §3 item
     1: minor-key `#vii` rooted on the tonic, lower-case vi and vii a semitone high), a hit whose `text` begins
     `adjudication 2026-12-20:`, on that function's rows (a disagreement line on each row whose verdict it changes),
     with the RomanText path's use at line 579 named and left as the adjudication says (checked separately before
     any fix);
   - **6.5:** `src/notation/internal/notationcomposingbridge.cpp:83:literals:1` (blind tag check `WRONG:L2`,
     verdict `-`, finding F-6.5-7) is not carried to L2, whose audit leaves code reached only on the legacy arm out:
     a DT-21 hit whose `text` begins `adjudication 2026-12-20: tag: WRONG:L2 -> CONFIRMED.`, and a disagreement line
     `-` to `DEAD` on it (legacy arm only);
   - **7.9:** `tools/compare_analyses.py:176`, whose numeral pattern reads IV, iv and It6 as I and i (a hit whose
     `text` begins `adjudication 2026-12-20:`, at that place, on the row of `_rn_base` it concerns or with address
     `-`);
   - **7.10:** `tools/compare_rn.py:179`, which cuts a numeral's suffix at its first slash (likewise, with the same
     prefix);
   - **5.C1:** the record arm's augmented sixth, written on the chord staff as a tonic major triad
     (`src/notation/internal/notationimplodebridge.cpp:1109`, with `src/composing/analysis/joint/jointprimitives.cpp:216`
     and `src/composing/analysis/joint/jointdecoder.cpp:196` named in `where`), matched against F-5.1-4; with address `-` (no row
     sits at line 1109); and the comment at `src/composing/analysis/chord/chordvoicing.cpp:223` to `:224`, a NEW
     wrong-comment hit (the adjudication owes it as a new row of group E, tied to F-4.1-1; F-5.1-13 covers only
     `chordanalyzer.h:846` and `:853`), on 5.C1's row `src/composing/analysis/chord/chordvoicing.cpp:221:literals:1`.
     Both 5.C1 items are 5.C1's and win over item 2's rule for off-row instances (which would give them to 5.3
     and 4.1).
   The prefixes `P6 2026-12-20:` and `adjudication 2026-12-20:` mark corrections the Cowork side recorded before this
   pass: the `all` check counts their disagreement lines apart, not in the error estimate.
   (c) **The ruling of 2026-12-20, 09:05, item 3:** the spelling findings stand under the reading that L3-S5 is not
   broken by a display that shows its own respelling; a hit does not reopen that reading.
7. **The tables**, in `tools/audit/specaudit/pass2_bundle47/N/`: `catalog.csv` (one line for each REVIEW type of
   the batch, `kind` `REVIEW`, `rows_checked` the batch's rows, `script` `-`), `hits.csv` and `disagreements.csv`,
   in §7's form. **Before the check, go over your working notes once:** every problem you noted in a batch file is
   in `hits.csv`. Check with `--piece N` (`--commit HEAD` in phase I; `--commit <freeze 1>` for a catch-up batch).

## 6. The P4 pieces' briefs

**The rows and populations** (`records/cowork/audit_p4/p4_rows_bundle47.py` lists them): the row list's rows of kind
`branches` and the catch-up rows of part `unit` of that kind. **src** (799 rows, C++ under `src/`): populations `A`
(the 361 Bach chorales) and `B` (the 23 large scores of `kLargeCorpus`), through piece T's in-app test, and `D` (the
drivers, through the counter compiled into batch_analyze; a `src/` file batch_analyze does not link gets no count
there). **tool** (699 rows of `tools/batch_analyze.cpp`): `D`. **py** (1,702 rows of the Python tools): `D`, counted by
`p4_pybranch.py` (read its docstring: what `left`, `right` and `mixed` mean for `if`, `while`, a ternary, `for` and
`try`).

**The groups** (the same for pieces P and W):

| Group | Files | Rows |
|---|---|---|
| 1 | `chordsymbolformatter.cpp`, `tonicizationlabeler.cpp` | 270 |
| 2 | `notationtuningbridge.cpp` (130), `tuning_utils.h`, `just_intonation.h`, `pythagorean.h`, `quarter_comma_meantone.h`, `tuning_system.h`, `tuning_registry.cpp`, `notationinteraction.cpp`, `composingconfiguration.cpp`, `composingpreferencesmodel.cpp`, `appfactory.cpp`, `appmenumodel.cpp` | 200 |
| 3 | `keymodeformatting.cpp`, `notationcomposingbridge.cpp`, `notationcomposingbridgehelpers.cpp`, `notationimplodebridge.cpp`, `notationcontextmenumodel.cpp`, `paramoverride.cpp`, `jointnotationproducer.cpp` | 169 |
| 4 | `harmonicvocabulary.cpp`, `chordvoicing.cpp`, `jointfactadapter.cpp`, `textureclassifier.cpp`, `voiceleadingprofiles.cpp`, `voicelinearview.cpp`, `phraseboundaryview.cpp` (1 row and the 13 catch-up rows), `keycollectionprobe.h`, `jointdecoder.cpp`, `jointrender.cpp` | 160 |
| 5 | `tools/batch_analyze.cpp` (5a: lines up to 3271, 350 rows; 5b: lines from 3272, 349 rows) | 699 |
| Q1 | `compare_analyses.py`, `run_bach_preset.py`, `dcml_parser.py`, `c1_reliability.py`, `mode_grading_adjudication_probe.py`, `analyze_inversion_errors.py`, `inject_m21_rn.py`, `robust_stop_diff.py`, `conformal_check.py`, `tests/test_metric_scripts.py`, `tests/test_metric_primitives_l0l1.py`, `producer_key_modes.py` | 566 |
| Q2 | `compare_rn.py`, `a8_rebaseline_measure.py`, `compare_omnibook.py`, `theta_fit.py`, `music21_batch.py`, `characterise_bir_false.py`, `check_parity.py`, `measure_fanout.py`, `status_archive_sweep_check.py`, `test_batch_analyze_regressions.py`, `tests/test_oracle_root_metric.py`, `tests/test_dcml_parser_figbass_pedal.py` | 570 |
| Q3 | `classify_key_disagreement.py`, `cc_eg2_probe.py`, `stage5_fit_driver.py`, `measure_joint_probe.py`, `oracle_root_metric.py`, `run_validation.py`, `calibration_fit.py`, `open_items_split_check.py`, `cc_oi125_extrapolation_probe.py`, `robust_stop_restamp.py`, `tests/test_snapshot_sources.py`, `tests/test_cross_language_constants.py` | 566 |

(The Python files are under `tools/`; the C++ files' paths are the row list's.)

### 6.1 Piece D — the drivers (Opus)

Write `<scratchpad>/D/drivers.csv` (`driver,kind,command,after,minutes,covers,reason`, one header, UTF-8, LF, written
with Python's `csv` module): the standard runs of the measurement tools and of batch_analyze that reach the rows,
read first in `BUILD_AND_TEST.md`, `tools/REPRODUCIBILITY.md` and each tool's own argument parser and docstring.
Read `records/cowork/audit_p4/p4_run_drivers.py`'s docstring for what a line means: `kind` `python` (a script under
`tools/` with its arguments, or `-m pytest <test files>`) or `exe` (`{BA}` and its arguments); `{SCRATCH}` is the
driver's own empty output folder, `{REPO}` the repository's root; a driver that reads another's output names it as
`{SCRATCH}/../<that driver>/out/...` and lists that driver in `after`. **Paths in `command` use forward slashes only**
(no backslash anywhere: the runner splits the command as a POSIX shell would, where a backslash escapes); a path
with a space is written inside double quotes within the field (for example `"{REPO}/tools/extra scores/large/<file>"`;
Python's `csv` module quotes the field itself); every path built from a placeholder (`{SCRATCH}`, `{REPO}`,
`{BA}`) is written inside double quotes too, since the scratch folder's path may hold a space; the repository's
paths are written from `{REPO}`, never from a drive letter. `after` is empty when the driver depends on no other. **Every output goes under `{SCRATCH}`**: a tool
whose default writes into the repository (for example `run_validation.py --output tools/`) is given an output path
under `{SCRATCH}`, and a tool that can only write into the repository gets no driver. **No driver needs the network,
a secret, or data that is not on this machine**; a corpus is named by the path the documents give, after checking it
exists (`git ls-files` for one in the repository; Glob, or the Read tool on one of its files, for one outside).
Cover: batch_analyze on the Bach chorales and on a few large scores with `--joint-inference
"{REPO}/tools/joint_estimator"`, with each joint diagnostic option, with `--section-level`, `--param-override` and the
other options its `main` reads, and on its default pipeline; `python tools/test_batch_analyze_regressions.py
--batch-analyze {BA} --repo-root {REPO}`; every Python tool with rows that can run on data here, in its documented
form; and the tests under `tools/tests/` with pytest. `covers` names the row files a driver reaches (`;`-joined:
Python files of the groups Q1 to Q3, or `tools/batch_analyze.cpp`; never a file under `src/`); `minutes` is your estimate of its run time on one
core (from the documents or the size of its inputs; you may run a tool's `--help`, nothing else); the sum of
`minutes` divided by first check 7's K is at most 240. A Python file with rows that no driver can cover is left out,
and your returned notes say why (its rows become `NO-DRIVER`). Do not run any driver. Return the file's path and your
notes.

### 6.2 Pieces P1 to P4, P5a and P5b — the C++ predictions (Sonnet, one per group)

For each branch row of the group, write one line per population it takes (src: `A`, `B`, `D`; tool: `D`) to
`<scratchpad>/<X>/pred_<group>.csv` (`address,population,prediction,reason`, one header line, UTF-8, LF, Python's
`csv` module; P5a and P5b write `pred_5a.csv` and `pred_5b.csv`). `prediction` is what you expect the branch to do on that
population: `DEAD` (its condition is never evaluated), `ALWAYS-TRUE`, `ALWAYS-FALSE`, `MIXED`, or for `A` and `B`
only `NOT-DRIVEN` (code whose only production caller is application start-up, a menu or a preference page, which
the test binary does not run); `reason` is one sentence from the code. **Population A and B's driver** (piece T)
runs, at the settings' defaults: the annotation over the whole score, the status bar at three ticks and the chord
track over the whole score (as the third portion's P4 did), and **the tuning paths**: on a fresh load,
`applyRegionTuning` over the whole score and then `applyTuningAtNote` at the first note of the first, the middle and
the last measure, with the score's tuning system and mode taken in rotation (score i of its population uses
`TuningRegistry::allKeys()[i mod n]` and mode `(i div n) mod 2`, `TonicAnchored` then `FreeDrift`). A score of more
than 4,000 events runs none of these (twelve of B's 23 in the earlier runs). **Population D** runs `drivers.csv`
(`tools/audit/specaudit/p4_bundle47/drivers.csv`): a src row counts there only if batch_analyze links its file (its
CMake target, read at freeze 1) and a driver's options reach it. A branch reached by none of these (trace the callers
with `git grep <freeze 1>`) is `DEAD`, and its reason says so. For a ternary or an `else if`, the condition is the one
the row's line tests. Reads: the group's files and their callers at freeze 1 (`git show <freeze 1>:<path>`), the row
lists, the blind pass's `verdicts.csv` of the batches holding the group's files (their `edges`, `consumers` and
`reason` columns), `records/cowork/audit_settling/out/settle_reading_c.csv`, and `drivers.csv`.

### 6.3 Pieces Q1 to Q3 — the Python predictions (Sonnet, one per group)

For each Python branch row of the group, one line with population `D` to `<scratchpad>/Q<k>/pred_Q<k>.csv` (same
form):
`DEAD` (never reached by any driver), `ONE-WAY` (reached, always the same way), `MIXED` (both ways), or `NO-DRIVER`
(only for a file no line of `drivers.csv` covers). Read the file at freeze 1 (`git show <freeze 1>:<path>`) and the drivers that cover it
(`tools/audit/specaudit/p4_bundle47/drivers.csv`'s `covers` and `command`), and predict under exactly those
commands. `p4_pybranch.py` counts only the
driver's own process, so code a tool runs in a child Python process is `DEAD` unless another driver runs it directly.

### 6.4 Pieces W1 to W5 — the wraps (Sonnet, one per group)

In the working tree, in the group's files only:
1. **The wraps.** Write the call fully qualified, `mu::composing::analysis::audit::fire` (shown below as `fire`).
   In each branch row's condition, wrap the tested expression once: `if (cond)` becomes `if (fire("<address>",
   cond))`; `c ? x : y` becomes `fire("<address>", c) ? x : y`; `else if (cond)` likewise. A condition split over
   several lines, or a `?` that begins its line, is wrapped whole. `<address>` is the row's address exactly. The
   expression is evaluated once, as before. Where it does not convert to `bool` implicitly (a `std::function`, a
   `std::optional`, a smart pointer), write `fire("<address>", static_cast<bool>(<expr>))`. Where the condition is
   a declaration (`if (auto x = ...)`), rewrite it with an initializer (`if (auto x = ...; fire("<address>",
   static_cast<bool>(x)))`) so the variable keeps its scope, as the third portion's run did. Where several tests of
   one kind stand on one row's line, `n` counts them from left to right. **On five lines a row's tests are of two
   kinds** (`jointfactadapter.cpp` lines 290 and 291, `chordsymbolformatter.cpp` lines 108 and 109,
   `tools/batch_analyze.cpp` line 3285): there `n` 1 is the `if` or `else if` and `n` 2 the `?:`, whatever their
   order on the line.
2. **`switch` and `case` rows**, as the third portion's run did: take the value once into a new local just before
   the `switch` (`const auto auditSwitchValue = <expr>;`, a name not used in that scope), switch on it; for the
   `switch` row add `fire("<switch address>", true);` before it; for each `case` row add `fire("<case address>",
   auditSwitchValue == <label>);` before the `switch`, in the order of the labels. A wrap the compiler refuses in a
   `constexpr` function is a STOP.
3. **The include**, once per file: `#include "auditfirecounter.h"` in the path form the file's other composing
   includes take (`composing/analysis/auditfirecounter.h` outside `src/composing/analysis/`, and in
   `tools/batch_analyze.cpp`, whose other composing includes take that form).
4. Where a row's line holds no condition you can wrap, wrap the test the row's `context` in
   `tools/audit/specaudit/specaudit_branches.csv` names, and list it. A row you cannot place at all is a STOP.
5. List what you wrapped and any row placed by its `context`. Do not write the sites table.

### 6.5 Piece T — the header, the in-app test and batch_analyze's dump (the session's own)

1. **The header** `src/composing/analysis/auditfirecounter.h`: take it as it is at `39ae85235d`
   (`git show 39ae85235d:src/composing/analysis/auditfirecounter.h`), with one change: `kCacheSize` is `4096`, not
   `1024`, its comment saying why (this run compiles up to 1,498 ids, and string literals in headers can give one
   id several addresses; a full cache would send every uncached `fire` through the mutex).
2. **batch_analyze's dump.** In `tools/batch_analyze.cpp`'s `main`, at its start: if the environment variable
   `AUDIT_P4_FIRE_OUT` is set and not empty, call `mu::composing::analysis::audit::setEnabled(true)`, then call
   `mu::composing::analysis::audit::readCounts()` once and discard its result (this builds the counter's function-
   local statics, its mutex and its map, before the registration, so that C++ destroys them after the handler runs,
   not before), and only then register with `std::atexit` a function that writes `<AUDIT_P4_FIRE_OUT>/ba_<process id>.csv` (`address,true_count,false_count`,
   one line per id `readCounts()` returns; the process id from `_getpid()` of `<process.h>` on Windows, `getpid()`
   elsewhere). **The standard path never reaches `atexit`:** it ends (lines 5755 to 5758 at the start commit) with
   `::TerminateProcess` and `std::_Exit(0)`, which skip every handler, as its comment at line 5724 says. So also call
   the same write function by hand immediately before that `#ifdef _WIN32` (after `delete score;`, below the
   `keycollectionprobe::writeCounters` call that sits there for the same reason), guarded by one `static bool`
   once-flag that the function sets, so the `atexit` copy on the diagnostic paths and the hand call never both
   write. Without the variable nothing changes.
3. **The settings.** In the test, before any score, set the composing configuration and the chord-staff
   configuration to the defaults `composingconfiguration.cpp` declares (`setDefaultValue`) for every setting the
   paths read, directly and through their callees, as the third portion's piece T did, and record each value in the
   report. The tuning system and mode are set per score by the rotation (§6.2) through `setTuningSystemKey` and
   `setTuningMode` of `IComposingAnalysisConfiguration`, and set back to their defaults after the score.
4. **The test:** `TEST(AuditBundle47Fire, DISABLED_Sweep)` in `pipeline_snapshot_tests.cpp`, built as the third
   portion's `AuditPortion3Fire` (read it at `9da41d9450`, `git show 9da41d9450:<the test file>`), with these
   changes: the addresses are the src rows of `p4_rows_bundle47.py`, read at run time from the two row lists (kind
   `branches`; of the catch-up list only part `unit`) with a quote-aware CSV parse (the catch-up list quotes fields
   that hold a comma, such as `"voice-leading,L1"` in `charters`; do not assert that a line's comma count equals the
   header's); and after the chord track, **the tuning paths**, on a third
   fresh load of the same score: with the counter on, `applyRegionTuning(score, Fraction(0, 1), score->endTick())`,
   then `applyTuningAtNote(note, *TuningRegistry::byKey(<the score's key>))` at the first note of the first, the
   middle and the last measure, each call inside `score->startCmd(...)` and `score->endCmd()` as the app's callers
   do (read them in `notationinteraction.cpp`); counter off; close without saving. A score over 4,000 events runs
   none of the paths. It writes `fires_<k>.csv` (`address,population,evaluated,true_count,false_count`, one line per
   src row and population A and B, a row never reached `0,0,0`) and `scores_<k>.csv`
   (`population,score,events,run,note`) into `AUDIT_P4_OUT`, every text field quoted as CSV does. It changes no
   golden and writes nothing else.

## 7. The tables' form, and what a disagreement is

UTF-8, comma-separated, one header line, fields with a comma quoted.
- `catalog.csv`: `dt,kind,rows_checked,hits,script,reason`; `hits` the number of the piece's hits of that `dt`.
- `hits.csv`: `hit,dt,address,where,text,covered_by,arm,proposed_class`. `address` is a row of the piece or `-`;
  `where` is one or more `<path>:<line>` under `src/` or `tools/` joined by `;`, or `-`. `text` is one plain sentence
  a reader who does not know the code can follow (an owed item's prefix, a tag sentence and an arm statement may
  lengthen it). `covered_by` is the finding or findings that already state this instance (`F-6.4-7;F-7.S-3`), or
  `NEW`. `arm` by rule 8. `proposed_class` is `-` for a covered hit; for a NEW one, the class of the adjudication
  method (`1` to `7`), `NOT-ADJUDICABLE`, or `APPARATUS` for a hit about the project's own tools or records (one
  whose only place is a record or a root document goes in the returned notes, not the table).
- `disagreements.csv`: `address,pass1_verdict,pass2_verdict,dt,hit`: one line per row whose verdict a hit changes.
  `pass1_verdict` as in the blind `verdicts.csv`. A constant is never `UNCLEAR` (the ruling of 2026-12-16, 20:39); a
  `DEAD` constant that a production path reads is `ESTABLISHED` or `UNFIT`; a constant duplicated elsewhere stays
  `ESTABLISHED` if a fit or a definition fixes it (the copy is a DT-3 hit, not a verdict). A derived row the blind
  pass left `UNCLEAR` takes another word where the review settles it; a derived field only tests write is `UNCLEAR`
  (the ruling of 2026-12-19, 09:22, item 2).
- The P4 tables are the scripts' (`p4_check_bundle47.py`'s docstring gives each header).

## After freeze 2

### Act 14 — remove the counter (the session)

`git revert --no-edit <the instrument commit>`, push. Then `git diff <the start commit> HEAD -- src/
tools/batch_analyze.cpp` must print nothing (into a scratchpad file; read it); otherwise STOP. Rebuild
`composing_tests`, `pipeline_snapshot_tests` and `batch_analyze` so the build folder matches the tree again, and run,
all at once as in first check 8, `composing_tests.exe`, the K snapshot shards and the regression script: their pass
lines, for the report. Record the revert's hash.

### Act 15 — the self-checks, 43, in waves of at most ten

Now, and not before, start one fresh subagent (`model: opus`) per table-writing piece of phase I and wave 5 (the seven catch-up
blind batches, the sweep, the 28 row batches and the seven catch-up review batches), at most ten in one message, a
wave when the one before has returned. A catch-up blind batch's self-check gets the brief: "Read
`docs/rules/self_check.md` and carry out `CLAUDE.md`'s self-check on catch-up batch B's frozen tables in
`tools/audit/specaudit/bundle47_catchup/B/`, judged by `records/cc/instructions/cc_instruction_audit_bundle47_pass2_p4_2026_12_20.md`
§C (lines 463 to 513) and the blind dispatch's lines 1 to 771, and the code each line cites; open nothing under
`tools/audit/specaudit/pass2_bundle47/` or `tools/audit/specaudit/p4_bundle47/`. Change no table and write no file.
Return each point: the line it concerns and what you would now say of it." Every other piece's self-check gets: "Read
`docs/rules/self_check.md` and carry out `CLAUDE.md`'s self-check on piece P's frozen tables in
`tools/audit/specaudit/pass2_bundle47/<folder>/` (and, for the sweep, its script), with `DEFECT_TYPES.md` read whole
as it asks, and the code each line cites. Change no table and write no file. Return each point: the line it concerns
and what you would now say of it."

### Act 16 — the report, and its commit (the session)

Write `records/cc/reports/cc_report_audit_bundle47_pass2_p4_2026_12_20.md`: the start time and the Python version;
each first check's result and pass line; the processor count and K; the hashes of the start, landing, freeze 1,
predictions, instrument, freeze 2 and revert commits; act 1's output, verbatim; each piece's check-script last line,
verbatim; the `all` check's NOTE lines and total line, verbatim; per REVIEW type, by batch, the rows read at the
code; every NEW hit's id with its proposed class (by piece); the verdict disagreements over the 7,070 rows, with
those recorded by P6 or the adjudication counted apart and the rest feeding P6's error estimate, and the catch-up
disagreements over 682 rows, all read from the `all` check's total line; the tag disagreements, counted apart; the
catch-up blind batches' verdicts by word and their findings by kind (from their check lines); the owed items (§5 item
6) and what became of each self-check point of the blind pass; the subagents' returned notes; the 43 self-checks of
act 15, by piece; piece T's settings and their values; the session's fixes of refused wraps (act 7); the smoke run's two
batch_analyze times; the drivers that exited non-zero or timed out, with their logs' last lines; the P4 check's COUNT lines and last line, verbatim; per group and population, the rows that were
DEAD, one-sided (ALWAYS-TRUE, ALWAYS-FALSE, ONE-WAY) or mixed, each with its prediction, and the rows whose outcome
differs from their prediction; the rows dead on one population and live on another; the skipped and load-failed
scores; any row wrapped by its `context`; how long each piece and each shard took; new problem types proposed; what
would go to open-items rows; and what did not happen. Commit the report alone (subject `report: the audit's paste 2
over portions 4 to 7 (catch-up rows, second pass, P4), 2026-12-20`), push, and check the refs. If a STOP ended the
run, the report says where, and it is the only commit after the last one made (with act 14 done first if the counter
was committed).

### What this run does not do

It fixes nothing, tunes nothing, moves no golden, changes no specification, catalogue or record but those named in
§1, writes no open-items row, decides no class (it proposes), and certifies nothing: the four portions' sign-off is
the user's. It leaves `src/` and `tools/batch_analyze.cpp` as it found them. The meaning of each count is the Cowork
side's to read.
