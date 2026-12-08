# CC report — the coherence review's resumed application run, 2026-12-08

> Run by Claude Code (model `claude-opus-5-5`) under
> `records/cc/instructions/cc_instruction_coherence_review_application_run_resumed_2026_12_08.md`, pinned at blob
> `28d70de04dffe3f4caacc58f4ed857327e388df7`. The run reached act 7 (this report) with every expected result. No
> STOP was met. Section numbers below follow the instruction's §4 items.

## 1. The first checks (instruction §1), the session-start read, and the landing set

Every value below was printed in this session by the command or tool named beside it.

- **Banner (check 0).** The instruction's banner records its check ("WRITTEN AND CHECKED BY TOOL 2026-12-08"), read
  with the Read tool as the session's first tool call, alone.
- **Start time (check 1).** `date -Iseconds` printed `2026-12-08T08:56:20+01:00`.
- **Tip (check 2).** Read tool: `.git/HEAD` = `ref: refs/heads/master`; `.git/refs/heads/master` and
  `.git/refs/remotes/origin/master` both = `297b1c6add5c08c645990c0c8cdfac6249a23bcc` (the start commit).
- **Pin (check 3).** **Declared departure, as the instruction itself provides:** the file was read (as ordered, the
  first tool call) before it was pinned. `git hash-object -w` on it printed
  `28d70de04dffe3f4caacc58f4ed857327e388df7`. Re-hashed immediately before act 1's staging: the same blob.
- **Working tree (check 4).** `python tools/audit/changed_paths.py` printed 401 changed path records. Tracked
  modifications: `records/cowork/handoff/cowork_rules_and_plan_in_force.md` and
  `tools/audit/claude_md_finer_archive.json`. Nothing in the STOP class was listed.
  - The landing set, each hashed with `git hash-object <path>`:
    - this instruction, untracked — `28d70de04dffe3f4caacc58f4ed857327e388df7` (no expected value);
    - `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_nine.md`, untracked —
      `97353d059d8e86ffd868f29b524ba802eb3c012a` (as expected);
    - `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_nine_log.md`, untracked —
      `232e5416bba30d2d110119b9028793afe63217f4` (no expected value);
    - `records/cowork/handoff/cowork_rules_and_plan_in_force.md`, modified — `dce65155112d6fd8a1a5b68f25f3dfa588d57f89`
      (as expected).
  - `tools/audit/claude_md_finer_archive.json`: `git hash-object` printed `1df4f20771b6782cbb965c293db4d445bc7ec892`,
    and `git ls-tree <the start commit> -- tools/audit/claude_md_finer_archive.json` printed the same blob. Not a
    modification, after its test; not staged.
  - `tools/audit/changed_paths_establishment.json` was not listed.
  - **Listed, not landed, not a STOP**, each for the reason the instruction gives (§1 check 4): the untracked paths under
    `scratch_artifacts/`, `Claude outputs/`, `Codex research inventory/`,
    `docs/research_papers/polyph9-release/`; `docs/research_papers/desktop.ini`; `docs/research_papers/rowe`; the two
    PDFs under `external resarch summary/`; `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`; and
    `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` (named by the
    instruction as not landed, not touched). No other path was listed.
