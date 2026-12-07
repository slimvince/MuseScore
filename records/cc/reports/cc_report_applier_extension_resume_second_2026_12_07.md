# CC report — the applier-extension second resume run of 2026-12-07

**Instruction:** `records/cc/instructions/cc_instruction_applier_extension_resume_second_2026_12_07.md` (called
**this file** below), carrying out `records/cc/instructions/cc_instruction_applier_extension_resume_2026_12_07.md`
(**the first resume dispatch**), which in turn carries out
`records/cc/instructions/cc_instruction_applier_extension_and_landing_2026_12_07.md` (**the earlier dispatch**).
Model `claude-opus-5-5`, Claude Code. No recommendation is written anywhere in this report or in any file this run
touched.

## 1. First checks (this file's §1) and the reads (its §2)

| Check | Command or tool | Value as printed | Result |
|---|---|---|---|
| 0. banner | Read tool, this file lines 3–15 | "WRITTEN AND CHECKED BY TOOL 2026-12-07 … The check, made by tool on staged copies …" | holds |
| 1. start time | `date -Iseconds` | `2026-12-07T23:14:06+01:00` | recorded |
| 2. `.git/HEAD` | Read tool | `ref: refs/heads/master` | holds |
| 2. `.git/refs/heads/master` | Read tool | `f163efee3e81f204b22abcc5fb696eeae3707ca3` | holds; **the start commit** |
| 2. `.git/refs/remotes/origin/master` | Read tool | `f163efee3e81f204b22abcc5fb696eeae3707ca3` | holds |
| 3. the pin | `git hash-object -w` on this file | `5a0f0f240b70db628dde23ac1c783e8c3a29ad9e` | recorded (no expected value) |
| 4. first resume dispatch | `git hash-object` | `f78c2b19df0ac8c063efb3082af789b7ba0e75e9` | holds |
| 4. earlier dispatch, disk | `git hash-object` | `7396379a3e22ce08ede21d51a9d882904602a0af` | holds |
| 4. earlier dispatch, start commit | `git rev-parse f163efee…:<path>` | `7396379a3e22ce08ede21d51a9d882904602a0af` | holds |

**The pin, declared:** this file was read whole (my first tool call, alone) before it was pinned. That is the
declared-departure form the pin order carries. It was proven unmoved before act C staged it (§3 below).

**Check 5, the working tree** (`python tools/audit/changed_paths.py`, read with the Read tool): 407 changed path
records. Every path sorted:

- **The three regenerations**, each listed as modified, `git hash-object`:
  `tools/audit/evidence_pin_membership.json` `28e0d49da2d11f7e260f51a5e5763e780eeb177c`;
  `tools/audit/l3_outgoing_population.json` `83db930c3081038743eab95047cc2912926b9adc`;
  `tools/audit/per_session_reading.json` `343bb7933ebdd93a76252e3dcbffb0f8ab6ea00b`. All three as expected.
- **The landing set**, all seven listed as expected: this file (untracked); the first resume dispatch (untracked);
  `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_five.md`,
  `…_eighty_five_log.md`, `…_eighty_six.md`, `…_eighty_six_log.md` (each untracked);
  `records/cowork/handoff/cowork_rules_and_plan_in_force.md` (modified).
- **Not a modification, after its test:** `tools/audit/claude_md_finer_archive.json`, `git hash-object`
  `1df4f20771b6782cbb965c293db4d445bc7ec892`; `git ls-tree f163efee… -- <path>` `100644 blob
  1df4f20771b6782cbb965c293db4d445bc7ec892`. Equal.
- **STOP class:** nothing listed.
- **Listed, not landed, not a STOP:**
  `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` (untracked, not
  touched); `Claude outputs/`; `Codex research inventory/`; `docs/research_papers/desktop.ini`;
  `docs/research_papers/polyph9-release/`; `docs/research_papers/rowe`; the two PDFs under
  `external resarch summary/`; `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`; and every remaining
  record, all untracked paths under `scratch_artifacts/` (listing lines 20–406). `tools/audit/changed_paths_establishment.json`
  was not listed. No untracked file under `records/cc/reports/` was listed. No other path.

