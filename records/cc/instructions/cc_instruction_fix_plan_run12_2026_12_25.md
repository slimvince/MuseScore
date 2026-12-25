# CC instruction: run 12 of the fix plan (step 1 of 12, one analysis only, first part): the chord track's notes from one source, the present analysis's own (both whole-score note collections for the chord track removed), the batch tool's default and output from the present analysis, the July fault diagnosed (OI-206) and the parked crash tried (OI-211), and a reader of notated boundary marks including the sustain pedal. The deletion of the old analysis is a later run.

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** Every subagent runs on `model: opus`.
> **Parallel by design** (the user's rule of 2026-12-18, 22:28; rules in force §1 item 28). After the first checks, one
> landing commit and act 2's baselines, **four pieces start in one message** (act 3: **W, T, D, R**). **Kept in sequence,
> and why:** C++ patches are applied one at a time in the main tree (one build folder; each commit is proved on the
> state it lands on), in the order W, T, R. W comes first because the user ordered the removal of whole-score work
> first. Three reviewers close the run.
> **Why the deletion is not in this run** (coordinator, 2026-12-25 13:00, after the user's 13:00 message): the user
> doubts that the deletion list was checked for useful mechanisms, rightly (the sustain-pedal tail had been missed). A
> separate complete reading of everything on the list is under way. The old analysis, its switch and the unused layers
> are deleted in a later run, after that result, the user's view of it, and the saving of what it finds. Nothing in
> this run deletes old-analysis code, except the chord track's second note helper call, which W replaces.
> **What the user decided, and what this run is checked against** (the rulings log
> `records/cowork/rulings/cowork_rulings_log.md`, entries of 2026-12-25 from 00:41 to 12:26 and the entry that answers
> the deletion list, all landing in act 1; the adopted plan `records/cowork/fix_plan/fix_plan_2026_12_25.md` step 1;
> the deletion list `records/cowork/fix_plan/deletion_list_step1_2026_12_25.md` with its technical inventory
> `records/cowork/fix_plan/deletion_inventory_raw_2026_12_25.md`; times are Stockholm time):
> - **The 12-step plan is adopted** (12:09, question 1 (a)). This run is its step 1: one analysis only.
> - **Parallel paths are forbidden** (09:16): *"Remember, parallell paths (where we do not know anymore how inference was
>   done and we compare two different things without knowing we are not comparing apples to apples, and we have
>   duplicated logic) has been forbidden for a very long time."* The old analysis (OI-180) is deleted in step 1's
>   second part (a later run). On 12:54 the user called the chord track's two note collections *"duplicated paths /
>   duplicated logic that should be eradicated"*: W replaces both with one source.
> - **Whole-score work is eradicated** (2026-12-22 22:27; 2026-12-24 20:08). `analyzeSectionFromRecord` still builds the
>   whole score's notes for a passage (OI-445). It goes **first** (12:09, run 11 surface Q3 item 2: no objection). The
>   chord track then overwrites those notes per stretch through `collectRegionTones` (`notationimplodebridge.cpp:642` →
>   `regiontonecollector.cpp:397-407`, the same `weightedPcView` over a whole-score note model): W removes both, so the
>   chord track has one source. The whole-score record that MuseScore's commands still request is step 2's (replaced,
>   not joined by a bounded one beside it); nothing in this run is reported as the end of whole-score work.
> - **The sustain pedal is a fact** (the user, 2026-12-25 12:59: *"I REALLY hope this is a fact that is input to inference
>   algorithms in order to decide what is actually sounding."*). R publishes pedal marks as L0/L1 S-41 and S-54 require;
>   the user's words answer the derivation's open question OQ-3 for the analysis (the pedal decides what is
>   sounding), which steps 4 to 6 build; R itself only publishes.
> - **Errors are fixed, not asked** (2026-12-24 19:51, 19:59; 2026-12-25 12:23). **A changed reading of the present
>   analysis comes to the user before it is committed.**
> - **Standing rule, 2026-12-24 20:16:** *"if you want to fix anything that is not related to abstract inference (like
>   presentation to end user in a non abstract way, or anything that is not inference at all like tuning) - stop and
>   ask."* This run changes no presentation, preference or stored setting key; any such change is **held** and reported.
>   The chord track's written notes may change through W: they are **held** and shown to the user first. The OI-206 fault is
>   presentation: D diagnoses it and fixes nothing.
> - **Commits** (12:26, (a)): runs in this plan commit and push finished, tested work directly to `master`.
> **The rule for every commit:** a commit is made only if every output of the present (joint) analysis is unchanged
> (act 2's baselines, rule 12), a8 is byte-identical, and the suite holds, except where the brief allows a change and
> shows it (none in this run). Anything else that would move an output, an a8
> figure, a chord-track note or a golden is **held** with its figures.
>
> **Checked before release by the writer:** done 2026-12-25 (Cowork): every path and line cited read at `c737f8e795`; the
> user's words of 2026-12-25 12:09 to 13:11 checked against the briefs.
> **Fresh reader's check:** done 2026-12-25, three fresh readers and two corrections readers on the earlier draft, and one fresh
> reader on this split version; every first-kind point applied.

**This instruction's path** is `records/cc/instructions/cc_instruction_fix_plan_run12_2026_12_25.md`. **Run 11's
instruction** (`records/cc/instructions/cc_instruction_fix_plan_run11_2026_12_24.md`) and **run 11's report**
(`records/cc/reports/cc_report_fix_plan_run11_2026_12_24.md`, with `records/cc/reports/run11/`) are cited below; this
run reuses, as written there and read in that file, run 11's rules 2, 3, 4, 5 (restore and a piece's own test), 7, 9, 10 and
12 (the manifest comparison), its first checks 7 and 8, and its act 2 steps 2 and 3.

## 0. Positions

Phase 5 of 5 (the fix plan); step 1 of 12 (one analysis only); run 12 of the fix plan; started by the project's own
Claude Code session (no paste). Pieces: 4 in the first wave (W, T, D, R). Acts: 9.

## 1. Rules (they bind the session and every subagent)

1. **What may change in the repository:** act 1's files, as they are on disk, never edited; each committed piece's
   patches (the files its heading in §4 names, and new test files
   as a brief says); the report and `records/cc/reports/run12/`. **Never changed:** `tools/corpus/`, `tools/dcml/`,
   `tools/reports/`, `tools/joint_estimator/`, `tools/robust_stop/`, any committed fitted table, weight, calibration
   map, split registry, fold assignment or baseline JSON, the joint analysis (`src/composing/analysis/joint/`, except
   the four files W's brief item 3 names and the two T-2 names, with every decode output unchanged), the specifications, `STATUS.md`, `OPEN_ITEMS.md`, `open_items/`, the decisions
   register, and `docs/`. **No pinned test expectation is changed** except where a
   brief names it; each such change is listed in the patch notes with the old and new expectation and why, and V2 checks
   it.
2. **Run 11's rules 2, 3, 4 and 7** apply as written in run 11's instruction §1 (staging by path; the working-tree read
   rule; `git grep` for callers; words), with `run12`, `C:/w12` and `C:/b12` in place of run 11's names.
3. **A surprise is a STOP for its patch or measurement, not for the run** (#13): a patch that does not apply, a build
   that fails, a test that fails, a file outside its list, an instrument that fails its own validation, or code that
   contradicts a premise stated here. **The restore** is run 11's rule 5 restore. It is recorded as **held** (or, for a
   measurement, **not established**) with what it found, and the session goes on. **On any STOP for the run after act
   2**, remove every worktree under `C:/w12/`, `git worktree prune`, and remove `C:/w12` and `C:/b12`. **A STOP for the
   run:** a first check that fails, the landing failing, or the start state's suite failing. **A mistake in a piece's
   own new test** is handled as run 11's rule 5 says (one corrector, two confirming reviewers, the corrected lines in the
   report).
4. **Subagents.** Start each with the Agent tool, `model: opus`; act 3's four in one message; act 8's three in one
   message. Give each only: its piece's name; the landing's hash; the base its patch is made on (the landing); this instruction's path
   (`C:\s\MS\records\cc\instructions\cc_instruction_fix_plan_run12_2026_12_25.md`); its scratch folder
   `<scratchpad>/<piece>/` and its worktree `C:/w12/<piece>` (forward slashes); W, T, R and D also their build folder
   `C:/b12/<piece>`, configured as run 10's act 5 step 1 configured `C:/b10/old` (OI-440); D also `<scratchpad>/bin/`.
   It reads this instruction's §1, its own brief in §4 (find `### <piece> —` with the Grep tool, then read to the next
   heading), and what its brief names. Before it changes or measures anything it writes
   `<scratchpad>/<piece>/prediction.md` (#17b: what it will change or measure, its premises marked verified with
   evidence or unverified, what it expects), never edited afterwards. It never writes in the main tree, never commits
   there and never pushes. **Load quota** (rule 6): W, T and R one analysis process at a time for their own proofs; D up
   to 2. It returns only: its patches `<scratchpad>/<piece>/<piece>-<n>.patch` in order (each with a one-line
   subject, its files, the items it closes, whether it is neutral, and the commands that prove it, writing nowhere but
   `<scratchpad>`), its findings files, its prediction's path, any STOP, its notes. **Its patch:** `git -C <worktree> add
   -N <each new file>` then `git -C <worktree> diff --binary <its base> > <patch>`. **Tests:** a fix that changes
   behavior gets a test in a new file that fails on the code before and passes after (a test of an API the patch adds is
   exempt from the fail-before step and is listed as such); a new test file is added to its folder's `CMakeLists.txt`.
   The worktrees hold no ignored data; a piece may **read** `tools/corpus/`, `tools/dcml/` and the When in Rome clone in
   the main tree, writing only under its scratch folder.
5. **Every commit** is pushed at once and the refs are checked (`git rev-parse HEAD` equals `git rev-parse
   origin/master`).
6. **Load:** run 11's rule 10, with L as first check 0 sets it. `run_bach_preset.py`'s reports are moved as run 11's
   rule 9 says.
7. **Whole-score work** — decoding, collecting notes, building facts, building the meter grid or bar map, searching for
   bars — **is done over the whole score only where a step of this instruction names it**: the baselines and proofs
   (the batch tool's corpus runs, the gate and a8), the suite, W's comparison runs (W's brief item 3), D's
   measurements (D's brief), and R's comparison (R's brief item 3). Each is listed in the report's §6 with its wall time. **No code this
   run commits does whole-score work on a passage request** (the guard test, W's brief item 2).
8. **What is compared** wherever this instruction says the outputs are unchanged: every `*.ours.json` byte for byte
   after CRLF→LF, and the same set of file names; `corpus_manifest.json` as run 11's rule 12 says; the snapshot goldens
   byte for byte (no golden may change in this run).
9. **The proof scheme:** each C++ patch is proved by the suite, **one** joint corpus pass (`Baroque` passed;
   irrelevant to the joint analysis, D-003), the legacy corpus pass and the legacy dump on the 20 chorales (checks that nothing
   else moved), and a8 with `robust_stop_diff.py`, each against act 2's baselines. **From T on**, the legacy corpus pass
   and the legacy dump are run with `--legacy-analysis` (the session adds the flag to its own command and to a copy of
   the dump script under `<scratchpad>`, never to the committed record). **No Jazz or Default analysis is run** (2026-12-24 20:10).
10. **No question while it runs:** anything that would need the user is **held** with its figures and goes into the
    report's §9; the run goes on with everything that does not depend on it.

## 2. Reads and first checks

**Reads (the session, before act 1):** `CLAUDE.md` and `STATUS.md`; this instruction whole; run 11's instruction §1;
`docs/rules/bash_rules.md`; block (A) of `docs/rules/gate_and_preset_policy.md`; `BUILD_AND_TEST.md`; run 11's report
§2, §3, §8 and §9; the adopted plan's step 1; the deletion list and its inventory; `open_items/OI-180.md`, `OI-206.md`,
`OI-445.md`, `OI-451.md`.

**First checks, by the session, in order; any that fails is a STOP:**

0. `date -Iseconds; echo "exit:$?"`, `python --version; echo "exit:$?"` and `echo "$NUMBER_OF_PROCESSORS"`: write all
   three in the report. **L** is `NUMBER_OF_PROCESSORS` less 2, at least 1 and at most 8.
1. This file's banner records the fresh reader's check and does not read `PENDING` (apart from this line). The line
   `## 4. The pieces' briefs` is line 293.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `c737f8e795` (full hash
   `c737f8e795fb70e63b245e4b00bd1e2b0f6a79f3`), and `git log -1 --format=%s` begins `report: run 11 of the fix plan`.
   Record it: **the start commit**.
