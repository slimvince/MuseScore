# CC instruction: run 3 of the fix plan: the When in Rome alignment repair completed under the user's seven rulings, bwv226.2's transposition, and the diagnostic readers corrected (the repair measured for ratification, not committed)

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** Every subagent runs on `model: opus`.
> **Parallel by design** (the user's rule of 2026-12-18, 22:28; rules in force §1 item 28). After the first checks and
> one landing commit, **four pieces start in one message** (act 3): W (the alignment repair, completed), T (bwv226.2's
> transposition offset), D (the diagnostic readers corrected) and E (bwv364 examined, read-only). W, T and D each work
> in **their own git worktree** and return a patch; E returns a finding. **Kept in sequence, and why:** the session
> applies D first and commits it (it must not move any a8 figure); W's "before" must be measured at W's own parent (the
> gate protocol, check 5), so W and T are measured last: T alone at W's parent (as its own change it moves no tick and falls under the
> ordinary hard stop), then W, then T on top of W.
> **What the user ruled** (the rulings log, 2026-12-22, 06:29, "yes to all recommendations" on
> `records/cowork/fix_plan/surface_run2_rulings_2026_12_22.md`, landed in act 1): (Q1) the nine chorales whose score
> writes out a repeat that the analysis marks with a repeat sign are unfolded on load; bwv244.40 and bwv348 (first and
> second endings) are left out of the graded set and listed; (Q2) bwv140.7, bwv324, bwv48.3, bwv374 and bwv62.6 are
> left out and listed (OI-405); (Q3) the three diagnostic scripts that read When in Rome through music21, and the one
> call left on the raw parse, are corrected through the shared reader; (Q4) the fitted tables' generators take the new
> placement, a declared temporary break (#23) retired at the reader unification (group 3); (Q5) the root test joins
> check 3: every chorale under 85 % is examined, bwv364 (84 %) in this run; (Q6) a missing score stops the gate, a
> changed score warns; (Q7) Part B with no objection: bwv226.2 becomes the 13th transposed edition in its own change,
> ratified with the re-baseline; the reviewers' code points; **each piece writes its expected effect before it builds
> (#17b)**; the register; a note on OI-388.
> **Nothing is re-baselined in this run, and W and T are not committed** (the protocol in block (A) of
> `docs/rules/gate_and_preset_policy.md`: a grader-placement commit passes only with its five checks AND the user's
> ratified re-baseline, the outgoing reference snapshotted first). This run builds W and T, runs the checks, measures
> the before and after table, and records both patches and their evidence under `records/cc/reports/run3_wir/`. The
> user ratifies from that table; the next run commits W and T, snapshots the outgoing reference and re-baselines (#14).
>
> **Checked before release by the writer:** the register edits were applied on a clone at `270da0620f` and all four
> register checks passed there; every code place below was read at `270da0620f`; every blob below was read on the
> computer after landing.
> **Fresh reader's check:** RECORDED, 2026-12-22: three fresh readers in turn and two corrections readers (rule 27).
> Reader 1: 7 of the first kind (R3's test arguments, a file that is not tracked, the root test's measure, OI-390's
> status wording, a8 counting left-out stems as parse failures, W and D editing the same scripts, T never measured
> alone), 8 wording; reader 2: 8 (the check script's before side, the five-column table, a coverage excuse the user
> did not rule, the root test stopping where the ruling says examine, check 4's classes, the unfolding of passages
> that do not end on a barline, the unfolding's order, the generators' call sites), 9 wording; reader 3: 6 (the
> check script absent at P, the before side being the grader before G3, ignored data in worktrees, T's runs judged
> on the old placement, the generators' search pattern, check 2's expectation), 12 wording; the corrections
> readers: 4 and then 1 of the first kind (both sides pre-G3 in R1, each run's role, the script's own location, the
> loader on a missing score, the scratch corpus root), 13 wording. All corrected.

**This instruction's path** is `records/cc/instructions/cc_instruction_fix_plan_run3_2026_12_22.md`. **The protocol**
is the bullet of block (A) that begins `A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS CHECKS` (find it with the Grep
tool). **The run 2 report** is `records/cc/reports/cc_report_fix_plan_run2_2026_12_22.md`; **run 2's repair** is
`records/cc/reports/run2_g3/G3.patch`, with its evidence beside it.

## 0. Positions

Phase 5 of 5 (the fix plan); group 1 of 5 (measurement: the alignment repair); run 3 of the fix plan; paste 1 of 1 for
this run. Pieces: 4 (W and T built, checked and measured, not committed; D committed; E a finding). Acts: 7.

## 1. Rules (they bind the session and every subagent)

1. **What may change in the repository:** act 1's files, as they are on disk, never edited; D's patch as the session
   applies it in act 4 (the files its brief names, and new tests); the report and `records/cc/reports/run3_wir/`.
   Nothing under `tools/robust_stop/`, `tools/corpus/`, `docs/`, the specifications, `STATUS.md`, `DECISIONS.md`,
   `OPEN_ITEMS.md` or `open_items/` is changed after act 1. W and T are applied in the main tree only for act 5's
   measurement and are restored before act 6. **No golden is refreshed, no reference is re-baselined, no snapshot
   folder is made.**
2. **Never stage** `tools/audit/claude_md_finer_archive.json` (modified, not yours), any untracked file this
   instruction does not name, or any path not named here. Stage each file by its own path; never `git add -A` or a
   folder.
3. **The working-tree read rule** (`docs/rules/bash_rules.md`, CLAUDE.md): read files with the Read and Grep tools;
   the shell is for `git`, tests, `python` on the scripts this run names or writes, `date` and `mkdir`. The
   repository's hook (D-253) refuses `git status`, `git diff … HEAD` and shell reads of working-tree paths: as in run
   2, use `python tools/audit/changed_paths.py` where this instruction says `git status --porcelain`, and write any
   helper (hashing, listing, comparing folders, copying) as a scratchpad script that takes paths as arguments. Every
   command that may return non-zero ends with `; echo "exit:$?"`; large output goes to a scratchpad file, read with
   the Read tool. A run that may pass ten minutes starts in the background, its output to a scratchpad file, and is
   waited for until its exit line.
4. **A search for a caller, reader or writer** uses `git grep` (the Grep tool hides the nine tracked `tools/cc_*`
   files), over `src/` and `tools/` (outside `tools/audit/`).
5. **A surprise is a STOP for its piece, not for the run** (#13): a patch that does not apply, a test that fails, an
   a8 figure that moves where this instruction says none may, or code that contradicts a premise stated here. The
   session restores the piece's files (`git checkout HEAD -- <path>` per changed path; for each new file `git rm
   --cached -q -- <path>` then `os.remove` by a scratchpad script; then `git diff --cached --name-only` and
   `changed_paths.py` show none of the piece's paths), records the piece as **held** with what it found, and goes on.
   A conflict is any output line containing `with conflicts`, or any `U` in `changed_paths.py`'s output, whatever the
   exit code. **A STOP for the run:** a first check that fails, the landing failing, or the start state's tests
   failing. **W's own stops** are the protocol's: any of its five checks not holding stops W for the user (its patch
   and evidence are recorded as act 5 step 6 says, and the report puts the failure to the user). **No third choice:**
   a chorale that W can neither place by the rules below nor finds on the ruled leave-out list is never graded the old
   way; it is a STOP for W, reported with its evidence.
6. **Subagents.** Start each with the Agent tool, `model: opus`, all four in one message. Give each only: its piece's
   name; the landing's hash; this instruction's path
   (`C:\s\MS\records\cc\instructions\cc_instruction_fix_plan_run3_2026_12_22.md`); the absolute paths of its scratch
   folder `<scratchpad>/<piece>/` and (W, T, D) its worktree `<scratchpad>/wt-<piece>/`. It reads this instruction's
   §1 and its own brief in §4 (find the heading `### <piece> —` with the Grep tool, then read to the next heading with
   the Read tool's offset and limit), and what its brief names. **Before it changes anything it writes its expected
   effect in `<scratchpad>/<piece>/prediction.md`** (#17b, ruled 06:29 Part B item 3) and does not edit that file
   afterwards. **It never writes in the main tree** (`C:\s\MS`), never commits, and returns only: its patch path (`git
   -C <worktree> add -N <each new file>` then `git -C <worktree> diff --binary <the landing> > <scratchpad>/<piece>/<piece>.patch`),
   the files the patch touches, the exact commands the session is to run in the main tree, the path of its
   prediction, any STOP, and its notes. **New tests go in new test files** wherever the target allows. **The worktrees
   hold no ignored data:** `tools/corpus/`, `tools/dcml/`, `tools/reports/` and the When in Rome clone exist only in
   the main tree; a piece may **read** them there and may run read-only Python from its worktree with explicit data
   paths into the main tree, writing only under `<scratchpad>/<piece>/`.
7. **Words.** American English. Name a function, type or field only after reading its declaration.
8. **D's commit** has the subject `tools (run 3, D): …`, is pushed at once, and the refs are checked (`git rev-parse
   HEAD` equals `git rev-parse origin/master`).

## 2. Reads and first checks

**Reads (the session, before act 1):** `CLAUDE.md` and `STATUS.md`; this instruction whole; `docs/rules/bash_rules.md`;
block (A) of `docs/rules/gate_and_preset_policy.md` (with the protocol); the run 2 report's §3 entry for G3, §4, §5
(reviewer 3) and §8; the rulings log's entry of 2026-12-22, 06:29.

**First checks, by the session, in order; any that fails is a STOP:**

0. `date -Iseconds; echo "exit:$?"` and `python --version; echo "exit:$?"`: write both in the report.
1. This file's banner records the fresh reader's check and does not read `PENDING`. The line `## 4. The pieces'
   briefs` is line 283.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `270da0620fec51c1a11fbc1d2977bddc10fa90ca`, and `git log -1 --format=%s` begins `report: run 2 of the fix plan`. Record it: **the start commit**.
3. `python tools/audit/size_cap_check.py; echo "exit:$?"` and `python tools/audit/upstream_push_disabled_check.py;
   echo "exit:$?"` each exit 0.
4. `git hash-object -w` on this instruction: write its result in the report.
5. `git hash-object` gives these blobs on disk, each in its own call:

| Path (on disk) | State | Blob |
|---|---|---|
| `open_items/OI-405.md` | new | `8a7b9fa5b952882c47b9c0c5106ea5e3d30fdf76` |
| `open_items/OI-406.md` | new | `53b7ab226467fab4e8ab55b71e99bc8e5f38cb5c` |
| `open_items/OI-407.md` | new | `ac1dbf60f2f295d65d510cbb9243ecdf6774aa70` |
| `records/cowork/fix_plan/surface_run2_rulings_2026_12_22.md` | new | `ff9d3488d8a54f844cefa716b4c4267dc2b60c8e` |
| `OPEN_ITEMS.md` | modified | `4fa36a87b21984ca032838cb8b187df20669633b` |
| `open_items/OI-184.md` | modified | `0fa04bce5ffbacd5e639c1ad1153953833dea64c` |
| `open_items/OI-388.md` | modified | `a4f7f00b8b844ff807453edff45622d533608ad5` |
| `open_items/OI-390.md` | modified | `5cfe9df550fb635fb3211048fa5a8eb5348214c6` |
| `open_items/OI-400.md` | modified | `210cf322077b23b651543ae8a55f0ec63833bb42` |
| `open_items/OI-404.md` | modified | `2d0e372b87b3f004429a4ae56ede58c4fee779a6` |
| `open_items/register_check.json` | modified | `aa291c1bcf5166779dcb65286dc443d23f3838b3` |
| `tools/audit/nongating_apparatus_rows.json` | modified | `6816ed801b4037f800526b924687096e5a45a265` |
| `records/cowork/progress.md` | modified | `6a86b5cbf969195a0be4333a62009ba636c29aef` |
| `records/cowork/rulings/cowork_rulings_log.md` | modified | `2c51901d93322b2314659363c2250a2a92431416` |

6. `git ls-files -m` lists exactly the table's `modified` paths and `tools/audit/claude_md_finer_archive.json`; `git
   ls-files -o --exclude-standard -- src/ tools/ records/cowork/ records/cc/instructions/ OPEN_ITEMS.md open_items/
   docs/rules/` lists exactly this instruction, the table's `new` paths, and the run-1 strays
   `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` and
   `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`. The register checks
   pass, each in its own call: `python tools/audit/register_lint.py; echo "exit:$?"` (exit 0, 407 row IDs); `python
   tools/audit/index_status_lint.py --check; echo "exit:$?"` (exit 0); `python tools/open_items_split_check.py >
   "<scratchpad>/oisc.txt" 2>&1; echo "exit:$?"` (exit 0, last line beginning `OVERALL PASS`; then
   `open_items/register_check.json` is still the table's blob); `python tools/audit/gen_nongating_apparatus_rows.py
   --check; echo "exit:$?"` (exit 0).
7. **The Python suite is green at the start:** run at once, each to its own scratchpad file, `python -m unittest
   discover -s tools/tests -p "test_*.py"` and `python -m unittest discover -s tools -p "test_dcml_parser.py"`, and
   `python tools/test_batch_analyze_reference_writers.py --batch-analyze ninja_build_rel/batch_analyze.exe
   --repo-root .; echo "exit:$?"` (run 2's R3 test, as run 2 ran it; `batch_analyze` is not rebuilt: no C++ changes in this run). Record each pass line and count: **the start
   lines**. Expected at `270da0620f`: `tools/tests` 184 tests, `test_dcml_parser.py` as in run 2's report, R3's test
   16 checks; any difference is written in the report (not a STOP unless a test fails).
8. **The corpus fingerprint and the a8 start figures:** with a scratchpad script and `hashlib.sha256`, hash every
   `tools/corpus/*/*.ours.json` (sorted paths) into `<scratchpad>/G0/ours_hashes_start.json`, and every
   `tools/corpus/*.xml` score into `<scratchpad>/G0/scores_start.json`. Run a8 (block (A)'s first command) with
   `--out-dir <scratchpad>/G0/a8_start`, then `python tools/robust_stop_diff.py --candidate <scratchpad>/G0/a8_start >
   <scratchpad>/G0/diff_start.txt 2>&1; echo "exit:$?"`. Record the last line; it is expected to equal run 2's start
   (PASS, key and quality split moved by 18,720 ticks); anything else is written in the report (not a STOP).

## 3. The acts, in order

### Act 1 — land the Cowork records and this instruction

Stage exactly the paths of check 5's table and this instruction; `git diff --cached --stat` shows those and no other.
Commit with the subject `record: run 2's seven rulings (2026-12-22 06:29), the register's rows OI-405 to OI-407 and
five notes, the run 2 surface, and run 3's instruction`, push, check the refs. Record **the landing**.

### Act 2 — the worktrees

For W, T and D, `git worktree add --detach "<scratchpad>/wt-<piece>" <the landing>; echo "exit:$?"`; make
`<scratchpad>/<piece>/` for all four.

### Act 3 — four pieces in one message

Start, in one message, four fresh subagents (`model: opus`), one per brief of §4, each given only rule 6's items. Act
4 takes D as soon as it returns; act 5 waits for W, T and E (and for D to be committed or held).

### Act 4 — D (the session)

0. **Its before runs:** the before commands D returned, at the current HEAD, before step 1. Every before or after
   command writes only under `<scratchpad>`; after each, `changed_paths.py`'s output is unchanged and nothing changed
   under `tools/corpus/` or `tools/reports/` (a sorted listing with sizes and modification times of both, by a
   scratchpad script with `os.walk`, taken before and after, equal).
1. `git apply --3way --check <patch>; echo "exit:$?"`, then `git apply --3way <patch>; echo "exit:$?"`. `git apply
   --numstat <patch>` and `changed_paths.py` name only the files the piece returned and its brief allows, besides the
   pre-existing path of rule 2.
2. Run D's own commands, its after runs and the two Python runs of the suite; then run a8 with `--out-dir
   <scratchpad>/D/a8` and compare that folder with `<scratchpad>/G0/a8_start` file by file (by hash). **Every a8 output
   file is identical**, else D is held.
3. Every run passes, each count equal to its start line plus D's new tests. Commit (rule 8), push, check the refs.

### Act 5 — W and T: the checks and the table (the session)

**States and runs.** Four states are measured: **P** (W's parent: HEAD once D is committed or held; its grader is the
one before G3), **T** (P with T), **W** (P with W) and **WT** (P with W and T). W's check script compares two states,
each read through its **own** loader (W's brief, item 5), so it is run four times: **R1** P→T, **R2** P→W, **R3**
P→WT, **R4** W→WT. The table's five columns are P, the after sides of R1, R2 and R3, and R4's change (T on top of W),
each change with its 95 % interval. **The scripts are always the copies W leaves in `<scratchpad>/W/`** (neither
exists at P): the dump, `python -I <scratchpad>/W/wir_placement_dump.py --tools-dir <dir> --corpus-root tools/corpus
--wir-dir tools/dcml/when_in_rome --out <file>; echo "exit:$?"`, and the check script, `python
<scratchpad>/W/wir_placement_check.py --before-tools-dir <dir> --after-tools-dir <dir> --corpus-root tools/corpus
--wir-dir tools/dcml/when_in_rome …` with each side's a8 folder, dump and hash file and `--role` (read its `--help` for the exact
arguments; it runs without `-I`, as in run 2, because it imports music21), each run into `<scratchpad>/checks_<run>/`. The tools directories: P is `<scratchpad>/wt-P/tools`; W is
`<scratchpad>/wt-W/tools` (W's worktree, left with W applied: the landing plus W, without D, whose helper does not
touch placement and moves no a8 figure, act 4 step 2); the after side of every run is
`tools`, the main tree with that state applied. Every command writes only under `<scratchpad>`. **How each run is
judged:** in R2 and R3 all five checks judge W (a check-3 failure whose cause is the placement is a STOP for W); in
R1 and R4 (T's runs: the placement is the same on both sides, and in R1 it is the old one) checks 1, 2 and 4 must
hold and no label may move, and check 3 is reported, not judged. A run's exit code is read with that rule.

1. **P:** `git worktree add --detach "<scratchpad>/wt-P" HEAD; echo "exit:$?"`. Check W's worktree: `git -C
   "<scratchpad>/wt-W" diff --binary <the landing>` written to a scratch file equals W's patch (by hash), else W is
   held. Hash the `.ours.json` files and the scores into `<scratchpad>/S_P/ours_hashes.json` and
   `<scratchpad>/S_P/scores.json` (each equal to the start's, else STOP for W and T); run a8 with `--out-dir
   <scratchpad>/S_P/a8` and the diff (no flag) into `<scratchpad>/S_P/diff.txt`; the dump with `--tools-dir tools` into
   `<scratchpad>/S_P/ticks.json`.
2. **T** (T alone): apply T (act 4 step 1); run T's test; a8 with `--out-dir <scratchpad>/S_T/a8`; `python
   tools/robust_stop_diff.py --candidate <scratchpad>/S_T/a8 > <scratchpad>/S_T/diff.txt 2>&1; echo "exit:$?"` (**no
   flag**: T moves no tick, so the ordinary hard stop judges it); the dump into `<scratchpad>/S_T/ticks.json`; the hashes
   into `<scratchpad>/S_T/ours_hashes.json`; **run R1**. Then restore T's files (rule 5's restore steps). If T's test or
   its diff fails, or R1 does not hold under its role, T is held: its column is still reported, and step 4 is skipped.
3. **W:** apply W (act 4 step 1); run the two Python runs of the suite and W's own tests (all pass, else W is held:
   skip to step 5; T's column from step 2 is still reported). a8 with `--out-dir <scratchpad>/S_W/a8`; `python
   tools/robust_stop_diff.py --candidate <scratchpad>/S_W/a8 --grader-change > <scratchpad>/S_W/diff.txt 2>&1; echo
   "exit:$?"`; the dump into `<scratchpad>/S_W/ticks.json`; the hashes into `<scratchpad>/S_W/ours_hashes.json`; **run
   R2**. The diff is expected to end `OVERALL: FAIL` with a non-zero exit, because it reports the coverage shrunk by seven scores (the same for WT's diff; the diff gives the count only, and
   the session names the seven, from a8's `wir_left_out_stems`, in the note beside the table): expected, not one
   of the protocol's checks (the commit passes on the five checks and the ratified re-baseline), and written beside
   the table.
4. **WT:** apply T on top of W (act 4 step 1); run W's and T's tests; a8 with `--out-dir <scratchpad>/S_WT/a8`; the diff
   with `--grader-change` into `<scratchpad>/S_WT/diff.txt`; the dump into `<scratchpad>/S_WT/ticks.json`; the hashes into
   `<scratchpad>/S_WT/ours_hashes.json`; **run R3 and R4** (if R4 does not hold under its role, T is held: reported, not committed in any case). (The state folders are `S_<state>`, apart from the
   pieces' own scratch folders.)
5. **The five checks of the protocol**, as each run gives them (W's brief, item 5): (1) the `.ours.json` hashes equal;
   (2) every moved label explained and classed (split bar, beat unit, pickup, repeat unfolded, left out (OI-405),
   other); in R2 and R3 also every label whose tick differs from run 2's `records/cc/reports/run2_g3/ticks_after.json`
   explained (expected: the nine chorales re-placed, which run 2 graded on the old placement, with their second-pass
   labels added; the seven left-out chorales' labels gone); (3) every placed label's tick compared with music21's
   whole-file placement, each difference explained, **and the root test** (ruled 06:29, Q5): for every graded
   chorale, the share of its labels whose root pitch class is among the notes sounding at the label's tick (run 2's
   `root_sounding` measure, on which the 85 % threshold was set); every chorale under 85 % is **examined** and named
   with its share and its cause (expected in R2: bwv226.2, the transposition, gone in R3; bwv364, with E's finding
   beside it); (4) both lists of root-failing runs and the mapping compared, every moved run listed with its cause (the
   classes of check 2, and "transposition (T)" for bwv226.2 in R1, R3 and R4), and **any other graded figure that
   moves named** (block (A)); (5) the table, with the scored and unscored durations, the seven left-out stems'
   durations (the `.ours.json` length of each, per preset), the music21 version, and a hash of every score, every When
   in Rome `analysis.txt`, the offsets file and the leave-out list each side reads.
6. **W and T are not committed** (the banner). Restore T's and W's files from the tree (rule 5's restore steps) and
   check that `changed_paths.py` shows none of their paths. Copy both patches, the four predictions, the four dumps,
   the four checks' outputs, the table, the hash files, the four `diff.txt`, E's finding, and from each a8 folder the
   summaries, the run lists and the mappings, into `records/cc/reports/run3_wir/` (by a scratchpad script with
   `shutil`). `git worktree remove --force "<scratchpad>/wt-P"`. Write in the report whether every check held, with
   every difference explained. **Do not touch `tools/robust_stop/`** (T's patch changes a file there; it is applied
   only for this act's measurement and restored).
### Act 6 — two reviewers in one message, then the worktrees removed

When acts 4 and 5 are done, start two fresh subagents (`model: opus`) in one message, each given only what it reviews,
the briefs of those pieces (§4), rule 3, and the question: **"Does each change do what its brief says, and only that?
Is its test a real check (would it fail on the code before)? Is any behavior changed that the brief does not name?
Return each point with the line it concerns, and say whether it changes what the change decides."** Reviewer 1: D's
commit; reviewer 2: W's and T's patches and their evidence in `records/cc/reports/run3_wir/`, with the protocol bullet
and the 06:29 rulings log entry. Each writes only in `<scratchpad>/V<n>/`. Their points go in the report; no commit is
changed because of them. Then `git worktree remove --force` each worktree, then `git worktree prune`.

### Act 7 — the report

Write `records/cc/reports/cc_report_fix_plan_run3_2026_12_22.md`: the first checks and the start lines; the hashes of
the start commit, the landing and D's commit; for each piece: committed, measured or held (and why), its prediction
as written before (quoted), its proof, its notes; **the table and the checks' results verbatim**; E's finding; the
reviewers' points; every slip and departure. Then **For the user**, in plain words: the before and after figures (T alone,
with W, and with W and T), what the seven left-out chorales cost in graded time, every chorale the root test examined and
why, the re-baseline to ratify (the next run commits W and T, snapshots the outgoing reference and re-baselines), a note for the commit run (once W lands, `cc_layer3_keymode_baseline.py`'s two parsers, the shared loader
and music21, will differ: fewer stems covered and extra copied regions; nothing in this run measures it), and
any open-items row whose status the run would change (proposed, not written). Commit it with the
`records/cc/reports/run3_wir/` files and nothing else (subject `report: run 3 of the fix plan`; run
`size_cap_check.py` first), push, check the refs.

### What this run does not do

It re-baselines nothing, makes no snapshot, refreshes no golden, writes no open-items status, no `STATUS.md` entry and
no decisions entry, does not regenerate the fitted tables, `count_inventory.json` or the robust-stop summary, and does
not touch the analysis's own reading of split bars (the reader unification, group 3).

## 4. The pieces' briefs

### W — the When in Rome alignment repair, completed under the 06:29 rulings (OI-390, OI-184's pickup)

**Start from run 2's repair:** apply `records/cc/reports/run2_g3/G3.patch` in the worktree (`git apply --3way`); read
the run 2 report's §3 entry for G3, §4 and reviewer 3's points (§5), and the protocol bullet. Everything G3 did stays
unless this brief changes it: bar starts read from the score `tools/corpus/<stem>.xml` named by the `.ours.json`
`"source"`; music21's beat and pickup rules; `abs_tick` set once in `load_wir_regions`; `measure_number` and `beat`
untouched; one placement for every reader; the dump, the check script, the fixture test, the music21 test; and G3's
two comment corrections in `compare_analyses.py`, adjusted to the removal of the fallback (a label without
`abs_tick` is no longer "a When-in-Rome stem with no usable score": such a stem is left out or a STOP).
**The changes, as one patch:**
1. **No old-placement fallback** (reviewer 3, P1; the 06:29 rulings): remove it. A stem is placed by the rules below,
   or is on the **leave-out list**, or is a STOP (rule 5, "no third choice"); this includes a stem found to have
   endings.
2. **Repeats unfolded on load** (Q1 (b)). In each of the nine, the When in Rome file marks the end of a repeated
   passage with `:||` inside a bar (for example `m6 … b3 I :|| b4 I`), and the score writes the passage out again. A
   **passage** runs in time from the start of the piece (the pickup, bar 0, included) or from the previous `:||`, to
   the `:||`; it need not begin or end on a barline, and its second pass begins in the score exactly where the
   `:||` stands (so the pickup is not repeated as a bar of its own; music21's unfolding gets this wrong). The rule
   applies only when (a) the score's total length equals the file's plus the passages' total length (bwv190.7 has
   two passages; bwv110.7's passage is the pickup and three beats of m1, one bar in all); (b) the score's bar
   durations match the unfolded sequence (bar starts for the second pass come from the score, split bars joined with
   the meter in force at that point of the unfolded sequence); and (c) **the written-out second pass is identical to
   the first, note for note** (the same pitches at the same offsets from the passage's start, in every part; checked
   in code, every pass and failure reported). The second pass's labels are copies of the first's at the shifted
   ticks, and **the regions are returned in time order** (`compare_analyses._dcml_time_spans` ends each span at the
   first later list entry whose start is greater, `compare_analyses.py:654-660`). First and second endings are never read by hand. **Expected to fire on exactly nine stems:**
   bwv20.7, bwv110.7, bwv112.5, bwv190.7, bwv227.1, bwv245.40, bwv277, bwv279, bwv366 (Cowork read their files on the
   computer: each has `:||` and a score longer by the passages' length). Firing on any other stem, or not on one of
   these, is a STOP for W, reported with the evidence. Lines such as `m1var1` (bwv227.1) are variant readings: keep
   whatever the parser does with them today.
3. **The leave-out list** (Q1 (b), Q2 (b)): a new tracked file `tools/wir_placement_exclusions.json` listing exactly
   bwv244.40, bwv348, bwv140.7, bwv324, bwv48.3, bwv374 and bwv62.6, each with its reason in one line and `OI-405`.
   `load_wir_regions` returns no regions for a listed stem, and `dcml_parser` itself prints, once per process at exit,
   one stderr line naming the left-out stems it was asked for (reviewer 3, P3), so every reader lists them **without
   any reader script being edited** (do not touch `cc_layer3_keymode_baseline.py`, `cc_layer4_chord_baseline.py` or
   `compare_when_in_rome.py`: piece D edits them). **a8** reads the list before loading (`a8_rebaseline_measure.py`
   around :403, after G3) and counts a listed stem as **left out**: not in `wir_covered`, not a parse failure; its
   coverage gains `wir_left_out` (the count), `wir_left_out_stems`, and `no_wir` becomes `total_files - wir_covered -
   wir_left_out` (say so in a comment). **`robust_stop_diff.py` is not changed for this:** its coverage check will
   report the shrink by the seven, which act 5 writes beside the table (excusing it would be a gate change the user
   did not rule; after the re-baseline the reference no longer counts them).
4. **A missing score stops the gate; a changed score warns** (Q6 (b)): when a stem that is not left out has no score where G3's `find_score_file` looks (the given root, then the
   default folder `tools/corpus`, so a8 on a scratch corpus root still works), `load_wir_regions` raises a dedicated
   exception naming the stem, so no reader ever grades it the old way (reviewer 3, P3); a8 lets that exception end
   the run with a non-zero exit naming the stem (not counted as a parse failure); G3's test of the old fallback is
   rewritten to expect it; a8's coverage
   records a per-stem score sha256 map, and `robust_stop_diff.py` warns, naming each stem, when a score's hash
   differs from the reference's (the reference has none until the re-baseline: then it says so once and does not
   warn), as it does today for the analysis files. No other change to `robust_stop_diff.py`.
5. **The check script** (`tools/wir_placement_check.py`) compares **two states, each through its own loader:** it
   takes `--before-tools-dir` and `--after-tools-dir` and imports `dcml_parser` and the grader for each side from
   there (in separate processes or by module reloading: your choice, stated), with each side's a8 folder, dump and
   hash file, and `--corpus-root` and `--wir-dir`, which it passes explicitly to both sides (a worktree holds no
   ignored data, so no default under a tools directory is used). **Either side may be the grader before G3** (act 5's P, and T alone: in R1 both sides are; `load_wir_regions(wir_base, stem)` with no `score_root`, no `find_score_file`, no
   `wir_placement_status`): guard by signature and attribute, as G3's dump does with `takes_score_root`, and take the
   score, root and note helpers from the script's own code, not from the before side's `dcml_parser`. **Every repository file the script reads and every grader module it imports** (`a8_rebaseline_measure`, `robust_stop_diff`, `compare_analyses`, run 1's and run 2's files) is reached through an
   argument or a side's tools directory, and the dump through an argument (it exists on neither side at P), never through the script's own location (the session runs a copy from `<scratchpad>/W/`). Each side's
   per-chorale sums come from its own loader (so the leave-out list, the unfolding and the offsets file of that side
   apply), and **each side must reproduce its own a8 summary**. Leave a copy of the script in `<scratchpad>/W/` (the
   session runs it from there: it does not exist at P), and leave W's worktree with the patch applied (act 5 reads
   it as state W). The paired
   resampling runs over the union of the two sides' stems; a stem graded on one side only enters with zero on the
   other. The checks are those of act 5 step 5. In check 3 the root test is run 2's `root_sounding` measure at the
   label's tick, unchanged, with the threshold 85 %: every chorale under it named with its share and the cause found
   (placement, transposition, analysis); and a music21 difference in an unfolded chorale is explained by computing,
   per label, music21's expected tick without unfolding (the file-numbered position) and showing it equals
   music21's. Check 4 knows the classes "left out (OI-405)" and "transposition (T)". The script takes `--role placement` (R2, R3: all five checks judge; check 2 also compares with run 2's committed
   `ticks_after.json`, not run 1's scratch file, given by an argument) or `--role same-placement` (R1, R4: checks 1, 2
   and 4 judge and no label may move; check 3 is reported, not judged), and its exit code follows the role. The script writes a Markdown table and a
   JSON file.
6. **Tests:** the guard that keeps a written-out repeat from landing early (reviewer 3, P2) gets a test that fails
   without it; the unfold rule gets a test on one of the nine (a small fixture, as G3's; all fixtures together at most
   300 KB) and a test that a stem whose second pass differs is refused; the leave-out list, the missing-score stop and
   the changed-score warning get a test each, in new test files.
7. **The declared temporary break (Q4 (b), #23):** a comment in `load_wir_regions`, and a one-line comment at the
   `load_wir_regions` call in every file under `tools/joint_estimator/` that calls it (`git grep -l load_wir_regions --
   'tools/joint_estimator/*.py'`, then only the files with a call) and in `tools/c1_reliability.py` and `tools/theta_fit.py` (the calibration maps'
   source), saying that their committed outputs were made with the old placement, do not re-derive from this code,
   and are re-derived at the reader unification (group 3, ruled 2026-12-22 00:33). No old-placement switch.
8. **Stale comments** (reviewer 3, P9): `classify_key_disagreement.py:449` ("WiR regions have no abs_tick")
   corrected (reviewer 3's other citation, `cc_round3_measure.py:16`, is not a tracked file: leave it);
   `cc_oi125_extrapolation_probe.py:80-82` noted in a comment and in your notes (its output changes).
**Leave a copy of `wir_placement_dump.py`** in `<scratchpad>/W/` that takes `--tools-dir`, `--corpus-root` and
`--wir-dir` and imports the grader from the tools directory, and still runs against the parent's grader (keep G3's guards; guard any new `dcml_parser` call), so the
session can run it on every state (act 5).
**Your prediction** (rule 6) is written before you change the patch. **Cowork's expectation, for comparison** (not
computed; directions and sizes only): against run 2's after (root 83.45, RN 69.60, hard stop 1,309,680, scored
8,402,880), root agreement rises (the nine unfolded chorales graded at their place; the seven left out include four
that were badly placed); scored duration falls by about 185,000 ticks (the seven, about 2.2 % of graded time, from
Cowork's reading of run 2's evidence); the hard-stop duration falls; the before is run 2's before (77.03,
1,817,280), since nothing graded changed since.
### T — bwv226.2 becomes the 13th transposed edition (OI-142's rule; ruled 06:29, Part B item 1)

**Read first:** `tools/robust_stop/corpus_transposition_offsets.json` whole; `classify_key_disagreement._piece_transposition`
and `TRANSPOSE_FRAC` (`classify_key_disagreement.py:138-169`); `dcml_parser.wir_transposition_offset`. **The finding**
(Cowork, from the score and the file): the When in Rome analysis of bwv226.2 is in G major, our score in B-flat major
(two flats); the root test gives 1 of 112 labels sounding as written and 111 of 112 at +3 semitones.
**The change, as one patch:** add `bwv226.2` with offset 3 to the file's `offsets`, with `verification_by_preset` for
the three presets computed by the file's own rule (`_piece_transposition` over the raw parse, as the file's
`independent_reverification` describes: modal offset, coverage fraction, aligned regions), at the landing's
placement; update the texts that say 12 (`artifact`, `independent_reverification`) to 13 and add a line saying when and on whose
ruling it was added (2026-12-22, 06:29). (`tools/robust_stop/README.md:42` and `load_wir_regions`'s docstring, `dcml_parser.py:744`, and the comment at `dcml_parser.py:674` also say 12: list
them in your notes for the commit run.) If the rule does not give offset 3 with coverage at least 0.70 on every
preset, STOP. Add a test in a new file under `tools/tests/` that `wir_transposition_offset` gives 3 for bwv226.2 and that
`_transpose_region` then shifts a G-major region's root and keys to B-flat. **Your prediction** (rule 6). Cowork's: about half a point of root agreement on the a8 chorale
figures, alone and on top of W; no other chorale moves; alone, the ordinary hard stop passes (its class-(b) duration
falls).

### D — the diagnostic readers corrected through the shared reader (Q3 (a))

**The ruling:** one reading everywhere (#6). (1) The call `cc_layer3_keymode_baseline.py:531`
(`dcml.parse_rntxt_file(wir_path)`, left on the raw parse in run 2) goes through `load_wir_regions`. (2) The three
music21 readers of When in Rome files, `cc_layer3_keymode_baseline.py:328`, `cc_layer4_chord_baseline.py:71` and
`compare_when_in_rome.py:87` (read each to find the exact call; the line numbers are at `270da0620f`), apply the
committed transposition correction through **one helper in `tools/dcml_parser.py`**, placed directly after
`wir_transposition_offset` (W's patch changes the module header, `DcmlRegion` and `load_wir_regions` onward; keep clear
of them), which takes a
stem and a music21 parse and returns it with the stem's offset applied to its roots and keys (or, if a script reads
only pitch classes, a helper returning the offset-applied pitch classes: choose by reading the three, and say why).
The music21 parse itself is not replaced: it is the second, independent source those scripts exist for. A script's
other behavior does not change. One commit. A test of the helper in a new file under `tools/tests/` (a made-up music21
stream or a small new fixture: no transposed stem's fixture exists; it fails without the correction).
**What to report per script:** whether its output is quoted in a committed record (`git grep -l <script name> --
records docs`); for each that is, and that runs in under ten minutes and can write under `<scratchpad>`, the before and
after commands and the figures that move (expected only on the 12 transposed stems). **Your prediction** (rule 6). a8
does not move (act 4 step 2 proves it).

### E — bwv364 examined (Q5 (a)), read-only

Cowork's root test on run 2's `ticks_after.json` gave bwv364 32 of 38 labels sounding at their tick (84 %), under
the new threshold of 85 %; the next lowest correct chorale is at 87.5 %. Read its score (`tools/corpus/bwv364.xml`), its When in Rome `analysis.txt` (through
`dcml_parser.find_wir_file`), and run 2's `records/cc/reports/run2_g3/ticks_after.json` rows for it, and say for each
of the six labels whose root does not sound: where it is placed, what sounds there, and whether the cause is the
placement, the analysis (a reading a musician could hold: a passing or implied root, an incomplete chord), the
transposition, or something else. Use music21 for the score if needed. **Write only under `<scratchpad>/E/`;** return
`<scratchpad>/E/bwv364.md` (one paragraph per label and a one-line verdict: "placement correct" or not). No patch.
**Your prediction** (rule 6), before you read the score.
