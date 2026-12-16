# Report: the audit's sizing run, 2026-12-16

Written by Claude Code (Sonnet 5.5) for the dispatch `records/cc/instructions/cc_instruction_audit_sizing_run_2026_12_16.md`.
Every number below was read at its object in this session with the command named. Algorithm: none.

**Stop and resume.** The run stopped at act 3 step 3 (the hand check found one difference where none was expected) and
resumed on the Cowork side's decision, quoted word for word in section 4. That stop is resolved and is not a STOP for this
report's first line. No other stop occurred.

## 1. The first checks

- Banner (check 0): it records a check by a fresh reader that wrote none of the file, and names the changes made after it.
- The file was read alone as the first tool call. Start time `date -Iseconds`: `2026-12-16T02:35:44+01:00`; the run's date is 2026-12-16.
- Tip: `.git/HEAD` read `ref: refs/heads/master`; `.git/refs/heads/master` and `.git/refs/remotes/origin/master` both read the start commit `ba7232117292794f3250535be9a743b4ae997866`.
- The pin: `git hash-object -w` of the dispatch gave `5421d59c4eff5ee66fc931af5285eeb821e0138f`.
- `size_cap_check.py`: exit 0 (`SIZE CAPS: PASS`). `upstream_push_disabled_check.py`: exit 0 (`DISABLED`).
- Session-start values (blob at the start commit equals blob on disk in each case; size from `git cat-file -s`; carriage-return lines from the Grep count):

  | File | Size | Lines ending in a carriage return | Sum | Expected |
  |---|---|---|---|---|
  | `STATUS.md` | 12041 | 0 | 12041 | 12041 |
  | `DECISIONS.md` | 121681 | 772 | 122453 | 122453 |
  | `tools/audit/nongating_apparatus_rows.json` | 176093 | 2659 | 178752 | 178752 |

- Working tree: every blob of both tables printed the blob shown; `changed_paths.py` listed the three modified files, the finer-archive file (blob `1df4f20771…`, as expected) and the untracked files of the table; `tools/audit/specaudit/` was absent (Glob). Left over in the tree at the end: 412 changed-path records in all (`changed_paths.py`, last line), the modified finer-archive file among them; none is staged.
- Python: `3.14.3 (tags/v3.14.3:323c59a, Feb 3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)]`. The new operating mode was checked by the writer on 3.10 to 3.13 only; this run is on 3.14.3 and its results still matched byte for byte.

## 2. Act 0: the guard run at the start

`gen_guard_state.py` exit 0. Summary read from `guard_s.json`: run 76, passing 63, failing 13. The start-run blob equals the committed blob (`7f520974fb…`). `guard_state.json` restored by rule 6, no carriage-return lines; `changed_paths_establishment.json` was not listed as modified. R-9's condition held: the runs of `gen_status_batch_bound.py` and `gen_evidence_pin_membership.py` both have `exit_code` 0.
Comparison with the committed state (`cmp_guard.py`, act 1 step 4): `runs 76 -> 76 summary 76 63 13 27 differences 0`.

## 3. The commits

- **Z1** `d180a9c1bcca0669d784058b0c32adfca6e96fc9`: 16 files, 3 modified and 13 added, 2052 insertions and 66 deletions (`git show --stat HEAD`).
- **Evidence pin:** `gen_evidence_pin_membership.py --check` exit 0, first line `the evidence pin's class membership re-derives`. Z1b was not needed and did not land.
- **Z2** `ed09b6440c64eaeb421e37f8cb74c7a56d61feb8`: 10 files, `gen_inventory.py` modified and nine files under `tools/audit/specaudit/` added; 33927 insertions and 4 deletions.
- **Z3** `1838ebd7e9637a20ea5086b3f1593d5a385c735c`: 6 files under `tools/audit/specaudit/`: `manifest.json` modified, `counts.csv`, `second_tagger_agreement.csv`, `second_tagger_input.tsv`, `tag_table.csv` and `tag_table_input.tsv` added; 790 insertions and 1 deletion.
- Each push was verified: both `.git/refs/heads/master` and `.git/refs/remotes/origin/master` held the new commit.