**Checks 6 and 7** (each command in its own call; `git rev-parse f163efee…:<path>` and `git hash-object <path>`):

| Path | Start commit | Disk |
|---|---|---|
| `FRAMEWORK.md` | `ac073d5293ea034edcccfb98068dd419f74ccb64` | same |
| `cowork_derived_specification_l0_l1_2026_09_03.md` | `76460cca53ae30a5fa30d4499b51ead87147a0ee` | same |
| `cowork_derived_specification_l2_2026_10_10.md` | `4649056173649f55758c6f2d320e2771fb65c7bd` | same |
| `cowork_derived_specification_l3_2026_11_08.md` | `dc6dde0b115daa5506583189ad449f5f55f82ca3` | same |
| `cowork_derived_specification_voice_leading_axis_2026_12_02.md` | `fbb84aff7e34c5600e5862d5c94e6006d778c573` | same |
| `records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md` | — | `e5c63f2dd18ed5931374844882d14105109af570` |
| `records/cowork/edit_lists/edit_list_coherence_review_second_2026_12_07.md` | — | `c9de7201a254003834528b43ca1d1eb4563003e8` |
| `tools/audit/stretch_verify/apply_edit_list.py` | `d6f879185036d491ae7cf9f4367989d08ceed11d` | same |
| `tools/audit/stretch_verify/README.md` | `6e29994a7659a3490cffab0e06c8e263b36b762c` | same |
| `tools/audit/stretch_verify/test_apply_edit_list.py` | — | absent (Glob tool: no files found) |

All as expected.

**§2, the reads.** (1) This file, first, alone. (2) `CLAUDE.md` is in context as a project memory file and was not read
again. (3) The session-start read by size, by the earlier dispatch's §2 item 3 route, each command in its own call:

| File | Blob at start commit = disk | `git cat-file -s` | Grep `\r$` count | Sum | Recorded |
|---|---|---|---|---|---|
| `STATUS.md` | `ff151de4e3ada8c213dc080e794438a093c357c1` | 12041 | 0 | 12041 | 12,041 |
| `DECISIONS.md` | `262c97c150468dd674368ff5b53ebc98ac5762d0` | 119831 | 772 | 120603 | 120,603 |
| `tools/audit/nongating_apparatus_rows.json` | `f398a27c8c380a1914e74898a9d627b75380a2ed` | 175758 | 2651 | 178409 | 178,409 |

All four steps hold for each file, so each is equal and was not read. **Declared:** this route does not read the
modification time, so it is a check narrower than the recorded one. (4) `DEFECT_TYPES.md` whole. (5) The first resume
dispatch whole, after check 4 and before act A; the earlier dispatch whole, before act B. (6) The applier and its README,
each whole, with the Read tool, before act B. (7) Not read: handoff entries, ruling records, surfaces and edit lists,
`cowork_handoff.md`, the protocol, `BUILD_AND_TEST.md`, the specification files.

## 2. Act 1 of the earlier dispatch

Act 1 ran in the earlier run (commit `f5773d1f60…`) and was not repeated.

## 3. Acts A and C

**Act A, the six `--check` runs** (each in its own call, output to the scratchpad, read with the Read tool):

| Tool | Exit | Output |
|---|---|---|
| `gen_status_batch_bound.py` | 0 | "entries moved: 4, 2,337 characters …" |
| `gen_evidence_pin_membership.py` | 0 | "… generated ratification documents 7; ruling records read 335 …" |
| `gen_session_start_read_size.py` | 0 | "… total at the tree 229975 …" |
| `gen_defense_share.py` | 0 | "… of the whole session-start read (229975): 2.91% …" |
| `gen_l3_outgoing_population.py` | 0 | "l3_outgoing_population.json re-derives" |
| `gen_per_session_reading.py` | **2** | exactly one line: `STOP: a member of a derived population has no add-commit: records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_five.md` |

