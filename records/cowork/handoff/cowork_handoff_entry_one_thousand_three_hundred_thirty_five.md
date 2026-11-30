# Cowork handoff entry 1335 — 2026-11-30 — THE PROBE'S TWO COMMITS ARE VERIFIED AND ITS REPORT IS READ; WHAT EACH RED GUARD NEEDS IS PARTLY ESTABLISHED AT THE DESK; THE REPAIR IS WRITTEN BY THE NEXT SITTING

**The current entry point.** Entry 1334 is superseded as entry point and stands otherwise. The rules and the plan in
force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`; this sitting added one paragraph to its §6
item 2 and a provenance sentence, and removed nothing. The user's words, the files staged and the shell use are in the
log beside this entry. **[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]**
means this sitting's inference.

## 1. State

- **Git** [checked at `.git/HEAD`, `.git/refs/heads/master`, `.git/refs/remotes/origin/master`, and the commit and
  tree objects with `gitobj.py`]: `HEAD` is `ref: refs/heads/master`; master and origin/master are both at
  `c132e659a1e56c5f2a00b182803e8dd269a0c768`.
- **`CLAUDE.md`** 162,011 bytes, 1795952985242; **`CLAUDE_ARCHIVE.md`** 34,353 bytes, 1795952985242 [checked at the
  listing; equal to entry 1334 §1].
- **Session-start read values** [checked at the listing; equal to entry 1334 §1, so nothing was read in full]:
  `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md` 120,603 / 1794081137207;
  `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416.
- **Unamended:** the L3 file, 220,485 bytes, 1795385040971 [checked at the listing].
- **Changed by this sitting:** the standing file, in place; new, untracked: this entry and its log.
- **No Claude Code run is in progress.**
- **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **The landing commit `69d71a3e7f8fca15780923942999de7c4006c8c8` is verified** [checked at the objects]: parent
   `105b1839…`; subject `record: handoff entries 1332 to 1334 and the split-staleness probe instruction landed`. Its
   root tree differs from its parent's only at `records`. Under it, `records/cc/instructions/` gained exactly the
   probe, blob `5aa13bd7…`, which is the pin the report gives; `records/cowork/handoff/` gained exactly entries 1332,
   1333 and 1334 with their logs, and the standing file changed from `12d03371…` to `b0c6f074…`. Eight paths, seven
   added and one modified. The working-tree copies of the standing file, entry 1333, entry 1334 and the probe hash to
   the committed blobs.
2. **The report commit `c132e659a1e56c5f2a00b182803e8dd269a0c768` is verified** [checked at the objects]: parent
   `69d71a3e…`; subject `report: the split-staleness probe`; its root tree differs from the landing's only at
   `records`, and under it only `records/cc/reports/` changed, gaining exactly
   `cc_report_split_staleness_probe_2026_11_30.md`, blob `a221adfd…`, 19,519 bytes.