## 4. Act 2 and act 3

**Act 2.** The five July modes exited 0 before the patch and 0 after it. The five replacements gave blob `2bbbf6af4fdf552ac21a7435b672f952299cad39`, as expected. For each of l1l2, l3, l4, l5 and oi199: `cmp_modes.py` gave `differences 0` (9, 9, 9, 10 and 10 files) and `cmp_text.py` gave `equal`.
The new mode (`--layer specaudit --self-check`) exited 0; its output equals the expected file (`equal`). Its first six lines (`sa_out.txt`):

```
gen_inventory specaudit: populations (files / code files / functions literals branches fields decls crosslayer io):
  A 255 / 191 / 2419 11049 3027 1108 336 591 3
  B 144 / 135 / 1076 3072 5195 142 0 264 702
  C 26 / 26 / 735 513 2183 13 225 479 0
  A outside_tests 132 / 837 3157 2526 1069 308 374 0
  A under_tests 123 / 1582 7892 501 39 28 217 3
```

All eight blobs under `tools/audit/specaudit/` equal the table of act 2 step 4 (`file_list` `e6d54ab5c1…`, `specaudit_branches` `3c89405a5b…`, `specaudit_crosslayer` `70c21b8a2f…`, `specaudit_decls` `7d8fbc3f0f…`, `specaudit_fields` `e67b61756…`, `specaudit_functions` `dd6982366d…`, `specaudit_io` `31c465917c…`, `specaudit_literals` `48ce8ac275…`). The manifest check: `head_commit is the current commit content 4ce37e49a28779dcce7d01665d49886b6a15f4b5`, exit 0.
`sa_err.txt` (three lines, Python's parser on some tools' sources):

```
<unknown>:9: SyntaxWarning: "\s" is an invalid escape sequence. Such sequences will not work in the future. Did you mean "\\s"? A raw string is also an option.
<unknown>:10: SyntaxWarning: "\s" is an invalid escape sequence. Such sequences will not work in the future. Did you mean "\\s"? A raw string is also an option.
<unknown>:9: SyntaxWarning: "\s" is an invalid escape sequence. Such sequences will not work in the future. Did you mean "\\s"? A raw string is also an option.
```

**Act 3.** The draw (`draw.py`) compared `equal` to the expected draw. The hand-check subagent replied: `chordvoicing.cpp 47 items (2 functions, 45 branches), spellingview.cpp 9 items (3 functions, 6 branches), textureclassifier.cpp 20 items (4 functions, 16 branches)`. `handcheck.txt` whole (exit 1):

```
src/composing/analysis/chord/chordvoicing.cpp function hand 2 tool 2 equal
src/composing/analysis/chord/chordvoicing.cpp branch hand 45 tool 45 equal
src/composing/analysis/engravingbridge/spellingview.cpp function hand 3 tool 3 equal
src/composing/analysis/engravingbridge/spellingview.cpp branch hand 6 tool 6 equal
src/composing/analysis/voiceleading/textureclassifier.cpp function hand 4 tool 4 equal
src/composing/analysis/voiceleading/textureclassifier.cpp branch hand 16 tool 17 only by hand [] only by the tool [181]
files 3 differences 1
```

The expectation (differences 0) did not hold, so the run stopped at act 3 step 3 and resumed on this decision. It is quoted word for word:

> Cowork's decision on the stop at act 3 step 3. Line 181 of src/composing/analysis/voiceleading/textureclassifier.cpp at the current commit is `if (canLater) {`, a branch by the hand check's own definition (b). The difference is therefore a miss by the hand-check subagent, not by the extraction; the writer's own hand check, recorded as [checked] in the dispatch's banner, lists line 181. The extraction is taken as established on the three files. Do not re-run act 3 and do not edit the dispatch. Go on with act 4, then acts 5, 6, 7 and 8, exactly as written. In the report's act 3 part, put handcheck.txt whole, say the run stopped at act 3 step 3 and resumed on this decision, and quote this message word for word. This stop is resolved: it is not a STOP for the report's first line. Everything else as the dispatch says.

