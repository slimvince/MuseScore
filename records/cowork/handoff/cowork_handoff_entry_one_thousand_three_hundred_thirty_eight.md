# Cowork handoff entry 1338 — 2026-11-30 — THE SPLIT-STALENESS REPAIR STOPPED AT ITS FIRST CHECKS; ITS ONE COMMIT IS VERIFIED, AND THE STOP'S STATED GROUND DOES NOT HOLD AT THE OBJECTS

**The current entry point.** Entry 1337 is superseded as entry point and stands otherwise. The rules and the plan in
force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`; this sitting added one paragraph to its §6
item 2 and a provenance sentence, and removed nothing. The user's words, the files staged and the shell use are in the
log beside this entry. **[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]**
means this sitting's inference.

## 1. State

- **Git** [checked at `.git/HEAD`, `.git/refs/heads/master` and `.git/refs/remotes/origin/master`]: `HEAD` is
  `ref: refs/heads/master`; master and origin/master are both at `a7f276bfeaed4a016559d6abc7662f5dd2552ab6`. That
  origin/master reads this hash is what the local tracking reference says; the central repository itself was not read.
- **`CLAUDE.md`** 162,011 bytes, 1795952985242; **`CLAUDE_ARCHIVE.md`** 34,353 bytes, 1795952985242 [checked at the
  folder listing; equal to entry 1337 §1].
- **Session-start read values** [checked at the folder listings; equal to entry 1337 §1, so nothing was read in full]:
  `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md` 120,603 / 1794081137207;
  `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416.
- **Changed by this sitting:** the standing file in place, and, new and untracked, this entry and its log. Untracked
  from earlier: entries 1335, 1336 and 1337 with their logs, and the repair instruction
  `records/cc/instructions/cc_instruction_split_staleness_repair_2026_11_30.md` (51,151 bytes, blob `d34763bc…`,
  unchanged by the run). The repair's act 1, when it runs, lands all of them.
- **No Claude Code run is in progress.**
- **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **The run made exactly one commit, and it is what the instruction orders for a stop** [checked with `gitobj.py` on
   the staged loose objects, each hash recomputed]: `a7f276bfea…`, parent `c132e659a1…` (the start commit), subject
   `report: the split-staleness repair, stopped as the report says`, which is §4 item 12's subject word for word. Its
   tree differs from the parent's at one path only, followed down `records` → `cc` → `reports`: one entry added,
   `cc_report_split_staleness_repair_2026_11_30.md`, blob `566cae33…`. `records/cc/instructions` is the same tree
   (`a6440f6d…`) before and after, so the instruction was not landed, as the report says. The blob, written out with
   `blobout.py`, is byte-identical to the report on disk (10,435 bytes).
2. **The report was read in full.** Its values that this sitting could reach at the objects hold [checked]: the tip
   before the run (`c132e659a1…`, the commit's parent); the pinned instruction blob `d34763bcb5…` and the standing
   file's blob `ea043605…` (both recomputed here from the staged working-tree files). The other values (the start
   time, the guard baseline, the working-tree listing) were not re-derived [relayed from the report]. The closing
   message relayed in the user's opening line ends with §4 item 12's stopped-run sentences.
3. **Where and why it stopped.** At §1 check 6, before act 1. The check expects that no tool imports
   `tools/audit/gen_derivation_boot_pack.py`, and gives as its reason: *"E2 adds printed lines to that tool's `build`,
   and an importer would carry them."* Three tools import it at the start commit [checked at their blobs in the start
   commit's tree, `tools/audit` = `89d4688f…`]:
   - `gen_l2_outgoing_population.py` (blob `03304019…`), line 88: imports the one name `L2_KEYWORDS`;
   - `gen_l2_withheld_documents.py` (blob `a284ed5a…`), line 69: the whole module, as `pack`;
   - `gen_withheld_family_reading.py` (blob `4e0cffa0…`), line 39: the whole module, as `boot_pack`.
4. **The check's stated reason does not hold for any of the three** [checked by searching the three blobs]: none of
   them calls `build`, `build_subject` or `main` of the module. What they use from it are its tables and constants
   (`VERDICTS`, `CRITERION`, `VERDICT_IN`, `VERDICT_OUT`, `VERDICT_UNPLACED`, `VERDICTS_VOCABULARY`), the helper
   `group_title`, and `L2_KEYWORDS`. The search for the module's `build`, `build_subject` and `main` found them only
   inside docstrings, comments and strings; `gen_l2_withheld_documents.py` states in its own docstring that nothing in it calls `build()`,
   `build_subject()` or `main()`. Of E2's five parts, E2.2 and E2.5 sit inside `build_subject` and `build`; E2.1 adds
   one module-level table (`ARCHIVE_OF`) and two functions, which an import defines but does not run; E2.3 and E2.4
   change a docstring and the manifest's list of STOPs [checked at the instruction's E2 text]. **So the stop was
   correct to fire, the check being written as "any match", and the expectation behind it was wrong at the start
   commit.** That E2 leaves the importers' output unchanged is [reading]: this sitting read their use of the module,
   not the whole of each tool, and did not run them.
5. **A connection, recorded and not acted on:** two of the three importers (`gen_l2_withheld_documents.py`,
   `gen_withheld_family_reading.py`) are among the five live guards entry 1337 §2 item 2 found without a verdict in
   `gen_guard_classification.py` [checked against entry 1337's list].
6. **Capacity and degradation, judged out loud:** the verification fitted this sitting. No degradation tell appeared.

## 3. The next step

**The standing file §6 item 2, continued:** a new Cowork sitting corrects the repair instruction's §1 check 6, and
anything else the correction reaches, from §2 items 3 and 4 above; a sitting that did not write that correction checks
it and tells the user to hand the repair to Claude Code again; then a sitting verifies its commits; then the applier run
goes again. How check 6 is re-stated (for example, that no importer calls `build` or `build_subject`, which is what its
own reason is about) is the writing sitting's derivation from the record, not a question for the user, unless a real
choice remains there [reading].

**Carried, for the user, not acted on** (his standing instruction of 2026-09-26): entries 1335 to 1337 §3 stand. This
sitting adds one: both the writing sitting (entry 1336) and the checking sitting (entry 1337) let a precondition stand
unchecked that one search of the start commit refutes, and the repair run went out on it [reading]. Whether that
says the check stage should test each of a dispatch's stated preconditions at the objects, or says nothing beyond this
case, is his to judge; the plan in force stands unless he says otherwise.

## 4. Who does what, in this order

1. **THE USER opens ONE NEW Cowork session** in the Project `C:\s\MS`, with the folder `C:\s\MS` connected, and gives
   it exactly this text. Nothing needs attaching. **Nothing goes to Claude Code from this entry.**
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_thirty_eight.md, and correct the split-staleness repair instruction from its §2 items 3 and 4. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, and a read-only python3 -I reading staged copies; writing only in the container; nothing else in any shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
2. **That session** corrects the instruction in place, former wordings kept, lands and proves the landing by staging
   back, and writes its handoff entry naming a sitting that did not write the correction to check it. Only the checking
   sitting tells the user to hand the repair to Claude Code (the user's rule of 2026-10-26).
3. **This session is read only** once this entry is landed (the user's rule of 2026-10-14).

**If the user overrules any of this or changes the order, the session follows him.**