That is act A's first bullet as this file's §0 item 2 changes it: five exit 0, and `gen_per_session_reading.py`
exits 2 with one line naming one of the four handoff files of the landing set.

**Act A, the movement by field** (`git diff f163efee… -- <path>`, read with the Read tool, and the Grep tool where the
diff was longer than one read):

- `tools/audit/evidence_pin_membership.json`: `counts.ruling_records_read` 319 → 335. The list of ruling records read
  gains sixteen `records/cowork/rulings/cowork_rulings_2026_12_07_*_sitting.md` records.
  `named_in_a_ruling_record_but_not_generated` gains seven surfaces dated 2026-12-07, each paired with its 2026-12-07
  ruling record. `git show --name-status a3085e91be…` (Grep over its output) shows each of the sixteen records and each
  of the seven surfaces (under `ratification_surfaces/`) as `A`, added by that commit. Nothing else moved.
- `tools/audit/l3_outgoing_population.json`: 82 changed lines (Grep count of `^[-+]`). They are 2 file headers,
  16 `bytes` lines (8 pairs, each 365718 → 368345), 2 lines of `summed_bytes_of_the_distinct_names_that_resolve`
  836128 → 838755, and 62 `line_number` lines (31 pairs, each raised by exactly 1, all read). 2 + 16 + 2 + 62 = 82.
  Nothing else moved.
- `tools/audit/per_session_reading.json`: the gating list 2826 → 2839; `total_characters` 229962 → 229975, and the
  same value in each side's first summed member and in `the_whole_ordinary_session_start_read`;
  `the_population_count` 1703 → 1793; the latest three handoff files become
  `cowork_handoff_entry_one_thousand_five_hundred_sixty_three_log.md` (1288),
  `…_sixty_two.md` (5782) and `…_sixty_two_log.md` (908), each `added_in_commit` `a3085e91be…` at time 1796679993;
  their total 11153 → 7978 wherever it is repeated; `without_the_injected_copy_of_CLAUDE_md` 656171 → 653009,
  `with_it` 816990 → 813828, `under_ruling_2_of_2026_11_01` 719912 → 716750, the Cowork side's `characters` 954551 →
  951389. Nothing else moved.

Every movement is in the admitted set. **Commit `9e26a33a3ce8f4504248af0a3e0065211c509666`** (parent `f163efee…`),
subject `record: artifacts regenerated after the landing commit of the applier-extension run`. Pushed;
`.git/refs/remotes/origin/master` read `9e26a33a…`; `git show --stat` showed exactly the three paths.

