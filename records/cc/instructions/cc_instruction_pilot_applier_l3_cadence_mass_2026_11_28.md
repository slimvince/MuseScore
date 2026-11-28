# CC dispatch — THE PILOT of the new way of applying rulings: write the edit-list applier, apply the L3 cadence-mass edit list to the L3 application's start commit, compare the result with what the L3 application produced at the same places, and report; nothing ratified

> **STATUS: WRITTEN 2026-11-28, NOT CHECKED.** Written by the Cowork sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_ninety_one.md`, whose handoff entry is 1292
> (`records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_ninety_two.md`). A different Cowork sitting
> checks this file before it goes to Claude Code, and records its check here, naming its own handoff entry. Executed by
> Claude Code when the user hands it over (D-252); the Cowork side never runs it. **If any expected result does not
> appear, stop at that step and report it. Do not continue to the next one.**
>
> **CHECKED 2026-11-29** by the Cowork sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_ninety_two.md`, whose handoff entry is
> **1293** (`records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_ninety_three.md`). That sitting
> did not write this file. Nothing above is replaced. It checked the file for coherence, completeness, correctness and
> words that claim too much, each fact at its object:
> - The commits `9987d3c9…`, `402ed789…` and `e855ff2a…`, with their trees and subjects, and the blobs `c01793f9…` and
>   `48e24b2f…`, were read by `gitobj.py` and `blobout.py`, each hash recomputed. `b5274c2c…` is loose and its size
>   equals the working-tree file's.
> - The line counts, the line feeds and the six separate places of the folder diff hold at the start-commit texts.
> Corrected, each with its former wording kept at its place (#12): §1 check 5 (one claim narrowed); §3 C2 (it would have
> refused every correct edit); §4 act 5 (where the created file ends); §4 act 8 (a2) and (b) (they could have left out
> continuation lines); §4 act 9 (one paragraph added to the README text). The `rebuild.py` transition (§0) was put to
> the user and ratified (§0, Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_29_rebuild_transition_sitting.md`).
> That record is added to §4 act 1's landing list.
> *(This paragraph replaced the checking sitting's own in-progress note, which said the check was not finished and
> that the file must not be run.)*

## 0. What this file is

**The rulings it carries out.** Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_28_application_approach_sitting.md`
(the user's word *"1"*) decided how rulings are applied to the specifications from now on: each family ruling's record
carries an **edit list** (per edit: the file, the exact current text, found once, the new text, and the ruling it comes
from); **one applier tool** makes the edits; and the applier is **established by a pilot before anything rests on it
(#19)**. Ruling 2 of that record (the user's word *"A"*) puts the pilot before the L3 ratification act. Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_11_28_pilot_edit_list_source_sitting.md` (the user's word *"B"*) fixed
where the pilot's words come from. **This file is that pilot.**

**What the pilot is, in this file.**
1. You write the applier: `tools/audit/stretch_verify/apply_edit_list.py`, to the contract in §3.
2. You prepare, in your session scratchpad, the two files the edit list applies to, as they stood at the L3
   application's declared start commit `e855ff2a38883bc453b3f1c83cb20b9fd89cda05` (§4 act 5).
3. You run the applier's negative tests (§4 act 6), then apply the edit list
   `records/cowork/edit_lists/edit_list_pilot_l3_cadence_mass_2026_11_28.md` (§4 act 7). It holds six edits, all from
   Ruling 1 of the L3 cadence-mass record (`records/cowork/rulings/cowork_rulings_2026_11_03_l3_cadence_mass_sitting.md`),
   the family the L3 application placed under its ledger entry §L.7.
4. You compare the result with what the L3 application produced at the same places, at two commits of that application
   (§4 act 8), and report every difference exactly as found.
5. You commit the applier, the report and the end-state guard run, each pushed (§4 acts 9 to 11).

**What the comparison is for.** The pilot-source ruling expects the applier's result to equal what the L3 application
produced at the same places, byte for byte, and treats any difference as a fault in one of the two ways of applying the
edits. The edit list's own §4 declares seven choices of rendering its writer made where the L3 application's forms did
not fix the text. A difference of one of those kinds is a difference of rendering in the edit list, not a fault of the
applier. **You do not decide which a difference is.** You report each difference verbatim, both texts, and say which
declared item (if any) describes it in the edit list's own words. The Cowork side and the user judge.

**What this file does NOT do.** It ratifies nothing and decides no algorithm. The currently decided L3 method stands as
ruled: `FRAMEWORK.md` §5's L3 block, with cadence cues at L1 and cadence type at L3, as amended by the 55 L3 family
ruling records of 2026-11-02 to 2026-11-08, written into `cowork_derived_specification_l3_2026_11_08.md`, not yet
ratified. **No tracked specification, reading file or governing document is edited**: the edit list is applied only to
copies in your scratchpad. No `src/` edit, no golden, no test, nothing under `tools/corpus/` or `tools/robust_stop/`, no
measurement of the analysis, no decisions-register entry and no `D-NNN`, no open-items row, no recommendation anywhere
(not in the tool, the README, the report or a commit message).

**`rebuild.py` stays.** Ruling 1 (b) says the applier *"absorbs `tools/audit/stretch_verify/rebuild.py` rather than
standing beside it (#6)"*. The applier is not established until a Cowork sitting has verified this pilot, so retiring
`rebuild.py` now would replace an established tool with an unestablished one. This file therefore makes the absorption
a **declared, bounded transition (#23)**: `rebuild.py` is not touched, and the README states that it is removed in the
first applier run after the applier is established (§4 act 9, the README text). Do not edit, move or delete `rebuild.py`.
*(★ The user ratified this transition in advance, as #23 requires: Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_11_29_rebuild_transition_sitting.md`, his word "A". Added by the checking
sitting, booted on entry 1292.)*

**Two things the plan named are left out of this file, declared.** Both are the Cowork side's to write after a Cowork
sitting has verified this pilot. Each rests on what the pilot establishes, so writing it now would rest on a tool not
yet established (#19).
- **The standing applier-run instruction** (the reading-list surface §2.2): the one fixed instruction that every later
  applier run is handed. It must give the applier's usage as established. It lands with the first later applier run
  and is established by that run.
- **The final form of an edit list's header.** The applier reads no header (§3, F5), so the header only serves that
  run's first checks. Its final form is fixed with the standing instruction. The pilot's edit list keeps its
  provisional header unchanged.

**ON ANY STOP: restore nothing that is committed.** Report the STOP, what stands on disk and what is committed. Files in
your scratchpad may stay there.

## 1. First checks — before any other act

Every shell command carries `; echo "exit:$?"` (`CLAUDE.md`, the bash-rules section, Rule 1). A command whose output
may be long is redirected to a file in your session scratchpad, and that file is read with the Read tool (the same
section, Rule 2).

0. **This file's banner.** If the banner above does not record that a Cowork sitting other than its writer has checked
   this file, naming that sitting's handoff entry, STOP and report; do nothing else (the parked-instruction rule of
   `cowork_audit_protocol.md`, carried here as an order).
1. **The start time.** `date -Iseconds; echo "exit:$?"`. Record it as the run's start time (§5 item 9).
2. **The tip.** Read with the Read tool: `.git/HEAD` must read `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` must both read `249fa4da9bb4b2158b8cc3f2d39e04019a28b909`. Anything else: STOP and
   report what you found. Do not try to find out what moved it.
3. **This instruction's own identity, and its pin.** You read this file from the working tree first, so the pin
   (`cowork_audit_protocol.md`, the standing clause P-2) takes its declared-departure route: declare in the report that
   the file was read before it was pinned; then
   `git hash-object -w records/cc/instructions/cc_instruction_pilot_applier_l3_cadence_mass_2026_11_28.md; echo "exit:$?"`.
   Record the hash. There is no expected value. §4 act 1 proves the file unmoved against this hash before staging.
4. **The objects the pilot reads, each checked at git.** Each command in its own call:
   - `git cat-file -t e855ff2a38883bc453b3f1c83cb20b9fd89cda05; echo "exit:$?"` must print `commit`.
   - `git rev-parse e855ff2a38883bc453b3f1c83cb20b9fd89cda05:cowork_blind_derivation_l3_2026_10_17.md; echo "exit:$?"`
     must print `c01793f98c51e0267fb0dc7487613ac477cc1fbb`.
   - `git rev-parse e855ff2a38883bc453b3f1c83cb20b9fd89cda05:ratification_surfaces/cowork_comparison_l3_reading.md; echo "exit:$?"`
     must print `48e24b2f82f76c57cfd5cd14b86780c567db0f70`.
   - `git cat-file -e e855ff2a38883bc453b3f1c83cb20b9fd89cda05:cowork_derived_specification_l3_2026_11_08.md; echo "exit:$?"`
     must give a **non-zero** exit: the successor does not exist at the start commit.
   - `git log -1 --format="%H%n%T%n%s" 9987d3c91ad80a59743759dc24e6b87ed098c5c7; echo "exit:$?"` must print that hash,
     then the tree `4290db8ba86cc436eaf22011e23d27843d92adbc`, then a subject beginning
     `application L3, Task 1 stretch 1 of 4 (§L.1 to §L.15):`. This is **the successor comparison commit**.
   - `git log -1 --format="%H%n%T%n%s" 402ed789f5caba5de5ca64798b7ecf3d9c599212; echo "exit:$?"` must print that hash,
     then the tree `d7e65e4f512f269cf3242b8e8a57f5ea259ba3c2`, then a subject beginning
     `application L3, Task 3 stretch 2 (§L.5 to §L.12):`. This is **the reading-file comparison commit**.
   - `git merge-base --is-ancestor e855ff2a38883bc453b3f1c83cb20b9fd89cda05 9987d3c91ad80a59743759dc24e6b87ed098c5c7; echo "exit:$?"`
     and the same with `402ed789f5caba5de5ca64798b7ecf3d9c599212` in place of the second hash: each must give exit 0.
   Anything else: STOP and report.
5. **The working tree.** Enumerate it with `tools/audit/changed_paths.py` (the sanctioned tool; the guard refuses
   `git status`). Write its output to your session scratchpad and read it there with the file tools. Do not pipe it to
   another command, and do not put a repository path inside a `python -c` string (the guard refuses it).
   - **Untracked paths expected: exactly the paths §4 act 1 lands**, plus the paths earlier sessions reported and did
     not land (under `scratch_artifacts/`; `Claude outputs/`; `Codex research inventory/`;
     `docs/research_papers/polyph9-release/`; `docs/research_papers/desktop.ini`; `docs/research_papers/rowe`; the two
     PDFs under `external resarch summary/`; `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`; and
     `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`, which is not
     landed, not touched, and not a STOP). List in the report every untracked path outside those.
   - **A STOP: any untracked file under `records/cowork/handoff/`, `records/cowork/rulings/` or
     `records/cowork/edit_lists/` that §4 act 1 does not name.**
   - **Tracked modifications:** `tools/audit/claude_md_finer_archive.json` may be listed; earlier sessions found that it
     differs from the tip only in line endings. Prove it: `git hash-object` on it must print
     `1df4f20771b6782cbb965c293db4d445bc7ec892`, and
     `git ls-tree 249fa4da9bb4b2158b8cc3f2d39e04019a28b909 -- tools/audit/claude_md_finer_archive.json` must show the
     same blob. If both hold, it is not a modification and is not landed. *(★ Narrowed by the checking sitting, booted
     on entry 1292: the line-endings claim is relayed from earlier sessions, not checked here. Former wording, kept
     (#12): "it differs from the tip only in line endings. Prove it:")* `tools/audit/changed_paths_establishment.json`
     may be listed too: report and grade it, go on, never stage it. **Any tracked modification of a file this session
     reads or writes: STOP and report.** Any other tracked modification is movement no act of this session caused: report
     and grade it, and go on; it is never staged (the standing clause P-3 of `cowork_audit_protocol.md`, carried here as
     an order). **Record the set of tracked modifications this check finds**; act 2 compares against it.

## 2. What you read, in this order

This list follows `ratification_surfaces/cowork_reading_list_surface_applier_work_2026_11_28.md` §2.1, which this
session lands at act 1. `cowork_handoff.md` and the dispatch-protocol section of `cowork_audit_protocol.md` are NOT read.
The rules of theirs this session relies on are carried into this file as orders (§1 checks 0, 3 and 5; §4 act 1; §5
items 7 and 8).

1. **This file** — your first tool call, alone (the opening line the user gives you says so).
2. **`CLAUDE.md`** is loaded whole into your context at session start as a project memory file. Do not read it again.
   If your context does NOT show `C:\s\MS\CLAUDE.md` as a loaded memory file, STOP and report.
3. **The session-start read, by size and modification time (ruling 2 of 2026-11-27).** List the repository's top
   folder and `tools/audit/` with the file tools and compare each file below with its values. A file whose size and
   modification time both equal its values is not read. A file where either differs is read in full (`DECISIONS.md` in
   ranges of about 150 lines; of the gating answer, only `tools/audit/nongating_apparatus_rows.json` →
   `★_the_live_gating_answer` → `gating_ids`). Report what you found for each. You may read the size and modification
   time with PowerShell `Get-Item`, as sessions 38 to 41 did; declare it.
   - `STATUS.md`: 12,041 bytes, modification time 1795856653795 (milliseconds since 1970);
   - `DECISIONS.md`: 120,603 bytes, modification time 1794081137207;
   - `tools/audit/nongating_apparatus_rows.json`: 178,066 bytes, modification time 1788814584416.
4. **`tools/audit/stretch_verify/rebuild.py` whole and `tools/audit/stretch_verify/README.md` whole.** The applier takes
   over `rebuild.py`'s job, so you must know what it does and where its *Limits* lie. Do not copy its code; the applier
   is written to §3.
5. **`tools/audit/stretch_verify/gitobj.py` and `blobout.py`, whole** (1,288 and 399 bytes), so that the applier's
   report computes a blob's identity the same way. *(Not in the reading-list surface's §2.1. Added because the
   applier's report must compute a blob's identity as those scripts do. Declared.)*
6. **The edit list is NOT read as prose.** The applier reads it. You use the Grep tool on it only to make the copies the
   negative tests need (§4 act 6). Its effect is read once, as the diff, in the self-check.
7. **The L3 application dispatch, `records/cc/instructions/cc_instruction_l3_application_2026_11_08.md`, at lines
   6125–6178 only** (Task 1 (a) and (b): how the successor file is made). Its blob is checked at §4 act 5 before you read
   it. Read nothing else of that file. *(A departure from the reading-list surface §2.1 item 9, which lists that dispatch
   as not read. It is needed because act 5 repeats Task 1's creation step, which the pilot-source ruling names as the
   base of Edit 1. Declared.)*
8. **`DEFECT_TYPES.md` whole**, for the self-check after the work (ruling 1A of
   `records/cowork/rulings/cowork_rulings_2026_11_28_reading_list_sitting.md`).
9. **The guard runner's usage** is given here, and you need not read the file: `python tools/audit/gen_guard_state.py`
   runs every guard and writes the artifact `tools/audit/guard_state.json`; with `--check` it runs every guard and
   exits 1 on any drift (the tool's lines 35–36).
10. **Not read:** `BUILD_AND_TEST.md` (nothing is built or tested); the L3 application's session reports and
    instructions; the L3 family ruling records; every handoff entry; the target files at the current commit.

## 3. The applier — what it must do

**File:** `tools/audit/stretch_verify/apply_edit_list.py`. Standard library only. It may import from `gitobj.py` in its
own folder, and need not. It has **no repository path built in**: every path comes from its arguments, so that a
Cowork sitting can run it with `python3 -I` over staged copies, as it runs the other scripts in that folder. Its
docstring states, in plain words, the format below, what it refuses, and its exit codes.

**Run:** `python tools/audit/stretch_verify/apply_edit_list.py <edit list> <base folder> <report file>`

- `<edit list>`: the edit-list file.
- `<base folder>`: the folder under which each edit's file path is looked up. For an applier run that is the working
  tree's top folder. For this pilot it is a folder in your scratchpad (§4 act 5).
- `<report file>`: where the JSON report is written, in every outcome.

**How it reads the edit list.**
- F1. The file is read as UTF-8. A carriage return anywhere in it: refuse.
- F2. An edit begins at a line matching `^### Edit (\d+) — ` and ends just before the next line that begins `### ` or
  `## `, or at the end of the file. The numbers must run 1, 2, 3, … in file order without a gap. Otherwise: refuse.
- F3. In each edit, the first line beginning `**File:**` names the file:
  - if the line, after `**File:** `, begins with a backtick, then the text up to the next backtick is the path, and the
    remainder of the line is ignored;
  - else if it matches `^\*\*File:\*\* as Edit (\d+)\b`, the path is that earlier edit's path;
  - else, or if the edit has no such line: refuse.
  A path must use forward slashes, must not begin with `/`, and must contain no `..` part and no backslash. Otherwise:
  refuse.
- F4. In each edit, a fence is a line exactly equal to four backticks (`` ```` ``). There must be exactly two fenced
  blocks. The first is the **current text**; the second is the **new text**. A block's text is the lines between its
  fences joined by a line feed, with no line feed after the last line. An empty current text: refuse.
- F5. Every other line is ignored. The header and any prose are not read.

**How it applies.**
- A1. Each named file is read under the base folder as UTF-8. A missing file, or a carriage return in it: refuse.
- A2. The edits are applied in number order, each to its file's text **as it stands after the earlier edits**.
- A3. For each edit, count the occurrences of the current text in that text, **overlapping occurrences included**. It
  must be exactly 1. Otherwise: refuse, naming the edit and the count.
- A4. If the span the current text occupies overlaps the new text an earlier edit placed in the same file: refuse,
  naming both edits. *(Each edit list is written against the text before any of its own edits; one edit rewriting
  another's text is outside what it can check.)*
- A5. Replace the one occurrence with the new text. Record the 1-based line number where the current text began.
- A6. **Refusal is total.** On any refusal, no file under the base folder is written. Only the report is written.

**What it checks after applying, before writing anything.** Each check failing is a refusal, under A6:
- C1. Each edit's new text stands, in the final text of its file, at the place the edit put it (track each placed
  text's position as later edits change lengths before it).
- C2. **The reverse check.** For each file, take its final text and replace each placed new text (at the position C1
  tracks) by its edit's current text, the last placement in the file first. The result must equal the file's text
  before any edit, character for character. *(This is how the applier proves that the change touches only the listed
  places. A line comparison is not used for it: where a new text repeats a line that stands next to it, as a blank line
  beside a rule, the lines a line comparison marks as inserted can shift across that repeated line to just outside the
  new text, and the check would refuse a correct edit. Every edit of the pilot's list has that shape.)* *(★ Replaced by
  the checking sitting, booted on entry 1292. Former wording, kept (#12): "C2. A line comparison of each file before
  and after (Python's `difflib.SequenceMatcher` on the lists of lines): every line that is inserted or replaced in the
  after-text lies inside the lines of one edit's new text.")*
- C3. For each file, its length after equals its length before plus the sum over its edits of (length of new text minus
  length of current text), in characters.
- C4. The files changed are exactly the files the edits name.

**Then** it writes each changed file under the base folder, as UTF-8 with line feeds, and the report.

**The report**, JSON, UTF-8, with these fields:
- `edit_list`: the path as given, its git blob identity (SHA-1 of `blob <size>` + a zero byte + the bytes, as
  `gitobj.py` computes it), and its size in bytes;
- `base_folder`: as given;
- `outcome`: `applied` or `refused`; `refusal`: the reason in plain words, or `null`;
- `files`: for each file, its path, and before and after: blob identity, size in bytes and number of line feeds;
- `edits`: for each edit, its number, its file, the line counts of its current and new texts, the occurrence count A3
  found, and the line number A5 recorded;
- `checks`: C1 to C4, each `true` or `false`.

It also prints one line per edit and one line per file, then the outcome.

**Exit codes:** 0 when applied; 2 when refused; 1 is not used.

## 4. The acts, in order

**NO FILE IS EDITED OR CREATED IN THE WORKING TREE UNTIL ACT 1 HAS BEEN COMMITTED, PUSHED AND VERIFIED**, except files in
your session scratchpad.

1. **Land the writing side's files first, in a commit of their own.** Exactly these paths, each UNTRACKED:
   - this file, `records/cc/instructions/cc_instruction_pilot_applier_l3_cadence_mass_2026_11_28.md`;
   - the handoff entries `records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_eighty_six.md`,
     `…_eighty_seven.md`, `…_eighty_eight.md`, `…_eighty_nine.md`, `…_ninety.md`, `…_ninety_one.md` and `…_ninety_two.md`
     (each `…` standing for `records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and`), and the entry
     of the Cowork sitting that checks this file, which this file's banner names;
   - `records/cowork/rulings/cowork_rulings_2026_11_28_application_approach_sitting.md`;
   - `records/cowork/rulings/cowork_rulings_2026_11_28_reading_list_sitting.md`;
   - `records/cowork/rulings/cowork_rulings_2026_11_28_pilot_edit_list_source_sitting.md`;
   - `records/cowork/rulings/cowork_rulings_2026_11_28_withheld_row_line_sitting.md`;
   - `records/cowork/rulings/cowork_rulings_2026_11_29_rebuild_transition_sitting.md` *(★ added by the checking sitting,
     booted on entry 1292)*;
   - `ratification_surfaces/cowork_application_approach_surface_2026_11_28.md`;
   - `ratification_surfaces/cowork_reading_list_surface_applier_work_2026_11_28.md`;
   - `records/cowork/edit_lists/edit_list_pilot_l3_cadence_mass_2026_11_28.md` (the folder `records/cowork/edit_lists/`
     is new).

   **Immediately before staging:** run §1 check 2 again; hash this file again, which must equal the hash §1 check 3
   recorded; and `git hash-object records/cowork/edit_lists/edit_list_pilot_l3_cadence_mass_2026_11_28.md; echo "exit:$?"`,
   recorded as **the edit list's blob**. Any check failing: STOP and report, nothing staged. Stage the paths by name
   (never `git add` on a folder or with a pattern). Subject exactly, with `<N>` the number of the checking sitting's
   entry:
   `record: handoff entries 1286 to <N>, the 2026-11-28 and 2026-11-29 ruling records, the 2026-11-28 surfaces, the pilot edit list and the pilot instruction landed`
   *(★ Subject widened by the checking sitting, booted on entry 1292, for the 2026-11-29 record. Former wording, kept
   (#12): `record: handoff entries 1286 to <N>, the 2026-11-28 ruling records and surfaces, the pilot edit list and the pilot instruction landed`)*
   PUSH; verify at `.git/refs/remotes/origin/master` that it equals the new tip. Then `git show --stat <the new tip>;
   echo "exit:$?"` must show exactly the paths above added, and nothing else. This commit is called **the landing
   commit** below.

2. **No untracked file in the three folders.** Run `tools/audit/changed_paths.py` again, as §1 check 5. It must list no
   untracked path under `records/cowork/handoff/`, `records/cowork/rulings/` or `records/cowork/edit_lists/`, and the
   tracked modifications must be exactly the set §1 check 5 recorded, with nothing added. Otherwise: STOP and report.

3. **The artifacts the landing may turn red.** The landing adds handoff entries and ruling records, which some
   generated artifacts count. Run each of these `--check` runs in its own call and record the exit code:
   `tools/audit/gen_status_batch_bound.py`, `tools/audit/gen_evidence_pin_membership.py`,
   `tools/audit/gen_session_start_read_size.py`, `tools/audit/gen_defense_share.py`,
   `tools/audit/gen_l3_outgoing_population.py`, `tools/audit/gen_per_session_reading.py`.
   - **Exit 0:** nothing more for that tool.
   - **Exit 1 (red), for any of them except `gen_status_batch_bound.py`:** the writing run (`python <tool>; echo
     "exit:$?"`), then `--check` again, which must give exit 0. Then
     `git diff <the landing commit> -- <its artifact> > "<your scratchpad>/<tool name>_diff.txt"; echo "exit:$?"`, read
     with the Read tool, and report the movement **by field**. **A movement is admitted only where every moved field is
     caused by a path the landing commit added**; name the path for each. Anything else: STOP and report.
   - **Exit 1 for `gen_status_batch_bound.py`: STOP and report; do not run its writing form.** Its `--check` reconciles
     against `STATUS.md` and `STATUS_ARCHIVE.md` (session 41's instruction, §1 check 4). This file does not establish what
     its writing run writes, and those two files are outside this pilot.
   - **Exit 2 from any of them, or a second `--check` that fails: STOP and report.**
   If any artifact was rewritten: stage exactly those artifacts by name, subject exactly
   `record: artifacts regenerated after the pilot's landing commit`, PUSH, verify at
   `.git/refs/remotes/origin/master`, and `git show --stat` must show those artifacts and no other path. If none was
   rewritten, no commit is made here.

4. **Write the applier** to §3, at `tools/audit/stretch_verify/apply_edit_list.py`. Do not commit it yet.

5. **Prepare the two base files in your scratchpad.** Make a folder `<your scratchpad>/pilot/R` (called **the base
   folder** below) and in it a folder `ratification_surfaces`. Each command in its own call:
   - `git cat-file blob 48e24b2f82f76c57cfd5cd14b86780c567db0f70 > "<the base folder>/ratification_surfaces/cowork_comparison_l3_reading.md"; echo "exit:$?"`,
     then `git hash-object` on that file must print `48e24b2f82f76c57cfd5cd14b86780c567db0f70`.
   - `git cat-file blob c01793f98c51e0267fb0dc7487613ac477cc1fbb > "<the base folder>/cowork_derived_specification_l3_2026_11_08.md"; echo "exit:$?"`,
     then `git hash-object` on that file must print `c01793f98c51e0267fb0dc7487613ac477cc1fbb`.
   - `git hash-object records/cc/instructions/cc_instruction_l3_application_2026_11_08.md; echo "exit:$?"` must print
     `b5274c2c7b82c171e1b44c1ed79635a34877b142`. Then read its lines 6125–6178 (§2 item 7).
   - **Repeat Task 1's creation step on the second file**, with the Edit tool, exactly as that dispatch's Task 1 (a) and
     (b) give it: the title line replaced; the banner (the derivation's lines 3 to 7) replaced by the banner (b) gives;
     and the derivation's §5, §6 and §7 replaced by the heading and paragraph (a) gives. **What that replacement covers:**
     every line from the heading `## 5. The measured-cost record` to the end of the file, the closing line
     `*End of file.*` included; the `---` line and the blank line before that heading stay. In its place go the heading,
     one blank line and the paragraph, and the file ends with a line feed after the paragraph. *(★ Added by the
     checking sitting, booted on entry 1292: the derivation's §7 is followed by a closing line `*End of file.*`, which
     Task 1 (a) does not name. That line lies outside every comparison site. Nothing was replaced.)* Fill in
     `<the blob at the declared start tip, from git ls-tree>` and `<the blob git ls-tree gives for it at the declared
     start tip>` with `c01793f98c51e0267fb0dc7487613ac477cc1fbb`. **Leave `<the set the file carries>` as it stands,
     unfilled.** The pilot applies no ANSWERED mark, so the file carries no set, and the comparison is not made there.
     Do nothing else of Task 1: no §L entry, no added statement, nothing placed after the new §5.
   - Record the created file's blob identity (`git hash-object`), size and number of lines. There is no expected value.
   - Copy the base folder whole to `<your scratchpad>/pilot/R_base` (for example with `cp -r` inside your scratchpad,
     which is not the working tree). The negative tests run on copies of `R_base`.

6. **The negative tests.** Each runs the applier on a fresh copy of `R_base`, made in your scratchpad, and on a copy of
   the edit list made in your scratchpad with one change:
   - **N1 — a current text not found, and refusal is total.** In the copy of the edit list, change one character inside
     the **current text of Edit 6**: the text `**Row 2.10 —` in that block becomes `**Row 2.1X —`. Expected: exit 2;
     the report's `outcome` `refused`, naming Edit 6 with count 0; and **both files under the copy's folder unchanged**,
     proven by `git hash-object` on each, which must still print `48e24b2f…` and the created file's blob from act 5.
     This shows that Edits 1 to 5, which would have succeeded, wrote nothing.
   - **N2 — a current text found more than once.** A copy of the edit list holding one edit only, written by you in the
     scratchpad in the format of §3: a heading `### Edit 1 — N2`, a `**File:**` line naming
     `ratification_surfaces/cowork_comparison_l3_reading.md` in backticks, a current text of the single line `---`, and
     any one-line new text. Expected: exit 2, the report naming Edit 1 with a count greater than 1.
   - **N3 — a changed new text is caught by the comparison.** In the copy of the edit list, change one character inside
     the **new text of Edit 2**: `(ii) **HISTORICAL**` in that block becomes `(ii) **HISTORICAI**`. Run the applier on a
     fresh copy of `R_base` (expected exit 0), then act 8's comparison of that result against the reading-file
     comparison commit. Expected: Row 7.112 prints **DIFFERS**. *If Row 7.112 also prints DIFFERS in act 8's real run,
     this test cannot discriminate there: then make the change in the new text of the first edit whose row printed
     IDENTICAL in act 8, and say so. If no row printed IDENTICAL, report that N3 could not be made.* (So N3 is run after
     act 8's real comparison.)
   Any expected result not appearing: STOP and report. The applier is then not committed.

7. **Apply the edit list.** `python tools/audit/stretch_verify/apply_edit_list.py records/cowork/edit_lists/edit_list_pilot_l3_cadence_mass_2026_11_28.md "<the base folder>" "<your scratchpad>/pilot/apply_report.json" > "<your scratchpad>/pilot/apply_out.txt" 2>&1; echo "exit:$?"`.
   Read both outputs with the Read tool. Expected:
   - exit 0; `outcome` `applied`; checks C1 to C4 all `true`;
   - six edits: Edit 1 on `cowork_derived_specification_l3_2026_11_08.md`, Edits 2 to 6 on
     `ratification_surfaces/cowork_comparison_l3_reading.md`, each with occurrence count 1;
   - line counts, current → new: Edit 1, 1 → 3; Edits 2 to 6, 3 → 5 each;
   - two files changed, those two; the reading file's line feeds up by 10, the created file's up by 2;
   - the edit list's blob in the report equals the blob act 1 recorded.
   Then `git diff --no-index "<your scratchpad>/pilot/R_base" "<the base folder>" > "<your scratchpad>/pilot/apply_diff.txt"; echo "exit:$?"`
   (exit 1 is expected, because the folders differ) and read the diff whole with the Read tool. It must show exactly
   twelve added lines in six places and no removed line. Anything else: STOP and report.

8. **The comparison.** Write the two L3 application files to your scratchpad, each in its own call:
   - `git rev-parse 402ed789f5caba5de5ca64798b7ecf3d9c599212:ratification_surfaces/cowork_comparison_l3_reading.md; echo "exit:$?"`,
     record the blob, then `git cat-file blob <that blob> > "<your scratchpad>/pilot/L_reading.md"; echo "exit:$?"`,
     and `git hash-object` on it must print the same blob;
   - the same for `9987d3c91ad80a59743759dc24e6b87ed098c5c7:cowork_derived_specification_l3_2026_11_08.md`, written to
     `"<your scratchpad>/pilot/L_successor.md"`.

   Then write a comparison script **in your scratchpad, not in the working tree**, taking the four file paths as
   arguments (so that no repository path stands in a `python -c` string). It is a one-off check for this report, not a
   tool. It prints, and you write its output to the scratchpad and read it with the Read tool:

   **(a) For each of Rows 7.112, 7.114, 7.115, 7.249 and 2.9, in the applier's result and in `L_reading.md`:**
   - the row's heading line, found by the pattern `^\*\*Row <n>\.<m> —`, which must match exactly once in each file
     (else print NOT FOUND or the count, for that row);
   - the row's lines, from the heading up to the first line equal to `---` after it;
   - **(a1) the anchor:** whether the lines from the heading through the end of the row's `*PROPOSED DISPOSITION.*`
     paragraph are IDENTICAL in the two files;
   - **(a2) the §L.7 line:** the lines in the row that contain `cowork_rulings_2026_11_03_l3_cadence_mass_sitting.md`.
     The count in each file (one is expected in each). If one in each: take that line together with the lines after it
     up to the next blank line, and print IDENTICAL or DIFFERS for that text, and both texts in full. *(★ Widened by the
     checking sitting, booted on entry 1292, so that a line continued on the lines after it is compared whole. Former
     wording, kept (#12): "If one in each: IDENTICAL or DIFFERS, and both texts in full;")*;
   - **(a3) the order:** in `L_reading.md`, the lines in the row that contain
     `cowork_rulings_2026_11_03_l3_cadence_type_sitting.md` (the §L.6 record), and whether the §L.7 line stands after
     them, before them, or there is none. The edit list's §4 expects a §L.6 line before the §L.7 line at Rows 2.9 and
     7.114, and none at Rows 7.112, 7.115 and 7.249;
   - **(a4) the other lines:** every other line in the row of `L_reading.md` that begins `*RULED` or `*RECORDED`, in
     full. There is no expected value.

   **(b) The successor, in the applier's result and in `L_successor.md`:**
   - the line `  falsified by:** a rival cadence carrying more mass than the principal.`, which must occur exactly once
     in each file (else print the count);
   - **the lines after it, up to the first blank line**, in full, in each file, and IDENTICAL or DIFFERS for those
     lines compared as one text;
   - among them, the lines that contain `cowork_rulings_2026_11_03_l3_cadence_mass_sitting.md`: the count in each (two
     are expected in each) and their order.
   *(★ Rewritten by the checking sitting, booted on entry 1292: "the lines directly after it that begin `- *`" would
   stop at the first line that does not begin so, and could leave out text that belongs to the sub-items. Former
   wording, kept (#12): "the lines directly after it that begin `- *`, in full, in each file; among them, the lines that
   contain `cowork_rulings_2026_11_03_l3_cadence_mass_sitting.md`: the count in each (two are expected in each), their
   order, and for each pair IDENTICAL or DIFFERS, with both texts in full.")*

   **Report every DIFFERS exactly as printed**, and beside each say which item of the edit list's §4 (*Rendering this
   side chose*, items 1 to 7, and the *Interactions*) describes that difference **in that item's own words**, or
   "described by no item". Then run N3 (act 6). **A DIFFERS is not a STOP.** NOT FOUND, a count other than expected, or
   a script that fails: report it, and go on to act 9. Do not repair anything, and do not change the edit list.

9. **Commit the applier, with the README.** Edit `tools/audit/stretch_verify/README.md` with the Edit tool, insertions
   only:
   - in the table, after the row for `counts.py`, exactly this row:
     ```
     | `apply_edit_list.py` | applies an edit list (one family ruling's edits) to the files under a base folder; refuses the whole list unless each current text is found exactly once; writes a short report. **Not yet established**: see *The applier* below |
     ```
   - directly before the heading `## Limits — where the scripts STOP or do not reach`, exactly this section, followed by
     one blank line:
     ```
     ## The applier — `apply_edit_list.py` (written 2026-11-28 by the pilot; NOT YET ESTABLISHED)

     Written by Claude Code under `records/cc/instructions/cc_instruction_pilot_applier_l3_cadence_mass_2026_11_28.md`, on Ruling 1 (b) of `records/cowork/rulings/cowork_rulings_2026_11_28_application_approach_sitting.md`. Run: `python3 -I apply_edit_list.py <edit list> <base folder> <report file>`. The edit-list format it reads, what it refuses and its exit codes are in its docstring. It is established when a Cowork sitting has verified the pilot's report at the objects and recorded that in a handoff entry. Until then nothing may rest on it (#19).

     Unlike the other scripts in this folder, it writes files: the changed files under its base folder, and its report. It is run by Claude Code in an applier run, and by a Cowork sitting over staged copies. What *What they are for* and *Limits* say of the scripts here does not describe it.

     **It absorbs `rebuild.py` (Ruling 1 (b), #6), by a declared transition (#23).** `rebuild.py` stands, unchanged, until the applier is established. It is then removed in the first applier run after that, and this section and the `rebuild.py` row are updated in the same commit. Until then the two stand side by side, and only `rebuild.py` may be relied on.
     ```
     *(★ The second paragraph of that section was added by the checking sitting, booted on entry 1292. Without it the
     README would go on saying that its scripts write nothing to the device and that Claude Code does not use them,
     which is not true of the applier. Nothing was replaced.)*
   Then `git diff --numstat -- tools/audit/stretch_verify/README.md; echo "exit:$?"` must show **0 deleted lines**.
   Stage exactly `tools/audit/stretch_verify/apply_edit_list.py` and `tools/audit/stretch_verify/README.md`, by name.
   Subject exactly:
   `tool: the edit-list applier written for the pilot, beside rebuild.py until established; nothing rests on it yet`
   PUSH; verify at `.git/refs/remotes/origin/master`; `git show --stat <the new tip>; echo "exit:$?"` must show exactly
   those two paths, one added and one modified. **If act 6 or act 7 stopped, this act is not done.**

10. **Write and commit the report**, `records/cc/reports/cc_report_pilot_applier_l3_cadence_mass_2026_11_28.md`, carrying
    §5 items 1 to 8. Stage it alone, subject exactly
    `report: the pilot of the edit-list applier on the L3 cadence-mass edit list`. PUSH; verify; `git show --stat` must
    show that path alone.

11. **The end-state guard run, as one further commit.** `python tools/audit/gen_guard_state.py > "<your scratchpad>/guard_out.txt" 2>&1; echo "exit:$?"`.
    Then read `tools/audit/guard_state.json` → `summary` with the Read tool (Grep for `"summary"` first to find its
    line). Expected: `run` 83, `passing` 70, `failing` 13, and `failing_tools` exactly these thirteen, under
    `tools/audit/`: `gen_phase3_gate_partition.py`, `gen_filing_convention_application.py`, `gen_artifact_inventory.py`,
    `gen_artifact_inventory_surface.py`, `gen_test_construction_evidence.py`, `gen_retirement_caller_check.py`,
    `decisions/apply_soft_discard.py`, `decisions/apply_residue_discard.py`, `gen_epoch_write_path.py`,
    `gen_recognizer_establishment_sort.py`, `decisions/gen_cluster_dispositions.py` (with `--verify`),
    `decisions/gen_home_classification.py`, `decisions/gen_phase1p_delegation_bar.py`. And `the_population` →
    `unclassified_candidates` empty. *(The writing side read these at the artifact session 41 left, 137,917 bytes,
    modification time 1795859426343.)* If all hold: stage `tools/audit/guard_state.json` alone, subject exactly
    `close: end-state guard run after the pilot of the edit-list applier`, PUSH, verify, `git show --stat` must show
    that path alone. If any does not hold: **do not commit it**; restore that one file from the tip with
    `git restore tools/audit/guard_state.json; echo "exit:$?"`, and report the failing set and the difference in the
    closing message.

## 5. What the report states, and the same in your closing message to the user

1. §1's results (checks 0 to 5), each value as printed, the pin and its declared departure, and the checks repeated
   immediately before staging act 1; §2 item 3's result for each of the three files.
2. The landing commit by its full hash, verified at the object (`git show --stat`), and `origin/master` at it; act 2's
   result; act 3's result per tool (exit codes; any movement by field and its cause; the regeneration commit's hash if
   one was made).
3. Act 5: each blob as printed, and the created file's blob, size and line count; every edit made in the creation step,
   with the line numbers it touched.
4. Act 6: each negative test's change, exit code, report outcome and refusal text, and N1's two hashes after the run.
5. Act 7: the applier's printed output and its report in full (copy the JSON whole), and the diff's count of added and
   removed lines per file.
6. Act 8: the two blobs written out; the comparison script's output in full; for each DIFFERS, the edit-list item that
   describes it or "described by no item"; N3's result.
7. Every departure from this file, declared. And a sentence saying that no recommendation is written anywhere: in the
   tool, the README, the report or a commit message.
8. **The self-check after the work** (`CLAUDE.md`, its last section): re-read the diff of every file you created or
   changed in the working tree (the applier, the README, any regenerated artifact) and check it against the guiding
   principles, the conventions and `DEFECT_TYPES.md`. Say, for each file, what you checked and what you found. Any
   violation found is reported, never silently shipped.
9. **The time.** The start time from §1 check 1, and `date -Iseconds` taken just before the report is written, with the
   difference. Say that this time is **not representative of writing at ruling time** (the pilot-source ruling, §1): the
   edit list was written by the Cowork side from the release-ratified wordings, not by a ruling sitting, and the
   sittings it took are counted by the Cowork side, not here.
10. **Every value in the report is read at its object in this session, with the command or tool that produced it named
    beside it. No value is copied from this file as a result** (the protocol's figure-by-citation clause, carried here
    as an order).
11. **In the closing message only**, after the report's contents: the applier commit, the report commit and the
    end-state commit by full hash, each verified at the object, and `origin/master` at the last; act 11's result. Then,
    as its last sentence, exactly: *"The pilot of the edit-list applier ends here. The applier, the report and the
    end-state guard run are committed and pushed. Nothing else was done."* If the session stopped earlier, write *"The
    pilot stopped as the report says"* in place of the second sentence. If the report was not yet written at the stop,
    write it with what was done, commit it alone with the subject
    `report: the pilot of the edit-list applier, stopped as the report says`, and push; nothing else is committed.

## 6. Stop conditions, gathered in one place

STOP and report at once, and do nothing further except the report of §5 item 11, when:
- this file's banner does not record the check by another Cowork sitting (§1 check 0);
- any other check in §1 fails, or a tracked modification or an untracked file §1 check 5 names as a STOP appears;
- `CLAUDE.md` is not in your context as a memory file (§2 item 2);
- a check immediately before staging act 1 fails;
- an untracked path appears under `records/cowork/handoff/`, `records/cowork/rulings/` or `records/cowork/edit_lists/`
  at act 2;
- at act 3: `gen_status_batch_bound.py` is red, a tool STOPs, a second `--check` fails, or a movement is not admitted;
- a blob at act 5 or act 8 differs from its expected value, or the L3 application dispatch's blob differs;
- a negative test at act 6 does not give its expected result;
- the applier refuses at act 7, a check C1 to C4 is false, or the counts or the diff at act 7 differ from what is
  expected;
- the README shows a deleted line (act 9);
- a push cannot be verified at `.git/refs/remotes/origin/master`;
- this file seems to conflict with `CLAUDE.md` or with itself on anything not settled here.

**Not a STOP:** a DIFFERS, a NOT FOUND or an unexpected count in act 8's comparison (reported, and the session goes on);
and an end-state guard result other than expected at act 11 (reported, the artifact not committed).
