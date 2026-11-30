# Cowork handoff entry 1340 — 2026-11-30 — THE CORRECTION OF THE SPLIT-STALENESS REPAIR INSTRUCTION IS CHECKED; THE REPAIR GOES TO CLAUDE CODE

**The current entry point.** Entry 1339 is superseded as entry point and stands otherwise. The rules and the plan in
force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`; this sitting added one paragraph to its §6
item 2 and two provenance lines (one of them missing since entry 1339's sitting), and removed nothing. The user's words,
the files staged and the shell use are in the log beside this entry. **[checked]** means read at the object by this
sitting; **[relayed]** means not; **[reading]** means this sitting's inference.

## 1. State

- **Git** [checked at `.git/HEAD`, `.git/refs/heads/master` and `.git/refs/remotes/origin/master`]: `HEAD` is
  `ref: refs/heads/master`; master and origin/master are both at `a7f276bfeaed4a016559d6abc7662f5dd2552ab6`, as the
  local tracking reference says; the central repository itself was not read.
- **`CLAUDE.md`** 162,011 bytes, 1795952985242; **`CLAUDE_ARCHIVE.md`** 34,353 bytes, 1795952985242 [checked at the
  folder listing; equal to entry 1339 §1].
- **Session-start read values** [checked at the folder listing; equal to entry 1339 §1, so nothing was read in full]:
  `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md` 120,603 / 1794081137207;
  `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416.
- **Changed by this sitting:** the repair instruction (its banner's check record only) and the standing file, both in
  place; new and untracked, this entry and its log. Untracked from earlier: entries 1335 to 1339 with their logs, and
  the instruction. The repair's act 1 lands all of them (H3, with `<N>` = 1340).
- **No Claude Code run is in progress.**
- **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **The correction is exactly what it declares** [checked]: the first run pinned the instruction as blob
   `d34763bc…` (its report §1 check 3); read from that loose object and compared with the present file, the only
   differences are the correction's banner record, H1, §1 checks 0, 4, 5 and 6, act 3's before-hash, act 6's report
   path, one line of §5 and the correction provenance, each with its former wording kept. E1 to E5 are unchanged.
2. **H1 holds at the objects** [checked with `gitobj.py`]: commit `a7f276bf…`, parent `c132e659…`; the root trees
   differ at `records` alone, and down that path only by the added first-run report (blob `566cae33…`, equal to the
   working-tree file). So entry 1339 §2 item 2's [relayed] point is now [checked], and every H1 hash in §1 checks 4, 5
   and 6 and in act 3 names the same `tools` blobs as the former hash. The remaining `c132e659` mentions are the
   probe's report commit, H1's parent, or former wordings.
3. **§1 check 6's expected outputs hold** [checked at staged copies whose blob identities equal H1's tree
   `tools/audit` for the three importers and the boot-pack tool]: (a)'s three import lines equal, character for
   character, both the first run's printed output and the files' lines; (b)'s pattern prints exactly lines 30, 173 and
   249 of `gen_l2_withheld_documents.py` (two docstrings, one string), exit 0. That `git grep -E` on the user's machine
   prints the same is [reading].
4. **The reason check 6 rests on holds** [checked]: the importers use only module-level tables and constants and
   `group_title`, which reads the backbone's `groups` table and calls nothing E2 changes; no `getattr`, `importlib`,
   `vars` or `dir` on the module; E2.2 lies in `build_subject` and E2.4 and E2.5 in `build` (lines 9015 to 9219 of the
   tool). Entry 1339 §2 item 1 gave `build` as lines 9015 to 9455, which reaches to `main`; the instruction's own
   wording ("inside `build`") is right, and the entry is left as it stood.
5. **The check record is written in the instruction's banner**, naming entry 1340 and `<N>` = 1340; no other file is
   added to H3 [checked at the landed copy, staged back].
6. **Capacity and degradation, judged out loud:** the check fitted this sitting. No degradation tell appeared.

## 3. The next step

**The standing file §6 item 2, continued:** the user hands the repair to Claude Code; then a Cowork sitting verifies
its four commits at the objects (or its stopped-run report, if it stops); then the applier run goes again.

**Carried, for the user, not acted on** (his standing instruction of 2026-09-26): entries 1335 to 1339 §3 stand. The
five verdicts missing from `gen_guard_classification.py` stay owed, not placed (the standing file §6 item 2).

## 4. Who does what, in this order

1. **THE USER opens ONE NEW Claude Code session** in `C:\s\MS` and gives it exactly this text:
   > Read and execute `records/cc/instructions/cc_instruction_split_staleness_repair_2026_11_30.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
2. **The user waits** until Claude Code ends with *"The repair ends here. Its four commits are pushed. Nothing else was
   done."* or with *"The repair stopped as the report says"*. **No Cowork session writes anything under
   `records/cowork/handoff/` or `records/cowork/rulings/` while it runs** (the standing file §2 item 12).
3. **Then the user opens ONE NEW Cowork session** in the Project `C:\s\MS`, with the folder `C:\s\MS` connected, and
   gives it exactly this text. Nothing needs attaching.
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_forty.md, and verify at the objects the commits of the split-staleness repair run by Claude Code (or its stopped-run report), reading its report in full. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, and a read-only python3 -I reading staged copies; writing only in the container; nothing else in any shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
4. **This session is read only** once this entry is landed (the user's rule of 2026-10-14). Do not give the step 3 text
   to Cowork before Claude Code has finished.

**If the user overrules any of this or changes the order, the session follows him.**
