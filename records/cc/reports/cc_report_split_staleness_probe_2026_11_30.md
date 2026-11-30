# CC report — the split-staleness probe, 2026-11-30

> Executed by Claude Code on 2026-11-30 from
> `records/cc/instructions/cc_instruction_split_staleness_probe_2026_11_30.md` (pinned blob
> `5aa13bd774d79cde70ca92351201b16c6f0b7c18`). A read-only probe. It landed the writing side's files, ran the guard
> runner in its checking form, ran each guard that fails now and did not fail at the last guard run on its own, and
> changed nothing else. This report states exit codes and printed lines, and diagnoses no cause.
>
> **Where the values come from.** Every value below was read in this session at the object named beside it.
> "Bash" means the Bash tool (Git Bash) and "Read" means the Read tool. Scratchpad files are not committed; their
> folder is `C:\Users\vince\AppData\Local\Temp\claude\33b99727c7387ed1\a770292d-ed25-4419-9e99-233872426044\scratchpad\`
> and they are named here by file name only.

## 1. First checks (§1), and §2 item 3

- **Check 0, the banner.** Read at the instruction file, lines 11–13: the file records a check *"by the Cowork sitting
  booted on `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_thirty_three.md`, whose handoff
  entry is 1334. That sitting wrote no part of this file. For H3, `<N>` is 1334. No file is added to H3's list."* The
  writer is named at lines 4–5 as the sitting whose handoff entry is 1333. **Held.**
- **Check 1, the start time.** Bash `date -Iseconds` printed `2026-11-30T11:20:26+01:00`, exit 0.
- **Check 2, the tip.** Read `.git/HEAD` gave `ref: refs/heads/master`. Read `.git/refs/heads/master` and Read
  `.git/refs/remotes/origin/master` each gave `105b1839e826ca927f3b19b0da82845b0ccd34ef`. **Held.**
- **Check 3, the pin, and its declared departure.** **The instruction file was read from the working tree, as the
  first tool call, before it was pinned**, as the opening line required. This is the declared-departure route that
  §1 check 3 names. Bash `git hash-object -w records/cc/instructions/cc_instruction_split_staleness_probe_2026_11_30.md`
  printed `5aa13bd774d79cde70ca92351201b16c6f0b7c18`, exit 0, with git's warning that LF will be replaced by CRLF the
  next time git touches the file.
- **Check 4, the guard baseline.** Bash `git rev-parse 105b1839e826ca927f3b19b0da82845b0ccd34ef:tools/audit/guard_state.json`
  and Bash `git hash-object tools/audit/guard_state.json` each printed `e824dc013d84fb66f068673f1087f232a0bdc292`,
  exit 0. **Held.** Grep found `"summary"` at line 1644. Read at lines 1644–1731 gives `run` 83, `passing` 70,
  `failing` 13, `not_run` 4, `historical_records` 20, and these thirteen `failing_tools` pairs (H4):
  1. `tools/audit/gen_phase3_gate_partition.py --check`
  2. `tools/audit/gen_filing_convention_application.py --check`
  3. `tools/audit/gen_artifact_inventory.py --check`
  4. `tools/audit/gen_artifact_inventory_surface.py --check`
  5. `tools/audit/gen_test_construction_evidence.py --check`
  6. `tools/audit/gen_retirement_caller_check.py --check`
  7. `tools/audit/decisions/apply_soft_discard.py --check`
  8. `tools/audit/decisions/apply_residue_discard.py --check`
  9. `tools/audit/gen_epoch_write_path.py --check`
  10. `tools/audit/gen_recognizer_establishment_sort.py --check`
  11. `tools/audit/decisions/gen_cluster_dispositions.py --verify`
  12. `tools/audit/decisions/gen_home_classification.py --check`
  13. `tools/audit/decisions/gen_phase1p_delegation_bar.py --check`
- **Check 5, the working tree.** Bash `python tools/audit/changed_paths.py` was redirected to `changed_paths_1.txt`
  (exit 0) and read there with Read. It printed `405 changed path record(s) [worktree]`.
  - *Tracked modifications listed:* `records/cowork/handoff/cowork_rules_and_plan_in_force.md` (H3's tracked
    modification) and `tools/audit/claude_md_finer_archive.json`. For the second, Bash `git hash-object` printed
    `1df4f20771b6782cbb965c293db4d445bc7ec892` and Bash `git ls-tree 105b1839e826ca927f3b19b0da82845b0ccd34ef --
    tools/audit/claude_md_finer_archive.json` showed `blob 1df4f20771b6782cbb965c293db4d445bc7ec892`. Both hold, so
    by the instruction's test it is not a modification. `tools/audit/changed_paths_establishment.json` was not listed.
    No other tracked modification was listed. **Recorded set of listed tracked modifications:** those two paths.
  - *H3's tracked modification, hashed:* Bash `git hash-object records/cowork/handoff/cowork_rules_and_plan_in_force.md`
    printed `b0c6f074c22d64fed7d590d0b9285690488d69e1`. Bash `git ls-tree` at the start commit showed blob
    `12d033711ebfb937b2149f19b8db990d0e00f84e`.
  - *Untracked:* H3's seven untracked paths were present (entries 1332, 1333 and 1334 with their logs, and this
    instruction). Everything else was inside the expected set: 387 paths under `scratch_artifacts/` (Grep count on
    `changed_paths_1.txt`), `Claude outputs/`, `Codex research inventory/`, `docs/research_papers/desktop.ini`,
    `docs/research_papers/polyph9-release/`, `docs/research_papers/rowe`, the two PDFs under
    `external resarch summary/`, `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`, and the excepted
    duplicate `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`.
    **No untracked path fell outside the expected set**, and no untracked file stood under the four guarded folders
    other than H3's and the excepted duplicate. **Held.**
- **§2 item 2.** `C:\s\MS\CLAUDE.md` is loaded in this session's context as a project memory file. It was not read
  again.
- **§2 item 3, the session-start read by size and modification time.** Read with PowerShell `Get-Item`, the
  modification time converted to Unix milliseconds (declared):
  - `STATUS.md`: 12041 bytes, 1795856653795. Both equal H2. **Not read.**
  - `DECISIONS.md`: 120603 bytes, 1794081137207. Both equal H2. **Not read.**
  - `tools/audit/nongating_apparatus_rows.json`: 178066 bytes, 1788814584416. Both equal H2. **Not read.**
- **§2 item 4.** `DEFECT_TYPES.md` was read whole (70 lines, Read).
- **The checks repeated immediately before staging act 1.** Read `.git/HEAD` gave `ref: refs/heads/master`. Read
  `.git/refs/heads/master` and Read `.git/refs/remotes/origin/master` each gave
  `105b1839e826ca927f3b19b0da82845b0ccd34ef`. Bash `git hash-object` on the instruction printed
  `5aa13bd774d79cde70ca92351201b16c6f0b7c18`, equal to the check 3 hash. **Held.**

## 2. Act 1, the landing commit

- The eight H3 paths were staged by name. Bash `python tools/audit/changed_paths.py --staged` (read at `staged1.txt`)
  listed exactly the seven `A` paths and one `M` path, `8 changed path record(s) [staged]`.
- Subject: `record: handoff entries 1332 to 1334 and the split-staleness probe instruction landed`.
- **The landing commit:** `69d71a3e7f8fca15780923942999de7c4006c8c8`. Read `.git/refs/heads/master` gave this hash.
  Bash `git push origin master` printed `105b1839e8..69d71a3e7f  master -> master` (read at `push1.txt`), exit 0.
  Read `.git/refs/remotes/origin/master` gave `69d71a3e7f8fca15780923942999de7c4006c8c8`: **`origin/master` is at the
  landing commit.**
- Bash `git show --stat 69d71a3e7f8fca15780923942999de7c4006c8c8` (read at `show1.txt`) showed 8 files changed, 574
  insertions, 1 deletion. Seven files show insertions only, and `cowork_rules_and_plan_in_force.md` shows `31 ++-`.
  The stat shortens the path names, so Bash `python tools/audit/changed_paths.py --commit
  69d71a3e7f8fca15780923942999de7c4006c8c8` (read at `commit1_paths.txt`) was used to confirm them. It listed exactly
  H3's paths: `A` for the instruction and the six handoff files, and `M` for
  `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Nothing else was listed. **Held.**

