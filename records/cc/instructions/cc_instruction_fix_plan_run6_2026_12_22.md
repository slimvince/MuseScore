# CC instruction: run 6 of the fix plan: the measurement group's remaining Python lines (seven pieces), and the gate's three open questions measured for the user

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** Every subagent runs on `model: opus`.
> **Parallel by design** (the user's rule of 2026-12-18, 22:28; rules in force §1 item 28). After the first checks and
> one landing commit, **eight pieces start in one message** (act 3): K1, K2, K3, K4, K6, K7 and K8 (the measurement
> group's remaining lines in the Python tools, one piece per set of files) and N (the gate's three open questions,
> measured only). Each code piece works in its own git worktree and returns one patch or more. **Kept in sequence, and
> why:** the patches are applied one at a time in the main tree in act 4's order, because each commit is proved on the
> state it lands on (the suite, a8 against the start, the analysis's outputs untouched); two reviewers then start in
> one message. **Not in this run, and why:** the C++ work (the 76 `K5-run7` lines: the batch tool's and those in the joint arm's
> and the key probe's C++ under `src/`; and the performance group's remedies 2 to 5) needs cold builds in short-path worktrees, a fresh-analysis baseline for the corpus, and
> timings taken with nothing else running; it is the next run's, designed apart. The worklist marks those lines
> `K5-run7`.
> **What this run rests on** (the rulings log, `records/cowork/rulings/cowork_rulings_log.md`): 2026-12-21 13:19
> (groups 1 and 2 of the fix plan from the reviewed lists of `records/cowork/fix_plan/fix_lists_groups1_2_2026_12_21.md`;
> graders by a measured before and after); 2026-12-21 23:37 (OI-391's rule: a committed reference file is not
> overwritten without `--update-reference`); 2026-12-22 00:22 (the gate protocol in block (A)); 00:33 (the
> analysis-side split bar waits for group 3, OI-408); 06:29 Q4 (b) (fitted tables, weights, calibration maps and the
> fold assignment stay the fit-time record until group 3); 13:18 (the reference re-baselined at 86.59 %).
> **The rule of this run, from those rulings: group 1 changes how the analysis is measured, never what the analysis
> outputs, and no committed reference figure moves without the user.** A patch is committed only if the suite is
> green with its counts accounted for, a fresh a8 is byte-identical to the start a8 (after CRLF→LF), no file outside
> its own list changed, and no ignored data folder changed. A patch that moves an a8 figure but is otherwise sound is
> **held**: measured under the rule of block (A) that applies to it, its figures written, not committed, and put to
> the user. A patch that changes another grader's figure is committed with that figure measured before and after
> (13:19). No fitted table, weight, calibration map, split registry or fold assignment is regenerated; no golden is
> refreshed; nothing is re-baselined.
> **Three questions are measured, not decided** (piece N): the global key used for When in Rome files (M-S5); the
> counting conventions (M-S11, M-S16, M-S17 against OI-33 and OI-155); and the hard stop's form (M-S18, M-S21 against
> the raw pooled difference and the 9600-tick flag). Each changes the gate (#22), so each goes to the user with its
> numbers; the worklist marks their lines `N`, and no piece edits those lines.
> **Settled without the user, by standing rules, and done here (K7):** `gen_fold_assignment.py` refuses to overwrite
> its committed output without `--update-reference` (OI-391's rule); `sha256_file_lf` in `tools/wir_placement_check.py`
> calls the shared `canonicalize_lf` (#6). The register lines for run 5 (OI-390 resolved; OI-391, OI-405 noted; OI-408
> new) are Cowork's and land in act 1.
>
> **Checked before release by the writer:** the worklist was built from the fix inventory, the adjudication tables
> and the pass-2 hit tables at `b520f91c64`; the register edits pass the four register checks on a clone; every blob
> below was read on the computer after landing.
> **Fresh reader's check:** done 2026-12-22 by three fresh readers (executability, fidelity to the rulings,
> parallelism and proof) and one corrections reader (rule 27); every first-kind point they raised is corrected (the C++
> pieces moved to run 7 on their points).

**This instruction's path** is `records/cc/instructions/cc_instruction_fix_plan_run6_2026_12_22.md`. **The worklist**
is `records/cowork/fix_plan/run6_worklist_2026_12_22.csv`: 402 rows, one per measurement-group fix-code line of the fix
inventory, with the columns `id` (an audit finding `F-…` or a pass-2 hit `H-…`), `place` (the file and line at the
audit's freeze, or the finding's own words), `cluster` (empty for `H-` rows), `defect_type` (empty for `F-` rows),
`piece` (K1, K2, K3, K4, K6, K7, K8; `N`, measured by N; `K5-run7`, the next run's; `G3`, three lines in production
`src/` whose fix changes the analysis, waiting for group 3) and `source`. **Where a line's text is:** an `F-` finding
in the adjudication table its `source` names (`text` and `checked` columns); an `H-` hit in the pass-2 tables
`tools/audit/specaudit/pass2_bundle47/<batch>/hits.csv` (`where`, `text`; find the id with `git grep`). **The
specification** of measurement is `cowork_derived_specification_measurement_design_2026_12_09.md` (statements `M-S1` to
`M-S74`; find each with the Grep tool). **The protocol** is the bullet of block (A) of
`docs/rules/gate_and_preset_policy.md` that begins `A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS CHECKS`. **The interval
method** is run 4's (report `records/cc/reports/cc_report_fix_plan_run4_2026_12_22.md` §4, "The table"; code: `bootstrap` in
`tools/wir_placement_check.py`, as run 4 used it, the table by `records/cc/reports/run4_wir/make_table.py`: percentile,
2,000 draws resampling chorales, seed 20261222, paired over the union of the two sides' chorales, a chorale graded on
one side only counting zero on the other).

## 0. Positions

Phase 5 of 5 (the fix plan); group 1 of 5 (measurement); run 6 of the fix plan; paste 1 of 1 for this run. Pieces: 8
(K1, K2, K3, K4, K6, K7, K8, N). Acts: 7.

## 1. Rules (they bind the session and every subagent)

1. **What may change in the repository:** act 1's files, as they are on disk, never edited; each committed piece's
   patch as the session applies it (the files of the piece's heading in §4, and new test files under `tools/tests/`); the report and `records/cc/reports/run6/`. **Never changed after act 1:**
   `src/`, `tools/batch_analyze.cpp`, `tools/robust_stop/`, `tools/corpus/`, `tools/dcml/`, `tools/reports/`, `tools/notation_seams/`,
   `tools/joint_estimator/` outside `gen_fold_assignment.py`, any golden or snapshot expectation, any committed
   fitted table, weight, calibration map, split registry, fold assignment or baseline JSON (the code that writes them
   may change; its committed output may not), any expected value pinned in an existing test (a golden), `docs/`, the specifications, `STATUS.md`, `DECISIONS.md`,
   `OPEN_ITEMS.md` and `open_items/`. A line whose fix would need one of these is `held` and says why.
2. **Never stage** `tools/audit/claude_md_finer_archive.json` (modified, not yours), any untracked file this
   instruction does not name, or any path not named here. Stage each file by its own path; never `git add -A` or a
   folder. A deleted file is staged with `git rm -q -- <path>`.
3. **The working-tree read rule** (`docs/rules/bash_rules.md`, CLAUDE.md): read files with the Read and Grep tools;
   the shell is for `git`, tests, `python` on the scripts this run names or writes, `date` and `mkdir`. The
   repository's hook (D-253) refuses `git status`, `git diff … HEAD` and shell reads of working-tree paths: use
   `python tools/audit/changed_paths.py` where a status is needed, and write any helper (hashing, listing, comparing
   folders, copying) as a scratchpad script that takes paths as arguments. **Byte-identity** of a8 files is compared
   after replacing CRLF with LF on both sides. **Paths read from a command's output are stripped of a trailing
   carriage return before use.** Every command that may return non-zero ends with `; echo "exit:$?"`; large output
   goes to a scratchpad file, read with the Read tool. A run that may pass ten minutes starts in the background, its
   output to a scratchpad file, and is waited for until its exit line. Set `PYTHONDONTWRITEBYTECODE=1` for every
   Python run.
4. **A search for a caller, reader or writer** uses `git grep` (the Grep tool hides the nine tracked `tools/cc_*`
   files), over `src/` and `tools/` (outside `tools/audit/`).
5. **A surprise is a STOP for its patch, not for the run** (#13): a patch that does not apply, a test that fails, a
   file outside its list, or code that contradicts a premise stated here. **The restore:** `git checkout HEAD --
   <path>` per changed path; for each new file `git rm --cached -q -- <path>` if staged, then `os.remove` by a
   scratchpad script; any folder left empty removed the same way; then `git diff --cached --name-only` and
   `changed_paths.py` show none of its paths. The patch is recorded as **held** with what it found, and the session
   goes on. A conflict is any output line containing `with conflicts`, or any `U` in `changed_paths.py`'s output,
   whatever the exit code. A held patch holds nothing else, except a later patch made on it (act 4 step 6). **A STOP
   for the run:** a first check that fails, the landing failing, or the start state's suite failing.
6. **Subagents.** Start each with the Agent tool, `model: opus`; act 3's eight in one message, act 5's two in one
   message. Give each only: its piece's name; the landing's hash; this instruction's path
   (`C:\s\MS\records\cc\instructions\cc_instruction_fix_plan_run6_2026_12_22.md`); the absolute paths of its scratch
   folder `<scratchpad>/<piece>/` and, for a code piece, its worktree `<scratchpad>/wt-<piece>/`. It reads this
   instruction's §1, its own brief in §4 (find the heading `### <piece> —` with the Grep tool, then read to the next
   heading with the Read tool's offset and limit), its worklist rows, and what its brief names. The bullets on the
   worktree baseline, the patch and the tests are for the code pieces only; N writes `prediction.md` (what it expects
   each alternative to show) and no `lines.csv`.
   - **First,** in its worktree at the landing, it runs the two Python test commands of first check 8 and writes
     which tests fail or skip for want of ignored data (`<scratchpad>/<piece>/worktree_baseline.txt`); those tests
     are proved by the session in the main tree.
   - **Before it changes anything** it writes its expected effect in `<scratchpad>/<piece>/prediction.md` (#17b):
     per worklist row, what it will change, and whether it expects a8 or any other grader's recorded figure to move
     (naming the figure and the tool that writes it); it does not edit that file afterwards.
   - **It never writes in the main tree** (`C:\s\MS`), never commits there and never pushes; in its own worktree it
     commits only to stack a later patch on an earlier one. It runs at most two processes at a time.
   - **It returns only:** its patches `<scratchpad>/<piece>/<piece>-<n>.patch`, in order, each with a one-line
     subject, the files it touches, the rows it closes, whether it is figure-neutral or which figures it moves, and
     the commands that prove it (each command writes nowhere but `<scratchpad>`; the session runs no other); the
     path of its prediction; `<scratchpad>/<piece>/lines.csv` (one row per worklist row of its own: `id`, `verdict` =
     `fixed` | `already-fixed` (with the commit) | `held` (with why) | `not-a-defect-now` (with the evidence) |
     `waits` (with what it waits on), and a one-line note); any STOP; its notes.
   - **Its patch:** `git -C <worktree> add -N <each new file>` then `git -C <worktree> diff --binary <base> >
     <patch>`, where the base is the landing, or the worktree commit of its previous patch when stacked (say so).
   - **Tests:** a fix that changes behavior gets a test in a new file under `tools/tests/`, run both on the code
     before the fix (it must fail) and after (it must pass), both results written. A fix that changes no behavior
     (wording, a comment, a #6 refactor) needs no such test; its proof is the unchanged suite and a8.
   - **The worktrees hold no ignored data:** `tools/corpus/`, `tools/dcml/`, `tools/reports/` and the When in Rome
     clone exist only in the main tree; a piece may **read** them there and may run read-only Python from its
     worktree with explicit data paths into the main tree, writing only under `<scratchpad>/<piece>/`.
7. **What a piece fixes.** Only its own worklist rows, and only in its own files (its heading in §4). A row whose fix
   lies in another piece's file or outside the run's files is `held` with where the fix lies. Line numbers are the
   audit's freeze: re-find each line by its text. A row already fixed by a later commit is `already-fixed`, with the
   commit. **Rows marked `N`, `K5-run7` or `G3` are never edited by any piece**, even in a file a piece owns. A fix
   that would change a denominator, an abstain rule or how an unreadable label is counted, in any tool, is N's
   question: `held`, naming D2. **Retiring a tool** (deleting it) is allowed only where its brief says so and `git
   grep` finds no reader outside `tools/audit/` and the records; the deletion is its own patch.
8. **Words.** American English. Name a function, type or field only after reading its declaration.
9. **Every commit** is pushed at once, and the refs are checked (`git rev-parse HEAD` equals `git rev-parse
   origin/master`).

## 2. Reads and first checks

**Reads (the session, before act 1):** `CLAUDE.md` and `STATUS.md`; this instruction whole; `docs/rules/bash_rules.md`;
block (A) of `docs/rules/gate_and_preset_policy.md`; `BUILD_AND_TEST.md`; run 5's report §1, §4 and §8; run 4's report
§4; the worklist's header and its `piece` counts.

**First checks, by the session, in order; any that fails is a STOP:**

0. `date -Iseconds; echo "exit:$?"`, `python --version; echo "exit:$?"` and `echo "$NUMBER_OF_PROCESSORS"`: write all
   three in the report.
1. This file's banner records the fresh reader's check and does not read `PENDING` (apart from this line). The line
   `## 4. The pieces' briefs` is line 311.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `b520f91c647bc3932d03b5eaefd1e509829adb1f`, and
   `git log -1 --format=%s` begins `report: run 5 of the fix plan`. Record it: **the start commit**.
3. `python tools/audit/size_cap_check.py; echo "exit:$?"` and `python tools/audit/upstream_push_disabled_check.py;
   echo "exit:$?"` each exit 0.
4. `git hash-object -w` on this instruction: write its result in the report.
5. `git hash-object` gives these blobs on disk, each in its own call:

| Path (on disk) | State | Blob |
|---|---|---|
| `OPEN_ITEMS.md` | modified | `12a5c37b7d4ff8b6d51f49469e03c588a2e7c4e3` |
| `open_items/OI-390.md` | modified | `74af485a0c362c0e68ef0c09e2455a5b3bcc4707` |
| `open_items/OI-391.md` | modified | `db8dec3b8bb0b8d46fedc475081123f93475cdae` |
| `open_items/OI-405.md` | modified | `b2302867240b7dc5b67b959e70c3cc85e1092539` |
| `open_items/OI-408.md` | new | `be77f2580a68d6e2202f4c4eb34ec8bf4a100be2` |
| `open_items/register_check.json` | modified | `afb8f1cf65b6b5d3c41ae6da02335cdac7c333ab` |
| `tools/audit/nongating_apparatus_rows.json` | modified | `39257b8844ad703315ea76156dd8034cf80b3912` |
| `records/cowork/progress.md` | modified | `ed16a9907ee514427d19ea7c59e66cfdff9774d8` |
| `records/cowork/fix_plan/run6_worklist_2026_12_22.csv` | new | `6ded28b9b6b2f01862dc90e9c460995783cc52cb` |

6. `git ls-files -m` lists exactly the table's `modified` paths and `tools/audit/claude_md_finer_archive.json`; `git
   ls-files -o --exclude-standard -- src/ tools/ records/cowork/ records/cc/instructions/ OPEN_ITEMS.md open_items/
   docs/rules/` lists exactly this instruction, the table's `new` paths, and the run-1 strays
   `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` and
   `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`. The register checks pass, each in its own call:
   `python tools/audit/register_lint.py; echo "exit:$?"` (exit 0, 408 row IDs); `python
   tools/audit/index_status_lint.py --check; echo "exit:$?"` (exit 0); `python tools/open_items_split_check.py >
   "<scratchpad>/oisc.txt" 2>&1; echo "exit:$?"` (exit 0, last line beginning `OVERALL PASS`; then
   `open_items/register_check.json` is still check 5's blob); `python
   tools/audit/gen_nongating_apparatus_rows.py --check; echo "exit:$?"` (exit 0).
7. **The worklist:** with a scratchpad script, 402 data rows, unique `id`s, and these `piece` counts: K1 35, K2 40,
   K3 41, K4 57, K6 11, K7 65, K8 11, N 63, K5-run7 76, G3 3.
8. **The suite at the start:** run at once, each in the background to its own scratchpad file, from the repository
   root: `python -m unittest discover -s tools/tests -p "test_*.py"`; `python -m unittest discover -s tools -p
   "test_dcml_parser.py"`; `python tools/test_batch_analyze_regressions.py --batch-analyze
   ninja_build_rel/batch_analyze.exe --repo-root .`; and `python tools/test_batch_analyze_reference_writers.py
   --batch-analyze ninja_build_rel/batch_analyze.exe --repo-root .` (no C++ is built in this run; the existing
   executable is used as it is). Record each pass line with its count: **the start lines** (expected from run 5's
   end: `tools/tests` 256 tests, `test_dcml_parser.py` 4, the writers test 16 checks). Any failure is a STOP.
9. **The fingerprints and the a8 start:** with a scratchpad script and `hashlib.sha256`, hash every
   `tools/corpus/*/*.ours.json` (sorted paths, keys `<preset>/<stem>.ours.json` with `/`) into
   `<scratchpad>/G0/ours_hashes_start.json`; it equals run 5's `records/cc/reports/run5/ours_hashes_start.json`. Write a
   listing (relative path, size, modification time) of every file under `tools/corpus/`, `tools/dcml/` and
   `tools/reports/` into `<scratchpad>/G0/ignored_listing_start.json`. Run a8 (block (A)'s first command) twice, with
   `--out-dir <scratchpad>/G0/a8_start` and `--out-dir <scratchpad>/G0/a8_start2`: the two are byte-identical. Then
   `python tools/robust_stop_diff.py --candidate <scratchpad>/G0/a8_start > <scratchpad>/G0/diff_start.txt 2>&1; echo
   "exit:$?"`: exit 0, `OVERALL: PASS`, and every preset's `runs:` line ends `(+0 / -0)`. These are **the start a8**
   and **the start fingerprints**.

## 3. The acts, in order

### Act 1 — land the Cowork records and this instruction

Stage exactly the paths of check 5's table and this instruction; `git diff --cached --stat` shows those and no other.
Commit with the subject `record: run 5's register lines (OI-390 resolved, OI-391, OI-405, OI-408), the run 6 worklist,
and run 6's instruction`, push, check the refs. Record **the landing**. Then run `python tools/audit/changed_paths.py >
"<scratchpad>/G0/changed_after_landing.txt"; echo "exit:$?"`: **the landing's changed paths** (the not-yours archive
file and the strays).

### Act 2 — the worktrees

For K1, K2, K3, K4, K6, K7 and K8, `git worktree add --detach "<scratchpad>/wt-<piece>" <the landing>; echo
"exit:$?"`. Make `<scratchpad>/<piece>/` for all eight pieces.

### Act 3 — eight pieces in one message

Start, in one message, eight fresh subagents (`model: opus`), one per brief of §4 (K8, K1, K2, K3, K4, K6, K7, N),
each given only rule 6's items. Act 4 begins as soon as K8 returns and takes each patch in act 4's order as its piece
returns (waiting where the next piece in the order is still out); N's measurement runs beside it and uses only its own
copies (its brief).

### Act 4 — the patches, one at a time (the session, in the main tree)

**Order:** K8, K1, K2, K3, K4, K6, K7. Within a piece, its patches in the order it gives. **For each patch:**

1. `git apply --numstat <patch>`: every path is on the piece's returned list and in its own files (§4 heading, or a
   new file under `tools/tests/`), and none is on rule 1's never-changed list; else held. Then `git apply --3way
   --check <patch>; echo "exit:$?"` and `git apply --3way <patch>; echo "exit:$?"` (a conflict per rule 5 is a hold).
   `changed_paths.py`'s output, less the landing's changed paths, names only the numstat's paths. **Before applying,**
   if the piece says the patch moves a recorded figure of a tool other than a8, run that tool at HEAD into
   `<scratchpad>/A/<patch>/before/` (step 3).
2. **The proof**, in this order (each failure holds the patch, rule 5; after an a8 difference, finish the other items
   before deciding between step 4 and step 5):
   - the patch's own commands, as the piece gave them;
   - the two Python test commands of first check 8, and, for a patch touching a file that `tools/test_batch_analyze_*`
     imports, those two scripts too: each count equals the last committed count plus the patch's declared new tests,
     less any test it removes (each removal named and justified by the piece); else held;
   - a8 into `<scratchpad>/A/<patch>/`: every file byte-identical to **the start a8**, and `robust_stop_diff.py
     --candidate` on it gives exit 0, `OVERALL: PASS`, `(+0 / -0)` on every preset (for K8's patches, also run the
     start commit's diff tool, `git show <start>:tools/robust_stop_diff.py` written to a scratch file, with
     `--reference C:\s\MS\tools\robust_stop`, on the same a8: its output equals `G0/diff_start.txt`);
   - the `.ours.json` fingerprints and the ignored-folder listing equal the start's, and `changed_paths.py`'s output
     equals its output after step 1 (no command rewrote a tracked file).
3. **A figure of another grader:** if the piece says the patch moves a recorded figure of a tool other than a8, the
   session runs that tool again after step 2, on the same inputs as step 1's before, into `…/after/`, and writes
   both into `records/cc/reports/run6/figures/<patch>.md`, with the inputs named. This proves the before and after
   (13:19); the committed record holding the old figure is not regenerated (rule 1) and is listed in the report.
4. **If the proof holds:** stage the patch's files by path, `git diff --cached --stat` shows only them, commit with the
   piece's subject prefixed `fix (run 6, <piece>): `, push, check the refs.
5. **If a8 moved (whatever the diff's exit) and everything else held,** the patch is sound but moves a gate figure:
   restore it (rule 5) and record it as **held, figure-moving**. Copy the patch to
   `records/cc/reports/run6/held/<patch>.patch` and its a8 output to `records/cc/reports/run6/held/<patch>_a8/`. Class
   it: **(i)** it moves where a label lands or the scored duration (the protocol's grader-placement change): run
   `robust_stop_diff.py --grader-change --candidate` and record checks (1) (the `.ours.json` hashes equal), (2) (every
   moved label, tick before and after, by cause, from `tools/wir_placement_check.py --role placement`, before side
   at HEAD, after side in the piece's worktree at the patch), (4) (every moved root-failing run named) and the scored and
   unscored durations before and after; no hard-stop verdict applies; **(ii)** any other grader change: the plain diff
   and its verdict, and the run-level set-diff. For both, each moved a8 figure before and after with its paired
   interval by the interval method. Such a patch is for the user, never committed here.
6. **A patch made on a held patch** is applied only if it applies and is proved alone; otherwise held with the cause.
7. **After the last patch:** if two or more patches are held figure-moving, apply them all together, in act 4's order,
   in a scratch worktree at HEAD (never the main tree), run a8 there through a scratchpad wrapper that imports the
   worktree's a8, sets `a8.WIR_DIR`, `compare_rn.WIR_BASE_DEFAULT` and `characterise_bir_false._WIR_DIR` to
   `C:\s\MS\tools\dcml\when_in_rome` (and any other path constant the modules derive from their own location), and
   calls a8 with `--corpus-root C:\s\MS\tools\corpus` (first, the wrapper at HEAD unchanged reproduces the start a8),
   and record the
   stacked figures with intervals in `records/cc/reports/run6/held/stacked.md`; then remove that worktree.

### Act 5 — two reviewers in one message, then the worktrees removed

Make `<scratchpad>/V1/` and `<scratchpad>/V2/`. Start two fresh subagents (`model: opus`) in one message. **V1**
reviews K8, K1, K2 and K3's commits; **V2** reviews K4, K6 and K7's commits and every held patch's figures and class.
For each commit: its diff, its rows and their texts, the prediction, the figures file if any: is each row's verdict
right, does anything change what it should not (an a8 figure, an analysis output, a committed record), does each
behavior test fail on the code before, and does each piece's list of moved side figures hold. Each writes
`<scratchpad>/<V>/review.md`, first-kind points (a wrong verdict, a figure, output or record moved, a behavior test
that cannot fail) apart from the rest. **A first-kind point on a commit:** `git revert --no-edit <commit>; echo
"exit:$?"`; on a conflict, `git revert --abort`, push nothing, and record it for the user; otherwise run act 4 step
2's proof on the result before pushing, the expected test counts being the last committed counts less the reverted
commit's added tests (a failed proof: `git reset --keep HEAD~1; echo "exit:$?"`, push nothing, record it; a non-zero
exit is recorded for the user). Then
`git worktree remove --force` each worktree, and `git worktree prune`.

### Act 6 — the evidence

Copy into `records/cc/reports/run6/`: each piece's `prediction.md`, `lines.csv` and `worktree_baseline.txt` (as
`<piece>_…`), `figures/`, `held/`, N's whole folder (as `N/`), the two reviews, `G0/diff_start.txt`, and
`worklist_verdicts.csv`: the worklist with two columns added, `verdict` and `commit` (or the held patch's name), all
402 rows filled (N's rows read `N`, K5-run7's `run 7`, G3's `group 3`). Run `python tools/audit/size_cap_check.py; echo
"exit:$?"` (a failure: leave N's per-alternative a8 copies out, keeping its `.md` files, and say so); stage the
evidence by path.

### Act 7 — the report

Write `records/cc/reports/cc_report_fix_plan_run6_2026_12_22.md`: §1 the first checks and start lines; §2 the commits,
in order, with subjects, rows closed, and what each proves (and each side figure's before and after, from
`figures/`); §3 the held patches, each with its cause; for each held figure-moving patch its class, figures, paired
intervals and the rule of block (A) that applies, and the stacked figures; §4 N's three measurements (the tables of its
`summary.md`, unchanged); §5 the worklist's verdict counts per piece and per verdict, and the rows left `waits`; §6 the
reviews and what was reverted; §7 departures from this instruction; §8 **for the user**: the held patches and N's
three questions, each in plain words, with no recommendation (the Cowork side writes the surface); the committed side
records whose figures are now stale (listed, not regenerated); K4's code fixes that widen the declared #23 gap of 06:29
Q4 (b); and the open-items lines this run would change (proposed, not written). Stage the report, commit (`report:
run 6 of the fix plan`), push, check the refs.

### What this run does not do

It builds no C++ and changes nothing under `src/`; changes no committed reference, golden, fitted table, weight,
calibration map, split registry, fold assignment or baseline JSON; re-baselines nothing; writes no open-items row;
decides none of N's questions; fixes none of the 76 `K5-run7` lines and none of the performance group's remedies 2
to 5 (run 7's); and builds nothing that waits on L3 or on group 3 (such rows are `waits`).

## 4. The pieces' briefs

### K8 — the gate's own tools (`tools/a8_rebaseline_measure.py`, `tools/robust_stop_diff.py`, `tools/robust_stop_restamp.py`)

Your 11 rows. These are the pinned instrument and the gate; your fixes may change messages, comments, guards,
duplicated derivations (#6, calling the shared helper the duplicate copies) and stated causes, **never a figure a8
writes or a verdict or count the diff gives** (act 4 step 2). A fix that would change one is `held`, naming the N
question or the reason. Rows whose fix lies in `compare_rn.py` are K2's and stay `held` here.

### K1 — the shared parser (`tools/dcml_parser.py`)

Your 35 rows (mainly clusters A1, A2, A4 and M3, and the pass-2 hits in `dcml_parser.py`). Group 1's list, item 1: `It6`
rooted on the tonic; `Ger`, `Fr`, `N`, `Cad64`, `NC` and `@none` dropped or merged into the previous span; the
`special` column never read; one-level applied chains; pairing by file stem with no content check (A4). Item 3 (the
readers that bypass `load_wir_regions`) was done in run 2 (G1a, G1b): check each M3 row against HEAD and mark it
`already-fixed` where it is. **The global-key rows (A3) are N's.** Expect some fixes to move a8 (a label read
otherwise changes a root or the scored duration): make each such fix its own patch, figure-neutral patches first, so
that act 4 can hold each alone. Say for each figure-moving patch whether it moves where a label lands or the scored
duration (class (i)) or only what is read at a place (class (ii)).

### K2 — numerals compared (`tools/compare_rn.py`, `tools/compare_analyses.py`, `tools/inject_m21_rn.py`)

Your 40 rows (mainly clusters M4, A6, and the pass-2 hits in these files). Group 1's list, item 5: numerals compared as
text, partial credit for a matching root counted as agreement (M-S23, M-S24), the quality
reading (`mMaj7`, `sus`, `aug`, `9`, `13`). a8 self-validates its decomposition against
`compare_rn.grid_score_regions()`: a change there that moves a8 is held (act 4 step 5). Figure-moving fixes are their
own patches, figure-neutral first. **Counting and denominator rows (M5) are N's.**

### K3 — music21 as ground truth or as judge (`tools/characterise_bir_false.py`, `tools/compare_gatej.py`, `tools/analyze_inversion_errors.py`, `tools/music21_batch.py`)

Your 41 rows (mainly clusters M2, A8, and the pass-2 hits in these files). Group 1's list, item 6: music21's output called
ground truth; counts filtered by music21 published as genuine errors (M-S1 allows them only as a lower bound on
disagreement). Mostly wording: name music21's output as music21's, and publish a music21-filtered count as a lower
bound. **Retire `compare_gatej.py`** (it reads the empty flat corpus folder, OI-406) if rule 7's search finds no
reader: its deletion is one patch, last. **`analyze_inversion_errors.py` stays** (`tools/tests/
test_cross_language_constants.py` imports it): fix its rows in place. `tools/bir_false_baseline.json` and
`tools/bir_true_baseline.json` are committed records: not edited; their rows are `held` (record).

### K4 — fit, split and selection (`tools/calibration_fit.py`, `tools/c1_reliability.py`, `tools/stage5_fit_driver.py`, `tools/theta_fit.py`, `tools/conformal_check.py`, `tools/measure_fanout.py`)

Your 57 rows (mainly clusters M8, A9 less the hard-stop rows, and the pass-2 hits in these files). Group 1's list, item 7:
calibration mixes the joint and legacy arms and joins them by start tick (F-7.6-2); the fit/held-out split leaks, with
no development split (M-S19); held-out pieces influence a choice; reliability tables bin squashed margins (F-7.6-1).
**The committed outputs these tools wrote stay as they are** (06:29 Q4 (b)): fix the code so that its next run (group
3) is right, pin each fix with a test on fixtures, and never run a fit into a committed path. A row whose fix is to
change `stage5_split_registry.json` or another committed output is `waits` (group 3). List in your notes every fix
that makes a committed output differ from what the code would now produce (the report puts that to the user). **The
destructive default** of `stage5_fit_driver.py` (with no arguments it deletes the committed ledger; pass 2 §3 item 3)
is fixed by OI-391's rule: it refuses to remove or overwrite a committed file without `--update-reference`.

### K6 — the matchers (`tools/compare_l6_oracle.py`, and a new `tools/key_change_matcher.py`)

Your 11 rows. Group 1's list, item 9: three matchers where the design has one (M-S28: pairs, hits, distance;
F-7.S-50, F-7.S-51; the third is in `c1_reliability.py`, K4's file: report it, do not edit it); modulation graded by
tonic pitch class at a midpoint, mode dropped (F-7.18-3). Build the one matcher M-S28 describes in the new module
`tools/key_change_matcher.py`, with its tests, and route `compare_l6_oracle.py` to it. Rows that grade L3's phrase or
cadence readings, which are not built (M-S47 to M-S49), are `waits` (L3's builds).

### K7 — single-tool defects, destructive defaults, and the two settled items (`tools/mode_grading_adjudication_probe.py`, `tools/run_validation.py`, `tools/run_bach_preset.py`, `tools/classify_key_disagreement.py`, `tools/cc_eg2_probe.py`, `tools/measure_joint_probe.py`, `tools/check_parity.py`, `tools/cc_oi125_extrapolation_probe.py`, `tools/oracle_root_metric.py`, `tools/open_items_split_check.py`, `tools/joint_estimator/gen_fold_assignment.py`, `tools/wir_placement_check.py`, and the test files your rows name)

Your 65 rows (mainly cluster A11 less F-7.18-11, which is K4's; F-7.12-9; and the pass-2 hits in these files).
Group 1's list, item 10, and pass 2's §3 item 3: `run_validation.py --output tools` rewrites the ignored
`tools/corpus` with legacy output, and `open_items_split_check.py --split-baseline` overwrites a committed report: each
refuses without `--update-reference` (OI-391's rule). `compare_rn`'s `verdict()` claim (F-7.12-9) is corrected in the file that holds the claim if it
is yours, else `held`. `tools/snapshot_sources_manifest.json` is a committed record: no hash or value changes; its
rows are `held`. `classify_key_disagreement.py` and `cc_eg2_probe.py` hold N's rows too: leave those. **Two settled
items, each its own patch:** (1) `gen_fold_assignment.py` refuses to write its default output while that file exists,
unless `--update-reference` is given (OI-391's rule, as `tools/tests/test_joint_reference_writers.py` tests the other
generators); its test in a new file under `tools/tests/`. (2) `sha256_file_lf` in `tools/wir_placement_check.py`
calls `canonicalize_lf` (`tools/joint_estimator/gen_embedded_tables.py`) instead of repeating it (#6). Prove that
every hash stays the same: hash `tools/robust_stop/corpus_transposition_offsets.json` and
`tools/wir_placement_exclusions.json` with the old and the new function, and compare with the values recorded in
`records/cc/reports/run5/checks_C/wir_placement_checks.json`.

### N — the gate's three open questions, measured (no patch)

You change nothing in the repository; you write only under `<scratchpad>/N/`. Read M-S5, M-S11, M-S16, M-S17, M-S18,
M-S19, M-S21 and M-S27 in the specification (with each statement's status line), block (A), the archived OI-33 and
OI-155 rows (`OPEN_ITEMS_ARCHIVE.md`), and your 63 rows with their texts (F-7.5-1, though M5, is the batch tool's
and run 7's to fix; measure it under D2 only if a8 reaches it).

**Your copies of the grader.** Write into `<scratchpad>/N/grader/`, with `git show <landing>:<path>`, a8
(`tools/a8_rebaseline_measure.py`) and every module it imports from `tools/`, transitively. Put that folder first on
`sys.path`; after import set every path constant the modules derive from their own location (a8's `_ROOT` and
`WIR_DIR`; `compare_rn`'s `REPO_ROOT` and `WIR_BASE_DEFAULT`; `characterise_bir_false`'s `_CORPUS_DIR` and
`_WIR_DIR`; `dcml_parser`'s `_TRANSPOSE_OFFSETS_PATH`; read each module for others) to the main tree (`C:\s\MS`);
assert that each grader module's `__file__` is under `<scratchpad>/N/`. **Before any alternative,** the unchanged
copy's output is byte-identical to the session's start a8 (`<scratchpad>/G0/a8_start`, CRLF→LF); else STOP N and
report. A change of counting is applied both to a8's grid and to `compare_rn.grid_score_regions` (a8's self-check),
or the self-check is switched off in the copy with the reason written. **Intervals** by the interval method. Each
question gets `<scratchpad>/N/D<k>.md` with its alternatives as written here, each measured, and the commands and
seeds (#16).

- **D1. The global key of a When in Rome file** (M1, A3; M-S5: RomanText writes no global key; give M-S5's status
  line). Alternatives: **(a)** as M-S5 says: the home-key figure is "not covered" on When in Rome files, the
  local-key figure stays; **(b)** keep the first key token, labeled "first key of the file" and not ground truth;
  **(c)** keep it as it is; **(d)** a home key from another annotation where one exists (the DCML Bach chorale
  corpus's global key, if `tools/dcml/` holds it): how many of the 316 graded chorales it covers, and its home-key
  agreement there. Measure: every tool and published figure that grades against the invented key, its value today,
  and what each alternative leaves.
- **D2. The counting conventions** (M5, A5, A7 and the pass-2 counting hits; M-S11, M-S16 (c) and (d), M-S17 against
  OI-33 and OI-155). The conventions: **C1** duration at exact edges instead of region counts (side tools); **C2**
  annotated time with no analysis span charged on root; **C3** our unmappable key charged as a disagreement; **C4** a
  ground-truth key the tool cannot read left out of the key denominator; **C5** all left-out duration published by
  cause. Alternatives: **(a)** all five in the gate and every tool; **(b)** all five in the side tools only, the gate
  keeping OI-33 and OI-155; **(c)** as today. Measure a8's figures (root, Roman numerals, key home and local,
  class-(b) and class-(a) durations, scored duration, left-out duration by cause) on every preset under each of C2,
  C3, C4 and C5 alone and all together, beside today's, with paired intervals; and, for the side tools of your rows,
  the region-count value beside the duration value on the chorales (C1).
- **D3. The hard stop's form** (F-7.14-4, F-7.14-5, F-7.S-23, H-7.2-5; M-S18, M-S21). Alternatives: **(a)** the
  specification's: every figure with a bootstrap interval resampled by work, two versions compared by a paired
  interval, an increment judged on the defects and direction it declared before measuring, a move counting only where
  its paired interval excludes zero, no fixed flag; **(b)** today's rule kept, the paired interval published beside it;
  **(c)** as today. Measure: **the detectable change**: the smallest class-(b) duration d, added at random over n
  randomly drawn chorales (n = 10, 40 and 160), whose 95 % paired interval excludes zero in at least 80 % of 500 draws, with the
  chorale and with the work as the resampling unit (work = the BWV number's integer part; state it); **the decisions**
  each alternative would have made on run 4's W and T (`records/cc/reports/run4_wir/a8_P`, `a8_W`, `a8_WT`, paired by
  the interval method) and on one analysis change, the OI-178 adoption (`tools/robust_stop/snapshot_2026-07-26_pre_oi178_adoption/`
  against the reference that replaced it, `tools/robust_stop/snapshot_2026-12-22_pre_oi390_wir_alignment/`; say if a
  per-chorale duration cannot be recovered from their run lists).

Write `<scratchpad>/N/summary.md`: for each question, one table of alternatives against measured figures, in plain
words.

## 5. Notes for the session

- The worklist's `place` is the audit's address; the code has moved since: pieces re-find lines by their text.
- The held patches and N's questions come back to the user from the Cowork side as one decision surface; the report
  gives facts only.
