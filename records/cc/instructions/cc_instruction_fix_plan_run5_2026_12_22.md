# CC instruction: run 5 of the fix plan: the commit run: the outgoing reference snapshotted, the When in Rome alignment repair (W) and bwv226.2's correction (T) committed, and the robust-stop reference re-baselined on the figures the user ratified at 13:18

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** Every subagent runs on `model: opus`.
> **Parallel by design** (the user's rule of 2026-12-18, 22:28; rules in force §1 item 28). After the first checks and
> one landing commit, **four pieces start in one message** (act 3): W (run 4's repair with the Part B fixes), T (run 3's
> bwv226.2 correction with its new-placement figures and the "13" texts), L (the side tools: the layer 3 report's skip
> message, the missing tests, `gen_fold_assignment`'s count) and M (the re-stamp tool's line-ending-independent hashes
> and the inputs it records). Each works in its own git worktree and
> returns a patch. **Kept in sequence, and why:** the commits land one at a time in the main tree in a fixed order
> (snapshot, M, W, T, L, re-baseline), because the protocol requires the outgoing reference to be snapshotted first,
> W's "before" to be a fresh a8 at W's own parent, T to sit on W, and the re-baseline to be stamped from the committed
> state; L sits on W because it touches what W changed; two reviewers then start in one message.
> **What the user ruled** (the rulings log, 2026-12-22, 13:18, "1: yes, a / 2: no objections" on
> `records/cowork/fix_plan/surface_run4_rebaseline_2026_12_22.md`, landed in act 1): **(Q1) the re-baseline is
> ratified from run 4's "with W and T" figures** (every preset): root agreement 86.59 %, Roman-numeral agreement
> 72.53 %, key agreement 56.44 % (home) and 82.57 % (local), hard-stop duration 1,009,320, scored duration 8,078,400,
> 316 chorales graded; the coverage falling from 326 to 316 (the ten of OI-405) is accepted. **(Q2) Part B, no
> objection:** W and T committed separately, the outgoing reference snapshotted, the re-baseline stamped with the
> key/quality split refreshed (00:22 Part B); the record hashes files independently of line endings; T's figures on the
> new placement go into the offsets file; the texts and hashes T makes stale are corrected in T's commit; the missing
> tests are added (W's `h3` line in W's commit, the layer 3 and layer 4 side-report calls in a commit apart from W's,
> L's); the
> check-3 summary wording and `gen_fold_assignment`'s count of a left-out chorale are fixed; bwv364 stays graded; the
> table-rebuilding programs read the new placement from W on, the committed tables staying the fit-time record until
> group 3 (#23); the layer 3 key report says when it skips a chorale (#12). **Two items are done otherwise, and why:** the register
> lines (OI-390, OI-405, and a line for the 06:29 Q3 correction) name this run's commits, so Cowork writes them after
> this run and they land with the next one; and of the two recorded hashes of the offsets file, the manifest's is
> updated in T's commit (and derived again at the re-baseline), while `tools/joint_estimator/wir_alignment_probe.json`
> keeps the hash of the file its own run read (#16: a measurement's stamp is not rewritten without re-running it;
> this narrowing of Part B item 3 is put to the user with this run).
> Earlier rulings stand (2026-12-22 00:22,
> 06:29, 11:33; the protocol in block (A) of `docs/rules/gate_and_preset_policy.md`).
> W and T are committed before the protocol's commit checks run (act 4 step 5) and are reverted, pushed, if those
> checks fail.
> **This run re-baselines `tools/robust_stop/` once, from the committed W-and-T state, only if every file in
> `records/cc/reports/run4_wir/a8_WT/` equals the fresh a8 output of the same name (after CRLF→LF).** W does not stay
> committed without that re-baseline (rule 5). Anything else is a STOP for the re-baseline.
>
> **Checked before release by the writer:** run 4's report, patches and evidence were read at `e812a20dc0`; every blob
> below was read on the computer after landing.
> **Fresh reader's check:** done 2026-12-22 by three fresh readers in turn and one corrections reader (rule 27); every
> first-kind point they raised is corrected.

**This instruction's path** is `records/cc/instructions/cc_instruction_fix_plan_run5_2026_12_22.md`. **The protocol**
is the bullet of block (A) that begins `A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS CHECKS` (find it with the Grep
tool). **Run 4's report** is `records/cc/reports/cc_report_fix_plan_run4_2026_12_22.md`; its patches and evidence are
in `records/cc/reports/run4_wir/` (`W.patch`, `T_coverage.json`, `a8_P/`, `a8_W/`, `a8_WT/`, `checks_R3/`,
`review_V1_D.md`, `review_V2_W.md`, `ours_hashes_start.json`, `scores_start.json`, `W_copies/`). T's patch is
`records/cc/reports/run3_wir/T.patch`. **The snapshot folder** is
`tools/robust_stop/snapshot_2026-12-22_pre_oi390_wir_alignment/`.

## 0. Positions

Phase 5 of 5 (the fix plan); group 1 of 5 (measurement: the alignment repair); run 5 of the fix plan; paste 1 of 1 for
this run. Pieces: 4 (W, T, L, M), all committed if they hold; commits after the landing: 6 (snapshot, M, W, T, L,
re-baseline) and the report; the commit's checks run between T and L. Acts: 7.

## 1. Rules (they bind the session and every subagent)

1. **What may change in the repository:** act 1's files, as they are on disk, never edited; the snapshot folder (act 4
   step 1); each piece's patch as the session applies it (the files its brief names, and new tests); in the
   re-baseline commit, the files `tools/robust_stop_restamp.py` writes (the per-preset run lists and mappings,
   `summary.json`, `manifest.json`), `tools/robust_stop/README.md` and `docs/rules/gate_and_preset_policy.md` (the
   edits §5 gives); the report and `records/cc/reports/run5/`. Nothing else under `tools/robust_stop/`,
   `tools/corpus/`, `docs/`, the specifications, `STATUS.md`, `DECISIONS.md`, `OPEN_ITEMS.md` or `open_items/` is
   changed after act 1. **No golden is refreshed; no fitted table, weight, calibration map or fold assignment is
   regenerated** (06:29 Q4 (b): they stay the fit-time record until group 3).
2. **Never stage** `tools/audit/claude_md_finer_archive.json` (modified, not yours), any untracked file this
   instruction does not name, or any path not named here. Stage each file by its own path; never `git add -A` or a
   folder.
3. **The working-tree read rule** (`docs/rules/bash_rules.md`, CLAUDE.md): read files with the Read and Grep tools;
   the shell is for `git`, tests, `python` on the scripts this run names or writes, `date` and `mkdir`. The
   repository's hook (D-253) refuses `git status`, `git diff … HEAD` and shell reads of working-tree paths: use
   `python tools/audit/changed_paths.py` where this instruction says `git status --porcelain`, and write any helper
   (hashing, listing, comparing folders, copying) as a scratchpad script that takes paths as arguments. **Byte-identity** of a8 files is compared after replacing CRLF with LF on both
   sides (and stated so in the report). **Paths read
   from a command's output are stripped of a trailing carriage return before use** (run 4's slip). Every command that
   may return non-zero ends with `; echo "exit:$?"`; large output goes to a scratchpad file, read with the Read tool. A
   run that may pass ten minutes starts in the background, its output to a scratchpad file, and is waited for until
   its exit line.
4. **A search for a caller, reader or writer** uses `git grep` (the Grep tool hides the nine tracked `tools/cc_*`
   files), over `src/` and `tools/` (outside `tools/audit/`).
5. **A surprise is a STOP for its piece, not for the run** (#13): a patch that does not apply, a test that fails, an
   a8 figure that moves where this instruction says none may, or code that contradicts a premise stated here. The
   session restores the piece's files (`git checkout HEAD -- <path>` per changed path; for each new file `git rm
   --cached -q -- <path>` then `os.remove` by a scratchpad script; and any folder left empty; then `git diff --cached
   --name-only` and `changed_paths.py` show none of the piece's paths), records the piece as **held** with what it
   found, and goes on. A conflict is any output line containing `with conflicts`, or any `U` in `changed_paths.py`'s
   output, whatever the exit code. **Dependencies: W lands only with its ratified re-baseline** (the user ratified the W-and-T figures only, and a
   grader covering 316 chorales against a reference of 326 would break the hard stop). So the snapshot not committed
   holds W, T, L and the re-baseline; W held holds T, L and the re-baseline; and **if T is held, the commit checks fail
   or the re-baseline is held, the session reverts whatever of L, T and W is committed** (`git revert --no-edit`, in
   that order, each pushed, refs checked), and the report puts the cause to the user. M held does not hold the others
   (act 4 step 7 says what the manifest then lacks). **A STOP for the run:** a first check that fails, the landing
   failing, or the start state's tests failing.
6. **Subagents.** Start each with the Agent tool, `model: opus`; act 3's four in one message, act 5's two in one
   message. Give each only: its piece's name; the landing's hash; this instruction's path
   (`C:\s\MS\records\cc\instructions\cc_instruction_fix_plan_run5_2026_12_22.md`); the absolute paths of its scratch
   folder `<scratchpad>/<piece>/` and its worktree `<scratchpad>/wt-<piece>/`. It reads this instruction's §1 and its
   own brief in §4 (find the heading `### <piece> —` with the Grep tool, then read to the next heading with the Read
   tool's offset and limit), and what its brief names; where its brief names them, the protocol bullet is in block (A)
   of `docs/rules/gate_and_preset_policy.md` (the bullet that begins `A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS
   CHECKS`) and the rulings log is `records/cowork/rulings/cowork_rulings_log.md`. **Before it changes anything it writes its expected effect in
   `<scratchpad>/<piece>/prediction.md`** (#17b) and does not edit that file afterwards. **It never writes in the main
   tree** (`C:\s\MS`), never commits, and returns only: its patch path, the files the patch touches, the exact commands
   the session is to run in the main tree, the path of its prediction, any STOP, and its notes. Its patch: `git -C
   <worktree> add -N <each new file>` then `git -C <worktree> diff --binary <the landing> >
   <scratchpad>/<piece>/<piece>.patch`, except T's and L's (their briefs: made on W). **New tests go in new test files** wherever the target
   allows. **The worktrees hold no ignored data:** `tools/corpus/`, `tools/dcml/`, `tools/reports/` and the When in
   Rome clone exist only in the main tree; a piece may **read** them there and may run read-only Python from its
   worktree with explicit data paths into the main tree, writing only under `<scratchpad>/<piece>/`.
7. **Words.** American English. Name a function, type or field only after reading its declaration.
8. **Every commit** is pushed at once, and the refs are checked (`git rev-parse HEAD` equals `git rev-parse
   origin/master`).

## 2. Reads and first checks

**Reads (the session, before act 1):** `CLAUDE.md` and `STATUS.md`; this instruction whole; `docs/rules/bash_rules.md`;
block (A) of `docs/rules/gate_and_preset_policy.md` (with the protocol); `tools/robust_stop/README.md`;
`tools/robust_stop_restamp.py`; run 4's report §3, §4 and §8; the rulings log's entry of 2026-12-22, 13:18.

**First checks, by the session, in order; any that fails is a STOP:**

0. `date -Iseconds; echo "exit:$?"` and `python --version; echo "exit:$?"`: write both in the report.
1. This file's banner records the fresh reader's check and does not read `PENDING` (apart from this line). The line
   `## 4. The pieces' briefs` is line 306.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `e812a20dc0a2b851e71e234b57dd1c2340a818f8`, and
   `git log -1 --format=%s` begins `report: run 4 of the fix plan`. Record it: **the start commit**.
3. `python tools/audit/size_cap_check.py; echo "exit:$?"` and `python tools/audit/upstream_push_disabled_check.py;
   echo "exit:$?"` each exit 0.
4. `git hash-object -w` on this instruction: write its result in the report.
5. `git hash-object` gives these blobs on disk, each in its own call:

| Path (on disk) | State | Blob |
|---|---|---|
| `records/cowork/fix_plan/surface_run4_rebaseline_2026_12_22.md` | new | `cceaed74914c14784c56cebd43ee58d512aaa7c0` |
| `records/cowork/progress.md` | modified | `f018bd11c1d6a46d5c156b08278c18b1b63e10c2` |
| `records/cowork/rulings/cowork_rulings_log.md` | modified | `142a21f091f84f71b1e6b7b0aef236e2e8a653f6` |

6. `git ls-files -m` lists exactly the table's `modified` paths and `tools/audit/claude_md_finer_archive.json`; `git
   ls-files -o --exclude-standard -- src/ tools/ records/cowork/ records/cc/instructions/ OPEN_ITEMS.md open_items/
   docs/rules/` lists exactly this instruction, the table's `new` paths, and the run-1 strays
   `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` and
   `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`. The register checks pass, each in its own call:
   `python tools/audit/register_lint.py; echo "exit:$?"` (exit 0, 407 row IDs); `python
   tools/audit/index_status_lint.py --check; echo "exit:$?"` (exit 0); `python tools/open_items_split_check.py >
   "<scratchpad>/oisc.txt" 2>&1; echo "exit:$?"` (exit 0, last line beginning `OVERALL PASS`; then
   `open_items/register_check.json` is unchanged, by `git hash-object` before and after); `python
   tools/audit/gen_nongating_apparatus_rows.py --check; echo "exit:$?"` (exit 0).
7. **The Python suite is green at the start:** run at once, each to its own scratchpad file, `python -m unittest
   discover -s tools/tests -p "test_*.py"` and `python -m unittest discover -s tools -p "test_dcml_parser.py"`, and
   `python tools/test_batch_analyze_reference_writers.py --batch-analyze ninja_build_rel/batch_analyze.exe
   --repo-root .; echo "exit:$?"` (no C++ change in this run; `batch_analyze` is not rebuilt). Expected, as run 4's
   end: `tools/tests` 198 tests, `test_dcml_parser.py` 4, the writers test 16 checks. Record each: **the start lines**;
   any difference is written in the report (not a STOP unless a test fails).
8. **The corpus fingerprint and the a8 start figures:** with a scratchpad script and `hashlib.sha256`, hash every
   `tools/corpus/*/*.ours.json` (sorted paths) into `<scratchpad>/G0/ours_hashes_start.json` and every
   `tools/corpus/*.xml` score into `<scratchpad>/G0/scores_start.json`, with run 4's keys (`<preset>/<stem>.ours.json`
   with `/`; score basenames); both equal run 4's `records/cc/reports/run4_wir/ours_hashes_start.json` and
   `scores_start.json`, else a STOP for the run (the corpus changed under the ratified measurement).
   Run a8 (block (A)'s first command) with `--out-dir <scratchpad>/G0/a8_start`, then `python
   tools/robust_stop_diff.py --candidate <scratchpad>/G0/a8_start > <scratchpad>/G0/diff_start.txt 2>&1; echo
   "exit:$?"` (exit 0, `OVERALL: PASS`). **Every file in `records/cc/reports/run4_wir/a8_P/` (10) is byte-identical to
   the file of the same name in `G0/a8_start`** (after CRLF→LF, rule 3), else the same STOP.

## 3. The acts, in order

### Act 1 — land the Cowork records and this instruction

Stage exactly the paths of check 5's table and this instruction; `git diff --cached --stat` shows those and no other.
Commit with the subject `record: the re-baseline ruling (2026-12-22 13:18), the run 4 surface, and run 5's
instruction`, push, check the refs. Record **the landing**.

### Act 2 — the worktrees

For W, T, L and M, `git worktree add --detach "<scratchpad>/wt-<piece>" <the landing>; echo "exit:$?"`, and make
`<scratchpad>/<piece>/`.

### Act 3 — four pieces in one message

Start, in one message, four fresh subagents (`model: opus`), one per brief of §4 (W, T, L, M), each given only rule
6's items. While they work, the session does act 4 step 1 (it needs no piece). The commits follow act 4's order whatever
order the pieces return in.

### Act 4 — the commits, in order (the session, in the main tree)

**For every piece:** `git apply --3way --check <patch>; echo "exit:$?"`, then `git apply --3way <patch>; echo
"exit:$?"`; `git apply --numstat <patch>` and `changed_paths.py` name only the files the piece returned and its brief
allows, besides rule 2's path and the strays of first check 6. A piece's before commands run **before** its patch is
applied. Then its tests, the two Python runs of the suite
(each count equal to the previous count plus the piece's new tests), and the step's own checks; then the commit with
the subject given, staged path by path. Every command writes only under `<scratchpad>`; before and after each piece,
the sorted listing (sizes and modification times) of `tools/corpus/` and `tools/reports/` is taken by a scratchpad
script with `os.walk`, and the two are equal.

1. **The snapshot (the protocol's check 5: the outgoing reference first).** By a scratchpad script with `shutil`, copy
   every **file** directly in `tools/robust_stop/` (no subfolder) into the snapshot folder, then write
   `SNAPSHOT_NOTE.md` there with §5's text. Each copy is byte-identical to its source (by hash) and to `git show
   HEAD:<source path>` (by `git hash-object`); the snapshot folder holds exactly those files and the note; else the
   snapshot is not committed (its folder removed) and rule 5's dependencies apply. Commit:
   `reference (run 5): snapshot of the outgoing robust-stop reference before the When in Rome alignment re-baseline`.
2. **M.** Apply; its tests; `python tools/robust_stop_restamp.py --candidate <scratchpad>/G0/a8_start --artifact x
   --dispatch x --date x --head x --corpus-hash x --snapshot x --ratified x --dry-run > <scratchpad>/M/dry.txt; echo
   "exit:$?"` (exit 0) and the printed presets equal `tools/robust_stop/manifest.json`'s `presets`, field for field
   (by a scratchpad script; `--dry-run` writes nothing), else M is held. Commit: `tools (run 5, M): the re-stamp
   records the offsets file and the leave-out list by line-ending-independent hashes, and the scores and music21
   version graded`.
3. **W (the protocol's commit).** `git worktree add --detach "<scratchpad>/wt-P" HEAD; echo "exit:$?"` (**P**, W's
   parent). **The fresh "before" (the protocol's check 5):** before applying W, run a8 in the main tree with
   `--out-dir <scratchpad>/S_P/a8` (every file in `records/cc/reports/run4_wir/a8_P/` byte-identical to it, else W is
   held) and hash the `.ours.json` files into `<scratchpad>/S_P/ours_hashes.json` (equal to `G0`'s), else W is held. Then apply W; its tests; a8 with `--out-dir <scratchpad>/S_W/a8`; `python tools/robust_stop_diff.py --candidate
   <scratchpad>/S_W/a8 --grader-change > <scratchpad>/S_W/diff.txt 2>&1; echo "exit:$?"`. **Every file in
   `records/cc/reports/run4_wir/a8_W/` (10) is byte-identical to the file of the same name in `S_W/a8`**, else W is
   held (and T, L and the re-baseline with it). The diff is expected to exit non-zero and end `OVERALL: FAIL` only for
   the coverage shrunk by ten, with the `WiR SOURCE DRIFT` line (both accepted at 13:18); any other failing line holds
   W. The `.ours.json` hashes equal `G0`'s, else W is held. Commit: `tools (run 5, W): the When in Rome alignment repair (OI-390):
   labels placed from the score's bar starts, six written-out repeats unfolded, ten chorales left out (OI-405)`.
4. **T.** Apply T's patch (on W); its test, W's tests; a8 with `--out-dir <scratchpad>/S_WT/a8`; the diff with
   `--grader-change` into `<scratchpad>/S_WT/diff.txt` (the same expected ending as W's; T moves no tick, and the flag is
   used only because the reference still covers 326 chorales); the `.ours.json` hashes into
   `<scratchpad>/S_WT/ours_hashes.json` (equal to `G0`'s, else T is held). **Every file in `records/cc/reports/run4_wir/a8_WT/` (10)
   is byte-identical to the file of the same name in `S_WT/a8`**, else T is held (rule 5: W is reverted; L and the re-baseline are held). Commit: `tools
   (run 5, T): bwv226.2 is the 13th transposed edition (OI-142 offsets), with its figures on the new placement`.
5. **The commit's checks (the protocol, for the record).** Run the dump (`python -I tools/wir_placement_dump.py
   --tools-dir <dir> --corpus-root tools/corpus --wir-dir tools/dcml/when_in_rome --out <file>; echo "exit:$?"`) with
   `--tools-dir <scratchpad>/wt-P/tools` into `<scratchpad>/S_P/ticks.json` and with `--tools-dir tools` into
   `<scratchpad>/S_WT/ticks.json`. Then the check script, `python tools/wir_placement_check.py --role placement
   --before-tools-dir <scratchpad>/wt-P/tools --after-tools-dir tools --corpus-root tools/corpus --wir-dir
   tools/dcml/when_in_rome`, with before `S_P/a8`, `S_P/ticks.json` and `S_P/ours_hashes.json`, after
   `S_WT/a8`, `S_WT/ticks.json` and `S_WT/ours_hashes.json`, `--run2-ticks-after
   records/cc/reports/run2_g3/ticks_after.json` and `--out-dir <scratchpad>/checks_C` (read its `--help` for the exact
   argument names; without `-I`, because it imports music21). **Every judged check holds**, its root test lists only
   bwv364 under 85 % (32 of 38), and every figure of its table equals run 4's `checks_R3/wir_placement_checks.json`
   table (before and after, every preset, to the stored precision). **If not, the commit does not pass** (the protocol:
   any failing check is a stop for the user): rule 5's reverts, and the report puts the difference to the user. If T
   is held, this step does not run (rule 5: W is reverted).
6. **L (made on W).** Only if W and T are committed and step 5 held (else L is held). Run its before commands (at the current HEAD), apply, its tests, its after commands; a8 with
   `--out-dir <scratchpad>/L/a8`, every file byte-identical to `S_WT/a8`'s, else L is held. Commit: `tools (run 5, L):
   the layer 3 key report says when it skips a chorale; tests reach the side reports' corrected calls;
   gen_fold_assignment counts a left-out chorale as left out`.
7. **The re-baseline (#14; ratified 13:18).** Only if W and T are committed and step 5 held (else rule 5's reverts):
   - `python tools/robust_stop_restamp.py --candidate <scratchpad>/S_WT/a8 --artifact "<§5's artifact text>"
     --dispatch "records/cc/instructions/cc_instruction_fix_plan_run5_2026_12_22.md (fix plan run 5; ratified
     2026-12-22 13:18)" --date 2026-12-22 --head <HEAD, short> --corpus-hash "unchanged since the OI-178 adoption
     (17,644 .ours.json hashes equal to run 4's start, run 5 first check 8)" --snapshot
     tools/robust_stop/snapshot_2026-12-22_pre_oi390_wir_alignment/ --ratified "2026-12-22 13:18 (the rulings log)"
     --adoption-commit "the re-baseline commit of fix plan run 5 (records/cc/reports/cc_report_fix_plan_run5_2026_12_22.md)"
     --instrument-note "<§5's instrument note>" --reproduce-note "<§5's reproduce note>" --supersedes-key
     superseded_oi178_adoption --supersedes-note "<§5's supersedes note>"; echo "exit:$?"` (exit 0). If M is held, the
     manifest keeps T's offsets hash, records no music21 version or leave-out hash, and its `self_validation` still
     reads "326x3": the report says so, and the re-baseline goes on (these are records, not figures).
   - **Proof:** `python tools/robust_stop_diff.py --candidate <scratchpad>/S_WT/a8 > <scratchpad>/RB/diff.txt 2>&1;
     echo "exit:$?"` exits 0 with `OVERALL: PASS` and runs +0/−0 on every preset (no flag: the hard stop resumes,
     unchanged); the manifest's `reproduce_status` reads root 86.5909, rn 72.5282, key_home 56.4364, key_local 82.5743
     on every preset, its presets' `class_b_root_disagree_dur` 1,009,320, `scored_dur` 8,078,400 and
     `coverage.wir_covered` 316, else the re-baseline is held (restore its files rule 5's way, then rule 5's reverts).
     `summary.json`'s `agg.bucket_dur` per preset is the refreshed key/quality split (00:22 Part B): quote it in the report.
   - **The texts:** `tools/robust_stop/README.md` and `docs/rules/gate_and_preset_policy.md` as §5 gives them; every
     figure in the inserted text equals the manifest's at the rounding shown (by a scratchpad script that reads both);
     the old texts keep their figures.
   - Run the two Python runs of the suite (green), then stage, each by its own path, the files the re-stamp wrote
     (the nine per-preset run lists and mappings, `summary.json`, `manifest.json`), `tools/robust_stop/README.md` and
     `docs/rules/gate_and_preset_policy.md`, and commit: `reference (run 5): re-baseline at the When in Rome alignment
     repair (OI-390), ratified 2026-12-22 13:18`.

### Act 5 — two reviewers in one message, then the worktrees removed

Start two fresh subagents (`model: opus`) in one message, each given only what it reviews, the briefs of those
pieces (§4), rule 3, §5, the 13:18 entry of `records/cowork/rulings/cowork_rulings_log.md`, and the question: **"Does
each commit do what its brief or ruling says, and only that? Is each test a real check (would it fail on the code
before)? Is any behavior changed that no brief or ruling names? Return each point with the line it concerns, and say
whether it changes what the commit decides."** Reviewer 1: W's and T's commits, against run 4's `W.patch` and run 3's
`T.patch` (every difference named). Reviewer 2: the snapshot, L's, M's and the re-baseline commits (the snapshot
byte-identical to the reference at the landing; the manifest derived: `presets` by re-running the re-stamp with
`--dry-run`, and `generated_by` and `reproduce_status` by recomputing them from the summary, the files and the
arguments;
the texts' figures equal the manifest's). Each writes only in `<scratchpad>/V<n>/`. Their points go in the report; no
commit is changed because of them. Then `git worktree remove --force` each worktree, then `git worktree prune`.

### Act 6 — the evidence

Copy into `records/cc/reports/run5/` (by a scratchpad script with `shutil`), each that exists: each piece's patch and prediction; the
`G0` hash files and `diff_start.txt`; from `G0/a8_start`, `S_W/a8` and `S_WT/a8` the summaries (the folders
themselves need not be copied: their equality with run 4's is recorded); `S_W/diff.txt`, `S_WT/diff.txt`, `M/dry.txt`,
`RB/diff.txt`; `checks_C/`; the two dumps; the two reviews.

### Act 7 — the report

Write `records/cc/reports/cc_report_fix_plan_run5_2026_12_22.md`: the first checks and the start lines; every commit's
hash and subject; for each piece: committed or held (and why), its prediction as written before (quoted), its proof,
its notes; the byte-identity of the a8 outputs with run 4's; the commit's checks; the re-baseline's proof and the
manifest's figures; the refreshed key/quality split; the reviewers' points; every slip and departure. Then **For the
user**, in plain words: what is now committed and what the gate's new reference is; anything held, and why; and the
open-items rows whose status the run would change (proposed, not written); and that `tools/joint_estimator/wir_alignment_probe.json`
keeps the offsets hash of its own run (#16), a narrowing of the ruled Part B item 3, for the user to accept or not. Commit it with the `records/cc/reports/run5/`
files and nothing else (subject `report: run 5 of the fix plan`; run `size_cap_check.py` first), push, check the refs.

### What this run does not do

It writes no open-items status, no `STATUS.md` entry and no decisions entry (the register lines of Part B item 7 are
written by Cowork after this run, from its report); regenerates no fitted table, weight,
calibration map, fold assignment or `count_inventory.json`; leaves `tools/joint_estimator/wir_alignment_probe.json`
as it is (it records the offsets file its own run read, #16); does not touch the analysis's own reading of split bars
(the reader unification, group 3); and sends nothing outside the project.

## 4. The pieces' briefs

### W — run 4's alignment repair, with the Part B fixes (OI-390, OI-405)

**Start from run 4's repair:** apply `records/cc/reports/run4_wir/W.patch` in the worktree (`git apply --3way`); read
run 4's report §3 (W) and §8, and reviewer 2's points (`records/cc/reports/run4_wir/review_V2_W.md`, points 4, 6 and
8), the protocol bullet, and the
rulings log's entry of 13:18. Everything run 4's W did stays unless this brief changes it.
**The changes, as one patch against the landing (W.patch plus these):**
1. **A test of check 3's verdict** (reviewer 2, point 4): in a new test file, a check-script run (or the function that
   decides check 3) given a music21 comparison with no unexplained difference and a root test listing a chorale under
   85 % gives check 3 **held**; the test fails if the verdict line (`h3 = not outside` in run 4's script) is made to
   depend on the root test.
2. **The summary wording** (reviewer 2, point 6): the summary line for check 3 says that the verdict is music21's
   whole-file placement and that the root test only lists chorales under 85 %.
3. **Line-ending-independent fingerprints** (reviewer 2, point 8): every sha256 the check script records for the
   offsets file and the leave-out list is taken over the file's bytes with CRLF replaced by LF (the git object's
   content), and the JSON says so beside the hash; a test shows a CRLF copy and an LF copy give the same hash.
**Proof (in your worktree):** W's tests and the new ones pass; the a8 code path is unchanged by items 1 to 3 (a8,
`dcml_parser.py`, `compare_analyses.py` and `robust_stop_diff.py` identical to run 4's `W.patch` state, by a diff of
your patch's sections for those files against `W.patch`'s).

### T — bwv226.2 as the 13th transposed edition, with its new-placement figures and the "13" texts

**T's patch is made on W:** in your worktree, `git -C <worktree> apply --3way C:/s/MS/records/cc/reports/run4_wir/W.patch` (every git call
with `-C <worktree>` and absolute patch paths), then record
the W tree, `git -C <worktree> write-tree` (call it `<W tree>`); then `git -C <worktree> apply --3way
C:/s/MS/records/cc/reports/run3_wir/T.patch`, then make the changes below; your patch is `git -C <worktree> add -N <each new
file>` then `git -C <worktree> diff --binary <W tree> > <scratchpad>/T/T.patch`, so it holds T alone (T.patch's two
files and the changes below). (`git apply --3way` stages what it applies; that is why the base is the recorded tree,
not the index.) Read run 4's report §3 (T) and §8, and `records/cc/reports/run4_wir/T_coverage.json`.
**The changes:**
1. **The new-placement figures** in `tools/robust_stop/corpus_transposition_offsets.json`, bwv226.2's entry: keep
   `verification_by_preset` as T.patch records it (0.792 on 77, at the old placement; #12) and add beside it a field
   `verification_on_new_placement_2026_12_22` with, per preset (`Baroque`, `Jazz`, `Default`, as the entry spells them),
   `modal_offset`, `coverage_frac` and `n_aligned_regions` copied from `T_coverage.json` (3, 0.923, 78), and a `source`
   naming `records/cc/reports/run4_wir/T_coverage.json` (fix plan run 4).
2. **The texts that still say 12** (run 4's report §8): `tools/dcml_parser.py` on the W state (the comment near line 684, "the 314
   untouched pieces" near line 703, which becomes 313, and `load_wir_regions`'s docstring near line 765);
   `tools/robust_stop/README.md` line 42 only (the Files table's
current statement; lines 13 and 58 record the 2026-07-12 re-baseline as it was and stay, #12); the offsets file's `artifact` and `independent_reverification`
   (add the bwv226.2 sentence's effect so that the count reads 13; keep what was verified in 2026-07 as it was
   verified); `tools/tests/test_wir_transposed_pc.py` line 6. Read each before changing it; change only the count and
   the words that depend on it.
3. **The recorded hash of the offsets file** in `tools/robust_stop/manifest.json`, `generated_by.offsets_file_sha256`,
   becomes the sha256 of the new offsets file's bytes with CRLF replaced by LF (computed by a scratchpad script after
   items 1 and 2; nothing else in the manifest changes; the re-baseline's re-stamp derives the same value again).
   `tools/joint_estimator/wir_alignment_probe.json` is not edited (it records the file its own run read).
**Proof:** T's test, W's tests and `test_wir_transposed_pc.py` pass; `git apply --numstat` of your patch names only
the files above (the offsets file, `dcml_parser.py`, `README.md`, `manifest.json`, `test_wir_transposed_pc.py`) and
T.patch's test file; `robust_stop_diff.py` with no flag, run on `records/cc/reports/run4_wir/a8_P/` as candidate,
still reads the manifest without error (its exit and verdict as before your change).

### L — the side tools: the skip said aloud, tests that reach the corrected calls, and `gen_fold_assignment`'s count

**L's patch is made on W**, as T's is: `git -C <worktree> apply --3way C:/s/MS/records/cc/reports/run4_wir/W.patch`,
record `<W tree>` with `git -C <worktree> write-tree`, make the changes, and write your patch as `git -C <worktree> diff
--binary <W tree>` (after `git -C <worktree> add -N` of new files). Every test of yours passes on that W state. Read run 4's reviewer 1's point B3
(`records/cc/reports/run4_wir/review_V1_D.md`), D's commit (`git show 9f4f6d5dac`), run 3's reviewer 2's point B6
(`records/cc/reports/run3_wir/review_V2_W_T.md`), and `tools/joint_estimator/gen_fold_assignment.py` whole.
1. **`tools/cc_layer3_keymode_baseline.py`:** where its loop catches an exception from `load_analysis` or
   `load_wir_regions` and continues (near line 534), it writes one line to stderr naming the stem and the exception's
   type and message, and at the end of the run one line with the number of chorales skipped this way. Nothing else
   about its output changes.
2. **New tests** (a new test file) that reach the three calls reviewer 1 named: `cc_layer3_keymode_baseline.py` near
   lines 534 and 540 and `cc_layer4_chord_baseline.py` near line 239. Each must fail if its line goes back to reading
   the When in Rome file without the transposition correction (show this: revert each line in your worktree, run, put
   the failing output in `<scratchpad>/L/`, restore). Where a test goes through `load_wir_regions`, stub it or give it
   what W's loader needs, so that it neither needs a score nor skips the fixture; a test of item 1: a loader that
   raises makes the report name the stem. No data beyond what the committed tests use; fixtures may be built in the
   test.
3. **`gen_fold_assignment.py`** (run 3's reviewer 2, B6; ruled 13:18): a stem on the leave-out list
   (`dcml_parser.wir_left_out_stems()`) is counted as left out (its own named count, the stems listed), not as a parse
   failure, and the coverage stop compares the covered count plus the left-out count with `EXPECTED_COVERAGE`. Its
   committed output is **not regenerated** (rule 1; the fitted artifacts stay the fit-time record until group 3,
   06:29 Q4 (b), #23). A test (new file) of the count with a stubbed loader.
**Before and after commands** for the session: the layer 3 report's own run (read its `--help`; name the exact
command, its output under `<scratchpad>`), before and after: identical output apart from item 1's lines (none expected unless a chorale raises;
the ten left-out chorales return no regions, they do not raise).

### M — the re-stamp's line-ending-independent hashes

Read `tools/robust_stop_restamp.py` whole, and run 4's reviewer 2, point 8.
1. The re-stamp **derives** `generated_by.offsets_file_sha256` from `tools/robust_stop/corpus_transposition_offsets.json`
   (it carries the old value forward today), and adds `generated_by.leave_out_list` (the path
   `tools/wir_placement_exclusions.json`) and `generated_by.leave_out_list_sha256` when that file exists, each the
   sha256 of the file's bytes with CRLF replaced by LF, with `generated_by.hash_note` saying so (#16). It also records what the ruling of 00:22 asks of the manifest:
   `generated_by.music21_version` (the installed music21's version) and, in each preset's `coverage` block, the
   candidate summary's `wir_score_sha256`, `wir_left_out` and `wir_left_out_stems` **when the summary has them** (it
   has them only once W lands; at the start state the printed presets stay as they are), and it derives
   `generated_by.self_validation`'s count from the summary's covered pieces instead of carrying "326x3" forward.
2. A test (new file): a CRLF copy and an LF copy of a file give the same derived hash; `--dry-run` still writes
   nothing; on fixtures only (the test reads no committed data file, so it stays green when a later piece changes the
   offsets file before its commit), the derived hash of a file equals the sha256 of its content as git stores it
   (`git hash-object`'s input, LF).
Nothing else in the re-stamp changes. `--dry-run` prints the presets as before.

## 5. The texts

The `> ` markers below only set the texts apart: they are not part of what is written.

**`SNAPSHOT_NOTE.md`** (in the snapshot folder):

> # Outgoing reference snapshot: the copy taken before the When in Rome alignment re-baseline (2026-12-22)
>
> **Why this exists** (O-12; #16; the protocol "A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS CHECKS", check 5, in block
> (A) of `docs/rules/gate_and_preset_policy.md`). The outgoing `tools/robust_stop/` reference is preserved byte for
> byte before the re-baseline the user ratified on 2026-12-22 at 13:18 (`records/cowork/rulings/cowork_rulings_log.md`),
> in its own commit, before the repair's.
>
> **What this is.** An exact copy of every file directly in `tools/robust_stop/` as it stood after run 5's landing: the OI-178
> joint-estimator adoption reference of 2026-07-26 (root-agree 77.03 %, RN-agree 64.12 %, key-agree vs home 56.14 %,
> vs local 78.42 %, class-(b) hard-stop duration 1,817,280 per preset, 326 chorales graded), with the offsets file of
> the 12 transposed editions as it stood.
>
> **What replaced it.** The re-baseline at the When in Rome alignment repair (OI-390; fix plan runs 2 to 5): the
> grader places each label from the score's own bar starts, unfolds six written-out repeats, leaves out ten chorales
> (OI-405) and grades bwv226.2 as the 13th transposed edition. Measurement: `records/cc/reports/cc_report_fix_plan_run4_2026_12_22.md`;
> commits: `records/cc/reports/cc_report_fix_plan_run5_2026_12_22.md`.

**The re-stamp's arguments:**
- `--artifact`: "the When in Rome alignment re-baseline (OI-390, user-ratified 2026-12-22 13:18) of the OI-178
  joint-estimator robust-stop reference (variant-b union-of-boundaries; root governs, RN + key home/local tracked).
  The grader places each When in Rome label from the score's own bar starts (split bars joined; beat units and the
  pickup as music21 counts them), unfolds six written-out repeats, leaves out the ten chorales of
  tools/wir_placement_exclusions.json (OI-405), and grades bwv226.2 as the 13th transposed edition. The analysis is
  unchanged: every .ours.json hash equals the OI-178 reference's corpus. PRESET-INDEPENDENT."
- `--instrument-note`: "The instrument changed (the grader-placement change judged by its checks, block (A)): a8 reads
  the When in Rome labels through dcml_parser.load_wir_regions with the score's bar starts (fix plan run 5, commit W)
  and the 13-edition offsets file (commit T). The manifest is derived by tools/robust_stop_restamp.py from the
  candidate summary.json (#17f)."
- `--reproduce-note`: "reproduce: for p in Baroque Jazz Default: python tools/run_bach_preset.py --preset $p
  --output-dir tools/corpus/${p,,} --joint-inference C:/s/MS/tools/joint_estimator (the corpus is unchanged since the
  OI-178 adoption); python tools/a8_rebaseline_measure.py --out-dir <cand>; python tools/robust_stop_diff.py
  --candidate <cand> -> OVERALL PASS. 316 of 326 When in Rome pieces graded; ten left out (OI-405)."
- `--supersedes-note`: "the OI-178 joint-estimator adoption reference (2026-07-26), graded on the old placement
  (labels anchored by the analysis's bar numbering on our metrical grid), 326 chorales; preserved in
  snapshot_2026-12-22_pre_oi390_wir_alignment/."

**`tools/robust_stop/README.md`:** under the heading paragraph, before the paragraph that begins `**★ RE-BASELINED
2026-07-12`, insert one paragraph: `**★ RE-BASELINED 2026-12-22 (the When in Rome alignment repair, OI-390,
user-ratified 13:18).**` followed by the artifact text above in plain sentences, the four columns and the class-(b)
duration from the manifest, `316 of 352 scores graded`, and the snapshot folder's name; and add the snapshot folder to
the Files table with one line. Change nothing else in the file (T has changed its "12" to 13).

**`docs/rules/gate_and_preset_policy.md`:** in each of the two places that begin `**★ Ratified baselines —
RE-BASELINED AT THE OI-178` (block (A), near line 52; the A-8 dual-track paragraph, near line 343), insert immediately
before it:

> **★ Ratified baselines — RE-BASELINED AT THE WHEN IN ROME ALIGNMENT REPAIR, 2026-12-22 (user-ratified 13:18, the
> rulings log; OI-390; judged by the protocol "A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS CHECKS" in this block;
> measurement `records/cc/reports/cc_report_fix_plan_run4_2026_12_22.md`, commits
> `records/cc/reports/cc_report_fix_plan_run5_2026_12_22.md`).** The grader places each When in Rome label from the
> score's own bar starts, unfolds six written-out repeats, leaves out the ten chorales of
> `tools/wir_placement_exclusions.json` (OI-405) and grades bwv226.2 as the 13th transposed edition; the analysis is
> unchanged. One value per column, all three presets: **root-agree 86.59 %, RN-agree 72.53 %, key-agree vs
> HOME/global 56.44 %, key-agree vs LOCAL 82.57 %** (variant b, 316/352 coverage); **the hard-stop class-(b)
> root-disagree duration is 1,009,320 ticks per preset** (scored duration 8,078,400). Outgoing reference:
> `tools/robust_stop/snapshot_2026-12-22_pre_oi390_wir_alignment/`.

In the second place the anchor sits inside a line of the A-8 paragraph: break the line before `**★ Ratified` and put
the new text there as its own paragraph, with a blank line before and after. (In the second place, write the paragraph whole, as in the first.) Then in each old paragraph replace the words `★ Ratified baselines — RE-BASELINED AT THE OI-178`
with `Superseded 2026-12-22 — the baselines RE-BASELINED AT THE OI-178`. Also in block (A)'s description of the committed
reference: `**4547 runs on every preset** since the OI-178 adoption` and the `2026-07-26` that follows it on the next line
become `**3103 runs on every preset** since the When in Rome alignment re-baseline 2026-12-22 (4547 under the OI-178
adoption reference of 2026-07-26)`, and `on all 326×3 covered pieces` (one line in the file) becomes `on every covered piece (316×3 since 2026-12-22)`; the two figures from the manifest. Nothing else in
the file changes.
