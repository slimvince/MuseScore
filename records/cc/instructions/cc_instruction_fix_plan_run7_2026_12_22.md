# CC instruction: run 7 of the fix plan: the first re-baseline (four label-reading fixes, ratified 17:28), run 6's follow-ups, the held lines in other files, the batch tool's and the joint arm's C++ lines, and the performance group's later remedies

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** Every subagent runs on `model: opus`.
> **Parallel by design** (the user's rule of 2026-12-18, 22:28; rules in force §1 item 28). After the first checks and
> one landing commit, **sixteen pieces start in waves** (act 3). Each code piece works in its own git
> worktree and returns patches; no piece builds. **Kept in sequence, and why:** the session applies the patches one
> at a time in the main tree (acts 4 and 6 for Python, act 7 for C++), because there is one build folder and each commit is
> proved on the state it lands on; the first re-baseline (act 5) needs its outgoing reference snapshotted first and
> its figures measured on the committed state; the timings (act 8) run with nothing else running; two reviewers then
> start in one message.
> **What the user ruled** (the rulings log, `records/cowork/rulings/cowork_rulings_log.md`, 2026-12-22, 17:28, "All
> as recommended" on `records/cowork/fix_plan/surface_run6_rulings_2026_12_22.md`; both land in act 1):
> **(Q1 (a)) the re-baseline for K1-3, K1-4, K2-5's spelling part and K8-6 is ratified on run 6's stacked figures**
> (every preset): root agreement 86.5909 → 86.6117 %, Roman numerals 72.5282 → 72.5460 %, key home 56.4364 % unchanged,
> key local 82.5743 → 82.5594 %, hard-stop duration 1,009,320 → 1,007,640, class (a) 73,920 unchanged, scored
> 8,078,400 unchanged, variant (b) runs 3,103 → 3,100 (+3 / −6), bucket exact 4,272,720 → 4,318,800 and partial
> 1,586,400 → 1,541,760 (`records/cc/reports/run6/held/stacked.md`). **It is committed only if the protocol's checks
> hold and the fresh figures equal these; otherwise it stops and comes back to the user.** **(Q2 (a))** the #23 gap of
> 06:29 is widened to K4's differences and the L3 label (OI-422; no fit is re-run). **(Q3 (a), Q4 (a′), Q5 (b))**
> decide the second re-baseline's conventions; **none of them is done in this run** (a later run, after the Cowork
> side rewrites blocks (A) and (B)). **Part B, no objection:** K2-5 split, its exact-only part committed after its own
> proof; the placement checker gains two cause classes; K7-5 re-made on the committed home; stale records follow their
> runs; `BUILD_AND_TEST.md` corrected; the register rows (OI-409 to OI-422, landed in act 1); this run carries the C++
> lines held back from run 6 and the performance group's later remedies.
> **The rule for everything but the first re-baseline** (from 2026-12-21 13:19 and the rule of run 6): a change to how
> the analysis is measured is committed only if a fresh a8 is byte-identical to the a8 of the state it lands on (after
> CRLF→LF); a change to C++ is committed only if the analysis outputs are unchanged (the snapshot goldens, and the
> fresh analysis of act 2's baseline, byte for byte); a performance change is committed only if every output is
> unchanged. A patch that would move an a8 figure, an analysis output or a golden is **held** with its figures, for
> the user. No fitted table, weight, calibration map, split registry or fold assignment is regenerated; no golden is
> refreshed.
>
> **Checked before release by the writer:** the register edits pass the four register checks on a clone at
> `ff475d1b45`; the worklist was built from run 6's `worklist_verdicts.csv` and its pieces' `lines.csv`; every blob
> below was read on the computer after landing.
> **Fresh reader's check:** done 2026-12-22 by three fresh readers (fidelity, proof, executability) and one corrections reader; every first-kind point is corrected.

**This instruction's path** is `records/cc/instructions/cc_instruction_fix_plan_run7_2026_12_22.md`. **The worklist**
is `records/cowork/fix_plan/run7_worklist_2026_12_22.csv`: 118 rows, columns `id`, `place` (the audit's address at its
freeze), `cluster`, `defect_type`, `piece` (B1 to B5, X1 to X3, L, and `K8-6` for the one row K8-6's commit closes),
`run6_piece`, `run6_verdict` and `source`. **Where a line's text is:** an `F-` finding in the adjudication table its
`source` names (`text` and `checked` columns); an `H-` hit in `tools/audit/specaudit/pass2_bundle47/<batch>/hits.csv`
(find the id with `git grep`); **why run 6 held it**: `records/cc/reports/run6/<run6_piece>_lines.csv`. **Run 6's
held patches and figures** are in `records/cc/reports/run6/held/`. **The protocol** is the bullet of block (A) of
`docs/rules/gate_and_preset_policy.md` that begins `A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS CHECKS`. **The interval
method** is run 4's (`bootstrap` in `tools/wir_placement_check.py`: percentile, 2,000 draws resampling chorales, seed
20261222, paired over the union of the two sides' chorales). **The specification** of measurement is
`cowork_derived_specification_measurement_design_2026_12_09.md`.

## 0. Positions

Phase 5 of 5 (the fix plan); group 1 of 5 (measurement) and group 2 of 5 (performance); run 7 of the fix plan; paste
1 of 1 for this run. Pieces: 16 (C, S, R, X1, X2, X3, L, B1, B2, B3, B4, B5, P2, P3, P4, P5). Acts: 10.

## 1. Rules (they bind the session and every subagent)

1. **What may change in the repository:** act 1's files, as they are on disk, never edited; act 5's four patches (`tools/dcml_parser.py`, `tools/a8_rebaseline_measure.py`, `tools/compare_rn.py` and their new tests); each committed piece's patch (the files its heading in §4 names, new test files under `tools/tests/`, and for a C++ piece new test files
   and their `CMakeLists.txt` lines in the test folder its brief names); act 5's snapshot folder, re-stamped reference
   files and texts; the report and `records/cc/reports/run7/`. **Never changed after act 1:** `tools/robust_stop/`
   (except in act 5), `tools/corpus/`, `tools/dcml/`, `tools/reports/`, `tools/notation_seams/`,
   `tools/joint_estimator/` (the code and its committed outputs), any golden or snapshot expectation, any committed
   fitted table, weight, calibration map, split registry, fold assignment or baseline JSON, `docs/` (except act 5's
   text), the specifications, `STATUS.md`, `DECISIONS.md`, `OPEN_ITEMS.md` and `open_items/`. **An expected value
   pinned in an existing test** is never changed, **except** where a ratified statement this instruction names requires
   the new value (X1's brief: the word `genuine` for a music21-filtered count, which M-S1, ratified 2026-12-09, calls a lower bound on disagreement, the wording the user ratified for K8-6 at 17:28 Q1); each such change is listed in the report's §9 with both grounds. A line whose fix would need anything else on this list is `held` and says why.
2. **Never stage** `tools/audit/claude_md_finer_archive.json` (modified, not yours), any untracked file this
   instruction does not name, or any path not named here. Stage each file by its own path; never `git add -A` or a
   folder. A deleted file is staged with `git rm -q -- <path>`.
3. **The working-tree read rule** (`docs/rules/bash_rules.md`, CLAUDE.md): read files with the Read and Grep tools;
   the shell is for `git`, builds, tests, `python` on the scripts this run names or writes (and `python -c` for copies), `date`, `mkdir`, `tasklist` and PowerShell `Get-Process`. The
   hook (D-253) refuses `git status`, `git diff … HEAD` and shell reads of working-tree paths: use `python
   tools/audit/changed_paths.py` where a status is needed, and write any helper (hashing, listing, comparing folders,
   copying) as a scratchpad script that takes paths as arguments. **Byte-identity** of a8 files and analysis outputs
   is compared after replacing CRLF with LF on both sides. **Paths read from a command's output are stripped of a
   trailing carriage return before use.** Every command that may return non-zero ends with `; echo "exit:$?"`; large
   output goes to a scratchpad file, read with the Read tool. A run or build that may pass ten minutes starts in the
   background, its output to a scratchpad file, and is waited for until its exit line. Set
   `PYTHONDONTWRITEBYTECODE=1` for every Python run.
4. **A search for a caller, reader or writer** uses `git grep` (the Grep tool hides the nine tracked `tools/cc_*`
   files), over `src/` and `tools/` (outside `tools/audit/`).
5. **A surprise is a STOP for its patch, not for the run** (#13): a patch that does not apply, a build that fails, a
   test that fails, a file outside its list, or code that contradicts a premise stated here. **The restore:** `git
   checkout HEAD -- <path>` per changed path; for each new file `git rm --cached -q -- <path>` if staged, then
   `os.remove` by a scratchpad script; any folder left empty removed the same way; then `git diff --cached
   --name-only` and `changed_paths.py` show none of its paths; for a C++ patch, rebuild the targets of first check 8
   and confirm the suite's lines equal the last committed ones. The patch is recorded as **held** with what it found,
   and the session goes on. A conflict is any output line containing `with conflicts`, or any record of `changed_paths.py`'s output whose two-character status code contains `U`, whatever the exit code. **A conflict only with another piece's patch that has since been committed** is not a hold yet: the session starts one fresh subagent (`model: opus`) with that piece's brief, its patch, and HEAD, to remake the patch on HEAD in a new worktree under `C:/w7/`; the remade patch is proved as new, and held only if the remake fails. A held patch holds nothing else, except a later patch made on it (of the same piece, or of a piece whose brief says it builds on it), which is then applied only if it applies and is proved alone. **On any STOP for the run after act 2**, remove every worktree `git worktree list` shows under `C:/w7/`, `git worktree prune`, and remove `C:/w7`. **A STOP for the run:** a
   first check that fails, the landing failing, or the start state's suite failing. **A STOP for the first re-baseline** (act 5 only): any of act 5's conditions failing; act 5's local commits are dropped as act 5 says, and the run goes on with acts 6 to 10.
6. **Subagents.** Start each with the Agent tool, `model: opus`; act 3's sixteen in the waves act 3 gives, act 9's two in one message. Give each only: its piece's name; the landing's hash; this instruction's path
   (`C:\s\MS\records\cc\instructions\cc_instruction_fix_plan_run7_2026_12_22.md`); the absolute paths of its scratch
   folder `<scratchpad>/<piece>/` and its worktree `C:/w7/<piece>` (forward slashes everywhere, for Git Bash). It reads this instruction's §1, its own brief in
   §4 (find the heading `### <piece> —` with the Grep tool, then read to the next heading with the Read tool's offset
   and limit), its worklist rows if it has any, and what its brief names.
   - **Before it changes anything** it writes its expected effect in `<scratchpad>/<piece>/prediction.md` (#17b): per
     row or item, what it will change, and whether it expects a8, an analysis output, a golden, or another tool's
     recorded figure to move (naming the figure and the tool); it does not edit that file afterwards.
   - **It never writes in the main tree** (`C:\s\MS`), never commits there and never pushes; in its own worktree it
     commits only to stack a later patch on an earlier one. **It does not build** (the session builds, act 7). It runs at most two processes at a time, except where its brief allows K. **It runs only `<scratchpad>/bin/`'s executables, never `ninja_build_rel`'s** (the session relinks those). A piece whose brief says it builds on another piece's patch makes its patch on that patch (in `<scratchpad>/<other>/`), applied in its worktree first, and says so.
   - **It returns only:** its patches `<scratchpad>/<piece>/<piece>-<n>.patch`, in order, each with a one-line subject,
     the files it touches, the rows or items it closes, whether it is neutral (no a8, output, golden or side figure
     moves) or which figures it moves, and the commands that prove it (each writes nowhere but `<scratchpad>`); the
     path of its prediction; for a piece with worklist rows, `<scratchpad>/<piece>/lines.csv` (`id`, `verdict` =
     `fixed` | `already-fixed` (with the commit) | `held` (with why) | `not-a-defect-now` (with the evidence) | `waits`
     (with what it waits on), and a one-line note); any STOP; its notes.
   - **Its patch:** `git -C <worktree> add -N <each new file>` then `git -C <worktree> diff --binary <base> >
     <patch>`, where the base is the landing, or the worktree commit of its previous patch when stacked (say so).
   - **Tests:** a fix that changes behavior gets a test in a new file (Python under `tools/tests/`; C++ in the test
     folder its brief names, with its `CMakeLists.txt` line), and says what the test gives on the code before (it
     must fail there) and after; a Python test is run both ways by the piece; a C++ test is run both ways by the session (act 7); a C++ test that cannot compile on the code before (it uses only the new interface) is recorded as "not compilable before", with the assertion that would fail. A fix that changes no behavior (wording, a comment, a #6 refactor) needs no such test; its proof
     is the unchanged suite, a8 and outputs.
   - **The worktrees hold no ignored data** (`tools/corpus/`, `tools/dcml/`, `tools/reports/`, the When in Rome clone):
     a piece may **read** them in the main tree and may run read-only Python from its worktree with explicit data
     paths into the main tree, writing only under `<scratchpad>/<piece>/`.
7. **What a piece fixes.** Only its own rows or items, and only in its own files. A row whose fix lies outside them is
   `held` with where the fix lies. Line numbers are the audit's freeze: re-find each line by its text. A row already
   fixed by a later commit is `already-fixed`, with the commit. A fix that would change a denominator, an abstain rule,
   how an unreadable label is counted, or how a key is graded, in any tool, belongs to the second re-baseline (17:28
   Q3, Q4): `held`, naming it.
8. **Words.** American English. Name a function, type or field only after reading its declaration.
9. **Every commit** is pushed at once, and the refs are checked (`git rev-parse HEAD` equals `git rev-parse origin/master`), **except act 5's**, which are pushed together only after act 5's last proof holds.
10. **`run_bach_preset.py` writes a report into `tools/reports/`** (`bach_<preset>_<timestamp>.json`) on every run. After each run of it by the session or a piece, a scratchpad script moves every `tools/reports/bach_*.json` not in the start listing into the run's own scratch folder (`…/reports/`), before any listing is compared; the report says how many were moved. `run_validation.py` is run only with `--output` under `<scratchpad>`.
11. **No build while something runs:** before each build, every background run of the previous step has printed its exit line, and no `batch_analyze.exe` or test executable from `ninja_build_rel` is alive (PowerShell `Get-Process | Where-Object Path -like '*ninja_build_rel*'`; the pieces' `<scratchpad>/bin` copies do not block a build).

## 2. Reads and first checks

**Reads (the session, before act 1):** `CLAUDE.md` and `STATUS.md`; this instruction whole; `docs/rules/bash_rules.md`;
block (A) of `docs/rules/gate_and_preset_policy.md`; `BUILD_AND_TEST.md`; run 6's report §2, §3 and §8; run 5's
instruction's act 4 steps 1 and 7 and its §5 (the snapshot and the re-baseline, which act 5 follows);
`records/cc/reports/run6/held/stacked.md`; the worklist's header and its `piece` counts.

**First checks, by the session, in order; any that fails is a STOP:**

0. `date -Iseconds; echo "exit:$?"`, `python --version; echo "exit:$?"` and `echo "$NUMBER_OF_PROCESSORS"`: write all
   three in the report. **K** is `NUMBER_OF_PROCESSORS` less 2, at least 1 and at most 8. **The run's date** is the
   date part of the first line (`YYYY-MM-DD`).
1. This file's banner records the fresh reader's check and does not read `PENDING` (apart from this line). The line
   `## 4. The pieces' briefs` is line 387.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `ff475d1b451dce70c756e676cb895195cd0474b6`, and
   `git log -1 --format=%s` begins `report: run 6 of the fix plan`. Record it: **the start commit**.
3. `python tools/audit/size_cap_check.py; echo "exit:$?"` and `python tools/audit/upstream_push_disabled_check.py;
   echo "exit:$?"` each exit 0.
4. `git hash-object -w` on this instruction: write its result in the report.
5. `git hash-object` gives these blobs on disk, each in its own call:

| Path (on disk) | State | Blob |
|---|---|---|
| `OPEN_ITEMS.md` | modified | `73364c866f6bfd61e94832b06dfec5557ecc6320` |
| `open_items/OI-391.md` | modified | `a1ee23798a7005e031a7e9de9bd0f60e076e1f43` |
| `open_items/OI-406.md` | modified | `56f1c81a529edec9df11fe0ee02102e5f4a0ee45` |
| `open_items/OI-409.md` | new | `0f06b0f3a59ef6db89bcf0e625a4051b47096ab4` |
| `open_items/OI-410.md` | new | `51b96cb9e278b0089d9fccd3f5c1c72146490870` |
| `open_items/OI-411.md` | new | `02064f012c4ff6d7a63abd2ae7d0a9710dc42cb5` |
| `open_items/OI-412.md` | new | `d91b175801dc4d5267d90a16462a1114ab3a9d1e` |
| `open_items/OI-413.md` | new | `805b6e8573fd458cd147d96cae84a6b37fad397d` |
| `open_items/OI-414.md` | new | `c03b7f9c2a9cff213eeaab06154e827df2951df5` |
| `open_items/OI-415.md` | new | `da45215399ad862f3f73f67660e8843f6d19386a` |
| `open_items/OI-416.md` | new | `0055d6139fe3c41fdf5987ed56e60853a4619ee7` |
| `open_items/OI-417.md` | new | `5d6a233f7fe6ab798e99848c8eaf62b7d13c1243` |
| `open_items/OI-418.md` | new | `87b72835a1cb3f308af052098338944ca39b0998` |
| `open_items/OI-419.md` | new | `6c6ff36ff26fc38f7ff00ebdbb623ec9c969d510` |
| `open_items/OI-420.md` | new | `74a5e7e04989410e89139c749bca36eaa111b9f9` |
| `open_items/OI-421.md` | new | `fdc55b2d4127c87a444d2f17bc1ee7a367f04160` |
| `open_items/OI-422.md` | new | `5235d68845a5f848709ddbc9fdf800460ce0cafa` |
| `open_items/register_check.json` | modified | `65db95ccc9c151ae21f69af2f44d2a316dcc931e` |
| `tools/audit/nongating_apparatus_rows.json` | modified | `b13031ab0cfd1f90179a7b5dd57a6a498bdf1dd5` |
| `records/cowork/progress.md` | modified | `8a6ce70ea1d0b902ec6605d97147405c27e65866` |
| `records/cowork/rulings/cowork_rulings_log.md` | modified | `2a341e5aa7ce348110c5c28284bd3d231f48781d` |
| `records/cowork/fix_plan/surface_run6_rulings_2026_12_22.md` | new | `783a047aa47e4e6a50b5ae86c630d85cd1df595d` |
| `records/cowork/fix_plan/run7_worklist_2026_12_22.csv` | new | `8d6048c6cbf5790755cb52f6482ab1b53301ba3d` |

6. `git ls-files -m` lists exactly the table's `modified` paths and `tools/audit/claude_md_finer_archive.json`; `git
   ls-files -o --exclude-standard -- src/ tools/ records/cowork/ records/cc/instructions/ OPEN_ITEMS.md open_items/
   docs/rules/` lists exactly this instruction, the table's `new` paths, and the run-1 strays
   `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` and
   `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`. The register checks pass, each in its own call:
   `python tools/audit/register_lint.py; echo "exit:$?"` (exit 0, 422 row IDs); `python
   tools/audit/index_status_lint.py --check; echo "exit:$?"` (exit 0); `python tools/open_items_split_check.py >
   "<scratchpad>/oisc.txt" 2>&1; echo "exit:$?"` (exit 0, last line beginning `OVERALL PASS`; then
   `open_items/register_check.json` is still check 5's blob); `python
   tools/audit/gen_nongating_apparatus_rows.py --check; echo "exit:$?"` (exit 0).
7. **The worklist:** with a scratchpad script, 118 data rows, unique `id`s, and these `piece` counts: B1 24, B2 20,
   B3 26, B4 6, B5 7, X1 11, X2 14, X3 4, L 5, K8-6 1.
8. **The start state is built and green:** build `composing_tests`, `notation_tests`, `pipeline_snapshot_tests` and
   `batch_analyze` as `BUILD_AND_TEST.md` says (Git Bash, a scratch `.bat` that calls `vcvars64.bat` then `ninja` on
   the targets; background, waited for). Then run at once, each in the background to its own scratchpad file:
   `composing_tests.exe`; `notation_tests.exe`; `pipeline_snapshot_tests.exe` as K shards (`GTEST_TOTAL_SHARDS=K
   GTEST_SHARD_INDEX=i`); `python tools/test_batch_analyze_regressions.py --batch-analyze
   ninja_build_rel/batch_analyze.exe --repo-root .`; `python tools/test_batch_analyze_reference_writers.py
   --batch-analyze ninja_build_rel/batch_analyze.exe --repo-root .`; `python -m unittest discover -s tools/tests -p
   "test_*.py"`; `python -m unittest discover -s tools -p "test_dcml_parser.py"`. Record each pass line, with its count where it prints one (the regression script prints none): **the start lines** (these seven runs, and from act 7 on each B piece's own test script, are **the suite**; run 6 ended with `tools/tests` 418 and the parser
   test 4, the writers test 16 checks). Any failure is a STOP.
9. **The fingerprints and the a8 start:** with a scratchpad script and `hashlib.sha256`, hash every
   `tools/corpus/*/*.ours.json` (sorted paths, keys `<preset>/<stem>.ours.json` with `/`) into
   `<scratchpad>/G0/ours_hashes_start.json`; it equals run 5's `records/cc/reports/run5/ours_hashes_start.json`. Write a
   listing (relative path, size, modification time) of every file under `tools/corpus/`, `tools/dcml/` and
   `tools/reports/` into `<scratchpad>/G0/ignored_listing_start.json`. Run a8 (block (A)'s first command) with
   `--out-dir <scratchpad>/G0/a8_start`, then `python tools/robust_stop_diff.py --candidate <scratchpad>/G0/a8_start >
   <scratchpad>/G0/diff_start.txt 2>&1; echo "exit:$?"`: exit 0, `OVERALL: PASS`, and every preset's `runs:` line ends
   `(+0 / -0)`. These are **the start a8** and **the start fingerprints**.

## 3. The acts, in order

### Act 1 — land the Cowork records and this instruction

Stage exactly the paths of check 5's table and this instruction; `git diff --cached --stat` shows those and no other.
Commit with the subject `record: run 6's rulings (2026-12-22 17:28) and surface, the register's rows OI-409 to
OI-422 with notes on OI-391 and OI-406, the run 7 worklist, and run 7's instruction`, push, check the refs. Record
**the landing**. Then run `python tools/audit/changed_paths.py > "<scratchpad>/G0/changed_after_landing.txt"; echo
"exit:$?"`: **the landing's changed paths** (the not-yours archive file and the strays).

### Act 2 — the worktrees, the binary copy and the analysis baseline

1. **The worktrees:** `mkdir -p C:/w7` (short paths, for Windows' path limit), then for each of the sixteen pieces `git worktree add --detach "C:/w7/<piece>" <the landing>; echo "exit:$?"`. Make `<scratchpad>/<piece>/` for each.
2. **The start copies** (for the pieces, the baselines and act 8's "before" timings): with `python -c` and `shutil.copy2`, copy `ninja_build_rel/batch_analyze.exe`, `composing_tests.exe`, `notation_tests.exe`, `pipeline_snapshot_tests.exe` (from where the build puts each) and every DLL beside them to `<scratchpad>/bin/`; `"<scratchpad>/bin/batch_analyze.exe"
   --help > "<scratchpad>/bin/help.txt" 2>&1; echo "exit:$?"` starts (exit 0), else STOP.
3. **The analysis baselines** (the proof for every C++ change; run 6's readers asked for it). **What is compared** everywhere in this run: every `*.ours.json` (and `*.music21.json`, if written), byte for byte after CRLF→LF, and the same set of file names; `corpus_manifest.json` only after removing its `timestamp`, `git_hash` and `exe` fields (they change on every run). Rule 10 applies after every run. Read `python
   tools/run_bach_preset.py --help` and `tools/robust_stop/manifest.json`'s reproduce note. Run, in the background,
   `python tools/run_bach_preset.py --preset Baroque --batch-analyze <scratchpad>/bin/batch_analyze.exe --output-dir
   <scratchpad>/F/start/baroque --joint-inference C:/s/MS/tools/joint_estimator` (with the flags the reproduce note
   gives; never an output under `tools/`), then the same for Jazz and Default, one after the other; record each
   one's wall time. Compare each output file with `tools/corpus/<preset>/` of the same name (bytes after CRLF→LF;
   write the count equal and every difference); a difference is a finding for the report (the committed corpus may
   be older than the binary), not a STOP. **The baseline** is `<scratchpad>/F/start/`. Run the Baroque pass a second
   time into `<scratchpad>/F/start2/baroque`: it equals the first byte for byte, else the analysis is not
   deterministic: STOP the C++ act (act 7) and report. **The legacy baseline** (B1, B2 and B5 edit code the joint path never runs; `BUILD_AND_TEST.md`: one binary, either arm): the Baroque pass without `--joint-inference` into `<scratchpad>/F/start_legacy/baroque`. **The dump baseline:** with the same 20 chorales L uses (drawn with seed 20261222 from the baseline's list; the session draws them, writes the list to `<scratchpad>/F/sample20.txt` for L, and copies those scores (each `.xml`, and its `.music21.json` if present) into `<scratchpad>/F/sample20_corpus/`, since `run_bach_preset.py` takes a folder), one pass per dump flag `run_bach_preset.py` can pass (its `--help`), with `--corpus-dir <scratchpad>/F/sample20_corpus` and with `--joint-inference` as for the baseline, each into `<scratchpad>/F/start_dumps/<flag>/`, keeping every dump file. Act 7's dump passes use the same folder and flags. Then listing and fingerprints (check 9) are unchanged.

### Act 3 — sixteen pieces, in waves

Start, in one message, seven fresh subagents (`model: opus`): **C, S, R, X2, B1, B2, B3**; then, in a second message right after, **B4, P2, P4**. **Later starts, each as soon as what it builds on has returned:** X1 when S has; X3 when X1 has; L when R and X2 have; B5 when B1, B2 and B3 have; P3 when P2 has; P5 when P4 has. Each is given only rule 6's items. Act 4 begins as soon as C returns and takes each Python patch in its order as its piece returns.

### Act 4 — the Python patches before the re-baseline (the session, in the main tree)

**Order:** C, then S-1 (S's first patch, the exact-only part). **For each patch:**

1. `git apply --numstat <patch>`: every path is on the piece's list (§4 heading, or a new file under `tools/tests/`),
   and none is on rule 1's never-changed list; else held. Then `git apply --3way --check <patch>; echo "exit:$?"` and
   `git apply --3way <patch>; echo "exit:$?"` (a conflict per rule 5 is a hold). `changed_paths.py`'s output, less the
   landing's changed paths, names only the numstat's paths. **Before applying,** for every tool file in the numstat whose diff changes a line that is not a comment or docstring, the session runs that tool's recorded command (the one in its docstring, or in run 6's `records/cc/reports/run6/figures/`, or the piece's) at HEAD into `<scratchpad>/A/<patch>/before/` (a tool with no runnable recorded command is listed in the report as unmeasured); and for a patch that touches `tools/run_bach_preset.py` or a module it imports, the Baroque pass with `<scratchpad>/bin/batch_analyze.exe` (act 2 step 3) is run after applying.
2. **The proof:** the patch's own commands; the two Python runs of the suite (each count equal to the last committed
   count plus the patch's declared new tests); a8 into `<scratchpad>/A/<patch>/`, every file byte-identical to the
   a8 of the state it lands on (here **the start a8**), and `robust_stop_diff.py --candidate` on it gives exit 0,
   `OVERALL: PASS`, `(+0 / -0)` on every preset; the fingerprints and the listing equal the start's;
   `changed_paths.py` unchanged by the proof; for a patch touching `run_bach_preset.py` or its imports, the Baroque pass compared with `F/start` (act 2 step 3's comparison), else held.
3. **Another tool's figure:** each tool of step 1 again, on the same inputs, into `…/after/`; a difference the piece did not declare holds the patch; both written into
   `<scratchpad>/figures/<patch>.md` (act 10 copies it).
4. **If the proof holds:** stage by path, commit with the piece's subject prefixed `fix (run 7, <piece>): `, push,
   check the refs. **If a8 moved**, the patch is held (restore, rule 5), copied to `<scratchpad>/held/` (act 10 copies it).

### Act 5 — the first re-baseline (Q1 (a), ratified 17:28)

**Only if C and S-1 are committed** (the checker's two causes; the exact-only part, on which S-2 sits); else act 5
does not run, and the report says why (a STOP for the first re-baseline). **The four patches:**
`records/cc/reports/run6/held/K8-6.patch`, `records/cc/reports/run6/held/K1-3.patch`,
`records/cc/reports/run6/held/K1-4.patch`, and **S-2** (S's second patch, the spelling part of K2-5). **Nothing in
this act is pushed until step 7** (rule 9). Record **the act's start**: `git rev-parse HEAD`. **The drop**, on any failure in steps 1 to 7 before the push succeeds: first restore every uncommitted, applied or staged path and new file rule 5's way (an uncommitted snapshot folder and re-stamped files included); then `git reset --keep <the act's start>; echo "exit:$?"` (nothing was pushed); if its exit is not 0, STOP for the first re-baseline and record it; remove `C:/w7/stack` and `C:/w7/before` if present, then prove the dropped state: a8
into `<scratchpad>/RB/a8_dropped`, byte-identical to `a8_before` (or to the start a8, if step 2 had not run); the plain
diff exits 0 with `(+0 / -0)` on every preset; the `.ours.json` hashes equal `G0`'s; the two Python runs of the suite
green. The report puts the failure to the user. If act 5 drops, X1's and X3's patches (made on S-2) will not apply and are held by rule 5; the report names this as the cause.

1. **Will they apply, and is S-2 what was measured?** By a scratchpad script over the diffs, the code hunks of S-1
   and S-2 together equal K2-5's (`records/cc/reports/run6/held/K2-5.patch`), apart from S-1's printed label and
   tests; else the drop. In a scratch worktree at HEAD (`git worktree add --detach "C:/w7/stack" HEAD`), `git apply
   --3way --check` each of the four in order, then apply each; a conflict or failure is the drop. `git worktree remove
   --force "C:/w7/stack"`.
2. **The fresh "before" (the protocol's check 5):** a8 in the main tree with `--out-dir <scratchpad>/RB/a8_before`,
   byte-identical to **the start a8** (C and S-1 move no a8 figure), else the drop; `git worktree add --detach
   "C:/w7/before" HEAD` (**the parent**, kept until step 7); the `.ours.json` hashes into
   `<scratchpad>/RB/ours_before.json` (equal to `G0`'s, else the drop).
3. **The snapshot (the outgoing reference first).** As run 5's act 4 step 1, with the folder
   `tools/robust_stop/snapshot_<the run's date>_pre_run7_label_reading/` and §5's note. Commit (local): `reference
   (run 7): snapshot of the outgoing robust-stop reference before the label-reading re-baseline`.
4. **The four commits, in order, local** (apply with `git apply --3way`; the patch's own tests and the two Python runs
   of the suite each time, counts accounted for; the `.ours.json` hashes equal `G0`'s after each; any failure is the
   drop):
   - **K8-6.** a8 into `<scratchpad>/RB/a8_K8-6`: every file byte-identical to `a8_before` except the variant-(a)
     cells files' title line (three files), and no figure in `summary.json` differs. Commit: `tools (run 7, K8-6): the
     variant-(a) cells files call the music21-filtered count a lower bound on disagreement (M-S1)`.
   - **K1-3.** a8 into `<scratchpad>/RB/a8_K1-3`; `python tools/robust_stop_diff.py --candidate <that> --grader-change
     > <scratchpad>/RB/diff_K1-3.txt 2>&1; echo "exit:$?"` (exit 0). Commit: `tools (run 7, K1-3): the parser reads
     the When in Rome Neapolitan (N, N6) as bII`.
   - **K1-4.** a8 into `<scratchpad>/RB/a8_K1-4`; the plain diff (exit 0, `OVERALL: PASS`). Commit: `tools (run 7,
     K1-4): applied chains are rooted through the whole chain`.
   - **S-2.** a8 into `<scratchpad>/RB/a8_after`; the plain diff into `<scratchpad>/RB/diff_after.txt` (exit 0,
     `OVERALL: PASS`, every preset's runs line gives reference 3103, candidate 3100 and `(+3 / -6)` (match the counts, not the spacing)); the hashes into
     `<scratchpad>/RB/ours_after.json`. Commit: `tools (run 7, S-2): the label comparison treats notation the
     standards make equivalent as equal`.
5. **The protocol's checks, on the committed state.** The dump (`python -I tools/wir_placement_dump.py --tools-dir
   <dir> --corpus-root tools/corpus --wir-dir tools/dcml/when_in_rome --out <file>; echo "exit:$?"`) with `--tools-dir
   C:/w7/before/tools` into `<scratchpad>/RB/ticks_before.json` and with `--tools-dir tools` into
   `<scratchpad>/RB/ticks_after.json`; then `python tools/wir_placement_check.py --role placement --before-tools-dir
   C:/w7/before/tools --after-tools-dir tools --corpus-root tools/corpus --wir-dir tools/dcml/when_in_rome
   --before-a8 <scratchpad>/RB/a8_before --after-a8 <scratchpad>/RB/a8_after --before-dump
   <scratchpad>/RB/ticks_before.json --after-dump <scratchpad>/RB/ticks_after.json --before-hashes
   <scratchpad>/RB/ours_before.json --after-hashes <scratchpad>/RB/ours_after.json --run2-ticks-after
   records/cc/reports/run2_g3/ticks_after.json --out-dir <scratchpad>/RB/checks; echo "exit:$?"` (without `-I`; read
   `--help` for the names). **Every judged check holds** (checks 2 and 4 with C's new causes, every moved label and run
   listed and explained by one of them); **every figure and interval of the stacked table in
   `records/cc/reports/run6/held/stacked.md` equals the check's, to the stored precision, on every preset;** and the
   runs added and removed (`diff_after.txt` and the variant (b) run lists) are the 3 and 6 named in
   `records/cc/reports/run6/held/K1-3.md` and `K1-4.md`. Else the drop.
6. **The re-baseline (#14; ratified 17:28), local.** As run 5's act 4 step 7, with §5's arguments and texts: the
   re-stamp from `<scratchpad>/RB/a8_after` (exit 0); **proof:** the plain diff of `a8_after` against the re-stamped
   reference exits 0, `OVERALL: PASS`, runs `(+0 / -0)`; the manifest's `reproduce_status` reads root 86.6117, rn
   72.5460, key_home 56.4364, key_local 82.5594 on every preset; the presets' `class_b_root_disagree_dur` 1,007,640,
   `scored_dur` 8,078,400, `coverage.wir_covered` 316, and its run count 3100; `summary.json`'s `agg.bucket_dur` per
   preset equals the stacked table's buckets; every current figure in §5's inserted texts equals the manifest's at the
   rounding shown (by a scratchpad script; the historical 3103 and 4547 are checked against the manifest's superseded
   records). The two Python runs of the suite are green. Stage each re-stamped file, `tools/robust_stop/README.md` and
   `docs/rules/gate_and_preset_policy.md` by path; commit (local): `reference (run 7): re-baseline at the
   label-reading fixes (K1-3, K1-4, K2-5's spelling, K8-6), ratified 2026-12-22 17:28`. Any failure is the drop.
7. **Push** the six commits together (`git push`), check the refs, remove `C:/w7/before`. **From here, "the a8 of the
   state it lands on" is `<scratchpad>/RB/a8_after`** (or the start a8, if act 5 dropped).

### Act 6 — the other Python patches

**Order:** R, X1, X2, X3, L (each as act 4's steps 1 to 4, against the a8 of the state it lands on; act 4 step 1's "before" runs of a touched tool's recorded command are the session's, never only the piece's). **L** is also proved by `run_validation.py` before and after (its `--output` under `<scratchpad>/A/<patch>/`), outputs equal or each difference declared, and by the byte-identity of every score `run_validation` launches (its brief). L's patches that
need its batch runs carry the before and after figures from L's own measurement (its brief).

### Act 7 — the C++ patches (the session, in the main tree)

**Order:** B4, B1, B2, B3, B5, then P2, P3, P4, P5. A piece that returns late waits; a later one that has returned goes
before it only if their patches touch no common file. **For each patch:**

1. As act 4 step 1 (the piece's files are its heading's; a C++ test file and its `CMakeLists.txt` line are allowed
   where its brief says).
2. **Before applying**, if the patch adds a behavior test, build the test target with the test file alone (apply only
   the test file's hunk and its CMakeLists line, by `git apply --include=<paths>`), run the test (it must fail, or for
   a performance count test show the old count), and restore those paths (rule 5).
3. Rule 11 first (no run alive). Apply; build the targets of first check 8 (background, waited for); run **the suite** at once, each count equal to
   the last committed count plus the patch's new tests; a snapshot failure means a golden moved: held.
4. **The analysis outputs:** `run_bach_preset.py` as act 2 step 3, Baroque only, with `--batch-analyze
   ninja_build_rel/batch_analyze.exe`, into `<scratchpad>/F/<patch>/baroque`: byte-identical to the baseline's
   Baroque, file by file; else held, with the diff of the first five files that differ. **For the last patch of each
   piece**, also Jazz and Default, each byte-identical to the baseline's. If the Baroque pass took more than 20
   minutes in act 2, the Baroque check runs only after each piece's last patch, and a difference there is traced by
   re-running it on each of that piece's patches in turn. **For B1, B2 and B5** (code the joint path does not run), also the legacy pass (act 2's `start_legacy`) and the dump passes (`start_dumps`, same folder and flags) after the piece's last patch, each byte-identical, every dump file compared; else held.
5. a8 (block (A)'s first command) into `<scratchpad>/C/<patch>/a8`: byte-identical to the a8 of the state it lands on. This is a sanity check only (a8 reads the committed corpus, not the new binary); step 4 is the proof.
6. The patch's own commands (the piece's). **P3 is never committed:** after its proof, and its timing run once no subagent is running and nothing else runs (wait for that), its paths are restored by rule 5 and the patch is recorded as held for the user, with its proof and timing. **P5** is proved also by its test at 1, 2, 3 and 7 threads and with more threads than work items, and by two Baroque passes with the thread count forced to 1 and to the maximum, each byte-identical to the baseline. **P3's** proof also: its fixed-interleaving test hook, `composing_tests` with `--gtest_repeat=200 --gtest_shuffle` on its tests, and `notation_tests` repeated 20 times. Otherwise commit with the piece's subject prefixed `fix (run 7, <piece>): ` (or
   `perf (run 7, <piece>): ` for P2 to P5), push, check the refs.

### Act 8 — the timings, alone

Once acts 4 to 7 are done and no subagent is running (no `batch_analyze.exe` or test executable alive, by `Get-Process`), run each P piece's timing command, before (always on `<scratchpad>/bin/`'s start copies, with tests that exist at the start) and after (at HEAD's build),
one after the other, with nothing else running; record each line, and say in the report that nothing else ran. A held
piece's timing is skipped.

### Act 9 — two reviewers in one message, then the worktrees removed

Make `<scratchpad>/V1/` and `<scratchpad>/V2/`. Start two fresh subagents (`model: opus`) in one message. **V1**
reviews the Python commits (C, S-1, act 5's four, R, X1, X2, X3, L) and act 5's checks and re-baseline; **V2** reviews
the C++ commits (B1 to B5, P2 to P5). For each commit: its diff, its rows or items and their texts, the prediction,
the figures file if any: is each verdict right, does anything change what it should not (an a8 figure, an analysis
output, a golden, a committed record), does each behavior test fail on the code before, and does each piece's list of
moved side figures hold. Each writes `<scratchpad>/<V>/review.md`, first-kind points (a wrong verdict, a figure,
output or record moved, a behavior test that cannot fail) apart from the rest. **A first-kind point on a commit:**
`git revert --no-edit <commit>; echo "exit:$?"`; on a conflict, `git revert --abort`, push nothing, and record it for
the user; otherwise run that commit's proof on the result before pushing (a failed proof: `git reset --keep HEAD~1;
echo "exit:$?"`, push nothing, record it). **A first-kind point on act 5** is recorded for the user, never reverted
by the session (the re-baseline is the user's). Then `git worktree remove --force` each worktree, `git worktree prune`,
and remove `C:/w7` if empty.

### Act 10 — the evidence and the report

Copy into `records/cc/reports/run7/`: each piece's `prediction.md` and `lines.csv` (as `<piece>_…`), `figures/`,
`held/`, `RB/checks/`, `RB/diff_*.txt`, act 2's baseline comparison summary (not the outputs), the timings' lines, the
two reviews, `G0/diff_start.txt`, and `worklist_verdicts.csv`: the worklist with `verdict` and `commit` added, all 118
rows filled. Run `python tools/audit/size_cap_check.py; echo "exit:$?"`; stage the evidence by path.

Write `records/cc/reports/cc_report_fix_plan_run7_2026_12_22.md`: §1 the first checks, start lines and act 2's
baseline (wall times, the comparison with the committed corpus); §2 the commits, in order, with subjects, rows or
items closed, and what each proves; §3 act 5: the snapshot, the four commits, the checks, the figures against the
ratified ones, the re-baseline (or where it stopped and why); §4 the held patches, each with its cause and figures;
§5 the timings, before and after; §6 the worklist's verdict counts per piece and per verdict, and the rows left
`held` or `waits` with where each goes (the second re-baseline, group 3, L3, a committed record); §7 the reviews and
what was reverted; §8 departures from this instruction; §9 **for the user**, in plain words: whether the first
re-baseline landed and its figures; each held patch; anything that moved that was not expected; the committed records
now stale; and the open-items lines this run would change (proposed, not written). Stage the report, commit (`report:
run 7 of the fix plan`), push, check the refs.

### What this run does not do

It does none of the second re-baseline (17:28 Q3 (a), Q4 (a′), Q5 (b), the gate's Roman-numeral column in M-S24's
form): no block (A) or (B) rule changes, no counting or home-key change, no intervals in the gate's report. It
regenerates no fitted record (OI-422), refreshes no golden, writes no open-items row or status, and changes no
analysis output.

## 4. The pieces' briefs

### C — the placement checker's two cause classes (`tools/wir_placement_check.py`)

OI-410; Part B item 2 of the 17:28 surface. The protocol's check (2) asks that every moved label be classed by cause
"from the score's bar structure, any other move explained", and check (4) that every moved root-failing run be
explained. Add two cause classes, each assigned only from evidence the checker computes, never by stem: **"label newly
read"** (a label present after and absent before at the same tick, where the before side's parse of that file shows no
label there and the after side's label is one the before parser skipped: read both sides' parsed labels through their
own tools dirs; at a place where a newly read label replaces another, both the label added and the one it replaces are classed "label newly read") and **"root changed at an unchanged place"** (a label at the same tick on both sides whose root pitch class differs). The `against_run2` comparison explains its rows by the same two causes. A label pair that fits neither stays UNEXPLAINED. Tests on fixtures (a new file under `tools/tests/`),
failing on the code before: one per class, one for the replacement case, one for an `against_run2` row, and one that a moved label with neither cause stays UNEXPLAINED. **Every move the check now classes** is listed in your notes with its file, tick, label text before and after, and both readings. Then run
the checker with run 6's K1-3 and K1-4 stacked states as run 6 did (`records/cc/reports/run6/held/K1-3_checks/`,
`K1-4_checks/`: re-create the after side in a scratch worktree with the patch applied) and show that checks 2 and 4
now hold with every move under one of the two causes. Must not change any other verdict on run 5's inputs: re-run the
checker on run 5's commit check (`records/cc/reports/run5/checks_C/`) inputs if they are kept, or say which are not,
and compare.

### S — K2-5 split in two (`tools/compare_rn.py`, `tools/tests/`)

Part B item 1. From `records/cc/reports/run6/held/K2-5.patch` make two patches on the landing: **S-1, exact only:**
compare_rn's own `rn_agree` counts only exact matches (the `format_report` and `format_grid_report` hunks, the
docstring's `rn_agree` line), **labeled "whole label (exact)"** in its printed lines, with the partial share still
printed on its own line; its tests. It moves no a8 figure (a8 has its own Roman-numeral column). **S-2, the spelling
part:** `_comparable_notation` and its use in `classify_pair`, and its tests; it moves a8's exact/partial split
(act 5). Each must apply alone on the landing and S-2 also on S-1. Measure `compare_rn --wir-bach` (baroque) before
and after S-1, and after S-1 with S-2, by duration and by region count. **Together, S-1's and S-2's code hunks must equal K2-5's** (act 5 step 1 checks it). S-1 is labeled and keeps clear of `_comparable_notation`; X1 and X3, which also edit `compare_rn.py`, are told S's patches land first (run 6 measured 72.5 → 53.5 % for both
together; expect about 52.9 % for S-1 alone): write them for act 4 step 3.

### R — K7-5 re-made, the two stale comments, and `BUILD_AND_TEST.md` (`tools/run_bach_preset.py`, `tools/characterise_bir_false.py`, the files `records/cc/reports/run6/held/K7-5.patch` touches, `BUILD_AND_TEST.md`)

OI-409, OI-419, Part B items 3 and 4. Re-make K7-5 so that every module that needs the corpus manifest's names imports
them from `run_bach_preset` (the committed home, K3-2); no module imports `characterise_bir_false` for them; K7-5's
own schema stays its own (#6, reviewer V1 of run 6). Its tests (from K7-5's patch, adapted). Correct the "kept in sync" comments at `run_bach_preset.py:39` and in `characterise_bir_false.py` (lines 43 to 45 at the landing: "Readers of this module keep using cbf.MANIFEST_NAME…"; re-find by text). K7-5's run 6 patch has no `lines.csv`; R writes one for OI-409 and OI-419. In `BUILD_AND_TEST.md`:
the quoted "Three-way music21_dcml_agree genuine errors" line becomes what the tool now prints (a lower bound on
disagreement, K3-3), and the Corpus Regression Check's legacy commands gain the `--expect-arm` they now need on a
joint-arm corpus (K3-2), read at the code (#10). A plain import cycle check: `python -c "import tools.run_bach_preset,
tools.characterise_bir_false"` style imports from the repository root succeed, in both orders.

### X1 — held lines whose fix lies in the comparison modules (`tools/compare_rn.py`, `tools/compare_analyses.py`, `tools/characterise_bir_false.py`, `tools/tests/test_metric_scripts.py`)

Your 11 rows (run 6 held each because its fix lay in a file another piece owned). **S's patches land first** in `compare_rn.py`: make yours on S-1 and S-2 (in `<scratchpad>/S/`) and keep clear of `_comparable_notation` and the `format_report`/`format_grid_report` hunks. Rows of yours whose fix lies outside your files are expected to stay `held`. **F-7.10-13 is a rename only.**  The word **`genuine`** in a
music21-filtered total (F-7.7-10, F-7.17-2) becomes a lower bound on disagreement, as the ratified M-S1 says; the
pinned expected strings in `test_metric_scripts.py` that hold it change with it (rule 1's exception; list each). The M-S27 (b) and (d) values (H-7.12-33, H-7.8-26) get one home in `compare_rn` as functions with tests, **except a value read against the home key, which is `held`** (17:28 Q3); their callers (`classify_key_disagreement`, `mode_grading_adjudication_probe.py:279`) stay `held` with where. A row whose fix changes what counts as agreement, a denominator or how
a key is graded (rule 7) is `held` for the second re-baseline. F-7.S-1 closes only when its parts in X2's files (F-7.13-2, F-7.14-8) are committed; its a8 part is K8-6 (act 5): say so in its note.

### X2 — held lines whose fix lies in the K7 and K4 tools, and in files no piece owned (`tools/oracle_root_metric.py`, `tools/tests/test_oracle_root_metric.py`, `tools/run_validation.py`, `tools/run_bach_preset.py`, `tools/measure_joint_probe.py`, `tools/conformal_check.py`, `tools/theta_fit.py`, `tools/rerun_dcml_comparison.py`, `tools/analyze_bir_true_iter19.py`, `tools/compare_progressions_oracle.py`, `tools/l15_split.py`, and the test file H-7.16-6 names)

Your 14 rows. The #6 copies call their one home (`compare_rn.CROSS_CORPORA`, `compare_rn._find_tsv` and `_pct`,
`analyze_inversion_errors._infer_quality`, `key_change_matcher.match_changes`, the score-selection helper in `run_bach_preset`); **H-7.9-22** is `held` for the second re-baseline (its fix, in `compare_analyses`, changes how a label is graded);  H-7.16-6's fixture follows the onset unit K1-1 settled (OI-416). `theta_fit.py` and
the calibration code: change no committed output (OI-422); a fix that would change what a fit, a calibration map or a fold assignment produces is `held` (it waits for group 3's refit, OI-422), with a test on fixtures that shows the change. Rows touching the same lines as R's patch in
`run_bach_preset.py`: make your patch on R's (`records/cc/reports/run6/held/K7-5.patch` shows the region) or say it
must follow R.

### X3 — the gate tool's own copies (`tools/a8_rebaseline_measure.py`, `tools/compare_rn.py`, and the files holding the copies your rows name)

Your 4 rows: `a8`'s `batch_gate_cases` root copy (H-7.7-36), `merge_runs` nested in `measure_preset` (H-7.7-21), the
When in Rome fingerprint computed inline (H-7.8-11), and the duplicated grid loops (H-7.10-41): `a8` exposes each as
one function and the copies call it. **a8 must stay byte-identical** (act 4 step 2): any change to what a8 writes is
`held`. Make your patches on X1's `compare_rn.py` if you touch the same lines (X1's patch is in `<scratchpad>/X1/`
when it returns; otherwise say yours must follow X1). Rows that would rewrite a line marked `N` in run 6's worklist
(`records/cc/reports/run6/worklist_verdicts.csv`) are `held` for the second re-baseline.

### L — the launcher's byte-identity claims and the pedal probe (`tools/run_validation.py`, `tools/run_bach_preset.py`, `tools/measure_joint_probe.py`, `tools/check_parity.py`)

Your 5 rows. **First establish** (H-7.14-19) with `<scratchpad>/bin/batch_analyze.exe` only: does the analysis output
stay byte-identical across (a) the argument path form (forward and back slashes, relative and absolute), (b) the
offscreen Qt platform on and off, and (c) each dump flag `run_bach_preset` can pass, on the 20 chorales in `<scratchpad>/F/sample20.txt` (act 2), comparing every output and dump file; write each result. **Also** run every score `run_validation` launches (its list) under its own launch and under `run_bach_preset`'s, with the binary copy, and compare every output; `run_validation`'s own `--output` goes under `<scratchpad>/L/`.  H-7.8-18 is at `tools/check_parity.py:93`. Only where (a) to (c) and that comparison hold, route `run_validation`'s launch
through `run_bach_preset`'s launcher (H-7.14-25, H-7.14-26, H-7.8-18); else those stay `held` with the evidence.
**H-7.12-15:** `measure_joint_probe` reads the probe's `pedalBassPc`, not `bassPc`; it moves the recorded
`pedal_owed_p1` figure of `tools/reports/joint_probe_measure.json`, so produce the `--dump-joint-probe` output once
with the binary copy (3 presets × the probe's score list, up to K processes, output under `<scratchpad>/L/`) and
compute the figure before and after the fix from the same dump (never write `tools/reports/`). Your patches follow R's
and X2's on `run_bach_preset.py` (make yours on theirs when they return, or say yours must follow).

### B1 — the batch tool, first part (`tools/batch_analyze.cpp`, the file's lines up to about the audit's line 2200; `tools/test_batch_analyze_regressions.py`)

Your 24 rows (run 6 marked them `K5-run7`). The batch tool's comments, literals, branches and copies (the defect types
in the rows); M9's provenance rows (F-7.2-12, F-7.3-1). **The tool's default output (the `.ours.json` files) must not change** (act 7 step 4): a fix that would change it is `held` with what it changes. A new or changed diagnostic flag is tested by your own new script `tools/test_batch_analyze_B1.py` (same arguments as `test_batch_analyze_regressions.py`; the session adds it to the suite), never by editing the shared regression script. Other pieces patch the same file in other line ranges (B2, B3, B5): keep each hunk inside your rows' functions,
and never reformat lines you do not fix.

### B2 — the batch tool, second part (`tools/batch_analyze.cpp`, the audit's lines about 2200 to 4700; `tools/compare_l6_oracle.py` for F-7.4-2's Python half; your own `tools/test_batch_analyze_B2.py`)

Your 20 rows: the B1-B9 headings' place (F-7.4-1), the cadence and phrase dumps (F-7.4-2, F-7.4-3) and the region of
the audit's `3123` function (H-7.4-21 to H-7.4-27). As B1's rules. The Python half of F-7.4-2 must leave every figure
`compare_l6_oracle` printed in run 6 (`records/cc/reports/run6/figures/`) unchanged, or measure it before and after.

### B3 — the batch tool's joint path and the joint arm's render and decoder comments (`tools/batch_analyze.cpp` from about the audit's line 4700; `src/composing/analysis/joint/jointrender.cpp`, `jointdecoder.cpp`, `jointdecoder.h`, `jointprimitives.cpp`; your own `tools/test_batch_analyze_B3.py`)

Your 26 rows (M6 and the joint path's literals and branches; H-7.5-38 was done in run 2's R2, `17543b70fb`: mark it
`already-fixed` if HEAD shows it). **Under `src/`, change only comments, names and dead code** (no behavior): a row
whose fix changes what the joint arm computes is `held` (the G3 rule: it waits for group 3). The snapshot goldens and
act 2's baseline prove it. **Keep your `src/` hunks out of the functions P4 and P5 change** (the decoder's inner scoring loops); if a row needs them, `held` with "after P4/P5".

### B4 — the key-collection probe's fields (`src/composing/analysis/chord/keycollectionprobe.h`, `keycollectionprobe.cpp`)

Your 6 rows (H-7.1-1, H-7.1-3, H-7.1-4, H-7.1-5, H-7.1-7, H-7.1-8; defect types DT-26, DT-9, DT-6, DT-23, DT-25). Comments, names and dead fields only; no behavior. Read every reader of
each field (`git grep`) before removing or renaming it.

### B5 — the batch tool's dumps and their records (`tools/batch_analyze.cpp`; `src/composing/analysis/` only for a dump-only accessor; `tools/theta_fit.py` read only)

Your 7 rows: publish the registered parameter defaults in a dump (H-7.15-5); mark in the fullspine dump the slices a
fire re-resolves (H-7.18-8) and the override decision (F-7.18-7); a dump manifest that stamps each dump's preset,
analysis path and `--no-fine-grain-override` (H-7.18-9, H-7.7-17, OI-129); expose θ to `--param-override` only if the default run's output is unchanged and the change lies only in `batch_analyze.cpp`, else `held` (H-7.18-16); a joint-arm carried-key menu in `--dump-joint-probe` (H-7.8-20). The D2 halves of H-7.7-17 and H-7.8-20 (how a key is graded) are `held` for the second re-baseline.
**Each new output goes only to a dump file a flag asks for**; the default output does not change (act 7 step 4). Each gets a case in your own `tools/test_batch_analyze_B5.py`. Make your patches on B1 to B3's where you touch their regions (theirs are in
`<scratchpad>/<B>/` as they return), or say yours must follow.

### P2 — skip the decode when nothing is shown (OI-387's remedy 2; `src/notation/internal/` files you name)

**For every P piece:** its timing command must run, for act 8's "before", on the start copies in `<scratchpad>/bin/` with tests that exist at the start (name them), and for "after" on HEAD's build. 

`open_items/OI-387.md` and paste 2's report (`records/cc/reports/cc_report_audit_bundle47_pass2_p4_2026_12_20.md`
§10.3). Find each path that decodes the whole score when no annotation, status-bar reading or tuning will use the
result (read the callers of the record produce and of `analyzeHarmonicContextAtTick`), and skip the decode there.
**Every shown result must stay the same.** A test in `notation_tests` (a new file, its `CMakeLists.txt` line after
the last record test's) with the produce counter (`notationRecordProduceCount()`): the count does not rise where
nothing is shown, and rises as before where something is. Also a test that a shown result (the status-bar text and the tuning of one note) is the same before and after. Give a timing command (a gtest filter on a large score).

### P3 — decode in the background (OI-387's remedy 3; `src/notation/internal/` files you name)

As P2's sources. **Make your patch on P2's** (`<scratchpad>/P2/`). **P3 is held for the user whatever its result** (act 7 step 6): it is applied, proved and timed, then restored. Move the whole-score decode that the note seam and the status bar wait on off the UI thread, keeping
P2 of run 1's record cache (`58e09e7dfa`) as the one store, with these limits: a result is never applied to a score
that changed after its decode started (key it as run 1's P2 does); nothing reads the score from another thread while
an edit is open (`undoStack()->hasActiveCommand()`); a test can wait for the result. **If you cannot show at the code
that no other thread touches the score while it decodes, STOP the piece and return what you found** (this is the
riskiest remedy; a plain STOP is a good result). Tests in `notation_tests` (a new file): the result equals the synchronous one; an edit during the decode discards it; and a test hook that forces a fixed interleaving (the edit lands at a chosen point of the decode). Give a timing command for the UI-thread wait.

### P4 — each note's emission inputs once per decode (OI-387's remedy 4; `src/composing/analysis/joint/` files you name)

Precompute, once per decode, each note's inputs to the emission score that today are recomputed per state or per
frame (read the decoder's inner loops first and name what is recomputed). **Bit-identical results:** the same
floating-point operations in the same order; the snapshot goldens and act 2's baseline prove it. A count or timing
test (a new file in the composing tests folder, its `CMakeLists.txt` line) and a timing command (one decode of a
large score; paste 2's report gives 141.7 s for Brandenburg 4 III).

### P5 — the decoder's content scoring in parallel (OI-387's remedy 5; `src/composing/analysis/joint/` files you name)

Parallelize the decoder's content scoring across states or frames **keeping each compensated sum on one thread** (no
reduction across threads changes any sum's order), with the thread count taken from the existing setting or `std::thread::hardware_concurrency()`, and a run-time switch that `batch_analyze` honors (an environment variable or a flag, named in your notes) to force the thread count, for tests and for act 7's forced passes. **Bit-identical results** at one thread
and at many: a test that decodes one score at 1, 2, 3 and 7 threads and at more threads than work items, and compares every output value bit for bit; the snapshot goldens
and act 2's baseline prove the rest. Make your patch on P4's if you touch its lines (P4's is in `<scratchpad>/P4/`
when it returns), or say yours must follow. A timing command at one thread and at the default.

## 5. The texts

The `> ` markers below only set the texts apart: they are not part of what is written.

**`SNAPSHOT_NOTE.md`** (in the snapshot folder):

> # Outgoing reference snapshot: the copy taken before the label-reading re-baseline (<the run's date>)
>
> **Why this exists** (O-12; #16; block (A)'s re-baseline discipline and its protocol, check 5). The outgoing
> `tools/robust_stop/` reference is preserved byte for byte before the re-baseline the user ratified on 2026-12-22 at
> 17:28 (`records/cowork/rulings/cowork_rulings_log.md`), in its own commit, before the fixes'.
>
> **What this is.** An exact copy of every file directly in `tools/robust_stop/` as it stood before run 7's fixes: the
> When in Rome alignment reference of 2026-12-22 (root-agree 86.59 %, RN-agree 72.53 %, key-agree vs home 56.44 %, vs
> local 82.57 %, class-(b) hard-stop duration 1,009,320 per preset, 316 chorales graded).
>
> **What replaced it.** The re-baseline at the label-reading fixes (fix plan runs 6 and 7): the parser reads the When in
> Rome Neapolitan and roots applied chains through the whole chain, the comparison treats notation the standards make
> equivalent as equal, and the variant-(a) files call the music21-filtered count a lower bound. Measurement:
> `records/cc/reports/cc_report_fix_plan_run6_2026_12_22.md` (`run6/held/stacked.md`); commits:
> `records/cc/reports/cc_report_fix_plan_run7_2026_12_22.md`.

**The re-stamp's arguments** (as run 5's act 4 step 7, with these values):
- `--artifact`: "the label-reading re-baseline (fix plan runs 6 and 7, user-ratified 2026-12-22 17:28) of the When in
  Rome alignment robust-stop reference (variant-b union-of-boundaries; root governs, RN + key home/local tracked). The
  parser reads the When in Rome Neapolitan (N, N6) as bII and roots applied chains through the whole chain; the label
  comparison treats notation the standards make equivalent as equal; the variant-(a) cells files call the
  music21-filtered count a lower bound on disagreement. The analysis is unchanged: every .ours.json hash equals the
  OI-178 reference's corpus. PRESET-INDEPENDENT."
- `--dispatch`: "records/cc/instructions/cc_instruction_fix_plan_run7_2026_12_22.md (fix plan run 7; ratified
  2026-12-22 17:28)"; `--date`: the run's date; `--head`: HEAD, short; `--corpus-hash`: "unchanged since the OI-178
  adoption (17,644 .ours.json hashes equal to run 5's start, run 7 first check 9)"; `--snapshot`: the snapshot folder;
  `--ratified`: "2026-12-22 17:28 (the rulings log)"; `--adoption-commit`: "the re-baseline commit of fix plan run 7
  (records/cc/reports/cc_report_fix_plan_run7_2026_12_22.md)".
- `--instrument-note`: "The instrument changed (block (A)'s protocol; class (i) for K1-3, class (ii) for K1-4 and the
  spelling equivalence): a8 reads the When in Rome labels through dcml_parser with the Neapolitan read and applied
  chains rooted through the chain, and compare_rn's exact test compares labels in the one notation the standards make
  equivalent. The manifest is derived by tools/robust_stop_restamp.py from the candidate summary.json (#17f)."
- `--reproduce-note`: the manifest's current reproduce note, unchanged.
- `--supersedes-key`: `superseded_oi390_wir_alignment`; `--supersedes-note`: "the When in Rome alignment reference
  (2026-12-22, fix plan run 5), graded before the label-reading fixes, 316 chorales; preserved in
  snapshot_<the run's date>_pre_run7_label_reading/."

**`tools/robust_stop/README.md`:** before the paragraph that begins `**★ RE-BASELINED 2026-12-22 (the When in Rome
alignment repair`, insert one paragraph: `**★ RE-BASELINED <the run's date> (the label-reading fixes, fix plan run 7,
user-ratified 2026-12-22 17:28).**` followed by the artifact text in plain sentences, the four columns and the
class-(b) duration from the manifest, `316 of 352 scores graded`, and the snapshot folder's name; add the snapshot
folder to the Files table with one line. Change nothing else.

**`docs/rules/gate_and_preset_policy.md`:** in each of the two places that begin `**★ Ratified baselines —
RE-BASELINED AT THE WHEN IN ROME ALIGNMENT REPAIR` (block (A), near line 52; the A-8 dual-track paragraph, near line
356), insert immediately before it, as its own paragraph with a blank line before and after:

> **★ Ratified baselines — RE-BASELINED AT THE LABEL-READING FIXES, <the run's date> (user-ratified 2026-12-22 17:28,
> the rulings log; judged by this block's protocol; measurement `records/cc/reports/cc_report_fix_plan_run6_2026_12_22.md`,
> commits `records/cc/reports/cc_report_fix_plan_run7_2026_12_22.md`).** The parser reads the When in Rome Neapolitan
> and roots applied chains through the whole chain, and the comparison treats notation the standards make equivalent
> as equal; the analysis is unchanged. One value per column, all three presets: **root-agree 86.61 %, RN-agree
> 72.55 %, key-agree vs HOME/global 56.44 %, key-agree vs LOCAL 82.56 %** (variant b, 316/352 coverage); **the
> hard-stop class-(b) root-disagree duration is 1,007,640 ticks per preset** (scored duration 8,078,400). Outgoing
> reference: `tools/robust_stop/snapshot_<the run's date>_pre_run7_label_reading/`.

Then in each old paragraph replace the words `★ Ratified baselines — RE-BASELINED AT THE WHEN IN ROME ALIGNMENT
REPAIR` with `Superseded <the run's date> — the baselines RE-BASELINED AT THE WHEN IN ROME ALIGNMENT REPAIR`. In block
(A)'s description of the committed reference, `**3103 runs on every preset** since the When in Rome alignment
re-baseline 2026-12-22` becomes `**3100 runs on every preset** since the label-reading re-baseline <the run's date>
(3103 under the When in Rome alignment reference of 2026-12-22; 4547 under the OI-178 adoption reference of 2026-07-26)`, replacing the text up to that parenthesis's close; the figures from the
manifest (every figure in the inserted texts equals the manifest's at the rounding shown, by a scratchpad script that
reads both). Nothing else in the file changes.

## 6. Notes for the session

- The worklist's `place` is the audit's address; the code has moved since: pieces re-find lines by their text.
- The second re-baseline (17:28 Q3 to Q5) is the next run's, after the Cowork side rewrites blocks (A) and (B); this
  run's report lists the rows it leaves for it.
- The held patches and anything for the user come back from the Cowork side as one decision surface; the report gives
  facts only.