3. **The report is read in full** [checked, from the committed blob written out with `blobout.py`]. It agrees with
   Claude Code's message in chat. Act 2: exit 1, last line the *"no authored invocation"* line naming
   `tools/audit/gen_claude_md_split_2026_11_29.py`; 23 guards failing, 60 passing; all thirteen earlier failures still
   fail. Act 3, ten guards newly failing, each printing one line: seven print a staleness line and exit 1
   (`decisions/gen_true_half_reach.py`, `decisions/gen_true_half_reach_rows.py`, `gen_specification_document_set.py`,
   `gen_l0_l1_outgoing_population.py`, `gen_evidence_pin_membership.py`, `gen_session_start_read_size.py`,
   `gen_l3_outgoing_population.py`); three exit 2 with their own stop (`gen_defense_share.py`,
   `gen_per_session_reading.py`, `gen_derivation_boot_pack.py`). Act 4: nothing moved. Seven departures, all declared.
   One value outside the report, for the record: `tools/audit/changed_paths_establishment.json` carries modification
   time 1796034112358, inside the run [checked at the listing]; the report says the enumeration did not list it, so
   its content is unchanged [reading: the runner's `--establish` rewrote it with the same bytes].
4. **What the three exit-2 guards need, as far as established at the desk** [checked at the code named; nothing run]:
   - **(a) `gen_per_session_reading.py`** stops because it compares the ordinary read it measures now with the total
     in the committed `tools/audit/session_start_read_size.json` (its `build`, the lines after
     `claude_md = read("CLAUDE.md")`). So **the writing run of `gen_session_start_read_size.py` goes before it.**
     Whether it then stops on something later in its build is not established. Its artifact also counts the three
     handoff entries with the latest add-commits, so it moves whenever a handoff entry is landed [reading, from that
     code].
   - **(b) `gen_derivation_boot_pack.py`** carries eight authored withheld passages of member (2), `CLAUDE.md`: two
     for the subject `harmony-boundary` and six for `l2`. **Five of the eight now have an opening anchor found 0 times
     in `CLAUDE.md` and once in `CLAUDE_ARCHIVE.md`** (the founding instance of the never-work-from-memory rule, twice;
     *"Founding instances of the gap:"*, twice; *"The instance that produced the rule:"*, once); the other three are
     found once in `CLAUDE.md` [checked by a read-only count over the whole of each file, whitespace runs collapsed;
     the count is over the whole file, not over the rendered member]. All five subjects are frozen, but the tool
     builds every subject on purpose so that its own stops still run (its comment above the subject loop in `build`),
     and its `--check` verifies each frozen pack directory against recorded digests and never writes it.
     **Not established:** whether any member renders `CLAUDE_ARCHIVE.md`; whether removing a passage from a frozen
     subject's authored list changes that subject's record in the manifest; and which of two repairs fits the record
     — removing the five passages, or a code change under which a passage whose text has left `CLAUDE.md` for
     `CLAUDE_ARCHIVE.md` counts as withheld by its absence, with its record kept.
   - **(c) `gen_defense_share.py`**: entry 1333 §2 item 2 stands, `CLAUDE.md` being the same blob. Where the three
     authored parts sit: `MARKERS`, `END_ANCHORS` and `KNOWN_MISS`, all near the top; the known miss's check and its
     block in the artifact are in `build`. The artifact's stated bound speaks of *"these three markers"*, so it
     follows the marker table [checked at the code].
5. **The split script is settled from the record as NOT RUN, an applier** [checked at the code; [reading] for the
   settlement], correcting entry 1334 §2 item 2 (a)'s open alternative: its `--check` refuses unless `CLAUDE.md` is
   byte-identical to the blob of `d7b7756b…` (its docstring, step 1), so as a guard it would fail at every later
   tree. The runner already carries an applier as NOT RUN, with no arguments and a reason
   (`tools/audit/reaim_ratification_surface_paths.py`), and `tools/audit/gen_guard_classification.py` STOPs unless
   every tool in the runner's authored list has a verdict there, where that applier's is `NEITHER`. So the repair adds
   one entry to each file.
6. **For the repair's order** [reading]: the authored code changes; then the writing runs, `gen_session_start_read_size.py`
   before `gen_per_session_reading.py`; then the guard runner in its checking form, where the ten should pass and the
   thirteen still fail; then the runner's writing form for `tools/audit/guard_state.json`, and
   `gen_guard_classification.py`'s writing run after it, since it compares its verdicts with that file. Which inputs
   each of the seven staleness guards reads, and so whether any of them moves for a cause outside the commits since
   `d7b7756b…`, is not established; the repair has its writer decide how each writing run's change is reported.
7. **Capacity and degradation, judged out loud:** writing the repair with exact edits would need further reading in
   `gen_derivation_boot_pack.py` (688,954 bytes) and exact edits in three tools, more than this sitting can do safely
   after the verification. **It stops at this verified stop** (the standing file §2 item 5). No degradation tell
   appeared. One slip was caught at its own output before anything was written: a first count of the moved passages
   gave four; the printed counts give five.

## 3. The next step

**The standing file §6 item 2, continued:** a new Cowork sitting writes the repair as a separate one-off Claude Code
run, from the probe's report, entry 1333 §2 and §2 above, settling first from the record the open points of item 4 (b);
a sitting that did not write it checks it; the repair runs; then the applier run goes again, its header changed as
entry 1333 §2 item 6 says.

**Carried, for the user, not acted on** (his standing instruction of 2026-09-26, to say so unprompted): entry 1333 §3's
suspicion that the correction apparatus has become costly here now has the probe's evidence. One documentation split
turned ten guards red, three of them needing authored code changes. And by the operational test of his ruling of
2026-08-04 (R4, quoted at the top of `gen_guard_classification.py`: *"can this check pass forever while the tree moves
on correctly, or must it eventually fail BECAUSE the tree moved on?"*), at least four of the ten look like the second
kind: `gen_defense_share.py` sized the split, which is now done; every subject `gen_derivation_boot_pack.py` builds is
frozen; and `gen_session_start_read_size.py` and `gen_per_session_reading.py` move whenever `CLAUDE.md` or a handoff
entry moves [reading]. Moving a guard to the historical class has so far been the user's ruling each time. This is a
suspicion with its evidence, not a proposal; the plan in force (repair the tools) stands unless he says otherwise.

## 4. Who does what, in this order

1. **Nothing goes to Claude Code now.** No dispatch is written.
2. **THE USER opens ONE NEW Cowork session** in the Project `C:\s\MS`, with the folder `C:\s\MS` connected, and gives it
   exactly this text. Nothing needs attaching.
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_thirty_five.md. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, and a read-only python3 -I reading staged copies; writing only in the container; nothing else in any shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
3. **That session** writes the repair (step 3 above), not checked, lands it with its own handoff entry and log, and
   hands over to a sitting that checks it. Only the checking sitting tells the user to hand it to Claude Code. The
   repair's first act lands the untracked writing-side files: entries 1335 onward with their logs, the repair itself,
   and the standing file's modification.
4. **This session is read only** once this entry is landed (the user's rule of 2026-10-14).

**If the user overrules any of this or changes the order, the session follows him.**
