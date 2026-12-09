# Progress — the one current-state file (replaces the numbered handoff entries; overwritten each time)

The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git.

## State (2026-12-09, written by the Cowork sitting that verified the landing run and put the measurement-design phase's standing reads)

- **The landing run of 2026-12-09 is verified at the git objects.** Commits `d322790894` (the landing) and `ef0440729f`
  (the report) each recompute to their own hash, in one parent chain from the start commit `1d0aac6a02`, subjects as the
  instruction gives them. The landing commit changes exactly three files: this file, the standing file and the
  landing-run instruction. The report commit adds only the report. The four landed files equal their committed blobs
  on disk (`blobhash.py`). `refs/heads/master` and `refs/remotes/origin/master` both read `ef0440729f…` (the local
  refs; GitHub itself was not read). Not checked here: the checks' outputs and the path counts, which are Claude Code's
  report, relayed.
- **No end-state commit was made, and that is correct.** The regenerated `tools/audit/guard_state.json` equals the blob
  already committed (`b9b74ce522…`, in the trees of both the start commit and the tip), so there was nothing to commit.
  The landing-run instruction has no branch for this; the standing file's Owed item 15 records the fix.
- **The measurement-design phase's standing reads are RULED "A"** (rulings log, 2026-12-09, 09:33; surface
  `ratification_surfaces/cowork_measurement_design_standing_reads_surface_2026_12_09.md`). The surface's §1 stands. A
  sitting that writes statements of the measurement specification reads the ten ruled grading conventions (lines 175
  to 313 of `docs/rules/gate_and_preset_policy.md`) and independent sources first, and opens the rest of today's
  measurement design only after its own statement is written. No algorithm is changed.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- **This sitting wrote four files to the disk, not yet in git:** this file; the standing file (§4 item 3 brought up to
  date, Owed item 15 added); the new surface; the rulings log (one entry appended). The landing run lands all four.
- The sitting ran on `claude-fable-5-2` and, from 09:27, on `claude-sonnet-5-5`, not on `claude-opus-5-5` as its
  handover named: the handover had named the model in prose and did not make selecting it a step. Every handover now
  does (below).
- Container-side remark: `gitobj.py`, `treediff.py` and `blobhash.py` were run with `python3 -I`, with read-only
  searches and comparisons. No device-shell call was made.

## The step in hand and its progress

The measurement-design phase is open and its standing reads are ruled. The next act in the phase is a decision surface
on how the phase is cut into pieces of work: which specifications the measurement layer gets, in what order, and where
the desk simulation of the ground-truth ceiling measurement (open item OI-179) sits. The standing-reads surface §1
item 10 hands it over; the L3 ratification act's granularity surface
(`ratification_surfaces/cowork_l3_ratification_granularity_surface_2026_11_29.md`) is the model of that kind. The inputs
are under *For the measurement-design phase* in the standing file.

## Next

1. **Claude Code, model Sonnet,** runs the standing landing run,
   `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`. Expected landing set: the new surface (added);
   this file, the standing file and the rulings log (each modified). Expected and not a STOP: the end-state guard run
   may again reproduce the committed `guard_state.json`, so that no end-state commit exists (Owed item 15).
2. **Then a new Cowork sitting, model `claude-opus-5-5`:** verifies that landing at the git objects; then writes the
   phase's granularity surface and puts it to the user (the question in a later turn, one decision per turn). Its first
   message states the model it runs on; if that is not `claude-opus-5-5`, it says so before any work.
3. **Carried:** the standing file's §4 and its Owed list, items 14 and 15 among them.

## Who does what

Now, in this order:

1. Open ONE NEW Claude Code session in `C:\s\MS`. **Choose the model `claude-sonnet-5-5` in the model picker before
   you paste anything.** Then paste:

   ```
   Read and execute `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
   ```

2. Wait for its closing message. Do not start a Cowork session while it runs.
3. Then connect `C:\s\MS` to ONE NEW Cowork session. **Choose the model `claude-opus-5-5` in the model picker before
   you paste anything.** Then paste:

   ```
   Read and follow C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section. Make the device-info call first. Allowed in the container on staged copies: read-only searches; tools\audit\stretch_verify\gitobj.py, blobout.py, blobhash.py and treediff.py, run with python3 -I; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

This file is this session's handover. This Cowork session is read only from now on.