## 3. Act 2, the guard runner in its checking form

- Bash: `python tools/audit/gen_guard_state.py --check > guard_check.txt 2>&1; echo "exit:$?"`. **Exit code: 1**, read
  from the background task's output file (see §8, departure 2).
- The first printed line was `STALE vs the run: guard_state.json does not re-derive`.
- **The last printed line** (Read, `guard_check.txt` line 109):
  `STOP: derived candidate(s) with no authored invocation: ['tools/audit/gen_claude_md_split_2026_11_29.py']`.
  Under §2 item 5 this is not a STOP of this run.
- Counts by Grep on `guard_check.txt`: 23 `[FAIL]` lines and 60 `[PASS]` lines. Read shows 4 `[NOT RUN]` lines
  (lines 85–88) and 20 `[HISTORICAL]` lines (lines 89–108).
- **Every `[FAIL]` line, in the printed order** (Read, `guard_check.txt`):
  1. `[FAIL] tools/audit/gen_phase3_gate_partition.py --check`
  2. `[FAIL] tools/audit/decisions/gen_true_half_reach.py --check`
  3. `[FAIL] tools/audit/decisions/gen_true_half_reach_rows.py --check`
  4. `[FAIL] tools/audit/gen_filing_convention_application.py --check`
  5. `[FAIL] tools/audit/gen_specification_document_set.py --check`
  6. `[FAIL] tools/audit/gen_l0_l1_outgoing_population.py --check`
  7. `[FAIL] tools/audit/gen_artifact_inventory.py --check`
  8. `[FAIL] tools/audit/gen_artifact_inventory_surface.py --check`
  9. `[FAIL] tools/audit/gen_test_construction_evidence.py --check`
  10. `[FAIL] tools/audit/gen_retirement_caller_check.py --check`
  11. `[FAIL] tools/audit/decisions/apply_soft_discard.py --check`
  12. `[FAIL] tools/audit/decisions/apply_residue_discard.py --check`
  13. `[FAIL] tools/audit/gen_evidence_pin_membership.py --check`
  14. `[FAIL] tools/audit/gen_session_start_read_size.py --check`
  15. `[FAIL] tools/audit/gen_defense_share.py --check`
  16. `[FAIL] tools/audit/gen_per_session_reading.py --check`
  17. `[FAIL] tools/audit/gen_epoch_write_path.py --check`
  18. `[FAIL] tools/audit/gen_derivation_boot_pack.py --check`
  19. `[FAIL] tools/audit/gen_recognizer_establishment_sort.py --check`
  20. `[FAIL] tools/audit/gen_l3_outgoing_population.py --check`
  21. `[FAIL] tools/audit/decisions/gen_cluster_dispositions.py --verify`
  22. `[FAIL] tools/audit/decisions/gen_home_classification.py --check`
  23. `[FAIL] tools/audit/decisions/gen_phase1p_delegation_bar.py --check`
