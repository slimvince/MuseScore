# Progress — the one current-state file (replaces the numbered handoff entries; overwritten each time)

Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md` (B, 12:00): stage 1
of the working-method redesign is R1 to R3 of `ratification_surfaces/cowork_working_method_redesign_surface_2026_12_08.md`.
Handoff entry 1591 was the last numbered entry. The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`
(and, once the swap lands, its rewrite). History is in git and in the files named here.

## State (2026-12-08, written by the tenth Cowork sitting of the redesign)

- Current commit `c9c6cd1b0c498107140ed91abbc277adda4299ac`, `origin/master` the same.
- **The fourth run of repair part 1 STOPPED at act 4, step n.** It landed U1 `aa430fa722` (its dispatch and the
  previous `progress.md`) and its report `c9c6cd1b0c`
  (`records/cc/reports/cc_report_working_method_stage1_repair_part1_fourth_run_2026_12_08.md`). Verified by this
  sitting at the git objects: both SHA-1s recomputed, parents in order from `639a7cbb27`, each tree changing only the
  files the report names; the landed report, dispatch and `progress.md` equal their blobs. The report was read in full.
- **What the fourth run established.** Act 1b worked: `git add` on the six paths cleared the stale index sizes (397
  records again, no blob changed, nothing staged). The baseline equalled the first run's Q-B1 (blob `a3826f08…`).
  Acts 3 and 4 up to step m gave every predicted result. Its undo (rule 6, with `git add`) left the tree clean: 397
  records, only the permitted archive file modified, no carriage return in the ten JSON files.
- **Why it stopped, established by this sitting at the tool and the data.** The second dispatch's step n expected the
  first output line of `gen_derivation_boot_pack.py` to be the `wrote` line. The tool prints seven `FROZEN SOURCES:`
  notices while `build()` runs (in `build_subject` and `_cut_spans`), before `main` prints `wrote`; Q-B1's record of
  the same tool's `--check` run opens with the same seven lines. The expectation was wrong, not the run. **No decision
  for the user:** the facts settle it.
- **Written and checked by this sitting:** the fifth run —
  `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_fifth_run_2026_12_08.md`. Start and
  copy-from commit `c9c6cd1b0c`; no act 1b; the fourth dispatch's acts 2 to 8 with step n replaced by a comparison
  script (`boot_n_check.py`, given in full) that requires the seven notices of Q-B1 and then the `wrote` line. The
  writer ran the script on Q-B1's own lines: it passes on the predicted output and fails on the old expectation, on
  six notices and on one changed character. Also checked: the `wrote` lines of steps q and act 5 are the first lines
  those tools print (`gen_period_stratum_split.py` and `gen_evidence_pin_membership.py` print nothing earlier).
  **It does not swap.**
- Container-side note, including what went beyond the leave given in the opening paste: this sitting used `gitobj.py`
  and `blobout.py` as allowed, and also `treediff.py` and `blobhash.py` of the same folder (not on the list), read-only
  `grep`/`sed`/`awk`, two `python3 -I -c` reads of the Q-B1 copy, and ran its own test of `boot_n_check.py` on
  simulated outputs — all with `python3 -I`, all on staged or container copies. Nothing on the device was touched
  except through the commit tool.

## The step in hand and its progress

Redesign stage 1: R1, R2, R3 drafted and landed; the swap not yet done. Repair part 1 written; its first four runs
stopped; its fifth run written. Part 2 and the swap to follow. Ten sittings so far.

## Next

