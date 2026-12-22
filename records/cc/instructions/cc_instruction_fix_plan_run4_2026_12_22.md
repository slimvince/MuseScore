# CC instruction: run 4 of the fix plan: the When in Rome alignment repair re-measured under the user's rulings of 11:33, with bwv226.2's correction, and the side reports corrected (the repair measured for ratification, not committed)

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** Every subagent runs on `model: opus`.
> **Parallel by design** (the user's rule of 2026-12-18, 22:28; rules in force §1 item 28). After the first checks and
> one landing commit, **two pieces start in one message** (act 3): W (run 3's repair, amended for the rulings of 11:33)
> and D (the side reports' correction, run 3's held patch plus a test). Each works in its own git worktree and returns a
> patch. After the measurement, **the examiners start in one message** (act 5 step 6), one per group of chorales under
> 85 % in the root test. T is not a piece: it is run 3's committed `records/cc/reports/run3_wir/T.patch`, applied
> unchanged. **Kept in sequence, and why:** D is applied and committed first (it must not move any a8 figure); W's
> "before" is measured at W's own parent (the gate protocol, check 5), so W and T are measured last, W first and T on
> top of it; the examiners need the measured state.
> **What the user ruled** (the rulings log, 2026-12-22, 11:33, "all as recommended" on
> `records/cowork/fix_plan/surface_run3_rulings_2026_12_22.md`, landed in act 1): (Q1, Q2) bwv245.40, bwv279 and
> bwv190.7 are left out and listed, so the leave-out list holds ten (OI-405); the note-for-note rule stays as ruled, with
> no loosening and no difference allowed by name; (Q3) W's tie rule is kept; (Q4) W's reading of a repeat sign at the
> end of a line is kept; (Q5) D's one line in `tools/compare_bach_wir.py` is allowed, with a test of the call; (Q6) the
> check script's automatic cause for a chorale under 85 % is dropped: every such chorale is listed and examined before
> the re-baseline; (Q7) this run measures W, W with T, and T on top of W; the user ratifies the new baseline from those
> figures; the run after commits W and T as separate commits with the snapshot and the re-baseline; W's two edited test
> files stay edited; check 2 compares with run 2's committed record of its placement (`run2_g3/ticks_after.json`). Earlier rulings stand (2026-12-22 06:29 and
> 00:22, the protocol in block (A) of `docs/rules/gate_and_preset_policy.md`).
> **Nothing is re-baselined in this run, and W and T are not committed.**
>
> **Checked before release by the writer:** the register edits were applied on a clone at `def1008c09` and all four
> register checks passed there; run 3's patches and evidence were read at `def1008c09`; every blob below was read on the
> computer after landing.
> **Fresh reader's check:** done 2026-12-22 by three fresh readers in turn and one corrections reader (rule 27); every
> first-kind point they raised is corrected.

**This instruction's path** is `records/cc/instructions/cc_instruction_fix_plan_run4_2026_12_22.md`. **The protocol**
is the bullet of block (A) that begins `A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS CHECKS` (find it with the Grep
tool). **The run 3 report** is `records/cc/reports/cc_report_fix_plan_run3_2026_12_22.md`; its patches and evidence are
in `records/cc/reports/run3_wir/` (`W.patch`, `T.patch`, `D_held.patch`, `review_V1_D.md`, `review_V2_W_T.md`).

## 0. Positions

Phase 5 of 5 (the fix plan); group 1 of 5 (measurement: the alignment repair); run 4 of the fix plan; paste 1 of 1 for
this run. Pieces: 2 (W measured, not committed; D committed), T applied for measurement only, and the examiners. Acts: 7.

## 1. Rules (they bind the session and every subagent)

1. **What may change in the repository:** act 1's files, as they are on disk, never edited; D's patch as the session
   applies it in act 4 (the files its brief names, and new tests); the report and `records/cc/reports/run4_wir/`.
   Nothing under `tools/robust_stop/`, `tools/corpus/`, `docs/`, the specifications, `STATUS.md`, `DECISIONS.md`,
   `OPEN_ITEMS.md` or `open_items/` is changed after act 1. W and T are applied in the main tree only for act 5's
   measurement and are restored before act 6. T is run 3's committed `records/cc/reports/run3_wir/T.patch`, applied unchanged. **No golden is refreshed, no reference is re-baselined, no snapshot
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
   --cached -q -- <path>` then `os.remove` by a scratchpad script; and any folder left empty; then `git diff --cached --name-only` and `changed_paths.py` show none of the piece's
   paths), records the piece as **held** with what it found, and goes on.
   A conflict is any output line containing `with conflicts`, or any `U` in `changed_paths.py`'s output, whatever the
   exit code. **A STOP for the run:** a first check that fails, the landing failing, or the start state's tests
   failing. **W's own stops** are the protocol's: any of its five checks not holding stops W for the user (its patch
   and evidence are recorded as act 5 step 7 says, and the report puts the failure to the user); a chorale under 85 %
   in the root test is not a stop by itself (ruled 11:33, Q6): it is examined (act 5 step 6), and only an examiner's
   finding that its labels are misplaced stops W. **No third choice:**
   a chorale that W can neither place by the rules below nor finds on the ruled leave-out list is never graded the old
   way; it is a STOP for W, reported with its evidence.
6. **Subagents.** Start each with the Agent tool, `model: opus`; act 3's two in one message, act 5's examiners in one message. Give each only: its piece's
   name; the landing's hash; this instruction's path
   (`C:\s\MS\records\cc\instructions\cc_instruction_fix_plan_run4_2026_12_22.md`); the absolute paths of its scratch
   folder `<scratchpad>/<piece>/` and (W, D) its worktree `<scratchpad>/wt-<piece>/`. It reads this instruction's
   §1 and its own brief in §4 (find the heading `### <piece> —` with the Grep tool, then read to the next heading with
   the Read tool's offset and limit), and what its brief names. **Before it changes anything it writes its expected
   effect in `<scratchpad>/<piece>/prediction.md`** (#17b, ruled 2026-12-22 06:29 Part B item 3) and does not edit that file
   afterwards (an examiner of act 5 is given what act 5 step 6 lists, writes no prediction and no patch, and returns only its
   finding file). **It never
   writes in the main tree** (`C:\s\MS`), never commits, and returns only: its patch path (`git
   -C <worktree> add -N <each new file>` then `git -C <worktree> diff --binary <the landing> > <scratchpad>/<piece>/<piece>.patch`),
   the files the patch touches, the exact commands the session is to run in the main tree, the path of its
   prediction, any STOP, and its notes. **New tests go in new test files** wherever the target allows. **The worktrees
   hold no ignored data:** `tools/corpus/`, `tools/dcml/`, `tools/reports/` and the When in Rome clone exist only in
   the main tree; a piece may **read** them there and may run read-only Python from its worktree with explicit data
   paths into the main tree, writing only under `<scratchpad>/<piece>/`.
7. **Words.** American English. Name a function, type or field only after reading its declaration.
8. **D's commit** has the subject `tools (run 4, D): …`, is pushed at once, and the refs are checked (`git rev-parse
   HEAD` equals `git rev-parse origin/master`).

## 2. Reads and first checks

**Reads (the session, before act 1):** `CLAUDE.md` and `STATUS.md`; this instruction whole; `docs/rules/bash_rules.md`;
block (A) of `docs/rules/gate_and_preset_policy.md` (with the protocol); the run 3 report's §3, §4 and §8; the rulings
log's entry of 2026-12-22, 11:33.

**First checks, by the session, in order; any that fails is a STOP:**

0. `date -Iseconds; echo "exit:$?"` and `python --version; echo "exit:$?"`: write both in the report.
1. This file's banner records the fresh reader's check and does not read `PENDING` (apart from this line). The line
   `## 4. The pieces' briefs` is line 291.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `def1008c09a33a2abce3ef904f043ef410d1a878`, and
   `git log -1 --format=%s` begins `report: run 3 of the fix plan`. Record it: **the start commit**.
3. `python tools/audit/size_cap_check.py; echo "exit:$?"` and `python tools/audit/upstream_push_disabled_check.py;
   echo "exit:$?"` each exit 0.
4. `git hash-object -w` on this instruction: write its result in the report.
5. `git hash-object` gives these blobs on disk, each in its own call:

| Path (on disk) | State | Blob |
|---|---|---|
| `records/cowork/fix_plan/surface_run3_rulings_2026_12_22.md` | new | `b49fe1982f15f8ac4f0215d3a300cd9e1a1c48fb` |
| `OPEN_ITEMS.md` | modified | `53ac68ef6d4c31b8f5389b00ce2def64c7e94ac1` |
| `open_items/OI-390.md` | modified | `9dfe9094d26aed9043aeb97597920a830caa2614` |
| `open_items/OI-405.md` | modified | `be0fec613285ed7b66fff6695bf6cd823f0e195e` |
| `records/cowork/progress.md` | modified | `97d218a7e6c4d13ec372983c4eeba62c920c0ed7` |
| `records/cowork/rulings/cowork_rulings_log.md` | modified | `9916fd599941b183034eb6c42e2a873ab836cd34` |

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
   --repo-root .; echo "exit:$?"` (run 2's writers test; `batch_analyze` is not rebuilt: no C++ changes in this run).
   Expected, as run 3's start: `tools/tests` 184 tests, `test_dcml_parser.py` 4, the writers test 16 checks. Record
   each: **the start lines**; any difference is written in the report (not a STOP unless a test fails).
8. **The corpus fingerprint and the a8 start figures:** with a scratchpad script and `hashlib.sha256`, hash every
   `tools/corpus/*/*.ours.json` (sorted paths) into `<scratchpad>/G0/ours_hashes_start.json`, and every
   `tools/corpus/*.xml` score into `<scratchpad>/G0/scores_start.json`; both equal run 3's (`records/cc/reports/run3_wir/ours_hashes_start.json`, `scores_start.json`; write your files
   with the same keys: `<preset>/<stem>.ours.json` with `/`, and score basenames), else written in the report and a
   STOP for W (the corpus changed under the measurement). Run a8 (block (A)'s first command) with `--out-dir
   <scratchpad>/G0/a8_start`, then `python tools/robust_stop_diff.py --candidate <scratchpad>/G0/a8_start >
   <scratchpad>/G0/diff_start.txt 2>&1; echo "exit:$?"`. Every a8 file whose name is in `run3_wir/a8_P/` is byte-identical to it (by hash); if not, T alone is measured again at the start of act 5 step 2, before W: apply T at P, run a8, the diff without
   the flag and the dump (`<scratchpad>/S_T/`), run **R1** (P→T, `--role same-placement`, as in run 3, with its
   intervals), restore T, and take T's column from that.

## 3. The acts, in order

### Act 1 — land the Cowork records and this instruction

Stage exactly the paths of check 5's table and this instruction; `git diff --cached --stat` shows those and no other.
Commit with the subject `record: run 3's seven rulings (2026-12-22 11:33), the register's notes on OI-390 and OI-405,
the run 3 surface, and run 4's instruction`, push, check the refs. Record **the landing**.

### Act 2 — the worktrees

For W and D, `git worktree add --detach "<scratchpad>/wt-<piece>" <the landing>; echo "exit:$?"`, and make
`<scratchpad>/<piece>/`.

### Act 3 — two pieces in one message

Start, in one message, two fresh subagents (`model: opus`), one per brief of §4 (W and D), each given only rule 6's
items. Act 4 takes D as soon as it returns; act 5 waits for W and for D to be committed or held.

### Act 4 — D (the session)

0. **Its before runs:** the before commands D returned, at the current HEAD, before step 1. Every before or after
   command writes only under `<scratchpad>`; after each, `changed_paths.py`'s output is unchanged and nothing changed
   under `tools/corpus/` or `tools/reports/` (a sorted listing with sizes and modification times of both, by a
   scratchpad script with `os.walk`, taken before and after, equal).
1. `git apply --3way --check <patch>; echo "exit:$?"`, then `git apply --3way <patch>; echo "exit:$?"`. `git apply
   --numstat <patch>` and `changed_paths.py` name only the files the piece returned and its brief allows, besides rule 2's path and the strays of first check 6.
2. Run D's own tests, its after runs (each compared with its before run: no chorale outside the 12 transposed ones moves, and `compare_when_in_rome`'s
   own run is byte-identical, else D is held) and the two Python runs of the suite; then run a8 with `--out-dir
   <scratchpad>/D/a8` and compare that folder with `<scratchpad>/G0/a8_start` file by file (by hash). **Every a8 output
   file is identical**, else D is held.
3. Every run passes, each count equal to its start line plus D's new tests. Commit (rule 8), push, check the refs.

### Act 5 — W and T: the checks, the table and the examination (the session)

**States and runs.** Three states are measured: **P** (W's parent: HEAD once D is committed or held; its grader is
the one before the repair), **W** (P with W) and **WT** (P with W and T). T alone was measured in run 3 at a P whose a8
outputs are identical (first check 8), so it is not run again (first check 8 and act 4 step 2): its figures are quoted from run 3, unless first check 8
found a difference (then step 2 first measures T alone: `S_T`, R1, restore T; T's column is R1's). W's check script
compares two states, each read through its own loader, so it is run three times: **R2** P→W, **R3** P→WT, **R4** W→WT
(the names follow run 3's). The table's four columns are P, the after sides of R2 and R3, and R4's change (T on top of
W), each change with its 95 % interval, with the T-alone column (run 3's, or R1's) beside them; if T is held, the columns that need WT are
marked not measured. **The scripts are always the
copies W leaves in `<scratchpad>/W/`** (neither exists at P): the dump, `python -I <scratchpad>/W/wir_placement_dump.py
--tools-dir <dir> --corpus-root tools/corpus --wir-dir tools/dcml/when_in_rome --out <file>; echo "exit:$?"`, and the
check script, `python <scratchpad>/W/wir_placement_check.py --before-tools-dir <dir> --after-tools-dir <dir>
--corpus-root tools/corpus --wir-dir tools/dcml/when_in_rome …` with each side's a8 folder, dump and hash file, `--role`, `--out-dir <scratchpad>/checks_<run>` and, in R2 and R3,
`--run2-ticks-after records/cc/reports/run2_g3/ticks_after.json` (read its `--help` for the exact arguments; it runs without `-I`, as in run 3, because it imports music21),
each run into `<scratchpad>/checks_<run>/`. The tools directories: P is `<scratchpad>/wt-P/tools`; W is
`<scratchpad>/wt-W/tools` (W's worktree, left with W applied: the landing plus W, without D, whose change does not
touch placement and moves no a8 figure, act 4 step 2); the after side of every run is `tools`, the main tree with that
state applied. Every command writes only under `<scratchpad>`. **How each run is judged:** in R2 and R3 (`--role placement`) checks 1 to 4 and the replica (each side reproduces its own a8 summary) judge W: check 3 judges through its music21 comparison (every difference explained), while its root test only lists every chorale under 85 % for step 6; check 5 is the table, reported; in R4 (`--role same-placement`) checks 1, 2 and 4 must hold and no label may move, and check 3 is reported, not
judged. A run's exit code is read with that rule.

1. **P:** `git worktree add --detach "<scratchpad>/wt-P" HEAD; echo "exit:$?"`. The two copies in `<scratchpad>/W/`
   are byte-identical (by hash) to `tools/wir_placement_dump.py` and `tools/wir_placement_check.py` in
   `<scratchpad>/wt-W`, else W is held (skip to step 7). Check W's worktree: `git -C
   "<scratchpad>/wt-W" diff --binary <the landing>` written to a scratch file equals W's patch (by hash), else W is held (skip to step 7). Hash the `.ours.json` files and the scores into `<scratchpad>/S_P/ours_hashes.json` and
   `<scratchpad>/S_P/scores.json` (each equal to the start's, else STOP for W); run a8 with `--out-dir
   <scratchpad>/S_P/a8` and the diff (no flag) into `<scratchpad>/S_P/diff.txt`; the dump with `--tools-dir tools`
   into `<scratchpad>/S_P/ticks.json`.
2. **W:** if first check 8 found a difference, first measure T alone as it says (`S_T`, R1, restore T). Then apply W (act 4 step 1); run the two Python runs of the suite and W's own tests (all pass, else W is held: skip to step 7, copying what exists). a8 or the dump exiting non-zero at S_W holds W the same way (skip to step 7, copying what exists); at S_WT it holds T
   (go to step 4 with R2 only). A judged check that fails in R2 does not stop the act: WT, R3, R4 and the examination still run, so the user sees all the evidence; W is then reported as not passing. a8 with `--out-dir <scratchpad>/S_W/a8`; `python tools/robust_stop_diff.py --candidate
   <scratchpad>/S_W/a8 --grader-change > <scratchpad>/S_W/diff.txt 2>&1; echo "exit:$?"`; the dump into
   `<scratchpad>/S_W/ticks.json`; the hashes into `<scratchpad>/S_W/ours_hashes.json`; **run R2**. **T's coverage on the new placement** (ruled 11:33, Part B), here at state W, before T is applied
   (with T applied the loader has already shifted bwv226.2, so the rule would find offset 0): for each preset, by a
   scratchpad script writing only under `<scratchpad>/S_W/`, `classify_key_disagreement._piece_transposition(ours,
   wir)` with `ours = compare_analyses.load_analysis(tools/corpus/<preset>/bwv226.2.ours.json)[1]` and `wir =
   dcml_parser.load_wir_regions(<the When in Rome folder>, "bwv226.2", score_root="tools/corpus")`; report the modal
   offset (expected 3), coverage and aligned regions beside T.patch's 0.792 (recorded at the old placement), for the
   commit run, which writes them into the offsets file. The diff is expected to end `OVERALL: FAIL` with a non-zero exit, because it reports the coverage shrunk by ten scores (the same
   for WT's diff; the diff gives the count only, and the session names the ten, from a8's `wir_left_out_stems`, in the
   note beside the table): expected, not one of the protocol's checks (the commit passes on the five checks and the
   ratified re-baseline).
3. **WT:** apply T (`records/cc/reports/run3_wir/T.patch`, act 4 step 1; its two files are
   `tools/robust_stop/corpus_transposition_offsets.json` and the new `tools/tests/test_wir_transposition_bwv226_2.py`)
   on top of W; run W's tests and T's test; a8
   with `--out-dir <scratchpad>/S_WT/a8`; the diff with `--grader-change` into `<scratchpad>/S_WT/diff.txt`; the dump
   into `<scratchpad>/S_WT/ticks.json`; the hashes into `<scratchpad>/S_WT/ours_hashes.json`; **run R3 and R4**. If R4 does not hold under its role, or R3 fails while R2 holds, T is held and the report shows both runs (neither
   is committed in this run in any case). 
4. **The five checks of the protocol**, as each run gives them (W's brief): (1) the `.ours.json` hashes equal; (2)
   every moved label explained and classed (split bar, beat unit, pickup, repeat unfolded, left out (OI-405), other); in
   R2 and R3 also every label whose tick differs from run 2's `records/cc/reports/run2_g3/ticks_after.json` explained
   (expected: the six unfolded chorales re-placed, which run 2 graded on the old placement, with their second-pass
   labels added; the ten left-out chorales' labels gone); (3) every placed label's tick compared with music21's
   whole-file placement, each difference explained, **and the root test**: for every graded chorale, the share of its
   labels whose root pitch class is among the notes sounding at the label's tick; **every chorale under 85 % listed**
   with its share, no cause guessed (ruled 11:33, Q6); (4) both lists of root-failing runs and the mapping compared,
   every moved run listed with its cause (the classes of check 2, and "transposition (T)" for bwv226.2 in R3 and R4),
   and any other graded figure that moves named (block (A)); (5) the table, with the scored and unscored durations, the
   ten left-out chorales' durations (the `.ours.json` length of each, per preset), the music21 version, and a hash of
   every score, every When in Rome `analysis.txt`, the offsets file and the leave-out list each side reads.
5. **The table** (the columns as above): every a8 figure with a 95 % interval (resampling
   the chorales, seed 20261222, 2,000 draws).
6. **The examination** (ruled 06:29 Q5 and 11:33 Q6): take R3's list of chorales under 85 % (R3, not R2, because
   bwv226.2's low share in R2 is the transposition that T corrects; if T is held, take R2's list, send bwv226.2 to no examiner and name its
   cause from run 3). bwv364 is already examined: quote run 3's `E_bwv364.md` if its WT rows equal run 2's (R3's, or if T is held R2's,
   comparison with run 2 shows no moved bwv364 label) and its share is 32 of 38; otherwise it gets an examiner. If
   no chorale remains, no examiner starts. Split the rest into at most 8 groups of about equal size, make `<scratchpad>/X<k>/` for each, and start one examiner
   per group, all in one message, each given only: its group; the paths of R3's `wir_placement_checks.json` and `S_WT/ticks.json` (if T is held: R2's
   and `S_W/ticks.json`) and of the When in Rome folder; this instruction's path and the heading `### X —` of §4; and its
   folder. Each returns `<scratchpad>/X<k>/findings.md`. **A chorale an examiner finds misplaced stops W** (rule 5), reported with both placements for the user to rule
   (corrected, or left out and listed); every other finding is quoted in the report.
7. **W and T are not committed** (the banner). Restore T's and W's files from the tree (rule 5's restore steps) and
   check that `changed_paths.py` shows none of their paths. Copy W's patch, its prediction, the three dumps, the three
   checks' outputs, the table, the hash files, the three `diff.txt`, the examiners' findings, T's coverage script and output, D's prediction, its per-chorale comparison and the
   session's D before and after outputs (with `compare_when_in_rome`'s byte-identity), `G0/diff_start.txt` and the
   start hash files, and, if run, `S_T/` and `checks_R1/`, and from each a8 folder the summaries, the run lists and the mappings, into
   `records/cc/reports/run4_wir/` (by a scratchpad script with
   `shutil`). `git worktree remove --force "<scratchpad>/wt-P"`. Write in the report whether every check held, with
   every difference explained. **Do not touch `tools/robust_stop/`** (T's patch changes a file there; it is applied
   only for this act's measurement and restored).

### Act 6 — two reviewers in one message, then the worktrees removed

When acts 4 and 5 are done, start two fresh subagents (`model: opus`) in one message, each given only what it reviews,
the briefs of those pieces (§4), rule 3, and the question: **"Does each change do what its brief says, and only that?
Is its test a real check (would it fail on the code before)? Is any behavior changed that the brief does not name?
Return each point with the line it concerns, and say whether it changes what the change decides."** Reviewer 1: D's
commit; reviewer 2: W's patch (and its difference from run 3's `W.patch`) and the evidence in
`records/cc/reports/run4_wir/`, with the protocol bullet and the 11:33 entry of `records/cowork/rulings/cowork_rulings_log.md`. Each writes only in
`<scratchpad>/V<n>/`. Their points go in the report; no commit is changed because of them. Then `git worktree remove
--force` each worktree, then `git worktree prune`.

### Act 7 — the report

Write `records/cc/reports/cc_report_fix_plan_run4_2026_12_22.md`: the first checks and the start lines; the hashes of
the start commit, the landing and D's commit; for each piece: committed, measured or held (and why), its prediction as
written before (quoted), its proof, its notes; **the table and the checks' results verbatim**; the examiners'
findings; the reviewers' points; every slip and departure. Then **For the user**, in plain words: the figures before,
with W, and with W and T, beside run 3's T alone; what the ten left-out chorales cost in graded time; every chorale
under 85 % and what its examiner found; **the re-baseline to ratify, including the graded set shrinking by the ten left-out chorales** (the diff's coverage
check fails on it, and only your ratification accepts it; the next run commits W and T as separate commits,
snapshots the outgoing reference and re-baselines); the notes for the commit run (the texts that still say "12
transposed", the stale hashes T makes, `gen_fold_assignment` counting a left-out chorale as a parse failure, the side
report `cc_layer3_keymode_baseline.py` covering fewer chorales once W lands); and any open-items row whose status the
run would change (proposed, not written). Commit it with the `records/cc/reports/run4_wir/` files and nothing else
(subject `report: run 4 of the fix plan`; run `size_cap_check.py` first), push, check the refs.

### What this run does not do

It re-baselines nothing, makes no snapshot, refreshes no golden, writes no open-items status, no `STATUS.md` entry and
no decisions entry, does not regenerate the fitted tables, `count_inventory.json` or the robust-stop summary, does not
touch the analysis's own reading of split bars (the reader unification, group 3), and sends nothing outside the project (the report on bwv190.7 is already filed by the user: When in Rome issue #106).

## 4. The pieces' briefs

### W — run 3's alignment repair, amended for the rulings of 11:33 (OI-390, OI-405)

**Start from run 3's repair:** apply `records/cc/reports/run3_wir/W.patch` in the worktree (`git apply --3way`); read
run 3's report §3 (W) and reviewer 2's points (`run3_wir/review_V2_W_T.md`), the protocol bullet, and the rulings log's
entries of 06:29 and 11:33. Everything run 3's W did stays, including its tie rule and its reading of a repeat sign at
the end of a line (both ruled kept, Q3 and Q4), unless this brief changes it.
**The changes, as one patch against the landing:**
1. **The leave-out list** `tools/wir_placement_exclusions.json` gains bwv245.40, bwv279 and bwv190.7 (ten in all), each
   with its reason in one line and `OI-405`: bwv245.40, "the written-out repeat's alto pickup differs (B♭4, then G4)";
   bwv279, "two bass notes of the written-out repeat are an octave lower"; bwv190.7, "the When in Rome file marks no repeat at m10, where the score repeats (A A B B C C D); reported
   upstream: When in Rome issue #106". The file's top-level `"ruled"` text gains 2026-12-22 11:33 (Q1 (a) for bwv245.40 and bwv279, Q2 (d) for
   bwv190.7); the entries keep their two fields (`reason`, `open_item`). The tests that pin the list
   follow. The unfold rule is **not** loosened and no exception file is added (Q1, Q2).
2. **The automatic cause is dropped** (Q6): `wir_placement_check.py`'s root test lists every chorale under 85 % with its share and the labels whose root does not sound (stem, measure, beat, pass,
   label, root pitch class, tick), and assigns no cause; nothing in the script stops on a cause; its docstring and
   Markdown no longer speak of a cause found. Its role rules otherwise stay as run 3 had them.
3. **Nothing else changes** in code. Copy the dump and the check script, as patched, into `<scratchpad>/W/` (run 3's
   rules: every repository file and grader module reached through an argument or a side's tools directory, never the
   script's own location; either side may be the grader before the repair), and leave the worktree with the patch
   applied (act 5 reads it as state W).
**A known worktree-only failure:** `test_metric_scripts…test_main_validates_manifest_then_runs` errors in a worktree
(the checkout gives a fixture CRLF line endings) and passes in the main tree (run 3's report, §3 D); it is not a STOP
for W or D. **Your prediction** (rule 6), written before you change the patch: the a8 figures with W against P. **Cowork's, for
comparison** [from run 3's trial, which left out exactly these ten]: root agreement 77.03 → about 86.09 %, the
hard-stop duration 1,817,280 → about 1,049,640, scored duration 8,300,640 → about 8,078,400; with T on top, root
agreement about half a point higher, bwv226.2 alone moving.

### D — the side reports corrected through the shared reader (Q5 (a); run 3's held patch)

**Start from run 3's held patch:** apply `records/cc/reports/run3_wir/D_held.patch` in the worktree (`git apply --3way`). **D's files, all allowed:** `tools/dcml_parser.py` (the helper
`wir_transposed_pc`), `tools/cc_layer3_keymode_baseline.py`, `tools/cc_layer4_chord_baseline.py`,
`tools/compare_when_in_rome.py`, `tools/compare_bach_wir.py` (the one line, now allowed), the new
`tools/tests/test_wir_transposed_pc.py`, and the new call test below; read run 3's report §3 (D) and reviewer
1's points (`run3_wir/review_V1_D.md`). **Add a test of the call** (reviewer 1, C2), in a new test file under
`tools/tests/`: `compare_bach_wir`'s use of `parse_analysis` passes the stem, so a transposed stem's roots come out
corrected; it fails if the line is reverted (show it). Nothing else changes. Run `compare_when_in_rome.py`'s own full run once more after the change, alone, and show its
output byte-identical to before (reviewer 1, B2). Return the combined patch, a per-chorale comparison of each side
report's before and after output showing that only the 12 transposed chorales move, the before and
after commands for the three side reports (D's run 3 list; each writes only under `<scratchpad>`), and your prediction
(rule 6): only the 12 transposed chorales move in each report (run 3's own figures, for example `compare_bach_wir` root
agreement 9,596 → 9,965 of 18,356), and no a8 file changes.

### X — an examiner of chorales under 85 % (read-only)

For each chorale of your group: read its score (`C:\s\MS\tools\corpus\<file>`, where `<file>` is the name
the checks file records for it under `fingerprints.scores`), its When in Rome `analysis.txt` (through
`dcml_parser.find_wir_file`), its rows in the ticks file and its entry in the checks file you were given (the
labels whose root does not sound). For each such label say where it is placed, what sounds there, and whether the
cause is **the placement** (the label is not where the analysis puts it in the score), **the analysis** (a reading a
musician could hold: a suspension, a passing or neighbor tone on the beat, an implied or incomplete chord), **a
transposition**, or something else; then one verdict per chorale, "placement correct" or "misplaced", with the
evidence. Run 3's `records/cc/reports/run3_wir/E_bwv364.md` is the model. Use music21 for the scores if needed.
**Write only under `<scratchpad>/X<k>/`;** return `findings.md`. No patch, no prediction.