**Act C, the landing.** Immediately before staging: `.git/refs/heads/master` read `64af6235579d28f670b3bbdf1f8db152ce08a4de`
(act B's commit), and `git hash-object` on this file printed `5a0f0f240b70db628dde23ac1c783e8c3a29ad9e`, equal to its
pin. **Commit `d3a355ea388d64b9a84387581fb4c54961b94bff`** (parent `64af6235…`), subject
`record: the Cowork sittings of handoff entries 1585 and 1586, writing-side files landed`. Pushed;
`.git/refs/remotes/origin/master` read `d3a355ea…`; `git show --name-status` showed exactly the seven: the standing
file `M`, the other six `A`.

**Act C, the earlier dispatch's act 3.** `changed_paths.py` again: 397 records. No untracked file under
`records/cowork/handoff/`, `records/cowork/rulings/`, `records/cowork/edit_lists/`, `ratification_surfaces/` or
`reading_pass/`, and no `cowork_*.md` at the root. The only tracked modification is
`tools/audit/claude_md_finer_archive.json`, which is check 5's set less what acts A, B and C committed. The six
`--check` runs:

| Tool | Exit |
|---|---|
| `gen_status_batch_bound.py` | 0 |
| `gen_evidence_pin_membership.py` | 0 |
| `gen_session_start_read_size.py` | 0 |
| `gen_defense_share.py` | 0 |
| `gen_l3_outgoing_population.py` | 0 |
| `gen_per_session_reading.py` | 1 ("STALE vs the measurement: per_session_reading.json does not re-derive") |

For `gen_per_session_reading.py`: the writing form exited 0; `--check` again exited 0. `git diff d3a355ea… --
tools/audit/per_session_reading.json` moved: `the_population_count` 1793 → 1797; the latest three handoff files become
`cowork_handoff_entry_one_thousand_five_hundred_eighty_five_log.md` (1402),
`…_eighty_six.md` (7118) and `…_eighty_six_log.md` (1487), each `added_in_commit` `d3a355ea…` at time 1796681902;
their total 7978 → 10007 wherever it is repeated; `without_the_injected_copy_of_CLAUDE_md` 653009 → 655038, `with_it`
813828 → 815857, `under_ruling_2_of_2026_11_01` 716750 → 718779, the Cowork side's `characters` 951389 → 953418 (each
total up by 2029 = 10007 − 7978). **Cause:** the four handoff files the landing commit added. The count rises by 4, and
three of them are now the latest add-commits. Admitted. **Commit `e10ac4ac635ad64f9a44d3567c1180dff4f69b60`** (parent
`d3a355ea…`), subject `record: artifacts regenerated after the landing commit of the applier-extension resume run`.
Pushed; `.git/refs/remotes/origin/master` read `e10ac4ac…`; `git show --name-status` showed that path alone, `M`.

## 4. Act B (the earlier dispatch's act 4)

Before (a), the tip was act A's commit `9e26a33a…` (read at act A's verification; nothing was committed between).

**(a)** The eight applier replacements and the two README replacements were applied with the Edit tool, in order, each
old text found exactly once. The test file was written with the Write tool. `git hash-object`:
`apply_edit_list.py` `03821fa3e2b5da524c17707bf609aa3dbe1fa69f`; `README.md`
`3231509918e70a432fe88cdb26d8c1bfb2b12f08`; `test_apply_edit_list.py` `4a175860d82b347dd7768457379d0aaf5d256542`.
All as expected.

**(b)** On the extended applier: exit 0; last line `34 of 34 cases passed`; every case line `PASS`. On the applier as
it was: `git show f163efee…:tools/audit/stretch_verify/apply_edit_list.py` into `<scratch>/old_applier/`, its hash
`d6f879185036d491ae7cf9f4367989d08ceed11d`. The test file was copied there with `cp`, and its hash is
`4a175860d82b347dd7768457379d0aaf5d256542`. The run gave exit 1 and the last line `27 of 34 cases passed`. Every
`FAIL` line, as printed:

- `FAIL  chain_inside  exit 2, expected 0; outcome 'refused'; checks {'C1': None, 'C2': None, 'C3': None, 'C4': None}; combined None, expected [[1, 2]]; file a.md is b'A B C\n', expected 'A X W Z C\n'`
- `FAIL  chain_across  exit 2, expected 0; outcome 'refused'; checks {'C1': None, 'C2': None, 'C3': None, 'C4': None}; combined None, expected [[1, 2]]; file a.md is b'A B C\n', expected 'A X Q\n'`
- `FAIL  chain_three_and_one_apart  exit 2, expected 0; outcome 'refused'; checks {'C1': None, 'C2': None, 'C3': None, 'C4': None}; combined None, expected [[1, 2, 3]]; file a.md is b'one\ntwo\nthree\nfour\n', expected 'one\ntwo\nnote 1\nnote 2\nnote 3\nthree\nFOUR\n'`
- `FAIL  touching_not_combined  combined None, expected []`
- `FAIL  later_edit_before_a_combined_change  exit 2, expected 0; outcome 'refused'; checks {'C1': None, 'C2': None, 'C3': None, 'C4': None}; combined None, expected [[1, 2]]; file a.md is b'A B C\n', expected 'AAA B X Z\n'`
- `FAIL  two_files_each_chained  exit 2, expected 0; outcome 'refused'; checks {'C1': None, 'C2': None, 'C3': None, 'C4': None}; combined None, expected [[1, 3], [2, 4]]; file a.md is b'A B\n', expected 'A B2\n'; file d/b.md is b'P Q\n', expected 'P Q2\n'`
- `FAIL  chain_undoing_to_no_change_still_refused  refusal 'Edit 2: its current text overlaps the new text Edit 1 placed in a.md', expected it to contain 'check(s) failed: C4'`

