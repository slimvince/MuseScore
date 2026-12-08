# Progress — the one current-state file (replaces the numbered handoff entries; overwritten each time)

Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md` (B, 12:00): stage 1
of the working-method redesign is R1 to R3 of `ratification_surfaces/cowork_working_method_redesign_surface_2026_12_08.md`,
then work per sitting is measured on the next real step against 6 to 9 edits per sitting, then R4 to R10. The rules and
the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git.

## State (2026-12-08, written by the nineteenth Cowork sitting of the redesign)

- Current commit `11375e9300f998adcb8ce4840329cca2029d194f`, `origin/master` the same (both refs read at the staged
  files this sitting).
- **Session-start comparison values**, read at the device folder listings this sitting, equal to the last recorded:
  `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- **R6 and R8 in place as written rules** (the standing file §1 items 22 and 23), each judged first for whether a real
  choice remains for the user. Neither does: both were adopted with the redesign surface under Ruling 1 "B", and the
  record answers what each needs (R6 is the decision-surface order's own step 2, `docs/rules/conventions.md` lines 311
  to 316; R8's Sol 6.2 rests on the user's words of 2026-12-03). R8's "or" between Sonnet and Codex is a choice made
  per batch, not a ruling owed. One point R6 does not settle is recorded as unsettled at item 22 (the form of a surface
  for a real choice that changes no algorithm and that the user has not named); until he rules, the full form is used.
  `docs/rules/conventions.md` is not changed.
- **R7, R9 and R10 each leave a real choice**, so the dispatch written this sitting lands the files only:
  - R7: the surface names no script to build. The blob and edit-list checks already run by script
    (`tools/audit/stretch_verify/`); a convention check over whole files is the retrospective's P-4, held until the
    redesign is done (the standing file §1 item 20). Which checks get a script, if any, is the choice. R7's written part
    (a judgment check by a fresh subagent or session given only the artifact and the question; the labels [checked],
    [relayed], [reading] kept only on claims that carry a decision) leaves no choice and can go in with the rest.
  - R9: which of the three named rules become hooks, and in what form. The working-tree read rule is already a hook for
    Claude Code (`.claude/settings.json` runs `tools/audit/shell_read_guard.py` before every Bash or PowerShell call,
    "file-tools rule (D-253)"). The upstream-push ban and the exit-code rule have none; a hook for the exit-code rule
    either blocks or warns, and a new or widened hook is a tool to be established before it carries load (#19).
  - R10: the surface sets no size for the progress file, and does not say whether the check runs inside the guard
    runner (one more run, so the guard state moves) or stands alone.
- **The dispatch** `records/cc/instructions/cc_instruction_redesign_r6_r8_landing_2026_12_08.md` lands this file, the
  standing file, the rulings log and itself, then runs the guard runner once as an observation (the rulings log is a
  new file under `records/cowork/rulings/`, which ruling-record readers may count) and restores the guard state; it
  commits no guard state. Checked by this sitting at the blobs it names.
- Container-side remark: this sitting ran `blobhash.py` and its own read-only `python3 -I` checks in the container, and
  edited container copies of the files it commits. **One slip, recorded and classed:** one device-shell call (a no-op
  `echo`) was made against the opening line's bar; the permission system refused it and nothing ran on the device. A
  rule slip of this sitting's own, not one of the seven degradation tells. Nothing on the device was touched except
  the files committed through the commit tool.

## The step in hand and its progress

Redesign stage 2, R4 to R10. R4 is in place, R5 is ruled, R6 and R8 are in place. R7, R9 and R10 are left, each with
a real choice. This sitting: two standing-file rules written, one dispatch written and checked.

## Next

1. **Claude Code, Sonnet:** runs the dispatch named above (the handover gives the exact line).
2. **Then a new Cowork sitting, model `claude-opus-5-5`:** verifies that run at the git objects (each landed file
   equal to the blob the dispatch names; the guard observation read from the report); then writes one decision surface
   for R7, R9 and R10 with R6's unsettled point (the choices listed under State above), delivered as text, the questions
   put one per turn afterwards. After the rulings, it writes the Claude Code dispatch for whatever is mechanical.
3. **Carried:** the standing file's §4 and its Owed list. Owed item 1 (P-1) was not re-checked by this sitting.

## Who does what

Now, in this order:

1. Start ONE Claude Code session, model Sonnet, in `C:\s\MS`, and paste:

   ```
   Read and execute `records/cc/instructions/cc_instruction_redesign_r6_r8_landing_2026_12_08.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
   ```

2. Wait for its closing message. Do not start a Cowork session while it runs.
3. Then connect `C:\s\MS` to ONE NEW Cowork session, model `claude-opus-5-5`, and paste:

   ```
   Read and follow C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, reading_pass\tools\part_check.py, reading_pass\tools\replay_edit_list.py, reading_pass\tools\interface_check.py, reading_pass\tools\per_file_list.py, reading_pass\tools\rival_chains.py, tools\audit\stretch_verify\apply_edit_list.py and tools\audit\stretch_verify\test_apply_edit_list.py on container copies, and gitobj.py, blobout.py and blobhash.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

This file is this session's handover. This Cowork session is read only from now on.
