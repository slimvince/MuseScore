# Cowork handoff entry 1334 — 2026-11-30 — THE SPLIT-STALENESS PROBE IS CHECKED; NOTHING IN ITS ORDERS CHANGED; IT GOES TO CLAUDE CODE

**The current entry point.** Entry 1333 is superseded as entry point and stands otherwise. The rules and the plan in
force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`; this sitting added one paragraph to its §6
item 2 and a provenance sentence, and removed nothing. The user's words, the files staged and the shell use are in the
log beside this entry. **[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]**
means this sitting's inference.

## 1. State

- **Git** [checked at `.git/HEAD`, `.git/refs/heads/master`, `.git/refs/remotes/origin/master` and the commit object
  with `gitobj.py`]: tip `105b1839e826ca927f3b19b0da82845b0ccd34ef`, root tree `bfc6144a…`, parent `7184dbed…`.
- **`CLAUDE.md`** 162,011 bytes, 1795952985242; **`CLAUDE_ARCHIVE.md`** 34,353 bytes, 1795952985242 [checked at the
  listing; equal to entry 1333 §1].
- **Session-start read values** [checked at the listing; equal to entry 1333 §1, so nothing was read in full]:
  `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md` 120,603 / 1794081137207;
  `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416.
- **Unamended:** the L3 file, 220,485 bytes, 1795385040971 [checked at the listing].
- **Changed by this sitting:** the probe's banner (check record) and the standing file, both in place; new, untracked:
  this entry and its log. Untracked writing-side files now: entries 1332 to 1334 with their logs, the probe, and the
  excepted duplicate instruction [checked against the tip's trees, before this sitting's own files were added].
- **No Claude Code run is in progress.**
- **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **The probe `records/cc/instructions/cc_instruction_split_staleness_probe_2026_11_30.md` is checked** [checked; the
   objects are named in its banner]: H1, H2 and H4 hold at their objects; the tip's trees of the four writing-side
   folders against the device's folders give exactly H3's untracked set with `<N>` = 1334 (both edit lists and all 294
   ruling records are tracked, so no file is added to H3); the standing file is a tracked modification;
   `claude_md_finer_archive.json`'s blob is as §1 check 5 says; and `gen_guard_state.py` at `main` bears out §2 item 5
   (`--check` writes nothing; exit 1 on drift or on its unclassified-candidate line; exit 2 on its own Stop). The
   known-untracked list in §1 check 5 equals what the first applier run found. **No order was changed.** The status
   line was corrected from *"NOT CHECKED"*, its former wording kept.
2. **Two notes added to the banner, not changes to orders** [checked at the code]:
   (a) `tools/audit/gen_claude_md_split_2026_11_29.py`, landed by `32579802…` after the last guard run, carries
   `--check` and is not in the runner's authored list, so act 2 will end with the runner's *"STOP: derived candidate(s)
   with no authored invocation"* line naming it, exit 1, and no summary line. The probe already treats that line as
   reportable, not a stop. **For the repair** [reading]: the runner's list must also gain an entry for that script, or
   the script be classed otherwise; this is one more authored item beside those of entry 1333 §2 item 2.
   (b) act 3 runs each guard from the repository root, as `run_one` does (`cwd=ROOT`).
3. **Timing** [checked at the pilot run's report]: the pilot ran the same runner form in a run of about nine minutes,
   so no timeout clause is owed.
4. **Capacity and degradation, judged out loud:** no degradation tell appeared. One mechanical slip (comparing tree
   hashes for names) was caught at its own output and redone; and one over-wide banner sentence (the rulings folder,
   compared at first only for 2026-11-30) was verified for the whole folder before landing rather than narrowed.

## 3. The next step

**The standing file §6 item 2, continued:** the user hands the probe to Claude Code; a Cowork sitting verifies the
probe's two commits at the objects, reads its report in full, and from it together with entry 1333 §2 and §2 item 2
(a) above writes the repair as a separate one-off run; a sitting that did not write the repair checks it; the repair
runs; then the applier run goes again.

**Carried, for the user, not acted on:** as entry 1333 §3, unchanged.

## 4. Who does what, in this order

1. **THE USER hands the probe to Claude Code** in a new Claude Code session in `C:\s\MS`, with exactly this text:
   > Read and execute `C:\s\MS\records\cc\instructions\cc_instruction_split_staleness_probe_2026_11_30.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
2. **While it runs, nothing is written** under `records/cowork/handoff/` or `records/cowork/rulings/` (the standing
   file §2 item 12). Do not open a new Cowork session until Claude Code has finished and pushed.
3. **When Claude Code has finished, THE USER opens ONE NEW Cowork session** in the Project `C:\s\MS`, with the folder
   `C:\s\MS` connected, and gives it exactly this text. Nothing needs attaching.
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_thirty_four.md. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, and a read-only python3 -I reading staged copies; writing only in the container; nothing else in any shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
4. **That session** verifies the probe's landing and report commits at the objects, reads the report in full, and
   writes the repair (step 3 above). The probe's landing commit lands this entry and its log.
5. **This session is read only** once this entry is landed (the user's rule of 2026-10-14).

**If the user overrules any of this or changes the order, the session follows him.**