These are exactly the seven named cases. Every case whose name begins `refuse_` is `PASS`.

**(c)** The five specification files were written from `f163efee…` into `<scratch>/lists/R`, each in its own call.
Their hashes were exactly check 6's blobs. The first list gave exit 0. Its report (Grep tool) has `outcome`
`applied`, `refusal` null, C1–C4 all `true`, 63 `occurrences` fields all equal to 1, and `combined`
`[[10, 11, 12], [16, 17, 18], [20, 21], [37, 38, 39]]`. Its `after` blobs: `FRAMEWORK.md`
`1dd0c7626467cca8af441a865be468bea9c3b1a7`; l0_l1 `06e6afa6ba845bfabed677c0d15e298623563c1a`; l2
`55927cb4434f4648e5bca1e03d4735cdac051894`; l3 `32aad5605b113446e1767bc8fe740cd7cf131227`; voice-leading axis
`6ff375c61716f4d7637d3ecd6c0b5b4b4efc3b12`. The second list gave exit 0. Its report has `outcome` `applied`,
`refusal` null, C1–C4 all `true`, 61 `occurrences` fields all equal to 1, and `combined`
`[[9, 22], [25, 29], [26, 30]]`. Its `after` blobs: `FRAMEWORK.md` `6590781709ae0f9ccdc256731d43c9bd843a7e47`; l0_l1
`6fcddfc972357c5ca19e4419cfb901f31f674120`; l2 `1b5e07abab050f06acfc1e61f060d90fcdbaea37`; l3
`3d7c9878a1d98b28bb8a39d78e07bad50ec47a38`; voice-leading axis `79ec12b0448b2961f351a5d29dda9e2ea0ff82d2`.
`git hash-object` on the five files in `<scratch>/lists/R` afterwards gave the second list's five blobs. Then
`changed_paths.py`: none of the five specification files is listed. All as expected.

**(d)** Grep tool, files-with-matches, `apply_edit_list` under `tools/`. There are three hits:
`tools/audit/stretch_verify/test_apply_edit_list.py`, `README.md` and `apply_edit_list.py`. **No hit outside
`tools/audit/stretch_verify/`.**

**(e)** **Commit `64af6235579d28f670b3bbdf1f8db152ce08a4de`** (parent `9e26a33a…`), subject `tools: the applier admits
edits that build on one another, with its tests (Ruling 1 of the applier chained-edits record, 2026-12-07)`. Pushed;
`.git/refs/remotes/origin/master` read `64af6235…`; `git show --name-status` showed exactly `README.md` `M`,
`apply_edit_list.py` `M` and `test_apply_edit_list.py` `A`.

## 5. Act E

Act E runs **after** this report's commit, because the first resume dispatch's §3 orders A, B, C, D, E. So its
comparison cannot be in this report. It is given field by field in the closing message. This is declared in §6.

## 6. Departures, declared

1. **The pin** was taken after this file was read (the declared-departure form; §1).
2. **The hashing of the five copies in `<scratch>/lists/R`** used `git hash-object --no-filters`, once from inside
   that folder and once with absolute paths. The dispatch writes the plain `git hash-object`. Outside the repository
   no filters apply anyway, and `--no-filters` makes the hash of the bytes explicit. All ten values were as expected.
