# CC instruction: run 10 of the fix plan: the bounded span's four settings graded, the bounded span built with them adjustable (the part a user would notice held), D-011 and D-020 in the register, run 7's diagnostic flags proved, the DCML grader's three spellings and key column

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** Every subagent runs on `model: opus`.
> **Parallel by design** (the user's rule of 2026-12-18, 22:28; rules in force §1 item 28). After the first checks, one
> landing commit and act 2's baselines, **five pieces start in one message** (act 3: S, R, T, G, B1). **Kept in
> sequence, and why:** the build's three parts depend on each other (B1, then B2 on B1, then B3 on both); the C++
> patches are applied one at a time in the main tree (one build folder; each commit is proved on the state it lands
> on); the old-state builds of act 5 use a second build folder; S's DCML numeral and key columns wait for G; the
> timings (act 7) run with nothing else running; two reviewers close the run.
> **What the user decided, and what this run is checked against** (the rulings log
> `records/cowork/rulings/cowork_rulings_log.md`, entry of 2026-12-24 09:28, which lands in act 1, answering
> `records/cowork/fix_plan/surface_run9_rulings_2026_12_24.md`):
> - **Q1 (a):** *"Compare the alternatives first, and build with the settings adjustable. Nothing you would notice is
>   committed until you choose."* Every alternative of the four settings (the stop test, the growth step, an empty step,
>   the safety limit) is graded against the human analyses and the whole-score reading (piece S); the bounded span is
>   built with the four as settings (D-035, live: *"every cost-driving choice is a setting, never a hardcoded
>   constant"*) (pieces B1, B2, B3). **B1 and B2 change nothing a user sees and are committed; B3, which does, is built,
>   proved and held** as a patch for the commit run that follows the user's choice.
> - **Q2 (a):** D-020's "no cache of its own" part is marked superseded by the ruling of 2026-12-21 11:45 (the record
>   cache), as D-011's no-caching half is; the decisions register only (piece T).
> - **Q3 (a):** the code run 7 changed behind ten developer-only diagnostic flags (B2, most of B5) gets a
>   before-and-after check on the 20 chorales, old build against current (piece R; OI-432).
> - **Q4, no objection (Part B):** the D-011 register change (run 9's held T-1) lands with
>   `tools/audit/decisions/retired_subject_moves.json` regenerated; D-030's stale note removed; `ARCHITECTURE.md`'s D-011
>   paragraph reworded as quoted in T's brief (piece T); the DCML grader reads `It`, `It/ii` and `N`, and its local-key
>   column is established (piece G; OI-438); run 9's register lines and OI-442 (landed in act 1).
> - **Decided, never presented as open:** a selection's analysis grows beyond the selection for evidence until its
>   reading converges, with a safety limit and a cut-off result marked (D-030, D-260 to D-265; the user, 2026-12-22
>   22:28); the whole score is analyzed only on an explicit request (the batch tool, the gate, select all; the user's
>   requirement of 2026-12-22, 21:24 to 22:28); Tune selection and the chord track are greyed out unless a passage or a
>   single note is selected (2026-12-23 17:52 Q3 (a), OI-437). What MuseScore does for an end user is weighed only on
>   the end user's situation (2026-12-23 10:22). This run recommends no setting: it reports figures (rule 14).
> **The rule for every commit of this run:** a C++ change is committed only if the analysis outputs are unchanged
> (act 2's baselines, rule 12) and the suite holds; a Python or text change only if a fresh a8 is byte-identical to the
> a8 of the state it lands on. Anything that would move an output, an a8 figure or a golden is **held** with its
> figures, for the user.
>
> **Checked before release by the writer:** the register edits pass the four register checks on a clone at
> `c13a884268`; every blob below was read on the computer after landing.
> **Fresh reader's check:** done 2026-12-24 by three fresh readers (fidelity, measurement validity, executability) and one corrections reader; every first-kind point is corrected.

**This instruction's path** is `records/cc/instructions/cc_instruction_fix_plan_run10_2026_12_24.md`. **Run 9's
instruction** (`records/cc/instructions/cc_instruction_fix_plan_run9_2026_12_23.md`) and **run 9's report**
(`records/cc/reports/cc_report_fix_plan_run9_2026_12_23.md`, with `records/cc/reports/run9/`) are cited below.

## 0. Positions

Phase 5 of 5 (the fix plan); the bounded-span build and group 1 of 5 (measurement); run 10 of the fix plan; paste 1 of
1 for this run. Pieces: 7 subagent pieces (S, R, T, G, B1, B2, B3). Acts: 9.

## 1. Rules (they bind the session and every subagent)

1. **What may change in the repository:** act 1's files, as they are on disk, never edited; each committed piece's
   patch (the files its heading in §4 names, new test files under `tools/tests/`, `src/composing/tests/` or
   `src/notation/tests/` as its brief says); the report and `records/cc/reports/run10/`. **Never changed after act 1:**
   `src/` (except B1's and B2's named files; B3 is never committed), `tools/robust_stop/`, `tools/corpus/`,
   `tools/dcml/`, `tools/reports/`, `tools/notation_seams/`, `tools/joint_estimator/`, any golden or snapshot
   expectation, any committed fitted table, weight, calibration map, split registry, fold assignment or baseline JSON,
   `docs/`, the specifications (`ARCHITECTURE.md` only in T's one paragraph), `STATUS.md`, `OPEN_ITEMS.md`,
   `open_items/`, and the decisions register (except T's named files). No pinned test value is changed. A fix that
   would need anything on this list is `held` and says why.
2. **Never stage** `tools/audit/claude_md_finer_archive.json` (modified, not yours), any untracked file this
   instruction does not name, or any path not named here. Stage each file by its own path; never `git add -A` or a
   folder.
3. **The working-tree read rule** (`docs/rules/bash_rules.md`, CLAUDE.md): read files with the Read and Grep tools;
   the shell is for `git`, builds, tests, `python` on the scripts this run names or writes (and `python -c` for
   copies), `date`, `mkdir`, `tasklist` and PowerShell `Get-Process`. The hook (D-253) refuses `git status`, `git diff
   … HEAD` and shell reads of working-tree paths: use `python tools/audit/changed_paths.py` where a status is needed,
   and write any helper (hashing, listing, comparing folders, copying) as a scratchpad script that takes paths as
   arguments. **Byte-identity** of a8 files and analysis outputs is compared after replacing CRLF with LF on both
   sides. **Paths read from a command's output are stripped of a trailing carriage return before use.** Every command
   that may return non-zero ends with `; echo "exit:$?"`; large output goes to a scratchpad file, read with the Read
   tool. A run or build that may pass ten minutes starts in the background, its output to a scratchpad file, and is
   waited for until its exit line. Set `PYTHONDONTWRITEBYTECODE=1` for every Python run.
4. **A search for a caller, reader or writer** uses `git grep` (the Grep tool hides the nine tracked `tools/cc_*`
   files), over `src/` and `tools/` (outside `tools/audit/`, unless a brief names it).
5. **A surprise is a STOP for its patch or measurement, not for the run** (#13): a patch that does not apply, a build
   that fails, a test that fails, a file outside its list, an instrument that fails its own validation, or code that
   contradicts a premise stated here. **The restore:** `git checkout HEAD -- <path>` per changed path; for each new
   file `git rm --cached -q -- <path>` if staged, then `os.remove` by a scratchpad script; then `git diff --cached
   --name-only` and `changed_paths.py` show none of its paths; for a C++ patch, rebuild the targets of first check 8 and
   confirm the suite's lines equal the last committed ones. It is recorded as **held** (or, for a measurement, as
   **not established**) with what it found, and the session goes on. A conflict is any output line containing `with
   conflicts`, or any record of `changed_paths.py`'s output whose two-character status code contains `U`. **On any
   STOP for the run after act 2**, remove every worktree under `C:/w10/`, `git worktree prune`, and remove `C:/w10`
   and `C:/b10`. **A STOP for the run:** a first check that fails, the landing failing, or the start state's suite
   failing. **A mistake in a piece's own new test** (a bar this instruction sets for itself, as in run 9): when a
   patch's only failure is in a test file the patch itself adds, and reading shows the mistake is in the test, not in
   the code it tests, one fresh subagent (`model: opus`) gets the brief, the patch, the failure and HEAD and corrects
   only that test file; the corrected test must still fail on the code before and pass after; two fresh reviewers
   (`model: opus`, in one message) each confirm in writing that the failure was the test's and that the correction
   weakens no check, before the commit; the report shows the corrected lines. Any other failing test is held as above.
6. **Subagents.** Start each with the Agent tool, `model: opus`; act 3's five in one message; act 8's two in one
   message. Give each only: its piece's name; the landing's hash; this instruction's path
   (`C:\s\MS\records\cc\instructions\cc_instruction_fix_plan_run10_2026_12_24.md`); the absolute paths of its scratch
   folder `<scratchpad>/<piece>/` and, for a code piece, its worktree `C:/w10/<piece>` (forward slashes everywhere);
   **S**, **R** and **B1** also get `<scratchpad>/F/sample20.txt` and `<scratchpad>/bin/`; **B1**, **B2** and **B3**
   also get their own build folder `C:/b10/<piece>` and the local commits they build on (§4); reviewers get what their act names. It reads this instruction's §1, its own brief
   in §4 (find the heading `### <piece> —` with the Grep tool, then read to the next heading with the Read tool's offset
   and limit), and what its brief names.
   - **Before it changes or measures anything** it writes `<scratchpad>/<piece>/prediction.md` (#17b): what it will
     change or measure, its premises (each marked verified, with the evidence, or unverified), and what it expects to
     find, with figures where it can; it does not edit that file afterwards.
   - **It never writes in the main tree** (`C:\s\MS`), never commits there and never pushes. **B1, B2 and B3 build only in
     their own build folder** `C:/b10/<piece>`, configured as act 5 step 1 configures `C:/b10/old` (OI-440), for their
     own proofs; the other pieces do not build. **Its load quota** (rule 10):
     T and G run no analysis process; R one at a time; B1, B2 and B3 one at a time for their own proofs; S up to the
     share act 6 gives it. **Priority:** the session's suites and proofs come first; S, R and the B pieces' own runs
     give way so that rule 10's K is never passed (with K = 1, they wait). It never runs `ninja_build_rel`'s executables. Every command uses absolute paths or `git
     -C`; a background shell first changes to the piece's scratch folder. Rule 9 applies to its runs too.
   - **It returns only:** its patches `<scratchpad>/<piece>/<piece>-<n>.patch`, in order, each with a one-line
     subject, the files it touches, the items it closes, whether it is neutral, and the commands that prove it (each
     writes nowhere but `<scratchpad>`); its findings files; the path of its prediction; any STOP; its notes.
   - **Its patch:** `git -C <worktree> add -N <each new file>` then `git -C <worktree> diff --binary <base> > <patch>`.
   - **Tests:** a fix that changes behavior gets a test in a new file and says what the test gives on the code before
     (it must fail there) and after. A test of an API the patch itself adds cannot compile on the code before; it is
     exempt from the fail-before step, and the report lists it as such. A new test file is added to its folder's
     `CMakeLists.txt`, which is then among the piece's files.
   - **The worktrees hold no ignored data** (`tools/corpus/`, `tools/dcml/`, `tools/reports/`, the When in Rome
     clone): a piece may **read** them in the main tree, writing only under `<scratchpad>/<piece>/`.
7. **Words.** American English. Name a function, type or field only after reading its declaration.
8. **Every commit** is pushed at once, and the refs are checked (`git rev-parse HEAD` equals `git rev-parse
   origin/master`).
9. **`run_bach_preset.py` writes a report into `tools/reports/`** on every run. After each run of it, by the session
   or a piece, a scratchpad script moves every `tools/reports/bach_*.json` not in the start listing into the run's own
   scratch folder, before any listing is compared; the report says how many were moved. `run_validation.py` is run
   only with `--output` under `<scratchpad>`.
10. **Load:** at most **K** analysis processes run at once across the whole session, counting every
    `batch_analyze.exe` and test executable, the pieces' quotas (rule 6) included; `run_bach_preset.py` is run with
    `PYTHON_CPU_COUNT` set to the processes it may use. Before each build in `ninja_build_rel`, no process from
    `ninja_build_rel` is alive (PowerShell `Get-Process | Where-Object Path -like '*ninja_build_rel*'`). A timing is
    valid only when nothing else runs; every other figure records the load it ran under.
11. **The analysis is run on the whole score only where a step here says so explicitly** (the baselines, the proofs and
    the suite, the three-preset check once, S's reference decodes and re-runs, R's runs, act 5's builds' runs, and act
    7's timing runs). Every such run is listed in the report's §6 with its wall time.
12. **What is compared** wherever this instruction says the outputs are unchanged: every `*.ours.json` (and
    `*.music21.json`, if written) byte for byte after CRLF→LF, and the same set of file names; `corpus_manifest.json`
    after removing its `timestamp`, `git_hash`, `batch_analyze` (exe) and `joint_inference_dir` fields; the
    `--dump-fullspine` outputs after removing `wallTimeLegacyMs`, `wallTimeDecodeMs` and the manifest's per-file
    `sha256` and `size` for them; against the committed `tools/corpus/<preset>/` manifest, also without its
    `inference_arm_*` fields; the **legacy dump outputs** (`records/cc/reports/run9/R_legacy_dump.py`'s command) as
    run 9's R compared them (`records/cc/reports/run9/R_compare_dumps.py`); every `--span-study` output after removing
    every field whose name ends in `Ms`; everything else strictly.
13. **The proof scheme** (as run 9's rule 13): each C++ patch is proved by the suite, **one** Baroque joint pass, the
    Baroque legacy pass, and the legacy dump command on the 20 chorales, each against act 2's baselines; Jazz and
    Default joint passes once after the last C++ commit (D-003); Python and text patches by the suite and a8 only.
14. **Figures, not choices.** No piece and no part of the report recommends a value for any of the four settings or
    chooses between the alternatives; the report gives the figures and their intervals, and the user chooses (Q1 (a)).
15. **Unattended.** The user is away from the computer during this run and reads only the project chat on a phone. The
    run asks no question while it runs: anything that would need the user is **held** with its figures and goes into
    the report's §9; the run then goes on with everything that does not depend on it.

16. **Cut-offs for the unattended run:** S's re-run of run 9's study (S item 1's fallback) and S's (iii) re-run (S item
    2) each have a budget of 8 hours of wall time; past it, what is done is reported and the rest is **not
    established**. Act 7 waits for act 6 only within that budget.
    **`--k` is never below 1.**

## 2. Reads and first checks

**Reads (the session, before act 1):** `CLAUDE.md` and `STATUS.md`; this instruction whole;
`docs/rules/bash_rules.md`; block (A) of `docs/rules/gate_and_preset_policy.md`; `BUILD_AND_TEST.md`; run 9's report
§2, §3, §5, §6, §8 and §9; `records/cc/reports/run9/S_commands_run9.md`; `records/cc/reports/run8/I_callers.md`;
`cowork_bounded_context_design.md` §3 and §4; `open_items/OI-210.md`, `OI-212.md`, `OI-432.md`, `OI-437.md`,
`OI-438.md`, `OI-442.md`.

**First checks, by the session, in order; any that fails is a STOP:**

0. `date -Iseconds; echo "exit:$?"`, `python --version; echo "exit:$?"` and `echo "$NUMBER_OF_PROCESSORS"`: write all
   three in the report. **K** is `NUMBER_OF_PROCESSORS` less 2, at least 1 and at most 8.
1. This file's banner records the fresh reader's check and does not read `PENDING` (apart from this line); the banner's check line is one line. The line
   `## 4. The pieces' briefs` is line 388.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `c13a884268` (full hash
   `c13a8842687772fc00c35060a64bbe992efe6e5b`), and `git log -1 --format=%s` begins `report: run 9 of the fix plan`.
   Record it: **the start commit**.
3. `python tools/audit/size_cap_check.py; echo "exit:$?"` and `python tools/audit/upstream_push_disabled_check.py;
   echo "exit:$?"` each exit 0.
4. `git hash-object -w` on this instruction: write its result in the report.
5. `git hash-object` gives these blobs on disk, each in its own call:

| Path (on disk) | State | Blob |
|---|---|---|
| `OPEN_ITEMS.md` | modified | `90330213a6957dc25ed1150764c6d7ca786483cf` |
| `open_items/OI-210.md` | modified | `9439c52e4f5d5912d9e776f81e392e42bacdf4a3` |
| `open_items/OI-212.md` | modified | `dd4ed63808b33230449220e1f383d768b51b7aeb` |
| `open_items/OI-215.md` | modified | `80471f5e5498b73399fb5f9900e3864cf4e124f2` |
| `open_items/OI-227.md` | modified | `2b17d6dde277deb5ed75fbad76d5522f841cfcef` |
| `open_items/OI-426.md` | modified | `c240f7ad4c1166b1e2236140095f99904e030a7c` |
| `open_items/OI-430.md` | modified | `e83adb7c21f775ab802d1bf5872377ace96935ff` |
| `open_items/OI-432.md` | modified | `533995a8ea333541de6a19c3b695e3a82c267300` |
| `open_items/OI-437.md` | modified | `e86f4d0f4fb4889c55c80b412d4e6fb65b922b52` |
| `open_items/OI-438.md` | modified | `438319ee1418dc0dd65ff67bb2b5d92c83972ac7` |
| `open_items/OI-442.md` | new | `427543e1f6df9f5331b251459ce16decc075bf50` |
| `open_items/register_check.json` | modified | `56c99ee8f6c017ae892bc0732bd690974ec2847e` |
| `records/cowork/fix_plan/surface_run9_rulings_2026_12_24.md` | new | `0ce6a7e218efa7c7d158f341ca420cf84d51e5c9` |
| `records/cowork/progress.md` | modified | `0144d7cb4bffcea0122580d55ab3c7056f25dd7b` |
| `records/cowork/rulings/cowork_rulings_log.md` | modified | `949e9a0c5a0709b6884f820d71139c33472e4533` |
| `tools/audit/nongating_apparatus_rows.json` | modified | `6e237db39927b274145842c47ea61053517da18b` |

6. `git ls-files -m` lists exactly the table's `modified` paths and `tools/audit/claude_md_finer_archive.json`; `git
   ls-files -o --exclude-standard -- src/ tools/ records/cowork/ records/cc/instructions/ OPEN_ITEMS.md open_items/
   docs/rules/` lists exactly this instruction, the table's `new` paths, and the run-1 strays
   `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` and
   `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx` (any other untracked path under those folders is
   listed in the report and left alone; it is a STOP only if it is under `src/` or `tools/` outside `tools/audit/`).
   The register checks pass, each in its own call: `python tools/audit/register_lint.py; echo "exit:$?"` (exit 0, 442
   row IDs); `python tools/audit/index_status_lint.py --check; echo "exit:$?"`; `python
   tools/open_items_split_check.py > "<scratchpad>/oisc.txt" 2>&1; echo "exit:$?"` (last line beginning `OVERALL
   PASS`; then `open_items/register_check.json` is still check 5's blob); `python
   tools/audit/gen_nongating_apparatus_rows.py --check; echo "exit:$?"`.
7. **The preset premise (D-003):** every `tools/corpus/baroque/*.ours.json` equals its Jazz and Default namesakes once
   the top-level `"preset"` key is removed, into `<scratchpad>/G0/presets_check.txt`. A difference is not a STOP, but
   every C++ patch is then proved on all three presets (act 2 then also makes the Jazz and Default joint baselines),
   and the report says why.
8. **The start state is built and green:** build `composing_tests`, `notation_tests`, `pipeline_snapshot_tests` and
   `batch_analyze` as `BUILD_AND_TEST.md` says (Git Bash, a scratch `.bat` that calls `vcvars64.bat` then `ninja` on
   the targets; background, waited for). Then run, at most K at once, each in the background to its own scratchpad
   file: `composing_tests.exe`; `notation_tests.exe`; `pipeline_snapshot_tests.exe` as K shards
   (`GTEST_TOTAL_SHARDS=K GTEST_SHARD_INDEX=i`, each with `--gtest_print_time=1`); every `tools/test_batch_analyze_*.py`
   at HEAD, each with `--batch-analyze ninja_build_rel/batch_analyze.exe --repo-root .`; `python -m unittest discover
   -s tools/tests -p "test_*.py"`; `python -m unittest discover -s tools -p "test_dcml_parser.py"`. Record each pass
   line, with its count, and each wall time into `<scratchpad>/G0/start_lines.md`: **the start lines** (these runs are
   **the suite**). Any failure is a STOP.
9. **The fingerprints and the a8 start:** hash every `tools/corpus/*/*.ours.json` into
   `<scratchpad>/G0/ours_hashes_start.json` (17,644 files); list (relative path, size, modification time) every file
   under `tools/corpus/`, `tools/dcml/` and `tools/reports/` into `<scratchpad>/G0/ignored_listing_start.json`. Run a8
   (block (A)'s first command) with `--out-dir <scratchpad>/G0/a8_start`, then `python tools/robust_stop_diff.py
   --candidate <scratchpad>/G0/a8_start > <scratchpad>/G0/diff_start.txt 2>&1; echo "exit:$?"`: exit 0, `OVERALL:
   PASS`, and every preset's `runs:` line ends `(+0 / -0)`.

## 3. The acts, in order

### Act 1 — land the Cowork records and this instruction

Stage exactly the paths of check 5's table and this instruction; `git diff --cached --stat` shows those and no other.
Commit with the subject `record: the user's answers of 2026-12-24 09:28 (grade the four growth settings and build the
bounded span with them adjustable; D-020 superseded in part; run 7's diagnostic flags proved; Part B), the surface
after run 9, run 9's register lines with OI-442, and run 10's instruction`, push, check the refs. Record **the
landing**.

### Act 2 — the worktrees, the binary copy and the baselines

1. **The worktrees:** `mkdir -p C:/w10`, then for each of S, R, T, G and B1 `git worktree add --detach "C:/w10/<piece>"
   <the landing>; echo "exit:$?"`. Make `<scratchpad>/<piece>/` for S, R, T, G, B1, B2, B3 and `<scratchpad>/F/`.
2. **The start copies:** copy `ninja_build_rel/batch_analyze.exe`, `composing_tests.exe`, `notation_tests.exe`,
   `pipeline_snapshot_tests.exe` and every DLL beside them to `<scratchpad>/bin/`; `"<scratchpad>/bin/batch_analyze.exe"
   --help > "<scratchpad>/bin/help.txt" 2>&1; echo "exit:$?"` exits 0, else STOP.
3. **The baselines,** with `<scratchpad>/bin/batch_analyze.exe` and `PYTHON_CPU_COUNT=K`: the Baroque joint pass
   (`python tools/run_bach_preset.py --preset Baroque --batch-analyze <scratchpad>/bin/batch_analyze.exe --output-dir
   <scratchpad>/F/start/baroque --joint-inference C:/s/MS/tools/joint_estimator`) compared with `tools/corpus/baroque/`
   (rule 12; a difference is a finding, not a STOP); the Baroque legacy pass (the same without `--joint-inference`)
   into `<scratchpad>/F/start_legacy/baroque`. **The 20 chorales:** run 9's list (`records/cc/reports/run7/
   act2_baseline_summary.md`) into `<scratchpad>/F/sample20.txt`, the scores copied into
   `<scratchpad>/F/sample20_corpus/`. **The legacy dump baseline:** `records/cc/reports/run9/R_legacy_dump.py` with
   `<scratchpad>/bin/` twice, identical (rule 12), the first being the baseline. Record each wall time in
   `<scratchpad>/G0/act2_times.md`. Then the listing and the fingerprints (check 9) are unchanged.

### Act 3 — five pieces at once

**Act 3 starts when act 2 is complete.** Start, in one message, five fresh subagents (`model: opus`): **S, R, T, G,
B1**. Each is given only rule 6's items. T's and G's patches go to act 4; B1's to act 4 and then B2 starts (act 4);
R's commands go to act 5; S's runs are its own (act 6).

### Act 4 — the commits, in order of return; B2 and B3 in sequence

**For each patch** (T-1, G-1 …, B1-1 …, B2-1 …), in the main tree, one at a time:
1. Read the patch's diff whole; it touches only the files its piece's heading names, else held.
2. **A behavior test first:** if the patch adds one, run it on the code before; it must fail; restore (rule 5).
3. **A text or Python patch** (T, G): apply; the suite and a8 (byte-identical to the a8 of the state it lands on; **if
   G's a8 moves**, G's patch is held with the a8 figures before and after, for the user); T's generator and register
   checks (T's brief). **A C++ patch** (B1, B2): rule 10 first; apply; build the targets of first check 8; the suite,
   each count equal to the last committed count plus its new tests; then rule 13's passes against act 2's baselines,
   else held.
4. The patch's own commands. Commit with the subject prefixed `decisions (run 10, T): `, `fix (run 10, G): ` or
   `build (run 10, B1): ` / `build (run 10, B2): `, push, check the refs. **T's and G's commits wait while B3 is
   applied in the main tree (act 4b).**

**A conflict** with a patch committed since the landing: one fresh subagent gets that piece's brief, its patch and
HEAD, and remakes the patch on HEAD in a new worktree under `C:/w10/`; the remade patch is proved as new, and held only
if the remake fails.

**The build's order:** B1-1 is proved and committed (or held) first. **B2 starts** then: `git worktree add --detach
C:/w10/B2 HEAD`, one fresh subagent **B2** (rule 6). If B1-1 was held, B2 builds on it applied in its worktree as a
local commit, and B2 is then held with it. **B1-2** is decided after B2 is committed (or held): a fresh subagent with
B1's brief makes a new worktree `C:/w10/B1b` at HEAD (with B2's held patch applied as a local commit if B2 was held),
applies B1-2's patch there, builds in `C:/b10/B1`, and runs B1-2's reading check with B2's product mode; the
construction is chosen per run by the product mode's `"construction": "subpiece" | "reader"` field (B2 item 4). The
session then proves and commits, or holds, B1-2. **B3 starts** after that, in `C:/w10/B3` at HEAD (with any held B1 and B2 patches
applied there as local commits, named in B3's patch notes). B3's patch is **never committed** (act 4b).

### Act 4b — B3 held, with its proofs

In the main tree, with no other commit made while B3 is applied (T's and G's commits wait): if
B1 or B2 was held, apply their held patches first. **The guard test before:** apply only B3's guard test file and its
`CMakeLists.txt` line, build, run it: it must fail on HEAD's behavior (it compiles, since it uses only B1's counters);
restore and rebuild. **Then** rule 10 first; apply B3's whole patch; build the targets of first check 8; run the suite and record every line, including every failing golden
expectation (each test name, score and the expected and actual values, into `<scratchpad>/B3/held_suite.md`); run
B3's guard test (it must fail on HEAD without the patch and pass with it); run rule 13's Baroque joint pass and the
legacy dump command (the batch tool and the gate request the whole score explicitly, so both must equal act 2's
baselines). Then restore (rule 5) and rebuild, and confirm the suite's lines equal the last committed ones. Save the
patch as `records/cc/reports/run10/held/B3.patch` with `held/B3.md` (what it changes for a user, its proofs, the
golden lines that move, measured under B2's placeholder values, which are not a recommendation; that a note's
analysis asks for the note's bar, a choice not yet ruled; and that the commit run applies it with the settings the
user chooses). §9 also lists, as proposed open-items lines: T-3's ruled wording describing the producer before B1-1,
and `ARCHITECTURE.md:130`'s signature of `produceNotationRecord`, both stale once B1-1 is committed (rule 1 forbids
fixing them in this run).

**After act 4b's restore and the last C++ commit:** the Jazz and Default joint passes **once**, with HEAD's build, each equal to HEAD's own
Baroque pass once the top-level `"preset"` key is removed, with the same set of file names. **If it fails**, find the
first committed C++ patch at fault and revert it under act 8's revert rule, with its proof.

### Act 5 — run 7's diagnostic flags, old against current (Q3 (a))

Once R has returned its commands:
1. **The second build folder:** `git worktree add --detach C:/w10/old <the start commit>`; build only `batch_analyze`
   in `C:/b10/old` as run 9's act 5 built it (`records/cc/reports/run9/` report §5: `vcvars64.bat`, the configure line
   of `setup_and_build_fast.bat` with `-S C:/w10/old -B C:/b10/old`, the `muse` submodule cloned locally at its
   recorded commit if missing, `_deps/` copied from `ninja_build_rel/_deps/`, `-DFETCHCONTENT_FULLY_DISCONNECTED=ON`;
   OI-440), and copy the DLLs beside it. **The control:** each of R's commands with this build equals the same command
   with `<scratchpad>/bin/` (the start), else that command's proof is **not established**. Then check out the old state
   `bb9bb1dae7efcc5e9a44724f5324a96f99a68897` (run 9's report §5) and rebuild.
2. **Each of R's commands** with the old build and with the start build, compared by R's comparison script.
3. **Every difference is attributed and confirmed** as run 9's act 5 step 3 says (the commit from R's
   commit list, which extends `records/cc/reports/run9/R_commit_list.md` to the start commit, including `bdf3cbe4eb`
   and `4df1072099`; confirmed by building it and its parent; at most 8 builds; an
   unconfirmed attribution reported as such). A difference a commit's subject or finding intends is listed with it; a
   difference no commit intends is a **finding for the user**; nothing is reverted for it in this run.

### Act 6 — S's grading (S runs it; the session gives the load)

S's queue runs at `--k` = K less 2 (if K is below 4: K less 1; within rule 6's priority) while no timing runs; builds
may run alongside, so S's timing fields give only a relative cost under load, and the waiting times come from act 7. S's DCML numeral and local-key columns wait for G's
commit (or hold): with G committed, S grades them with HEAD's grader; with G held, S grades them with G's patch applied
in S's worktree (S's brief item 0) and marks them as from a held patch.

### Act 7 — the timings, alone

Once acts 4 to 6 are done and no subagent is running (no `batch_analyze.exe` or test executable alive, by
`Get-Process`), run, one after the other, with nothing else running, each three times: B2's `--span-study` product
mode (B2's brief item 4) with HEAD's build on run 9's cost sample (`records/cc/reports/run9/S_cost_lines.json`: 7
scores, 5 selections each), once per stop test and step (A and B; 1 and 2 bars), the empty-step rule E1 and the limit 32 (B2's placeholder, named as such; S's baseline has no limit, which B2 cannot set), and the whole-score decode of each score as run 9's act 7 measured it (`records/cc/reports/run9/S_commands_run9.md`
section 6). **If B2 was held**, the product mode is timed with B2's held patch built in `C:/b10/B2`, marked as such.
Record each line, the median and
the range of the three, the whole growth's time (not only its last step) against the whole-score decode, and say that
nothing else ran.

### Act 8 — two reviewers in one message, then the worktrees removed

Make `<scratchpad>/V1/` and `<scratchpad>/V2/`. Start two fresh subagents (`model: opus`) in one message. **V1**
reviews the measurements (S's tables and their establishment, R's comparisons and attributions, act 7's timings): is
each premise verified where it is claimed, is each figure quoted from a generated file, does each finding follow from
its evidence, does anything recommend a setting (rule 14), and is every whole-score run listed (rule 11). **V2**
reviews the commits and the held B3 (T, G, B1, B2, B3): does each change only what it should, does each behavior test
fail on the code before, is every output unchanged where it must be, does every caller of the producer state its span
(`git grep`), and does B3 leave any path that analyzes the whole score without an explicit request. Each writes
`<scratchpad>/<V>/review.md`, first-kind points apart from the rest. **A first-kind point on a commit:** `git revert
--no-edit <commit>; echo "exit:$?"`; on a conflict, `git revert --abort`, push nothing, and record it; otherwise run
that commit's proof on the result before pushing. **A first-kind point on a measurement** is recorded with the figure
it affects, which the report then marks as disputed. Then remove every worktree under `C:/w10/`, `git worktree
prune`, remove `C:/w10` and `C:/b10`.

### Act 9 — the evidence and the report

Copy into `records/cc/reports/run10/`: each piece's `prediction.md` and findings files (as `<piece>_…`); S's scripts,
tables (`S_settings_tables.md` and `.json`) and their establishment (not raw decodes); R's commands, comparisons and
attributions (not the outputs); `held/` (B3's patch and note, and any other held patch with its note); act 7's lines;
the two reviews; `G0/diff_start.txt`, `G0/start_lines.md`, `G0/act2_times.md` and `G0/presets_check.txt`. Run `python
tools/audit/size_cap_check.py; echo "exit:$?"`; stage the evidence by path.

Write `records/cc/reports/cc_report_fix_plan_run10_2026_12_24.md`: §1 the first checks and start lines (with wall
times); §2 the commits, with subjects, items closed and proofs, and every held patch and measurement not established,
with its cause and figures; §3 **the four settings** (S's tables: for each alternative and the main combinations, per
population, the figures of S's brief item 5 with their 95 % intervals and the paired differences; no recommendation,
rule 14); §4 **the build** (what B1 and B2 committed; what B3 holds and changes for a user, its proofs, the golden lines
that move, and the timings of act 7); §5 **run 7's diagnostic flags** (R and act 5); §6 every whole-score run (rule
11); §7 the reviews and what was reverted; §8 departures from this instruction; §9 **for the user**, in plain words:
what the four settings' figures show (for each, what each alternative does to precision against the human analyses and
the whole-score reading, and to waiting time, saying where unmeasured), what B3 will change when committed, what R
found, anything held and what it needs, anything that moved that was not expected, and the open-items lines this run
would change (proposed, not written). Stage the report, commit (`report: run 10 of the fix plan`), push, check the refs.

### What this run does not do

It commits nothing a user would notice (B3 is held), chooses no setting, changes no analysis output, regenerates no
fitted record, refreshes no golden, writes no open-items row or status, changes no rule of the gate, and does none of
the second re-baseline. How chords are admitted where fewer than two pitch classes begin (OI-215, OI-226, OI-227) is
not touched.

## 4. The pieces' briefs

### S — the four settings graded (measurement only; no repository file)

0. **The graders S imports.** `records/cc/reports/run8/S_tools/span_study_grade.py` and run 9's
   `S_dcml_grader_adapter.py` set `MAIN_TOOLS = Path("C:/s/MS/tools")`, used both for `sys.path` and for data roots.
   S copies them into `<scratchpad>/S/` and changes **only the `sys.path` insertion** to its worktree `C:/w10/S/tools`
   (at the landing), so a commit in the main tree cannot change S's graders mid-run; the data roots stay at
   `C:/s/MS/tools` (the worktree holds no ignored data). S passes every data root the imported modules would
   otherwise find relative to their own file (`a8_rebaseline_measure`'s corpus, `compare_rn.WIR_BASE_DEFAULT`,
   `dcml_parser.DEFAULT_SCORE_ROOT`) explicitly, pointing at `C:/s/MS/tools`, and checks this on one selection before
   the queue. For G's columns (item 5), S then applies
   G's committed or held patch in `C:/w10/S` and re-grades only those columns. S's executable is
   `<scratchpad>/bin/batch_analyze.exe` (the start build; run 9's growth mode is unchanged since).
1. **The data.** Run 9's study outputs: the growth runs under run 9's scratchpad
   `C:/Users/vince/AppData/Local/Temp/claude/s/821864855154/scratchpad/S/study/study` (its `S_commands_run9.md`, `SP`),
   read only. **If present**, establish them (before G is applied in `C:/w10/S`): the selection counts per population
   equal `records/cc/reports/run9/S_tables.json` (4,394; 7,162 analyzed of 7,177 drawn; 230), and run 9's corrected
   tables script (`records/cc/reports/run9/S_span_study_tables_corrected.py`) on them reproduces `S_tables.json`'s
   rule-A figures exactly. **If absent** (or not established), re-run run 9's sections 0, 1 and 4 (`--a8-summary` from
   `<scratchpad>/G0/a8_start/summary.json`) with S's executable and the same seeds, within rule 16's budget; the draw
   must reproduce `records/cc/reports/run9/S_study_draw.txt`, and the rule-A figures must equal `S_tables.json`'s,
   apart from timing fields and score-cap truncations (each listed); otherwise not established, and only that is
   reported. Each step's stored in-selection reading (with `rootPc`, `quality`, `romanNumeral`), its `empty` and
   `counted` flags and its time fields are the data.
2. **Population (iii) at step 1:** run 9 grew the large scores only by 2 bars. Re-run all 230 (iii) selections with
   `"steps": [1, 2]` (growth mode, S's executable, act 6's `--k`, within rule 16's budget). **Its establishment:** each
   selection's step-2 readings and stop equal run 9's (comparing readings, `empty`, `counted` and the stop, not
   `reusedReference`, `decodedForSelection` or time fields). A pair cut by a cap is counted and left out of the step
   comparison; if more than 10 % are cut, the (iii) step comparison is not established.
3. **The alternatives**, each computed from the stored step sequences (no decode beyond item 2):
   - **stop test:** **A** and **B** exactly as the growth mode builds them (`tools/batch_analyze.cpp`, the `equalRun`
     tests; run 9 reported B as three unchanged steps);
   - **step:** **1** bar and **2** bars (for (i) and (ii) on the selections run 9 ran at both, 879 and 1,431 pairs; for
     (iii) the pairs of item 2);
   - **empty step:** **E1**, run 9's rule (a step counts only if it and the one before both gave an analysis); **E2**,
     an empty step is skipped and the next non-empty step is compared with the last non-empty one; **E3**, growth stops
     at the first empty step after the first non-empty one, keeping the last non-empty reading, marked as cut off;
   - **safety limit:** **8**, **16** and **32** bars on each side; a reading stopped by the limit is the last
     non-empty reading at or before the limit's step, marked as cut off (D-263). **No limit** is computed as a
     **reference** only (a limit exists by D-263 and the design §3 item 7; only its size is open).
   A selection with no non-empty reading under a combination has **no answer**. A combination whose answer needs a step
   beyond those stored is **undeterminable**; count both per population and combination.
4. **The baseline** for paired differences is A, step 1, E1, no limit (run 9's rule A, the reference). **The step
   comparison** is made on the subset that has both steps, its baseline restricted to the same subset.
5. **For every combination and population** (all into `S_settings_tables.json`; the report's table shows each
   setting's alternatives with the other three at the baseline, plus every combination whose root agreement with the
   human analysis differs from the baseline's by more than its interval):
   - the share **settled** (the stop test holds before both ends of the score are reached), the share that reached
     the whole score, the share cut off (by the limit, by E3), no answer, undeterminable;
   - the extent (median, 90th percentile, largest);
   - agreement with the **whole-score reading** by duration (tonic, mode, chord, all three), on selections whose
     whole-score reading is not empty; on those whose whole-score reading is empty, the share answered;
   - **against the human analyses**, on **all** selections that have an answer (including those whose whole-score
     reading is empty) and separately on the **common set** answered under both the baseline and the combination:
     (i) root, Roman numeral and local key with a8's grading restricted to the selection (run 9's method), (ii) root,
     Roman numeral (G's grader) and local key (only if G establishes it, else marked not established) through run 9's
     DCML adapter; (iii) has no human analysis, and the report says so. The whole-score reading's own human figures
     are given as a reference row;
   - a relative cost under load: the sum over the steps used of every per-step time field, a step that reused the
     whole-score reference charged that decode's time;
   - each figure with its 95 % interval by resampling pieces (2,000 draws, seed 20261224, percentile; run 9 used
     20261223), and **the paired difference** against the baseline: the difference of the pooled duration ratios over
     the same selections, its interval by resampling pieces (#24; run 9's V1 SK-13).
   **Also:** extend run 9's additivity check (d) to (i)'s local-key tallies on its 19 chorales; report a failure
   beside the column.
6. **What the report must say** (§3, §9): that the stop test compares the in-selection key cells (their bounds,
   tonic, mode and class key), not chords, so chord changes after it are seen only in the human root and numeral
   figures; that the limit hardly ever binds in (i) and
   (ii) (largest extent 6 and 7 bars), so its effect is mostly in (iii), which has no human analysis. **No
   recommendation** (rule 14).

### R — run 7's ten diagnostic flags, old against current (commands and comparisons only)

1. Read `records/cc/reports/run9/R_reach.md`, `R_commit_list.md`, `R_legacy_dump.py` and `R_compare_dumps.py`, and in
   `tools/batch_analyze.cpp` the code behind `--dump-fullspine`, `--decode-keymode`, `--decode-chords`,
   `--reachback-ab`, `--diagnose-measures`, `--dump-key-candidates`, `--dump-region-keymargin`, `--dump-vl`,
   `--dump-fanout` and `--dump-joint-probe` (`--help` is left out: its text changed by design).
2. **The commit list:** extend `R_commit_list.md` from `215d336a73` to the start commit with every commit that touches
   `tools/batch_analyze.cpp` or a file it compiles from (at least `bdf3cbe4eb` and `4df1072099`).
3. For each flag, write a command on the 20 chorales (`<scratchpad>/F/sample20.txt`) with the arguments the flag needs
   (Baroque preset where a preset is needed, D-003), and a comparison script with the fields to remove (only timings or
   paths, each named with the line that writes it). **Establish each:** run it twice with `<scratchpad>/bin/` (one
   process at a time); identical after the removals, else that flag is **not established** and reported.
4. Return the commands, the script, and for each commit of the list: which flags' output its diff reaches, and whether
   the 20 chorales reach the changed branch at all (read from the diffs and the scores, not run). Flags with no old
   counterpart (for example `--dump-param-defaults`, `--fullspine-fire-trace`, `--dump-manifest`,
   `--joint-probe-key-menu`, theta in `--param-override`) are listed as unprovable this way.

### T — the decisions register (`tools/audit/decisions/backbone_decisions.json`, `DECISIONS.md`, `decisions/group_B.md`, `decisions/group_C.md`, `tools/audit/decisions/retired_subject_moves.json`, `ARCHITECTURE.md`)

1. **T-1, D-011 and D-030 (Q4):** apply `records/cc/reports/run9/held/T-1.patch` (D-011 superseded by Q2 (a) of
   2026-12-23 17:52; D-681 "The analysis is deterministic", verbatim `deterministic;`; population 680 → 681), with its
   provenance text changed to say that run 10 lands it on Q4 of 2026-12-24 09:28 (this instruction's path); remove
   the sentence "DIRECTLY CONTRADICTED by D-011" from D-030's `status_source` in `backbone_decisions.json` (now
   untrue), and regenerate `decisions/group_C.md` with `gen_decisions_register.py`; run `python
   tools/audit/decisions/gen_retired_subject_moves.py` (it writes only `retired_subject_moves.json`).
2. **T-2, D-020 (Q2 (a)):** by the same form as T-1 (the ★ form of commit `4461d865fc` in `status_source`), mark
   D-020's "no cache of its own" part superseded by the ruling of 2026-12-21 11:45 (the record cache) and Q2 (a) of
   2026-12-24 09:28. **No new wording:** if the register's form needs a kept entry for D-020's other part, its title
   and verbatim are D-020's own words for that part (`ARCHITECTURE.md:220-222`), and its `ratified_by` is D-020's own value (no
   `"user"` is added for the kept entry); population raised by one only then; regenerate the move list.
3. **T-3, `ARCHITECTURE.md`'s D-011 paragraph** (lines 126-127): replace *"WHOLE-score decode ONCE; deterministic; NO
   caching (a later, measured concern — #17's funnel, not built speculatively)."* with *"As built, the producer decodes
   the WHOLE score once per call (the bounded working span of D-030 is not yet built, OI-212); the analysis is
   deterministic (D-681); the record store of the ruling of 2026-12-21 11:45 keeps a record between calls."*, keeping
   the `> ` prefixes and **the file's line count**: rewrap only lines 126-130, and leave line 131 onward
   byte-identical, so that no other entry's cited line moves (D-013 at 131-133, D-014 at 137). If it does not fit in
   lines 126-130, T-3 is held. Re-point D-681's verbatim (and its provenance and "why" text) to the new text, and handle
   D-011's verbatim as the register's form for a superseded entry whose home text changed requires (T finds the
   precedent in the register's history; with none, T-3 is held).
4. **The checks,** before and after each patch, each recorded: `gen_decisions_register.py --check`,
   `gen_retired_subject_moves.py --check`, `gen_cluster_dispositions.py --verify` (already failing at the start on
   other entries: a patch may add no new failure line), `apply_soft_discard.py --check` and `apply_residue_discard.py
   --check` (already failing: only the population number in their message may change), and the four register checks of
   first check 6. A failure holds only its own patch.

### G — the DCML grader (`tools/compare_rn.py`, `tools/dcml_joint_grade.py`, new tests under `tools/tests/`)

1. **G-1, the three spellings:** `compare_rn.split_rn(normalise_rn(·))` cannot parse the joint writer's `It`, `It/ii`
   and `N` (run 8's V1 FK-1: 1.62 % of region duration). Make them parse as the augmented-sixth and Neapolitan classes
   the DCML annotations use for the same chords (read how `tools/dcml_parser.py` reads DCML's own spellings of these
   chords, and the joint writer's emitter, before changing anything), in the shared function (#6). A test fails on the
   code before. **a8 imports `compare_rn`**: say in the patch's notes whether a8 can move; the session checks it (act
   4: if a8 moves, G-1 is held for the user with its figures).
2. **G-2, the local-key column** (run 8's V1 FK-2): establish `tools/dcml_joint_grade.py`'s local-key reading against an
   independent instrument: for every distinct (global key, local key) pair in the ten DCML corpora, its resolved tonic
   and mode against music21's `roman.RomanNumeral(localkey, globalkey)` reading. Every difference is explained or it is
   a finding; a fix is G-2 with a test. Established only if no unexplained difference is left; write
   `<scratchpad>/G/key_establishment.md`, saying that this checks how DCML key labels are resolved, not how our keys
   are compared with them.

### B1 — a stated span on every analysis call (`src/composing/analysis/joint/jointnotationproducer.h`, `jointnotationproducer.cpp`, `jointfactadapter.h`, `jointfactadapter.cpp`, every direct caller of `produceNotationRecord`, `tools/batch_analyze.cpp`, `src/composing/tests/CMakeLists.txt`, new tests in `src/composing/tests/`)

1. **B1-1, the span:** give the score overload of `produceNotationRecord` a required span argument, placed before
   `excludeStaves`: a small type with a tick range and an explicit whole-score value (D-031: the whole score is the
   degenerate case, asked for by name). No default: every caller states it. **Every existing direct caller passes the
   whole-score value**, so B1-1 changes no output. The direct callers (run 8's `I_callers.md` P04, P13, P14, P15 and
   B02, at their current lines) and the test callers (`joint_producer_tests.cpp`, `section_record_adapter_tests.cpp`,
   `notationnoteseam_record_tests.cpp`, `pipeline_snapshot_tests.cpp`, and any other `git grep` finds) are listed in
   the patch notes. With a tick range, B1-1 builds the span by **the sub-piece construction** the growth mode uses
   (`spanStudySubPiece`: the whole piece's facts cut to the span, decoded with the whole piece's `sigFifths` and
   `declaredMode`). **The counters:** `notationRecordProduceCount` counts only whole-score requests (its comment says
   so); a new `notationRecordSpanProduceCount` counts span requests.
2. **B1-2, a fact read limited to the span** (design §3 item 1), kept as a separate patch: with a tick range,
   `buildAdapterFacts` reads only the notes the span needs. **Its parity:** every `AdapterFacts` field (the events'
   facts, `sigFifths`, `declaredMode`, meter and every other field) for each span equals B1-1's sub-piece construction,
   apart from the edge fields run 9's validation (c) listed (`approachPcs`, `hasNext`, `fermCtx`), on the 20 chorales
   and 10 DCML movements drawn with seed 20261224 from run 9's population (ii) list, every selection of those pieces in
   run 9's draw, steps 1 and 2, up to 32 bars. **The effect of the edge differences on readings:** B2's product mode
   (B2 item 4) is then run on the same selections with both constructions, and every reading that differs is listed.
   B1-2 is committed only if no field outside the three differs **and** no reading differs; otherwise it is **held**
   with its differences, for the user (design §3 item 1 against reading the whole piece's notes, which is not
   analysis); the report's §9 says which construction the build then uses.
3. Tests: a span request's record covers only its span; the two counters count as stated.

### B2 — the growth loop and its four settings (`src/composing/analysis/joint/` new files `jointboundedspan.h` / `.cpp`, the composing library's CMake list, `src/composing/composingconfiguration.*` and the configuration interface the analysis settings belong to, `tools/batch_analyze.cpp`, `src/composing/tests/CMakeLists.txt`, new tests)

1. **The loop** (design §3 items 5 to 10, D-261 to D-264): for a selection's tick range, analyze the span (B1's span
   request), then widen by the step on each side, re-analyzing fresh each time (D-264), comparing the in-selection
   reading as the growth mode does, until the stop test holds, the limit is reached, or both ends of the score are
   reached; return the record for the selection only (D-260), with how it ended and a cut-off mark (D-263).
2. **The four settings** (D-035), each with S's alternatives: stop test A or B (as the growth mode builds them); step 1
   or 2 bars; empty step E1, E2 or E3 (S's brief item 3); limit 8, 16 or 32 bars. **Placeholder values** (no one uses
   them until B3 is committed, and they are not a recommendation): A, 1, E1, 32; the commit run sets the user's choice.
3. **No caller uses the loop** in B2 (B3 does), so B2 changes no output.
4. **The batch tool's product mode:** a `--span-study` request mode `"product"` that runs the loop with given settings
   on given selections and writes each step's reading as the growth mode does, with a request field `"construction":
   "subpiece"` (default; B1-1's construction) or `"reader"` (B1-2's span read, used only once B1-2 is applied). **Parity:** on 200 selections of run 9's
   draw (seed 20261224, from all three populations), in B2's build: (a) with E1 and no limit reached, product mode with
   each stop test and step equals the growth mode run on the same selections in the same build, step for step (rule 12);
   (b) with E2, E3 and each limit, product mode's answer and cut-off mark equal S's offline computation from that
   growth-mode run (S's brief item 3, applied by a scratchpad script B2 writes from that brief). Else held. The 200 are
   at most 20 from population (iii); each growth run has a 60-minute score cap and the parity runs a 4-hour budget;
   a capped selection is counted and left out, and more than 10 % cut means the parity is not established (held).
5. **Not visible to users:** the settings get no UI and no preferences-page entry in B2.

### B3 — the bounded span in MuseScore (held; `src/notation/` bridges, `notationinteraction.cpp`, `notationuiactions.cpp` / `notationactioncontroller.cpp`, the record cache, `src/notation/tests/CMakeLists.txt`, new tests)

1. **The 9 actions** (`I_callers.md` §4) ask for their selection through B2's loop: the status bar, the context menu
   on a note or rest, and Tune as ask for the note's bar (a choice not yet ruled; `held/B3.md` and §9 say so); Add
   chord symbols / Roman numerals / Nashville numbers, Tune selection and the chord track ask for their range (a single
   note: its bar). A range covering the whole score (select all) is an explicit whole-score request (D-031).
2. **Greyed out** (OI-437, Q3 (a) of 17:52): Tune selection and the chord track are disabled unless a range or a single
   note is selected; the two fallbacks to the whole score are removed.
3. **The Roman-numeral look-ahead** (`notationcomposingbridge.cpp`, the fixed `kMaxPivotLookaheadRegions * 4 * 480`)
   is replaced by the loop's growth (D-261).
4. **The record cache** is keyed by the score state, the excluded staves, the selection and the settings.
5. **The guard test** (the user's requirement of 2026-12-22), in its own new file using only B1's counters: for each of
   the 9 actions on a test score with a single-note and a bar-range selection, `notationRecordProduceCount` does not
   rise and `notationRecordSpanProduceCount` does; with select all, a whole-score request is made; with nothing
   selected, Tune selection and the chord track are disabled. It fails on HEAD's behavior and passes with B3. If it
   needs a hook B3 adds and so cannot compile at HEAD, rule 6's exemption applies and the report says so.
6. Return the patch on HEAD (on B1's and B2's held patches if they were held, named in the patch notes); the session
   proves it in act 4b and holds it.