Before the decision I had read line 181 of the file: it holds `if (canLater) {`, which agrees with the decision.

## 5. Acts 4 and 5: the tagging

Ten taggers ran in parallel, each on its batch. One-line replies (files tagged), batches 1 to 10: 21, 6, 6, 18, 20, 11, 11, 13, 16, 10 (132 in all). All ten tables existed before act 5 started. The second tagger started only after all ten had replied and replied `I tagged 20 files and wrote the table to <scratchpad>/tags_second.tsv`.
Merges (act 6 step 0): `tables 10 lines 132 problems 0` and `tables 1 lines 20 problems 0`, both exit 0.

## 6. Act 6: counts, agreement, commit

The check run in the scratchpad exited 0 on the first try (no invalid table, no correction tagger, no exit 3). The tables were copied into the tree (`tables 1 lines 132 problems 0`, `tables 1 lines 20 problems 0`); the run in the tree exited 0 and its output equals the check run's (`equal`). In the tree: `manifest.json` modified, the five files named in the dispatch untracked, and the eight blobs of act 2 unchanged. `tags_out.txt` whole:

```
tag table: 132 files tagged by judgment, 123 tagged test by the tool
  status n/a: files 123 functions 1582 branches 501
  status partly retires: files 5 functions 20 branches 111
  status retires: files 3 functions 5 branches 76
  status survives: files 109 functions 689 branches 1671
  status unclear: files 15 functions 123 branches 668
  tag L0: files 2 functions 24 branches 27
  tag L1: files 2 functions 1 branches 3
  tag L2: files 51 functions 283 branches 979
  tag L3: files 14 functions 107 branches 237
  tag measurement: files 2 functions 4 branches 4
  tag mixed: files 25 functions 162 branches 785
  tag outside: files 24 functions 217 branches 94
  tag test: files 123 functions 1582 branches 501
  tag voice-leading: files 8 functions 19 branches 88
  tag write-back: files 4 functions 20 branches 309
reconciliation: ok
second tagger: files 20 tag agreements 17 (95% Wilson 0.640 to 0.948) status agreements 19 (95% Wilson 0.764 to 0.991)
gen_inventory specaudit: populations (files / code files / functions literals branches fields decls crosslayer io):
  A 255 / 191 / 2419 11049 3027 1108 336 591 3
  B 144 / 135 / 1076 3072 5195 142 0 264 702
  C 26 / 26 / 735 513 2183 13 225 479 0
  A outside_tests 132 / 837 3157 2526 1069 308 374 0
  A under_tests 123 / 1582 7892 501 39 28 217 3
```

