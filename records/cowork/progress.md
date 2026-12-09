# Progress — the one current-state file (replaces the numbered handoff entries; overwritten each time)

Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md` (B, 12:00): stage 1
of the working-method redesign is R1 to R3 of `ratification_surfaces/cowork_working_method_redesign_surface_2026_12_08.md`,
then work per sitting is measured on the next real step against 6 to 9 edits per sitting, then R4 to R10. The rules and
the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git.

## State (2026-12-09, written by the twenty-first Cowork sitting of the redesign)

- Current commit `12ac232d9aa78c5499c5c1cbbe01dc0c9c461efc`, `origin/master` the same (both refs read at the staged
  files this sitting; the commit object read by `gitobj.py`).
- **The dispatch for the standing file's Owed item 13 is written and checked:**
  `records/cc/instructions/cc_instruction_redesign_close_2026_12_09.md`. It lands the three files the twentieth sitting
  wrote (the standing file and the rulings log as that sitting left them; this file as rewritten here), establishes the
  two new checks, `tools/audit/size_cap_check.py` (R10) and `tools/audit/upstream_push_disabled_check.py` (R9), lands
  them with the corrected standing landing run, regenerates `tools/audit/evidence_pin_membership.json` against a
  predicted blob, and commits the guard state if the end-state run equals the trial. **Algorithm: none.**
- **One routing decision made and reported, not put as a surface** (R6): both checks run among the first checks of the
  standing landing run (its new check 2a), not in the guard runner. Ground: for the size check the user ruled the landing
  run over the guard runner (R10 "A"); registering a guard would also change `gen_guard_state.py` and need a verdict in
  `gen_guard_classification.py`. If the user wants R9's check in the guard runner instead, that is a later act.
- **Whether a guard state is committed after (d):** `docs/rules/gate_and_preset_policy.md` does not say (read at the
  file: it names neither the guard runner nor `guard_state.json`). The dispatch follows the last practice, act 4 of the
  documentation-fixes part-2 run: committed when the end-state run equals the trial and differs from the base.
- **The standing landing run corrected** (Owed items 12 and 13 (c)): progress.md and the rulings log in its landing set;
  check 2a; its session-start read from this file; act 2 down to its two live guard checks (four were historical, the
  standing file §2 item 8). Its banner records the correction as not yet checked (its §1 check 0).
- **Session-start comparison values**, read this sitting at the device folder listings: `STATUS.md` 12,041;
  `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409. All equal to the last recorded.
- Container-side remark: this sitting ran `gitobj.py` and `blobhash.py` and its own read-only `python3 -I` checks
  (a replay of the filing-convention tool's closing-line test on its own files; `py_compile` on the four new scripts),
  and edited container copies with `python3 -I`. **The two new checks and the test-file maker were not run here**:
  they are not on the opening line's list. Their first run is the dispatch's act 2. No device-shell call was made.

## The step in hand and its progress

Redesign stage 2, R4 to R10: all ruled. Owed item 13 is now one dispatch, ready for Claude Code. When it is landed and
verified, the redesign is done and the measurement-design phase opens (the standing file §4 item 3).

## Next

1. **Claude Code, model Sonnet,** runs `records/cc/instructions/cc_instruction_redesign_close_2026_12_09.md`.
2. **Then a new Cowork sitting, model `claude-opus-5-5`:** verifies that run at the git objects; checks the corrected
   landing run against its banner (its §1 check 0); if both hold, records the redesign as done in the standing file
   (§4 item 2, Owed items 12 and 13) and in this file. Then the measurement-design phase opens, its standing reads put
   to the user as a decision surface first (the standing file §1 item 9).
3. **Carried:** the standing file's §4 and its Owed list.

## Who does what

Now, in this order:

1. Open ONE NEW Claude Code session in `C:\s\MS`, model Sonnet, and paste:

   ```
   Read and execute `records/cc/instructions/cc_instruction_redesign_close_2026_12_09.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
   ```

2. Wait for its closing message. Do not start a Cowork session while it runs.
3. Then connect `C:\s\MS` to ONE NEW Cowork session, model `claude-opus-5-5`, and paste:

   ```
   Read and follow C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section. Make the device-info call first. Allowed in the container on staged copies: read-only searches; tools\audit\stretch_verify\gitobj.py, blobout.py, blobhash.py and treediff.py, run with python3 -I; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

This file is this session's handover. This Cowork session is read only from now on.
