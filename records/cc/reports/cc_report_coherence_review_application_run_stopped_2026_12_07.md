# CC report — the coherence review's application run, STOPPED at act 2 (d)

> Run by Claude Code (model `claude-opus-5-5`) on 2026-12-08, under
> `records/cc/instructions/cc_instruction_coherence_review_application_run_2026_12_07.md` (called *the instruction*
> below). **The run stopped at act 2, step (d).** The landing commit is made and pushed. Neither edit list was applied;
> no specification file was changed. No recommendation is written anywhere in this report.

## 1. The STOP, in one paragraph

Act 2 (d), `python tools/audit/gen_l0_l1_outgoing_population.py --check`, gave **exit 1** (printed: `STALE vs the
derivation: l0_l1_outgoing_population.json does not re-derive`). The writing side expected 0. Following the instruction's
rule for exit 1, the writing form was run (exit 0) and `--check` again (exit 0), and the artifact's diff was taken
against the landing commit. **Every moved field is a `line_number` in the artifact's `OPEN_ITEMS.md` block, each shifted
by +1** (the rows quoting OI-357, OI-274, OI-275, OI-292 twice, OI-317, OI-321, OI-323, OI-328, OI-372 and OI-73; old
line numbers 401, 320, 321, 336, 336, 361, 365, 367, 372, 416, 457). `OPEN_ITEMS.md` is **not** one of the six paths the
landing commit added or modified, so the movement is not admitted and act 2 is a STOP under the instruction's own rule
and its §5.

