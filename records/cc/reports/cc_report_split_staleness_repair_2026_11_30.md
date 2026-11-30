# CC report — the split-staleness repair, STOPPED at §1 check 6

**Instruction executed:** `records/cc/instructions/cc_instruction_split_staleness_repair_2026_11_30.md` (at this
report's commit the instruction is untracked and was not landed, because act 1 never ran).
**Outcome: STOPPED at §1 check 6 (who imports the boot-pack tool).** The instruction expected no match. Three files
matched (see §1 below). The instruction's §1 check 6 and §5 make any match a STOP. No act was run, no file in the
working tree was edited, staged or committed, except this report. Per §4 item 12, this report is committed alone.

## 1. §1 results (checks 0 to 6)

- **Check 0, the banner.** The banner records a check by the Cowork sitting booted on
  `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_thirty_six.md`, handoff entry 1337, a sitting
  other than the writer (entry 1336). It holds (read with the Read tool: the instruction file, lines 10–34).
- **Check 1, the start time.** `date -Iseconds` printed `2026-11-30T12:16:30+01:00`.
- **Check 2, the tip.** Read with the Read tool: `.git/HEAD` = `ref: refs/heads/master`; `.git/refs/heads/master` =
  `c132e659a1e56c5f2a00b182803e8dd269a0c768`; `.git/refs/remotes/origin/master` =
  `c132e659a1e56c5f2a00b182803e8dd269a0c768`. Both equal H1.
- **Check 3, the pin. DECLARED DEPARTURE:** the file was read from the working tree before it was pinned (the
  user's opening line required that read as the first tool call). Then
  `git hash-object -w records/cc/instructions/cc_instruction_split_staleness_repair_2026_11_30.md` printed
  `d34763bcb52178663ecf04c9954619b13280e6c4` (exit 0; git also warned that LF would be replaced by CRLF the next time
  git touches the file). Act 1's re-hash was never reached.
- **Check 4, the guard baseline.**
  `git rev-parse c132e659a1e56c5f2a00b182803e8dd269a0c768:tools/audit/guard_state.json` and
  `git hash-object tools/audit/guard_state.json` both printed `e824dc013d84fb66f068673f1087f232a0bdc292` (exit 0).
  The working-tree file's `summary` (Grep found it at line 1644, then I read it with the Read tool) gives `run` 83,
  `passing` 70, `failing` 13, `not_run` 4, `historical_records` 20, and these thirteen `failing_tools` pairs:
  `gen_phase3_gate_partition.py --check`, `gen_filing_convention_application.py --check`,
  `gen_artifact_inventory.py --check`, `gen_artifact_inventory_surface.py --check`,
  `gen_test_construction_evidence.py --check`, `gen_retirement_caller_check.py --check` (each under `tools/audit/`);
  `decisions/apply_soft_discard.py --check`, `decisions/apply_residue_discard.py --check` (under `tools/audit/`);
  `gen_epoch_write_path.py --check`, `gen_recognizer_establishment_sort.py --check` (under `tools/audit/`);
  `decisions/gen_cluster_dispositions.py --verify`, `decisions/gen_home_classification.py --check`,
  `decisions/gen_phase1p_delegation_bar.py --check` (under `tools/audit/`).
- **Check 5, the working tree.** `python tools/audit/changed_paths.py` (output written to the session scratchpad and
  read there with the Read tool) printed `405 changed path record(s) [worktree]`.
  - Tracked modifications: `records/cowork/handoff/cowork_rules_and_plan_in_force.md` (H3's tracked modification;
    `git hash-object` printed `ea043605430f9264eb9905637c54d38d4b27af37`) and
    `tools/audit/claude_md_finer_archive.json`. For the second file, `git hash-object` printed
    `1df4f20771b6782cbb965c293db4d445bc7ec892`, and
    `git ls-tree c132e659a1e56c5f2a00b182803e8dd269a0c768 -- tools/audit/claude_md_finer_archive.json` showed the same
    blob. So under the instruction it is not a modification. `tools/audit/changed_paths_establishment.json` was not
    listed. No other tracked modification was listed.
  - Untracked: the seven H3 paths (handoff entries 1335, 1336 and 1337 with their logs, and this instruction), plus
    only the expected earlier paths: `Claude outputs/`, `Codex research inventory/`,
    `docs/research_papers/desktop.ini`, `docs/research_papers/polyph9-release/`, `docs/research_papers/rowe`, the two
    PDFs under `external resarch summary/`, the
    `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` duplicate,
    `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`, and paths under `scratch_artifacts/`. No
    untracked path fell outside those. No untracked file outside H3 sat under the four guarded `records/` folders. Check 5 held.
- **Check 6, who imports the boot-pack tool — FAILED, THE STOP.**
  `git grep -n -e "import gen_derivation_boot_pack" -e "from gen_derivation_boot_pack" c132e659a1e56c5f2a00b182803e8dd269a0c768 -- tools`
  exited **0** (expected: 1, with an empty file). Its output, written to the scratchpad and read with the Read tool,
  in full:
  ```
  c132e659a1e56c5f2a00b182803e8dd269a0c768:tools/audit/gen_l2_outgoing_population.py:88:from gen_derivation_boot_pack import L2_KEYWORDS  # noqa: E402  (path set above)
  c132e659a1e56c5f2a00b182803e8dd269a0c768:tools/audit/gen_l2_outgoing_population.py:790:            "from gen_l0_l1_outgoing_population; `L2_KEYWORDS` from gen_derivation_boot_pack "
  c132e659a1e56c5f2a00b182803e8dd269a0c768:tools/audit/gen_l2_withheld_documents.py:69:import gen_derivation_boot_pack as pack          # noqa: E402  (path set above)
  c132e659a1e56c5f2a00b182803e8dd269a0c768:tools/audit/gen_withheld_family_reading.py:39:import gen_derivation_boot_pack as boot_pack         # noqa: E402  (path set above)
  c132e659a1e56c5f2a00b182803e8dd269a0c768:tools/audit/l2_outgoing_population.json:10: "one_path_per_concern": "Imported by name and never copied (#6, D-623): `locate_section`, `load_classes`, `load_specification_document_set`, `search_terms`, `read_text` and `SEARCH_CLASSES` from gen_l0_l1_outgoing_population; `L2_KEYWORDS` from gen_derivation_boot_pack (the one home of Ruling 86's forty-two terms); `read_backbone` and `entry_number` from gen_l2_withheld_documents.",
  ```
  Three tools import the module: `tools/audit/gen_l2_outgoing_population.py` (line 88, one name, `L2_KEYWORDS`),
  `tools/audit/gen_l2_withheld_documents.py` (line 69, the whole module as `pack`) and
  `tools/audit/gen_withheld_family_reading.py` (line 39, the whole module as `boot_pack`). The other two matching
  lines are a string inside a tool and a field of a JSON artifact. **I did not diagnose this.** I did not read
  those tools' source to see whether any of them calls `build` or `build_subject` (the functions E2 changes), because
  the instruction (§2 item 6) forbids reading tool source beyond the edit sites, and the STOP is stated without that
  read. The instruction's stated reason for the check: E2 adds printed lines to that tool's `build`, and an importer
  would carry them.

## 2. §2 item 3, the session-start read by size and modification time

I read the values with PowerShell `Get-Item` (declared), modification time in Unix milliseconds:
- `STATUS.md` 12041 bytes, 1795856653795: equals H2, not read.
- `DECISIONS.md` 120603 bytes, 1794081137207: equals H2, not read.
- `tools/audit/nongating_apparatus_rows.json` 178066 bytes, 1788814584416: equals H2, not read.

`CLAUDE.md` is in context as a loaded project memory file (§2 item 2 holds). `DEFECT_TYPES.md` was read whole, after the
STOP, for the self-check below. I did not read the probe report's §3 and §4 (§2 item 5), because the run stopped
before they were needed.

## 3. The acts

- **Act 1 (landing):** not run. There is no landing commit, and the H3 paths remain untracked.
- **Act 2 (E1 to E5):** not run. No tool file was edited. There is no repair commit.
- **Acts 3, 4, 5:** not run. No artifact was regenerated, the guard runner was not run, and nothing was restored.
- **Act 6:** replaced by this stopped-run report, committed alone under §4 item 12's subject.

## 4. The self-check after the work (CLAUDE.md, its last section; order (ii) of the instruction's §0)

I re-read this report on disk. There is no repair-commit diff to check, because no repair commit exists.
1. **Guiding principles.** #13 (surface a surprise as a STOP): the unexpected match was stopped on rather than
   worked around. #18/#19: I make no claim about whether the importers are affected, because I did not check it. #10: this report is
   the record of the stopped run. #14: no behavior change was made. Conformant.
2. **Conventions.** American English throughout. I introduce no labels of my own: H1–H5, E1–E5 and the act numbers are
   the instruction's own names. Music-theory words are used only in their musical sense, and no bare non-musical
   *score*, *key* or *measure* appears. Conformant.
3. **Every value cited to its object (D-431).** Each value above names the command or file read that produced it in
   this session. None was copied from the instruction as a result. The H2 comparison values were read with `Get-Item`.
4. **The file-tools rule (D-253).** I read working-tree content with Read and Grep. Shell use was limited to `date`,
   `git hash-object`, `git rev-parse`/`git ls-tree`/`git grep` against the explicit start-commit hash, the sanctioned
   `changed_paths.py`, and PowerShell `Get-Item` metadata (size and time only, no content). `git hash-object` on
   working-tree files is ordered by the instruction itself. Conformant.
5. **Uncertainty (#24).** This report makes no comparison of sampled quantities. Every comparison is an exact
   equality of blobs, sizes or times.
- **`DEFECT_TYPES.md`.** No defect of this report was found. A recorded observation, made without diagnosis: the
  STOP fired on a precondition the instruction expected to hold, so the expectation was wrong at the start commit.
  Whether that matches a catalog type (for example DT-26, an enumeration complete about the wrong set) is for the
  writing side to decide, not for this run.

## 5. Departures from the instruction, declared

1. The pin took its declared-departure route: the file was read before it was pinned (§1 check 3 provides for this).
2. `DEFECT_TYPES.md` was read after the STOP, and only for this report's self-check (§4 item 8).
3. None other.

## 6. Recommendations and time

No recommendation is written anywhere: not in this report or a commit message.
Start time (§1 check 1): `2026-11-30T12:16:30+01:00`. Time before writing this report (`date -Iseconds`):
`2026-11-30T12:17:06+01:00`. The difference is 36 seconds.
