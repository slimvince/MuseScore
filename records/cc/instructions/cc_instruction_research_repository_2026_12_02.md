# CC instruction — THE RESEARCH REPOSITORY: put `C:\s\ms-antigravity` under git and push it to its private GitHub repository

> **STATUS: WRITTEN 2026-12-02, NOT CHECKED.** Written by the Cowork sitting that booted on handoff entry 1421. A Cowork
> sitting that did not write it checks it and adds one line below naming its own handoff entry; only that sitting tells
> the user to hand it to Claude Code (the user's rule of 2026-10-26). Run by Claude Code; the Cowork side never runs it
> and does not touch this file while it runs. **If any expected result does not appear, stop at that step and report
> it.**
>
> **Checked 2026-12-02** by the Cowork sitting whose handoff entry is 1423, which wrote no part of this file: at the
> objects. §1 check 2 holds (`.git/HEAD`, `refs/heads/master`, `refs/remotes/origin/master` read at 16:58); a recursive
> listing of `C:\s\ms-antigravity` holds 1,259 files in 16 directories, at most three levels deep, with no `.git`,
> `.gitignore`, `.gitattributes` or `.gitmodules` at any level and one file over 50 MiB; `C:\s\MS\.git\config` sets
> no `user.name` or `user.email`, so the identity Claude Code commits with is global and reaches the new repository;
> the expected results (N, the one ignored line) follow. **Corrected:** the commit-message file moved out of the
> scratchpad into the new `.git` (a scratchpad path with a space would split inside `-ArgumentList`); the Bash tool's
> 2-minute default time limit raised for acts 3 and 4 and the push run in the background, since 1.1 GB will outlast it;
> a proof added after act 3 that no line-ending attribute applies to any staged file (check 7 covered only a global
> attributes file); the footprint gains the credential a sign-in may store. The commands were not run.
>
> **Corrected again 2026-12-02, after the first run stopped at §1 check 4** (report
> `records/cc/reports/cc_report_research_repository_stopped.md`), by the same checking sitting (entry 1423). Cause,
> established by running the guard's own `decide()` on this file's commands in the container with Windows path rules
> (Python 3.13 `ntpath`; the Python version on the user's machine was not checked, but this reproduces
> the refusal the first run met word for word): the guard reads `/c/s/ms-antigravity` as a relative path, so as inside `C:\s\MS`, and
> refuses `ls` on it; written `C:/s/ms-antigravity` it is outside and admitted. `find` is not a guarded utility, so
> checks 5 and 6 would not have been refused (they were refused only as part of one call with `ls`). The first check missed a second refusal: act 4's `git status`, refused whatever
> its path. **Corrected:** every research-folder path spelled `C:/…`; act 4's `git status` proof replaced by three
> `git ls-files` forms; the stopped-run report renamed so the first one is not overwritten. Every command in this
> file was put through the guard's `decide()` afterwards: none refused. The commands were not run.

## 0. What this file is, and why

The user ruled at 16:41–16:43 on 2026-12-02 (Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_12_02_research_protection_sitting.md`): the external research folder
`C:\s\ms-antigravity` stays where it is and becomes its own git repository, pushed to the private GitHub repository
`https://github.com/slimvince/ms-antigravity`, which the user created empty. Everything in the folder is tracked,
the PDFs and their extracted texts included, **except `temp_pdfs/large_dump.txt`**, which is over GitHub's 100 MB limit
for one file.

**What this run touches**, and nothing else: inside `C:\s\ms-antigravity`, a new `.git` directory and a new file
`.gitignore`; the remote repository `slimvince/ms-antigravity`; in `C:\s\MS`, one blob written into the object store by
the pin (§1 check 3) and one new, uncommitted report file (act 7); and, if the user signs in at §1 check 8, the GitHub
credential Git's credential manager stores for him. **No file in `C:\s\MS` is committed or pushed by
this run, and no existing file anywhere is edited, moved or deleted.** The report is landed by the next landing run.
**The user does not run Antigravity or edit anything in `C:\s\ms-antigravity` while this runs**; a file changed between
§1 check 5 and act 4 makes the count proof fail.

**What this file does NOT do.** It changes no specification, no algorithm, no measured value and no corpus. It
ratifies nothing and writes no recommendation, no decisions-register entry and no open-items row.

**Long commands.** `git add`, `git commit` and `git push` over this folder run for longer than the VS Code extension's
15-second stall detector allows, so they run through PowerShell `Start-Process … -Wait`, which `CLAUDE.md`'s bash-rules
section names as isolated from those rules. Their exit codes are not exposed; each is proved by the check that follows
it. The Bash tool stops a call after 2 minutes unless told otherwise: run acts 3 and 4 with the tool's `timeout` set to
600000, and act 5 as act 5 says. **Every shell path to the research folder is written `C:/s/ms-antigravity`, never
`/c/s/ms-antigravity`:** the guard hook (`tools/audit/shell_read_guard.py`) admits a path outside `C:\s\MS` only when
it can see it is outside, and it reads a `/c/…` path as relative, so as inside the repository (this is what stopped
the first run at §1 check 4). Git Bash, `find` and git all accept the `C:/` form. Every other shell command carries `; echo "exit:$?"`, and long output goes to a file in your scratchpad, read with
the Read tool. Below, `<S>` is your scratchpad directory written as a Windows path (for PowerShell) and `<s>` the same
directory as a Git Bash path.

**ON ANY STOP: restore nothing and delete nothing.** Report what was done up to the stop.

## 1. First checks

0. **The banner** records a check by a Cowork sitting other than the one that booted on entry 1421. Missing: STOP.
1. **The start time.** `date -Iseconds; echo "exit:$?"`.
2. **The analysis repository is where the writing side left it**, with the Read tool: `C:\s\MS\.git\HEAD` reads
   `ref: refs/heads/master`; `C:\s\MS\.git\refs\heads\master` and `C:\s\MS\.git\refs\remotes\origin\master` both read
   `9a3a154692a474bd6c10f03fb58bf200d1ddd52a`. Anything else: STOP. (This run commits nothing there; the check is
   that no other run is in progress.)
3. **The pin.** Declare that this file was read before it was pinned;
   `git -C /c/s/MS hash-object -w records/cc/instructions/cc_instruction_research_repository_2026_12_02.md; echo "exit:$?"`.
   Note the hash.
4. **No repository exists yet.** `ls -A C:/s/ms-antigravity > "<s>/root.txt"; echo "exit:$?"`; read the file: it holds
   no line `.git` and no line `.gitignore`. Otherwise STOP.
5. **The file count, measured.** `find C:/s/ms-antigravity -type f | wc -l; echo "exit:$?"`. Call the number **N**. (The checking sitting's
   listing found 1,259; a different number is not a stop by itself, but report it.)
6. **Only one file is over 50 MB.** `find C:/s/ms-antigravity -type f -size +50M; echo "exit:$?"` prints exactly one
   path, `C:/s/ms-antigravity/temp_pdfs/large_dump.txt`. Otherwise STOP.
7. **No global setting would alter or hide content.** `git config --global --get core.excludesFile; echo "exit:$?"`
   and `git config --global --get core.attributesFile; echo "exit:$?"`: report what each prints. (A global ignore file
   is caught by act 4's check whatever it holds; an attributes file that sets line-ending conversion is not, so if the
   second prints a path, read that file with the Read tool and STOP if any line in it sets `text`, `eol` or `crlf`.)
8. **The remote is empty.** `git ls-remote https://github.com/slimvince/ms-antigravity.git > "<s>/remote_before.txt" 2>&1; echo "exit:$?"`:
   `exit:0` and the file is empty. A sign-in window may open the first time; the user signs in there. Anything else
   (an error, or any ref listed): STOP.

## 2. What you read

This file first, alone. `CLAUDE.md` is loaded as a memory file; not read again; if absent, STOP. `DEFECT_TYPES.md`
whole, for the self-check. Nothing else beyond what an act names.

## 3. The acts

1. **Create the repository and set it so that stored bytes equal the bytes on disk.**
   - `git init C:/s/ms-antigravity; echo "exit:$?"`
   - `git -C C:/s/ms-antigravity symbolic-ref HEAD refs/heads/main; echo "exit:$?"`
   - `git -C C:/s/ms-antigravity config core.autocrlf false; echo "exit:$?"`
   - `git -C C:/s/ms-antigravity config core.safecrlf false; echo "exit:$?"`
   - `git -C C:/s/ms-antigravity remote add origin https://github.com/slimvince/ms-antigravity.git; echo "exit:$?"`
   Each prints `exit:0`. Then `git -C C:/s/ms-antigravity config --get core.autocrlf; echo "exit:$?"` prints `false`.

2. **The ignore file.** With the Write tool, create `C:\s\ms-antigravity\.gitignore` with exactly these two lines, LF
   line endings, ending with a newline:
   ```
   # Over GitHub's 100 MB limit for one file; ruled out of git 2026-12-02 (cowork_rulings_2026_12_02_research_protection_sitting.md).
   /temp_pdfs/large_dump.txt
   ```

3. **Stage everything.**
   `powershell.exe -Command "Start-Process git -ArgumentList '-C','C:\s\ms-antigravity','add','-A' -Wait -NoNewWindow -RedirectStandardOutput '<S>\add_out.txt' -RedirectStandardError '<S>\add_err.txt'"; echo "exit:$?"`.
   Read `add_err.txt`: any line beginning `fatal:` or `error:` is a STOP.
   **The proof that stored bytes will equal the bytes on disk:**
   `git -C C:/s/ms-antigravity ls-files --eol > "<s>/eol.txt"; echo "exit:$?"`, then
   `grep -v -c 'attr/ ' "<s>/eol.txt"; echo "exit:$?"` prints `0` (and `exit:1`). A line without `attr/` followed by a
   space carries a line-ending attribute from some attributes file: STOP.

4. **The commit.** With the Write tool, create `C:\s\ms-antigravity\.git\RESEARCH_COMMIT_MSG.txt` holding exactly one line:
   `research: the external research compilation as of 2026-12-02 (temp_pdfs/large_dump.txt left out)`.
   Then
   `powershell.exe -Command "Start-Process git -ArgumentList '-C','C:\s\ms-antigravity','commit','-q','-F','C:\s\ms-antigravity\.git\RESEARCH_COMMIT_MSG.txt' -Wait -NoNewWindow -RedirectStandardOutput '<S>\commit_out.txt' -RedirectStandardError '<S>\commit_err.txt'"; echo "exit:$?"`.
   **The proof:**
   - `git -C C:/s/ms-antigravity log --oneline > "<s>/log.txt"; echo "exit:$?"`: exactly one line, ending with the
     subject above. Note the commit's full hash: `git -C C:/s/ms-antigravity rev-parse HEAD; echo "exit:$?"` — **the
     research commit**.
   - `git -C C:/s/ms-antigravity ls-files | wc -l; echo "exit:$?"` prints **N** (the N files on disk, plus
     `.gitignore`, minus the one file left out).
   - Nothing untracked: `git -C C:/s/ms-antigravity ls-files --others --exclude-standard > "<s>/untracked.txt"; echo "exit:$?"`:
     the file is empty.
   - Nothing modified or deleted since staging: `git -C C:/s/ms-antigravity ls-files --modified --deleted > "<s>/modified.txt"; echo "exit:$?"`:
     the file is empty.
   - Exactly one ignored file: `git -C C:/s/ms-antigravity ls-files --others --ignored --exclude-standard > "<s>/ignored.txt"; echo "exit:$?"`:
     the file holds exactly one line, `temp_pdfs/large_dump.txt`.
   Any other line in any of the three files is a STOP. (`git status` is refused by the guard hook, `CLAUDE.md`
   Conventions, D-253; these three `ls-files` forms answer the same three questions.)
   Anything else: STOP.

5. **The push.**
   `powershell.exe -Command "Start-Process git -ArgumentList '-C','C:\s\ms-antigravity','push','-u','origin','main' -Wait -NoNewWindow -RedirectStandardOutput '<S>\push_out.txt' -RedirectStandardError '<S>\push_err.txt'"; echo "exit:$?"`.
   Run it with the Bash tool's `run_in_background` option, then read its output with the tool until the command has
   ended; do nothing else meanwhile. Then read both files; any line beginning `fatal:`, `error:` or `remote: error` is a
   STOP.

6. **The proof that GitHub holds exactly what was committed.**
   - `git ls-remote https://github.com/slimvince/ms-antigravity.git > "<s>/remote_after.txt" 2>&1; echo "exit:$?"`:
     the file lists `refs/heads/main` (and `HEAD`, if shown) at **the research commit**, and no other branch.
   - `git -C C:/s/ms-antigravity rev-parse origin/main; echo "exit:$?"` prints the research commit.
   - `git -C C:/s/ms-antigravity count-objects -vH; echo "exit:$?"`: report `size-pack`.
   Anything else: STOP.

7. **The report**, `C:\s\MS\records\cc\reports\cc_report_research_repository_<the first ten characters of the research commit>.md`,
   written with the Write tool and **not committed**: §1's results as printed (N, the pin's hash, what check 7 printed);
   acts 1 to 6's results (exit codes, the one line of `ignored.txt` and that `untracked.txt` and `modified.txt` are empty, the log line, the `ls-remote` lines in full,
   `size-pack`); the research commit by full hash; every departure declared; a sentence that no recommendation is
   written; the self-check (`CLAUDE.md`'s last section: re-read `.gitignore` and the report against the guiding
   principles, the conventions and `DEFECT_TYPES.md`); every value with its command; the start time and
   `date -Iseconds` before the report. Then the pin again:
   `git -C /c/s/MS hash-object records/cc/instructions/cc_instruction_research_repository_2026_12_02.md; echo "exit:$?"`
   equals the hash noted at §1 check 3.

## 4. The closing message

The research commit by full hash; that `https://github.com/slimvince/ms-antigravity` holds `main` at it, proved by
`ls-remote`; N; the one ignored file; the report's path, uncommitted. Last sentence exactly: *"The research repository
is pushed. Nothing in C:\s\MS was committed; the report waits for the next landing run."* If the run stopped, say at
which step and why, write the report to
`C:\s\MS\records\cc\reports\cc_report_research_repository_stopped_second_run.md` (uncommitted; the first run's
`cc_report_research_repository_stopped.md` already exists and is not touched), and end instead: *"The research
repository run stopped as the report says."*

## 5. Stop conditions

STOP and do nothing further except §4 when: the banner lacks its check; any §1 check fails; any expected result in
§3 does not appear; a push cannot be verified; this file seems to conflict with `CLAUDE.md` or itself.