**The cause, established at the objects:** `git log -1 --format='%H %ad %s' --date=iso <the start commit> --
OPEN_ITEMS.md` gives `110383e4b0a3b6f5042625cd599093e652b5d7d5` (2026-12-06 23:48:45 +0100, *record: OI-384, the
evidence-pin membership check's reach gap, Ruling 6 point 2 of 2026-12-05*); the same command on
`tools/audit/l0_l1_outgoing_population.json` gives `aece897ab37a2f3164a2227f4b1c4072670029b6` (2026-12-02 23:30:19
+0100). So the artifact was already behind `OPEN_ITEMS.md` at the start commit; the landing did not cause it.

**Why the expectation was wrong — a finding about the instruction, reported and not fixed.** The start commit's
`tools/audit/guard_state.json` (unmodified on disk, read with the Read tool, lines 166–174) lists this tool under a
retired `--check` invocation, with the reason: *"HISTORICAL RECORD: the L0/L1 comparison's population, numbered by
position partly by hit counts, and the finished reading file cites documents by position. The artifact stays on disk as
committed (#12)."* So (d) is not a live guard. The instruction's §0 says it searched *"the tools the guard runs and passes
at the start commit, and the tools act 2 runs"*, and act 2 orders this retired tool's writing form on exit 1. That
writing form overwrites an artifact the guard keeps frozen as a historical record. **Because of that, the rewritten
artifact was restored to its committed blob** (see §6, departure 2). Steps (e) to (h) of act 2 were not run. The same
question may apply to (e), `gen_l3_outgoing_population.py`; that was not checked, because the run had stopped.

## 2. §1 results (instruction §4 item 1)

| Check | Command or tool | Value as printed | Result |
|---|---|---|---|
| 0 banner | Read tool, the instruction lines 3–8 | records its check | holds |
| 1 start time | `date -Iseconds` | `2026-12-08T08:41:33+01:00` | — |
| 2 tip | Read tool: `.git/HEAD`; `.git/refs/heads/master`; `.git/refs/remotes/origin/master` | `ref: refs/heads/master`; `ca85dd90c0b65bbe3b0b27374c47d3a5805c58b7` twice | **start commit** `ca85dd90c0b65bbe3b0b27374c47d3a5805c58b7` |
| 3 pin | `git hash-object -w` on the instruction | `db423c6b9f4444f76a0b3a27bd99af15b3765089` | pinned; **declared departure: the file was read (my first tool call, as the user's opening line ordered) before it was pinned**; re-hashed before staging: `db423c6b9f4444f76a0b3a27bd99af15b3765089`, unmoved |
| 4 working tree | `python tools/audit/changed_paths.py` → scratchpad, Read tool | 403 changed path records | as expected (below) |
| 5 list 1 | `git rev-parse <start>:<path>`; `git hash-object <path>` | `e5c63f2dd18ed5931374844882d14105109af570` both | holds |
| 5 list 2 | same | `c9de7201a254003834528b43ca1d1eb4563003e8` both | holds |
| 6 applier | same, `tools/audit/stretch_verify/apply_edit_list.py` | `03821fa3e2b5da524c17707bf609aa3dbe1fa69f` both | holds |
| 7 `FRAMEWORK.md` | same | `ac073d5293ea034edcccfb98068dd419f74ccb64` both | holds |
| 7 L0/L1 file | same | `76460cca53ae30a5fa30d4499b51ead87147a0ee` both | holds |
| 7 L2 file | same | `4649056173649f55758c6f2d320e2771fb65c7bd` both | holds |
| 7 L3 file | same | `dc6dde0b115daa5506583189ad449f5f55f82ca3` both | holds |
| 7 axis file | same | `fbb84aff7e34c5600e5862d5c94e6006d778c573` both | holds |

Each list's §0 was read with the Read tool (list 1 lines 59–107; list 2 lines 46–112) and nothing else of either list.
List 2's H4 start blobs equal list 1's H4 expected blobs, as the instruction states.

**The landing set** (check 4; `git hash-object <path>`, each in its own call):

| Path | Listed as | Blob |
|---|---|---|
| `records/cc/instructions/cc_instruction_coherence_review_application_run_2026_12_07.md` | untracked | `db423c6b9f4444f76a0b3a27bd99af15b3765089` (the pin) |
| `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_seven.md` | untracked | `709a6c592560e6aea9cbe9e1c1356d4c5b869ca9` (as expected) |
| `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_seven_log.md` | untracked | `7e425632ccf6002846cf6bbb202d81ad413134f6` (as expected) |
| `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_eight.md` | untracked | `071da9e6f02f08f2f0e6702b34809d0e76a72691` (as expected) |
| `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_eight_log.md` | untracked | `c6daab0f4ea9cdf4e33a11ba9a37c9b36c8e9b32` (no expected value; recorded) |
| `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | modified | `6734635c066e236042412aaa8f48221474a1bbce` (as expected) |

**Not a modification, after its test:** `tools/audit/claude_md_finer_archive.json` listed modified; `git hash-object`
gives `1df4f20771b6782cbb965c293db4d445bc7ec892` and `git ls-tree <start> -- <path>` gives the same blob. Not staged.
`tools/audit/changed_paths_establishment.json` was not listed.

**Recorded set of tracked modifications at the start:** `records/cowork/handoff/cowork_rules_and_plan_in_force.md` and
`tools/audit/claude_md_finer_archive.json`.

**Listed, not landed, not a STOP:** every untracked path under `scratch_artifacts/` (many entries), `Claude outputs/`,
`Codex research inventory/`, `docs/research_papers/polyph9-release/`; `docs/research_papers/desktop.ini`;
`docs/research_papers/rowe`; the two PDFs under `external resarch summary/`;
`tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx` — each named by the instruction as listed and not landed;
`records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` — named by the
instruction as not landed and not a STOP. No other path was listed. Nothing in the STOP class appeared.

**§2 item 3, the session-start read** (each value from the command named; carriage-return count by the Grep tool, count
mode, pattern `\r$`):

| File | `git rev-parse <start>:` = `git hash-object` | `git cat-file -s` | `\r$` lines | Sum | H3 | Result |
|---|---|---|---|---|---|---|
| `STATUS.md` | `ff151de4e3ada8c213dc080e794438a093c357c1` both | 12,041 | 0 | 12,041 | 12,041 | equal, not read |
| `DECISIONS.md` | `262c97c150468dd674368ff5b53ebc98ac5762d0` both | 119,831 | 772 | 120,603 | 120,603 | equal, not read |
| `tools/audit/nongating_apparatus_rows.json` | `f398a27c8c380a1914e74898a9d627b75380a2ed` both | 175,758 | 2,651 | 178,409 | 178,409 | equal, not read |

The route does not read the modification time; declared. `DEFECT_TYPES.md` was read whole with the Read tool.
`CLAUDE.md` was in context as a project memory file and was not read again.

## 3. Act 1 and act 2 (instruction §4 item 2)

**The landing commit:** `723030840c4015ca3199edd4ffcf4a5f6d4c992f`, subject `record: the Cowork side's files landed
before the coherence review's application run`. Before staging, the tip was re-read (both refs
`ca85dd90c0b65bbe3b0b27374c47d3a5805c58b7`) and the instruction re-hashed equal to its pin. The six files were staged
by name. `git push origin master` printed `ca85dd90c0..723030840c  master -> master`; `.git/refs/heads/master` and
`.git/refs/remotes/origin/master` both read `723030840c4015ca3199edd4ffcf4a5f6d4c992f` (Read tool). `git show --stat`
shows exactly the six paths: the standing file modified (20 lines, +19 −1), the other five added (294, 98, 23, 99 and
24 lines); 557 insertions, 1 deletion in total.

**After the landing:** `tools/audit/changed_paths.py` gives 397 records; no untracked file under
`records/cowork/handoff/`, the instruction no longer listed, and the tracked modifications are
`tools/audit/claude_md_finer_archive.json` alone — the recorded set less the standing file. Holds.

**Act 2 exit codes** (each `python <tool> --check`, output to the scratchpad):

| Step | Tool | Exit |
|---|---|---|
| (a) | `tools/audit/gen_status_batch_bound.py` | 0 |
| (b) | `tools/audit/gen_evidence_pin_membership.py` | 0 |
| (c) | `tools/audit/gen_specification_document_set.py` | 0 |
| (d) | `tools/audit/gen_l0_l1_outgoing_population.py` | **1** → writing form 0 → `--check` 0 → movement **not admitted** (§1) → **STOP** |
| (e)–(h) | — | not run |

The movement, by field, is in §1 above. No first regeneration commit was made.

## 4. Acts 3 to 9 (instruction §4 items 3 to 5)

Not run. The applier was never invoked; no copy was made under `run1/` or `run2/`; neither application commit exists;
the act-5 diff was not taken; act 6 was not run; no regeneration commit was made; the end-state guard run (act 8) was
not run, so `tools/audit/guard_state.json` is unchanged.

## 5. What stands on disk and what is committed

- **Committed and pushed:** the landing commit `723030840c4015ca3199edd4ffcf4a5f6d4c992f`, and this report's commit.
- **On disk, uncommitted:** nothing from this run. `tools/audit/l0_l1_outgoing_population.json` was restored;
  `git hash-object` gives `4503160bdc9afb4649d3a7160959dc0035161701`, equal to `git rev-parse <the landing
  commit>:tools/audit/l0_l1_outgoing_population.json`. `tools/audit/changed_paths.py` after the restore gives 397
  records and the same tracked modification as after the landing (`tools/audit/claude_md_finer_archive.json`, not a
  modification by its test).
- **The five specification files** remain at list 1's H4 start blobs (not touched).

## 6. Departures, declared (instruction §4 item 6)

1. **The pin came after the read**, as the user's opening line ordered; the blob was proven unmoved before staging.
2. **The rewritten artifact was restored** (`git restore tools/audit/l0_l1_outgoing_population.json`). Act 2's STOP
   rule says to report, and the instruction's general STOP order forbids restoring only what is committed; this rewrite
   was never committed. It was restored because the start commit's guard state keeps the artifact frozen as a
   historical record (#12), and act 9's own rule for a movement that is not admitted is to `git restore` what a writing
   form changed. The restore is verified by blob above.
3. **One diff file was first written one folder above the scratchpad by a path slip**, then written again inside the
   scratchpad and the misplaced copy deleted. No repository file was involved.
4. **`git log -1` was used with the start commit named explicitly** to find the cause of the movement. `CLAUDE.md`
   forbids trusting `git log` for what is current; here it was used only for history up to a named commit.
5. **The report path.** §4 item 10 names
   `records/cc/reports/cc_report_coherence_review_application_run_stopped_2026_12_07.md`, with a parenthetical
   *"before any landing commit"*. This stop came after the landing. The stopped-report path was used because it is the
   only path the instruction names for a stopped run.

No recommendation is written anywhere in this report or in any file this run touched.

## 7. The self-check (`CLAUDE.md`, its last section; order (ii))

The files this run changed: the six landed files (written by the Cowork side; this run staged them by name and checked
their blobs, and did not judge their content, as the instruction orders); `tools/audit/l0_l1_outgoing_population.json`
(rewritten, then restored — net no change, verified by blob); and this report. **No specification file was changed**,
so there is no act-5 diff to check.

- **Guiding principles.** #3/#13: the writing side's expectation for (d) failed, and that was treated as a STOP and
  diagnosed, not worked around. #12: the frozen artifact was returned to its committed state. #19: the expectation that
  (d) would give 0 was checked at the tool and the guard state rather than trusted, and that is how it was found to be a
  retired check. #17(f): every value above was produced by a named command in this session. Conformance: no breach
  found.
- **Conventions.** Written in American English; no new labels or abbreviations (*the instruction*, *the start commit*
  and *the landing commit* are the instruction's own terms); the music-theory words on `CLAUDE.md`'s list are not used
  in a non-musical sense here (*key* only inside quoted repository text; *tool*, *value* and *line number* used in place
  of the collided words).
- **Every number cited to its object (D-431).** Each blob, size, count, exit code and line number above has its command
  or tool beside it, or in the table it sits in.
- **The file-tools rule (D-253).** Working-tree content was read with the Read and Grep tools. Shell access was used for
  the git object queries the instruction orders (`git rev-parse <sha>:<path>`, `git cat-file -s <sha>`, `git ls-tree
  <sha>`, `git show --stat <sha>`), for `git hash-object <path>` and `git diff <sha> -- <path>` where the instruction
  orders them, and for the history query in departure 4. No `cat`, `grep`, `head` or `git status`.
- **Uncertainty (#24).** No comparison of sampled quantities is made. The line-number shifts and blob equalities are
  exact, deterministic comparisons with no sampling error.
- **`DEFECT_TYPES.md`.** The finding in §1 — an instruction that runs, as if it were a live guard, a tool whose
  `--check` the guard has retired, and that orders its writing form over a frozen historical artifact — is closest to
  **DT-26**: the writing side's claim that nothing would go stale was proven within a scope (*"the tools the guard runs
  and passes"*), while (d) sat outside that scope and was still put on act 2's list. No other catalog type was found in
  the work on disk. The finding is reported here and not fixed; no open-items row was written, because the instruction
  forbids one.

## 8. Times (instruction §4 item 9)

Start `2026-12-08T08:41:33+01:00`; `date -Iseconds` just before this report `2026-12-08T08:43:55+01:00` — 2 minutes 22
seconds.
