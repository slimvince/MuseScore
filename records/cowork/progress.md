# Progress — the one current-state file (replaces the numbered handoff entries; overwritten each time)

The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git.

## State (2026-12-09, written by the Cowork sitting that verified the redesign's mechanical close)

- **The working-method redesign is done.** Claude Code's run of
  `records/cc/instructions/cc_instruction_redesign_close_2026_12_09.md` was verified at the git objects: commits
  `ffb495d744` (Z1), `e8b432f003` (Z2), `6ca092e9fc` (Z3), `6ca1896e17` (Z4) and the report `1d0aac6a02`, each hash
  recomputed by `gitobj.py`, a single parent chain from the start commit `12ac232d9a`, subjects as the dispatch gives
  them. Each commit's tree changes exactly the paths the dispatch names, with every predicted blob (`treediff.py`).
  The regenerated `tools/audit/evidence_pin_membership.json` differs from its base at the three predicted places; the
  committed guard state differs from its base at one line, the evidence-pin check's *"ruling records read 341"* →
  *"342"*. The files on disk equal their committed blobs (`blobhash.py`). `refs/heads/master` and
  `refs/remotes/origin/master` both read `1d0aac6a02846e084cab31508fe8bd850b1f39d8` (the local refs; GitHub itself
  was not read). Not checked here: the checks' outputs on the test copies, the untracked count and the trial run,
  which are Claude Code's report, relayed.
- **The corrected standing landing run is checked** against its banner (its §1 check 0): its banner now records the
  check. It is ready to run.
- **Two findings of the run's report**, both confirmed at the files, are the standing file's Owed item 14, for the next
  Claude Code run that edits a tool: the push-address check misses a `pushurl` written on the section-header line (a
  false pass is possible; the repository's own configuration is unaffected), and two new bare uses of reserved words.
- The run was made on `claude-opus-5-5` (the report's banner and the commit trailers), not on Sonnet as the handover
  named. Nothing in the run depends on that.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- This sitting wrote three files to the disk, not yet in git: this file, the standing file (§1 items 25 and 26; §4
  items 2 and 3; Owed items 10, 12, 13, 14) and the landing run's banner. The standing landing run lands all three.
- Container-side remark: this sitting ran `gitobj.py`, `treediff.py`, `blobhash.py` and `blobout.py` with
  `python3 -I`, read-only searches and comparisons, and edited container copies with `python3 -I`. No device-shell
  call was made.

## The step in hand and its progress

The measurement-design phase opens (the standing file §4 item 3). Its first act is a decision surface on its standing
reads, put to the user before any of its work starts (the standing file §1 item 9; the full form, since the user named
this kind of surface in ruling 5 of 2026-11-27). This sitting did not start it: the surface is a new kind of work that
needs its own reading (the retrospective's §6 and the inputs under *For the measurement-design phase*), and is better
done from a fresh start than at the end of a verification sitting.

## Next

1. **Claude Code, model Sonnet,** runs the standing landing run,
   `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`. Expected landing set: this file, the standing
   file and the landing run itself, all three modified.
2. **Then a new Cowork sitting, model `claude-opus-5-5`:** verifies that landing at the git objects; then writes the
   measurement-design phase's standing-reads surface and puts it to the user (the question in a later turn, one
   decision per turn).
3. **Carried:** the standing file's §4 and its Owed list, Owed item 14 among them.

## Who does what

Now, in this order:

1. Open ONE NEW Claude Code session in `C:\s\MS`, model Sonnet, and paste:

   ```
   Read and execute `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
   ```

2. Wait for its closing message. Do not start a Cowork session while it runs.
3. Then connect `C:\s\MS` to ONE NEW Cowork session, model `claude-opus-5-5`, and paste:

   ```
   Read and follow C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section. Make the device-info call first. Allowed in the container on staged copies: read-only searches; tools\audit\stretch_verify\gitobj.py, blobout.py, blobhash.py and treediff.py, run with python3 -I; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

This file is this session's handover. This Cowork session is read only from now on.
