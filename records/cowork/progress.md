# Progress — the one current-state file (replaces the numbered handoff entries; overwritten each time)

The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git.

## State (2026-12-09, written by the Cowork sitting that verified the landing run of `76374a32a1` and put the phase's cut)

- **The landing run of 2026-12-09 (second) is verified at the git objects.** Commits `76374a32a1` (the landing),
  `76f3a67d0d` (the regenerated `tools/audit/evidence_pin_membership.json`) and `d1c4378fbf` (the report) each recompute
  to their own hash, in one parent chain from the start commit `ef0440729f`, subjects as the instruction gives them. The
  landing commit changes exactly the four files expected; the regeneration commit that one artifact, whose one moved
  member list is caused by the rulings-log entry of 09:33 the landing added; the report commit the report alone. The six
  files equal their committed blobs on disk (`blobhash.py`). `refs/heads/master` and `refs/remotes/origin/master` both
  read `d1c4378fbf…` (the local refs; GitHub itself was not read).
- **No end-state commit was made, correctly:** `tools/audit/guard_state.json` on disk equals the blob `b9b74ce522…`
  committed at both the start commit and the tip. This is the second run to meet Owed item 15; the standing file says so.
- **The phase's cut is RULED "B"** (rulings log, 2026-12-09, 09:53; surface
  `ratification_surfaces/cowork_measurement_design_granularity_surface_2026_12_09.md`). One measurement-design
  specification file in six chapters, each ratified before the chapters resting on it are derived, in the order:
  1 the ground truth; 2 the common rules of every measurement; 3 chord root, Roman numeral, local key and its mode;
  4 the ceiling of OI-179 (desk simulation on the unit chapters 2 and 3 define, then design); 5 the other published
  facts; 6 the routed inputs, each given its metric and ground truth. The surface's §1 says what each chapter covers.
  No algorithm is changed.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- **This sitting wrote four files to the disk, not yet in git:** this file; the standing file (§4 item 3 and Owed item
  15 brought up to date); the new surface; the rulings log (one entry appended). The landing run lands all four.
- The sitting ran on `claude-opus-5-5`. The surface was checked by a fresh reader (a Sonnet subagent given only the
  surface); its points on coherence and unexplained terms were fixed before delivery, none changing the recommendation.
- Container-side remark: `gitobj.py`, `treediff.py`, `blobout.py` and `blobhash.py` were run with `python3 -I`, with
  read-only searches and comparisons. No device-shell call was made.

## The step in hand and its progress

The measurement-design phase: its standing reads and its cut are ruled; no chapter is written yet. The next act is
chapter 1, the ground truth, by a deriving sitting under the standing-reads ruling "A": it reads the ten ruled grading
conventions (`docs/rules/gate_and_preset_policy.md` lines 175 to 313) and independent sources first (the annotation
standards of the ground-truth corpora, published research, `EMPIRICAL_FINDINGS_LEDGER.md`), writes its statements and
their defense, and only then opens the rest of today's measurement design and compares, each difference a finding for
the user. Its reads beyond that are the standing-reads surface's §1 (the phase definition's §3.5 and §3.8 at lines 326
to 347 and 385 to 394; `docs/score_inventory.md` at the corpora concerned; `cowork_design_doc_template.md` and
`docs/rules/conventions.md`). Literature questions go to Academia first, in its fixed claim format (the retrospective's
§3 item 1). The new specification file's name and form are that sitting's to propose with chapter 1.

## Next

1. **Claude Code, model Sonnet,** runs the standing landing run,
   `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`. Expected landing set: the new surface (added);
   this file, the standing file and the rulings log (each modified). Expected and not a STOP: the end-state guard run
   may again reproduce the committed `guard_state.json`, so that no end-state commit exists (Owed item 15).
2. **Then a new Cowork sitting, model `claude-opus-5-5`:** verifies that landing at the git objects; then judges out
   loud whether chapter 1 fits in its own capacity, and if so derives it (as *The step in hand* says), or else prepares
   chapter 1's Academia questions and hands over. Its first message states the model it runs on; if that is not
   `claude-opus-5-5`, it says so before any work.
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