- **The two edit lists (check 5).** `git rev-parse <the start commit>:<path>` and `git hash-object <path>` each printed,
  for list 1, `e5c63f2dd18ed5931374844882d14105109af570`, and for list 2, `c9de7201a254003834528b43ca1d1eb4563003e8`.
  Each list's §0 (the section headed `## 0. The run's header`) was read with the Read tool and nothing else of either
  list. List 2's H4 expected blobs equal the five the instruction's act 4 names.
- **The applier (check 6).** Both commands printed `03821fa3e2b5da524c17707bf609aa3dbe1fa69f`.
- **The five target files (check 7).** Both commands printed list 1's H4 start blob for each: `FRAMEWORK.md`
  `ac073d5293ea034edcccfb98068dd419f74ccb64`; L0/L1 `76460cca53ae30a5fa30d4499b51ead87147a0ee`; L2
  `4649056173649f55758c6f2d320e2771fb65c7bd`; L3 `dc6dde0b115daa5506583189ad449f5f55f82ca3`; axis
  `fbb84aff7e34c5600e5862d5c94e6006d778c573`.
- **The session-start read (instruction §2 item 3).** For each file, `git rev-parse <the start commit>:<path>` and
  `git hash-object <path>` printed the same blob; `git cat-file -s` gave its size; the Grep tool, count mode, pattern
  `\r$`, gave the carriage-return line count:
  - `STATUS.md`: blob `ff151de4e3ada8c213dc080e794438a093c357c1`, 12,041 bytes, 0 lines → 12,041 = H3. Equal; not read.
  - `DECISIONS.md`: blob `262c97c150468dd674368ff5b53ebc98ac5762d0`, 119,831 bytes, 772 lines → 120,603 = H3. Equal;
    not read.
  - `tools/audit/nongating_apparatus_rows.json`: blob `f398a27c8c380a1914e74898a9d627b75380a2ed`, 175,758 bytes, 2,651
    lines → 178,409 = H3. Equal; not read.
  - **Declared:** the route does not read the modification time, and none was read.
- `CLAUDE.md` was in context as a project memory file and was not read again. `DEFECT_TYPES.md` was read whole for the
  self-check.

## 2. The landing commit and act 2

- **The landing commit:** `b5dce771fb96670f8be8a0aa4c196e0b05739866`, subject *record: the Cowork side's files landed
  before the coherence review's resumed application run*. After the push, `.git/refs/heads/master` and
  `.git/refs/remotes/origin/master` both read that hash (Read tool). `git show --name-status` showed exactly
  `A` the instruction, `A` entry 1589, `A` its log, `M` the standing file.
- **After the landing.** `changed_paths.py` printed 397 records: no untracked file under `records/cowork/handoff/`, and
  the instruction no longer untracked; the one tracked modification was `tools/audit/claude_md_finer_archive.json`
  (the recorded set less the standing file).
- The five guards were confirmed live at `tools/audit/guard_state.json`, unmodified and so equal to the start commit's
  (Grep tool): each is under `runs` with arguments `--check`, exit 0, verdict `PASS`, and none is under
  `historical_records`.
- **Exit codes**, each command in its own call: (a) `gen_status_batch_bound.py --check` 0; (b)
  `gen_evidence_pin_membership.py --check` 0; (c) `gen_specification_document_set.py --check` 0; (d)
  `gen_session_start_read_size.py --check` 0; (e) `gen_defense_share.py --check` 0. No movement; no writing form run.
- **Not run, in any form:** `gen_l0_l1_outgoing_population.py`, `gen_l3_outgoing_population.py`,
  `gen_per_session_reading.py`, and no other tool `historical_records` lists.
- **No first regeneration commit** — no artifact was rewritten.

## 3. Acts 3 and 4 — the two applications

### List 1

- **(a) To a copy.** The five files were copied to `<scratchpad>/run1/R`; `git hash-object` on the copies printed list
  1's H4 start blobs (above). The applier exited 0. Its printed output and its JSON report are appended whole below
  (Appendix A.1 and A.2). Summary, as read at the report: `outcome` `applied`, `refusal` null; checks C1 to C4 all
  `true`; 63 edits numbered 1 to 63, each with `occurrences` 1; `combined` `[[10, 11, 12], [16, 17, 18], [20, 21],
  [37, 38, 39]]`; changed files exactly the five. `git hash-object` on the changed copies printed list 1's H4
  expected blobs: `FRAMEWORK.md` `1dd0c7626467cca8af441a865be468bea9c3b1a7`; L0/L1
  `06e6afa6ba845bfabed677c0d15e298623563c1a`; L2 `55927cb4434f4648e5bca1e03d4735cdac051894`; L3
  `32aad5605b113446e1767bc8fe740cd7cf131227`; axis `6ff375c61716f4d7637d3ecd6c0b5b4b4efc3b12`.
- **(b) To the working tree.** Exit 0. The printed output is byte-identical to (a)'s (`diff` of the two output files
  in the scratchpad, exit 0), and the JSON report's `files`, `edits` and `combined` fields equal (a)'s; its
  `base_folder` is `.`. Appended whole (Appendix A.3 and A.4). `git hash-object` on the five working-tree files
  printed the same five expected blobs.
- **(c)** `changed_paths.py`: 402 records; tracked modifications exactly the five H4 files and
  `tools/audit/claude_md_finer_archive.json`; no path ending `.apply_edit_list.tmp`.
- **(d) The first application commit:** `35549dc3f039269650980b50779d485c639c88b7`, parent the landing commit, subject
  list 1's H7 exactly. After the push both refs read that hash; `git show --name-status` showed exactly the five
  files, each `M`.

### List 2

- **(a) To a copy.** Copies under `<scratchpad>/run2/R` hashed to list 2's H4 start blobs (equal to list 1's H4
  expected blobs, above). The applier exited 0. Appended whole (Appendix B.1 and B.2). Summary: `outcome` `applied`,
  `refusal` null; C1 to C4 `true`; 61 edits numbered 1 to 61, each with `occurrences` 1; `combined` `[[9, 22], [25,
  29], [26, 30]]`; changed files exactly the five. The changed copies hashed to `FRAMEWORK.md`
  `6590781709ae0f9ccdc256731d43c9bd843a7e47`; L0/L1 `6fcddfc972357c5ca19e4419cfb901f31f674120`; L2
  `1b5e07abab050f06acfc1e61f060d90fcdbaea37`; L3 `3d7c9878a1d98b28bb8a39d78e07bad50ec47a38`; axis
  `79ec12b0448b2961f351a5d29dda9e2ea0ff82d2` — list 2's H4 expected blobs, the blobs Ruling 2 of the
  joint-ratification record ratified.
- **(b) To the working tree.** Exit 0; printed output byte-identical to (a)'s; the JSON report's `files`, `edits` and
  `combined` equal (a)'s. Appended whole (Appendix B.3 and B.4). The five working-tree files hashed to the same five
  blobs.
- **(c)** `changed_paths.py`: 402 records; tracked modifications exactly the five files and
  `tools/audit/claude_md_finer_archive.json`; no `.apply_edit_list.tmp` path.
- **(d) The second application commit:** `f1787735cb07116f74e9d0756651d5c1a164e3a6`, parent the first application
  commit, subject list 2's H7 exactly. After the push both refs read that hash; `git show --name-status` showed exactly
  the five files, each `M`.

## 4. Act 5 — the diff

`git diff b5dce771fb96670f8be8a0aa4c196e0b05739866 f1787735cb07116f74e9d0756651d5c1a164e3a6 -- <the five files>`
(the landing commit is the later of the two bases; no first regeneration commit was made) was written to the
scratchpad and read whole with the Read tool. Its size: 1,541 lines (`wc -l` on the scratchpad file). Nothing of its
content is copied here, except the short quotations the self-check in §7 needs to locate its findings.

## 5. Act 6 — what the application made stale

- (a) to (e) again, each in its own call, each `--check`: 0, 0, 0, 0, 0. No movement; no writing form run.
- `gen_derivation_boot_pack.py --check`: exit 0. Its last lines, as printed:

  ```
  the derivation boot pack re-derives
    harmony-boundary: FROZEN — 7 file(s) at their recorded blobs
    l0-l1: FROZEN — 10 file(s) at their recorded blobs
    l2: FROZEN — 10 file(s) at their recorded blobs
    l3: FROZEN — 10 file(s) at their recorded blobs
    scoring-model: FROZEN — 7 file(s) at their recorded blobs
  ```

  Above them it printed 8 lines headed `FROZEN SOURCES:`, each ending *"NOT COMPARED; sets no exit code"*, the last of
  them followed by 20 indented lines naming the frozen pack files that today's sources would render at a different
  length. That output is appended whole (Appendix C). This run did not run the boot-pack check before the
  applications, so it makes no claim about whether any of those lines changed with them. The instruction expects exit 0, and that is
  what it gave.
- `changed_paths.py` after act 6: 397 records, the one tracked modification `tools/audit/claude_md_finer_archive.json`
  — no check wrote anything.
- **No second regeneration commit** — no artifact was rewritten.

## 6. Departures, declared

1. The pin was taken after the instruction was read; the instruction's check 3 provides for this.
2. Every commit message carries, after its exact subject line and a blank line, the trailer
   `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`, which this session's harness requires on every commit.
   The subject lines are exactly as ordered.
3. Shell use beyond what the instruction names, all on scratchpad files and none on a working-tree file of the
   repository: `cp` to make the act 3 and act 4 copies (which the instruction orders, without naming the command);
   `mkdir -p` and `ls -A` in the scratchpad; `diff` between the two printed applier outputs; `wc -l` on the act 5 diff;
   and `python -I -c` reading only the scratchpad JSON reports, to compare their fields and count edits, and once to
   recompute the worked example's arithmetic (§7). `git push` output went to scratchpad files that were not read; each
   push was verified at the refs with the Read tool instead.
4. The applier's docstring was not read; no result needed it.

**No recommendation is written anywhere in this report or in any file this run changed.**

## 7. The self-check

Done on the act 5 diff, read whole, against the five items of order (ii) and `DEFECT_TYPES.md`. No regenerated artifact
exists to check. **The text checked is user-ratified wording that this run applied and did not write**; every finding
below is reported and none was fixed (the instruction: the edit lists' content is not judged; a violation found is
reported, not fixed).

**(1) The guiding principles touched, and conformance.** Principle #12 (no information loss): every edit to a
specification sentence carries its former wording in place, as an amendment remark or a `(was: …)` mark, in all five
files; no deletion without a preserved former wording was found. Principle #6: the added `FRAMEWORK.md` text points at
the detail specifications' statements (S-50, L2-S45, L3-S8, OQ-L3-15) rather than restating them. Principles #17 and
#24: the one numeric example added (beside L2-S35) is labeled as hand-declared values and as never a fitted value; its
values were recomputed in this session (`python -I -c`, softmax of 2.0, 1.5 and 1.0 with the divisor at 1 and at ½)
and reproduce
.506/.307/.186 with marginal .494, and .665/.245/.090 with marginal .335. Principle #14: each list went in as its own
commit. Nothing touched `src/`, a golden, a test, `tools/corpus/` or `tools/robust_stop/`.

**(2) The conventions.** Findings, each in text added by the two lists:
- **American English.** British spellings appear in added text: *labelled* (`FRAMEWORK.md`, the L0 *Given* line
  addition; and the L0/L1 file, the addition beside S-1/S-2 about the declared-mode tag); *analysed* (`FRAMEWORK.md`,
  the axis's new *Publishes* line); *neighbouring* (L3 file, L3-S28's added sentence). Forms such as *neighbour*,
  *quantisation* and *normalised* that appear on added lines in the diff are carried from rewrapped former text,
  not new wording.
- **Music-theory words in a non-musical sense, unqualified** (the reserved-word convention's *no NEW collision*):
  bare *scale* for the positive number that divides a candidate score in the rule turning candidate scores into
  masses (L2 file, the worked example beside L2-S35 and the entries beside L2-S35 and
  L2-S38: *"At scale 1"*, *"The scale is one positive number"*); bare *tie* for an equal-mass tie-break
  (`FRAMEWORK.md` B6: *"where the tie is flagged (L2-S43)"*); bare *part* for a portion (`FRAMEWORK.md` B6, *"read off
  part of the committed reading"*; L2 file, *"part of the rule"*, *"part of this question"*; axis file, *"the axis is
  part of the analysis"*); bare *note* for an amendment remark (`FRAMEWORK.md`, *"this note is added"*, following the
  file's existing *★ note* usage).
- **No self-invented labels:** none found added; the identifiers used (R1 to R6, OQ-L3-15, L2-S45 and the like) are
  defined in the files at their homes.

**(3) Every number and premise cited to its object (D-431).** Every number in this report was printed in this session,
with the command or tool named beside it (§8). The applied texts add no measured value; the page numbers and table
numbers they cite are citations of sources, not measurements, and were not re-checked by this run (outside its
scope).

**(4) The file-tools rule (D-253).** Working-tree content was read only with the Read and Grep tools. Shell access to
repository paths was limited to the git commands the instruction orders (`git hash-object`, `git rev-parse`,
`git cat-file -s`, `git ls-tree`, `git add`, `git commit`, `git push`, `git show` and `git diff` by explicit hash) and
to the tools the instruction runs. The other shell commands, on scratchpad files only, are declared at §6 item 3.

**(5) Uncertainty on any comparison (#24).** Every comparison this run made is an exact equality of blobs, byte counts,
line counts or exit codes; no sampled quantity was compared, so no uncertainty range applies.

**`DEFECT_TYPES.md`.** DT-11 (a hand-transcribed number): no measured value was added to a specification; the
worked example is labeled hand-declared. DT-12 (a stale reference): the added text cites statements and ruling
records by name; this run did not resolve every reference (outside its scope), and found none dangling among those it
read. DT-18 (a plumbing commit without working-tree sync): each commit was made through the ordinary index. After the landing
commit and after the second application commit, `changed_paths.py` listed none of the committed files as modified;
after the first application commit, the copies taken from the working tree for act 4 hashed at that commit's blobs. DT-20 (a
self-defeating instruction composition): the pin-after-read order is the recorded DT-20 instance, and the instruction
carries its declared-departure form, which this run used. No other catalog row was met.

## 8. Where each value was read

Every hash, size, count and exit code above was read in this session at its object: hashes by `git hash-object`,
`git rev-parse`, `git ls-tree` and the Read tool on `.git/HEAD` and the two refs; sizes by `git cat-file -s`;
carriage-return counts by the Grep tool in count mode; path counts and tracked modifications by
`tools/audit/changed_paths.py`, read with the Read and Grep tools; the applier's results by its printed output and JSON
reports, read with the Read and Grep tools and compared with `python -I -c` over the scratchpad copies; the guards'
results by their exit codes; the diff's size by `wc -l`; times by `date -Iseconds`. Nothing was copied from the
instruction as a result.

## 9. Times

Start: `2026-12-08T08:56:20+01:00`. Just before this report: `2026-12-08T08:59:56+01:00`. Difference: 3 minutes 36
seconds, as the two printed times give it.

## Appendix — the applier's printed output and JSON reports, whole; and the boot-pack check's output

### A.1. List 1, (a) to a copy — printed output

```
edit 1  FRAMEWORK.md  lines 1 -> 14  occurrences 1  at line 269
edit 2  FRAMEWORK.md  lines 9 -> 23  occurrences 1  at line 444
edit 3  FRAMEWORK.md  lines 1 -> 14  occurrences 1  at line 621
edit 4  FRAMEWORK.md  lines 3 -> 12  occurrences 1  at line 854
edit 5  FRAMEWORK.md  lines 1 -> 18  occurrences 1  at line 917
edit 6  FRAMEWORK.md  lines 3 -> 16  occurrences 1  at line 1218
edit 7  FRAMEWORK.md  lines 5 -> 15  occurrences 1  at line 1605
edit 8  cowork_derived_specification_l0_l1_2026_09_03.md  lines 4 -> 4  occurrences 1  at line 787
edit 9  cowork_derived_specification_l0_l1_2026_09_03.md  lines 3 -> 4  occurrences 1  at line 793
edit 10  cowork_derived_specification_l2_2026_10_10.md  lines 1 -> 1  occurrences 1  at line 54
edit 11  cowork_derived_specification_l2_2026_10_10.md  lines 1 -> 1  occurrences 1  at line 54
edit 12  cowork_derived_specification_l2_2026_10_10.md  lines 1 -> 1  occurrences 1  at line 54
edit 13  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 4  occurrences 1  at line 551
edit 14  cowork_derived_specification_l2_2026_10_10.md  lines 3 -> 3  occurrences 1  at line 632
edit 15  cowork_derived_specification_l2_2026_10_10.md  lines 3 -> 5  occurrences 1  at line 639
edit 16  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 11  occurrences 1  at line 1075
edit 17  cowork_derived_specification_l2_2026_10_10.md  lines 1 -> 8  occurrences 1  at line 1085
edit 18  cowork_derived_specification_l2_2026_10_10.md  lines 1 -> 8  occurrences 1  at line 1092
edit 19  cowork_derived_specification_l2_2026_10_10.md  lines 1 -> 8  occurrences 1  at line 1505
edit 20  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 7  occurrences 1  at line 1526
edit 21  cowork_derived_specification_l2_2026_10_10.md  lines 1 -> 4  occurrences 1  at line 1532
edit 22  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 9  occurrences 1  at line 1605
edit 23  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 8  occurrences 1  at line 1695
edit 24  cowork_derived_specification_l2_2026_10_10.md  lines 3 -> 5  occurrences 1  at line 2069
edit 25  cowork_derived_specification_l2_2026_10_10.md  lines 5 -> 11  occurrences 1  at line 2084
edit 26  cowork_derived_specification_l2_2026_10_10.md  lines 3 -> 8  occurrences 1  at line 2244
edit 27  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 7  occurrences 1  at line 2392
edit 28  cowork_derived_specification_l3_2026_11_08.md  lines 3 -> 5  occurrences 1  at line 29
edit 29  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 58
edit 30  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 3  occurrences 1  at line 200
edit 31  cowork_derived_specification_l3_2026_11_08.md  lines 8 -> 4  occurrences 1  at line 204
edit 32  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 3  occurrences 1  at line 211
edit 33  cowork_derived_specification_l3_2026_11_08.md  lines 3 -> 3  occurrences 1  at line 384
edit 34  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 4  occurrences 1  at line 689
edit 35  cowork_derived_specification_l3_2026_11_08.md  lines 9 -> 12  occurrences 1  at line 696
edit 36  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 4  occurrences 1  at line 717
edit 37  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 10  occurrences 1  at line 738
edit 38  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 24  occurrences 1  at line 747
edit 39  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 55  occurrences 1  at line 769
edit 40  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 5  occurrences 1  at line 1137
edit 41  cowork_derived_specification_l3_2026_11_08.md  lines 3 -> 3  occurrences 1  at line 1157
edit 42  cowork_derived_specification_l3_2026_11_08.md  lines 3 -> 5  occurrences 1  at line 1167
edit 43  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 2  occurrences 1  at line 1211
edit 44  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 11  occurrences 1  at line 1553
edit 45  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 10  occurrences 1  at line 1579
edit 46  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 8  occurrences 1  at line 1600
edit 47  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 2  occurrences 1  at line 15
edit 48  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 2 -> 6  occurrences 1  at line 201
edit 49  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 3 -> 6  occurrences 1  at line 304
edit 50  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 1 -> 1  occurrences 1  at line 337
edit 51  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 1 -> 6  occurrences 1  at line 350
edit 52  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 2 -> 10  occurrences 1  at line 394
edit 53  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 1 -> 2  occurrences 1  at line 345
edit 54  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 1 -> 11  occurrences 1  at line 1212
edit 55  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 3 -> 6  occurrences 1  at line 1224
edit 56  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 2 -> 5  occurrences 1  at line 1261
edit 57  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 2 -> 3  occurrences 1  at line 1311
edit 58  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 1 -> 10  occurrences 1  at line 1323
edit 59  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 2 -> 3  occurrences 1  at line 1343
edit 60  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 3 -> 6  occurrences 1  at line 1348
edit 61  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 1 -> 3  occurrences 1  at line 1381
edit 62  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 2 -> 8  occurrences 1  at line 1405
edit 63  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 1 -> 5  occurrences 1  at line 1467
file FRAMEWORK.md  before ac073d5293ea034edcccfb98068dd419f74ccb64 178733 bytes 2346 LF  after 1dd0c7626467cca8af441a865be468bea9c3b1a7 187100 bytes 2435 LF
file cowork_derived_specification_l0_l1_2026_09_03.md  before 76460cca53ae30a5fa30d4499b51ead87147a0ee 147128 bytes 1787 LF  after 06e6afa6ba845bfabed677c0d15e298623563c1a 147945 bytes 1788 LF
file cowork_derived_specification_l2_2026_10_10.md  before 4649056173649f55758c6f2d320e2771fb65c7bd 218913 bytes 2438 LF  after 55927cb4434f4648e5bca1e03d4735cdac051894 231451 bytes 2511 LF
file cowork_derived_specification_l3_2026_11_08.md  before dc6dde0b115daa5506583189ad449f5f55f82ca3 246665 bytes 2228 LF  after 32aad5605b113446e1767bc8fe740cd7cf131227 265569 bytes 2352 LF
file cowork_derived_specification_voice_leading_axis_2026_12_02.md  before fbb84aff7e34c5600e5862d5c94e6006d778c573 184066 bytes 1486 LF  after 6ff375c61716f4d7637d3ecd6c0b5b4b4efc3b12 195438 bytes 1549 LF
checks C1=True C2=True C3=True C4=True
outcome applied
```

### A.2. List 1, (a) to a copy — JSON report

```
{
 "edit_list": {
  "path": "records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md",
  "blob": "e5c63f2dd18ed5931374844882d14105109af570",
  "size": 167023
 },
 "base_folder": "C:/Users/vince/AppData/Local/Temp/claude/s/837446600652/scratchpad/run1/R",
 "outcome": "applied",
 "refusal": null,
 "files": [
  {
   "path": "FRAMEWORK.md",
   "before": {
    "blob": "ac073d5293ea034edcccfb98068dd419f74ccb64",
    "size": 178733,
    "line_feeds": 2346
   },
   "after": {
    "blob": "1dd0c7626467cca8af441a865be468bea9c3b1a7",
    "size": 187100,
    "line_feeds": 2435
   }
  },
  {
   "path": "cowork_derived_specification_l0_l1_2026_09_03.md",
   "before": {
    "blob": "76460cca53ae30a5fa30d4499b51ead87147a0ee",
    "size": 147128,
    "line_feeds": 1787
   },
   "after": {
    "blob": "06e6afa6ba845bfabed677c0d15e298623563c1a",
    "size": 147945,
    "line_feeds": 1788
   }
  },
  {
   "path": "cowork_derived_specification_l2_2026_10_10.md",
   "before": {
    "blob": "4649056173649f55758c6f2d320e2771fb65c7bd",
    "size": 218913,
    "line_feeds": 2438
   },
   "after": {
    "blob": "55927cb4434f4648e5bca1e03d4735cdac051894",
    "size": 231451,
    "line_feeds": 2511
   }
  },
  {
   "path": "cowork_derived_specification_l3_2026_11_08.md",
   "before": {
    "blob": "dc6dde0b115daa5506583189ad449f5f55f82ca3",
    "size": 246665,
    "line_feeds": 2228
   },
   "after": {
    "blob": "32aad5605b113446e1767bc8fe740cd7cf131227",
    "size": 265569,
    "line_feeds": 2352
   }
  },
  {
   "path": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "before": {
    "blob": "fbb84aff7e34c5600e5862d5c94e6006d778c573",
    "size": 184066,
    "line_feeds": 1486
   },
   "after": {
    "blob": "6ff375c61716f4d7637d3ecd6c0b5b4b4efc3b12",
    "size": 195438,
    "line_feeds": 1549
   }
  }
 ],
 "edits": [
  {
   "number": 1,
   "file": "FRAMEWORK.md",
   "current_text_lines": 1,
   "new_text_lines": 14,
   "occurrences": 1,
   "line": 269,
   "combined_with": []
  },
  {
   "number": 2,
   "file": "FRAMEWORK.md",
   "current_text_lines": 9,
   "new_text_lines": 23,
   "occurrences": 1,
   "line": 444,
   "combined_with": []
  },
  {
   "number": 3,
   "file": "FRAMEWORK.md",
   "current_text_lines": 1,
   "new_text_lines": 14,
   "occurrences": 1,
   "line": 621,
   "combined_with": []
  },
  {
   "number": 4,
   "file": "FRAMEWORK.md",
   "current_text_lines": 3,
   "new_text_lines": 12,
   "occurrences": 1,
   "line": 854,
   "combined_with": []
  },
  {
   "number": 5,
   "file": "FRAMEWORK.md",
   "current_text_lines": 1,
   "new_text_lines": 18,
   "occurrences": 1,
   "line": 917,
   "combined_with": []
  },
  {
   "number": 6,
   "file": "FRAMEWORK.md",
   "current_text_lines": 3,
   "new_text_lines": 16,
   "occurrences": 1,
   "line": 1218,
   "combined_with": []
  },
  {
   "number": 7,
   "file": "FRAMEWORK.md",
   "current_text_lines": 5,
   "new_text_lines": 15,
   "occurrences": 1,
   "line": 1605,
   "combined_with": []
  },
  {
   "number": 8,
   "file": "cowork_derived_specification_l0_l1_2026_09_03.md",
   "current_text_lines": 4,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 787,
   "combined_with": []
  },
  {
   "number": 9,
   "file": "cowork_derived_specification_l0_l1_2026_09_03.md",
   "current_text_lines": 3,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 793,
   "combined_with": []
  },
  {
   "number": 10,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 54,
   "combined_with": []
  },
  {
   "number": 11,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 54,
   "combined_with": [
    10
   ]
  },
  {
   "number": 12,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 54,
   "combined_with": [
    10,
    11
   ]
  },
  {
   "number": 13,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 551,
   "combined_with": []
  },
  {
   "number": 14,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 3,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 632,
   "combined_with": []
  },
  {
   "number": 15,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 3,
   "new_text_lines": 5,
   "occurrences": 1,
   "line": 639,
   "combined_with": []
  },
  {
   "number": 16,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 11,
   "occurrences": 1,
   "line": 1075,
   "combined_with": []
  },
  {
   "number": 17,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 1,
   "new_text_lines": 8,
   "occurrences": 1,
   "line": 1085,
   "combined_with": [
    16
   ]
  },
  {
   "number": 18,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 1,
   "new_text_lines": 8,
   "occurrences": 1,
   "line": 1092,
   "combined_with": [
    16,
    17
   ]
  },
  {
   "number": 19,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 1,
   "new_text_lines": 8,
   "occurrences": 1,
   "line": 1505,
   "combined_with": []
  },
  {
   "number": 20,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 7,
   "occurrences": 1,
   "line": 1526,
   "combined_with": []
  },
  {
   "number": 21,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 1,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 1532,
   "combined_with": [
    20
   ]
  },
  {
   "number": 22,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 9,
   "occurrences": 1,
   "line": 1605,
   "combined_with": []
  },
  {
   "number": 23,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 8,
   "occurrences": 1,
   "line": 1695,
   "combined_with": []
  },
  {
   "number": 24,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 3,
   "new_text_lines": 5,
   "occurrences": 1,
   "line": 2069,
   "combined_with": []
  },
  {
   "number": 25,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 5,
   "new_text_lines": 11,
   "occurrences": 1,
   "line": 2084,
   "combined_with": []
  },
  {
   "number": 26,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 3,
   "new_text_lines": 8,
   "occurrences": 1,
   "line": 2244,
   "combined_with": []
  },
  {
   "number": 27,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 7,
   "occurrences": 1,
   "line": 2392,
   "combined_with": []
  },
  {
   "number": 28,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 3,
   "new_text_lines": 5,
   "occurrences": 1,
   "line": 29,
   "combined_with": []
  },
  {
   "number": 29,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 58,
   "combined_with": []
  },
  {
   "number": 30,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 200,
   "combined_with": []
  },
  {
   "number": 31,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 8,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 204,
   "combined_with": []
  },
  {
   "number": 32,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 211,
   "combined_with": []
  },
  {
   "number": 33,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 3,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 384,
   "combined_with": []
  },
  {
   "number": 34,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 689,
   "combined_with": []
  },
  {
   "number": 35,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 9,
   "new_text_lines": 12,
   "occurrences": 1,
   "line": 696,
   "combined_with": []
  },
  {
   "number": 36,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 717,
   "combined_with": []
  },
  {
   "number": 37,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 10,
   "occurrences": 1,
   "line": 738,
   "combined_with": []
  },
  {
   "number": 38,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 24,
   "occurrences": 1,
   "line": 747,
   "combined_with": [
    37
   ]
  },
  {
   "number": 39,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 55,
   "occurrences": 1,
   "line": 769,
   "combined_with": [
    37,
    38
   ]
  },
  {
   "number": 40,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 5,
   "occurrences": 1,
   "line": 1137,
   "combined_with": []
  },
  {
   "number": 41,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 3,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 1157,
   "combined_with": []
  },
  {
   "number": 42,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 3,
   "new_text_lines": 5,
   "occurrences": 1,
   "line": 1167,
   "combined_with": []
  },
  {
   "number": 43,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 1211,
   "combined_with": []
  },
  {
   "number": 44,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 11,
   "occurrences": 1,
   "line": 1553,
   "combined_with": []
  },
  {
   "number": 45,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 10,
   "occurrences": 1,
   "line": 1579,
   "combined_with": []
  },
  {
   "number": 46,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 8,
   "occurrences": 1,
   "line": 1600,
   "combined_with": []
  },
  {
   "number": 47,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 15,
   "combined_with": []
  },
  {
   "number": 48,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 2,
   "new_text_lines": 6,
   "occurrences": 1,
   "line": 201,
   "combined_with": []
  },
  {
   "number": 49,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 3,
   "new_text_lines": 6,
   "occurrences": 1,
   "line": 304,
   "combined_with": []
  },
  {
   "number": 50,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 337,
   "combined_with": []
  },
  {
   "number": 51,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 1,
   "new_text_lines": 6,
   "occurrences": 1,
   "line": 350,
   "combined_with": []
  },
  {
   "number": 52,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 2,
   "new_text_lines": 10,
   "occurrences": 1,
   "line": 394,
   "combined_with": []
  },
  {
   "number": 53,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 1,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 345,
   "combined_with": []
  },
  {
   "number": 54,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 1,
   "new_text_lines": 11,
   "occurrences": 1,
   "line": 1212,
   "combined_with": []
  },
  {
   "number": 55,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 3,
   "new_text_lines": 6,
   "occurrences": 1,
   "line": 1224,
   "combined_with": []
  },
  {
   "number": 56,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 2,
   "new_text_lines": 5,
   "occurrences": 1,
   "line": 1261,
   "combined_with": []
  },
  {
   "number": 57,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 1311,
   "combined_with": []
  },
  {
   "number": 58,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 1,
   "new_text_lines": 10,
   "occurrences": 1,
   "line": 1323,
   "combined_with": []
  },
  {
   "number": 59,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 1343,
   "combined_with": []
  },
  {
   "number": 60,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 3,
   "new_text_lines": 6,
   "occurrences": 1,
   "line": 1348,
   "combined_with": []
  },
  {
   "number": 61,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 1,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 1381,
   "combined_with": []
  },
  {
   "number": 62,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 2,
   "new_text_lines": 8,
   "occurrences": 1,
   "line": 1405,
   "combined_with": []
  },
  {
   "number": 63,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 1,
   "new_text_lines": 5,
   "occurrences": 1,
   "line": 1467,
   "combined_with": []
  }
 ],
 "combined": [
  [
   10,
   11,
   12
  ],
  [
   16,
   17,
   18
  ],
  [
   20,
   21
  ],
  [
   37,
   38,
   39
  ]
 ],
 "checks": {
  "C1": true,
  "C2": true,
  "C3": true,
  "C4": true
 }
}
```

### A.3. List 1, (b) to the working tree — printed output

```
edit 1  FRAMEWORK.md  lines 1 -> 14  occurrences 1  at line 269
edit 2  FRAMEWORK.md  lines 9 -> 23  occurrences 1  at line 444
edit 3  FRAMEWORK.md  lines 1 -> 14  occurrences 1  at line 621
edit 4  FRAMEWORK.md  lines 3 -> 12  occurrences 1  at line 854
edit 5  FRAMEWORK.md  lines 1 -> 18  occurrences 1  at line 917
edit 6  FRAMEWORK.md  lines 3 -> 16  occurrences 1  at line 1218
edit 7  FRAMEWORK.md  lines 5 -> 15  occurrences 1  at line 1605
edit 8  cowork_derived_specification_l0_l1_2026_09_03.md  lines 4 -> 4  occurrences 1  at line 787
edit 9  cowork_derived_specification_l0_l1_2026_09_03.md  lines 3 -> 4  occurrences 1  at line 793
edit 10  cowork_derived_specification_l2_2026_10_10.md  lines 1 -> 1  occurrences 1  at line 54
edit 11  cowork_derived_specification_l2_2026_10_10.md  lines 1 -> 1  occurrences 1  at line 54
edit 12  cowork_derived_specification_l2_2026_10_10.md  lines 1 -> 1  occurrences 1  at line 54
edit 13  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 4  occurrences 1  at line 551
edit 14  cowork_derived_specification_l2_2026_10_10.md  lines 3 -> 3  occurrences 1  at line 632
edit 15  cowork_derived_specification_l2_2026_10_10.md  lines 3 -> 5  occurrences 1  at line 639
edit 16  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 11  occurrences 1  at line 1075
edit 17  cowork_derived_specification_l2_2026_10_10.md  lines 1 -> 8  occurrences 1  at line 1085
edit 18  cowork_derived_specification_l2_2026_10_10.md  lines 1 -> 8  occurrences 1  at line 1092
edit 19  cowork_derived_specification_l2_2026_10_10.md  lines 1 -> 8  occurrences 1  at line 1505
edit 20  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 7  occurrences 1  at line 1526
edit 21  cowork_derived_specification_l2_2026_10_10.md  lines 1 -> 4  occurrences 1  at line 1532
edit 22  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 9  occurrences 1  at line 1605
edit 23  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 8  occurrences 1  at line 1695
edit 24  cowork_derived_specification_l2_2026_10_10.md  lines 3 -> 5  occurrences 1  at line 2069
edit 25  cowork_derived_specification_l2_2026_10_10.md  lines 5 -> 11  occurrences 1  at line 2084
edit 26  cowork_derived_specification_l2_2026_10_10.md  lines 3 -> 8  occurrences 1  at line 2244
edit 27  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 7  occurrences 1  at line 2392
edit 28  cowork_derived_specification_l3_2026_11_08.md  lines 3 -> 5  occurrences 1  at line 29
edit 29  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 58
edit 30  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 3  occurrences 1  at line 200
edit 31  cowork_derived_specification_l3_2026_11_08.md  lines 8 -> 4  occurrences 1  at line 204
edit 32  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 3  occurrences 1  at line 211
edit 33  cowork_derived_specification_l3_2026_11_08.md  lines 3 -> 3  occurrences 1  at line 384
edit 34  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 4  occurrences 1  at line 689
edit 35  cowork_derived_specification_l3_2026_11_08.md  lines 9 -> 12  occurrences 1  at line 696
edit 36  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 4  occurrences 1  at line 717
edit 37  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 10  occurrences 1  at line 738
edit 38  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 24  occurrences 1  at line 747
edit 39  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 55  occurrences 1  at line 769
edit 40  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 5  occurrences 1  at line 1137
edit 41  cowork_derived_specification_l3_2026_11_08.md  lines 3 -> 3  occurrences 1  at line 1157
edit 42  cowork_derived_specification_l3_2026_11_08.md  lines 3 -> 5  occurrences 1  at line 1167
edit 43  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 2  occurrences 1  at line 1211
edit 44  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 11  occurrences 1  at line 1553
edit 45  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 10  occurrences 1  at line 1579
edit 46  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 8  occurrences 1  at line 1600
edit 47  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 2  occurrences 1  at line 15
edit 48  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 2 -> 6  occurrences 1  at line 201
edit 49  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 3 -> 6  occurrences 1  at line 304
edit 50  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 1 -> 1  occurrences 1  at line 337
edit 51  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 1 -> 6  occurrences 1  at line 350
edit 52  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 2 -> 10  occurrences 1  at line 394
edit 53  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 1 -> 2  occurrences 1  at line 345
edit 54  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 1 -> 11  occurrences 1  at line 1212
edit 55  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 3 -> 6  occurrences 1  at line 1224
edit 56  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 2 -> 5  occurrences 1  at line 1261
edit 57  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 2 -> 3  occurrences 1  at line 1311
edit 58  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 1 -> 10  occurrences 1  at line 1323
edit 59  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 2 -> 3  occurrences 1  at line 1343
edit 60  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 3 -> 6  occurrences 1  at line 1348
edit 61  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 1 -> 3  occurrences 1  at line 1381
edit 62  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 2 -> 8  occurrences 1  at line 1405
edit 63  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 1 -> 5  occurrences 1  at line 1467
file FRAMEWORK.md  before ac073d5293ea034edcccfb98068dd419f74ccb64 178733 bytes 2346 LF  after 1dd0c7626467cca8af441a865be468bea9c3b1a7 187100 bytes 2435 LF
file cowork_derived_specification_l0_l1_2026_09_03.md  before 76460cca53ae30a5fa30d4499b51ead87147a0ee 147128 bytes 1787 LF  after 06e6afa6ba845bfabed677c0d15e298623563c1a 147945 bytes 1788 LF
file cowork_derived_specification_l2_2026_10_10.md  before 4649056173649f55758c6f2d320e2771fb65c7bd 218913 bytes 2438 LF  after 55927cb4434f4648e5bca1e03d4735cdac051894 231451 bytes 2511 LF
file cowork_derived_specification_l3_2026_11_08.md  before dc6dde0b115daa5506583189ad449f5f55f82ca3 246665 bytes 2228 LF  after 32aad5605b113446e1767bc8fe740cd7cf131227 265569 bytes 2352 LF
file cowork_derived_specification_voice_leading_axis_2026_12_02.md  before fbb84aff7e34c5600e5862d5c94e6006d778c573 184066 bytes 1486 LF  after 6ff375c61716f4d7637d3ecd6c0b5b4b4efc3b12 195438 bytes 1549 LF
checks C1=True C2=True C3=True C4=True
outcome applied
```

### A.4. List 1, (b) to the working tree — JSON report

```
{
 "edit_list": {
  "path": "records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md",
  "blob": "e5c63f2dd18ed5931374844882d14105109af570",
  "size": 167023
 },
 "base_folder": ".",
 "outcome": "applied",
 "refusal": null,
 "files": [
  {
   "path": "FRAMEWORK.md",
   "before": {
    "blob": "ac073d5293ea034edcccfb98068dd419f74ccb64",
    "size": 178733,
    "line_feeds": 2346
   },
   "after": {
    "blob": "1dd0c7626467cca8af441a865be468bea9c3b1a7",
    "size": 187100,
    "line_feeds": 2435
   }
  },
  {
   "path": "cowork_derived_specification_l0_l1_2026_09_03.md",
   "before": {
    "blob": "76460cca53ae30a5fa30d4499b51ead87147a0ee",
    "size": 147128,
    "line_feeds": 1787
   },
   "after": {
    "blob": "06e6afa6ba845bfabed677c0d15e298623563c1a",
    "size": 147945,
    "line_feeds": 1788
   }
  },
  {
   "path": "cowork_derived_specification_l2_2026_10_10.md",
   "before": {
    "blob": "4649056173649f55758c6f2d320e2771fb65c7bd",
    "size": 218913,
    "line_feeds": 2438
   },
   "after": {
    "blob": "55927cb4434f4648e5bca1e03d4735cdac051894",
    "size": 231451,
    "line_feeds": 2511
   }
  },
  {
   "path": "cowork_derived_specification_l3_2026_11_08.md",
   "before": {
    "blob": "dc6dde0b115daa5506583189ad449f5f55f82ca3",
    "size": 246665,
    "line_feeds": 2228
   },
   "after": {
    "blob": "32aad5605b113446e1767bc8fe740cd7cf131227",
    "size": 265569,
    "line_feeds": 2352
   }
  },
  {
   "path": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "before": {
    "blob": "fbb84aff7e34c5600e5862d5c94e6006d778c573",
    "size": 184066,
    "line_feeds": 1486
   },
   "after": {
    "blob": "6ff375c61716f4d7637d3ecd6c0b5b4b4efc3b12",
    "size": 195438,
    "line_feeds": 1549
   }
  }
 ],
 "edits": [
  {
   "number": 1,
   "file": "FRAMEWORK.md",
   "current_text_lines": 1,
   "new_text_lines": 14,
   "occurrences": 1,
   "line": 269,
   "combined_with": []
  },
  {
   "number": 2,
   "file": "FRAMEWORK.md",
   "current_text_lines": 9,
   "new_text_lines": 23,
   "occurrences": 1,
   "line": 444,
   "combined_with": []
  },
  {
   "number": 3,
   "file": "FRAMEWORK.md",
   "current_text_lines": 1,
   "new_text_lines": 14,
   "occurrences": 1,
   "line": 621,
   "combined_with": []
  },
  {
   "number": 4,
   "file": "FRAMEWORK.md",
   "current_text_lines": 3,
   "new_text_lines": 12,
   "occurrences": 1,
   "line": 854,
   "combined_with": []
  },
  {
   "number": 5,
   "file": "FRAMEWORK.md",
   "current_text_lines": 1,
   "new_text_lines": 18,
   "occurrences": 1,
   "line": 917,
   "combined_with": []
  },
  {
   "number": 6,
   "file": "FRAMEWORK.md",
   "current_text_lines": 3,
   "new_text_lines": 16,
   "occurrences": 1,
   "line": 1218,
   "combined_with": []
  },
  {
   "number": 7,
   "file": "FRAMEWORK.md",
   "current_text_lines": 5,
   "new_text_lines": 15,
   "occurrences": 1,
   "line": 1605,
   "combined_with": []
  },
  {
   "number": 8,
   "file": "cowork_derived_specification_l0_l1_2026_09_03.md",
   "current_text_lines": 4,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 787,
   "combined_with": []
  },
  {
   "number": 9,
   "file": "cowork_derived_specification_l0_l1_2026_09_03.md",
   "current_text_lines": 3,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 793,
   "combined_with": []
  },
  {
   "number": 10,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 54,
   "combined_with": []
  },
  {
   "number": 11,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 54,
   "combined_with": [
    10
   ]
  },
  {
   "number": 12,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 54,
   "combined_with": [
    10,
    11
   ]
  },
  {
   "number": 13,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 551,
   "combined_with": []
  },
  {
   "number": 14,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 3,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 632,
   "combined_with": []
  },
  {
   "number": 15,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 3,
   "new_text_lines": 5,
   "occurrences": 1,
   "line": 639,
   "combined_with": []
  },
  {
   "number": 16,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 11,
   "occurrences": 1,
   "line": 1075,
   "combined_with": []
  },
  {
   "number": 17,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 1,
   "new_text_lines": 8,
   "occurrences": 1,
   "line": 1085,
   "combined_with": [
    16
   ]
  },
  {
   "number": 18,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 1,
   "new_text_lines": 8,
   "occurrences": 1,
   "line": 1092,
   "combined_with": [
    16,
    17
   ]
  },
  {
   "number": 19,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 1,
   "new_text_lines": 8,
   "occurrences": 1,
   "line": 1505,
   "combined_with": []
  },
  {
   "number": 20,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 7,
   "occurrences": 1,
   "line": 1526,
   "combined_with": []
  },
  {
   "number": 21,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 1,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 1532,
   "combined_with": [
    20
   ]
  },
  {
   "number": 22,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 9,
   "occurrences": 1,
   "line": 1605,
   "combined_with": []
  },
  {
   "number": 23,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 8,
   "occurrences": 1,
   "line": 1695,
   "combined_with": []
  },
  {
   "number": 24,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 3,
   "new_text_lines": 5,
   "occurrences": 1,
   "line": 2069,
   "combined_with": []
  },
  {
   "number": 25,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 5,
   "new_text_lines": 11,
   "occurrences": 1,
   "line": 2084,
   "combined_with": []
  },
  {
   "number": 26,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 3,
   "new_text_lines": 8,
   "occurrences": 1,
   "line": 2244,
   "combined_with": []
  },
  {
   "number": 27,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 7,
   "occurrences": 1,
   "line": 2392,
   "combined_with": []
  },
  {
   "number": 28,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 3,
   "new_text_lines": 5,
   "occurrences": 1,
   "line": 29,
   "combined_with": []
  },
  {
   "number": 29,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 58,
   "combined_with": []
  },
  {
   "number": 30,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 200,
   "combined_with": []
  },
  {
   "number": 31,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 8,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 204,
   "combined_with": []
  },
  {
   "number": 32,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 211,
   "combined_with": []
  },
  {
   "number": 33,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 3,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 384,
   "combined_with": []
  },
  {
   "number": 34,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 689,
   "combined_with": []
  },
  {
   "number": 35,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 9,
   "new_text_lines": 12,
   "occurrences": 1,
   "line": 696,
   "combined_with": []
  },
  {
   "number": 36,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 717,
   "combined_with": []
  },
  {
   "number": 37,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 10,
   "occurrences": 1,
   "line": 738,
   "combined_with": []
  },
  {
   "number": 38,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 24,
   "occurrences": 1,
   "line": 747,
   "combined_with": [
    37
   ]
  },
  {
   "number": 39,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 55,
   "occurrences": 1,
   "line": 769,
   "combined_with": [
    37,
    38
   ]
  },
  {
   "number": 40,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 5,
   "occurrences": 1,
   "line": 1137,
   "combined_with": []
  },
  {
   "number": 41,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 3,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 1157,
   "combined_with": []
  },
  {
   "number": 42,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 3,
   "new_text_lines": 5,
   "occurrences": 1,
   "line": 1167,
   "combined_with": []
  },
  {
   "number": 43,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 1211,
   "combined_with": []
  },
  {
   "number": 44,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 11,
   "occurrences": 1,
   "line": 1553,
   "combined_with": []
  },
  {
   "number": 45,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 10,
   "occurrences": 1,
   "line": 1579,
   "combined_with": []
  },
  {
   "number": 46,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 8,
   "occurrences": 1,
   "line": 1600,
   "combined_with": []
  },
  {
   "number": 47,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 15,
   "combined_with": []
  },
  {
   "number": 48,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 2,
   "new_text_lines": 6,
   "occurrences": 1,
   "line": 201,
   "combined_with": []
  },
  {
   "number": 49,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 3,
   "new_text_lines": 6,
   "occurrences": 1,
   "line": 304,
   "combined_with": []
  },
  {
   "number": 50,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 337,
   "combined_with": []
  },
  {
   "number": 51,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 1,
   "new_text_lines": 6,
   "occurrences": 1,
   "line": 350,
   "combined_with": []
  },
  {
   "number": 52,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 2,
   "new_text_lines": 10,
   "occurrences": 1,
   "line": 394,
   "combined_with": []
  },
  {
   "number": 53,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 1,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 345,
   "combined_with": []
  },
  {
   "number": 54,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 1,
   "new_text_lines": 11,
   "occurrences": 1,
   "line": 1212,
   "combined_with": []
  },
  {
   "number": 55,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 3,
   "new_text_lines": 6,
   "occurrences": 1,
   "line": 1224,
   "combined_with": []
  },
  {
   "number": 56,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 2,
   "new_text_lines": 5,
   "occurrences": 1,
   "line": 1261,
   "combined_with": []
  },
  {
   "number": 57,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 1311,
   "combined_with": []
  },
  {
   "number": 58,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 1,
   "new_text_lines": 10,
   "occurrences": 1,
   "line": 1323,
   "combined_with": []
  },
  {
   "number": 59,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 1343,
   "combined_with": []
  },
  {
   "number": 60,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 3,
   "new_text_lines": 6,
   "occurrences": 1,
   "line": 1348,
   "combined_with": []
  },
  {
   "number": 61,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 1,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 1381,
   "combined_with": []
  },
  {
   "number": 62,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 2,
   "new_text_lines": 8,
   "occurrences": 1,
   "line": 1405,
   "combined_with": []
  },
  {
   "number": 63,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 1,
   "new_text_lines": 5,
   "occurrences": 1,
   "line": 1467,
   "combined_with": []
  }
 ],
 "combined": [
  [
   10,
   11,
   12
  ],
  [
   16,
   17,
   18
  ],
  [
   20,
   21
  ],
  [
   37,
   38,
   39
  ]
 ],
 "checks": {
  "C1": true,
  "C2": true,
  "C3": true,
  "C4": true
 }
}
```

### B.1. List 2, (a) to a copy — printed output

```
edit 1  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 417
edit 2  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 3  occurrences 1  at line 422
edit 3  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 446
edit 4  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 455
edit 5  cowork_derived_specification_l3_2026_11_08.md  lines 5 -> 7  occurrences 1  at line 1402
edit 6  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 4  occurrences 1  at line 1411
edit 7  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 3  occurrences 1  at line 1426
edit 8  FRAMEWORK.md  lines 1 -> 3  occurrences 1  at line 588
edit 9  FRAMEWORK.md  lines 2 -> 11  occurrences 1  at line 635
edit 10  FRAMEWORK.md  lines 2 -> 9  occurrences 1  at line 797
edit 11  FRAMEWORK.md  lines 1 -> 2  occurrences 1  at line 2321
edit 12  FRAMEWORK.md  lines 4 -> 10  occurrences 1  at line 2331
edit 13  cowork_derived_specification_l3_2026_11_08.md  lines 4 -> 12  occurrences 1  at line 1700
edit 14  FRAMEWORK.md  lines 3 -> 14  occurrences 1  at line 342
edit 15  FRAMEWORK.md  lines 2 -> 10  occurrences 1  at line 402
edit 16  FRAMEWORK.md  lines 3 -> 10  occurrences 1  at line 461
edit 17  FRAMEWORK.md  lines 2 -> 6  occurrences 1  at line 548
edit 18  FRAMEWORK.md  lines 3 -> 10  occurrences 1  at line 574
edit 19  FRAMEWORK.md  lines 2 -> 10  occurrences 1  at line 730
edit 20  FRAMEWORK.md  lines 3 -> 9  occurrences 1  at line 745
edit 21  FRAMEWORK.md  lines 2 -> 2  occurrences 1  at line 616
edit 22  FRAMEWORK.md  lines 2 -> 8  occurrences 1  at line 682
edit 23  FRAMEWORK.md  lines 2 -> 4  occurrences 1  at line 227
edit 24  FRAMEWORK.md  lines 2 -> 9  occurrences 1  at line 242
edit 25  FRAMEWORK.md  lines 2 -> 2  occurrences 1  at line 790
edit 26  FRAMEWORK.md  lines 2 -> 8  occurrences 1  at line 811
edit 27  FRAMEWORK.md  lines 2 -> 2  occurrences 1  at line 710
edit 28  FRAMEWORK.md  lines 2 -> 9  occurrences 1  at line 727
edit 29  FRAMEWORK.md  lines 3 -> 3  occurrences 1  at line 795
edit 30  FRAMEWORK.md  lines 3 -> 10  occurrences 1  at line 824
edit 31  FRAMEWORK.md  lines 4 -> 4  occurrences 1  at line 2269
edit 32  FRAMEWORK.md  lines 3 -> 10  occurrences 1  at line 2282
edit 33  FRAMEWORK.md  lines 6 -> 6  occurrences 1  at line 1396
edit 34  FRAMEWORK.md  lines 3 -> 12  occurrences 1  at line 1407
edit 35  FRAMEWORK.md  lines 1 -> 1  occurrences 1  at line 1753
edit 36  FRAMEWORK.md  lines 2 -> 3  occurrences 1  at line 1757
edit 37  FRAMEWORK.md  lines 2 -> 9  occurrences 1  at line 1794
edit 38  cowork_derived_specification_l0_l1_2026_09_03.md  lines 2 -> 4  occurrences 1  at line 110
edit 39  cowork_derived_specification_l0_l1_2026_09_03.md  lines 2 -> 4  occurrences 1  at line 192
edit 40  cowork_derived_specification_l0_l1_2026_09_03.md  lines 2 -> 3  occurrences 1  at line 1328
edit 41  cowork_derived_specification_l2_2026_10_10.md  lines 1 -> 1  occurrences 1  at line 46
edit 42  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 2  occurrences 1  at line 142
edit 43  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 2  occurrences 1  at line 143
edit 44  cowork_derived_specification_l2_2026_10_10.md  lines 3 -> 5  occurrences 1  at line 842
edit 45  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 2  occurrences 1  at line 1180
edit 46  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 2  occurrences 1  at line 2178
edit 47  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 2  occurrences 1  at line 2180
edit 48  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 2  occurrences 1  at line 2194
edit 49  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 4  occurrences 1  at line 2206
edit 50  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 51
edit 51  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 67
edit 52  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 2  occurrences 1  at line 377
edit 53  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 2  occurrences 1  at line 424
edit 54  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 2  occurrences 1  at line 434
edit 55  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 2  occurrences 1  at line 474
edit 56  cowork_derived_specification_l3_2026_11_08.md  lines 3 -> 4  occurrences 1  at line 965
edit 57  cowork_derived_specification_l3_2026_11_08.md  lines 3 -> 7  occurrences 1  at line 2264
edit 58  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 2 -> 3  occurrences 1  at line 960
edit 59  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 3 -> 3  occurrences 1  at line 159
edit 60  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 1 -> 1  occurrences 1  at line 163
edit 61  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 1 -> 1  occurrences 1  at line 1395
file cowork_derived_specification_l3_2026_11_08.md  before 32aad5605b113446e1767bc8fe740cd7cf131227 265569 bytes 2352 LF  after 3d7c9878a1d98b28bb8a39d78e07bad50ec47a38 273841 bytes 2372 LF
file FRAMEWORK.md  before 1dd0c7626467cca8af441a865be468bea9c3b1a7 187100 bytes 2435 LF  after 6590781709ae0f9ccdc256731d43c9bd843a7e47 202612 bytes 2570 LF
file cowork_derived_specification_l0_l1_2026_09_03.md  before 06e6afa6ba845bfabed677c0d15e298623563c1a 147945 bytes 1788 LF  after 6fcddfc972357c5ca19e4419cfb901f31f674120 149480 bytes 1793 LF
file cowork_derived_specification_l2_2026_10_10.md  before 55927cb4434f4648e5bca1e03d4735cdac051894 231451 bytes 2511 LF  after 1b5e07abab050f06acfc1e61f060d90fcdbaea37 234259 bytes 2515 LF
file cowork_derived_specification_voice_leading_axis_2026_12_02.md  before 6ff375c61716f4d7637d3ecd6c0b5b4b4efc3b12 195438 bytes 1549 LF  after 79ec12b0448b2961f351a5d29dda9e2ea0ff82d2 197123 bytes 1550 LF
checks C1=True C2=True C3=True C4=True
outcome applied
```

### B.2. List 2, (a) to a copy — JSON report

```
{
 "edit_list": {
  "path": "records/cowork/edit_lists/edit_list_coherence_review_second_2026_12_07.md",
  "blob": "c9de7201a254003834528b43ca1d1eb4563003e8",
  "size": 78138
 },
 "base_folder": "C:/Users/vince/AppData/Local/Temp/claude/s/837446600652/scratchpad/run2/R",
 "outcome": "applied",
 "refusal": null,
 "files": [
  {
   "path": "cowork_derived_specification_l3_2026_11_08.md",
   "before": {
    "blob": "32aad5605b113446e1767bc8fe740cd7cf131227",
    "size": 265569,
    "line_feeds": 2352
   },
   "after": {
    "blob": "3d7c9878a1d98b28bb8a39d78e07bad50ec47a38",
    "size": 273841,
    "line_feeds": 2372
   }
  },
  {
   "path": "FRAMEWORK.md",
   "before": {
    "blob": "1dd0c7626467cca8af441a865be468bea9c3b1a7",
    "size": 187100,
    "line_feeds": 2435
   },
   "after": {
    "blob": "6590781709ae0f9ccdc256731d43c9bd843a7e47",
    "size": 202612,
    "line_feeds": 2570
   }
  },
  {
   "path": "cowork_derived_specification_l0_l1_2026_09_03.md",
   "before": {
    "blob": "06e6afa6ba845bfabed677c0d15e298623563c1a",
    "size": 147945,
    "line_feeds": 1788
   },
   "after": {
    "blob": "6fcddfc972357c5ca19e4419cfb901f31f674120",
    "size": 149480,
    "line_feeds": 1793
   }
  },
  {
   "path": "cowork_derived_specification_l2_2026_10_10.md",
   "before": {
    "blob": "55927cb4434f4648e5bca1e03d4735cdac051894",
    "size": 231451,
    "line_feeds": 2511
   },
   "after": {
    "blob": "1b5e07abab050f06acfc1e61f060d90fcdbaea37",
    "size": 234259,
    "line_feeds": 2515
   }
  },
  {
   "path": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "before": {
    "blob": "6ff375c61716f4d7637d3ecd6c0b5b4b4efc3b12",
    "size": 195438,
    "line_feeds": 1549
   },
   "after": {
    "blob": "79ec12b0448b2961f351a5d29dda9e2ea0ff82d2",
    "size": 197123,
    "line_feeds": 1550
   }
  }
 ],
 "edits": [
  {
   "number": 1,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 417,
   "combined_with": []
  },
  {
   "number": 2,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 422,
   "combined_with": []
  },
  {
   "number": 3,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 446,
   "combined_with": []
  },
  {
   "number": 4,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 455,
   "combined_with": []
  },
  {
   "number": 5,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 5,
   "new_text_lines": 7,
   "occurrences": 1,
   "line": 1402,
   "combined_with": []
  },
  {
   "number": 6,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 1411,
   "combined_with": []
  },
  {
   "number": 7,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 1426,
   "combined_with": []
  },
  {
   "number": 8,
   "file": "FRAMEWORK.md",
   "current_text_lines": 1,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 588,
   "combined_with": []
  },
  {
   "number": 9,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 11,
   "occurrences": 1,
   "line": 635,
   "combined_with": []
  },
  {
   "number": 10,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 9,
   "occurrences": 1,
   "line": 797,
   "combined_with": []
  },
  {
   "number": 11,
   "file": "FRAMEWORK.md",
   "current_text_lines": 1,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 2321,
   "combined_with": []
  },
  {
   "number": 12,
   "file": "FRAMEWORK.md",
   "current_text_lines": 4,
   "new_text_lines": 10,
   "occurrences": 1,
   "line": 2331,
   "combined_with": []
  },
  {
   "number": 13,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 4,
   "new_text_lines": 12,
   "occurrences": 1,
   "line": 1700,
   "combined_with": []
  },
  {
   "number": 14,
   "file": "FRAMEWORK.md",
   "current_text_lines": 3,
   "new_text_lines": 14,
   "occurrences": 1,
   "line": 342,
   "combined_with": []
  },
  {
   "number": 15,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 10,
   "occurrences": 1,
   "line": 402,
   "combined_with": []
  },
  {
   "number": 16,
   "file": "FRAMEWORK.md",
   "current_text_lines": 3,
   "new_text_lines": 10,
   "occurrences": 1,
   "line": 461,
   "combined_with": []
  },
  {
   "number": 17,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 6,
   "occurrences": 1,
   "line": 548,
   "combined_with": []
  },
  {
   "number": 18,
   "file": "FRAMEWORK.md",
   "current_text_lines": 3,
   "new_text_lines": 10,
   "occurrences": 1,
   "line": 574,
   "combined_with": []
  },
  {
   "number": 19,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 10,
   "occurrences": 1,
   "line": 730,
   "combined_with": []
  },
  {
   "number": 20,
   "file": "FRAMEWORK.md",
   "current_text_lines": 3,
   "new_text_lines": 9,
   "occurrences": 1,
   "line": 745,
   "combined_with": []
  },
  {
   "number": 21,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 616,
   "combined_with": []
  },
  {
   "number": 22,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 8,
   "occurrences": 1,
   "line": 682,
   "combined_with": [
    9
   ]
  },
  {
   "number": 23,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 227,
   "combined_with": []
  },
  {
   "number": 24,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 9,
   "occurrences": 1,
   "line": 242,
   "combined_with": []
  },
  {
   "number": 25,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 790,
   "combined_with": []
  },
  {
   "number": 26,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 8,
   "occurrences": 1,
   "line": 811,
   "combined_with": []
  },
  {
   "number": 27,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 710,
   "combined_with": []
  },
  {
   "number": 28,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 9,
   "occurrences": 1,
   "line": 727,
   "combined_with": []
  },
  {
   "number": 29,
   "file": "FRAMEWORK.md",
   "current_text_lines": 3,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 795,
   "combined_with": [
    25
   ]
  },
  {
   "number": 30,
   "file": "FRAMEWORK.md",
   "current_text_lines": 3,
   "new_text_lines": 10,
   "occurrences": 1,
   "line": 824,
   "combined_with": [
    26
   ]
  },
  {
   "number": 31,
   "file": "FRAMEWORK.md",
   "current_text_lines": 4,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 2269,
   "combined_with": []
  },
  {
   "number": 32,
   "file": "FRAMEWORK.md",
   "current_text_lines": 3,
   "new_text_lines": 10,
   "occurrences": 1,
   "line": 2282,
   "combined_with": []
  },
  {
   "number": 33,
   "file": "FRAMEWORK.md",
   "current_text_lines": 6,
   "new_text_lines": 6,
   "occurrences": 1,
   "line": 1396,
   "combined_with": []
  },
  {
   "number": 34,
   "file": "FRAMEWORK.md",
   "current_text_lines": 3,
   "new_text_lines": 12,
   "occurrences": 1,
   "line": 1407,
   "combined_with": []
  },
  {
   "number": 35,
   "file": "FRAMEWORK.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 1753,
   "combined_with": []
  },
  {
   "number": 36,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 1757,
   "combined_with": []
  },
  {
   "number": 37,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 9,
   "occurrences": 1,
   "line": 1794,
   "combined_with": []
  },
  {
   "number": 38,
   "file": "cowork_derived_specification_l0_l1_2026_09_03.md",
   "current_text_lines": 2,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 110,
   "combined_with": []
  },
  {
   "number": 39,
   "file": "cowork_derived_specification_l0_l1_2026_09_03.md",
   "current_text_lines": 2,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 192,
   "combined_with": []
  },
  {
   "number": 40,
   "file": "cowork_derived_specification_l0_l1_2026_09_03.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 1328,
   "combined_with": []
  },
  {
   "number": 41,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 46,
   "combined_with": []
  },
  {
   "number": 42,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 142,
   "combined_with": []
  },
  {
   "number": 43,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 143,
   "combined_with": []
  },
  {
   "number": 44,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 3,
   "new_text_lines": 5,
   "occurrences": 1,
   "line": 842,
   "combined_with": []
  },
  {
   "number": 45,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 1180,
   "combined_with": []
  },
  {
   "number": 46,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 2178,
   "combined_with": []
  },
  {
   "number": 47,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 2180,
   "combined_with": []
  },
  {
   "number": 48,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 2194,
   "combined_with": []
  },
  {
   "number": 49,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 2206,
   "combined_with": []
  },
  {
   "number": 50,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 51,
   "combined_with": []
  },
  {
   "number": 51,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 67,
   "combined_with": []
  },
  {
   "number": 52,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 377,
   "combined_with": []
  },
  {
   "number": 53,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 424,
   "combined_with": []
  },
  {
   "number": 54,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 434,
   "combined_with": []
  },
  {
   "number": 55,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 474,
   "combined_with": []
  },
  {
   "number": 56,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 3,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 965,
   "combined_with": []
  },
  {
   "number": 57,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 3,
   "new_text_lines": 7,
   "occurrences": 1,
   "line": 2264,
   "combined_with": []
  },
  {
   "number": 58,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 960,
   "combined_with": []
  },
  {
   "number": 59,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 3,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 159,
   "combined_with": []
  },
  {
   "number": 60,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 163,
   "combined_with": []
  },
  {
   "number": 61,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 1395,
   "combined_with": []
  }
 ],
 "combined": [
  [
   9,
   22
  ],
  [
   25,
   29
  ],
  [
   26,
   30
  ]
 ],
 "checks": {
  "C1": true,
  "C2": true,
  "C3": true,
  "C4": true
 }
}
```

### B.3. List 2, (b) to the working tree — printed output

```
edit 1  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 417
edit 2  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 3  occurrences 1  at line 422
edit 3  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 446
edit 4  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 455
edit 5  cowork_derived_specification_l3_2026_11_08.md  lines 5 -> 7  occurrences 1  at line 1402
edit 6  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 4  occurrences 1  at line 1411
edit 7  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 3  occurrences 1  at line 1426
edit 8  FRAMEWORK.md  lines 1 -> 3  occurrences 1  at line 588
edit 9  FRAMEWORK.md  lines 2 -> 11  occurrences 1  at line 635
edit 10  FRAMEWORK.md  lines 2 -> 9  occurrences 1  at line 797
edit 11  FRAMEWORK.md  lines 1 -> 2  occurrences 1  at line 2321
edit 12  FRAMEWORK.md  lines 4 -> 10  occurrences 1  at line 2331
edit 13  cowork_derived_specification_l3_2026_11_08.md  lines 4 -> 12  occurrences 1  at line 1700
edit 14  FRAMEWORK.md  lines 3 -> 14  occurrences 1  at line 342
edit 15  FRAMEWORK.md  lines 2 -> 10  occurrences 1  at line 402
edit 16  FRAMEWORK.md  lines 3 -> 10  occurrences 1  at line 461
edit 17  FRAMEWORK.md  lines 2 -> 6  occurrences 1  at line 548
edit 18  FRAMEWORK.md  lines 3 -> 10  occurrences 1  at line 574
edit 19  FRAMEWORK.md  lines 2 -> 10  occurrences 1  at line 730
edit 20  FRAMEWORK.md  lines 3 -> 9  occurrences 1  at line 745
edit 21  FRAMEWORK.md  lines 2 -> 2  occurrences 1  at line 616
edit 22  FRAMEWORK.md  lines 2 -> 8  occurrences 1  at line 682
edit 23  FRAMEWORK.md  lines 2 -> 4  occurrences 1  at line 227
edit 24  FRAMEWORK.md  lines 2 -> 9  occurrences 1  at line 242
edit 25  FRAMEWORK.md  lines 2 -> 2  occurrences 1  at line 790
edit 26  FRAMEWORK.md  lines 2 -> 8  occurrences 1  at line 811
edit 27  FRAMEWORK.md  lines 2 -> 2  occurrences 1  at line 710
edit 28  FRAMEWORK.md  lines 2 -> 9  occurrences 1  at line 727
edit 29  FRAMEWORK.md  lines 3 -> 3  occurrences 1  at line 795
edit 30  FRAMEWORK.md  lines 3 -> 10  occurrences 1  at line 824
edit 31  FRAMEWORK.md  lines 4 -> 4  occurrences 1  at line 2269
edit 32  FRAMEWORK.md  lines 3 -> 10  occurrences 1  at line 2282
edit 33  FRAMEWORK.md  lines 6 -> 6  occurrences 1  at line 1396
edit 34  FRAMEWORK.md  lines 3 -> 12  occurrences 1  at line 1407
edit 35  FRAMEWORK.md  lines 1 -> 1  occurrences 1  at line 1753
edit 36  FRAMEWORK.md  lines 2 -> 3  occurrences 1  at line 1757
edit 37  FRAMEWORK.md  lines 2 -> 9  occurrences 1  at line 1794
edit 38  cowork_derived_specification_l0_l1_2026_09_03.md  lines 2 -> 4  occurrences 1  at line 110
edit 39  cowork_derived_specification_l0_l1_2026_09_03.md  lines 2 -> 4  occurrences 1  at line 192
edit 40  cowork_derived_specification_l0_l1_2026_09_03.md  lines 2 -> 3  occurrences 1  at line 1328
edit 41  cowork_derived_specification_l2_2026_10_10.md  lines 1 -> 1  occurrences 1  at line 46
edit 42  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 2  occurrences 1  at line 142
edit 43  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 2  occurrences 1  at line 143
edit 44  cowork_derived_specification_l2_2026_10_10.md  lines 3 -> 5  occurrences 1  at line 842
edit 45  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 2  occurrences 1  at line 1180
edit 46  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 2  occurrences 1  at line 2178
edit 47  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 2  occurrences 1  at line 2180
edit 48  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 2  occurrences 1  at line 2194
edit 49  cowork_derived_specification_l2_2026_10_10.md  lines 2 -> 4  occurrences 1  at line 2206
edit 50  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 51
edit 51  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 67
edit 52  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 2  occurrences 1  at line 377
edit 53  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 2  occurrences 1  at line 424
edit 54  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 2  occurrences 1  at line 434
edit 55  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 2  occurrences 1  at line 474
edit 56  cowork_derived_specification_l3_2026_11_08.md  lines 3 -> 4  occurrences 1  at line 965
edit 57  cowork_derived_specification_l3_2026_11_08.md  lines 3 -> 7  occurrences 1  at line 2264
edit 58  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 2 -> 3  occurrences 1  at line 960
edit 59  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 3 -> 3  occurrences 1  at line 159
edit 60  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 1 -> 1  occurrences 1  at line 163
edit 61  cowork_derived_specification_voice_leading_axis_2026_12_02.md  lines 1 -> 1  occurrences 1  at line 1395
file cowork_derived_specification_l3_2026_11_08.md  before 32aad5605b113446e1767bc8fe740cd7cf131227 265569 bytes 2352 LF  after 3d7c9878a1d98b28bb8a39d78e07bad50ec47a38 273841 bytes 2372 LF
file FRAMEWORK.md  before 1dd0c7626467cca8af441a865be468bea9c3b1a7 187100 bytes 2435 LF  after 6590781709ae0f9ccdc256731d43c9bd843a7e47 202612 bytes 2570 LF
file cowork_derived_specification_l0_l1_2026_09_03.md  before 06e6afa6ba845bfabed677c0d15e298623563c1a 147945 bytes 1788 LF  after 6fcddfc972357c5ca19e4419cfb901f31f674120 149480 bytes 1793 LF
file cowork_derived_specification_l2_2026_10_10.md  before 55927cb4434f4648e5bca1e03d4735cdac051894 231451 bytes 2511 LF  after 1b5e07abab050f06acfc1e61f060d90fcdbaea37 234259 bytes 2515 LF
file cowork_derived_specification_voice_leading_axis_2026_12_02.md  before 6ff375c61716f4d7637d3ecd6c0b5b4b4efc3b12 195438 bytes 1549 LF  after 79ec12b0448b2961f351a5d29dda9e2ea0ff82d2 197123 bytes 1550 LF
checks C1=True C2=True C3=True C4=True
outcome applied
```

### B.4. List 2, (b) to the working tree — JSON report

```
{
 "edit_list": {
  "path": "records/cowork/edit_lists/edit_list_coherence_review_second_2026_12_07.md",
  "blob": "c9de7201a254003834528b43ca1d1eb4563003e8",
  "size": 78138
 },
 "base_folder": ".",
 "outcome": "applied",
 "refusal": null,
 "files": [
  {
   "path": "cowork_derived_specification_l3_2026_11_08.md",
   "before": {
    "blob": "32aad5605b113446e1767bc8fe740cd7cf131227",
    "size": 265569,
    "line_feeds": 2352
   },
   "after": {
    "blob": "3d7c9878a1d98b28bb8a39d78e07bad50ec47a38",
    "size": 273841,
    "line_feeds": 2372
   }
  },
  {
   "path": "FRAMEWORK.md",
   "before": {
    "blob": "1dd0c7626467cca8af441a865be468bea9c3b1a7",
    "size": 187100,
    "line_feeds": 2435
   },
   "after": {
    "blob": "6590781709ae0f9ccdc256731d43c9bd843a7e47",
    "size": 202612,
    "line_feeds": 2570
   }
  },
  {
   "path": "cowork_derived_specification_l0_l1_2026_09_03.md",
   "before": {
    "blob": "06e6afa6ba845bfabed677c0d15e298623563c1a",
    "size": 147945,
    "line_feeds": 1788
   },
   "after": {
    "blob": "6fcddfc972357c5ca19e4419cfb901f31f674120",
    "size": 149480,
    "line_feeds": 1793
   }
  },
  {
   "path": "cowork_derived_specification_l2_2026_10_10.md",
   "before": {
    "blob": "55927cb4434f4648e5bca1e03d4735cdac051894",
    "size": 231451,
    "line_feeds": 2511
   },
   "after": {
    "blob": "1b5e07abab050f06acfc1e61f060d90fcdbaea37",
    "size": 234259,
    "line_feeds": 2515
   }
  },
  {
   "path": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "before": {
    "blob": "6ff375c61716f4d7637d3ecd6c0b5b4b4efc3b12",
    "size": 195438,
    "line_feeds": 1549
   },
   "after": {
    "blob": "79ec12b0448b2961f351a5d29dda9e2ea0ff82d2",
    "size": 197123,
    "line_feeds": 1550
   }
  }
 ],
 "edits": [
  {
   "number": 1,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 417,
   "combined_with": []
  },
  {
   "number": 2,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 422,
   "combined_with": []
  },
  {
   "number": 3,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 446,
   "combined_with": []
  },
  {
   "number": 4,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 455,
   "combined_with": []
  },
  {
   "number": 5,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 5,
   "new_text_lines": 7,
   "occurrences": 1,
   "line": 1402,
   "combined_with": []
  },
  {
   "number": 6,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 1411,
   "combined_with": []
  },
  {
   "number": 7,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 1426,
   "combined_with": []
  },
  {
   "number": 8,
   "file": "FRAMEWORK.md",
   "current_text_lines": 1,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 588,
   "combined_with": []
  },
  {
   "number": 9,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 11,
   "occurrences": 1,
   "line": 635,
   "combined_with": []
  },
  {
   "number": 10,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 9,
   "occurrences": 1,
   "line": 797,
   "combined_with": []
  },
  {
   "number": 11,
   "file": "FRAMEWORK.md",
   "current_text_lines": 1,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 2321,
   "combined_with": []
  },
  {
   "number": 12,
   "file": "FRAMEWORK.md",
   "current_text_lines": 4,
   "new_text_lines": 10,
   "occurrences": 1,
   "line": 2331,
   "combined_with": []
  },
  {
   "number": 13,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 4,
   "new_text_lines": 12,
   "occurrences": 1,
   "line": 1700,
   "combined_with": []
  },
  {
   "number": 14,
   "file": "FRAMEWORK.md",
   "current_text_lines": 3,
   "new_text_lines": 14,
   "occurrences": 1,
   "line": 342,
   "combined_with": []
  },
  {
   "number": 15,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 10,
   "occurrences": 1,
   "line": 402,
   "combined_with": []
  },
  {
   "number": 16,
   "file": "FRAMEWORK.md",
   "current_text_lines": 3,
   "new_text_lines": 10,
   "occurrences": 1,
   "line": 461,
   "combined_with": []
  },
  {
   "number": 17,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 6,
   "occurrences": 1,
   "line": 548,
   "combined_with": []
  },
  {
   "number": 18,
   "file": "FRAMEWORK.md",
   "current_text_lines": 3,
   "new_text_lines": 10,
   "occurrences": 1,
   "line": 574,
   "combined_with": []
  },
  {
   "number": 19,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 10,
   "occurrences": 1,
   "line": 730,
   "combined_with": []
  },
  {
   "number": 20,
   "file": "FRAMEWORK.md",
   "current_text_lines": 3,
   "new_text_lines": 9,
   "occurrences": 1,
   "line": 745,
   "combined_with": []
  },
  {
   "number": 21,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 616,
   "combined_with": []
  },
  {
   "number": 22,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 8,
   "occurrences": 1,
   "line": 682,
   "combined_with": [
    9
   ]
  },
  {
   "number": 23,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 227,
   "combined_with": []
  },
  {
   "number": 24,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 9,
   "occurrences": 1,
   "line": 242,
   "combined_with": []
  },
  {
   "number": 25,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 790,
   "combined_with": []
  },
  {
   "number": 26,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 8,
   "occurrences": 1,
   "line": 811,
   "combined_with": []
  },
  {
   "number": 27,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 710,
   "combined_with": []
  },
  {
   "number": 28,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 9,
   "occurrences": 1,
   "line": 727,
   "combined_with": []
  },
  {
   "number": 29,
   "file": "FRAMEWORK.md",
   "current_text_lines": 3,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 795,
   "combined_with": [
    25
   ]
  },
  {
   "number": 30,
   "file": "FRAMEWORK.md",
   "current_text_lines": 3,
   "new_text_lines": 10,
   "occurrences": 1,
   "line": 824,
   "combined_with": [
    26
   ]
  },
  {
   "number": 31,
   "file": "FRAMEWORK.md",
   "current_text_lines": 4,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 2269,
   "combined_with": []
  },
  {
   "number": 32,
   "file": "FRAMEWORK.md",
   "current_text_lines": 3,
   "new_text_lines": 10,
   "occurrences": 1,
   "line": 2282,
   "combined_with": []
  },
  {
   "number": 33,
   "file": "FRAMEWORK.md",
   "current_text_lines": 6,
   "new_text_lines": 6,
   "occurrences": 1,
   "line": 1396,
   "combined_with": []
  },
  {
   "number": 34,
   "file": "FRAMEWORK.md",
   "current_text_lines": 3,
   "new_text_lines": 12,
   "occurrences": 1,
   "line": 1407,
   "combined_with": []
  },
  {
   "number": 35,
   "file": "FRAMEWORK.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 1753,
   "combined_with": []
  },
  {
   "number": 36,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 1757,
   "combined_with": []
  },
  {
   "number": 37,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 9,
   "occurrences": 1,
   "line": 1794,
   "combined_with": []
  },
  {
   "number": 38,
   "file": "cowork_derived_specification_l0_l1_2026_09_03.md",
   "current_text_lines": 2,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 110,
   "combined_with": []
  },
  {
   "number": 39,
   "file": "cowork_derived_specification_l0_l1_2026_09_03.md",
   "current_text_lines": 2,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 192,
   "combined_with": []
  },
  {
   "number": 40,
   "file": "cowork_derived_specification_l0_l1_2026_09_03.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 1328,
   "combined_with": []
  },
  {
   "number": 41,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 46,
   "combined_with": []
  },
  {
   "number": 42,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 142,
   "combined_with": []
  },
  {
   "number": 43,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 143,
   "combined_with": []
  },
  {
   "number": 44,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 3,
   "new_text_lines": 5,
   "occurrences": 1,
   "line": 842,
   "combined_with": []
  },
  {
   "number": 45,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 1180,
   "combined_with": []
  },
  {
   "number": 46,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 2178,
   "combined_with": []
  },
  {
   "number": 47,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 2180,
   "combined_with": []
  },
  {
   "number": 48,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 2194,
   "combined_with": []
  },
  {
   "number": 49,
   "file": "cowork_derived_specification_l2_2026_10_10.md",
   "current_text_lines": 2,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 2206,
   "combined_with": []
  },
  {
   "number": 50,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 51,
   "combined_with": []
  },
  {
   "number": 51,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 67,
   "combined_with": []
  },
  {
   "number": 52,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 377,
   "combined_with": []
  },
  {
   "number": 53,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 424,
   "combined_with": []
  },
  {
   "number": 54,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 434,
   "combined_with": []
  },
  {
   "number": 55,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 474,
   "combined_with": []
  },
  {
   "number": 56,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 3,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 965,
   "combined_with": []
  },
  {
   "number": 57,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 3,
   "new_text_lines": 7,
   "occurrences": 1,
   "line": 2264,
   "combined_with": []
  },
  {
   "number": 58,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 960,
   "combined_with": []
  },
  {
   "number": 59,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 3,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 159,
   "combined_with": []
  },
  {
   "number": 60,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 163,
   "combined_with": []
  },
  {
   "number": 61,
   "file": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 1395,
   "combined_with": []
  }
 ],
 "combined": [
  [
   9,
   22
  ],
  [
   25,
   29
  ],
  [
   26,
   30
  ]
 ],
 "checks": {
  "C1": true,
  "C2": true,
  "C3": true,
  "C4": true
 }
}
```

### C. Act 6 — gen_derivation_boot_pack.py --check, output

```
FROZEN SOURCES: harmony-boundary: the withheld passage opening '**Founding instance:** on 2026-07-28 Cowork reasoned' left CLAUDE.md for its archive. NOT COMPARED; sets no exit code.
FROZEN SOURCES: harmony-boundary: the withheld passage opening 'Founding instances of the gap:' left CLAUDE.md for its archive. NOT COMPARED; sets no exit code.
FROZEN SOURCES: l2: the withheld passage opening '**Founding instance:** on 2026-07-28 Cowork reasoned' left CLAUDE.md for its archive. NOT COMPARED; sets no exit code.
FROZEN SOURCES: l2: the withheld passage opening 'Founding instances of the gap:' left CLAUDE.md for its archive. NOT COMPARED; sets no exit code.
FROZEN SOURCES: l2: the withheld passage opening 'The instance that produced the rule:' left CLAUDE.md for its archive. NOT COMPARED; sets no exit code.
FROZEN SOURCES: l2: reading_pass/extracts/mcleod-rohrmeier-2024-chord-tone-alterations-suspensions.md: the section '## Verification targets touched' declares runs_to_end, and a further '## ' heading now follows it: "## ★ The voice-leading axis's slice, row 186 — an axis section added 2026-12-02, AT THE OBJECT, in the lean form". Cut to the end of the text as declared. NOT COMPARED; sets no exit code.
FROZEN SOURCES: l3: reading_pass/extracts/mcleod-rohrmeier-2024-chord-tone-alterations-suspensions.md: the section '## Verification targets touched' declares runs_to_end, and a further '## ' heading now follows it: "## ★ The voice-leading axis's slice, row 186 — an axis section added 2026-12-02, AT THE OBJECT, in the lean form". Cut to the end of the text as declared. NOT COMPARED; sets no exit code.
FROZEN SOURCES: 20 of 39 frozen pack file(s) would render at a different length from the sources as they stand today. NOT COMPARED; sets no exit code.
  - harmony-boundary/02_the_guiding_principles_and_the_conventions.md: the directory holds 59762 characters; today's sources would render 64981
  - harmony-boundary/03_the_writing_standards.md: the directory holds 15002 characters; today's sources would render 15048
  - harmony-boundary/04_the_dispatch_protocol.md: the directory holds 99970 characters; today's sources would render 108389
  - harmony-boundary/05_the_ratified_design_intent.md: the directory holds 252572 characters; today's sources would render 252641
  - l0-l1/02_the_guiding_principles_and_the_conventions.md: the directory holds 61113 characters; today's sources would render 64981
  - l0-l1/03_the_writing_standards.md: the directory holds 15002 characters; today's sources would render 15048
  - l0-l1/04_the_dispatch_protocol.md: the directory holds 103431 characters; today's sources would render 108389
  - l0-l1/05_the_ratified_design_intent.md: the directory holds 295073 characters; today's sources would render 295142
  - l0-l1/07_the_charter_the_layers_and_the_decisions.md: the directory holds 29031 characters; today's sources would render 62969
  - l0-l1/08_the_five_research_extracts.md: the directory holds 76722 characters; today's sources would render 103250
  - l0-l1/09_the_empirical_findings_ledger.md: the directory holds 50666 characters; today's sources would render 50963
  - l2/02_the_guiding_principles_and_the_conventions.md: the directory holds 64913 characters; today's sources would render 63375
  - l2/07_the_charter_the_layers_and_the_decisions.md: the directory holds 33067 characters; today's sources would render 62969
  - l2/08_the_fifty_six_research_extracts.md: the directory holds 832705 characters; today's sources would render 835880
  - l3/02_the_guiding_principles_and_the_conventions.md: the directory holds 68743 characters; today's sources would render 64981
  - l3/07_the_charter_the_layers_and_the_decisions.md: the directory holds 36208 characters; today's sources would render 62969
  - scoring-model/02_the_guiding_principles_and_the_conventions.md: the directory holds 60536 characters; today's sources would render 64981
  - scoring-model/03_the_writing_standards.md: the directory holds 15002 characters; today's sources would render 15048
  - scoring-model/04_the_dispatch_protocol.md: the directory holds 99970 characters; today's sources would render 108389
  - scoring-model/05_the_ratified_design_intent.md: the directory holds 295073 characters; today's sources would render 295142
the derivation boot pack re-derives
  harmony-boundary: FROZEN — 7 file(s) at their recorded blobs
  l0-l1: FROZEN — 10 file(s) at their recorded blobs
  l2: FROZEN — 10 file(s) at their recorded blobs
  l3: FROZEN — 10 file(s) at their recorded blobs
  scoring-model: FROZEN — 7 file(s) at their recorded blobs
```
