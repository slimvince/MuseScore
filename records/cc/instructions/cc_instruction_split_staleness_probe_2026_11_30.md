# CC instruction — A READ-ONLY PROBE: which guards the `CLAUDE.md` split turned red, and what each one prints; land the writing side's files, run every guard in its checking form, report, change nothing else

> **STATUS: WRITTEN 2026-11-30; CHECKED 2026-11-30, as recorded below.** *(Former wording of this status, kept:
> "WRITTEN 2026-11-30, NOT CHECKED.")* Written by the Cowork sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_thirty_two.md`, whose handoff entry is 1333.
> A different Cowork sitting checks this file before any run, records its check here naming its own handoff entry, and
> only that sitting tells the user to hand it to Claude Code (the user's rule of 2026-10-26). Executed by Claude Code
> when the user hands it over (D-252); the Cowork side never runs it. **If any expected result does not appear, stop at
> that step and report it. Do not continue to the next one.**
>
> **CHECKED 2026-11-30 by the Cowork sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_thirty_three.md`, whose handoff entry is
> 1334. That sitting wrote no part of this file. For H3, `<N>` is 1334. No file is added to H3's list.** Checked at the
> objects, on staged copies: H1 at `.git/HEAD`, `.git/refs/heads/master` and `.git/refs/remotes/origin/master`; H2
> at the listing (all three equal); H4 (`guard_state.json`'s working-tree blob `e824dc01…` equals the tip's, and its
> `summary` → `failing_tools` holds the thirteen pairs); `claude_md_finer_archive.json`'s blob `1df4f207…` in the
> tip's tree; the tip's trees of `records/cowork/handoff/`, `records/cowork/rulings/`, `records/cowork/edit_lists/`
> and `records/cc/instructions/` against the device's folders (untracked there: entries 1332 and 1333 with their logs,
> this file and the excepted duplicate; this sitting adds entry 1334 and its log; both edit lists and all 294 files
> in `records/cowork/rulings/` are already tracked); the standing file is a tracked modification (working-tree blob differs
> from the tip's `12d03371…`); and `gen_guard_state.py` at `main` and its `__main__` block, which bear out §2 item 5.
> **Nothing in §0 to §5 was changed. Two notes, for the reader of act 2 and act 3, not changes to any order:**
> (a) **expected at act 2:** `tools/audit/gen_claude_md_split_2026_11_29.py`, landed after the last guard run, carries
> `--check` and is not in the runner's authored list, so the runner will print
> `STOP: derived candidate(s) with no authored invocation: ['tools/audit/gen_claude_md_split_2026_11_29.py']` and exit
> 1 without its summary line; that line is then act 2's last printed line. As §2 item 5 says, it is not a STOP of
> this run. Besides the `[PASS]` and `[FAIL]` lines the runner also prints a first line (`STALE vs the run: …` or
> `the guard state re-derives`), `[NOT RUN]` lines and `[HISTORICAL]` lines; only `[FAIL]` lines feed act 3.
> (b) **act 3 runs each guard from the repository root** (`C:\s\MS`), as the runner itself does (`run_one` passes
> `cwd=ROOT`), so a guard run alone sees the same tree.

## 0. What this file is, and why

**Why it exists.** The first applier run stopped at its act 3 (report
`records/cc/reports/cc_report_applier_run_edit_list_l3_act_first_surface_9_2026_11_30.md`). Cowork entry 1332 §2 item 4
established that the two exit-2 stops come from the `CLAUDE.md` split commit `500e20b16a`, which regenerated no audit
artifact, and not from the landing. Cowork entry 1333 §2 established at the desk that `gen_defense_share.py` needs
three authored parts redone, not one, and that many tools in the guard runner's list mention `CLAUDE.md`. Which of
them the split turned red, and whether each would need a writing run or authored work, cannot be settled at the desk.
**This run measures it, and changes nothing but the files it lands and its own report.** The repair itself is written
by a later Cowork sitting from this run's report (the standing file of ruling 3 of 2026-11-27, §6 item 2).

**What it does.** It lands the writing side's files (act 1); runs the guard runner in its checking form, which writes
nothing (act 2); runs, alone, every guard that fails now and did not fail at the last guard run, and records what each
prints (act 3); proves that nothing in the tree moved (act 4); writes and commits its report (act 5). Every commit is
pushed.

**What it does NOT do.** No writing run of any tool. No artifact regenerated, no tool edited, no `src/` edit, no golden,
no test, nothing under `tools/corpus/` or `tools/robust_stop/`, no measurement of the analysis, no decisions-register
entry and no `D-NNN`, no open-items row, and no recommendation anywhere (not in the report or a commit message). It
ratifies nothing and decides no algorithm. **You do not diagnose causes**: you report exit codes and printed lines.

**The header — the values this run checks against:**
- **H1. Start commit:** `105b1839e826ca927f3b19b0da82845b0ccd34ef` (`.git/refs/heads/master` and
  `.git/refs/remotes/origin/master` both).
- **H2. The session-start values (ruling 2 of 2026-11-27):** `STATUS.md` 12,041 bytes, modification time
  1795856653795; `DECISIONS.md` 120,603 bytes, 1794081137207; `tools/audit/nongating_apparatus_rows.json` 178,066
  bytes, 1788814584416.
- **H3. What act 1 lands** (each path UNTRACKED at the start commit, except the tracked modification named last):
  - the handoff entries 1332 to `<N>` with their logs, where `<N>` is the handoff entry of the Cowork sitting that
    checks this file, named in this banner's check record: for each number from 1332 to `<N>`, the file
    `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_<number in words>.md` and the file of the
    same name with `_log` before `.md` (the number in words as the folder already writes it, for example
    `thirty_two`);
  - this instruction, `records/cc/instructions/cc_instruction_split_staleness_probe_2026_11_30.md`;
  - **the one tracked modification:** `records/cowork/handoff/cowork_rules_and_plan_in_force.md` (no expected value;
    its hash is recorded);
  - any further file the checking sitting adds to this list, in its check record in the banner.

  **Act 1's subject, exactly** (with `<N>` as above):
  `record: handoff entries 1332 to <N> and the split-staleness probe instruction landed`
- **H4. The failing set at the last guard run.** `tools/audit/guard_state.json` at the start commit (the working-tree
  file must equal it, §1 check 4) → `summary` → `failing_tools`: the thirteen tool-and-arguments pairs listed there.
  It was written by the commit `d7b7756b66b6faaa063e503c84adab246610daef` (*close: end-state guard run after the pilot of
  the edit-list applier*), before the split.

**Four orders from `cowork_audit_protocol.md`, carried here because this run does not read that protocol** (the standing
file of ruling 3 of 2026-11-27, §5):
- **(i) The pin:** this file is pinned with `git hash-object -w` (§1 check 3) and proven unmoved before act 1 stages it.
- **(ii) The report's self-check, all five items:** the guiding principles touched and conformance; the conventions
  (American English, no self-invented labels, music-theory words in their musical sense only, every non-musical use
  qualified); every figure and premise cited to its object (D-431); the file-tools rule (D-253); and uncertainty on any
  comparison (#24). §4 item 6.
- **(iii) Figures in the report:** every number in the report is read at its object in this session, with the command
  or tool that produced it named beside it; no value is copied from this file as a result. §4 item 7.
- **(iv) A waiting instruction runs only if its banner records its check as made:** §1 check 0.

**ON ANY STOP: restore nothing that is committed.** Report the STOP, what stands on disk and what is committed. Files in
your scratchpad may stay there.

## 1. First checks — before any other act

Every shell command carries `; echo "exit:$?"` (`CLAUDE.md`, the bash-rules section, Rule 1). A command whose output may
be long is redirected to a file in your session scratchpad, and that file is read with the Read tool (Rule 2).

0. **The banner.** This file's banner must record that a Cowork sitting other than its writer has checked it, naming
   that sitting's handoff entry. If not: STOP and report; do nothing else.
1. **The start time.** `date -Iseconds; echo "exit:$?"`. Record it.
2. **The tip.** Read with the Read tool: `.git/HEAD` must read `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` must both read H1. Anything else: STOP and report what you found.
3. **The pin.** You read this file from the working tree first, so the pin takes its declared-departure route: declare
   in the report that the file was read before it was pinned; then
   `git hash-object -w records/cc/instructions/cc_instruction_split_staleness_probe_2026_11_30.md; echo "exit:$?"`.
   Record the hash.
4. **The guard baseline.** `git rev-parse 105b1839e826ca927f3b19b0da82845b0ccd34ef:tools/audit/guard_state.json; echo "exit:$?"`
   and `git hash-object tools/audit/guard_state.json; echo "exit:$?"` must print the same blob. Record it. Read the
   working-tree file's `summary` with the Read tool (Grep for `"summary"` first to find its line) and record its
   `failing_tools` (H4).
5. **The working tree.** Enumerate it with `tools/audit/changed_paths.py` (the sanctioned tool; the guard refuses
   `git status`). Write its output to your scratchpad and read it there with the file tools. Do not pipe it to another
   command, and do not put a repository path inside a `python -c` string (the guard refuses it).
   - **Untracked paths expected:** exactly the paths H3 lands, plus the paths earlier sessions reported and did not land
     (under `scratch_artifacts/`; `Claude outputs/`; `Codex research inventory/`;
     `docs/research_papers/polyph9-release/`; `docs/research_papers/desktop.ini`; `docs/research_papers/rowe`; the two
     PDFs under `external resarch summary/`; `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`; and
     `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`, which is not
     landed, not touched, and not a STOP). List in the report every untracked path outside those.
   - **A STOP:** any untracked file under `records/cowork/handoff/`, `records/cowork/rulings/`,
     `records/cowork/edit_lists/` or `records/cc/instructions/` that H3 does not name (the duplicate just named
     excepted); or a path H3 names that is not present, not untracked, or (for the tracked modification) not listed as
     modified.
   - **Tracked modifications:** the one H3 names is expected and landed by act 1. `tools/audit/claude_md_finer_archive.json`
     may be listed: `git hash-object` on it must print `1df4f20771b6782cbb965c293db4d445bc7ec892` and
     `git ls-tree 105b1839e826ca927f3b19b0da82845b0ccd34ef -- tools/audit/claude_md_finer_archive.json; echo "exit:$?"`
     must show the same blob; if both hold, it is not a modification. `tools/audit/changed_paths_establishment.json` may
     be listed too: report it, never stage it. **Any other tracked modification under `tools/` or of `CLAUDE.md` or
     `CLAUDE_ARCHIVE.md`: STOP and report.** Any other tracked modification: report it, go on, never stage it.
     **Record the set of tracked modifications this check finds**; acts 1 and 4 compare against it.

## 2. What you read, in this order

1. **This file** — your first tool call, alone (the opening line the user gives you says so).
2. **`CLAUDE.md`** is loaded whole into your context at session start as a project memory file. Do not read it again.
   If your context does NOT show `C:\s\MS\CLAUDE.md` as a loaded memory file, STOP and report.
3. **The session-start read, by size and modification time (ruling 2 of 2026-11-27).** Compare each of the three files
   with H2. A file whose size and modification time both equal H2 is not read. A file where either differs is read in
   full (`DECISIONS.md` in ranges of about 150 lines; of the gating answer, only
   `tools/audit/nongating_apparatus_rows.json` → `★_the_live_gating_answer` → `gating_ids`). Report what you found for
   each. You may read size and modification time with PowerShell `Get-Item`; declare it.
4. **`DEFECT_TYPES.md` whole**, for the self-check (`CLAUDE.md`, its last section).
5. **The guard runner's usage**, given here: `python tools/audit/gen_guard_state.py --check` runs every guard in its
   listed checking form, writes nothing, prints one line per guard (`[PASS]` or `[FAIL]`, the tool and its arguments),
   and exits 1 when its own artifact does not re-derive (expected here: guards' results have moved since the
   artifact was written) or when it prints a line beginning `STOP: derived candidate(s) with no authored invocation`
   (report that line whole; it is not a STOP of this run). Exit 2 from it is a STOP (its own `Stop`). Its code was read
   at `main` and at the `if __name__ == "__main__"` block by the writing side.
6. **Not read:** `cowork_handoff.md` and the protocol's dispatch-protocol section (their rules this run relies on are the
   orders in §0); `BUILD_AND_TEST.md` (nothing is built or tested); the files act 1 lands; the tools' source, except
   where a printed line cannot be reported without it — then say so and name the lines read.

## 3. The acts, in order

**NO FILE IS EDITED OR CREATED IN THE WORKING TREE BEFORE ACT 5**, except files in your session scratchpad.

1. **Land the writing side's files, in a commit of their own:** exactly the paths H3 names, each by name (never
   `git add` on a folder or with a pattern). **Immediately before staging:** run §1 check 2 again, and hash this file
   again, which must equal its §1 check 3 hash. Any check failing: STOP, nothing staged. Subject: H3's, exactly. PUSH;
   verify at `.git/refs/remotes/origin/master` that it equals the new tip. Then `git show --stat <the new tip>; echo "exit:$?"`
   must show exactly H3's paths, each added except the tracked modification, which shows as modified, and nothing
   else. This is **the landing commit**.
