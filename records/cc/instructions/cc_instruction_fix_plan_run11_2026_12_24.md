# CC instruction: run 11 of the fix plan: the bounded path reads only its own passage (guard test), the four errors fixed (unison order, held notes at a mid-bar start, the opening-key pull only at the real score start, the grader's Neapolitan and Italian sixth labels), a growth step of any size, and the growth settings measured on clicked notes

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** Every subagent runs on `model: opus`.
> **Parallel by design** (the user's rule of 2026-12-18, 22:28; rules in force §1 item 28). After the first checks,
> one landing commit and act 2's baselines, **four pieces start in one message** (act 3: **P, U, G, M**); when P returns
> its patch, **two more start in one message** (**O, Z**, both built on P's patch). Meanwhile the session proves P and
> runs U's whole-score reading check. **Kept in sequence, and why:** the C++ patches are applied one at a time in the
> main tree (one build folder; each commit is proved on the state it lands on), in the order P, O, Z, U: P first
> because the user ordered the removal first, O and Z after it because they change the growth loop P rewrites; U is
> independent of the other three and is committed last, after its reading check; the gate's re-baseline for G follows
> its own protocol; M's measurement needs the built stack; the timings run with nothing else running; three reviewers
> close the run.
> **What the user decided, and what this run is checked against** (the rulings log
> `records/cowork/rulings/cowork_rulings_log.md`, entry of 2026-12-24 19:11 to 20:16, which lands in act 1, with
> `records/cowork/fix_plan/surface_run10_rulings_2026_12_24.md` and
> `records/cowork/fix_plan/inventory_wholescore_and_presets_2026_12_24.md`; times are Stockholm time):
> - **Whole-score work is eradicated** (2026-12-22 22:27; 2026-12-24 20:08 *"(At least) two necessary total
>   eradications: inference on entire scores / jazz"*): no decode, note collection, fact building, meter grid, bar map
>   or bar search over the whole score unless the whole score is asked for explicitly (select all, the batch tool's
>   corpus and gate runs, a step of this instruction that names it, rule 11). Piece **P** removes it from the bounded
>   path **first**, with a guard test shown to fail on the code before at every place that walks the whole score
>   today. MuseScore's own actions follow with the held change B3 (OI-445); **nothing is reported as removed** until
>   the guard covers every caller, MuseScore's included.
> - **Errors are fixed, not asked** (19:51 *"Fixing errors - why are they brought for decision? We have decided that
>   errors should be fixed?"*; 19:59 *"Q5 unison: If it is an error do not ask, fix it."*): the unison order (U); notes
>   held into a span that starts mid-bar (P); the opening key-signature prior applied only to a passage that begins at
>   the score's start (O; D-450: *"conditions the INITIAL key state only"*); the grader reading `N`, `It` and `It/ii`
>   (G; the gate's Roman-numeral agreement 72.546 → 72.516 %, told to the user at 19:54 without objection). **A changed
>   whole-score reading comes to the user before it is committed** (as the user was told at 19:54).
> - **19:11:** growth by whole bars for now; the step can be set to **any size**, down to the smallest meaningful step,
>   each point where the set of sounding notes changes (Z; D-035).
> - **Q1a (a), 19:51:** a click starts from the notes sounding at the clicked note, then grows (P builds this into the
>   bounded path). **Q1b (a), 20:14:** the growth settings are measured on clicked single notes; the user then chooses
>   (M). **This run recommends no setting.**
> - **20:02:** reaching an end of the score never makes an answer unsure; the code's cut-off marks stay as they are.
> - **20:10, 20:11:** no testing or measuring against the Jazz or Baroque presets. The joint analysis does not read the
>   preset (D-003): every corpus pass here is **one** pass, and no Jazz or Default analysis is run. The gate is run as it
>   stands (it reads its three stored preset folders, which hold the same joint analysis); no preset figure is
>   reported as a result. This run deletes no preset, folder, column or preset test (OI-444 waits for the user).
> - **Standing rule, 20:16:** *"if you want to fix anything that is not related to abstract inference (like
>   presentation to end user in a non abstract way, or anything that is not inference at all like tuning) - stop and
>   ask."* This run changes nothing under `src/notation/`, `src/preferences/`, any QML, menu, preference page, UI text,
>   stored setting key or tuning code; a fix that would need it is **held** and reported. B3 stays held. No answers
>   are stored beyond what exists.
> - **20:16:** this run commits and pushes directly to `master`.
> **The rule for every commit:** a C++ change is committed only if every whole-score analysis output is unchanged
> (act 2's baselines, rule 12) and the suite holds; a Python or text change only if a fresh a8 is byte-identical to the
> a8 of the state it lands on, **except G-1**, whose a8 must equal run 10's measured figures and is re-baselined
> (act 5). Anything else that would move an output, an a8 figure or a golden is **held** with its figures.
>
> **Checked before release by the writer:** the register edits pass the four register checks on a clone at
> `348b9482ba`; every blob below was read on the computer after landing.
> **Fresh reader's check:** done 2026-12-24 by three fresh readers (against the user's messages; whole-score work in the code and the instruction; executability) and a corrections reader; every first-kind point corrected.

**This instruction's path** is `records/cc/instructions/cc_instruction_fix_plan_run11_2026_12_24.md`. **Run 10's
instruction** (`records/cc/instructions/cc_instruction_fix_plan_run10_2026_12_24.md`) and **run 10's report**
(`records/cc/reports/cc_report_fix_plan_run10_2026_12_24.md`, with `records/cc/reports/run10/`) are cited below.
**Run 9's populations and draw** are in run 9's scratchpad,
`C:/Users/vince/AppData/Local/Temp/claude/s/821864855154/scratchpad/S/setup/populations.json` and that folder (as
`records/cc/reports/run10/S_commands_run10.md` uses them); run 10's graders are in `records/cc/reports/run10/S_tools/`.

## 0. Positions

Phase 5 of 5 (the fix plan); the bounded-span build and group 1 of 5 (measurement); run 11 of the fix plan; started by
the project's own Claude Code session (no paste). Pieces: 6 subagent pieces in two waves (P, U, G, M; then O, Z).
Acts: 9.

## 1. Rules (they bind the session and every subagent)

1. **What may change in the repository:** act 1's files, as they are on disk, never edited; each committed piece's
   patch (the files its heading in §4 names, and new test files as its brief says); act 5's re-baseline files (the
   snapshot folder, the re-stamped reference under `tools/robust_stop/`, its README, and the figure lines of block (A)
   of `docs/rules/gate_and_preset_policy.md` that run 7's act 5 changed); the report and `records/cc/reports/run11/`.
   **Never changed after act 1:** `src/notation/`, `src/preferences/`, `src/engraving/`, any QML, UI, menu, stored
   setting key or tuning file, `src/` outside the files the pieces' headings name, `tools/corpus/`, `tools/dcml/`,
   `tools/reports/`, `tools/notation_seams/`, `tools/joint_estimator/`, `tools/robust_stop/` (except act 5), any golden
   or snapshot expectation, any committed fitted table, weight, calibration map, split registry, fold assignment or
   baseline JSON, `docs/` (except act 5's lines), the specifications, `STATUS.md`, `OPEN_ITEMS.md`, `open_items/` and
   the decisions register. **No pinned test expectation is changed, except** those a piece's brief names as pinning
   the very behavior it fixes or extends (P's brief item 6, O's item 3, Z's item 4); each such change is listed in the
   patch notes with the old and new expectation and why, and V2 checks it. A fix that would need anything else on this
   list is `held` and says why. **No preset, preset folder, preset column or preset test is deleted.**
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
   --name-only` and `changed_paths.py` show none of its paths; for a C++ patch, rebuild the targets of first check 7 and
   confirm the suite's lines equal the last committed ones. It is recorded as **held** (or, for a measurement, as
   **not established**) with what it found, and the session goes on. A conflict is any output line containing `with
   conflicts`, or any record of `changed_paths.py`'s output whose two-character status code contains `U`. **On any
   STOP for the run after act 2**, remove every worktree under `C:/w11/`, `git worktree prune`, and remove `C:/w11` and
   `C:/b11`. **A STOP for the run:** a first check that fails, the landing failing, or the start state's suite
   failing. **A mistake in a piece's own new test:** when a patch's only failure is in a test file the patch itself
   adds, and reading shows the mistake is in the test, not in the code it tests, one fresh subagent (`model: opus`)
   gets the brief, the patch, the failure and HEAD and corrects only that test file; the corrected test must still
   fail on the code before and pass after; two fresh reviewers (`model: opus`, in one message) each confirm in writing
   that the failure was the test's and that the correction weakens no check, before the commit; the report shows the
   corrected lines. Any other failing test is held as above.
6. **Subagents.** Start each with the Agent tool, `model: opus`; act 3's first four in one message, O and Z in one
   message; act 8's three in one message. Give each only: its piece's name; the landing's hash; the base its patch is
   made on (the landing, or for O and Z the landing plus P's patch, applied in their worktree as a local commit, whose
   hash is given); this instruction's path
   (`C:\s\MS\records\cc\instructions\cc_instruction_fix_plan_run11_2026_12_24.md`); the absolute paths of its scratch
   folder `<scratchpad>/<piece>/` and its worktree `C:/w11/<piece>` (forward slashes everywhere); **P, U, O and Z**
   also their own build folder `C:/b11/<piece>`; **P** also `C:/w11/Pu` and `C:/b11/Pu` (P's brief item 4); **M** also `<scratchpad>/bin/`; reviewers get what their act names. It
   reads this instruction's §1, its own brief in §4 (find the heading `### <piece> —` with the Grep tool, then read to
   the next heading with the Read tool's offset and limit), and what its brief names.
   - **Before it changes or measures anything** it writes `<scratchpad>/<piece>/prediction.md` (#17b): what it will
     change or measure, its premises (each marked verified, with the evidence, or unverified), and what it expects to
     find, with figures where it can; it does not edit that file afterwards.
   - **It never writes in the main tree** (`C:\s\MS`), never commits there and never pushes. **P, U, O and Z build only
     in their own build folder** `C:/b11/<piece>`, configured as run 10's act 5 step 1 configured `C:/b10/old`
     (OI-440). **Its load quota** (rule 10): G runs no analysis process; P, U, O and Z one at a time for their own
     proofs; M up to the share act 6 gives it, and before act 6 one process for its establishment. **Priority:** the
     session's suites and proofs come first. It never runs `ninja_build_rel`'s executables. Every command uses
     absolute paths or `git -C`; a background shell first changes to the piece's scratch folder. Python tests run in a
     worktree get `--repo-root C:/s/MS` where they read the corpus.
   - **It returns only:** its patches `<scratchpad>/<piece>/<piece>-<n>.patch`, in order, each with a one-line
     subject, the files it touches, the items it closes, whether it is neutral, and the commands that prove it (each
     writes nowhere but `<scratchpad>`); its findings files; the path of its prediction; any STOP; its notes.
   - **Its patch:** `git -C <worktree> add -N <each new file>` then `git -C <worktree> diff --binary <its base> >
     <patch>`.
   - **Tests:** a fix that changes behavior gets a test in a new file and says what the test gives on the code before
     (it must fail there) and after. A test of an API the patch itself adds cannot compile on the code before; it is
     exempt from the fail-before step, and the report lists it as such, **except P's guard test** (P's brief item 5).
     A new test file is added to its folder's `CMakeLists.txt`, which is then among the piece's files.
   - **The worktrees hold no ignored data** (`tools/corpus/`, `tools/dcml/`, `tools/reports/`, the When in Rome
     clone): a piece may **read** them in the main tree, writing only under `<scratchpad>/<piece>/`.
7. **Words.** American English. Name a function, type or field only after reading its declaration.
8. **Every commit** is pushed at once, and the refs are checked (`git rev-parse HEAD` equals `git rev-parse
   origin/master`), except where act 4 or act 5 keeps a commit local until its proof is complete.
9. **`run_bach_preset.py` writes a report into `tools/reports/`** on every run. After each run of it, by the session
   or a piece, a scratchpad script moves every `tools/reports/bach_*.json` not in the start listing into the run's own
   scratch folder, before any listing is compared; the report says how many were moved.
10. **Load:** at most **L** analysis processes run at once across the whole session, counting every
    `batch_analyze.exe` and test executable, the pieces' quotas (rule 6) included; `run_bach_preset.py` is run with
    `PYTHON_CPU_COUNT` set to the processes it may use. With L = 1, the pieces' processes wait for the session's.
    Before each build in `ninja_build_rel`, no process from `ninja_build_rel` is alive (PowerShell `Get-Process |
    Where-Object Path -like '*ninja_build_rel*'`). A timing is valid only when nothing else runs; every other figure
    records the load it ran under.
11. **Whole-score work** — decoding, collecting notes, building facts, building the meter grid or bar map, searching
    for bars — **is done over the whole score only where a step of this instruction names it explicitly**: the
    baselines and proofs (the batch tool's corpus runs, the legacy dump, the gate and a8), the suite, P's parity runs
    (whole-score facts by HEAD's construction on 30 pieces, P's brief item 4), U's whole-score reading check (U's brief
    item 3), M's click draw (reading each piece's note onsets once), M's whole-score reference decodes and its
    establishment, and act 7's whole-score timing runs. O measures with the product mode only. The span-study tool's
    **growth mode** (run 9's study, which decodes the whole score for reference) is not run. Every such run is
    listed in the report's §6 with its wall time. **No code this run commits does whole-score work on a passage
    request** (P's guard test).
12. **What is compared** wherever this instruction says the outputs are unchanged: every `*.ours.json` (and
    `*.music21.json`, if written) byte for byte after CRLF→LF, and the same set of file names; `corpus_manifest.json`
    after removing its `timestamp`, `git_hash`, `batch_analyze` (exe) and `joint_inference_dir` fields; against the
    committed `tools/corpus/baroque/` manifest, also without its `inference_arm_*` fields; the **legacy dump outputs**
    (`python records/cc/reports/run9/R_legacy_dump.py --exe <the build's batch_analyze.exe> --out-dir <folder>
    --processes L --sample <scratchpad>/F/sample20.txt --corpus-dir <scratchpad>/F/sample20_corpus --repo-root C:/s/MS`) as run 9's R compared them (`records/cc/reports/run9/R_compare_dumps.py`);
    every `--span-study` output after removing every field whose name ends in `Ms`; everything else strictly.
13. **The proof scheme** (20:10): each C++ patch is proved by the suite, **one** joint corpus pass (the batch tool
    requires a preset name; `Baroque` is passed and is irrelevant to the joint analysis, D-003), the legacy corpus pass
    and the legacy dump command on the 20 chorales (the legacy analysis reads the preset; these two are kept **only**
    as checks that its outputs are unchanged, with the one fixed setting `Baroque`, and report no figure), and a8 with
    `robust_stop_diff.py` (the gate as it stands), each against act 2's baselines. **No Jazz or Default analysis is
    run.** The suite runs whole and unchanged as a regression check; no preset figure from it is reported. Python and
    text patches are proved by the suite and a8 only.
14. **Figures, not choices.** No piece and no part of the report recommends a growth setting or chooses between
    alternatives; the report gives the figures and their intervals, and the user chooses (Q1b (a)).
15. **No question while it runs:** anything that would need the user is **held** with its figures and goes into the
    report's §9; the run goes on with everything that does not depend on it.
16. **Cut-off:** M's runs have a budget of 8 hours of wall time; past it, what is done is reported and the rest is
    **not established**. Act 7 waits for act 6 only within that budget. **`--k` is never below 1.**

## 2. Reads and first checks

**Reads (the session, before act 1):** `CLAUDE.md` and `STATUS.md`; this instruction whole;
`docs/rules/bash_rules.md`; block (A) of `docs/rules/gate_and_preset_policy.md`; `BUILD_AND_TEST.md`; run 10's report
§2 to §4, §8 and §9; `records/cc/reports/run10/held/B1-2.md`, `held/G-1.md`; `cowork_bounded_context_design.md` §2 to
§4; `records/cowork/fix_plan/inventory_wholescore_and_presets_2026_12_24.md` Part 1; `open_items/OI-212.md`,
`OI-442.md`, `OI-443.md`, `OI-445.md`.

**First checks, by the session, in order; any that fails is a STOP:**

0. `date -Iseconds; echo "exit:$?"`, `python --version; echo "exit:$?"` and `echo "$NUMBER_OF_PROCESSORS"`: write all
   three in the report. **L** (the load) is `NUMBER_OF_PROCESSORS` less 2, at least 1 and at most 8.
1. This file's banner records the fresh reader's check and does not read `PENDING` (apart from this line); the banner's
   check line is one line. The line `## 4. The pieces' briefs` is line 420.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `348b9482ba` (full hash
   `348b9482ba286bd8857c58c1582545b7537358ba`), and `git log -1 --format=%s` begins `report: run 10 of the fix plan`.
   Record it: **the start commit**.
3. `python tools/audit/size_cap_check.py; echo "exit:$?"` and `python tools/audit/upstream_push_disabled_check.py;
   echo "exit:$?"` each exit 0.
4. `git hash-object -w` on this instruction: write its result in the report.
5. `git hash-object` gives these blobs on disk, each in its own call:

| path | state | blob |
|---|---|---|
| `OPEN_ITEMS.md` | modified | `260dea66970b4b5ebb1808601d06195e846874bc` |
| `open_items/OI-210.md` | modified | `b61954a727fb0bc599699fcee8aca88096f85cd7` |
| `open_items/OI-212.md` | modified | `aa1667a5523f85bdfb103c93554d6c63d0d76960` |
| `open_items/OI-442.md` | modified | `e7f9befdfdbfe7461d07b355381b431b8e0af243` |
| `open_items/OI-94.md` | modified | `d1d2eb1a958b4a3367d3756af0efce9934cb7eb1` |
| `open_items/register_check.json` | modified | `98e98f8ce0e2c983be66ae1588d38fc852f912a0` |
| `records/cowork/progress.md` | modified | `add8d3c522d56566011743f0d42779ac49148c27` |
| `records/cowork/rulings/cowork_rulings_log.md` | modified | `b867bd40a27bedec2cd774dfa88810ce335b2996` |
| `tools/audit/nongating_apparatus_rows.json` | modified | `f602e577af40844a3b968f5622f176e3b3949e7a` |
| `open_items/OI-443.md` | new | `e00fd90a0eee02b73185e6891b570672adcbc49a` |
| `open_items/OI-444.md` | new | `66ece803c012ba4da877cd4255bc0bdd16d91498` |
| `open_items/OI-445.md` | new | `8ad4928416476e03e10b7c7a5655dcf163039a85` |
| `records/cowork/fix_plan/inventory_wholescore_and_presets_2026_12_24.md` | new | `df71cc63cb8caee3f1b1cb3d4408e47b1f271d2f` |
| `records/cowork/fix_plan/surface_run10_rulings_2026_12_24.md` | new | `7e1141bf86faa0a61d36832c73d1f11597ee2b95` |

6. `git ls-files -m` lists exactly the table's `modified` paths and `tools/audit/claude_md_finer_archive.json`; `git
   ls-files -o --exclude-standard -- src/ tools/ records/cowork/ records/cc/instructions/ OPEN_ITEMS.md open_items/
   docs/rules/` lists exactly this instruction, the table's `new` paths, and the run-1 strays
   `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` and
   `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx` (any other
   untracked path under those folders is listed in the report and left alone; it is a STOP only if it is under `src/`
   or `tools/` outside `tools/audit/`). The register checks pass, each in its own call: `python
   tools/audit/register_lint.py; echo "exit:$?"` (exit 0, 445 row IDs); `python tools/audit/index_status_lint.py
   --check; echo "exit:$?"`; `python tools/open_items_split_check.py > "<scratchpad>/oisc.txt" 2>&1; echo "exit:$?"`
   (last line beginning `OVERALL PASS`; then `open_items/register_check.json` is still check 5's blob); `python
   tools/audit/gen_nongating_apparatus_rows.py --check; echo "exit:$?"`.
7. **The start state is built and green:** build `composing_tests`, `notation_tests`, `pipeline_snapshot_tests` and
   `batch_analyze` as `BUILD_AND_TEST.md` says (Git Bash, a scratch `.bat` that calls `vcvars64.bat` then `ninja` on
   the targets; background, waited for). Then run, at most L at once, each in the background to its own scratchpad
   file: `composing_tests.exe`; `notation_tests.exe`; `pipeline_snapshot_tests.exe` as L shards
   (`GTEST_TOTAL_SHARDS=L GTEST_SHARD_INDEX=i`, each with `--gtest_print_time=1`); every `tools/test_batch_analyze_*.py`
   at HEAD, each with `--batch-analyze ninja_build_rel/batch_analyze.exe --repo-root .`; `python -m unittest discover
   -s tools/tests -p "test_*.py"`; `python -m unittest discover -s tools -p "test_dcml_parser.py"`. Record each pass
   line, with its count, and each wall time into `<scratchpad>/G0/start_lines.md`: **the start lines** (these runs are
   **the suite**). Any failure is a STOP.
8. **The fingerprints and the a8 start:** hash every `tools/corpus/baroque/*.ours.json` into
   `<scratchpad>/G0/ours_hashes_start.json`; list (relative path, size, modification time) every file under
   `tools/corpus/`, `tools/dcml/` and `tools/reports/` into `<scratchpad>/G0/ignored_listing_start.json`. Run a8
   (block (A)'s first command) with `--out-dir <scratchpad>/G0/a8_start`, then `python tools/robust_stop_diff.py
   --candidate <scratchpad>/G0/a8_start > <scratchpad>/G0/diff_start.txt 2>&1; echo "exit:$?"`: exit 0, `OVERALL:
   PASS`, and every `runs:` line ends `(+0 / -0)`.
9. **The stored-folder premise (D-003), read only:** every `tools/corpus/baroque/*.ours.json` equals its
   `tools/corpus/jazz/` and `tools/corpus/default/` namesakes once the top-level `"preset"` key is removed, into
   `<scratchpad>/G0/presets_check.txt` (as run 10's first check 7). No Jazz or Default analysis is run; the gate reads
   these stored folders. A difference is not a STOP but a finding in §2, and the gate's figures are then reported with
   it.

## 3. The acts, in order

### Act 1 — land the Cowork records and this instruction

Stage exactly the paths of check 5's table and this instruction; `git diff --cached --stat` shows those and no other.
Commit with the subject `record: the user's answers of 2026-12-24 19:11 to 20:16 (growth by bars with any step size;
a click starts from its sounding notes; errors fixed, not asked; whole-score work and Jazz eradicated; work by idiom;
clicks measured first; ask before any change outside the abstract inference), the fact-checked surface, the inventory,
OI-443 to OI-445, and run 11's instruction`, push, check the refs. Record **the landing**.

### Act 2 — the worktrees, the binary copy and the baselines

1. **The worktrees:** `mkdir -p C:/w11`, then for each of P, Pu, U, G and M `git worktree add --detach
   "C:/w11/<piece>" <the landing>; echo "exit:$?"`. Make `<scratchpad>/<piece>/` for each of P, U, G, M, O, Z and `<scratchpad>/F/`.
2. **The start copies:** copy `ninja_build_rel/batch_analyze.exe`, `composing_tests.exe`, `notation_tests.exe`,
   `pipeline_snapshot_tests.exe` and every DLL beside them to `<scratchpad>/bin/`; `"<scratchpad>/bin/batch_analyze.exe"
   --help > "<scratchpad>/bin/help.txt" 2>&1; echo "exit:$?"` exits 0, else STOP.
3. **The baselines,** with `<scratchpad>/bin/batch_analyze.exe` and `PYTHON_CPU_COUNT=L`: the joint corpus pass
   (`python tools/run_bach_preset.py --preset Baroque --batch-analyze <scratchpad>/bin/batch_analyze.exe --output-dir
   <scratchpad>/F/start/joint --joint-inference C:/s/MS/tools/joint_estimator`) compared with `tools/corpus/baroque/`
   (rule 12; a difference is a finding, not a STOP); the legacy corpus pass (the same without `--joint-inference`)
   into `<scratchpad>/F/start_legacy`. **The 20 chorales:** the list in `records/cc/reports/run7/
   act2_baseline_summary.md` into `<scratchpad>/F/sample20.txt`, the scores copied into
   `<scratchpad>/F/sample20_corpus/`. **The legacy dump baseline:** `records/cc/reports/run9/R_legacy_dump.py` with
   `<scratchpad>/bin/` twice, identical (rule 12), the first being the baseline. Record each wall time in
   `<scratchpad>/G0/act2_times.md`. Then the listing and the fingerprints (check 8) are unchanged.

### Act 3 — the first wave, then the second

1. **The first wave**, when act 2 is complete: start, in one message, four fresh subagents (`model: opus`): **P, U, G,
   M**, each on the landing, each given only rule 6's items.
2. **The second wave**, when P has returned its patches: apply them in fresh worktrees `C:/w11/O` and `C:/w11/Z` (made
   from the landing) as one local commit each (`git -C <worktree> apply --index`, then `git -C <worktree> commit -q -m
   "P (run 11, local base)"`); start, in one message, **O** and **Z**, each given that commit's hash as its base. If P
   is held as a whole, O and Z are made on the landing instead, and the report says so.
3. Meanwhile the session runs act 4 for P and U's reading check (U's brief item 3) as soon as U returns U-1.

### Act 4 — the C++ commits, P, O, Z, then U

**For each patch**, in the main tree, one at a time, in the order P-0, P-1 …, O-1 …, Z-1 …, U-1:
1. Read the patch's diff whole; it touches only the files its piece's heading names, else held; a P patch that
   touches the two sort calls of U's brief item 1 is held.
2. **A behavior test first:** if the patch adds one, run it on the code before; it must fail (or, for an API the patch
   adds, rule 6's exemption); restore (rule 5). **P's guard test** follows P's brief item 5.
3. Rule 10 first; apply; build the targets of first check 7; the suite, each count equal to the last committed count
   plus its new tests (less any pinned test the brief allows it to change, listed); then rule 13's passes against act
   2's baselines, else held.
4. The patch's own commands (its parity and proofs as its brief states). Commit with the subject prefixed `build (run
   11, P): `, `fix (run 11, O): `, `build (run 11, Z): ` or `fix (run 11, U): `, push, check the refs (rule 8).
5. **U-1** is committed only when U's reading check shows every score checked and no whole-score reading changed. **If
   any reading changed, or any score could not be checked** (a cap, a crash), U-1 is **held**: its patch, its test and
   the changed readings go into `records/cc/reports/run11/held/U/` and §9 (a changed whole-score reading comes to the
   user first). P, O and Z do not depend on U.

**A conflict** with a patch committed since its base: one fresh subagent gets that piece's brief, its patch and HEAD,
and remakes the patch on HEAD in a new worktree under `C:/w11/`; the remade patch is proved as new, and held only if
the remake fails. **A piece held for its own reason:** the pieces after it are remade without it where their briefs
allow, else held with it; the report says which.

**The build M measures on:** when act 4 is done, if P, O and Z are committed, copy `ninja_build_rel/batch_analyze.exe`
and every DLL beside it to `<scratchpad>/binM/`. If any of P, O, Z is held, or U-1 is held, make a worktree
`C:/w11/stack` at HEAD, apply the held patches of P, O, Z and U-1 in that order as local commits, build
`batch_analyze` in `C:/b11/stack` (configured as rule 6 says) and copy it to `<scratchpad>/binM/`; M's figures are then
marked as measured on held code, with the list. `"<scratchpad>/binM/batch_analyze.exe" --help` exits 0.

### Act 5 — G-1 and the gate's re-baseline

The gate's re-baseline follows its protocol (block (A) of `docs/rules/gate_and_preset_policy.md`; the analysis is
unchanged and every moved label is explained). **The user's yes:** at 19:51 the user answered the grader question
*"Q6: your suggestion says "Correct how...". Fixing errors - why are they brought for decision? We have decided that
errors should be fixed?"*, and at 19:54 was told *"Q6: agreed, errors get fixed. It isn't a question. The gate's
Roman-numeral agreement will go from 72.546 to 72.516 %, because the grading becomes more correct."*, without
objection (the rulings log entry of 19:11 to 20:16, item 2).
1. Apply G-1 (G's patch); the suite; a8 with `--out-dir <scratchpad>/G/a8_G1`. **Its figures must equal run 10's**
   (`records/cc/reports/run10/held/G-1.md`, from `G_g1_findings.md`: Roman numerals 5,858,160 of 8,078,400, exact
   4,319,760, partial 1,538,400, key_disagree 1,047,960, quality_disagree 90,720), and the root agreement, the two key
   agreement columns, the hard-stop duration and the runs must not move (`robust_stop_diff.py` against the current
   reference: `OVERALL: PASS`, as run 10's `G_diff_G1.txt`); otherwise G-1 is held. Commit G-1 **locally**
   (`fix (run 11, G): the grader reads the Neapolitan N and the Italian sixth It and It/ii`).
2. **The snapshot and the re-stamp**, as run 7's act 5 did them (run 7's instruction, act 5 and its "outgoing
   reference snapshot" and "re-stamp's arguments" paragraphs): copy every file directly in `tools/robust_stop/` into
   `tools/robust_stop/snapshot_2026-12-24_pre_run11_grader/` with a README of the same form; re-stamp with
   `tools/robust_stop_restamp.py --candidate <scratchpad>/G/a8_G1` and: `--dispatch` "records/cc/instructions/
   cc_instruction_fix_plan_run11_2026_12_24.md (fix plan run 11)"; `--date` the run's date; `--head` the local G-1
   commit, short; `--corpus-hash` "unchanged (every .ours.json hash equal to first check 8's)"; `--snapshot` the
   snapshot folder; `--ratified` "2026-12-24 19:51, Q6 (the rulings log)"; `--adoption-commit` "the re-baseline commit
   of fix plan run 11"; `--artifact`, `--instrument-note` and `--supersedes-note` saying that the grader now reads `N`,
   `It` and `It/ii`, the analysis is unchanged, Roman numerals 72.55 → 72.52 %, the other columns unchanged;
   `--reproduce-note` the manifest's current one; `--supersedes-key` `superseded_run7_label_reading` (or the key the
   current manifest's own lineage gives, read first); the README
   paragraph and the two block (A) places as run 7 changed them, with these figures. Then `robust_stop_diff.py
   --candidate <scratchpad>/G/a8_G1` against the new reference: `OVERALL: PASS`, every `runs:` line `(+0 / -0)`.
3. Commit the re-baseline (`gate: re-baseline after G-1, Roman numerals 72.546 → 72.516 %`) locally; then push both
   and check the refs. **If step 2 or 3 fails:** `git reset --keep <the commit before G-1>`, and G-1 is held with its
   figures.

### Act 6 — M's measurement (M runs it; the session gives the load)

M's queue runs with `<scratchpad>/binM/batch_analyze.exe` at `--k` = max(1, L − 2) while no timing runs, within rule
16's budget. M grades with HEAD's grader after act 5, or with G-1 applied in M's worktree if G-1 was held, marked as
such.

### Act 7 — the timings, alone

Once acts 4 to 6 are done and no subagent is running (no `batch_analyze.exe` or test executable alive, by
`Get-Process`), run, one after the other, with nothing else running, each three times: M's click requests (M's brief
item 2) with `<scratchpad>/binM/` on M's timing sample (item 6), once per stop test, step (1 bar, 2 bars, one
sounding-set change), the empty rule E1 and the limit 32; and the whole-score decode of each score of the sample (the
batch tool's single-score joint analysis, the command M's brief item 3 uses). Record each line, the median and range of
the three, the growth's time against the whole-score decode, and say that nothing else ran.

### Act 8 — three reviewers in one message, then the worktrees removed

Make `<scratchpad>/V1/`, `V2/`, `V3/`. Start three fresh subagents (`model: opus`) in one message. **V1** reviews M's
measurement, O's effect figures and act 7 (is each premise verified, each figure quoted from a generated file, each
finding following from its evidence; does anything recommend a setting, rule 14; is every whole-score run listed, rule
11; is agreement with the whole-score reading anywhere treated as precision). **V2** reviews the commits (P, O, Z, U,
G and the re-baseline): does each change only what it should, does each behavior test fail on the code before, is
every changed pinned test one its brief allows and correctly changed, is every output unchanged where it must be, and
did anything change outside the abstract inference (`src/notation/`, preferences, stored setting keys, menus, tuning;
the standing rule of 20:16). **V3** looks **only for whole-score work**: in the committed code at HEAD, every path a
passage request can take (P's brief item 1's list, the span-study tool's product mode, and any helper they call), and
in this instruction and the report: does any walk the whole score, touch a measure outside the allowed set of P's
brief item 5, build a whole-score structure, or fall back to the whole score, without an explicit request; and does
the guard test cover each such path. Each writes `<scratchpad>/<V>/review.md`, first-kind points apart from the rest.
**A first-kind point on a commit:** `git revert --no-edit <commit>; echo "exit:$?"`; on a conflict, `git revert
--abort`, push nothing, and record it; otherwise run that commit's proof on the result before pushing. **A first-kind
point on a measurement** is recorded with the figure it affects, which the report then marks as disputed. Then remove
every worktree under `C:/w11/`, `git worktree prune`, remove `C:/w11` and `C:/b11`.

### Act 9 — the evidence and the report

Copy into `records/cc/reports/run11/`: each piece's `prediction.md` and findings files (as `<piece>_…`); the guard
test's failing run on the code before (per site); P's parity; U's reading check; O's effect figures; M's scripts, click
lists, tables (`M_click_tables.md` and `.json`) and their establishment (not raw decodes); `held/` (each held patch with
its note); act 7's lines; the three reviews; `G0/diff_start.txt`, `G0/start_lines.md`, `G0/act2_times.md`,
`G0/presets_check.txt`. Run `python tools/audit/size_cap_check.py; echo "exit:$?"`; stage the evidence by path.

Write `records/cc/reports/cc_report_fix_plan_run11_2026_12_24.md`: §1 the first checks and start lines (with wall
times); §2 the commits, with subjects, items closed and proofs, every changed pinned test, and every held patch and
measurement not established, with its cause and figures; §3 **the passage-only reading** (what P changed, the guard
test before (per site) and after, the parity, the accepted differences if any, and what remains whole-score outside the
bounded path, by OI-445; it does **not** call whole-score work removed, since MuseScore's callers wait for B3); §4
**the errors** (U and its reading check, P's held notes, O and its effect on readings, G-1 and the re-baseline); §5
**the clicks** (M's tables, the figures of M's brief item 5 with their intervals; no recommendation, rule 14) and act
7's timings; §6 every whole-score run (rule 11); §7 the reviews and what was reverted; §8 departures from this
instruction; §9 **for the user**, in plain words and full sentences: what the click figures show for each setting
(what each alternative does to precision against the human analyses, and to waiting time, saying where it is
unmeasured), how much music a settled answer needed and how good the answers were that settled on less than a bar, how
often a whole-bar step turned a right answer wrong compared with the smallest step, what was fixed, every whole-score
reading that U would change (if U is held), anything else held and what it needs, that act 5 re-stamped the gate's
reference under `tools/robust_stop/` as the gate stands, preset files included (OI-444), and the open-items lines this run would change (proposed, not
written). Stage the report, commit (`report: run 11 of the fix plan`), push, check the refs.

### What this run does not do

It changes nothing under `src/notation/` or in presentation, menus, preferences, stored setting keys or tuning (B3
stays held); stores no new answers; chooses no setting; deletes no preset, folder or column; refreshes no golden;
writes no open-items row or status; regenerates no fitted record; and does none of the second re-baseline beyond G-1's
column. The score's start and end as phrase and sequence boundaries (OI-443), the pickup bar (OI-184, OI-215),
re-anchoring at a mid-piece key-signature change (OI-94) and how chords are admitted (OI-215, OI-226, OI-227) are not
touched.

## 4. The pieces' briefs

### P — the bounded path reads only its own passage; a click starts from its sounding notes, held notes included (`src/composing/analysis/notemodel/note_model.cpp`, `note_model.h`, `src/composing/analysis/joint/jointfactadapter.h`, `jointfactadapter.cpp`, `jointnotationproducer.h`, `jointnotationproducer.cpp`, `jointboundedspan.h`, `jointboundedspan.cpp`, `tools/batch_analyze.cpp` (only the span-study tool's product mode and its request fields), `tools/test_batch_analyze_span_product.py`, `src/composing/tests/joint_boundedspan_tests.cpp`, `joint_span_tests.cpp`, `note_model_tests.cpp` (item 6 only), `src/composing/tests/CMakeLists.txt`, new tests in `src/composing/tests/`)

1. **What is whole-score today** (inventory Part 1; `records/cc/reports/run11/` will hold P's own list, checked at
   HEAD; read each at its object first and add any this list misses): `NoteModel::rebuildForLoadedSpan` walks every
   segment from the first measure even for a span (`note_model.cpp:163-217`, "Interim Phase-1a: re-walk the whole
   score"), so `build(sc)`, `build(sc, a, b)` and `extend()` walk the whole score; `buildAdapterFacts` has no span
   (whole-score notes; `buildGrid` walking every measure and then filling grid entries to the score's end by
   arithmetic; `buildEventMeasMap` walking every measure; the meter fields and `multiMeter` read from the first and from
   every measure); `produceNotationRecord` with a tick span builds whole-score facts and cuts them;
   `produceBoundedNotationRecord` builds whole-score facts for its bar search and again at every growth step;
   `eventBars`, `eventRangeOfBars` and `growthSpan` search every event of the whole piece, and `eventRangeOfBars`'
   fallback returns all events; `recordOfSelection` computes the modal reading over the whole piece's notes; the
   span-study tool's product mode reads the whole score's facts, builds the whole bar list and table and walks the whole
   key list before it asks for a span (`tools/batch_analyze.cpp`, the `--span-study` handler).
2. **The change:** a passage request reads only **the allowed set** (item 5): the notes the facts need are collected
   by walking only those measures; facts are built from those notes; grid and bar-map entries are made only for those
   measures; the growth loop finds its bars outward from the selection, measure by measure, through the score's own
   measure lookup, and each growth step builds the facts of its own span only; there is no fallback that returns all
   events (a growth reaching both score ends does so by its own steps and is reported as such, D-262); the selection's
   record and its modal reading use the span; the product mode asks only for spans. **The closed list of point
   lookups** that are not walks and are allowed: the score's first measure (the pickup offset and the first time
   signature, from which HEAD takes `nQuarter`, `meterBeats` and `meterBeatType`, kept as they are); the key signature
   and declared mode at tick 0 (O decides where they apply); the score's time-signature map, read as its list of
   changes (from which `multiMeter` is taken without walking measures); the score's first and last measure (the score's
   ends, for the growth loop); the measure at a given tick. Anything else that reads beyond the allowed set is a walk.
3. **Held notes, and a click (Q1a (a)):** the facts are built from written notes (not tie-resolved chains); a written
   note that begins before the span and sounds into it is added to the span's notes with its real onset, and reaches,
   as in the whole-score reading, only the sounding-notes overlap, the look-back and the fermata context
   (`jointdecoder.cpp` `Piece::prepare`: `notesByEvent` attaches a note at its onset event only). **The product mode
   accepts a selection as a tick range** (bar 0 included, mid-bar starts and ends included) as well as measures;
   **step 0 is the events of that range with the notes sounding in it** (never snapped to bar lines); bar steps then
   grow as HEAD's `growthSpan` does (step k: the bars the range touches, widened by k times the step on each side). A
   test fixes both.
4. **The parity (the proof that nothing is lost):** for every span, the passage facts equal the whole-score facts
   built by HEAD's construction, cut to the span, with the held notes added (every `AdapterFacts` field, rule 12), on
   the 20 chorales and 10 DCML movements drawn with seed 20261224 from run 9's population (ii) list, at every selection
   of those pieces in run 9's draw, steps 1 and 2, up to 32 bars, **and** at 200 tick-range selections starting and
   ending on note onsets mid-bar (drawn with the same seed). **The unison order** is U's error, not P's: the parity is
   run on a second build of P's work with U-1 (U's brief item 1) added as a local commit in a second worktree
   `C:/w11/Pu`, built in `C:/b11/Pu`, on both sides; **P's patch is made in `C:/w11/P` against the landing and never
   contains U-1** (act 4 step 1 holds a P patch that touches the two sort calls of U's brief item 1). **A difference
   that a passage read cannot avoid** (for example the departure mark of the last note when the next note lies beyond
   the measure after the span, or a rest-only first or last bar where HEAD's score ends are the first and last bars
   that hold an event) is listed field by field, and both fact sets are then decoded on the same selections: every
   reading that differs is listed. **P is committed** if every field difference is of a kind listed as unavoidable,
   with its cause, and the whole-score outputs are unchanged (rule 13); the listed differences and the readings they
   change go into §9. A field difference of any other kind holds P-1, with the parts of P that do not depend on it
   returned as their own patch. The session re-runs P's parity commands with `C:/b11/Pu` in act 4 step 4. **The bar numbering:** the analysis numbers bars with music21's
   split-bar behavior counted from the score start (`buildEventMeasMap`; OI-408). If a passage read cannot give
   identical bar numbers or metric classes without counting from the score start, that part **stops** (rule 5), is
   held with its evidence, and §9 says what it needs; it is never worked around by reading the whole score.
5. **The guard test** (the user's rule; it must fail on the code before). **P-0**, its own first patch, adds the
   instrument only, with no behavior change: at every place in the composing library's note collection, fact building,
   grid, bar map, bar search and modal reading (item 1's list), a test-readable record of the measures each place
   touches, where reading a note, an event, a grid or a bar-map entry counts as touching the measure it lies in, and the
   number of entries each place builds and reads. The decoder's input is recorded in the producer
   (`jointnotationproducer.cpp`: the events and notes it passes to the decoder); since HEAD already cuts the facts
   before decoding, that record is checked only after P and is listed as exempt from the fail-before step. **The allowed set** for a request: the
   measures of its span; the one measure before (a written note held into the span begins there at the latest, since
   written notes do not cross bar lines, and the approach marks look one note back); the first measure after (the
   departure marks look one note ahead, and a split bar's later half can lie there); the measures of tied chains that
   sound into the span, reached only through the tie pointers (each counted and reported); and item 2's point lookups.
   For a growth, the allowed set of each step is that of the step's span. **The guard test**, in its own new file
   `src/composing/tests/joint_passage_guard_tests.cpp`, on a
   test score of at least 16 bars with a tied chain across two bar lines into the middle: a span in the middle, a span
   starting mid-bar, a span at the start, a span at the end, a click on one note (tick range), a growth of three steps
   through `produceBoundedNotationRecord`, and a request through every other passage entry point that `git grep` finds
   (`produceNotationRecord` with a tick span, `growBoundedSpan`, `recordOfSelection`, and the product mode, through its
   own test in `tools/test_batch_analyze_span_product.py` reading a guard record the batch tool writes): no place
   touches a measure outside the allowed set, no place builds more entries than the allowed set holds, and no
   whole-score structure is cached; a whole-score request touches every measure. **On the code before:** P-0 and the
   guard test are applied without P's change, built and run: the guard test **must fail at every place of item 1's
   list** (its output, per place, is saved as evidence); then P is applied and it must pass. P-0's commit comes first,
   then P's commits with the guard test.
6. **Pinned tests P may change**, and only where they pin what P fixes: `joint_span_tests.cpp` (a span's record equal
   to the sub-piece holding only the notes that start in it: now with held notes), `tools/test_batch_analyze_span_product.py`
   (the product mode refusing tick ranges, bar 0 or the `"reader"` construction; product equal to growth step for step
   where P's passage read now differs from the old sub-piece by held notes only), and `note_model_tests.cpp`'s
   `EXT5_SustainedInNoteRetained` only if a tie-pointer read cannot keep it unchanged (say why). Each listed as rule 1
   says.
7. **Not visible to users:** nothing in MuseScore calls the bounded path yet (B3 is held); the whole-score request is
   unchanged, so every corpus and gate output must be unchanged (rule 13).

### U — the unison order (`src/composing/analysis/joint/jointfactadapter.cpp`, `src/composing/tests/CMakeLists.txt`, a new test in `src/composing/tests/`)

1. **The error** (`records/cc/reports/run10/held/B1-2.md`, "The cause"): in `buildAdapterFacts`, two notes of one part
   with the same onset and pitch compare equal in the per-part sort (`jointfactadapter.cpp:445`, over `idxs`, before
   the approach and departure marks) and in the final sort of `notes` (`:461`); `std::sort` may order equals either
   way, so a note's approach or departure mark (step, leap, none) can depend on the sort's internals instead of the
   score. **U-1:** both calls become `std::stable_sort` with the same comparators, so equal notes keep the order in which
   they were read (`records/cc/reports/run10/held/B1-2_variant_stable_order.patch` does this on top of B1-2; re-make it
   on the landing).
2. **The test:** in one part with more than 32 notes (MSVC's `std::sort` is an insertion sort, and so stable, up to 32
   elements), unison pairs of different lengths on one onset followed by a step: the facts' order of each unison pair
   equals the reading order, and the approach mark is the one that order gives. Say what it gives on the code before;
   if it cannot be made to fail there deterministically, say so: U-1 is then exempt from the fail-before step, the
   report lists it, and U's reading check is the evidence.
3. **The reading check, by the session (whole-score runs named here, rule 11):** with U-1 built in `C:/b11/U`, run the
   batch tool's joint analysis on the whole score of every DCML movement of run 9's population (ii) list and of the 23
   large scores (population (iii)), once with `<scratchpad>/bin/batch_analyze.exe` and once with U's build, at most L
   processes, each score capped at 60 minutes; compare every reading (each segment's key, chord and bounds; rule 12).
   The chorales are covered by rule 13's pass. A capped or failed score counts as **not checked**. Report every score
   and segment whose reading changed, with each change, and every score not checked. U-1 is committed only if every
   score was checked and none changed (act 4 step 5). **If U-1 is remade on HEAD** after P (act 4's conflict rule), the
   remade U-1 also covers every sort of equal notes in the fact building at HEAD, P's included, and the reading check
   is run again on the remade build.

### O — the opening key-signature prior only at the score's start (`src/composing/analysis/joint/jointdecoder.cpp`, `jointdecoder.h`, `jointnotationproducer.cpp`, `jointfactadapter.h` / `.cpp` if the facts must say whether the span starts in the score's first measure, `src/composing/tests/CMakeLists.txt`, `src/composing/tests/joint_passage_guard_tests.cpp` (its added case), `src/composing/tests/joint_span_tests.cpp` and `tools/test_batch_analyze_span_product.py` (item 3 only), a new test)

1. **The error:** every decode applies `priorTerms(tonic, major, sigFifths, declaredMode)` at its initial segment
   (`jointdecoder.cpp`, "(a) initial segment"), so a passage starting mid-piece is decoded as if the piece began there.
   D-450 (live): *"The key-signature and declared-mode prior conditions the INITIAL key state ONLY"*, the piece's
   start. **The fix:** the prior terms apply only when the span's start tick lies in the score's first measure (the
   pickup measure, if there is one; a point test against the first measure, P's brief item 2; no backward walk, and the
   bar read before the span does not count); a passage starting later begins with no
   signature or declared-mode prior (the start score alone, as the decoder has it). Read `priorTerms`, the start state
   and D-450's home (`ARCHITECTURE.md`) first.
2. **The whole-score request is unchanged** (it reaches the first measure): rule 13's outputs must be unchanged. The
   re-anchoring at a mid-piece key-signature change (OI-94) is **not** part of O.
3. **Tests:** a passage starting mid-piece, in a fixture whose opening signature disagrees with the music there, gets
   no prior term (by the decoder's terms, or a recorded total score difference); fails on the code before. O adds its
   case to P's guard test (the point test touches no measure outside the allowed set). `joint_span_tests.cpp` may be
   changed only where it pins a span decoded with the whole piece's key signature at a mid-piece start, and
   `tools/test_batch_analyze_span_product.py` only where it compares the product mode with the growth mode (which keeps
   the prior, being a whole-score decode) at selections starting after the first measure; each listed as rule 1 says.
4. **The effect on readings** (a measured effect, not a condition for the commit): with the product mode only, on
   O's build and on P's build without O, the readings of run 9's draw for the 20 chorales and 10 DCML movements of
   P's parity (selections starting after the first measure, steps 1 and 2); every changed reading listed and graded
   against the human analysis where one exists (run 10's graders, `records/cc/reports/run10/S_tools/`).

### Z — a growth step of any size (`src/composing/analysis/joint/jointboundedspan.h`, `jointboundedspan.cpp`, `tools/batch_analyze.cpp` (the span-study request fields), `src/composing/tests/joint_passage_guard_tests.cpp` (its added case), `tools/test_batch_analyze_span_product.py` (item 4 only), `src/composing/tests/CMakeLists.txt`, new tests)

1. **The step** (19:11; D-035): the growth step gets a unit and a size in the bounded span's settings struct
   (`jointboundedspan.h`): **bars** (any whole number of bars; the default stays 1 bar, run 10's placeholder) or
   **sounding-set changes** (n boundaries on each side, where a boundary is any point at which a written note begins
   or ends; one boundary is the smallest meaningful step). Read how the facts' events are cut
   (`jointfactadapter.cpp`, the event lattice) first, and say in the patch notes how a boundary relates to an event
   boundary. **The limit** under the sounding-set unit counts bars of music reached on each side (from the bar the
   selection touches to the bar the step reaches), so 8, 16 and 32 mean the same amount of music in both units.
2. **No stored setting changes:** the stored step key in `composingconfiguration` (`composing/boundedSpanStepBars`),
   its check of the allowed values (`isBoundedSpanStepBars`, 1 or 2) and its default stay as they are; the request's
   step gets its own check; no new key, no UI and no preferences entry (the standing rule of 20:16). If the
   unit cannot be passed without changing `composingconfiguration` or its interface, Z stops at that point and is
   held. No caller changes; the default is unchanged, so no output changes.
3. **The batch tool:** the product mode's request accepts the step unit and size; with the default it writes what it
   wrote before (rule 12). Z adds its sounding-set growth as a case of P's guard test.
4. **Tests:** the sounding-set step on a fixture grows by exactly one boundary per side per step; bars as before; the
   limit under both units; the stored setting still refuses steps other than 1 or 2 (its existing test,
   `joint_boundedspan_tests.cpp` near line 392, stays unchanged). **Pinned tests Z may change:**
   `tools/test_batch_analyze_span_product.py`, only where it expects a product-mode request with a step other than 1 or 2
   bars to be refused; listed as rule 1 says.

### G — the grader's Neapolitan and Italian sixth labels (`tools/compare_rn.py`, new tests under `tools/tests/`)

1. **G-1** is run 10's held patch (`records/cc/reports/run10/held/G-1.patch`, `held/G-1.md`): `classify_pair` reads
   the joint writer's `N`, `It` and `It/ii` as the Neapolitan and augmented-sixth classes. Re-apply it on the landing;
   its two tests fail on the code before and pass after; a8 with it equals run 10's measured figures (act 5 step 1).
   It serves the gate and the DCML grader (`tools/dcml_joint_grade.py` imports `compare_rn`).
2. Return the patch, its proof commands and the a8 comparison. The session does act 5.

### M — the growth settings on clicked notes (measurement only; scripts under `<scratchpad>/M/`, copied to `records/cc/reports/run11/` in act 9)

0. **Tools.** M uses the span-study tool's product mode with tick-range selections (P's brief item 3) and the step
   unit (Z), on `<scratchpad>/binM/` (act 4), and run 10's graders (`records/cc/reports/run10/S_tools/`, with their data
   roots at `C:/s/MS/tools` passed explicitly). Run 9's populations and draw: this instruction's head. If they are
   absent, M regenerates the population lists as run 9's instruction (`records/cc/instructions/
   cc_instruction_fix_plan_run9_2026_12_23.md`) built them, and says so. Until act 4 ends, M writes its scripts, draws
   the clicks and checks its graders; its queue starts in act 6.
1. **The clicks.** A click is a single note: its tick range is the note's onset to its written end; **step 0 is the
   notes sounding in that range** (held notes included, Q1a (a)), then growth. Draw with seed 20261224: (i) the 316
   chorales, 10 clicks each; (ii) the DCML movements, 20 clicks each; (iii) the 23 large scores, 10 clicks each. A
   click is a note onset drawn uniformly over the piece's note onsets (bar 0 and mid-bar onsets included); the draw is
   saved (`M_clicks.json`).
2. **The click requests:** the product mode on each click with every combination of: stop test **A** and **B** (as the
   tool builds them); step **1 bar**, **2 bars**, and **1 sounding-set change** (the comparison, 19:11); empty rule
   **E1**, **E2**, **E3**; limit **8**, **16**, **32** bars (Z's item 1). Each step's in-selection reading, span and
   time fields are kept; combinations are computed from stored step sequences where the steps are the same (as run
   10's S did), otherwise run.
3. **The whole-score reference:** each piece's whole-score decode, by the batch tool's single-score joint analysis
   (explicit, rule 11), for agreement figures only; **agreement with it is not precision**, and the report says so.
4. **Grading at the clicked note** against the human analyses (the clicked note's tick range): (i) root, Roman numeral
   and local key with a8's grading restricted to the note (run 10's method); (ii) root, Roman numeral and local key
   through run 10's DCML grading (G-1 applied, act 6; the local-key column only if run 10 established it, else marked
   not established); (iii) has no human analysis, and the report says so.
5. **For every combination and population** (`M_click_tables.json`; the report's table shows each setting's
   alternatives with the others at A, 1 bar, E1, 32): the share settled, reached both ends, cut off, no answer; **how
   much music the answer needed** (the span of the first step whose reading equals the final one, in three bands: less
   than a bar, one bar, more; and its median, 90th percentile and largest); **how good the answers are in each band**
   against the human analyses; agreement with the whole-score reading; **against the human analyses** (all answered,
   and the common set) with 95 % intervals by resampling pieces (2,000 draws, seed 20261224, percentile) and the paired
   difference against A, 1 bar, E1, 32; **how often a step turned a right answer wrong** (the reading at the clicked
   note right against the human analysis at one step and wrong at the next, and the reverse), per step unit, and
   compared at equal amounts of music read (the sounding-set step against the bar steps by the music read, not only by
   step count); a relative cost under load. O's effect figures (O's brief item 4) are reported beside them.
6. **The timing sample** for act 7: 7 scores (2 chorales, 3 DCML movements, 2 large scores, drawn with the seed), 5
   clicks each.
7. **Establishment:** before the queue, M checks on 20 clicks that step 0's span holds exactly the notes sounding at
   the clicked note (held notes included; compared with the score's notes read for that check, listed in rule 11 as
   M's establishment) and that the grading of one click reproduces by hand; on failure, not established, and only that
   is reported. **No recommendation** (rule 14).
