# CC instruction — THE FROZEN-EXTRA APPEND REPAIR: let the boot-pack tool print, not stop, when a section appended after a freeze follows a cut declared to run to the end; regenerate its manifest; then run the landing run, whose end-state guard run brings the guard record back in line

> **STATUS: WRITTEN 2026-12-02, NOT CHECKED.** Written by the Cowork sitting whose handoff entry is 1416. A Cowork
> sitting that did not write it checks it and adds one line below naming its own handoff entry; only that sitting tells
> the user to hand it to Claude Code (the user's rule of 2026-10-26). Run by Claude Code; the Cowork side never runs it.
> **If any expected result does not appear, stop at that step and report it.**
>
> **Checked 2026-12-02** by the Cowork sitting whose handoff entry is 1417, which wrote no part of this file: at the
> objects. The tip and the two start blobs are in the tip's tree; the nine edits, parsed out of this file and applied
> in order to a copy of blob `578805e7ab…`, each found their old text once and the result compiles; act 2's expected
> results were traced through `_cut_spans`, `build_subject`, the build loop, `frozen_from_disk` and `check_all`
> (exactly two `runs_to_end` lines, `l2` and `l3`, the extract's only part in each subject's extras; exit 1, then 0
> after the writing form; one manifest line moves; nothing is written into a frozen pack directory); act 5 against the
> landing instruction as corrected and checked. The tool itself was not run. No correction made.

## 0. What this file is, and why

**The failure** [checked by the writing side at the objects, entry 1416 §2]. The landing run of 2026-12-02 (landing
commit `8f7482a55f6cf37bfa957dbcc7069e6dd8da60d3`) landed
`reading_pass/extracts/mcleod-rohrmeier-2024-chord-tone-alterations-suspensions.md` as modified: an axis section,
`## ★ The voice-leading axis's slice, row 186 — …`, was appended after its section `## Verification targets touched`.
`tools/audit/gen_derivation_boot_pack.py` cuts that section with `"runs_to_end": True` in the extras of the subjects
`l2` and `l3`, and `_cut_spans` STOPs when a further `## ` heading follows a section that declares it. So the tool now
STOPs, and the landing run's end-state guard run did not match its start.

**Why the fix is in the tool and not in the extract.** Both subjects are FROZEN: their packs are pinned by digest and
are never re-rendered or compared, and a frozen subject's source drift is printed and never compared (Ruling 2 of the
sitting recorded at handoff entry 220 §3; Ruling 17(a) of 2026-08-31; D-646). The same class was repaired on 2026-11-30
by E2.1 and E2.2 of `records/cc/instructions/cc_instruction_split_staleness_repair_2026_11_30.md`, under the user's rule
of 2026-09-22 that staleness is fixed without asking. Axis sections are appended at the end of existing extracts, and the tool
declares 45 cuts to run to the end (one extract can carry more than one: this one carries two), so the fix is made once
in the tool for the whole family. **For a
subject that is not FROZEN the STOP stays exactly as it is.** `frozen_from_disk` drops a frozen subject's filter
measures (`heading`, `closes_before`, the removed text) and keeps the authored keys, so the manifest's record of the
cut does not move; the one manifest line that moves is the `the_STOPS` sentence, corrected so that it is not false
[the writing side's reading of the code, not a run; act 2 is the proof].

**What this file does NOT do.** It changes no specification, no algorithm, no frozen pack directory, no measured value
and no corpus. It ratifies nothing and writes no recommendation, no decisions-register entry and no open-items row.

**Orders carried from `cowork_audit_protocol.md`:** (i) pin this file with `git hash-object -w` and prove it unmoved
before act 3; (ii) the report's self-check covers the guiding principles touched, the conventions, every number cited to
its object (D-431), the file-tools rule (D-253) and uncertainty (#24); (iii) every number in the report is read in this
session with its command named; (iv) this file runs only if its banner records its check.

**ON ANY STOP: restore nothing that is committed.** Every shell command carries `; echo "exit:$?"`; long output goes to
a scratchpad file read with the Read tool (`CLAUDE.md`, the bash-rules section).

## 1. First checks

0. **The banner** records a check by a Cowork sitting other than 1416. Missing: STOP.
1. **The start time.** `date -Iseconds; echo "exit:$?"`.
2. **The tip**, with the Read tool: `.git/HEAD` reads `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` both read `d27afe341db820506c7dea83b74f3e7157b71cb0` — **the start commit**.
   Anything else: STOP.
3. **The pin.** Declare that this file was read before it was pinned;
   `git hash-object -w records/cc/instructions/cc_instruction_frozen_extra_append_repair_2026_12_02.md; echo "exit:$?"`.
4. **The two files this run changes are as committed:**
   `git hash-object tools/audit/gen_derivation_boot_pack.py; echo "exit:$?"` prints
   `578805e7ab3c7f1bbe7519229980ec2afebf37b8`, and `git hash-object tools/audit/derivation_boot_pack.json; echo "exit:$?"`
   prints `24bcb81e517f4ceb661058903f14cadc36a47914`. Otherwise STOP.
5. **The failure reproduces.** `python tools/audit/gen_derivation_boot_pack.py --check > "<your scratchpad>/bp_before.txt" 2>&1; echo "exit:$?"`
   prints `exit:2`, and the file holds a line beginning
   `STOP: reading_pass/extracts/mcleod-rohrmeier-2024-chord-tone-alterations-suspensions.md: the section '## Verification targets touched' declares runs_to_end`.
   Otherwise STOP.

## 2. What you read

This file first, alone. `CLAUDE.md` is loaded as a memory file; not read again; if absent, STOP. `DEFECT_TYPES.md`
whole, for the self-check. Nothing else beyond what an act names.

## 3. The acts

1. **The edits**, with the Edit tool, in `tools/audit/gen_derivation_boot_pack.py`; each old text occurs exactly once
   (the writing side applied all nine to a copy of blob `578805e7ab…` and each matched once). The file has LF line
   endings only. **Every code block below starts at column 0 and holds the file's text exactly, leading spaces
   included; copy it as it stands.** A block's last line ends where the old text ends; no trailing newline is part of
   it unless shown as an empty last line.

**E1 — `_cut_spans`, its signature** — old:
```
def _cut_spans(text: str, cuts: list[dict], rel: str) -> list[dict]:
```
new:
```
def _cut_spans(text: str, cuts: list[dict], rel: str,
               frozen_subject: str | None = None) -> list[dict]:
```

**E2 — `_cut_spans`, the STOP kept for every subject not FROZEN** — old:
```
        if nxt is not None and runs_to_end:
            raise Stop(f"{rel}: the section {lines[h]!r} declares runs_to_end, but a further "
                       f"{level!r} heading follows it: {lines[nxt]!r}")
```
new:
```
        if nxt is not None and runs_to_end:
            if frozen_subject is None:
                raise Stop(f"{rel}: the section {lines[h]!r} declares runs_to_end, but a further "
                           f"{level!r} heading follows it: {lines[nxt]!r}")
            # ★ ADDED 2026-12-02 by `cc_instruction_frozen_extra_append_repair_2026_12_02.md`, E2.  A section
            # appended to an extract AFTER its subject was FROZEN (the voice-leading axis sections of
            # 2026-12-02) now follows a cut declared to run to the end.  For a FROZEN subject that is drift of
            # its sources, which is printed and never compared (Ruling 2 of the sitting recorded at handoff
            # entry 220 §3; the same class as E2.1 and E2.2 of 2026-11-30): the cut is taken to the end of
            # the text as declared, and the manifest's record of it is unchanged, `frozen_from_disk` dropping
            # the measured fields.  Every other case stops as before.
            print(f"FROZEN SOURCES: {frozen_subject}: {rel}: the section {lines[h]!r} declares "
                  f"runs_to_end, and a further {level!r} heading now follows it: {lines[nxt]!r}. "
                  f"Cut to the end of the text as declared. NOT COMPARED; sets no exit code.")
            nxt = None
```

**E3 — `filter_part`, its signature** — old:
```
def filter_part(text: str, part: dict, rel: str) -> tuple[str, list[dict]]:
```
new:
```
def filter_part(text: str, part: dict, rel: str,
                frozen_subject: str | None = None) -> tuple[str, list[dict]]:
```

**E4 — `filter_part`, passing it to `_cut_spans`** — old:
```
             + _cut_spans(text, part.get("cuts", []), rel))
```
new:
```
             + _cut_spans(text, part.get("cuts", []), rel, frozen_subject))
```

**E5 — `render_extra`, its signature** — old:
```
def render_extra(extra: dict) -> tuple[str, dict]:
```
new:
```
def render_extra(extra: dict, frozen_subject: str | None = None) -> tuple[str, dict]:
```

**E6 — `render_extra`, passing it to `filter_part`** — old:
```
        text, filters = filter_part(text, part, rel)
```
new:
```
        text, filters = filter_part(text, part, rel, frozen_subject)
```

**E7 — `build_subject`, naming the subject only when it is FROZEN** — old:
```
        text, rec = render_extra(x)
```
new:
```
        text, rec = render_extra(x, subject if subject in FROZEN else None)
```

**E8 — the module docstring, STOP item 10** — old:
```
     further heading at its own level, STOPS it; two of a part's filters overlapping STOPS it;
     and EITHER DIRECTION of the extras' verification failing STOPS it -- filtered text still
     present, or re-inserting what was removed not reproducing the source;
```
new:
```
     further heading at its own level, STOPS it; two of a part's filters overlapping STOPS it;
     and EITHER DIRECTION of the extras' verification failing STOPS it -- filtered text still
     present, or re-inserting what was removed not reproducing the source.  ★ SINCE 2026-12-02
     (E2 of `cc_instruction_frozen_extra_append_repair_2026_12_02.md`): a cut that declares
     `runs_to_end` and is now followed by a further heading at its level is printed and never
     compared for a FROZEN subject, and taken to the end of the text as declared; for every other
     subject it STOPS as before.  FORMER WORDING, PRESERVED (#12): the item ended "… not
     reproducing the source;" with nothing after it;
```

**E9 — the manifest's `the_STOPS` sentence** — old:
```
            "a further heading at its own level unless the cut declares `runs_to_end`, or "
            "declaring it while one follows; two of a part's filters overlapping; and EITHER "
```
new:
```
            "a further heading at its own level unless the cut declares `runs_to_end`, or "
            "declaring it while one follows -- except, since 2026-12-02, for a FROZEN subject, "
            "printed and never compared; two of a part's filters overlapping; and EITHER "
```

2. **The proof.**
   - `python tools/audit/gen_derivation_boot_pack.py --check > "<your scratchpad>/bp_check1.txt" 2>&1; echo "exit:$?"`:
     `exit:1`, no line beginning `STOP:`, and exactly two lines beginning `FROZEN SOURCES:` that contain
     `runs_to_end`: one beginning `FROZEN SOURCES: l2: reading_pass/extracts/mcleod-rohrmeier-2024-chord-tone-alterations-suspensions.md:`
     and one beginning `FROZEN SOURCES: l3: reading_pass/extracts/mcleod-rohrmeier-2024-chord-tone-alterations-suspensions.md:`.
   - The writing form: `python tools/audit/gen_derivation_boot_pack.py > "<your scratchpad>/bp_write.txt" 2>&1; echo "exit:$?"`:
     `exit:0`. Then `--check` again: `exit:0`.
   - `git diff d27afe341db820506c7dea83b74f3e7157b71cb0 -- tools/audit/derivation_boot_pack.json > "<your scratchpad>/bp_diff.txt" 2>&1; echo "exit:$?"`,
     read whole: exactly one line removed and one added, the `the_STOPS` sentence, differing only by E9's added words.
   - `python tools/audit/changed_paths.py > "<your scratchpad>/paths_after_repair.txt" 2>&1; echo "exit:$?"`: no path
     under `tools/audit/derivation_boot_pack/` is listed, and the only TRACKED modifications under `tools/audit/` are
     the tool and the manifest, apart from `tools/audit/claude_md_finer_archive.json` (if listed, `git hash-object` on
     it prints `1df4f20771b6782cbb965c293db4d445bc7ec892`, the start commit's blob, so it is not a modification) and
     `tools/audit/changed_paths_establishment.json` (if listed: report it, never stage it). Untracked paths are not
     this act's concern.
   Anything else: STOP.
3. **The repair commit.** §1 check 2 again (the same hash); this file hashed again, equal to its pin. Stage exactly
   `tools/audit/gen_derivation_boot_pack.py`, `tools/audit/derivation_boot_pack.json` and this file, each by name.
   Subject exactly: `repair: boot-pack tool prints, not stops, on a section appended after a freeze`. PUSH; verify
   `.git/refs/remotes/origin/master` equals the new tip; `git show --stat <it>; echo "exit:$?"` shows those three paths
   alone.
4. **The report**, `records/cc/reports/cc_report_frozen_extra_append_repair_<the first ten characters of the repair commit>.md`:
   §1's results as printed and the pin; act 2's results (exit codes, the two printed lines in full, the manifest diff in
   full); the repair commit by full hash; every departure declared; a sentence that no recommendation is written; the
   self-check (`CLAUDE.md`'s last section with order (ii): re-read the tool's diff, the manifest diff and the report
   against the five items and `DEFECT_TYPES.md`); every value with its command; the start time and `date -Iseconds`
   before the report. Stage it alone, subject exactly `report: the frozen-extra append repair of <those ten characters>`.
   PUSH; verify; `git show --stat` showing that path alone.
5. **The landing run.** Read `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md` whole, alone, and carry
   it out in full from its §1 as a fresh run, its start commit being this file's report commit. Its own checks, report,
   act 4 (the end-state guard run) and closing apply unchanged. **Expected at its act 4** [the writing side's reading,
   not a run]: `run`, `passing`, `failing` and the set of `failing_tools` equal to its start commit's, the boot-pack tool
   passing again, so it commits the end-state guard record.

## 4. The closing message

First this file's part: the repair commit and the report commit by full hash, verified, and `origin/master` at the
report commit; act 2's two printed lines. Then the landing run's closing message exactly as its §4 item 7 gives it,
whose last sentence is the last sentence of the whole message. If this file's part stopped before act 5, end instead:
*"The frozen-extra repair stopped as its report says. The landing run was not started."*, with the report committed
alone under the subject `report: the frozen-extra append repair, stopped as the report says` at
`records/cc/reports/cc_report_frozen_extra_append_repair_stopped.md`, and pushed.

## 5. Stop conditions

STOP and do nothing further except §4 when: the banner lacks its check; any §1 check fails; an edit's old text is not
found exactly once; any expected result in act 2 does not appear; a commit shows another path; a push cannot be
verified; this file seems to conflict with `CLAUDE.md` or itself. In act 5 the landing instruction's own stop conditions
apply.
