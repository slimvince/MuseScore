# Report: the audit's first portion's run, 2026-12-16

Run by Claude Code (Sonnet, `claude-sonnet-5-5`) from `records/cc/instructions/cc_instruction_audit_portion1_run_2026_12_16.md`.
No step stopped. Every expectation of the instruction's banner held, except one note on the second tagger (below).

## 1. First checks (each read at its object in this session)

- Check 0: the banner records a fresh reader's check and the changes after it. Held.
- Start time `2026-12-16T11:56:53+01:00`; the run's date is 2026-12-16.
- Tip: `.git/HEAD` is `ref: refs/heads/master`; both refs read `2bcb585bb30d965b5c914efc566dd671661d56b6`, the start commit.
- The instruction's pin (`git hash-object -w`): `076dd2483e81ff990808de4bb0045d566e0ec8c6`.
- `size_cap_check.py`: exit 0, SIZE CAPS: PASS. `upstream_push_disabled_check.py`: exit 0, DISABLED.
- Session-start sums (blob at the start commit equals blob on disk; size plus lines ending in a carriage return):
  STATUS.md 12041 + 0 = 12041; DECISIONS.md 121681 + 772 = 122453; nongating_apparatus_rows.json 176093 + 2659 = 178752. All three equal; none read.
- Working tree: every blob of both tables of check 7 matched; no STOP-class path. `changed_paths.py` listed 420 records at the start.
- Python 3.14.3 (the last run's version).

## 2. Act 0 and act 7: the guard runs

- Start run: exit 0; summary run 76, passing 63, failing 13, historical records 27. Its blob equals the committed
  `guard_state.json` blob. R-9's condition held: `gen_status_batch_bound.py` and `gen_evidence_pin_membership.py` both exit 0.
- Act 1's comparison, committed against start run: `runs 76 -> 76 summary 76 63 13 27 differences 0`.
- End run: exit 0, the same blob as the start run; the comparison start against end: `runs 76 -> 76 summary 76 63 13 27 differences 0`, exit 0.
  Act 7 equals act 0. No check passes at the start and fails at the end.
- `guard_state.json` was restored by rule 6 after both runs; it has no line ending in a carriage return and `changed_paths.py` does not list it.
  `changed_paths_establishment.json` was never listed.
- **Departure to report:** act 7's guard run exceeded the 600000 ms timeout the instruction names, so the shell moved it to the background and it ran to its end (exit 0). It was not stopped or restarted. Act 0's run finished inside the timeout.

## 3. Commits

- Y1: `1e52fe90ed`, 24 files (21 `create mode`, 3 modified), 10657 insertions, 54 deletions. Pushed; both refs read it.
- Y1b: not made. The evidence-pin check exited 0 with the first line `the evidence pin's class membership re-derives` (members 8, pinned 6, UNRESOLVED 0).
- Y2: `41aadb4e2f`, 5 files, 177 insertions, all new (`outside_units.tsv`, the two input tables, the tag table, the agreement file). Pushed.
- Y3: `d9d66a2039`, 1 file, `portion1_rows.csv`, 294 lines (header and 293 rows). Pushed.
- Each push was `git push origin master`, exit 0.

## 4. Act 2: the unit list and the draw

`ou_out.txt`, whole:

```
outside_units: caller units outside tests 56, exempt under reading C 12, to tag 44 (function 32, file-scope 12)
  rows to tag: branches 378 literals 61; exempt: branches 41 literals 20
  exempt (12 function units: 7 in notationcomposingbridge.cpp, 4 in notationcomposingbridgehelpers.cpp, 1 in notationharmonicrhythmbridge.cpp)
```

The comparison with the expected stdout: `equal`. `outside_units.tsv` blob `7ba992a62e0947c1288a6ed0d6f5c7ceb892d308`, as expected. The draw: `equal` to the expected draw (candidate units 44, 20 samples).

## 5. Acts 3 and 4: the subagents' one-line replies

- Batch 1 (18 units given): "18 units tagged."
- Batch 2 (17 units given): "16". **The reply is one short of the 17 lines given;** the merge counted 44 lines in all, so the table holds all 17. A subagent's reply is not evidence; the merge is.
- Batch 3 (9 units): "9".
- Second tagger (20 units): "20 units tagged."

## 6. Act 5: the merges, the agreement, the counts

- Merge of the three tables: `tables 3 lines 44 problems 0`, exit 0. Merge of the second: `tables 1 lines 20 problems 0`, exit 0. Sample check: `table 20 sample 20 missing 0 extra 0`, exit 0. No fault, no correction round.
- Check run exit 0; the tree run exit 0; the tree run's stdout equals the check run's (`equal`). `outside_units.tsv` blob unchanged.
- `ou_count.txt`, whole:

```
outside unit tag table: 44 units
  tag L2: units 5 rows 6 (branches 6 literals 0)
  tag mixed: units 5 rows 178 (branches 142 literals 36)
  tag outside: units 21 rows 165 (branches 144 literals 21)
  tag write-back: units 13 rows 90 (branches 86 literals 4)
  units for the first portion (L0, L1, or mixed with L0 or L1 among its charters): 1
reconciliation: ok
second tagger: units 20 agreements 16 (95% Wilson 0.584 to 0.919)
```

- **Agreement: 16 of 20, the expectation's floor ("at least 16"), met exactly.** The 95% Wilson range of 0.584 to 0.919 holds values well below the expectation's 0.80, so the sample neither establishes agreement at 0.80 nor refutes it (#24). The sum of units per tag is an identity and cannot fail on a valid table.
- Units on which the two taggers disagree (tags only, from `outside_unit_second_agreement.csv`):
  - `F:...notationcomposingbridge.cpp:1386:addHarmonicAnnotationsToSelection`: first `mixed` (write-back, L2), second `write-back`.
  - `F:...notationcomposingbridge.cpp:703:analyzeHarmonicContextAtTick`: first `L2`, second `outside`.
  - `S:src/notation/internal/notationcomposingbridge.cpp`: first `outside`, second `mixed` (L2, write-back).
  - `S:src/notation/internal/notationcomposingbridgehelpers.cpp`: first `outside`, second `L0`.

## 7. Act 6: the first portion's row list

`p1_out.txt`, whole; `p1_err.txt` empty:

```
first portion: rows 293 (A-L0L1 226, A-mixed 64, outside 3)
  rows of A by tag: L0 104, L1 122
  outside: units 1 (L0 0, L1 0, mixed 1), branches 0, literals 2
reconciliation: ok
```

The outside part takes one unit, and it is tagged **`mixed`** (the banner's reading places it):
`S:src/notation/internal/notationcomposingbridgehelpers.h`, charters L0, L1, L2, write-back. It holds the unit row and 2 literal rows (3 rows). No outside unit is tagged L0 or L1 alone. The second tagger agreed with the first on this unit (`mixed`, the same four charters).

## 8. Remaining untracked paths

`changed_paths.py` at the end lists 413 records: 412 untracked, 1 modified. The modified one is `tools/audit/claude_md_finer_archive.json` (it was modified at the start and is never staged). Two untracked paths are the files rule 7 names; the other 410 are under `scratch_artifacts/`, `Claude outputs/`, `Codex research inventory/`, `docs/research_papers/` and `external resarch summary/`. No `__pycache__/` folder is listed. At the start there were 420 records.

## 9. For the next Cowork sitting

`git diff --stat <the start commit> HEAD -- STATUS.md DECISIONS.md tools/audit/nongating_apparatus_rows.json` printed nothing: this run changed none of the three session-start comparison files.

## 10. Findings for the Cowork side (recorded, not fixed)

1. **Second tagger, uncertainty.** 16 of 20 equals the floor with a wide range (see section 6). All four disagreements lie in the two files `notationcomposingbridge.cpp` and `notationcomposingbridgehelpers.cpp` (two at file scope, two function units), where code holds an L2 reading beside write-back or wiring.
2. **Reserved words (conventions, music-theory words).** The two scripts use bare *part* as a column name and heading (`portion1_rows.py`: column `part`, values `A-L0L1`, `A-mixed`, `outside`) in the sense of portion, and `outside_units.py`'s docstring writes "95% Wilson interval" where the convention wants *uncertainty range*. Both are bare non-musical uses; the instruction's own prose (and the landed tables) already carry the column name `part`, so renaming is a decision for the Cowork side.
3. **Subagent reply count** (section 5): batch 2's reply understated its table by one.
4. **Shell reads.** In this run `grep` and `python` heredocs were used on the output of `changed_paths.py` and on scratchpad copies (not on working-tree files), once a stray `outside_units.py --help` (no flag it accepts; it returned usage and wrote nothing), and one output file went to the shell's `/tmp` instead of the scratchpad. No working-tree file was read with a shell text utility.

## 11. The self-check (rule 10: made after Y2 was committed)

The two scripts as landed in Y1 were re-read against `docs/rules/self_check.md`, `docs/rules/conventions.md` and `DEFECT_TYPES.md`, each read whole this session, with the five items of the instruction's order (ii):

- **Guiding principles touched, and conformance.** #12 (no information loss): the tag tables keep every unit with its reason; the exempt units are listed by name. #15/#19: both scripts reconcile at objects (the unit counts against the scan in `outside_units.py`; each unit's branch and literal rows against `calls_callers.csv` in `portion1_rows.py`, exit 3 on mismatch), and the run's own reconciliation lines read `ok`. #16: the outputs are reproducible from fixed files (the draw uses a fixed seed; blobs of every input were checked at the start). #24: the agreement carries its Wilson range (section 6). No finding against #6, #7, #8 or #17: the scripts add no analysis code.
- **Conventions.** American English holds. No self-invented abbreviations beyond the repository's own tag names. Finding 2 above (bare *part*, *interval*).
- **Defect catalog (`DEFECT_TYPES.md`).** DT-23 (silent drop): `read_table` and `--count` report every fault on stderr and exit 2; `build()` indexes `scope_lines` directly and would fail loudly; no bare `except`. DT-24 (destructive default output): neither script has a default output path; `--out-dir`, `--list` and the output file are required arguments. DT-26 (scope-assumed enumeration): the unit list is taken from the whole-tree caller scan, and its count was compared to the expected stdout (56, 12, 44), not assumed. DT-25 (undocumented mode): the usage line lists every flag the code parses. DT-12 and DT-3: the two scripts repeat the path of `calls_callers.csv` in different files only by name, and `portion1_rows.py` reads the tag table and settled rows rather than re-deriving them; no finding.
- **Every number cited to its object.** Every number above was read in this session from the command or file named beside it (the Read tool on scratchpad files and tables, `git show --stat` and `git diff --stat` by commit, `changed_paths.py`).
- **File-tools rule.** Working-tree files were read with the Read, Grep and Glob tools; the departures are in finding 4.
- **Uncertainty (#24).** The only comparison with sampling noise is the second tagger's agreement (section 6). The guard comparisons and the reconciliations are exact (differences 0).
