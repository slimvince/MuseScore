# Cowork handoff entry 1342 — 2026-11-30 — THE REPAIR INSTRUCTION IS CORRECTED A SECOND TIME, FOR A THIRD RUN THAT GOES ON FROM THE STOPPED STATE; NOT YET CHECKED

**The current entry point.** Entry 1341 is superseded as entry point and stands otherwise. The rules and the plan in
force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`; this sitting added one paragraph to its §6
item 2 and one provenance line, and removed nothing. The user's words, the files staged and the shell use are in the
log beside this entry. **[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]**
means this sitting's inference.

## 1. State

- **Git** [checked at `.git/HEAD`, `.git/refs/heads/master` and `.git/refs/remotes/origin/master`]: `HEAD` is
  `ref: refs/heads/master`; master and origin/master are both at `c445ee9d57df9a09d82a4194a02f206613fb7bef`. The central
  repository itself was not read.
- **`CLAUDE.md`** 162,011 bytes, 1795952985242; **`CLAUDE_ARCHIVE.md`** 34,353 bytes, 1795952985242 [checked at the
  folder listing; equal to entry 1341 §1].
- **Session-start read values** [checked at the folder listing and the staging tool; equal to entry 1341 §1, so nothing
  was read in full]: `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md` 120,603 / 1794081137207;
  `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416.
- **Uncommitted on disk, left by the stopped second run** [checked by computing git blob identities of the staged
  files]: the ten artifacts act 3 rewrote, at the blobs §0A item 5 of the instruction lists; `guard_state.json` at
  `e824dc01…`, `guard_classification.json` at `b5199524…`, `period_stratum_split.json` at `d2c57a3d…`.
- **Changed by this sitting:** the repair instruction (tracked; now modified), and the standing file, both in place;
  new and untracked, this entry and its log.
- **No Claude Code run is in progress.**
- **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **The correction is written** in `records/cc/instructions/cc_instruction_split_staleness_repair_2026_11_30.md` as a
   banner record and a new §0A, with a note at each later place §0A changes. Nothing was deleted, and E1 to E5 are
   unchanged [checked: a line comparison with the file at its start shows additions only].
2. **What the third run does** (§0A): H1 is `c445ee9d…`; act 1 lands entries 1341 to `<N>` with their logs and the two
   tracked modifications (the instruction and the standing file); act 2 is not run again; §1 check 6 is retired; §1
   check 5 expects the ten artifacts at their exact blobs; act 3 writes `period_stratum_split.json` and
   `per_session_reading.json` and only checks the other nine; act 4 commits eleven artifacts and the guard state; act 6
   writes `records/cc/reports/cc_report_split_staleness_repair_third_run_2026_11_30.md`; the `git diff` orders take the
   blob-to-blob form the second run used, because the repository's shell guard refused the working-tree form.
3. **The period tool's expected output** [checked]: its `build` and `render`, run with `python3 -I` over container
   copies of the tool and its three inputs, give a text that differs from the committed artifact at one line only, the
   `sha256` of `specification_document_set.json` (`09f4db3f…` → `bc7cac66…`), with blob
   `872565e4c1b06cd4339e320212883112c3cb716e`. This turns entry 1341 §2 item 5's [reading] into a check at copies; the
   tool itself was not run on the user's machine.
4. **The search entry 1341 §3 asked for** [checked, within its scope: every `.py` file directly under `tools/audit/` and
   `tools/audit/decisions/`; not the older subfolders, not outside `tools/audit/`]: the one reader of
   `period_stratum_split.json` besides the runner and the classification tool is `gen_july_screen.py`, a guard that
   reads only the screen population and the inherited caveat, both unchanged. Every reader of the ten artifacts is a
   guard the second run printed `[PASS]` for, a frozen historical record of the runner (`gen_phase1_finish_line.py`,
   `gen_l2_outgoing_population.py`), the split's own script (NOT RUN), or `gen_recognizer_establishment_sort.py` (in H4).
5. **A further stale artifact the third run would have met** [checked at the tool's source]: `gen_per_session_reading.py`
   counts every `cowork_handoff_entry_*` file and reads the three with the latest add-commits, so act 1's landing of
   entries 1341 to `<N>` makes its artifact stale again; the third run therefore rewrites it after act 1. Its dispatch and
   report populations are only the L3 comparison tabulation's files, so the third run's report commit does not make it
   stale [checked at its prefix constants].
6. **Not established** [reading]: that no guard outside the eleven changes its result after act 1's landing; act 4 item
   1 STOPs on any `[FAIL]` outside H4.
7. **Capacity and degradation, judged out loud:** the work fitted this sitting. One assumption of mine was refuted at the
   source before anything rested on it (that a report commit would change the per-session reading); that is one tell,
   not two. Nothing seen here suggests Opus was insufficient for this work.

## 3. The next step

**The standing file §6 item 2, continued:** a Cowork sitting that did not write this correction checks it at the
objects (the banner record, §0A, every note naming §0A, and the expected blobs against staged copies), records its check
in the banner naming its own handoff entry and `<N>` (normally its own entry number), and only then tells the user to
hand the instruction to Claude Code with the long opening line of 2026-10-26. Regenerating a stale artifact is a
staleness fix under the user's rule of 2026-09-22, so no question for the user arises here [reading].

**Carried, for the user, not acted on** (his standing instruction of 2026-09-26): entries 1335 to 1341 §3 stand. The
five verdicts missing from `gen_guard_classification.py` stay owed, not placed (the standing file §6 item 2).

## 4. Who does what, in this order

1. **THE USER opens ONE NEW Cowork session** in the Project `C:\s\MS`, with the folder `C:\s\MS` connected, and gives
   it exactly this text. Nothing needs attaching.
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_forty_two.md, and check the second correction of the split-staleness repair instruction that its §3 describes. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, and a read-only python3 -I reading staged copies; writing only in the container; nothing else in any shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
2. **Nothing goes to Claude Code yet.** Only the sitting that checks the correction tells the user to hand it over.
3. **This session is read only** once this entry is landed (the user's rule of 2026-10-14).

**If the user overrules any of this or changes the order, the session follows him.**