- **Each H4 pair as act 2 printed it:** all thirteen were printed `[FAIL]`. In H4's order: 1 `[FAIL]`, 2 `[FAIL]`,
  3 `[FAIL]`, 4 `[FAIL]`, 5 `[FAIL]`, 6 `[FAIL]`, 7 `[FAIL]`, 8 `[FAIL]`, 9 `[FAIL]`, 10 `[FAIL]`, 11 `[FAIL]`,
  12 `[FAIL]`, 13 `[FAIL]`. None of the thirteen was printed `[PASS]`.
- **`[FAIL]` lines not among H4's pairs:** ten, at printed positions 2, 3, 5, 6, 13, 14, 15, 16, 18 and 20. Each was
  run on its own in act 3.

## 4. Act 3, each guard run on its own

Each guard was run from `C:\s\MS` in its own Bash call, as
`python <tool> <arguments> > probe_<n>.txt 2>&1; echo "exit:$?"`, in act 2's printed order. Each output was read
with Read. Every guard printed a single line, so every line is copied in full below.

**probe 1.** `tools/audit/decisions/gen_true_half_reach.py --check`. Exit code **1**. Printed:
```
STALE vs the files: true_half_reach.json does not re-derive
```

**probe 2.** `tools/audit/decisions/gen_true_half_reach_rows.py --check`. Exit code **1**. Printed:
```
STALE vs the files: true_half_reach_rows.json does not re-derive
```