**Agreement against the expectation (at least 17 of 20 each): met.** Tags 17 of 20, statuses 19 of 20. The tag count sits exactly on the threshold, and its 95% Wilson interval (0.640 to 0.948) is wide, so with 20 files the agreement rate is known only roughly (#24); the sample cannot distinguish a true rate near 0.65 from one near 0.95.
Files on which the two taggers differ (`second_tagger_agreement.csv`, reasons not copied):

| File | First tag (charters) | Second tag (charters) | First status | Second status |
|---|---|---|---|---|
| `src/composing/analysis/engravingbridge/phraseboundaryview.cpp` | mixed (L1, voice-leading, L3) | mixed (L1, voice-leading) | survives | survives |
| `src/composing/analysis/engravingbridge/regiontoneprimitives.cpp` | mixed (L0, L2) | mixed (L1, L2) | partly retires R5 | partly retires R5 |
| `src/composing/analysis/scoreharvest/metricweights.cpp` | mixed (L0, L1, L2) | mixed (L1, L2) | survives | survives |
| `src/composing/analysis/param/paramoverride.h` | outside | outside | unclear | partly retires R1 |

The three tag disagreements are all within `mixed` (both taggers say mixed; they differ on which charters); the one status disagreement is on `paramoverride.h`.

## 7. Act 7: the guard run at the end

`gen_guard_state.py` exit 0. End-run blob `7f520974fb…`, equal to the start-run blob. `cmp_guard.py` of the two copies: exit 0, `runs 76 -> 76 summary 76 63 13 27 differences 0`. Act 7 equals act 0, so no check passed at the start and failed at the end. `guard_state.json` restored by rule 6, no carriage-return lines, not listed by `changed_paths.py`. Nothing committed.

## 8. For the next Cowork sitting

`git diff --stat ba72321172 HEAD -- STATUS.md DECISIONS.md tools/audit/nongating_apparatus_rows.json` printed nothing (0 bytes of output): the run changed none of the three session-start comparison files.

## 9. The self-check, made after Z3 (rule 10)

The diffs of Z2 (`gen_inventory.py`, 294 lines changed) and of Z3 (the manifest, 328 lines; the five new files are data written by the tool) were each written to a scratchpad file and read; `docs/rules/self_check.md`, `docs/rules/conventions.md` and `DEFECT_TYPES.md` were read whole. The Z2 diff is the five replacements of the patch file and nothing else (its blob equals the expected one).

1. **Principles touched and conformance.** The tool is a measurement tool and no analysis behavior changes (#14 does not apply). One path per concern (#6): the new operating mode reuses the existing extraction functions and the tools enumeration, and adds no second extraction. #16: the manifest carries the head commit, the script blob and no corpus hash (stated in its own note). #12: no information lost; the July modes are byte-equal. #19: the extraction is established on the three files by the hand check, with the one difference resolved by the Cowork side's decision above; the tag table and the second tagger's table are data by judgment, not an established measurement, and the agreement is reported with its intervals. #20 does not apply (no fit). DT-26: the tool reconciles every sum against population A's totals and printed `reconciliation: ok`. DT-21: the tags were decided at the code by the taggers, not inherited from the July tables.
2. **Conventions.** American English: the diffs and this report use it. No self-invented labels: the labels `survives`, `unclear`, `retires`, `partly retires`, `write-back`, `mixed` and the populations A, B and C come from the brief and the patch, not from this run. Music-theory words: the patch text and the tool use bare *mode* for an operating mode (`--layer` mode, "the new mode"), bare *instrument* for a measurement tool (the manifest key `"instrument"`, the identifier `list_instrument_scope`), and bare *tag* and *score* in the sense of a label and in file names. The two uses of *instrument* repeat what the existing modes already carry; the bare *mode* is new text in the patch. I did not change any of them (the patch file is the Cowork side's and the self-check records findings, not fixes). I used *operating mode* in this report.
3. **Numbers cited to their objects.** Each number in this report was read in this session from the object named in its section (the commands are in the sections above); none was copied from the dispatch.
4. **File-tools rule.** Working-tree files were read with the Read and Grep tools. Shell was used for git object queries, `changed_paths.py`, the generators and the comparison scripts, and a few small `python -c` prints of scratchpad files (`merge1.txt`, `merge2.txt`, `cmp_e.txt`); those are scratchpad copies, not repository files.
5. **Uncertainty.** The second tagger's agreement rests on 20 files (intervals in section 6); the hand check covers three files; the Python version 3.14.3 is outside the range the writer tested.

**Findings recorded for the Cowork side, none fixed:**

- The hand-check subagent missed line 181, so the hand check is not an independent count of branches with zero error; the extraction was nevertheless accepted by the decision above.
- The manifest's `head_commit` in Z2 names Z1 (the commit it was generated on); the tag run in Z3 rewrote it to name Z2. That is the tool's normal behavior and is why `manifest.json` shows as modified in Z3.
- `git add` printed `LF will be replaced by CRLF` for files this run staged (`guard_state.json`, the dispatch); the committed blobs of the eight CSV files matched the expected blobs, so the warning did not change them.
- The tag `write-back` holds 4 files with 309 branches (`tag write-back: files 4 functions 20 branches 309` in section 6, the tool's own line); the next surface rules on its scope, as the dispatch says.
- The three `SyntaxWarning` lines in `sa_err.txt` come from Python parsing some tools' sources and have no effect on the output.
