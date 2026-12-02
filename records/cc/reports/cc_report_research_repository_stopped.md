# CC report — the research repository run: STOPPED at §1 check 4

**Instruction:** `records/cc/instructions/cc_instruction_research_repository_2026_12_02.md` (checked by the Cowork
sitting of handoff entry 1423). **This report is not committed**; the next landing run lands it.

- Start time: `date -Iseconds` → `2026-12-02T17:01:57+01:00`.
- Time before this report: `date -Iseconds` → `2026-12-02T17:02:17+01:00`.

## 1. The first checks, as printed

| Check | Command / object | Result |
|---|---|---|
| 0 | the banner | Holds: a check line by the sitting of entry 1423, which is not the writing sitting (1421). |
| 1 | `date -Iseconds; echo "exit:$?"` | `2026-12-02T17:01:57+01:00`, `exit:0`. |
| 2 | Read tool: `C:\s\MS\.git\HEAD`, `refs\heads\master`, `refs\remotes\origin\master` | `ref: refs/heads/master`; both refs `9a3a154692a474bd6c10f03fb58bf200d1ddd52a`. Holds. |
| 3 | `git -C /c/s/MS hash-object -w records/cc/instructions/cc_instruction_research_repository_2026_12_02.md; echo "exit:$?"` | `550889b2e8bd22e0b09207fff795d2ddde6677d4`, `exit:0`. Git also printed a warning that LF will be replaced by CRLF the next time Git touches the file. Declared: the file was read before it was pinned, which is the declared-departure form the instruction itself orders. |
| 4 | `ls -A /c/s/ms-antigravity > "<s>/root.txt"; echo "exit:$?"` | **NOT RUN: refused by the project's PreToolUse guard hook.** |
| 5–8 | — | Not run (after the stop). |

**What the hook said, word for word:** `` `ls` is aimed at a path inside this repository (/c/s/ms-antigravity).
Working-tree content, existence, line counts and searches go through the file tools (Read / Grep / Glob) —
`CLAUDE.md` Conventions, register entry D-253. Shell reads are for read-only git OBJECT queries by explicit hash. ``

**A fact about the first attempt.** Checks 3 to 7 were first sent as one shell call. The hook refused that whole
call, so nothing in it ran, the pin included. Check 3 was then run alone and succeeded (the row above). Nothing
else has run.

## 2. Why this is a STOP

§5 of the instruction says to stop when *"this file seems to conflict with `CLAUDE.md` or itself"*, and when any §1
check fails. Check 4 (`ls`), check 5 (`find … | wc -l`) and check 6 (`find … -size +50M`) all read
`C:\s\ms-antigravity` through the shell. The guard hook enforces the working-tree-read rule (`CLAUDE.md`
Conventions, D-253) and treats that path as one it governs, so it refuses all three. The hook calls the path "inside
this repository", although `C:\s\ms-antigravity` lies outside `C:\s\MS`. Whether the hook *should* reach that
path is not decided here: the hook is what is armed, and its refusal stands as the user's feedback.

**Not substituted, and why.** The file tools could stand in for check 4 (Glob for a `.git`/`.gitignore` entry).
They cannot stand in for check 6, because no file tool tests a file's size. They also cannot reliably produce
check 5's exact count. Act 4's proof depends on that count (`ls-files | wc -l` = N). A substitute check would be
a departure the instruction does not authorize. Its result could not be compared with the instruction's expected
results on the same terms, so none was attempted.

## 3. State left behind

- `C:\s\ms-antigravity`: **untouched.** No `git init`, no `.gitignore`, no commit-message file.
- The remote `slimvince/ms-antigravity`: **not contacted** (check 8 was not reached), so no sign-in and no stored
  credential.
- `C:\s\MS`: one blob written by the pin (`550889b2e8…`), and this uncommitted report. Nothing committed, nothing
  pushed, no existing file edited.
- Per the instruction's ON-ANY-STOP rule: nothing restored, nothing deleted.
- Pin re-check after this report was written:
  `git -C /c/s/MS hash-object records/cc/instructions/cc_instruction_research_repository_2026_12_02.md` →
  `550889b2e8bd22e0b09207fff795d2ddde6677d4`, `exit:0`. It equals the hash from check 3, so the instruction did not
  change during the run.

## 4. What a re-run needs (stated as fact, not as a recommendation)

Check 4, check 5, check 6, act 3's `grep` (scratchpad, likely unaffected) and act 4's `ls-files | wc -l` were written
as shell reads. Under the armed hook, either the hook's reach over `C:\s\ms-antigravity` changes, or the checks are
rewritten in a form the hook admits. Either one is a decision for the user or a checking sitting, not for this run.
**No recommendation is written.**

## 5. Self-check (`CLAUDE.md`, the self-check after every coding exercise)

The only file this run wrote is this report. `.gitignore` was never created, so there is nothing to re-read there.
I re-read this report against the guiding principles, the conventions and `DEFECT_TYPES.md`:
- Every value carries its command or object, and none is hand-derived (#17f). The file count N was never measured,
  so none is stated.
- No self-invented label is used. The instruction's own numbering (§1 check 4, act 3) is cited as written.
- **DT-20 (self-defeating instruction composition) applies to this instruction.** Its required acts (shell reads of
  the research folder) are defeated by a standing precondition of the environment it runs in (the D-253 guard
  hook). The signature column's remedy is the dispatch-design cross-check, which here meant checking each required
  shell read against the armed guard. It is recorded here as a fact for the checking side. No row or catalog entry
  is written, because the instruction forbids open-items rows.
- No violation of the guiding principles or the conventions was found in what this run wrote.