**probe 3.** `tools/audit/gen_specification_document_set.py --check`. Exit code **1**. Printed:
```
STALE: specification_document_set.json does not re-derive
```

**probe 4.** `tools/audit/gen_l0_l1_outgoing_population.py --check`. Exit code **1**. Printed:
```
STALE vs the derivation: l0_l1_outgoing_population.json does not re-derive
```

**probe 5.** `tools/audit/gen_evidence_pin_membership.py --check`. Exit code **1**. Printed:
```
STALE vs the derivation: evidence_pin_membership.json does not re-derive
```

**probe 6.** `tools/audit/gen_session_start_read_size.py --check`. Exit code **1**. Printed:
```
STALE vs the measurement: session_start_read_size.json does not re-derive
```

**probe 7.** `tools/audit/gen_defense_share.py --check`. Exit code **2**. Printed:
```
STOP: the authored end-anchor table carries 34 anchor(s) and this run found 23 marked clause(s). A marker added to or removed from `CLAUDE.md` invalidates an authored table, and the table is re-authored by the writing side, never patched here
```

**probe 8.** `tools/audit/gen_per_session_reading.py --check`. Exit code **2**. Printed:
```
STOP: the imported ordinary read measures 229735 characters and its committed artifact says 238325 at the same tree
```

**probe 9.** `tools/audit/gen_derivation_boot_pack.py --check`. Exit code **2**. Printed:
```
STOP: the withheld passage's opening: the anchor '**Founding instance:** on 2026-07-28 Cowork reasoned' matches 0 places, not exactly one
```

**probe 10.** `tools/audit/gen_l3_outgoing_population.py --check`. Exit code **1**. Printed:
```
STALE vs the derivation: l3_outgoing_population.json does not re-derive
```

Under §5 a guard's exit code in act 3 is not a STOP of this run. The three exit-2 `STOP:` lines above are those
guards' own output, recorded as measured.

## 5. Act 4, nothing moved

Bash `python tools/audit/changed_paths.py` was redirected to `changed_paths_2.txt` (exit 0). It printed
`397 changed path record(s) [worktree]`. PowerShell `Compare-Object` on the two scratchpad enumerations
(`changed_paths_1.txt` against `changed_paths_2.txt`) shows only these differences: the eight paths act 1 landed
are absent from the second enumeration, and the count line changed from 405 to 397. Nothing else differs.

- Tracked modifications now: `tools/audit/claude_md_finer_archive.json` only. That is the recorded set less the one
  act 1 landed. Bash `git hash-object tools/audit/claude_md_finer_archive.json` still prints
  `1df4f20771b6782cbb965c293db4d445bc7ec892`.
- `tools/audit/changed_paths_establishment.json` is not listed, so the guard runner's
  `tools/audit/changed_paths.py --establish` left it unchanged in content.
- No untracked path appeared.

**The enumeration held. No path moved, and nothing was restored.**

## 6. The self-check after the work

I re-read this report on disk with Read after writing it, and checked it against the five items of order (ii) and
against `DEFECT_TYPES.md`.

1. **The guiding principles touched, and conformance.**
   - #15 (verify at objects): every result is read at its object (a ref file, a blob hash, a tool's output file).
     Conforms.
   - #16 (reproducibility): each step is stamped to an explicit commit hash. Conforms.
   - #17(f) and #12: no value was transcribed by hand from memory, and nothing was dropped. All 23 `[FAIL]` lines and
     every act 3 line are copied in full. Conforms.
   - #14 (one revertible commit per change): the landing and this report are each their own commit. Conforms.
   - #19: no tool, gate or recorded value is claimed to be established. The report only states what was printed.
     Conforms.
   - #3/#13 (surprise): nothing here was unexpected against the instruction. Act 2's exit 1 and its last line are the
     outcome the banner predicted at item (a), and act 3's exit codes are what the probe exists to measure. Nothing
     was built.