2. **The guard runner, checking form only.**
   `python tools/audit/gen_guard_state.py --check > "<your scratchpad>/guard_check.txt" 2>&1; echo "exit:$?"`. Record
   the exit code. Read the output with the Read tool. Record every `[FAIL]` line. Exit 2: STOP.
3. **Each guard that fails now and is not in H4, run alone.** For each `[FAIL]` line of act 2 whose tool and arguments
   are not among H4's thirteen pairs, in the order act 2 printed them, each in its own call:
   `python <tool> <its arguments, exactly as act 2 printed them> > "<your scratchpad>/probe_<n>.txt" 2>&1; echo "exit:$?"`
   (`<n>` its place in that order). Never run a tool without its checking arguments, and never run a writing form.
   Record the exit code, and read the output with the Read tool. For each H4 pair, record only whether act 2 printed it
   `[FAIL]` or `[PASS]`.
4. **Nothing moved.** Run `tools/audit/changed_paths.py` again as §1 check 5. The tracked modifications must be exactly
   the set §1 check 5 recorded less the one act 1 landed, and there must be no untracked path that §1 check 5 did not
   list. **If any path moved:** write `git diff -- <that path>` to your scratchpad, read it, report the path and the
   diff's added and removed line counts, then `git restore <that path>; echo "exit:$?"` and run the enumeration again,
   which must now hold; an untracked path that appeared is reported and left in place. This is not a STOP; the report
   says it. *(The guard runner's list includes `tools/audit/changed_paths.py --establish`, which may rewrite
   `tools/audit/changed_paths_establishment.json`; if it does, that path is handled exactly so.)*
