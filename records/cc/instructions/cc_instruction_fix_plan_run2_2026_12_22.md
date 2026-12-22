# CC instruction: run 2 of the fix plan: the register's new rows, run 1's three follow-ups, and the When in Rome alignment repair measured under its new protocol (not re-baselined)

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** Every subagent runs on `model: opus`.
> **Parallel by design** (the user's rule of 2026-12-18, 22:28; rules in force §1 item 28). After the first checks and
> one landing commit, **seven pieces start in one message** (act 3): R1 to R3 (run 1's follow-ups, C++), G1a and G1b
> (the When in Rome readers routed through the shared loader), G2 (the gate tool's declared grader-change mode) and G3
> (the alignment repair and its checks). Every piece works in **its own git worktree** and returns a patch. **Kept in
> sequence, and why:** the session applies the patches one at a time (act 4), because there is one build folder and
> each change must be proved on its own on the tree it lands in; G3's "before" must be measured at G3's own parent
> (the gate protocol, check 5), so G3 lands last. Within each proof the tests run at once.
> **What the user ruled** (the rulings log): 2026-12-21, 23:37, run 1's five points (P1's tuning change ratified and
> its duplicated lookup removed in run 2; empty joint analyses to fail loudly in run 2; a re-runnable test for M5's
> C++ writers; seven new register rows and eleven notes); 2026-12-22, 00:22, the gate's protocol for the When in Rome
> alignment repair (now written into block (A) of `docs/rules/gate_and_preset_policy.md`, landed in act 1, before the
> repair, as #22 asks); 00:33, the reader unification goes in group 3 (not this run). **Nothing is re-baselined in this run,
> and the repair is not committed:** the protocol passes a grader-placement commit only with its five checks AND the
> user's ratified re-baseline, the outgoing reference snapshotted first. So this run builds the repair, runs its five
> checks and its before and after table, and records the patch and its evidence under `records/cc/reports/run2_g3/`;
> the repair's commit, the snapshot and the re-baseline are made together in the next run, after the user ratifies
> (#14); that run measures the before again at its own
> parent. Block (A)'s published columns keep reproducing at HEAD meanwhile.
>
> **Checked before release by the writer:** the register edits were applied on a clone at `5a3209a31a` and all four
> register checks passed there; every code place below was read at `5a3209a31a`; every blob below was read on the
> computer after landing.
> **Fresh reader's check:** RECORDED, 2026-12-22: three fresh readers in turn and one corrections reader (rule 27).
> Reader 1: 8 of the first kind (G1's population, G1b's heading, G3's before dump, G3's dependence on G2, the before
> runs, committing G3 before the ratified re-baseline, the protocol's checks 3 to 5, the notation count), 12 wording;
> reader 2: 5 (check 1's line, pieces' data access, R3's before, scripts writing in the tree, G3's reach into the
> fitted tables' generators and check 4's scope), 10 wording; reader 3: 2 (the embedded weights' search reached
> through `probe_run`, probes wrongly exempted; resolved by one placement and a point for the user), 4 wording;
> the corrections reader: none of the first kind, 4 wording. All corrected.

**This instruction's path** is `records/cc/instructions/cc_instruction_fix_plan_run2_2026_12_22.md`. **The protocol**
is the bullet of block (A) that begins `A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS CHECKS` (find it with the Grep
tool). **The run 1 report** is `records/cc/reports/cc_report_fix_plan_run1_2026_12_21.md`.

## 0. Positions

Phase 5 of 5 (the fix plan); group 1 of 5 (measurement: the alignment repair) with run 1's follow-ups; run 2 of the
fix plan; paste 1 of 1 for this run. Pieces: 7 (R1, R2, R3, G1a, G1b, G2, G3; G3 built and
checked, not committed). Acts: 7.

## 1. Rules (they bind the session and every subagent)

1. **What may change in the repository:** act 1's files, as they are on disk, never edited; each piece's patch as
   the session applies it in act 4 (the files its brief names, and new tests); the report. Nothing under
   `tools/robust_stop/` (G2 changes only `tools/robust_stop_diff.py`, which is not under it), `tools/corpus/`,
   `docs/`, the specifications, `STATUS.md`, `DECISIONS.md`, `OPEN_ITEMS.md` or `open_items/` is changed after act 1.
   **No golden is refreshed, no reference is re-baselined, no snapshot folder is made.**
2. **Never stage** `tools/audit/claude_md_finer_archive.json` (modified, not yours), any untracked file this
   instruction does not name (there are many: `Claude outputs/`, `docs/research_papers/`, the two strays of run 1),
   or any path not named here. Stage each file by its own path; never `git add -A` or a folder.
3. **The working-tree read rule** (`docs/rules/bash_rules.md`, CLAUDE.md): read files with the Read and Grep tools;
   the shell is for `git`, builds, tests, `python` on the scripts this run names or writes, `date` and `mkdir`. Every
   command that may return non-zero ends with `; echo "exit:$?"`; large output goes to a scratchpad file, read with
   the Read tool. A build or run that may pass ten minutes starts in the background, its output to a scratchpad file,
   and is waited for until its exit line.
4. **A search for a caller, reader or writer** uses `git grep` (the Grep tool hides the nine tracked `tools/cc_*`
   files), over `src/` and `tools/` (outside `tools/audit/`).
5. **A surprise is a STOP for its piece, not for the run** (#13): a patch that does not apply, a build that fails for
   a reason that is not a plain slip (a missing include, a typo, a wrong qualifier; corrected and listed), a test that
   fails, a golden that moves, an a8 figure that moves where this instruction says none may, or code that contradicts
   a premise stated here. The session restores the piece's files (`git checkout HEAD -- <path>` per changed path; for
   each new file `git rm --cached -q -- <path>` then `os.remove` by `python -c`; then `git diff --cached --name-only`
   and `git status --porcelain -- src/ tools/` show none of the piece's paths), records the piece as **held** with
   what it found, and goes on. A conflict is any output line containing `with conflicts`, or any `U` in `git status
   --porcelain`, whatever the exit code; a conflict confined to a source list in a `CMakeLists.txt` is a plain slip
   (keep both lines). **A STOP for the run:** a first check that fails, the landing failing, or the start state's
   tests failing. **G3's own stops** are the protocol's: any of its five checks failing stops G3 for the user (its
   patch and evidence are recorded as act 5 step 5 says, and the report puts the failure to the user).
6. **Subagents.** Start each with the Agent tool, `model: opus`, all seven in one message. Give each only: its
   piece's name; the landing's hash; this instruction's path (`C:\s\MS\records\cc\instructions\cc_instruction_fix_plan_run2_2026_12_22.md`);
   the absolute paths of its scratch folder `<scratchpad>/<piece>/` and its worktree `<scratchpad>/wt-<piece>/`. It
   reads this instruction's §1 and its own brief in §4 (find the heading `### <piece>` with the Grep tool; G1a
   and G1b search for `### G1a and G1b`; then read
   to the next heading with the Read tool's offset and limit), and what its brief names. **It never writes in the main
   tree** (`C:\s\MS`), never commits, never builds, and returns only: its patch path (`git -C <worktree> add -N <each
   new file>` then `git -C <worktree> diff --binary HEAD > <scratchpad>/<piece>/<piece>.patch`), the files the patch
   touches, the exact commands the session is to run in the main tree, its expected effect as written before the
   change, any STOP, and its notes. **New tests go in new test files** wherever the target allows. **The worktrees
   hold no ignored data:** `tools/corpus/`, `tools/dcml/`, `tools/reports/` and the When in Rome clone exist only in
   the main tree; a piece may **read** them there and may run read-only Python from its worktree with explicit data
   paths into the main tree, writing only under `<scratchpad>/<piece>/`; it never writes in the main tree.
7. **Words.** American English. Name a function, type or field only after reading its declaration.
8. **Each change is its own commit**, its subject beginning `fix (run 2, <piece>):` (G1a, G1b and G2 may use
   `tools (run 2, <piece>):`), pushed at once, the refs checked (`git rev-parse HEAD` equals `git rev-parse
   origin/master`).

## 2. Reads and first checks

**Reads (the session, before act 1):** `CLAUDE.md` and `STATUS.md`; this instruction whole; `docs/rules/bash_rules.md`;
`BUILD_AND_TEST.md`; block (A) of `docs/rules/gate_and_preset_policy.md` as it is on disk (with the protocol); the run
1 report's §3 entries for P1, P4 and M5 and its Appendix B (M4).

**First checks, by the session, in order; any that fails is a STOP:**

0. `date -Iseconds; echo "exit:$?"` and `python --version; echo "exit:$?"`: write both in the report.
1. This file's banner records the fresh reader's check and does not read `PENDING`. The line `## 4. The pieces'
   briefs` is line 277.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `5a3209a31a531a07f05c991005d72177cb86c156`, and
   `git log -1 --format=%s` begins `report: run 1 of the fix plan`. Record it: **the start commit**.
3. `python tools/audit/size_cap_check.py; echo "exit:$?"` and `python tools/audit/upstream_push_disabled_check.py;
   echo "exit:$?"` each exit 0.
4. `git hash-object -w` on this instruction: write its result in the report.
5. `git hash-object` gives these blobs on disk, each in its own call:

| Path (on disk) | State | Blob |
|---|---|---|
| `open_items/OI-398.md` | new | `7935fff36ea413b41abc222b696ab7677b442900` |
| `open_items/OI-399.md` | new | `f72f8160e363529d93e55a843f6a73e8eeb34bb1` |
| `open_items/OI-400.md` | new | `f1ebe00ae00fde98b3911591643ea1f315e3b796` |
| `open_items/OI-401.md` | new | `b0b14760c4059572896335789f52402f6d75c01a` |
| `open_items/OI-402.md` | new | `2caebd7fbb104e081d210aeb506faed16a4505ae` |
| `open_items/OI-403.md` | new | `e6af6410aeb126ec0c7a49c0e1835c561f01d8ad` |
| `open_items/OI-404.md` | new | `76e9767ca9941958fa1e08445cae0248b10a31d5` |
| `records/cowork/fix_plan/surface_run1_rulings_2026_12_21.md` | new | `5f27dcee1a712d03790c375805fbee9539e37615` |
| `records/cowork/fix_plan/surface_split_bar_analysis_fix_timing_2026_12_21.md` | new | `983becab57ae1d56e27b3a1d7bf85a276f06f745` |
| `records/cowork/fix_plan/surface_split_measure_gate_protocol_2026_12_21.md` | new | `1bee73d5032bc73eb0ca91fce7075e84997da8e4` |
| `OPEN_ITEMS.md` | modified | `7d8c0fd5e4dc31a77f10fde18aa03aa14deb61bf` |
| `docs/rules/gate_and_preset_policy.md` | modified | `8d3a6508892b28b324f7258f027a84fa1bf9dced` |
| `open_items/OI-184.md` | modified | `49413ff03b6dd2fb8d704754c31a08add75f6844` |
| `open_items/OI-186.md` | modified | `33e0fb8299af91b200091b810ed3bc44d472aea0` |
| `open_items/OI-203.md` | modified | `1597a3597fe5eeca0789b12afc4230206cdeea3b` |
| `open_items/OI-246.md` | modified | `b7f4540416d2139b39a5cc55a4798666184816c4` |
| `open_items/OI-385.md` | modified | `e83e40e890d6f520f3663ca3da2c757b51f0e93e` |
| `open_items/OI-386.md` | modified | `4f97cb970fc482926e620eaf73d331af88906d50` |
| `open_items/OI-387.md` | modified | `3113a73a72df187b8a30bb002004c1433ff16f37` |
| `open_items/OI-388.md` | modified | `72032285ff35010df2285db5f6d09c2094483bb1` |
| `open_items/OI-389.md` | modified | `3e28107f4f55e7a66710a24ef51fb1287ddd0bf5` |
| `open_items/OI-390.md` | modified | `49db39effeca0bdf22ef8365fc7ec34ea44b974e` |
| `open_items/OI-391.md` | modified | `395d8430358eda1d634400dd69a580e4425c5507` |
| `open_items/register_check.json` | modified | `b9cf734339cd36e19e7ead9ddac0889d440c8972` |
| `records/cowork/progress.md` | modified | `9434d6ceb2afaaa4e5bb3743efb89f65755926b7` |
| `records/cowork/rulings/cowork_rulings_log.md` | modified | `e792da5cb9995e6fac40b6e9a492afdfc5c0646a` |
| `tools/audit/gen_nongating_apparatus_rows.py` | modified | `d27106426ec1306c5c53e770a2551e8187874c89` |
| `tools/audit/nongating_apparatus_rows.json` | modified | `c029e9ec65a5095944b598b7ee6e249e3f991b90` |

6. `git ls-files -m` lists exactly the table's `modified` paths and `tools/audit/claude_md_finer_archive.json`; `git
   ls-files -o --exclude-standard -- src/ tools/ records/cowork/ records/cc/instructions/ OPEN_ITEMS.md open_items/
   docs/rules/` lists exactly this instruction, the table's `new` paths, and the run-1 strays
   `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` and
   `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`. The register checks pass, each in its own call:
   `python tools/audit/register_lint.py; echo "exit:$?"` (exit 0, 404 row IDs); `python
   tools/audit/index_status_lint.py --check; echo "exit:$?"` (exit 0); `python tools/open_items_split_check.py >
   "<scratchpad>/oisc.txt" 2>&1; echo "exit:$?"` (exit 0, last line beginning `OVERALL PASS`; then
   `open_items/register_check.json` is still the table's blob); `python tools/audit/gen_nongating_apparatus_rows.py
   --check; echo "exit:$?"` (exit 0).
7. **K** is `python -c "import os;print(os.environ['NUMBER_OF_PROCESSORS'])"` less 2, at least 1 and at most 8.
8. **The start state is built and green:** build `composing_tests`, `notation_tests`, `pipeline_snapshot_tests` and
   `batch_analyze` as `BUILD_AND_TEST.md` says (Git Bash, a scratch `.bat` that calls `vcvars64.bat` then `ninja` on
   the targets). Then run all at once, each in the background to its own scratchpad file: `composing_tests.exe`;
   `notation_tests.exe`; `pipeline_snapshot_tests.exe` as K shards (`GTEST_TOTAL_SHARDS=K GTEST_SHARD_INDEX=i`);
   `python tools/test_batch_analyze_regressions.py --batch-analyze ninja_build_rel/batch_analyze.exe --repo-root .`;
   `python -m unittest discover -s tools/tests -p "test_*.py"`; `python -m unittest discover -s tools -p
   "test_dcml_parser.py"`. Record each pass line and count: **the start lines** (these seven runs are **the suite**).
   Run 1's report gives composing 1187, notation 74/70/4 skipped, snapshot 14/13/1, regressions passed, Python 178
   and 4: any difference is written in the report (not a STOP unless a test fails).
9. **The corpus fingerprint and the a8 start figures:** with `python -I -c` and `hashlib.sha256`, hash every
   `tools/corpus/*/*.ours.json` (sorted paths, LF-normalized bytes not required: hash the bytes) into
   `<scratchpad>/G0/ours_hashes_start.json`. Run a8 (block (A)'s first command) with `--out-dir
   <scratchpad>/G0/a8_start`, then the diff: `python tools/robust_stop_diff.py --candidate <scratchpad>/G0/a8_start >
   <scratchpad>/G0/diff_start.txt 2>&1; echo "exit:$?"`. Record the last line. It is expected to PASS with the key
   and quality split moved by 18,720 ticks (run 1's M3); anything else is written in the report (not a STOP).

## 3. The acts, in order

### Act 1 — land the Cowork records and this instruction

Stage exactly the paths of check 5's table and this instruction; `git diff --cached --stat` shows those and no other.
Commit with the subject `record: run 1's rulings (2026-12-21 23:37), the gate protocol for the When in Rome alignment
repair written into block (A) (2026-12-22 00:22), the reader unification placed in group 3 (00:33), the register's
rows OI-398 to OI-404 and eleven notes, and run 2's instruction`, push, check the refs. Record **the landing**.

### Act 2 — the worktrees

For each of the seven pieces, `git worktree add --detach "<scratchpad>/wt-<piece>" <the landing>; echo "exit:$?"`,
and make `<scratchpad>/<piece>/`.

### Act 3 — seven pieces in one message

Start, in one message, seven fresh subagents (`model: opus`), one per brief of §4, each given only rule 6's items.
Do not wait for all seven: act 4 takes each piece as it returns.

### Act 4 — the pieces, one at a time (the session)

**One uncommitted piece at a time. The order**, each taken when it has returned and the one before it is done:
**R1, R2, R3, G2, G1a, G1b, then G3.** A piece that returns late waits; a later one that has returned goes before it
only if it touches none of its files — **except G3, which always goes last** (its "before" is act 5 step 1, at its
parent).

For each piece:

0. **Its before runs:** run the before commands the piece returned (R1's split capture, R2's exit codes on the two
   large scores, G1a's and G1b's figure commands) at the current HEAD, on the current build, before step 1. **Every
   before or after command writes only under `<scratchpad>`;** after each, `git status --porcelain` is unchanged and nothing changed under `tools/corpus/` or `tools/reports/` (a sorted listing
   with sizes and modification times of both, by `python -I -c` with `os.walk`, taken before and after, equal) (R2's runs give an explicit output path under `<scratchpad>`).
1. `git apply --3way --check <patch>; echo "exit:$?"`, then `git apply --3way <patch>; echo "exit:$?"`. `git apply
   --numstat <patch>` and `git status --porcelain -- src/ tools/` name only the files the piece returned and its brief
   allows, besides the two pre-existing paths of check 6 under `tools/audit/`.
2. **A C++ piece (R1, R2, R3):** build the targets of first check 8 (background, waited for), then run the whole suite
   at once, and the piece's own commands. A snapshot failure means a golden moved: the piece is held.
3. **A Python piece (G1a, G1b, G2):** run the piece's own commands and the two Python runs of the suite; then run a8
   (block (A)'s first command) with `--out-dir <scratchpad>/<piece>/a8` and compare that folder with
   `<scratchpad>/G0/a8_start` file by file (`python -I -c` with `filecmp`, or by hash). **Every a8 output file is
   identical**, else the piece is held: a routing or a tool mode must not move any a8 figure. **For G2 also:** run
   `python tools/robust_stop_diff.py --candidate <scratchpad>/G2/a8 > <scratchpad>/G2/diff.txt 2>&1; echo "exit:$?"`
   (no flag): its output and exit code equal `G0/diff_start.txt`'s, else G2 is held.
4. **What passes:** every run made in step 2 or 3 passes, each count equal to its last recorded line plus this
   piece's new tests (for a Python piece, the two Python runs; for a C++ piece, the whole suite, which from R2 and R3 on
   includes their test scripts).
5. Commit (rule 8), push, check the refs.
6. **G3** is taken by act 5, not by steps 0 to 5.

### Act 5 — G3: the repair, its five checks, and the table (the session)

1. **The before, at G3's parent** (HEAD once every other piece is committed or held): hash the `.ours.json` files
   again into `<scratchpad>/G3/ours_hashes_before.json` (equal to the start's, else STOP for G3); run a8 with `--out-dir <scratchpad>/G3/a8_before` and the diff (no flag); and run G3's placement dump on
   the parent's grader into `<scratchpad>/G3/ticks_before.json`: the dump script exists only in G3's patch, so run the
   copy G3 leaves in its scratch folder, `python -I <scratchpad>/G3/wir_placement_dump.py --tools-dir tools --out
   <scratchpad>/G3/ticks_before.json; echo "exit:$?"`, which imports the main tree's grader at the parent.
2. Apply G3's patch (act 4 step 1), run the two Python runs of the suite and G3's own tests.
3. **The after:** the `.ours.json` hashes into `<scratchpad>/G3/ours_hashes_after.json`; a8 with `--out-dir
   <scratchpad>/G3/a8_after`; `python tools/robust_stop_diff.py --candidate <scratchpad>/G3/a8_after --grader-change >
   <scratchpad>/G3/diff_after.txt 2>&1; echo "exit:$?"`; the placement dump into `<scratchpad>/G3/ticks_after.json` (`python
   tools/wir_placement_dump.py --out <scratchpad>/G3/ticks_after.json; echo "exit:$?"`). The dump reads the preset `baroque` (its default; it also checks that the three presets give the same ticks before, as M4 found, and says
   so).
   **If G2 is held,** the flag does not exist: run the diff without it, and write in the report (and beside the
   table) that its duration verdict is not the protocol's and is ignored.
4. **The five checks of the protocol**, by G3's check script (its brief): (1) the hashes equal; (2) every moved label
   classed (split bar, beat unit, pickup, other), counts compared with M4's (838, 23, 233) and the figures with M4's
   "all three corrected" column, each difference explained; (3) every label's tick compared with music21's whole-file
   placement, each difference explained, the expected ones being bwv62.6, bwv261, bwv276, bwv304, bwv324 (meter),
   repeats and skipped measures, and bwv4.8, with the root-sounding count (M4: 16,864 of 18,418 before, 17,388
   after) beside it as support, not proof; (4) both of the reference's lists of root-failing runs (the
   `*_variant_a_root_fail_runs.txt` and `*_variant_b_root_fail_runs.txt` files a8 writes) and its mapping of the older
   case-by-case stop's cases (`*_mapping.json`) compared before and after, every moved run listed with its cause, and
   any other graded figure that moves named (a8's and every
   figure G3's consumer list below says the default reaches); (5) the table: every a8 figure before and after with a 95 % interval
   (resampling the chorales, seed 20261222, 2,000 draws), the scored and unscored durations before and after, the
   music21 version used (M4 used 9.9.1; write the one installed) and a hash of every score file, every When in Rome
   `analysis.txt` and `tools/robust_stop/corpus_transposition_offsets.json` the grader reads.
5. **G3 is not committed** (the banner). Copy its patch, `ticks_before.json`, `ticks_after.json`, the five checks' output, the table, the three hash files,
   `diff_after.txt`, and from `a8_before/` and `a8_after/` the summaries, the run lists and the mappings, into `records/cc/reports/run2_g3/` (with `python -c` and `shutil`), then
   restore G3's files from the tree (rule 5's restore steps) and check that `git status --porcelain -- src/ tools/`
   shows none of G3's paths. Write in the report whether every check held: checks 1, 2 and 4 with every difference
   explained, and check 3 with no difference outside its expected ones. A piece check 3 finds misplaced (the repaired
   grader wrong where music21 is right) is put to the user with both placements. The `run2_g3/` files are committed
   with the report (act 7). **Do not touch `tools/robust_stop/`.**

### Act 6 — three reviewers in one message, then the worktrees removed

When acts 4 and 5 are done, start three fresh subagents (`model: opus`) in one message, each given only the commits
to review (by hash), the briefs of those pieces (§4), rule 3, and the question: **"Does each commit do what its brief
says, and only that? Is its test a real check (would it fail on the code before)? Is any behavior changed that the
brief does not name? Return each point with the line it concerns, and say whether it changes what the change
decides."** Reviewer 1: R1, R2 and R3; reviewer 2: G1a, G1b and G2; reviewer 3: G3's uncommitted patch and its evidence in
`records/cc/reports/run2_g3/` (act 5 step 5), with the protocol bullet. Each writes only in `<scratchpad>/V<n>/`. Their points go in the report; no commit is changed
because of them. Then `git worktree remove --force` each worktree, then `git worktree prune`.

### Act 7 — the report

Write `records/cc/reports/cc_report_fix_plan_run2_2026_12_22.md`: the first checks and the start lines; K; the hashes
of the start commit, the landing and each commit; for each piece: committed or held (and why), its expected effect as
written before, its proof, its notes; **G3's table and the five checks' results verbatim**; the reviewers' points;
every slip and departure. Then **For the user**, in plain words: what moved, G3's before and after figures, any misplaced piece to rule, the re-baseline to ratify, G3's list of the other consumers its placement reaches, and the point it raises for the user (the fitted tables'
and weights' generators: a second, old placement path until group 3, or re-derivation knowingly broken until then); any open-items row whose status the run would change
(proposed, not written). Commit it with the `records/cc/reports/run2_g3/` files and
nothing else (subject `report: run 2 of the fix plan`; run `size_cap_check.py` first), push, check the refs.

### What this run does not do

It re-baselines nothing, makes no snapshot, refreshes no golden, writes no open-items status, no `STATUS.md` entry and
no decisions entry, does not regenerate `count_inventory.json` (it waits for OI-402's fix, ruled 23:37), and does not
touch the analysis's own reading of split bars (the reader unification, group 3).

## 4. The pieces' briefs

### R1 — one note-seam lookup, not two (OI-400)

**The row:** `open_items/OI-400.md`. Run 1's P1 (`3077235ff7`) re-implemented the note seam's record lookup as
`noteContextFromHeldRecord` (`src/notation/internal/notationtuningbridge.cpp:182-212`) because
`buildNoteContextFromRecord` (`src/notation/internal/notationcomposingbridge.cpp:589-617`) is in that file's anonymous
namespace (opened at line 80). The ruling of 23:37 keeps P1's behavior and removes the duplicate.
**The change:** make the record-to-context lookup one function, declared in a header both files may include (move
`buildNoteContextFromRecord` out of the anonymous namespace into the `mu::notation` namespace and declare it in an
existing or new internal header; read the module's include rules first), and have `noteContextFromHeldRecord` keep only
its own guards (the null score, the `ChordRest` segment check) and call it, taking `chordResults[0]` and the key. If
the two functions differ in any branch other than those guards and the alternatives, that is a STOP (a premise is
wrong): report the difference.
**The proof:** the parity test and the produce-count tests of `notationtuning_producecount_tests.cpp` pass unchanged;
the split capture of `notationtuning_splitcapture_tests.cpp` (DISABLED; run with `--gtest_also_run_disabled_tests`
and the environment the test names) gives identical output before and after the patch, every field (the session runs
it before applying the patch and after; the piece gives the commands and a comparison script in its scratch folder).
Report its run time before and after (the shared function also copies the alternatives into the context, which
`regionFromRecordSegment` already builds in both: say whether that costs).

### R2 — an empty joint analysis fails loudly (H-7.5-38, OI-388)

**The premise:** `runJointInference` (`tools/batch_analyze.cpp:4861-4917`) never reads `DecodeResult::complete`
(`src/composing/analysis/joint/jointdecoder.h:124`; set false where the last state set is empty), and on `!fx.ok` it
writes an empty region list and returns 0 "rather than fail the corpus regen". Since run 1's P4 (`36a2b09ee6`) the
process force-exits with that 0, so Butterworth and Holst now count as successes with empty analyses.
**The change:** keep writing the output exactly as today, but return a distinct non-zero code (read which codes the
function and `main` already use; pick one not used) with one `std::cerr` line `joint-inference: EMPTY ANALYSIS for
<stem>: <reason>` whenever the adapter failed, the decode is not complete, or the written region list is empty. Update
`--help` and the function's comment. Read every caller of `batch_analyze --joint-inference` (`git grep`, rule 4) and
say what each does with a non-zero code (run 1 found `run_bach_preset` counts it as FAILED and keeps the file).
**The proof:** a new case in a new test file run with the regression script's arguments (`--batch-analyze
--repo-root`), on a score the adapter cannot extract (make the smallest one that fails; read `buildAdapterFacts` for
what fails) and on a chorale (exit 0, unchanged). Like R3's, the test
file joins the suite from then on (its line written in the report). The session runs the two large scores `butterworth-the-banks-of-green-willow` and
`holst-openscore-transcription-of-mercury` (the piece finds their paths, from the run 1 report's P4 entry and
`git grep`) with `--joint-inference` and records their exit codes (expected the new code). A caller that newly fails
(for example `run_bach_preset.py`, which counts a non-zero exit as FAILED) is reported, not a STOP. No corpus file changes: a8's
`empty_ours` is 0 today.

### R3 — a re-runnable test for M5's five C++ writers (OI-404)

**The row:** `open_items/OI-404.md`. Run 1's M5 (`bdaf218e85`) made five `batch_analyze` options refuse to overwrite
a tracked result file without `--update-reference` and stamp `head_at_run` and `tree_clean_at_run`; its proof was a
scratch script (run 1 report, M5) that is gone.
**The change:** a new test file `tools/test_batch_analyze_reference_writers.py`, run as `python
tools/test_batch_analyze_reference_writers.py --batch-analyze <exe> --repo-root .`, exit 0 on pass, that proves for each
of the five options: it refuses without the flag (non-zero exit, the file byte-identical); with the flag, writing into
a one-commit scratch repository (made in a temporary folder), it stamps that repository's HEAD and
`tree_clean_at_run` true; outside a repository both are null. It never writes a tracked file of this repository. Add it
to the suite (the session runs it with the suite from then on; write the line in the report).
**The proof:** it passes on HEAD. That it would fail on the code before M5 is shown only if it can be done without
changing any tracked file in the main tree or the main build folder (for example by reading `git show
bdaf218e85^:tools/batch_analyze.cpp` and showing which assertion the old option's behavior breaks); otherwise the
piece says it cannot, and why. Not part of act 4 step 0.

### G1a and G1b — every When in Rome reader through the shared loader

**The ruling** (00:22, Part B item 2): one placement for every When in Rome reader (#6). The population is every file
listed by `git grep -l "parse_rntxt_file" <the landing> -- 'tools/*.py' ':!tools/audit' ':!tools/robust_stop' ':!tools/tests'
':!tools/dcml_parser.py'` (39 files at `5a3209a31a`; strip the `<hash>:` prefix git prints). Four of them (`a8_rebaseline_measure.py`,
`c1_reliability.py`, `classify_key_disagreement.py`, `oracle_root_metric.py`) only mention it in comments: leave them
unchanged and list them; the other 35 are the ruling's 35, sorted: **G1a takes the
first 20, G1b the rest.** If the count is not 39, STOP and report the list.
**The change:** each call of `dcml_parser.parse_rntxt_file` on a When in Rome file becomes `load_wir_regions(<base>,
<stem>)` (`tools/dcml_parser.py:740`), which applies the 2026-07 transposition correction. Where a call reads a file
that is not a When in Rome analysis, or the stem cannot be had without changing what the script does, leave it and
list it with the reason. One commit per piece. A script's other behavior does not change.
**What to report per file:** whether its output is quoted in a committed record (`git grep -l <script name> --
records docs`); for each that is, and that runs in under ten minutes from the main tree's data **and writes only where it can be
pointed at `<scratchpad>` without editing it**, the command the session runs before and after, and the figures that
move (expected only on the 12 transposed stems). A script with a fixed output path in the tree (for example
`iter58_diagnostic.py`, which overwrites a tracked file, and `analyze_wrong_root_iter90.py`) is not run; list it. None is a gate figure:
act 4 step 3 proves a8 does not move.

### G2 — the gate tool's declared grader-change mode

**The protocol** (block (A)): `robust_stop_diff.py --grader-change` reports the scored-duration difference, the
class-(b) duration difference and the run-level set-diff per preset, **without judging the duration**, and does not fail on
the duration; coverage non-shrink and reference consistency still fail as today, and the parse-failure and source-drift lines
print as today; without the flag nothing changes (same output, same exit). The
output says in its first line that the duration rule was not applied and why (the protocol bullet's name).
**The proof:** a new test file in `tools/tests/` with made-up reference and candidate folders (the smallest that the
tool reads): a duration rise FAILs without the flag and is reported, not failed, with it; identical folders give the
same output and exit as today without the flag.

### G3 — the When in Rome alignment repair (OI-390, OI-184's pickup), with its checks

**The protocol** (block (A); the surface `records/cowork/fix_plan/surface_split_measure_gate_protocol_2026_12_21.md`
gives the reasons and the numbers): the grader anchors each label to its own bar's start, read from the score's
MusicXML, counted as When in Rome counts bars (the pickup is bar 0; the two pieces of a split bar are one bar), and
places it in the bar by music21's beat and pickup rules (a beat is the meter's own beat: a half note in 3/2, a dotted
quarter in 6/8; the pickup's labels are offset from the end of the pickup). The tick is set once, in
`load_wir_regions`, as the label's `abs_tick`, which the grader already prefers (`compare_analyses.py:647-651`).
**Read first:** run 1's M4 (Appendix B of the run 1 report and its scratch notes if still on disk) for how the three
causes were found and counted; `compare_analyses.py:563-651`; `load_wir_regions` and `find_wir_file`; where a graded
stem's score is (the score file the `.ours.json` was made from, and the When in Rome clone's own score file). **Where the score is found:** `load_wir_regions` gains an optional score-root argument; its
default and its lookup rule (the corpus folder a8 reads, following a8's `--corpus-root`) are the piece's to choose and
state; every reader routed by G1a and G1b gets the same placement through the default, and where no score is found
for a stem the reader keeps today's behavior and the stem is listed. **One placement for every reader** (Part B item 2):
no reader is exempted in the patch. G3 sets only `abs_tick`, never `measure_number` or `beat` (`gen_label_tables.py` copies them into the label tables, and
`gen_note_tables.gt_segments` drops pickup-bar segments by `measure_number`, so OI-184's interim pickup leave-out is
kept; `gt_segments` still takes the new ticks through `_dcml_time_spans`, listed below). **List every consumer the placement reaches, transitively:** every caller of
`load_wir_regions`, `compare_analyses._dcml_time_spans`, `gen_note_tables.gt_segments`, `probe_run.grade_regions` and
`a8_rebaseline_measure.build_piece_grid` (`git grep`, rule 4, repeated on each new caller found), with what the new
placement does to it and to any committed output it produced. Name in particular the outputs that would no longer
re-derive from HEAD once the patch is committed: the fitted tables and the OI-184 leave-out set (`gen_note_tables.py`,
`gen_factor_presence.py`, `gen_fermata_boundary.py`, `fit_weights.py`, `gen_fold_assignment.py`), the embedded weight
vector's search (`search_direct.py` through `probe_run.grade_regions`), and `tools/calibration_maps/` (written by `calibration_fit.py` through
`c1_reliability.py`; read by `theta_fit.py` and `conformal_check.py`). The 00:33 ruling keeps the tables and weights as they are until the reader unification
(group 3), and nothing in this run regenerates them; whether, until then, those generators keep a second, old
placement path (their outputs still re-derive) or take the one placement (re-derivation knowingly broken until group
3) is a point for the user, put in "For the user" with this list. The patch gives them the one placement and adds no
old-placement switch; if the user chooses the old path, it is added in the commit run (#14), not here. Parse each score once per process (cache by
stem) and report a8's run time before and after. **First premise:** a MusicXML (`.xml`, `.musicxml` or `.mxl`) score exists for each of the 326 graded stems and matches the
one the analysis was made from (the per-score sha256 in the corpus manifest, where it
has one; else the same number of bars and the same bar durations, counted as above). Report where it is
found. If it does not exist for every stem, STOP and report.
**The change, as one patch** (one commit in the next run, #14): (1) `load_wir_regions` gains the bar-start placement (a stem with no score keeps
today's behavior and is listed); the bar grid is kept to bar starts, with no beat or analysis logic of our program,
and a module comment declares it a lasting separation of the instrument from the program it measures (#23, the
protocol); (2) a placement dump command (`python tools/wir_placement_dump.py --out <file>`, on the
`.ours.json` of the preset `baroque` by default, the first a8 measures: every graded label's stem,
measure, beat and tick, using whatever the grader does at that commit, so it also runs at G3's parent); (3) the check
script `tools/wir_placement_check.py` for the protocol's five checks (act 5 step 4), with music21's whole-file
placement as check 3, writing a Markdown table; (4) a regression test in `tools/tests/` pinning the placement of a few
chorales (one with a split bar, one with a pickup, bwv123.6's beat unit, and one plain), from a small fixture under
`tools/tests/fixtures/` so the test needs no ignored data (at most 200 KB in all); and (5) check 3 as a
test (the protocol: "run as a test so the two cannot drift apart unseen"): it compares the repaired placement with
music21's whole-file placement on the fixture's chorales, and skips with a message when music21 is not installed.
Leave a copy of `wir_placement_dump.py` in `<scratchpad>/G3/` that takes `--tools-dir` and imports the grader from
there, so the session can run it at G3's parent (act 5 step 1).
**Expected effect, written before by Cowork from M4:** root 77.03 → about 83.22, Roman numeral 64.12 → about 69.35,
key 56.14 → about 56.42 and 78.42 → about 80.45, hard-stop duration 1,817,280 → about 1,329,600, scored duration +107,040
(all from the pickup); about 838, 23 and 233 labels moved by the three causes. Differences from M4 are expected to be
small (M4 placed split bars by renumbering our regions) and each must be explained.