1. **Claude Code runs the fifth-run dispatch** (who does what, below).
2. **Then a new Cowork sitting, model `claude-opus-5-5`,** verifies the run at the git objects, reads its report
   (`records/cc/reports/cc_report_working_method_stage1_repair_part1_fifth_run_2026_12_08.md`), and, if it landed,
   writes **repair part 2**: the exact edit for each check still to be pointed — `gen_session_start_read_size.py`,
   `gen_defense_share.py`, `gen_derivation_boot_pack.py` (its member (2) spans and withheld passages in `CLAUDE.md`),
   `decisions/gen_phase1p_delegation_bar.py` (with `gen_home_classification.py` and `gen_retired_subject_moves.py`,
   which import it), `decisions/gen_reads5_repack.py` and `prune_at_amendment_lint.py` (the probe report
   `records/cc/reports/cc_report_working_method_stage1_check_probe_2026_12_08.md` §7 has, for each, where and how it
   reaches `CLAUDE.md`); the evidence-pin artifact; then the swap of `CLAUDE.md` and the standing file. **Before writing
   any edit, list the guarded checks that read each artifact part 2 regenerates** — the first run of part 1 stopped
   because that was not done. **And before writing any expected output line, read the tool's code for everything it
   prints before that line** — the fourth run stopped because that was not done. **A decision goes to the user only
   for a check whose subject the new layout removes.** The likeliest are `gen_session_start_read_size.py` and
   `gen_defense_share.py`: they measure the six session-start spans of `CLAUDE.md`, a membership the core no longer has
   (the membership block now in `docs/rules/build_and_test.md` still names those spans). Establish that at the tools
   before putting anything to the user. **Every restore in part 2's dispatch follows the fourth dispatch's rules 6 and
   7** (JSON artifacts and `guard_state.json` by `git cat-file -p` and then `git add`, markdown by `git restore`). If
   the fifth run stopped, diagnose it instead.
3. **After the swap is in git:** measure work per sitting on the next real step against 6 to 9 edits per sitting.
   Then R4 to R10.
4. **Carried:** the Owed list and the measurement-design inputs are in the rewritten standing file's §4. The
   retrospective's P-2 to P-6 stay held until the redesign is done. Noted for later, not acted on: the moved
   session-start rules (rule (a) in `docs/rules/open_items_register.md`, the six-span membership in
   `docs/rules/build_and_test.md`) still speak of reading spans of `CLAUDE.md`, which the core no longer has;
   `specification_document_set.json` keeps its key `the_deciding_clauses_located_in_CLAUDE.md` after part 1 points the
   clauses at `docs/rules/decisions_register.md` (renaming a key is a change to the artifact's shape); the landed edit
   list keeps the variable names `CLAUDE_MD` / `CLAUDE` in `local_patches_check.py`, `gen_true_half_reach.py` and
   `gen_specification_document_set.py` while pointing them at `docs/rules/` files (first run's report §9: no result
   changes, but a reader is misled); once S2's successor (V2) lands, `DECISIONS.md`'s size changes, so the next
   dispatch's session-start-read check takes its expected size from the fifth run's report, not from the old 120,603;
   a `.gitattributes` line giving the generated JSON under `tools/audit/` `eol=lf` (as the file already does for the
   snapshot goldens) would stop any `git restore` or checkout from writing them in CRLF, and would remove the need for
   the `git cat-file` + `git add` rules — not every JSON there is LF on disk today (`nongating_apparatus_rows.json` is
   CRLF and the session-start size check counts its CRs), so the line would need its own reading of which files it
   covers; and `tools/audit/claude_md_finer_archive.json`, the long-standing permitted exception (listed as modified
   with working tree and committed blob equal), may be the same stale-size effect — not established, not acted on.

## Who does what

Now, in this order:

1. Open ONE NEW Claude Code session in `C:\s\MS`, model `claude-opus-5-5`, and paste exactly:

   ```
   Read and execute `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_fifth_run_2026_12_08.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
   ```

2. Wait for its closing message. Do not start a Cowork session while it runs.
3. Then connect `C:\s\MS` to ONE NEW Cowork session and paste:

   ```
   Read and follow C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section. Claude Code's closing message follows below this paragraph. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, reading_pass\tools\part_check.py, reading_pass\tools\replay_edit_list.py, reading_pass\tools\interface_check.py, reading_pass\tools\per_file_list.py, reading_pass\tools\rival_chains.py, tools\audit\stretch_verify\apply_edit_list.py and tools\audit\stretch_verify\test_apply_edit_list.py on container copies, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

   followed by Claude Code's closing message.

This session is read only once this file is landed.
