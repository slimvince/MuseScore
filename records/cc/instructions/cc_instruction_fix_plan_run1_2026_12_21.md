# CC instruction: run 1 of the fix plan: the first grader fixes (measurement group) and the decode-cost fixes (performance group), in parallel, each proved on its own

> **For Claude Code on Opus (`claude-opus-5-5`), effort high** (code fixes against a specification, each with its
> own proof; judgment at every piece, so not Sonnet). Every subagent runs on `model: opus`.
> **Parallel by design** (the user's rule of 2026-12-18, 22:28; rules in force §1 item 28). After the first checks
> and one landing commit, **ten pieces start in one message** (act 3): six measurement pieces (M0 the recorded figures
> before, M1 to M3 the grader fixes, M4 a measurement with no repair, M5 a guard) and four performance pieces (P1 to
> P4, the concert-pitch fix being P3). Every piece that changes code works in **its own git worktree** and
> returns a patch, so no piece disturbs another or the main tree; M0, M4 and P4 change no code and run an analysis
> binary copied at the counter commit, so the session's rebuilds never touch what they run. **Kept in sequence, and
> why:** the session applies the patches one at a time (act 4), with at most one uncommitted piece in the tree,
> because there is one build folder (a second MuseScore build folder would cost more than it saves) and each fix must
> be proved on its own, on the tree it lands in. Within each piece's proof the tests run at once (composing,
> notation, K snapshot shards, the regression script, the Python suites), and M0's figures run as parallel processes.
> **What the user ruled** (the rulings log, 2026-12-21, 13:19, "Yes, both groups at once"): the measurement group
> (grader fixes, the DCML minor-key root bug first) and the performance group run in parallel, each proved on its
> own. **No ratified figure is re-baselined in this run**: the grader fixes' effect on every recorded figure is
> measured and reported, and the user rules the re-baseline (CLAUDE.md #22).
>
> **Checked before release by the writer:** the DCML root rule was read in ms3 2.7.1's `roman_numeral2semitones`
> and compared, numeral by numeral, with `_compute_root_pc` and with music21 10.5.2 in a container (C minor: ours
> `vi` 9, `vii` 11, `#viio` 0; ms3 8, 10, 11; music21 as ours). Every code place below was read at `842df1d9f1`. The
> register checks of first check 6 were run on the computer and passed. Every blob below was read on the computer.
> **Fresh reader's check:** RECORDED, 2026-12-21: three fresh readers in turn (rule 27 of the rules in force). Reader
> 1: 15 points of the first kind (the Python test command, `notation_tests`, 3-way apply, one piece at a time,
> cumulative counts, a fair before and after, M1's callers and RomanText pins, M3's tokens, P1's and P2's proofs and
> keys, M5's build, the ignored data in worktrees), 5 wording; reader 2 on the corrections: 13 of the first kind
> (index state of a held piece, conflicts that exit 0, CMakeLists clashes, the tracked capture file, M0 before M1,
> the counter hash, M4's imports, the summaries' `agree_pct`, timings under load, `-I`, `changesChannel`, P3's data,
> M5's scope), 8 wording; reader 3 on those corrections only: 7 of the first kind (P1 as two patches, the capture's
> corpus root, P3's effect not counted as P1's, M4's offsets path and import paths, the timings' trigger, M5's build
> commit), 1 wording. All corrected; under rule 27 no fourth reader runs.

**This instruction's path** is `records/cc/instructions/cc_instruction_fix_plan_run1_2026_12_21.md`. Its reviewed fix
lists are `records/cowork/fix_plan/fix_lists_groups1_2_2026_12_21.md` (**the fix lists**): each piece's brief points
to its row there.

## 0. Positions

Phase 5 of 5 (the fix plan); group 1 of 5 (measurement) and group 2 of 5 (performance), at once; run 1 of the fix
plan; paste 1 of 1 for this run. Pieces: 10 (M0, M1, M2, M3, M4, M5, P1, P2, P3, P4). Acts: 7.

## 1. Rules (they bind the session and every subagent)

1. **What may change in the repository:** act 1's files, as they are on disk, never edited; act 2's produce counter;
   each piece's patch as the session applies it in act 4 (the files its brief names, and new tests); the
   report. Nothing under `tools/robust_stop/`, `tools/corpus/`, `tools/joint_estimator/` (but M5's writers, and never
   a committed reference file there), `docs/`, the specifications, `STATUS.md`, `DECISIONS.md`, `OPEN_ITEMS.md` or
   `open_items/` is changed after act 1. **No golden is refreshed.** What would change a status, a register or a
   ratified figure goes in the report.
2. **Never stage** `tools/audit/claude_md_finer_archive.json` (modified, not yours), nor the two strays
   `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` and
   `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`, nor any path not named here. Stage each file by
   its own path; never `git add -A` or a folder.
3. **The working-tree read rule** (`docs/rules/bash_rules.md`, CLAUDE.md): read files with the Read and Grep tools;
   the shell is for `git`, builds, tests, `python` on the scripts this run names or writes, `date` and `mkdir`. Every
   command that may return non-zero ends with `; echo "exit:$?"`; large output goes to a scratchpad file, read with the
   Read tool. A build or run that may pass ten minutes starts in the background, its output to a scratchpad file, and
   is waited for until its exit line.
4. **A search for a caller, reader or writer** uses `git grep` (the Grep tool hides the nine tracked `tools/cc_*`
   files), over `src/` and `tools/` (outside `tools/audit/`).
5. **A surprise is a STOP for its piece, not for the run** (#13): a patch that does not apply, a build that fails for
   a reason that is not a plain slip in the patch (a slip: a missing include, a typo, a wrong qualifier; the session
   corrects it and lists it in the report), a test that fails, a golden that moves, or code that contradicts a
   premise this instruction states. The session restores the piece's files (`git checkout HEAD -- <path>` per changed
   path; for each new file `git rm --cached -q -- <path>` then `os.remove` by `python -c`; then `git diff --cached
   --name-only` and `git status --porcelain -- src/ tools/` show none of the piece's paths), records the piece as **held** in the report with what it found
   (for a moved golden: the test, the score and the first differing lines, in a scratchpad file named in the report),
   and goes on with the next piece. A patch that applies with `git apply --3way` without a conflict is not a
   surprise; a conflict is (`--3way --check` exits 0 even with conflicts: a conflict is any output line containing
   `with conflicts`, or any `U` in `git status --porcelain`, whatever the exit code). **One exception:** a conflict
   confined to a source list in a `CMakeLists.txt` (two pieces adding a line at one place) is a plain slip: keep both
   lines, `git add` the file, list it in the report. **A STOP for the run:** a first check that fails, the landing or the counter
   commit failing, or the start state's tests failing.
6. **Subagents.** Start each with the Agent tool, `model: opus`, at most ten in one message. Give each only: its
   piece's name; the counter commit's hash; this instruction's path (`C:\s\MS\records\cc\instructions\cc_instruction_fix_plan_run1_2026_12_21.md`)
   and the fix lists' path; K; the absolute paths of its scratch folder `<scratchpad>/<piece>/`, of the counter
   commit's binary copy `<scratchpad>/bin/` and, for a code piece, of its worktree `<scratchpad>/wt-<piece>/`. It
   reads this instruction's §1 and its own brief in §4 (from the heading `### <piece>` to the next heading; find the
   line with the Grep tool, then read with the Read tool's offset and limit), its row of the fix lists, and what its
   brief names. **It never writes in the main tree** (`C:\s\MS`), never commits, never builds, and returns only:
   its patch path (made with `git -C <worktree> add -N <each new file>` then `git -C <worktree> diff --binary HEAD >
   <scratchpad>/<piece>/<piece>.patch`), the list of files the patch touches, the exact test commands the session is
   to run in the main tree, its expected effect as written before the change, any STOP, and its notes for the report.
   **New tests go in new test files wherever the test target allows it**, so patches rarely meet.
   **The worktrees hold no ignored data:** `tools/dcml/`, `tools/corpus/`, `tools/reports/` and the other folders
   under `tools/` that `.gitignore` ignores exist only in the main tree. A piece may run in its worktree only tests that need none of them; a test or tool that
   needs them is run by the session in the main tree (the piece names it in its test commands), or, for a piece that
   changes no code (M0, M4), read from the main tree without writing there. Any piece may **read** the main tree's
   ignored data folders (never write there) to answer a question its brief asks.
7. **Words.** American English. Name a function, type or field only after reading its declaration.
8. **Each fix is its own commit**, its subject beginning `fix (run 1, <piece>):`, pushed at once, the refs checked
   (`git rev-parse HEAD` equals `git rev-parse origin/master`).

## 2. Reads and first checks

**Reads (the session, before act 1):** `CLAUDE.md` and `STATUS.md`; this instruction whole; `docs/rules/bash_rules.md`;
`BUILD_AND_TEST.md`; the fix lists; `docs/rules/gate_and_preset_policy.md` block (A) (what is ratified, and the two
commands of the hard stop).

**First checks, by the session, in order; any that fails is a STOP:**

0. `date -Iseconds; echo "exit:$?"` and `python --version; echo "exit:$?"`: write both in the report.
1. This file's banner records the fresh reader's check and does not read `PENDING`. The line `## 4. The pieces' briefs`
   is line 298 (else the line ranges of §4 are stale).
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `842df1d9f1b4f195d4134c74622878c4974830a6`, and
   `git log -1 --format=%s` begins `report: the resume of the closing run of portions 4 to 7`. Record it: **the start
   commit**.
3. `python tools/audit/size_cap_check.py; echo "exit:$?"` and `python tools/audit/upstream_push_disabled_check.py;
   echo "exit:$?"` each exit 0 (run the first again after act 1, before its commit).
4. `git hash-object -w` on this instruction: write its result in the report.
5. `git hash-object` gives these blobs on disk, each in its own call:

| Path (on disk) | State | Blob |
|---|---|---|
| `records/cowork/fix_plan/fix_lists_groups1_2_2026_12_21.md` | new | `a67c0fa928c59973f8b9d07d07575e7836f38a39` |
| `records/cowork/fix_plan/fix_plan_opening_2026_12_21.md` | new | `d5842ea0ca188ebeeeafc91c6a0604a0f043015f` |
| `records/cowork/fix_plan/fix_inventory_draft_2026_12_21.csv` | new | `e25d529c4f461f0225af2d3389ac6d89d1457d3c` |
| `records/cowork/audit_close_2026_12_21.md` | new | `fe93e66302e6ac228376288c025a91a4fca71160` |
| `records/cowork/progress.md` | modified | `10659e67329e1491f15bcd9f3f26cd7c542a2212` |
| `records/cowork/rulings/cowork_rulings_log.md` | modified | `1273260f616ed7add3bedf9c60c8e52a44f2e601` |
| `OPEN_ITEMS.md` | modified (OI-390's correction) | `e0b9316233bc70e44ca395f271a1dc54d1ffab2f` |
| `open_items/OI-390.md` | modified (OI-390's correction) | `dedf0308892950c83966351b3caa9ecf70466ec2` |
| `open_items/register_check.json` | committed, unchanged | `f1518c9fee257e9f532023250a9a52d3b58891d8` |

6. `git ls-files -m` lists exactly `OPEN_ITEMS.md`, `open_items/OI-390.md`, `records/cowork/progress.md`,
   `records/cowork/rulings/cowork_rulings_log.md` and `tools/audit/claude_md_finer_archive.json`; `git ls-files -o
   --exclude-standard -- src/ tools/ records/ OPEN_ITEMS.md open_items/` lists exactly this instruction, the four
   files of check 5 whose state is `new`, and the two strays of rule 2. The register checks pass, each in its own call:
   `python tools/audit/register_lint.py; echo "exit:$?"` (exit 0, 397 row IDs); `python
   tools/audit/index_status_lint.py --check; echo "exit:$?"` (exit 0); `python tools/open_items_split_check.py >
   "<scratchpad>/oisc.txt" 2>&1; echo "exit:$?"` (exit 0, last line beginning `OVERALL PASS`; then
   `open_items/register_check.json` is still check 5's blob); `python tools/audit/gen_nongating_apparatus_rows.py
   --check; echo "exit:$?"` (exit 0).
7. **The processor count:** `echo "$NUMBER_OF_PROCESSORS"`. **K** is that number less 2, at least 1 and at most 8.
8. **The start state is built and green:** build `composing_tests`, `notation_tests`, `pipeline_snapshot_tests` and
   `batch_analyze` as `BUILD_AND_TEST.md` says (from Git Bash, through a scratch `.bat` that calls `vcvars64.bat` and
   then `ninja` on the targets, as `setup_and_build.bat` does). Then run, all at once, each in the background with its
   output to its own scratchpad file: `composing_tests.exe`; `notation_tests.exe`; `pipeline_snapshot_tests.exe` as K
   processes (`GTEST_TOTAL_SHARDS=K GTEST_SHARD_INDEX=i`, i from 0 to K−1); `python
   tools/test_batch_analyze_regressions.py --batch-analyze ninja_build_rel/batch_analyze.exe --repo-root .`; `python
   -m unittest discover -s tools/tests -p "test_*.py"`; and `python -m unittest discover -s tools -p
   "test_dcml_parser.py"` (both from the repository root; the second form puts `tools/` on the import path). Record
   each pass line with its test count (the snapshot pass line is the sum of the shards'), the regression script's last
   line (`batch_analyze regressions passed`), and the two Python lines (`OK`): **the start lines** (this list of seven
   runs is **the suite** below). Any failure is a STOP.

## 3. The acts, in order

### Act 1 — land the Cowork records and this instruction

Stage exactly the nine paths of check 5's table less `open_items/register_check.json`, and this instruction; `git diff
--cached --stat` shows those nine and no other. Commit with the subject `record: the fix plan opens (phase 5 of 5): the
audit's close, the opening and its draft inventory, the reviewed lists of groups 1 and 2, OI-390's correction, the
ruling of 2026-12-21 13:19, and run 1's instruction`, push, check the refs. Record its hash: **the landing**.

### Act 2 — the produce counter (the session, exact text), and the worktrees

1. **The counter** lets the tests of P1 and P2 count whole-score produces. In
   `src/composing/analysis/joint/jointnotationproducer.h`, insert immediately before the line that begins `/// The
   seams' one-call PRODUCER: score in -> record out.` these four lines:

   ```cpp
   /// How many times the score overload of produceNotationRecord below has run in this process: a test-visible count
   /// of whole-score produces (the fix plan's run 1, OI-386 and OI-387). Monotonic; never reset; no effect on a result.
   std::uint64_t notationRecordProduceCount();

   ```

   and add `#include <cstdint>` after the header's last `#include` line. In
   `src/composing/analysis/joint/jointnotationproducer.cpp`, add `#include <atomic>` after the line `#include
   "jointweights.h"` (keep that line's comment), and replace

   ```cpp
   NotationRecordResult produceNotationRecord(const mu::engraving::Score* score, const std::string& stem,
                                              const std::set<size_t>& excludeStaves)
   {
       NotationRecordResult res;
   ```

   with

   ```cpp
   namespace {
   std::atomic<std::uint64_t> s_produceCount { 0 };
   }

   std::uint64_t notationRecordProduceCount()
   {
       return s_produceCount.load(std::memory_order_relaxed);
   }

   NotationRecordResult produceNotationRecord(const mu::engraving::Score* score, const std::string& stem,
                                              const std::set<size_t>& excludeStaves)
   {
       s_produceCount.fetch_add(1, std::memory_order_relaxed);
       NotationRecordResult res;
   ```

   Build the targets of first check 8 and run the suite as there: every line equals its start line, else STOP. Commit the two files (subject `fix (run 1, counter): a test-visible count of whole-score notation-record
   produces`), push, check the refs. Record its hash: **the counter commit**.
2. **The binary copy** (for M0, M4 and P4, which change no code): with `python -c` and `shutil.copy2`, copy
   `ninja_build_rel/batch_analyze.exe` to `<scratchpad>/bin/batch_analyze.exe` (make the folder first). Run
   `"<scratchpad>/bin/batch_analyze.exe" --help > "<scratchpad>/bin/help.txt" 2>&1; echo "exit:$?"`: if it does not
   start (a missing DLL), copy each DLL that `ninja_build_rel/` holds beside the exe into `<scratchpad>/bin/` the same
   way, by name, and run it again; if it still does not start, STOP. Those pieces run only this copy, so the session's
   rebuilds can neither change it nor be blocked by it (a running exe cannot be relinked on Windows).
3. **The worktrees:** for each piece that may return a patch (M1, M2, M3, M5, P1, P2, P3, P4), `git worktree add --detach
   "<scratchpad>/wt-<piece>" <the counter commit>; echo "exit:$?"`. Make `<scratchpad>/<piece>/` for all ten pieces.
4. **P1's tuning capture before:** run `pipeline_snapshot_tests.exe --gtest_also_run_disabled_tests
   --gtest_filter=*DualArmClassifiedCapture*` (background, waited for; output to a scratchpad file). Read the test
   (`pipeline_snapshot_tests.cpp`, about lines 3376 to 3525) for where it writes, and copy what it wrote into
   `<scratchpad>/P1/before/` with `python -c` and `shutil`; it writes the tracked
   `tools/notation_seams/dualarm_capture.json`, so then `git checkout HEAD -- tools/notation_seams/dualarm_capture.json;
   echo "exit:$?"`, and `git status --porcelain -- tools/ src/` shows nothing new. If the test is missing, fails, or
   writes no record-arm tuning offsets, write that in the report and go on. (This capture tunes with split-and-slur
   off and from tick 0, so it checks only that case; P1's own split capture covers the rest.)

### Act 3 — ten pieces in one message

Start, in one message, ten fresh subagents (`model: opus`), one per brief of §4 (M0, M1, M2, M3, M4, M5, P1, P2, P3,
P4), each given only rule 6's items. Do not wait for all ten: act 4 takes each piece as it returns.

### Act 4 — the pieces, one at a time (the session)

**One uncommitted piece at a time:** a piece is applied, proved and committed (or held and restored) before the next
is applied. **No Python piece (M1, M2, M3, M5) is applied before M0 has returned with its before figures** (M0 reads
the graders from the main tree). **The order**, each taken when it has returned and the one before it is done: **M1, M2, M3, P3, P1, P2,
M5, then P4** if it returned a patch. M1 to M3 come first so that act 5 can start early; a piece that returns late
waits for its turn, and the ones after it that have returned go before it only if they touch none of its files (by
the file lists the pieces return).

For each piece:

1. `git apply --3way --check <patch>; echo "exit:$?"`, then `git apply --3way <patch>; echo "exit:$?"`. Then `git
   apply --numstat <patch>` and `git status --porcelain -- src/ tools/` name only the files the piece returned and its
   brief allows (beside the strays and the not-yours file of rule 2).
2. **A Python-only piece (M1, M2, M3):** run the piece's own test commands and the two Python runs of the suite.
3. **A piece that touches C++ (P3, P1, P2, M5, P4):** build the targets of first check 8 (background, waited for; a
   plain slip corrected and listed, rule 5), then run the whole suite at once, and the piece's own test commands.
   **A snapshot failure means a golden moved:** the piece is held (rule 5) and its diff recorded for the user.
4. **What passes:** every run of the suite passes, and each count equals its start line's plus the new tests of every
   piece committed so far in this run and of this piece.
5. **P1 and P2's own proofs** (their briefs): the produce counts and the tuning-offset comparison at once; the
   timing commands are run later, in act 6, alone. **After every run of the snapshot capture** (P1's), restore its
   tracked output: `git checkout HEAD -- tools/notation_seams/dualarm_capture.json; echo "exit:$?"`.
   **P1 comes as two patches** (its brief): `P1-tests.patch` (its two new test files and their CMakeLists lines) and
   `P1-fix.patch` (the fix). For P1, steps 1 to 4 run in this order: just before P1, run `DualArmClassifiedCapture`
   again (as act 2 step 4, restoring its tracked output) into `<scratchpad>/P1/before/` (act 2's copy is kept as
   `<scratchpad>/P1/before_counter/`, so P3's effect, if any, is not counted as P1's); apply `P1-tests.patch` (step 1),
   build `notation_tests` and run only the split capture (the environment its brief names) into
   `<scratchpad>/P1/before_split/`; then apply `P1-fix.patch` (step 1), and do steps 3 and 4 and both captures after.
6. Commit the piece: `git add <each path>` from the numstat list, then `git commit` (rule 8), push, check the refs.

### Act 5 — the figures after (the session), as soon as M0 has returned and M1, M2 and M3 are each committed or held

1. Run `python <scratchpad>/M0/figures.py --out <scratchpad>/M0/after; echo "exit:$?"` (exit 0; the same
   interpreter and form M0 used for its before run), then `python <scratchpad>/M0/figures.py --compare <scratchpad>/M0/before <scratchpad>/M0/after > <scratchpad>/M0/compare.md;
   echo "exit:$?"`. figures.py grades the analysis outputs M0 made once with the binary copy, so before and after
   differ only in the grader code. It may run while act 4 goes on with the C++ pieces (it runs no build output of the
   main tree), but **only while no Python piece is uncommitted in the tree**: act 4 applies M5 or a later Python
   change only after it finishes.
2. Run the hard stop's two commands of `docs/rules/gate_and_preset_policy.md` block (A) with `--out-dir
   <scratchpad>/M0/a8_after` (the candidate only; `tools/robust_stop/` is not touched), and record `robust_stop_diff`'s
   last line. **This is a measurement, not a gate:** a FAIL here is reported, not a STOP, and nothing is re-baselined.

### Act 6 — the timings, four reviewers in one message, then the worktrees removed

**The timings first:** once act 4 is done (every piece committed or held), act 5 is done, and no subagent is running,
run P1's and P2's timing commands, one after the other, with nothing else running; record their lines and say in the
report that nothing else ran. A held piece's timing is skipped, and the report says so.

When acts 4 and 5 are done, start, in one message, four fresh subagents (`model: opus`), each given only: the commits
to review (by hash), the fix lists' rows of those pieces, rule 3, and the question: **"Does each commit do what its
row says, and only that? Is its test a real check of the fix (would it fail on the code before)? Is any behavior
changed that the row does not name? Return each point with the line it concerns, and say for each whether it changes
what the fix decides."** Reviewer 1: M1; reviewer 2: M2, M3 and M5; reviewer 3: P1 and P2 and the counter commit;
reviewer 4: P3 and P4. Each writes only in `<scratchpad>/R<n>/`. Their points go in the report; no commit is changed
because of them. Then, for each worktree: `git worktree remove --force "<scratchpad>/wt-<piece>"; echo "exit:$?"`,
then `git worktree prune`.

### Act 7 — the report

Write `records/cc/reports/cc_report_fix_plan_run1_2026_12_21.md`: the first checks and the start lines; K; the
hashes of the start commit, the landing, the counter commit and each piece's commit; **for each piece**: committed or
held (with why), its expected effect as written before, what its proof showed (test counts, pass lines), and its
notes; **M0's table** (`compare.md`, verbatim) and the hard stop's line; **M4's numbers**; **P1 and P2's produce counts
and timings**; **P4's diagnosis**; every slip corrected; the reviewers' points; every departure. Then a short section
**For the user**, in plain words: which figures moved and by how much, the re-baseline to rule, any golden that moved,
and each open-items row whose status the run's results would change (proposed, not written). Commit it alone (subject
`report: run 1 of the fix plan (grader fixes and decode-cost fixes)`), push, check the refs.

### What this run does not do

It re-baselines nothing, refreshes no golden, writes no open-items status, no `STATUS.md` entry and no decisions entry,
repairs no When in Rome alignment (M4 measures only), and changes no grader beyond M1 to M3.

## 4. The pieces' briefs

### M0 — the recorded figures the grader fixes reach, before (no code change)

Find every **committed record of a figure** that `tools/dcml_parser.py` (its root and key functions, the key resolvers
`_resolve_dcml_key` and `_resolve_effective_dcml_key` included), `tools/compare_analyses.py` (`_rn_base` and its
callers) or `tools/compare_rn.py` (`extract_quality`, `classify_pair` and their callers) feeds: the a8 columns of
`docs/rules/gate_and_preset_policy.md` block (A) (root, RN, key home, key local, the class-(b) duration, and a8's
per-category durations); the DCML summaries (`dcml_anchored_summarize`, `dcml_direct_summarize`: their keys
`agree_pct` (the root) and `rn_agree_pct`, and their other agreement keys; find their committed records with `git grep
-n "rn_agree_pct"` among committed `.json` and `.md` outside `tools/audit/`, and the `tools/run_*_validation.py` drivers
that write them); `compare_analyses.classify`'s categories (`full_agree` against `chord_agree_rn_differs`) wherever
a committed record counts them; the L6 oracle's key track (`tools/compare_l6_oracle.py`, which calls `_resolve_dcml_key`);
the committed inventory that `tools/joint_estimator/gen_count_inventory.py` writes from `extract_quality`; and any
other you find by `git grep` for the three modules' importers. For each: the file that records it, the command that
made it, and whether it can run now.

**Fairness:** before and after must differ only in the grader code. So: (1) where a figure's driver runs
`batch_analyze` (the `run_*_validation.py` drivers do unless given `--skip-cpp`), make the analysis outputs **once**,
now, with the binary copy `<scratchpad>/bin/batch_analyze.exe`, into `<scratchpad>/M0/analysis/`, and have figures.py
grade those same files in both runs (with `--skip-cpp` or the driver's equivalent option; if a driver has no way to
grade given outputs, list that figure as not runnable and why); (2) figures.py never runs `ninja_build_rel/`'s
binaries and never writes over a committed or main-tree file (where a tool writes to a fixed path, give it an output
option or run it on a copy, and say which); (3) it reads the grader modules from the main tree at the moment it runs.

Write `<scratchpad>/M0/figures.py` (it puts `C:\s\MS\tools` on `sys.path` itself and is run as `python
<path>`, the same way, before and after): `--out <dir>` runs every runnable figure into `<dir>` as parallel processes (at
most K at once); `--compare <before> <after>` prints one Markdown table: figure, record, before, after, change. Run it
now with `--out <scratchpad>/M0/before` (the session applies no Python patch before you return). Return the script's
path, the list of figures (with any not runnable and why), and the before figures. Change nothing in the repository.

### M1 — DCML roots in minor (`tools/dcml_parser.py`)

The fix lists' row M1. In your worktree, give `_compute_root_pc`, `_resolve_dcml_key` (367-428) and
`_resolve_effective_dcml_key` (431-448) a **keyword-only, required** argument `convention`, with two values:

- **DCML** (ms3's `roman_numeral2semitones`): the degree's semitones from the major table `[0,2,4,5,7,9,11]` or, in a
  minor key, the natural-minor table `[0,2,3,5,7,8,10]`, **whatever the numeral's case**; plus one per `#` and minus
  one per `b`, **any number of them** (`##`, `bb`). An applied numeral is resolved **one level only**, as today: the
  target's tonic is rooted by the same rule (its case gives only its mode), then the primary is rooted in that key.
- **RomanText**: today's behavior, unchanged in every value (music21's case rule for one accidental; `None` for `##`
  and `bb`, as today).

Every caller passes one explicitly: `parse_abc_harmonies_file` and the key resolution of its local keys and relative
roots pass DCML; `parse_rntxt_file` (line 579) and its key resolution pass RomanText; **`tools/compare_l6_oracle.py`
(264-269)**, which resolves keys of regions from `parse_abc_harmonies_file`, passes DCML. Find every caller with `git
grep -n "_compute_root_pc\|_resolve_dcml_key\|_resolve_effective_dcml_key" -- tools src`; a caller you cannot place
on one path is a STOP.

Add `tools/tests/test_dcml_root_conventions.py` (no data files): on DCML, every degree × case × accidental (none, `#`,
`b`, `##`, `bb`) × the 24 keys against the ms3 rule written out in the test, and a dozen applied numerals in minor
(`V/vi`, `viio7/V`, `V/#vi`, `V7/VI`); on RomanText, the same grid **pinned to today's values** (taken from the
counter commit's code, `None` included), and, where `import music21` works (skipped otherwise), equality with
`music21.roman.RomanNumeral(...).root().pitchClass` asserted **only** for plain numerals with at most one accidental
and no quality sign, listing in a comment the known differences (two accidentals; uppercase VI and VII with a
diminished or half-diminished sign in minor). Leave `It6`, `Ger`, `Fr`, `N` and the `special` column as they are (the
fix lists §2 item 1). Files you may change: `tools/dcml_parser.py`, `tools/compare_l6_oracle.py`, the new test, and an
existing test only where it pins the old DCML value or calls a changed function without `convention` (say which).
Tests that need `tools/dcml/` data (such as `tools/test_dcml_parser.py`) are run by the session. Expected effect
(write it in your return before you change anything): the a8 columns unchanged (their path is RomanText); the DCML-TSV
root figures and the L6 oracle's key track move.

### M2 — the numeral base (`tools/compare_analyses.py:176`)

The fix lists' row M2. In your worktree: rewrite `_RN_BASE_PATTERN` so `VII`, `VI`, `IV`, `V`, `III`, `II`, `I`
(either case, after an optional `#` or `b`) are tried longest first, and `It`, `Fr`, `Ger`, `N` stay their own tokens;
check `_rn_base_cased` and every other reader of the pattern (`git grep -n "_RN_BASE_PATTERN\|_rn_base" -- tools`) and
keep each one's documented intent. Add `tools/tests/test_compare_analyses_rn_base.py`: each degree, each case, with
figures (`IV6`, `iv64`, `viio7`, `V65`), accidentals (`bVI`, `#iv`), applied forms (`V/IV`) and `It6`, `Ger65`, `N6`,
each with its expected base. Files you may change: `tools/compare_analyses.py` and the new test (an existing test only
where it pins the old reading; say which). Expected effect: the DCML summaries' `rn_agree_pct` falls; a8 unchanged
(`classify_pair` does not use `_rn_base`).

### M3 — the quality suffix (`tools/compare_rn.py:179`)

The fix lists' row M3. Read `normalise_rn`, `split_rn`, `extract_quality` and `classify_pair` (486-489, which splits
key from quality disagreement on a8's grid) first. In your worktree: in `extract_quality` (or in `normalise_rn`, if
that is where the forms are normalised; say which and why), (a) drop the applied target only where a slash is
followed by an optional accidental and a Roman numeral (`V7/V`, `viio7/ii`); (b) read a slash inside a figure as the
figure: `6/5` → `65`, `4/3` → `43`, `4/2` → `42`; (c) read RomanText's `/o` as half-diminished (`ø`). Expected
tokens, pinned in the test: `V6/5` Dom7, `V4/3` Dom7, `V4/2` Dom7, `vii/o7` HalfDim7, `ii/o65` HalfDim7, `V7/V`
Dom7, `viio7/ii` Dim7, and today's tokens for forms with no slash. If the normalised forms that reach
`extract_quality` never carry such a slash, say so with the evidence and change nothing (a STOP for this piece). Add
`tools/tests/test_compare_rn_quality_slash.py`. Files you may change: `tools/compare_rn.py` and the new test (an
existing test only where it pins the old token; say which). Expected effect: quality tokens change for slash figures;
a8's per-category durations (key against quality disagreement) can move, and M0's table shows by how much.

### M4 — When in Rome alignment, measured (no repair, no patch)

The fix lists' row M4; `open_items/OI-390.md` (its note of 2026-12-21) and OI-184's row in `OPEN_ITEMS_ARCHIVE.md`;
the pass-2 adjudication `records/cowork/audit_bundle47/pass2_adjudication_bundle47_2026_12_21.md` §3 item 4
(H-7.9-22). On the joint corpus the a8 instrument grades (`tools/corpus/<preset>` in the main tree, and the When in
Rome analyses under `tools/dcml/when_in_rome/`, read only), measure three causes separately: (a) **split measures**:
labels whose measure the joint arm's event map (`buildEventMeasMap`, `src/composing/analysis/joint/jointfactadapter.cpp:240-253`)
numbers differently from the score's own measure starts; (b) **RomanText beat units**: labels after beat 1 in meters
whose beat is not a quarter (3/2, 6/8, 9/8, 12/8 and others found); (c) **the pickup bar** (OI-184). For each: the
pieces, the labels and the duration displaced, and the a8 columns re-computed with that cause corrected. The
corrected graders are copies in `<scratchpad>/M4/`, taken **from the counter commit** (`git show <counter
commit>:tools/<file>`, never from the main tree, which act 4 changes): copy every module the grader imports,
transitively (a8 imports `compare_analyses`, `compare_rn`, `characterise_bir_false`, `dcml_parser`, and what they
import from `tools/`), put `<scratchpad>/M4/` first on `sys.path`, and never put the main tree's `tools/` on it; leave each copy's own
`_ROOT` and `sys.path` lines unchanged and set the data paths after import (the corpus root,
`a8.WIR_DIR`, `characterise_bir_false`'s `_CORPUS_DIR` and `_WIR_DIR`, `compare_rn.REPO_ROOT` and
`WIR_BASE_DEFAULT`, and `dcml_parser._TRANSPOSE_OFFSETS_PATH` to `C:\s\MS\tools\robust_stop\corpus_transposition_offsets.json`,
whose absence would silently drop the OI-142 corrections), then remove the main tree's `tools/` from `sys.path` if a
copy's own lines put it there, and assert that every imported grader module's `__file__` is under `<scratchpad>/M4/`.
**Before reporting corrected columns,** check that your "as at the counter commit" a8 columns equal the ratified
figures of `docs/rules/gate_and_preset_policy.md` block (A); if they do not, STOP the piece with the difference. (A
copy's own `__file__` no longer points into the repository, hence these settings.) If you run
`batch_analyze`, run only `<scratchpad>/bin/batch_analyze.exe`. Write `<scratchpad>/M4/alignment.md` (the method, a
table per cause, and the a8 columns: as at the counter commit, and with each cause corrected alone). Change nothing in
the repository.

### M5 — reference files overwritten with no build check (OI-391)

`open_items/OI-391.md` and the pass-2 adjudication §3 item 3. In your worktree, **only these writers**: the five
`tools/batch_analyze.cpp` options that write the tracked result files `adapter_facts.json`, `joint_decode_parity.json`,
`joint_endtoend_parity.json`, `joint_posterior_slice_parity.json` and `joint_spelling_parity_cpp.json` (paste 2's
report §10.4), and the generators of the three references those options read (`decode_parity_ref.json`,
`posterior_slice_ref.json`, `note_events.json`; find each with `git grep`). Each refuses to overwrite its tracked
result or reference file unless given `--update-reference` (or, for a `batch_analyze`
option, a second option of that name), and writes beside the values the commit that made them, where the file's format has a place for it (if a
format has none, say so and add none). For the Python generators, the repository's `git rev-parse HEAD` at run time
and whether the tree was clean. For the C++ options, the build's commit only through a compile-time definition, which
you may add with one line in the CMakeLists that builds `batch_analyze` (say which); if you cannot, record the run-time
HEAD under a name that says so (`head_at_run`), never as the build's commit. Add a Python test for the
Python writers (in a new file) and, for the C++ options, a regression case in `tools/test_batch_analyze_regressions.py`
only if that script has a pattern for such a case (else say so). Files you may change: those writers, those tests, and
that one CMakeLists line. The session builds and proves this piece as a C++ piece (act 4 step 3). Expected effect: no value moves.

### P1 — region tuning: one produce, not one per tie chain (OI-386)

The fix lists' row P1; `open_items/OI-386.md`; paste 2's report
`records/cc/reports/cc_report_audit_bundle47_pass2_p4_2026_12_20.md` §10.1. Today, with the record flag on and a
non-FreeDrift mode (FreeDrift never calls it, `notationtuningbridge.cpp:1071-1081`), `computeTieChainOffset` (`:170`)
calls `analyzeNoteHarmonicContext` for each tie chain without an anchor expression, which produces the whole-score
record (`notationcomposingbridge.cpp:733`) each time; the record that `applyRegionTuning` produced at `:778` is a local
of the `if (cfg->useJointNotationRecord())` block and is out of scope at the loop (`:1080`).

In your worktree, only in `src/notation/internal/notationtuningbridge.cpp` (and its header if a signature moves):
keep that record (for example in a `std::optional` declared before the `if`), and give `computeTieChainOffset` the
chord and key for the authority note **from the whole record**, not from the region-clipped section (a full chain's
authority note can lie before the region's start). Rebuild the answer as `buildNoteContextFromRecord` does (it is in
an anonymous namespace in `notationcomposingbridge.cpp`, which you may not change), using the public `noteView` and
`regionFromRecordSegment`, and show in your return that it gives the same chord and key as that function for the
same tick. Read every caller of `computeTieChainOffset` (`git grep`) and keep each one's behavior where it holds no
record. **Before you change anything, write your answer to OI-386's UNVERIFIED point** (the loop edits the score,
with split-and-slur on by default, while the old code decoded again per chain): can the held record give a
different chord or key than today's per-chain decode, and on which scores?

**The proofs** (the snapshot goldens hold no tuning, so they do not prove this):
1. A test in a new file in `notation_tests` (register it in `src/notation/tests/CMakeLists.txt` on the line right
   after `notationtuning_tests.cpp`), with the record flag
   **on** (as `RecordArmFlag` in `notationnoteseam_record_tests.cpp:86-101` does) and a TonicAnchored mode, on a score
   with at least ten tie chains without anchor expressions: `notationRecordProduceCount()` rises by exactly 1 across
   one region-tuning call. Write in your return what it gives at the counter commit, by reading (1 plus the number of
   such chains).
2. **Tuning offsets before and after**, two captures: (a) the existing `DualArmClassifiedCapture`, whose before
   the session keeps from act 2 step 4 in `<scratchpad>/P1/before/` (it tunes with split-and-slur off, from tick 0);
   (b) **your own DISABLED capture test** in a second new file (its CMakeLists line after the first's), record arm
   on, split-and-slur on, tuning a region that starts mid-score, over the snapshot corpus: list the corpus files in the
   test (copy them from `kCorpus` in `pipeline_snapshot_tests.cpp`), take the repository root from the environment
   variable `MS_REPO_ROOT` and write each note's tuning offset to the file named by `MS_TUNING_CAPTURE_OUT` (never a
   tracked file); the session sets both and runs it before your fix and after (act 4 step 5). Write a script in your scratch folder that
   compares two captures note by note. Any difference goes to the user with the scores it concerns.
3. **The time:** the "before" is the produce count times one decode's time (141.7 s for Brandenburg 4 III, paste 2's
   report §10.1); give a timing command for the after (a gtest filter on a case that tunes a large score; name it).

Files you may change: `src/notation/internal/notationtuningbridge.cpp` and its header, the two new test files, and
their two lines in `src/notation/tests/CMakeLists.txt`. You do not build. **Return two patches** made the same way:
`<scratchpad>/P1/P1-tests.patch` (the two test files and their CMakeLists lines; it must compile without the fix)
and `<scratchpad>/P1/P1-fix.patch` (the rest; make it after the first, with `git -C <worktree> diff --binary` against
a commit or stash of the tests, so it applies on top), and the commands for the count test, both captures and the
comparison.

### P2 — the note seam: one record per score edit (OI-387)

The fix lists' row P2; `open_items/OI-387.md`; paste 2's report §10.3. In your worktree: in
`src/notation/internal/notationcomposingbridge.cpp`, `analyzeHarmonicContextAtTick`'s record arm (`:716-741`) takes the
record from a cache instead of producing it each call. **The key and its limits** (read each at its declaration): the
file already has `scoreChangeToken()` (`:397-403`, `UndoStack::currentIndex()`). That index can return to an earlier
value after an undo followed by a new edit, and it does not change while a macro is open (`hasActiveCommand()`, which
is what region tuning with split-and-slur does). So: (1) **bypass the cache** (produce fresh, store nothing) when the
score has no undo stack or `undoStack()->hasActiveCommand()` is true; (2) key by the score, the excluded staves, the
Concert Pitch state, and a value that changes on every edit, undo and redo included; `currentIndex()` cannot give that; an
acceptable way is to empty the cache on each notification of `Score::changesChannel()` / `MasterScore::changesChannel()`
(`score.h`, `masterscore.h`) if you show, at the code, that it fires on every edit, undo and redo; `undo.h` is not
changed; if no way holds, STOP the piece and return what you found; (3) never serve a record across scores: a deleted score's address can be reused (the snapshot
tests load and delete one score per test in one process, all at undo index 0), so clear the cache when its score is
destroyed or key it by something a reloaded score does not share, and flush it in `clearHarmonicDecodeCache` and
`clearHarmonicDecodeCacheForTesting`; (4) a failed produce is never cached; (5) the legacy arm (record flag off) is
unchanged. Correct the comment in `notationcomposingbridge.cpp` that says a record cache is a later concern; the producer's
own comment in `jointnotationproducer.h` stays (the producer still does not cache).

Add a test in a new file in `notation_tests` (its CMakeLists line right after `notationnoteseam_record_tests.cpp`),
record flag on: two queries at different ticks of one score raise
`notationRecordProduceCount()` by 1; an edit between them raises it by 2; an undo then a new edit raises it again;
inside an open command it raises it on every query; the context from the cache equals the context from a fresh
produce; a score deleted and another loaded never gets the first's record (if the address is reused the test shows it;
if not, the test checks the destroy or flush path directly). Give the session a timing
command. Files you may change: `notationcomposingbridge.cpp` and its header, one new source and header for the cache
if you need them (and their CMakeLists line), the new test file and its CMakeLists line. You do not build.

### P3 — the note model reads the concert spelling (OI-389)

`open_items/OI-389.md`; the pass-2 adjudication §4 item 1. In your worktree: `src/composing/analysis/notemodel/note_model.cpp`
lines 54 and 97 read `n->tpc1()` instead of `n->tpc()`. Read `Note::tpc1()` and `Note::tpc()` at their declarations
first, and check with `git grep -n "tpc()" -- src/composing src/notation` that no other analysis read of the displayed
spelling exists (list any you find; do not change them). Add a test (in `src/composing/tests/note_model_tests.cpp`, or
a new file if the target allows): a score with a transposing staff (a B-flat clarinet or a horn in F; build it in the
test as the file's other tests build scores, or load one from the test data if one exists) gives the same note model
with Concert Pitch on and off, and its spellings are the concert ones; it must fail on today's code. Files you may
change: `note_model.cpp` and that test file (and a CMakeLists line for a new file). Expected effect: no golden moves
(the snapshot scores are under the main tree's ignored `tools/dcml/`: read them there, read only, for transposing
staves, and say whether that holds). You do not build.

### P4 — the abort on three large scores (OI-388)

`open_items/OI-388.md`; paste 2's report §8.2 (the three scores and their paths). Run only
`<scratchpad>/bin/batch_analyze.exe` (act 2's copy), with `--joint-inference` and the options of paste 2's runs, on
each of the three scores, each in its own process, at once, output to your scratch folder. Find where 0xC0000409 is
raised: a debugger if one is installed (`where cdb`, `where windbg`, `where procdump`), else the last output lines and
a reading of the code from the last step that completes to the end of `runJointInference` and the program's exit
(destructors, static teardown, any `abort`, `terminate` or bounds check). Return the diagnosis with its evidence. **If
and only if** the cause is a plain local defect (one place, one obvious fix), make the fix in your worktree and
return it as a patch, with the run that would prove it (the three scores exit 0; the regression script unchanged);
otherwise return no patch. You do not build.
