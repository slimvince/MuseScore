> Moved here unchanged from `CLAUDE.md` on 2026-12-08 (Ruling 1 of
> `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`, stage 1, R1). The text below is
> the section as it stood in `CLAUDE.md`; references in it to "this file" mean the former whole `CLAUDE.md`. Its
> wording governs; the core `CLAUDE.md` only points here.

## Build and test commands

**Always read these two files at the start of every session:** *(Remark, 2026-12-08: the core standing instructions of that date do not carry these two reads at the start of every session; the core says when each file is read.)*
- `C:\s\MS\STATUS.md` — lean since the 2026-07-18 doc split: the current entries, active iteration/next
  action, and pointers to the ratified baselines (gate block (A) below)
- `C:\s\MS\DECISIONS.md` — the decisions register's INDEX (see the register section above); rulings
  bind mechanically only if every session reads them

**And read this one CONDITIONALLY — it is MANDATORY for a session that builds, tests, or runs a
measurement tool whose command lives there:**
- `C:\s\MS\BUILD_AND_TEST.md` — authoritative commands for all build variants, both test suites, and all Python tools

*(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M4-1 — history: `BUILD_AND_TEST.md` demoted to a conditional read 2026-08-17, Ruling 3 of `records/cowork/rulings/cowork_rulings_2026_08_17_session_start_read_sitting.md`, and how it was executed.)*

*(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M4-2 — reason: `DECISIONS.md` was considered for the same demotion and ruled out; the ground.)* **Nothing about
`DECISIONS.md`'s session-start read is changed; what is recorded is that the question was put and
answered.**

**★ AND THIS IS WHAT A SESSION READS OF `CLAUDE.md` ITSELF — SIX SPANS AT SESSION START, EIGHT READ
ONLY WHEN THE SESSION'S WORK TOUCHES THEM (user-ruled 2026-09-07).** Every span is named by its
HEADING and never by a line number (**D-307**).

**READ AT SESSION START — six spans:** *(Remark, 2026-12-08: the core standing instructions of that date do not carry this list of spans; the spans are now in the rule files, and the core says when each is read.)*

- **Guiding principles**, from its heading through the *Delegation pointer* paragraph that closes it.
- **The open-items register**, whole.
- **The decisions register**, whole.
- **This block** — from *"Always read these two files at the start of every session:"* through the
  paragraph ending *"…NOT part of the session-start read."*
- **Conventions**, whole.
- **The self-check after every coding exercise**, whole.

**READ CONDITIONALLY — eight spans, each with its condition:**

| Span, by heading | Read by |
|---|---|
| **Project context** | a session that touches the composing module, or that needs the full project-context pointer |
| **Autonomous operation — composing module** | a session that edits code under the composing module, or that runs the standard loop for mismatch reduction work that section describes |
| **Build and test commands** — the command blocks below this block | a session that builds, tests, or runs a measurement tool whose command lives there |
| **Gate threshold and preset policy**, including its blocks (A) to (D) | a session that measures the analysis, changes a gate or a threshold, re-baselines, or needs a ratified baseline |
| **Scoring model** | unchanged — a session that touches scoring logic, which is that section's own standing condition |
| **Score corpora** | any task involving scores |
| **Local patches — do not revert** | a session that edits MuseScore's own code, or that runs or reviews a dependency update |
| **VS Code extension — bash command rules** | any session that runs bash commands |

**Provenance, and what this act did and did not do.** *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M4-3 — history and reason: how this membership was ruled on 2026-09-07, and that until then the whole-file read was a practice no clause of this file mandated.)* So this act does not loosen a rule; it replaces an
unwritten habit with a stated membership, and the membership is NARROWER than the habit. **It
changes no rule of this file.** The one wording it amends is the bash-rules heading, at that
heading, where the amendment is recorded.

**★ AND ONE CONDITIONAL READ OF ANOTHER FILE (2026-11-29; ruling 4 of 2026-11-27 and Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_09_08_defense_satellite_sitting.md`).** `CLAUDE_ARCHIVE.md` is read,
at the `★ ARCHIVED` pointer a rule's place carries, by a session that intends to change that rule, or for which
that rule is challenged or its scope is unclear. It is not part of the session-start read.

Do not rely on memory of previous sessions for baseline numbers or iteration state — read STATUS.md.
`STATUS_ARCHIVE.md` and `records/cowork/handoff/cowork_handoff_archive.md` hold the superseded historical entries moved out
by the doc split (`records/cc/instructions/cc_instruction_doc_split.md`) — reference-only, NOT part of the session-start read.

```
# Build — use PowerShell Start-Process (cmd.exe //c fails in MSYS2/Git Bash)
powershell.exe -Command "Start-Process 'C:\s\MS\setup_and_build.bat' -Wait -NoNewWindow"

# Run composing tests (must be in ninja_build_rel/)
cd C:\s\MS\ninja_build_rel && ./composing_tests.exe

# Run notation tests — includes P1/P2/P3/P4 pipeline regression test
cd C:\s\MS\ninja_build_rel && ./notation_tests.exe

# Corpus quality check (always --preset Baroque unless iteration says otherwise)
cd C:\s\MS && python tools/analyze_inversion_errors.py

# Mismatch report written to:
src/composing/tests/chord_mismatch_report.txt
```

**Both test suites must pass after every code change.** The notation tests include
`pipeline_snapshot_tests` which pins P1/P2/P3/P4 output against golden JSON files.
If a change intentionally alters chord output (e.g. a new inversion gate fires),
the pipeline snapshot goldens need refreshing. Note: `pipeline_snapshot_tests.exe`
is a SEPARATE binary from `notation_tests.exe` — pass `--update-goldens` to it:
```
cd C:\s\MS\ninja_build_rel && ./pipeline_snapshot_tests.exe --update-goldens
```
Then re-run `./pipeline_snapshot_tests.exe` to confirm all pass.
Only run `--update-goldens` when the output change is verified correct.