5. **Write and commit the report**, `records/cc/reports/cc_report_split_staleness_probe_2026_11_30.md`, carrying §4.
   Stage it alone, subject exactly `report: the split-staleness probe`. PUSH; verify at
   `.git/refs/remotes/origin/master`; `git show --stat` must show that path alone. This is **the report commit**.

## 4. What the report states, and the same in your closing message to the user

1. §1's results (checks 0 to 5), each value as printed; the pin and its declared departure; the checks repeated
   immediately before staging act 1; §2 item 3's result for each of the three files.
2. The landing commit by its full hash, verified at the object, and `origin/master` at it.
3. Act 2: its exit code; its last printed line; every `[FAIL]` line, in its order; for each H4 pair, `[FAIL]` or
   `[PASS]`.
4. **Act 3, one block per guard run alone:** the tool and its arguments; the exit code; and **every line it printed,
   copied whole**. If a guard printed more than 200 lines, copy its first 100 and its last 100, give the total line
   count as the Read tool shows it, and say so; the scratchpad file is not committed.
5. Act 4's result: the enumeration held, or which path moved, its diff's counts, and the restore's result.
6. **The self-check after the work** (`CLAUDE.md`, its last section, with order (ii) of §0): re-read the report on disk
   and check it against **all five items** and against `DEFECT_TYPES.md`. Say, for each item, what you checked and what
   you found. Any violation found is reported, never silently shipped.