2. **The conventions.**
   - American English throughout.
   - No self-invented labels. H1–H4, "probe `<n>`", "the landing commit" and "the report commit" are the instruction's
     own names.
   - Music-theory words in their musical sense only. I checked for bare non-musical uses of *score*, *key*,
     *measure*, *note*, *register*, *root*, *rest*, *part*, *figure*, *mode*, *instrument* and *interval*, and found
     none. "Decisions register" and "open-items register" are not used. Tool output is quoted verbatim.
3. **Every value and premise cited to its object (D-431).** Each value carries its producing command or tool, and
   no value is taken from the instruction as a result (order (iii)). The H2 comparison values were read with
   `Get-Item`. The H4 pairs were read from `guard_state.json`.
4. **The file-tools rule (D-253).** Working-tree content was read with Read and Grep only. The shell was used for:
   - git object queries by explicit hash (`rev-parse <sha>:…`, `ls-tree <sha>`, `show --stat <sha>`);
   - `git hash-object` on four working-tree files, ordered by the instruction;
   - `git add`, `commit` and `push`;
   - the Python tools the instruction names;
   - `date`;
   - PowerShell `Get-Item` for size and modification time (permitted by §2 item 3);
   - PowerShell `Compare-Object`/`Get-Content` on two scratchpad files, which are not repository paths (see §8).

   No `git status` was used.
5. **Uncertainty on any comparison (#24).** Every comparison here is an exact equality: of blob hashes, of path
   sets, of byte sizes and timestamps, of printed lines. None is a sampled measurement, so sampling uncertainty does
   not apply. The report makes no comparison of the analysis.

**Against `DEFECT_TYPES.md`.**
- DT-11: no hand-transcribed number. Every number is copied from a tool output read in this session.
- DT-26 (scope-assumed enumeration): act 3's scope is every `[FAIL]` line not among H4's pairs, checked against all
  23 `[FAIL]` lines. The 4 `[NOT RUN]` and 20 `[HISTORICAL]` lines are not `[FAIL]` lines and were not run, as §3
  act 3 orders.
- DT-20: the pin order was handled by the declared-departure route that the instruction carries, which is the
  remedy recorded under DT-20. This is no new instance.
- No other row applies.

**No violation was found.**

## 7. Values

Every value in this report was read at its object in this session, with the command or tool named beside it. No value
is copied from the instruction as a result.

## 8. Departures from the instruction, declared

1. **The pre-pin read** (§1 check 3): the instruction was read before it was pinned, by the declared-departure route.
2. **Act 2 ran past the Bash tool's 600-second limit.** The harness moved it to the background, where it ran to
   completion; it was neither stopped nor restarted. `guard_check.txt` was read once while the runner was still
   running, and at that point it already held all 109 lines, ending with the line in §3. The exit code (`exit:1`) was
   read from the background task's output file after the completion notice.
3. **Act 1 used extra checks.** Besides the `git show --stat` that act 1 orders, I ran
   `tools/audit/changed_paths.py --staged` before the commit and `--commit <hash>` after it, because the stat shortens
   path names.
4. **Tool source read.** To learn `tools/audit/changed_paths.py`'s arguments I read its lines 300–354 with Read,
   after a Grep for `argparse|add_argument|def main|__main__`. This read was not ordered.
5. **Commit message trailer.** The landing commit's message carries the exact H3 subject, followed by a
   `Co-Authored-By:` trailer line in its body. The report commit carries the same trailer.
6. **Two Grep calls on `changed_paths_2.txt` were refused** because their regular expressions used look-ahead, which
   the tool does not support. The act 4 comparison was then made with PowerShell `Compare-Object` on the two
   scratchpad enumeration files.
7. **Output redirection.** The output of `git add`, `git commit` and `git push` was redirected to scratchpad files
   and read there.

## 9. No recommendation

No recommendation is written anywhere: not in this report, and not in any commit message.

## 10. The time

- Start (§1 check 1, Bash `date -Iseconds`): `2026-11-30T11:20:26+01:00`.
- Just before this report was written (Bash `date -Iseconds`): `2026-11-30T11:32:55+01:00`.
- Difference: 12 minutes 29 seconds.
