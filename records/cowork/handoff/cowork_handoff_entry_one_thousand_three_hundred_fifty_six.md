# Cowork handoff entry 1356 — 2026-11-30 — ROUTE C'S TWO INSTRUCTIONS ARE CHECKED; THE LANDING RUN GOES TO CLAUDE CODE

**The current entry point.** Entry 1355 stands as written; this entry takes over from it. The rules and the plan in
force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`, changed by this sitting as §2 item 4 says. The
user's words, the files staged and the shell use are in the log beside this entry. **[checked]** means read at the object
by this sitting; **[relayed]** means not; **[reading]** means this sitting's inference.

## 1. State

- **Session-start values** [checked at staging; equal to entry 1355 §1, so none was read in full]: `STATUS.md` 12,041 /
  1795856653795; `DECISIONS.md` 120,603 / 1794081137207; `tools/audit/nongating_apparatus_rows.json` 178,066 /
  1788814584416. `CLAUDE.md` 162,011 / 1795952985242.
- **Git** [checked at `.git/HEAD`, `.git/refs/heads/master` and `.git/refs/remotes/origin/master`]: `HEAD` is
  `ref: refs/heads/master`; master and origin/master are both at `069b5c196d9419ad6b560b09081a37b06a73ad4b`, unchanged
  since entry 1354.
- **The working tree, in the folders the two runs enumerate** [checked: the folder listings against the trees of
  `069b5c19…`, read by `gitobj.py`]: untracked under `records/cowork/handoff/` are entries 1354 and 1355 with their logs,
  and now this entry and its log; under `records/cc/instructions/`, exactly the two route-C instructions and the
  excepted duplicate; under `records/cowork/edit_lists/`, nothing. Tracked modifications were not looked for, apart from
  the standing file, which this sitting changed.
- **Changed by this sitting, in place:** both route-C instructions (their banners only) and the standing file. New and
  untracked: this entry and its log. Each landing proved by staging back and comparing.
- **No Claude Code run is in progress.**
- **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **The tool facts both instructions rest on** [checked at the staged code]: `gen_per_session_reading.py` lists
   `records/cowork/handoff/` from the disk, and a file there with no add-commit raises its STOP, exit 2, in `--check`
   too; `gen_evidence_pin_membership.py` lists the ruling records from the disk; each of the six act-2 tools takes
   `--check`. The applier's usage, its exit codes 0 and 2, its outcome words, its checks C1 to C4 and its *LIMITS* are as
   the lighter instruction states them, and the colon refusal is in its docstring. `changed_paths.py` is the sanctioned
   enumeration. `guard_state.json` has `summary` (run 83, passing 70, failing 13) and an empty
   `the_population` → `unclassified_candidates`, the fields both end-state steps compare.
2. **The two instructions, checked; no correction made** [checked against the lighter-route ruling record, the
   application-approach record's Ruling 1, the reading-list surface §2, and the earlier standing instruction's §1 and
   §3]: the header items are those Ruling 1 (c) names; the four protocol orders and the five-item self-check are carried
   whole; the expected untracked paths, the archived-file exception and the act-2 tools are the earlier instruction's;
   the session-start read is kept as the reading-list surface §2.1 item 3 keeps it. Each banner now records the check in
   one line, and its status word was changed to match, so that a run reading it finds no contradiction.
3. **Three readings and bounds, not corrected** [reading]:
   - **The untracked-handoff STOP.** Ruling 1 (c) lists *"§1 check 5's untracked-file STOP"* among what goes. The lighter
     instruction keeps a STOP on an untracked handoff file (and on another untracked edit list or instruction). Its
     ground is the tool fact in item 1: without it the run would stop at act 2 anyway, after pushing its landing commit.
     The STOP needs no header item, so what the ruling removed it for (header items going stale) stays removed. Entry
     1355 calls this within the ruling; this sitting agrees, and records that the ruling's words read otherwise.
   - **An untracked folder** appears in the enumeration as one record, not one per file (`changed_paths.py`'s own
     docstring). No subfolder exists today under the folders the runs land [checked at the listings]. If one appears, a
     run cannot stage it by name and stops on the conflict, which is safe.
   - **A tracked, modified ruling record or surface** has no route under either instruction: the landing run stops on
     the first and reports the second. Such a correction would be a dispatch of its own.
4. **The standing file's changes, checked, and three of this sitting's own** [checked: the file's blob `7e45b556…` in
   the tree of `069b5c19…`, written out by `blobout.py`, compared with the file on disk; entry 1354 [checked] has that
   tree unchanged since the landing commit `5e535c4049`]: §1, §2, §4 and §5 are unchanged; §3 items 2, 3 and 5 gained
   only sentences, each matching the moved history (the colon refusal and *LIMITS*, entries 1330 and 1331; `rebuild.py`
   removed in `d048d8c540`, entry 1347; no line in the reading file's §15); §6's open items stand in the kept tail.
   Searching the moved text for anything still open found one forward routing not carried: face (f) Ruling 1 sends
   L3-S30's `V6 V65` Defense sentence with audit finding 9 to the coherence review. This sitting added it as a pointer
   under *After the L3 cycle*. It also added one sentence to §3 item 8 saying where the verifier's list departs from the
   reading-list surface §2.4 (the count table not read; `gitobj.py` in place of `treediff.py`), updated item 8's status,
   and moved §6's Next item 1 to the Done line. The replaced status line is not kept beside the change: it is a status,
   not a rule (§1 item 3's reading). The other routings in the moved text are homed elsewhere: the reserved words go to
   the reserved-word cleanup (`OPEN_ITEMS.md` OI-229), and Task 4's item 6 stays with OQ-L3-1 [relayed].
5. **Self-check** (coherence, completeness, correctness, words that claim too much): "exactly" in §1 rests on the
   comparison of names with trees; "no correction" is true of both instructions. Principles touched: #6, #12, #14, #19;
   conforming. No comparison of measured quantities, so #24 does not arise.
6. **Degradation and the model:** no tell seen. Nothing suggests Opus was insufficient.

## 3. The next step

**The landing run** lands entries 1354 to 1356 with their logs, the standing file, the landing-run instruction itself,
and any ruling record or surface not yet in git. No edit list is waiting, so no applier run follows yet. After the
landing run, a new writing sitting verifies it as its first act (the standing file §3 item 8), then takes the standing
file §6's Next item 2: it settles from the record which family's edit list comes next.

**Carried, for the user, not acted on** (his standing instruction of 2026-09-26): entries 1335 to 1355 §3 stand, and §2
item 3's first point above.

## 4. Who does what, in this order

1. **THE USER gives Claude Code exactly this**, in a new Claude Code session in `C:\s\MS`:
   > Read and execute `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
2. **Wait** for Claude Code's closing message. While it runs, do not open a Cowork session that writes, and write nothing
   under `records/cowork/handoff/` or `records/cowork/rulings/` (the standing file §2 item 12). Do not give Claude Code the
   lighter applier-run instruction: no edit list exists for it.
3. **Then THE USER opens ONE NEW Cowork session** in the Project `C:\s\MS`, with the folder `C:\s\MS` connected, and gives
   it exactly this text. Nothing needs attaching.
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_fifty_six.md: verify the landing run at the objects as the standing file's §3 item 8 says, then continue with its §6 Next item 2. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, and a read-only python3 -I reading staged copies; writing only in the container; nothing else in any shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
4. **This session is read only** once this entry is landed (the user's rule of 2026-10-14).

**If the user overrules any of this or changes the order, the session follows him.**