7. **Every value in the report is read at its object in this session, with the command or tool that produced it named
   beside it. No value is copied from this file as a result** (order (iii)).
8. Every departure from this file, declared.
9. A sentence saying that no recommendation is written anywhere: in the report or a commit message.
10. **The time.** The start time from §1 check 1, and `date -Iseconds` taken just before the report is written, with the
    difference.
11. **In the closing message only**, after the report's contents: the report commit by full hash, verified at the
    object, and `origin/master` at it. Then, as its last sentence, exactly: *"The probe ends here. The landing and the
    report are committed and pushed. Nothing else was done."* If the run stopped earlier, write *"The probe stopped as
    the report says"* in place of the second sentence. If the report was not yet written at the stop, write it with what
    was done, commit it alone with the subject `report: the split-staleness probe, stopped as the report says`, and
    push; nothing else is committed.

## 5. Stop conditions, gathered in one place

STOP and report at once, and do nothing further except the report of §4 item 11, when:
- this file's banner does not record the check by another Cowork sitting (§1 check 0);
- any other check in §1 fails, or a tracked modification or an untracked file §1 check 5 names as a STOP appears;
- `CLAUDE.md` is not in your context as a memory file (§2 item 2);
- a check immediately before staging act 1 fails, or act 1's commit shows a path H3 does not name;
- the guard runner exits 2 (act 2);
- a push cannot be verified at `.git/refs/remotes/origin/master`;
- this file seems to conflict with `CLAUDE.md` or with itself on anything not settled here.

**Not a STOP:** the guard runner's exit 1; any guard's exit code in act 3 (that is what is measured); a path moved at
act 4 (reported and restored).

*Provenance: Cowork, 2026-11-30 (Stockholm), the sitting booted on entry 1332, under the standing file §6 item 2 and
the user's rule of 2026-09-22 (staleness is fixed without asking). Its form follows the standing applier-run instruction
(`records/cc/instructions/cc_instruction_applier_run_standing_2026_11_30.md` §0 to §2, §4 and §5), cut to a read-only
run; the guard runner's usage was read at `tools/audit/gen_guard_state.py`, its `main`.*
