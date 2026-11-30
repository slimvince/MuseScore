# Cowork handoff entry 1339 — 2026-11-30 — THE SPLIT-STALENESS REPAIR INSTRUCTION IS CORRECTED AT ITS §1 CHECK 6 AND WHAT THE CHECK REACHES; NOT YET CHECKED

**The current entry point.** Entry 1338 is superseded as entry point and stands otherwise. The rules and the plan in
force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`; this sitting added one paragraph to its §6
item 2 and removed nothing. The user's words, the files staged and the shell use are in the log beside this entry.
**[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]** means this sitting's
inference.

## 1. State

- **Git** [checked at `.git/HEAD`, `.git/refs/heads/master` and `.git/refs/remotes/origin/master`]: `HEAD` is
  `ref: refs/heads/master`; master and origin/master are both at `a7f276bfeaed4a016559d6abc7662f5dd2552ab6`, as the
  local tracking reference says; the central repository itself was not read.
- **`CLAUDE.md`** 162,011 bytes, 1795952985242; **`CLAUDE_ARCHIVE.md`** 34,353 bytes, 1795952985242 [checked at the
  folder listing; equal to entry 1338 §1].
- **Session-start read values** [checked at the folder listings; equal to entry 1338 §1, so nothing was read in full]:
  `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md` 120,603 / 1794081137207;
  `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416.
- **Changed by this sitting:** the repair instruction
  `records/cc/instructions/cc_instruction_split_staleness_repair_2026_11_30.md` and the standing file, both in place;
  new and untracked, this entry and its log. Untracked from earlier: entries 1335 to 1338 with their logs, and the
  instruction. The repair's act 1, when it runs, lands all of them.
- **No Claude Code run is in progress.**
- **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **The three importers do not reach what E2 changes** [checked at staged working-tree copies whose git blob
   identities, computed here, equal `03304019…`, `a284ed5a…` and `4e0cffa0…`, the blobs entry 1338 read at the start
   commit]: none calls the module's `build`, `build_subject`, `main` or `withhold_passage`, uses `getattr` on it, or
   reads its docstring; each uses only module-level tables and constants and `group_title`; none names
   `derivation_boot_pack` other than inside the module's name. E2.4's `the_STOPS` list stands inside `build` (lines
   9015 to 9455 of the staged boot-pack tool) [checked]. That the guards over these importers stay green with E2
   applied is [reading]; act 4 item 1 STOPs on any failure outside the thirteen that already failed.
2. **The instruction is corrected in place, each change with its former wording beside it** [checked at the landed
   copy, staged back]:
   - **§1 check 6** is re-stated as two searches, each with an exact expected output: (a) the original search, now
     expecting exit 0 and five lines (the three imports, quoted, and two non-import mentions by path and line, as the
     first run's report printed them); (b) a search of the three importers for `pack.` followed by `build`, `main`,
     `withhold_passage` or `__doc__`, or `getattr(` on the module, expecting exit 0 and exactly three lines, all in
     `gen_l2_withheld_documents.py`, at lines 30, 173 and 249, a docstring, a docstring and a string. Output (b) was
     derived by the same pattern with `grep -E` over the staged copies [checked]; that `git grep -E` on the user's
     machine gives the same lines is [reading].
   - **H1** is the report commit `a7f276bfea…`, the new tip [checked]; the start-commit hash in §1 checks 4, 5 and 6 and
     in act 3 is now H1's. That H1's tree differs from its parent's only at the report is entry 1338 §2 item 1
     [relayed].
   - **§1 check 0** (and the matching line of §5) requires a recorded check of this correction by a sitting other
     than this one, naming its handoff entry and H3's `<N>`; without it, the earlier check record by entry 1337 would
     satisfy check 0.
   - **Act 6's report path** is `records/cc/reports/cc_report_split_staleness_repair_second_run_2026_11_30.md`,
     because the first run's report is committed at the former path.
   - A correction record in the banner and a provenance paragraph at the end. E1 to E5 are unchanged.
3. **Not established, recorded:** whether the committed report under `records/cc/reports/` turns any guard red. The
   probe measured before its own report commit, so this was not measured for any report commit [reading]; act 4 item 1
   would STOP on it.
4. **Capacity and degradation, judged out loud:** the correction fitted this sitting. No degradation tell appeared.

## 3. The next step

**The standing file §6 item 2, continued:** a sitting that did not write this correction checks it, records its check
in the banner naming its handoff entry and H3's `<N>` (its own entry), and tells the user to hand the repair to Claude
Code with the long opening line of 2026-10-26; then a sitting verifies its commits; then the applier run goes again.

**Carried, for the user, not acted on** (his standing instruction of 2026-09-26): entries 1335 to 1338 §3 stand.

## 4. Who does what, in this order

1. **THE USER opens ONE NEW Cowork session** in the Project `C:\s\MS`, with the folder `C:\s\MS` connected, and gives
   it exactly this text. Nothing needs attaching. **Nothing goes to Claude Code from this entry.**
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_thirty_nine.md, and check the correction of the split-staleness repair instruction recorded in its banner. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, and a read-only python3 -I reading staged copies; writing only in the container; nothing else in any shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
2. **That session** checks the correction, records its check in the instruction's banner (with `<N>` its own handoff
   entry), lands and proves the landing by staging back, writes its handoff entry, and only then tells the user to hand
   the repair to Claude Code (the user's rule of 2026-10-26).
3. **This session is read only** once this entry is landed (the user's rule of 2026-10-14).

**If the user overrules any of this or changes the order, the session follows him.**