3. **The `--name-status` form** was used in addition to `--stat` to verify each commit's paths, because `--stat` does
   not show which paths were added and which were modified.
4. **Act E's comparison** is in the closing message, not in this report (§5).
5. The commit messages carry a `Co-Authored-By` trailer after the exact subject, as the start commit's own message
   does. The subjects are exactly as ordered.

No recommendation is written anywhere.

## 7. The self-check (`CLAUDE.md`, its last section, with order (ii))

I re-read the diffs on disk:
- act B: `git diff 9e26a33a… 64af6235… -- <applier> <README>` into `<scratch>/ext_diff.txt`, read whole, and the test
  file as written;
- act A: the three diffs listed in §3;
- act C: the regeneration diff listed in §3.

The checks:

- **Guiding principles.** #6: one applier and one test file, with no second copy. #12: the applier's removed refusal
  bullet ("a current text whose span overlaps the new text an earlier edit placed in the same file …") is not kept as
  former wording inside the docstring. **Observation, not fixed:** it is recoverable from the committed blob
  `d6f87918…`, which is the recomputable clause of #12, and the text was ordered verbatim by §6. #19: the docstring and
  the README both say the extension is NOT YET ESTABLISHED until a Cowork sitting verifies this run. #14: each change
  is one revertible commit with its own subject. #16: every value is stamped to a commit hash in this report.
- **Conventions.** American English: the report and the ordered texts use it ("analyzer" does not occur). No
  self-invented labels: names are those the dispatches and the tools give. **Reserved music-theory words —
  observation, not fixed:** the test file ordered by §6 uses the fixture strings `note 1`, `note 2` and `note 3`, a
  bare *note* in a non-musical sense, inside test data. It was written verbatim as ordered, and its blob
  `4a175860…` is pinned. This report avoids the bare collided senses.
- **Every number cited to its object (D-431):** see §8.
- **The file-tools rule (D-253).** Working-tree content was read with the Read and Grep tools. The shell was used for
  the commands the dispatches order (`git hash-object` on working-tree paths, `git diff <hash> -- <path>`, `git show
  <hash>:<path>`, `git cat-file -s`, `changed_paths.py`, the generators and the applier), plus `date`, `mkdir` and `cp`
  in the scratchpad. No `cat`, `grep`, `git status` or `git log` was run.
- **Uncertainty (#24).** Every comparison in this run is an exact equality of hashes, exit codes, lines or counts on a
  deterministic tool. No sampled quantity is compared, so there is no sampling uncertainty to state.
- **`DEFECT_TYPES.md`.**
  - DT-23: the test file's `except Exception` appends the error to the case's problems and prints it, and the
    applier's catch-all reports the exception type, so neither is silent.
  - DT-24: the test file takes its output folder as a required argument and refuses a non-empty one.
  - DT-20: the defect this file was written to correct did not recur. Act A's changed expectation held, and act C's
    landing made the generator pass.
  - **DT-26, observation:** (d)'s search was scoped to `tools/` as ordered and was not widened, so it says nothing
    about readers of the applier outside `tools/`.
  - No other row bears on these files.

No violation was found that needed a row.

## 8. Values read at their objects in this session

Every hash, exit code, count, line and field value in this report was read in this session. Each was read with the
command or tool named beside it, or in the table or paragraph where it appears: the Read tool on `.git` reference files
and scratchpad outputs; the Grep tool on diffs, reports and enumerations; and `git hash-object`, `git rev-parse`,
`git ls-tree`, `git cat-file -s`, `git show`, `git diff`, `changed_paths.py`, the six generators, the applier and the
test file through the shell. No number was copied from a dispatch as a result.

## 9. Time

Start `2026-12-07T23:14:06+01:00`; just before this report `2026-12-07T23:19:41+01:00`; difference 5 minutes 35
seconds.