3. `python tools/audit/size_cap_check.py; echo "exit:$?"` and `python tools/audit/upstream_push_disabled_check.py;
   echo "exit:$?"` each exit 0.
4. `git hash-object -w` on this instruction: write its result in the report.
5. `git hash-object` gives these blobs on disk, each in its own call:

| path | blob | state |
|---|---|---|
| `OPEN_ITEMS.md` | `63622edca5f40e93bf7330ad907204f8efd1c2a3` | modified |
| `open_items/OI-180.md` | `27261934976c87682d6abb808365ca155eb086bd` | modified |
| `open_items/OI-184.md` | `ed9db2683ed8e1f3ad3730b676a706df92bf0dfc` | modified |
| `open_items/OI-212.md` | `85cf1deb1624d9dfbc5cd5949004739e0380ef47` | modified |
| `open_items/OI-215.md` | `c0dc06943210efe67e1815d0719dbce8baad3d7a` | modified |
| `open_items/OI-271.md` | `513cd0bb972bbc2ab6a5017ad9d900df9bbbd11f` | modified |
| `open_items/OI-411.md` | `5c39cbc52f745a3def7e7ff227180324c115df19` | modified |
| `open_items/OI-437.md` | `32d2301900fdd0f64d18bb120fabc2f9a1bd7614` | modified |
| `open_items/OI-442.md` | `f40d800145cf8d22971803a7c51cb741a96a0801` | modified |
| `open_items/OI-443.md` | `242b617314a3121a2c0abdbc2c6b1b5556324d61` | modified |
| `open_items/OI-444.md` | `388310c68794d957acec6f1d7453a2c6f8ad2938` | modified |
| `open_items/OI-445.md` | `3944fce97f6ffe608226826067742ee05f5fc2b5` | modified |
| `open_items/register_check.json` | `039c419092721bc7c881c31f8792be55ec98716e` | modified |
| `records/cowork/progress.md` | `a6f33d37fe45bb79ecb8d9470d899730ea87d1cd` | modified |
| `records/cowork/rulings/cowork_rulings_log.md` | `5ed750f6c23bed12943c95d27bbf9618a4fe25ad` | modified |
| `tools/audit/nongating_apparatus_rows.json` | `21f3549409886315052a24208371298c551ea3f2` | modified |
| `open_items/OI-446.md` | `8b4ac0d469e2fb90d63d92682e9c1a8c51e00e24` | new |
| `open_items/OI-447.md` | `2041ae15d40ea10ba7e7ac5b25508de0f6e1f15b` | new |
| `open_items/OI-448.md` | `4f25bc63ea65d290d31401d666454391a4621ad4` | new |
| `open_items/OI-449.md` | `872fdab2850e6d6dafe51873f4b94bf0f818a59b` | new |
| `open_items/OI-450.md` | `435c741387323983124cb73d476891495cd4607c` | new |
| `open_items/OI-451.md` | `27f07e904a5773a8c98550807d7913d7d41fb6d0` | new |
| `open_items/OI-452.md` | `9a81182ddb39ae4e784e87ee00759827d5932d39` | new |
| `open_items/OI-453.md` | `09dca880d616d5e6964b8ebe8b68a53d0d4c7f1c` | new |
| `open_items/OI-454.md` | `9ebdb85f0643e9dd4ea3d689b16262a949953d0e` | new |
| `records/cowork/fix_plan/deletion_inventory_raw_2026_12_25.md` | `df1a405261fe0f340bd10046560db5b4fce47215` | new |
| `records/cowork/fix_plan/deletion_list_step1_2026_12_25.md` | `2dc59ae6b65af487a73398f859e577f9d4a7c003` | new |
| `records/cowork/fix_plan/duplicated_logic_after_step1_2026_12_25.md` | `eb24dc8a3bc85537caa2d90670857bf28a3de464` | new |
| `records/cowork/fix_plan/fix_plan_2026_12_25.md` | `ccc22eec7750ce9ae29bd1f9f8747d53e184da7f` | new |
| `records/cowork/fix_plan/fix_plan_additions_2026_12_25.md` | `950f3d33dc93eba27738e3337ae9d76a4aa495f8` | new |
| `records/cowork/fix_plan/idioms_combined_account_2026_12_25.md` | `4ffdac4dbeff9257667544dc141f9de381bc1114` | new |
| `records/cowork/fix_plan/legacy_arm_deletion_plan_2026_12_25.md` | `8259f1f69f5d1901c7830ff302e7f18319bfb8c7` | new |
| `records/cowork/fix_plan/legacy_tests_and_interim_producers_2026_12_25.md` | `af80a1f893a0ea1d3bc3eae5ea3e722e3c85d93c` | new |
| `records/cowork/fix_plan/musical_mechanisms_reread_2026_12_25.md` | `5c9cd25f131eb600b29680ba32aaa36389fb362d` | new |
| `records/cowork/fix_plan/surface_run11_rulings_2026_12_25.md` | `9a9719b38a0cf15c2f7ee1308d7ffa44f1521c16` | new |

