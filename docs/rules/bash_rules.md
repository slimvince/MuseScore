> Moved here unchanged from `CLAUDE.md` on 2026-12-08 (Ruling 1 of
> `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`, stage 1, R1). The text below is
> the section as it stood in `CLAUDE.md`; references in it to "this file" mean the former whole `CLAUDE.md`. Its
> wording governs; the core `CLAUDE.md` only points here.

## VS Code extension — bash command rules (MANDATORY for any session that runs bash commands)

*★ THE PARENTHETICAL FORMERLY READ "(MANDATORY, every session)" AND WAS AMENDED 2026-09-07, with the
user's ruling of that date that this section is read only by a session that runs bash commands. **The
amendment is a DOC-SYNC CORRECTION, not a supersession, and the reading is recorded rather than
taken silently:** the former parenthetical stated something FALSE about this section's own scope. Its
ground, at the object: this section's body carries no read-mandate at all, and its only scope
statement is the sentence below — two rules that apply **to every bash command** — so "every session"
widened the body rather than summarizing it; a session that runs no bash command is bound by nothing
here, Rule 1 governing a command that may return non-zero and Rule 2 a single bash call. Contrast the
scoring-model heading, whose "(MANDATORY for scoring sessions)" parenthetical IS a summary of an
explicit read-mandate its body's first sentence states — the parallel that would make this
parenthetical a read-mandate does not hold at the object. And contrast the `BUILD_AND_TEST.md`
demotion this act repeats, which superseded a wording that was TRUE of a live obligation, which is
why the continuous-pruning rule fired there and the former wording moved to `CLAUDE_ARCHIVE.md`.
**Nothing moved to the archive here**; #12 is satisfied by the former parenthetical being quoted in
this sentence and in the batch's own record.*

The Claude Code VS Code extension (v2.1.141+) has a 15-second stall detector. If the
API stream is silent for >15 seconds — which happens any time a bash command is running
— the extension marks the session `idle` and hands control back to the user, even though
CC is still running. This causes silent disconnects that are hard to detect.

**Two rules that apply to every bash command, no exceptions:**

**Rule 1 — Always append `; echo "exit:$?"` to any command that may return non-zero.**
A non-zero exit code also triggers an immediate idle transition. The echo always returns 0.
- BAD:  `./pipeline_snapshot_tests.exe --gtest_filter='*name*'`
- GOOD: `./pipeline_snapshot_tests.exe --gtest_filter='*name*'; echo "exit:$?"`
- BAD:  `grep -n "pattern" file.cpp`
- GOOD: `grep -n "pattern" file.cpp; echo "exit:$?"`

**Rule 2 — Never let a single bash call produce large output.**
Large output (thousands of lines) takes >15 seconds to process and triggers the stall
detector. Redirect to a file and read separately.
- BAD:  `./pipeline_snapshot_tests.exe`  (many failing tests = large output)
- GOOD: `./pipeline_snapshot_tests.exe > /tmp/snap_out.txt 2>&1; echo "exit:$?"`
         then `head -50 /tmp/snap_out.txt`
- BAD:  `batch_analyze <score> --dump-regions notation`
- GOOD: `batch_analyze <score> --dump-regions notation > /tmp/out.json; echo "exit:$?"`
         then `head -50 /tmp/out.json`

Build commands via `Start-Process` are isolated from these rules (exit code not exposed).

**One rule for `git log` (R-10 of the measurement-design phase's retrospective; the rulings log, 2026-12-15,
18:52).** A `--since` or `--until` names a time as well as a date. Without a time, git reads the date at the
current time of day and leaves out the hours before it.
- BAD:  `git log --since=2026-12-09`
- GOOD: `git log --since='2026-12-09 00:00'`

**Search for users of code with `git grep`** (from OI-395, 2026-12-25). The Grep tool leaves out files that `.gitignore`
matches, also when they are tracked: nine tracked `tools/cc_*` scripts are invisible to it. "Nobody uses this" is
established only by `git grep`, and code that reads source files as text must be looked for as well (OI-157).