6. `git ls-files -m` lists exactly the table's `modified` paths and `tools/audit/claude_md_finer_archive.json`; `git
   ls-files -o --exclude-standard -- src/ tools/ records/cowork/ records/cc/instructions/ OPEN_ITEMS.md open_items/
   docs/rules/` lists exactly this instruction, the table's `new` paths, and the run-1 strays
   `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` and
   `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx` (any other untracked path is listed in the report and
   left alone; a STOP only if it is under `src/` or `tools/` outside `tools/audit/`). The register checks pass, each in
   its own call: `python tools/audit/register_lint.py; echo "exit:$?"` (exit 0, 454 row IDs); `python
   tools/audit/index_status_lint.py --check; echo "exit:$?"`; `python tools/open_items_split_check.py >
   "<scratchpad>/oisc.txt" 2>&1; echo "exit:$?"` (last line beginning `OVERALL PASS`; then
   `open_items/register_check.json` is still check 5's blob); `python tools/audit/gen_nongating_apparatus_rows.py
   --check; echo "exit:$?"`.
7. **The start state is built and green:** run 11's first check 7, as written there (the four targets built; the suite
   run at most L at once; **the start lines** recorded in `<scratchpad>/G0/start_lines.md`). Any failure is a STOP.
8. **The fingerprints and the a8 start:** run 11's first check 8, as written there, into `<scratchpad>/G0/`: exit 0,
   `OVERALL: PASS`, every `runs:` line `(+0 / -0)`.

## 3. The acts, in order

### Act 1 — land the Cowork records and this instruction

Stage exactly the paths of check 5's table and this instruction; `git diff --cached --stat` shows those and no other.
Commit with the subject `record: the 12-step plan adopted (2026-12-25 12:09), the user's answers of 2026-12-25 00:41 to
12:26 and to the deletion list so far, the run 11 surface, the deletion list and its inventory, OI-446 to OI-454, and run 12's
instruction`, push, check the refs. Record **the landing**.

### Act 2 — the worktrees, the binary copy and the baselines

1. **The worktrees:** `mkdir -p C:/w12`, then for each of W, T, D and R `git worktree add --detach "C:/w12/<piece>"
   <the landing>; echo "exit:$?"`. Make `<scratchpad>/<piece>/` for each of W, T, D and R and `<scratchpad>/F/`.
2. **The start copies:** run 11's act 2 step 2, into `<scratchpad>/bin/`.
3. **The baselines:** run 11's act 2 step 3, as written there (the joint corpus pass into `<scratchpad>/F/start/joint`;
   the legacy corpus pass into `<scratchpad>/F/start_legacy`; the 20 chorales; the legacy dump twice). **Also the
   snapshot goldens:** copy `src/notation/tests/pipeline_snapshot_tests/snapshots/*.json` into
   `<scratchpad>/F/goldens_start/`. Record each wall time in `<scratchpad>/G0/act2_times.md`. Then the listing and the
   fingerprints (check 8) are unchanged.

### Act 3 — the first wave

When act 2 is complete, start, in one message, four fresh subagents (`model: opus`): **W, T, D, R**, each on the
landing, each given only rule 4's items. Meanwhile the session runs act 4 for W as soon as W returns.

### Act 4 — W, then T, then R

**For each patch**, in the main tree, one at a time, W's patches first, then T's, then R's:
1. Read the patch's diff whole. It touches only the files its piece's heading names, else it is held.
2. **A behavior test first:** if the patch adds one, run it on the code before; it must fail (or, for an API the patch
   adds, rule 4's exemption); restore (rule 3). **W's guard extension** follows W's brief item 2.
3. Rule 6 first; apply; build the targets of first check 7; the suite, each count equal to the last committed count
   plus its new tests; then rule 9's passes against act 2's baselines, else held.
4. The patch's own commands as its brief states. **W** is committed only if W's brief item 3 shows no chord-track note
   changed; otherwise it is **held**, with every changed note, into `records/cc/reports/run12/held/W/` and §9 (the
   chord track's notes go to the user first). Commit with the subject prefixed `build (run 12, W): `, `build (run 12, T): ` or
   `build (run 12, R): `, push, check the refs.

**A conflict** with a patch committed since its base: one fresh subagent gets that piece's brief, its patch and HEAD,
and remakes the patch on HEAD in a new worktree under `C:/w12/`; the remade patch is proved as new, and held only if
the remake fails.

### Act 5 — D's timings and D2 (the deletion is a later run)

After act 4, with no other process of this run running, the session runs D's timing script and starts D2, as D's brief
item 3 says.

### Act 6 — nothing (no measurement in this run beyond the pieces')

### Act 7 — nothing (the only timing in this run is D's, run by the session after act 4)

### Act 8 — three reviewers in one message, then the worktrees removed

Make `<scratchpad>/V1/`, `V2/`, `V3/`. Start three fresh subagents (`model: opus`) in one message. **V1** reviews D's
diagnosis (with D2's verdict) and R's comparison: is each premise verified, each figure quoted from a generated file,
each conclusion following from its evidence. **V2** reviews the commits (W, T, R): does each change only what it
should; does each behavior test fail on the code before; is every changed pinned test one its brief allows; is every
output unchanged where it must be; is any change to presentation, preferences or stored setting keys made (none is
allowed; the standing rule of 20:16). **V3** looks **only for a second path and for whole-score work** in what this run
touched: does the chord track get its notes from one source; does any passage request walk the whole score; does the
guard test cover W's sites; does the batch tool's output now come from the same record the app reads. **Known and not
first-kind:** the old analysis behind the switch (deleted in a later run) and the whole-score record MuseScore's
commands request (step 2); V3 lists them as known, and reports anything else. Each writes `<scratchpad>/<V>/review.md`, first-kind points apart from the rest. **A
first-kind point on a commit:** `git revert --no-edit <commit>` ; on a conflict,
`git revert --abort`, push nothing, record it; otherwise run that commit's proof (rule 9) on the result before pushing. Then
remove every worktree under `C:/w12/`, `git worktree prune`, remove `C:/w12` and `C:/b12`.

### Act 9 — the evidence and the report

Copy into `records/cc/reports/run12/`: each piece's `prediction.md` and findings files (as `<piece>_…`); W's guard
extension run on the code before and its chord-track comparison; D's diagnosis and its measurements; R's comparison;
T's comparison; `held/`; the three reviews;
`G0/diff_start.txt`, `G0/start_lines.md`, `G0/act2_times.md`. Run `python tools/audit/size_cap_check.py; echo
"exit:$?"`; stage the evidence by path.

Write `records/cc/reports/cc_report_fix_plan_run12_2026_12_25.md`: §1 the first checks and start lines (with wall
times); §2 the commits, with subjects, items closed and proofs, every changed pinned test, every deleted test (count per
file), and every held patch with its cause and figures; §3 **the whole-score note collection** (W: what changed, the
guard before and after, the chord-track comparison; what whole-score work remains outside step 1, by OI-445; it does
**not** call whole-score work removed, since MuseScore's commands still ask for the whole score until step 2); §4 **the
July fault** (D's diagnosis) and the parked crash (D's item 5); §5 **the boundary reader** (R) and the batch tool's default (T); §6 every whole-score run (rule 7); §7 the batch tool's new
default and output, and which scripts now measure the joint analysis (T), and the reviews and what was reverted; §8
departures from this instruction; §9 **for the user**, in plain words and full sentences: whether the chord track now
has one note source and what proves it; whether its written notes changed (in pedaled music too) (if W is held, the examples); the July fault's cause; the parked crash's result;
what the boundary reader publishes, the pedal included; anything held and what it needs; and the open-items lines this run would change (proposed,
not written). Stage the report, commit (`report: run 12 of the fix plan`), push, check the refs.

### What this run does not do

It does not connect MuseScore's commands to the passage reading (step 2), store answers, choose a setting, change the
gate's presets or folders (step 3), change a fitted value, refresh any golden, delete the old analysis (step 1's second part, a later run), write any
open-items row or status, or change how the joint analysis reads the score (step 4). It does not delete the interim
cadence, pivot and key-area producers (step 9), the chord-symbol and Roman-numeral writer, the progression catalogue,
the voice-leading profiles, or the two key-change thresholds the joint path reads (step 7).

## 4. The pieces' briefs

### W — the chord track's notes from one source, the present analysis's own; both whole-score note collections for the chord track removed (`src/notation/internal/notationimplodebridge.cpp` (the call at about :642 only), `src/composing/analysis/section/sectionrecordadapter.cpp`, `sectionrecordadapter.h`, `src/composing/analysis/section/sectionanalyzer.cpp`, `sectionanalyzer.h`, a new `src/composing/analysis/section/keyareagrouping.cpp` and `.h`, `src/composing/analysis/CMakeLists.txt`, `src/composing/tests/CMakeLists.txt`, `src/composing/tests/section_record_adapter_tests.cpp`, `src/composing/tests/joint_passage_guard_tests.cpp` (run 11's guard test), `src/composing/analysis/joint/jointnotationrecord.h/.cpp` and `jointnotationproducer.h/.cpp` (W's brief item 3 only), the read recorder P-0 added where W's site needs it, new tests under `src/composing/tests/`)

1. **What is whole-score today** (deletion inventory B.6; OI-445): `analyzeSectionFromRecord`
   (`sectionrecordadapter.cpp` about :310-364) builds `NoteModel::build(sc)` over the whole score (:327) and gives
   each region its tones with `weightedPcView` (:355), then calls `groupKeyAreas` (:361). Read it and its callers
   (`git grep -n analyzeSectionFromRecord`) before changing anything. **The second collection:** the chord track then
   cuts each region into shorter stretches and overwrites their tones through `collectRegionTones`
   (`notationimplodebridge.cpp` about :642 → `notationcomposingbridgehelpers.cpp:199` → `regiontonecollector.cpp:397-407`,
   `weightedPcView` over a new whole-score note model). The user (12:54) called this duplicated logic to be eradicated.
2. **The guard first** (the user's rule): extend run 11's guard test (`joint_passage_guard_tests.cpp`, with P-0's read recorder) so that it covers the adapter: a section built from a passage's record touches only what the guard's existing rule allows (its header: the span's measures, the one
   before and the one after, the measures of a tied chain sounding into them, and single lookups whose number does not
   grow with the score). It
   must **fail on the code before**; record that run. (A guard over the chord track itself belongs to step 2: today
   `populateChordTrack` always asks for the whole score, line about 1424, and the chord track lives in `mu::notation`,
   which the composing tests do not link.)
3. **The change, as the plan's step 1 item 3 says:** each region's tones come from the present analysis's own notes,
   not from a second reader. The record carries no tones today (the adapter's comment at about :325), so W may add, in
   `src/composing/analysis/joint/jointnotationrecord.h/.cpp` and `jointnotationproducer.h/.cpp` (the only joint files
   W may touch), a way for the record to hand over **the notes the decode read**, each as onset, offset, MIDI pitch,
   spelling (line of fifths) and part (from the decode's `Piece.notes` / live notes; the chord track writes MIDI pitch
   and spelling, `notationimplodebridge.cpp:1083-1116`, so pitch classes are not enough), and each stretch's tones are
   built from the notes **sounding** in it, held notes included,
   with **every decode output byte-identical** (rule 9's joint pass and a8). The adapter then builds each region's tones
   from those, and `NoteModel::build(sc)` and `weightedPcView` leave `analyzeSectionFromRecord`. **The chord track's
   shorter stretches take their tones from the same source** (the record's notes sounding in the stretch; the stretches
   are cut at chord attacks and do not line up with events, which does not matter when notes are taken by overlap), and
   on the present analysis's path the call to `collectRegionTones` at about :642 goes. **The old analysis's path**
   (`record == nullptr`) keeps the call until the deletion, unchanged; V3 lists it as known. `collectRegionTones` and `weightedPcView` themselves stay in this
   run (the old analysis still calls them) and are deleted with it later. If that cannot be done
   without changing a decode output, W is a STOP for its patch (rule 3); W does **not** fall back to a bounded second
   reader. **The comparison, by the
   session's rules, before W is proved:** on the 11 snapshot scores, the 20 chorales and at least 5 piano scores with
   sustain-pedal marks (W names them; for example from the DCML Chopin, Grieg, Schumann or Tchaikovsky folders under
   `tools/dcml/`), every region's tones and every note the chord track writes (`notationimplodebridge.cpp:1083, 1105-1116` read `region.tones`) before and after, for
   whole-score requests and for passage requests of 4 bars at 5 places per score. W compares the tones
   `analyzeSectionFromRecord` returns as well as the written notes. The old helper added a tail for notes held by the
   sustain pedal; the record's notes do not have it yet (the analysis uses the pedal from step 6), so pedaled music may
   change: W lists those changes apart, by score, bar and beat. So too, apart, the changes from two known faults of the
   decode's notes, both scheduled for step 4: the notes of an upbeat bar are dropped (`jointdecoder.cpp:103-104`,
   OI-447), and the note model's plays, visible and staff-eligible flags are ignored (`jointfactadapter.cpp:544-555`).
   Most chorales have an upbeat, so W is likely held; the lists are what the user sees.
   Equal: W is neutral. Any difference: W is **held** (act 4 step 4), with every changed note listed by score, bar and
   beat, old and new. The tones may differ in weight or order without changing a written note; the written notes decide.
4. **Move `groupKeyAreas`** (`sectionanalyzer.cpp` about :768-820, its declaration in `sectionanalyzer.h`) into the new
   `keyareagrouping.cpp/.h` unchanged, so that the later deletion can remove the old section analysis around it. Every caller includes
   the new header. No behavior changes (the key areas shown are byte-identical: the suite and the goldens).
5. `section_record_adapter_tests.cpp:208-210` (tones present) may be changed only to check the record's tones; listed.

### T — the batch tool's default becomes the joint analysis, and its output comes from the record (`tools/batch_analyze.cpp`, `tools/run_bach_preset.py`, `tools/test_batch_analyze_regressions.py`, `tools/test_batch_analyze_B1.py`, `tools/test_batch_analyze_B2_2.py`, `tools/test_batch_analyze_B5.py` and any other test T finds that runs an old mode, `src/composing/analysis/joint/jointnotationrecord.h/.cpp` for T-2 only)

1. **The plan's step 1 item 1, first:** a run of `batch_analyze` without `--joint-inference` writes the joint output,
   exactly as a run with the flag. `--joint-inference <dir>` stays accepted. The old analysis stays reachable until the
   later deletion only through a new explicit flag, `--legacy-analysis`, which selects exactly today's default path; the
   old modes and dump flags work with it as today. The tests that run old modes without the flag
   (`tools/test_batch_analyze_B1.py`, `test_batch_analyze_B2_2.py`, `test_batch_analyze_B5.py`, and any other T finds
   with `git grep`) pass `--legacy-analysis`; `run_bach_preset.py` gains the same flag and passes it through. In `run_bach_preset.py` (about :712 and :740-753) the arm
   requested without the flag becomes the joint arm, so the script's arm check does not stop a run without the flag.
   In `tools/test_batch_analyze_regressions.py`, the checks that pin the old analysis's default output (its check 3,
   which reads `region["tones"]`, a field the joint output does not write, and its check 4, the Jazz smoke test, which
   goes with Jazz, 2026-12-24 20:08) are removed; each removal is listed with what it pinned (rule 1's pinned-test
   listing).
2. **Proof:** one joint corpus pass with the flag and one without, each equal to act 2's joint baseline (rule 8; the
   manifest's `inference_arm_*` fields removed from both sides for the pass without the flag). The scripts that call
   the tool without the flag (inventory E.3) are listed in T's notes as now measuring the joint analysis.
3. **One record for the app and the tool** (duplicated logic found 2026-12-25, `records/cowork/fix_plan/duplicated_logic_after_step1_2026_12_25.md` §4):
   `writeJointInferenceJson` (`batch_analyze.cpp` about :5282-5363) works out bass role, symbol, numeral and quality
   again from the raw decode, and `runJointInference` (about :5379-5409) repeats the producer's loading and decoding.
   T makes the tool write its joint output from the record `produceNotationRecord` returns, as the app reads it. The
   record lacks five things the output writes (`measureNumber` and `beat` per segment, `noteCount` and `pitchClassSet`
   of the notes struck, the decode's completeness that drives exit code 3) and stores the raw quality where the output
   writes `jointOursQuality(...)`: T-2 may add those fields to `jointnotationrecord.h/.cpp`, with every decode output
   unchanged. A
   second patch, T-2. **Every `*.ours.json` must stay byte-identical** (rule 8); any difference: T-2 is **held** with
   every differing field listed, and the report says which side was right where it can tell.

### D — the July fault diagnosed, no fix (OI-206; measurements only; scripts under `<scratchpad>/D/`)

1. **The fault** (`open_items/OI-206.md`): after the switch of 2026-07-27, selecting anything showed no highlight, while
   the status bar showed the selection, and the space bar did not start playback. Two hypotheses are on record: (a)
   the status bar's request decodes the whole score synchronously on the screen's thread at every selection change, so
   painting and input starve; (b) an exception escapes the record's producer mid-handler. Run 1 added the record cache
   (`noteSeamRecord`), so a second click on an unchanged score is instant; the first click after an edit still decodes.
2. **Read** the selection-changed → status bar path at the landing (`git grep` for the status bar's request into
   `analyzeHarmonicContextAtTick` and for the record cache); say on which thread it runs, how many decodes one selection
   change starts, and whether anything repeats it (accessibility, repeated selection signals).
3. **Measure**, with `<scratchpad>/bin/` and the notation test executable or a scratch test target built in
   `C:/b12/D`, never committed: (i) the time of the record producer per call on the 11 snapshot scores, 3 DCML
   movements and 2 large scores (the run 11 timing scores), each three times. **D writes the timing script but does not
   time:** timings are valid only when nothing else runs (run 11's rule 10), so the session runs D's script itself after
   act 4, with no other process of this run running. Then one fresh subagent, **D2** (`model: opus`), gets D's
   findings, the timing figures and this brief, completes item 4 and writes `<scratchpad>/D/established.md`
   (established or not established, with the evidence); the report's §4 gives it; (ii) the number of producer calls one
   selection change triggers, with a counter (without the GUI: drive the selection-changed handler or the status bar's
   request from a scratch test in the notation test harness, as the existing notation interaction tests do); (iii) every exception the producer throws on the whole corpus of act 2 and
   the 23 large scores of run 9's population (iii) (run 9's report, its study section), caught and listed (the batch tool's joint path is enough for (iii)).
4. **Established** when the cause is named with evidence: (a) confirmed if the decode on the screen's thread takes
   seconds and runs at every first click after an edit, **and** D explains OI-206's own objection to (a) (the record
   says the highlight never appeared at all, not late; a slow decode alone may not explain that); (b) confirmed if an exception escapes. Say, for the cause found,
   **whether the old analysis would cure it** (it would not if the old analysis also decodes on the screen's thread, or
   if the fault lies in the record's path whatever the switch). If neither hypothesis is confirmed, D says **not
   established** and what it would take; the deletion run then waits. D fixes nothing: the fault is presentation (the
   standing rule of 20:16); a fix belongs to step 2's passage reading or comes to the user.
5. **The parked crash (OI-211), tried once** while the old analysis still exists: a scratch test in the notation test
   harness loads a score with a hidden piano part (a multi-staff test score D names, or a copy with one part hidden),
   makes the part visible, and asks for a chord-track and status-bar analysis, once with the switch on and once off
   (`useJointNotationRecord`). Record whether it crashes, with which switch, and the stack if it does. Nothing is fixed.
   If it cannot be driven without the GUI, D writes the exact steps for the user to try by hand and says so.

### R — a reader of notated boundary marks (`src/composing/analysis/notemodel/`, a new file pair R names in its prediction (not `engravingbridge/`, which step 2 empties), `src/composing/analysis/CMakeLists.txt`, `src/composing/tests/CMakeLists.txt`, new tests under `src/composing/tests/`)

1. **Why** (the ruling of 2026-12-16, 16:35; the harvest's mechanism 5, `records/cowork/audit_close_2026_12_21.md` §3):
   the old analysis's `collectMarkerTicks` (`engravingbridge/phraseboundaryview.cpp` about :98) reads fermatas, breaths
   and caesuras, double, final and repeat bar lines, and written slowing. It must be replaced before the old analysis
   goes. The joint analysis reads only each note's fermata (`NotatedNote::hasFermata`).
2. **What it publishes,** for a stated tick range (whole score only on an explicit request): every fermata (with its
   staff and the chord it sits on), every breath mark and caesura, every bar line that is not a normal one (double,
   final, start and end repeat), every tempo marking and tempo change text (including written slowing such as rit. and
   rall.), every key-signature change with its tick and staff, and **every pedal mark** with its span (start and end tick,
   staff, kind: damper or sostenuto, read from MuseScore's pedal spanners over the range with
   `spannerMap().findOverlapping`; a pedal change is two adjacent spans and is published as two). It follows S-54 of
   the L0/L1 derivation (`cowork_blind_derivation_l0_l1_2026_08_31.md` at the repository root, about :1170): *"A
   release is the notated release of the event, whatever pedal mark spans it; the pedal mark is published in the marks
   list (S-41) with its span, and every change point inside the span carries a PEDAL-HELD attribute."* So R publishes
   the span and marks each change point inside it PEDAL-HELD; it does not extend any note's release. Each item with
   its tick. It follows the L0/L1
   derivation's statements for notated evidence (S-39 to S-54: read them first in the L0/L1 derivation,
   `cowork_blind_derivation_l0_l1_2026_08_31.md`, and the input
   contract's rows beside them); where a statement and the old reader differ, the statement wins and the difference is
   listed. It reads only the measures of the range (rule 7). **Nothing in the analysis reads it in this run** (the
   adopted plan, step 4: a new fact enters the analysis only with the rebuild).
3. **The comparison:** on the 20 chorales and the 11 snapshot scores, everything `collectMarkerTicks` finds is found by
   the new reader (same tick, same kind), and every extra item it finds is listed with its kind. A mark the old reader
   found that the new one misses is a STOP for R, unless a statement excludes it (then listed with the statement).
   **The pedal:** on the piano scores W names, every damper-pedal window the old helper's `buildPedalWindowIndex`
   (`scoreharvest/metricweights.cpp:131`) builds is found by the new reader as a span with the same start and end, and
   each difference is listed with its cause.
4. **Tests:** fixtures with each kind of mark, including a key-signature change mid-score, a fermata on one staff only,
   a repeat bar line inside a bar, a pedal line with a change in it and one that starts before the range, and a range
   that starts mid-score (only marks in the range are published).

