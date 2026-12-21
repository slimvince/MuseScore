# CC instruction: the closing run of the audit's portions 4 to 7: the two missing functions' blind verdicts, review and P4 count, the When in Rome pickup check, and the open-items rows, in parallel with two freeze commits

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** Verdicts, hits and the pickup check are written by
> Opus; the predictions piece runs on Sonnet (`model: sonnet`), as the ruling of 2026-12-16, 09:05 allows.
> **Parallel by design** (the user's rule of 2026-12-18, 22:28): this session writes no verdict, hit or prediction
> itself. **Phase I** starts three subagents in one message (the blind batch K1, the predictions K2P, the pickup check
> K3); **freeze 1**. **Phase II** starts the review of K1's rows (one subagent) and, at the same time, the session's own
> two acts: the open-items rows (K5) and the P4 count (K2: the counter re-applied to three files, batch_analyze built,
> 361 chorales run K at once, then 8 drivers one after another); **freeze 2**; the counter removed; the Cowork records landed; four
> self-checks in one message; the report. The review reads code only at freeze 1 (`git show`), so the counter's edits
> in the working tree cannot reach it; that is why the two run at once. Piece K4 of the plan (the nine Grep-trap
> claims) was done by the Cowork side and lands as a record in act 11.
>
> **Partly blind.** The blind batch K1 (act 2) reads only this file's §C (its line range is in act 2's brief), the
> blind dispatch's lines 1 to 771, and what that dispatch's §2 allows. **Read this file in two parts:** lines 1 to the
> line before the heading "After freeze 2" first, and the rest only after act 9's second commit (the register commit).
>
> **Checked before release by the writer:** every script this run names was run on a clone of the repository at the
> start commit with made-up tables (the blind check and the review check: one valid set and three planted errors each,
> all found; the P4 check: one valid set and five planted errors, all found; the P4 runner with a stand-in for
> batch_analyze and 361 stand-in chorales); the open-items script was run on the clone and gave the register checks and
> the blobs act 6 names, and refused a second run and a `--k3` holding `|`.
> **Fresh reader's check:** RECORDED, 2026-12-21: a fresh reader checked every blob, line range, commit, code place and count against a clone at the start commit, ran act 6 on a copy (every number and blob as stated) and the checks, and found six points of the first kind (D had eight drivers, not five; the count's tree comparison caught the review's own writes; the restore after a checkout from a commit; two headings named act 10; the review's matching wider than its check; a long foreground run) and eleven wording points; all were corrected and the changed scripts re-tested.

## 0. What this run does, in plain words

The user signed off the audit's portions 4 to 7 on 2026-12-21, 11:45 (the rulings log), with one closing run owed
(the adjudication of paste 2, `records/cowork/audit_bundle47/pass2_adjudication_bundle47_2026_12_21.md`, §4 and §6).
It does four things:

1. **K1, the two missing functions.** Seven rows of `src/composing/analysis/engravingbridge/phraseboundaryview.cpp`
   (`pickPeaks` at line 257 and `phraseBoundaryTicks` at line 461, with their branches and literals) were owed to the
   catch-up rows and missed. Act 1 lands them as the closing row list `tools/audit/specaudit/bundle47_closing_rows.csv`,
   batch `4.C2`. They get a blind verdict (phase I, §C), then a review by the catalogue (phase II, §R), as paste 2's
   catch-up batches did.
2. **K2, their P4 count.** The two branch rows (`:261:branches:1`, `:276:branches:1`) are counted on two
   populations: **C**, the 361 Bach chorales, each run through batch_analyze with `--dump-fullspine` (an option that
   reaches `pickPeaks`'s only caller, `computePhraseBoundaryProfile`, on every score), and **D**, the eight
   batch_analyze drivers of paste 2 whose options reach the two functions (`--dump-fullspine`, `--dump-l6`,
   `--dump-progressions`, the cadence, modulation and joint-key dumps, `--joint-key-wiring`). The in-app populations are not counted: paste 2
   counted every row of `computePhraseBoundaryProfile` at 0 there. Predictions (piece K2P) are frozen before any count.
3. **K3, the When in Rome pickup check.** Whether the grader's tick resolver places a pickup-bar label of the When in
   Rome analyses one bar late on the joint arm (paste 2's report, §10.4). One chorale, the prediction written first.
4. **K5, the open-items rows.** Twelve rows OI-386 to OI-397 and a note on OI-131, written verbatim by a Cowork script
   from `records/cowork/audit_bundle47/closing_oi_rows_2026_12_21.md`.

**This instruction's path** is `records/cc/instructions/cc_instruction_audit_bundle47_closing_2026_12_21.md`. Paste
2's dispatch, named below as **paste 2**, is `records/cc/instructions/cc_instruction_audit_bundle47_pass2_p4_2026_12_20.md`.

## 1. Rules for every act (they bind the session and every subagent)

1. **Nothing in the repository is changed** but: act 1's files, as they are on disk, never edited; the tables this
   instruction names, new, in `tools/audit/specaudit/bundle47_closing/4.C2/`, `tools/audit/specaudit/bundle47_closing/pickup/`,
   `tools/audit/specaudit/pass2_bundle47/4.C2/` and `tools/audit/specaudit/p4_closing/`; act 6's register files; from
   act 7 to act 10 only, the counter in three files (`tools/batch_analyze.cpp`,
   `src/composing/analysis/engravingbridge/phraseboundaryview.cpp`, `src/composing/analysis/auditfirecounter.h`),
   removed in act 10; act 11's records, as they are on disk; and the report. `STATUS.md` is not updated. No other
   open-items row and no decisions-register entry is written.
2. **Paste 2's rules 2, 3, 4, 7, 8 and 9 apply here as written** (paste 2, lines 88 to 133: never stage what is not
   named, the working-tree read rule, the whole-tree search, numbers read at their object, the arm of a hit, words),
   with one addition to rule 4: **a search for a reader, caller or writer is made with `git grep`**, never with the
   Grep tool, which skips the nine tracked `tools/cc_*` files (ruled 2026-12-21, 11:45). The scratch folders are
   `<scratchpad>/<piece>/` (`K1`, `K2P`, `K3`, `R`, and the session's own `K2`), each made by the session before the
   piece starts; a piece opens no other's.
3. **A surprise is a STOP**: a first check that does not give what it says, a build that fails, the regression script
   failing with the counter off, a run that writes into the working tree, or code that contradicts a premise this
   instruction states. Stop, write what you found in the report, and end. If the counter is committed when you stop,
   first remove it as act 10 does (you may read act 10 by its heading for this); if you stop after act 7 step 1 and
   before the instrument commit, restore the three files: `git checkout HEAD -- tools/batch_analyze.cpp`, `git
   checkout HEAD -- src/composing/analysis/engravingbridge/phraseboundaryview.cpp` and `git rm --cached --quiet
   src/composing/analysis/auditfirecounter.h`, each with `; echo "exit:$?"`, then delete that header with `python -c`
   and `os.remove` on its path (a plain `git checkout -- <path>` would restore the instrumented copies the checkout
   put in the index). **A
   chorale's or a driver's own non-zero exit or time-out is not a STOP** (the ruling of 2026-12-21, 11:45, OI-394):
   the run goes on, and the report lists it with its log's last lines. An error in a table is not a surprise: it is
   corrected until its check passes.
4. **No table is changed after its freeze commit**, whatever the self-checks find; what they find goes in the report.
5. **Subagents.** Start each with the Agent tool and the model its act names. Give each only its brief and the
   absolute path of its own scratch folder; it reads this instruction itself (K1 only §C). A subagent writes only the
   files its brief names, does not commit, and returns only its check's last line (where it has one), any STOP and its
   notes for the report.
6. **K1 is blind.** It reads only §C of this file (by its line range, with the Read tool's offset and limit), the
   blind dispatch `records/cc/instructions/cc_instruction_audit_bundle47_blind_2026_12_20.md` lines 1 to 771, and
   what that dispatch's §2 allows, with §C's substitutions. It opens nothing under `tools/audit/specaudit/bundle47/`,
   `tools/audit/specaudit/bundle47_catchup/`, `tools/audit/specaudit/pass2_bundle47/`, `tools/audit/specaudit/p4_bundle47/`,
   `tools/audit/specaudit/p4_closing/` or `tools/audit/specaudit/bundle47_closing/pickup/`, nothing under `records/`
   but those two instructions, no other line of this file, and no scratch folder but its own.

## 2. What is read, and the first checks

**Reads (the session, K2P, K3 and R, before their work):** `CLAUDE.md` and `STATUS.md` (the boot reads); this
instruction up to the heading "After freeze 2"; `docs/rules/bash_rules.md`; paste 2's lines 78 to 179 (its rules and
reads); the adjudication of paste 2 (`records/cowork/audit_bundle47/pass2_adjudication_bundle47_2026_12_21.md`, on
disk, landed in act 11) §4 and §6; the rulings log's entry of 2026-12-21, 11:45 (on disk). Each piece's own reads are
in its brief.

**First checks, by the session, in order; any that fails is a STOP:**
0. `date -Iseconds; echo "exit:$?"` and `python --version; echo "exit:$?"`: write both in the report.
1. **This file's banner** records the fresh reader's check and does not read `PENDING`; the line `## C. The brief of
   the blind batch 4.C2` is line 317, and the line `## R. The brief of the review batch 4.C2` is line 346
   (else the line ranges below are stale). Otherwise STOP before any other act.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `10f6d9124568b6351a558d720be53d26c01c6961`, `git log
   -1 --format=%s` begins `report: the audit's paste 2 over portions 4 to 7`, and `git remote -v` shows no push URL for `upstream`
   other than a disabled one. Write the commit in the report: it is **the start commit**.
3. `python tools/audit/size_cap_check.py; echo "exit:$?"` and
   `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"` each exit 0.
4. `git hash-object -w` on this instruction: write its result in the report.
5. `git hash-object` gives these blobs on disk, each in its own call:

| Path (on disk) | State | Blob |
|---|---|---|
| `tools/audit/specaudit/bundle47_closing_rows.csv` | new | `88cb5ccd88282ddae8365dfd71bc67c5a934e9a7` |
| `records/cowork/audit_bundle47/closing_blind_check.py` | new | `0b4a840a930855ecdd8eb6d1dda99552b07c212e` |
| `records/cowork/audit_bundle47/closing_pass2_check.py` | new | `fa614d9a13fe378205670cbef837fe727aed56d9` |
| `records/cowork/audit_bundle47/closing_oi_apply.py` | new | `d95628fc498f76aed03bbc333bede2e9fca67dd3` |
| `records/cowork/audit_bundle47/closing_oi_rows_2026_12_21.md` | new | `4b748b0834032f8490e88e9b16f61fb79c08f4df` |
| `records/cowork/audit_p4/p4_check_closing.py` | new | `39159fad099b7ada07651af7497553cd34176840` |
| `records/cowork/audit_p4/p4_run_closing.py` | new | `e8dc505e9d239f7ae1285ba702ce27a586e5e29b` |
| `records/cowork/audit_bundle47/grep_trap_recheck_bundle47_2026_12_21.md` | new | `57bea5f075fca6d8c8700c6c53a0ea5d56b8be14` |
| `records/cowork/audit_bundle47/pass2_adjudication_bundle47_2026_12_21.md` | new | `722a7d888e63f08dcb976f67ddc401cf523446a6` |
| `records/cowork/audit_bundle47/pass2_adjudication_bundle47_2026_12_21.csv` | new | `3c0314ac21e8f19e2a9445e085a30173d229ae2a` |
| `records/cowork/audit_p4/p4_judgment_bundle47_2026_12_21.md` | new | `da7f8566bd204dec25bc0af213d6ed2c50fd0dab` |
| `DEFECT_TYPES.md` | modified | `1cc8306a04e74cc4e046d93bf4008927699b54ac` |
| `records/cowork/progress.md` | modified | `ed12490be470c38819248622fb5e837435cfd336` |
| `records/cowork/rulings/cowork_rulings_log.md` | modified | `2420827fb1ba00f73e65ad9e91feee0d1eb20502` |
| `records/cowork/audit_bundle47/bundle47_check.py` | committed (the blind check loads it) | `6f8922e006e93c1a5ce1bf2a60813961a1393b13` |
| `records/cowork/audit_bundle47/bundle47_pass2_check.py` | committed (the review check loads it) | `ef91d11626f5c47a23dd2646e4d49123566eb162` |

6. `git ls-files -m` lists exactly `DEFECT_TYPES.md`, `records/cowork/progress.md`,
   `records/cowork/rulings/cowork_rulings_log.md`, and `tools/audit/claude_md_finer_archive.json` (not yours, never
   staged), and no other path; `git ls-files -o --exclude-standard -- src/ tools/ records/ OPEN_ITEMS.md open_items/`
   lists exactly this instruction, the files of check 5's table whose state is `new`, and two strays (not yours, never staged:
   `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` and
   `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`), and no other path.
7. **The processor count:** `echo "$NUMBER_OF_PROCESSORS"`. **K** is that number less 2, at least 1 and at most 8.
   Write both in the report.
8. **The build is current and green before you touch anything:** build `batch_analyze` as paste 2's first check 8
   says (a build or run that may pass ten minutes is started in the background, its output to a scratchpad file, and
   waited for until its exit line; this holds for every build and run of this instruction) (from Git Bash through a scratch `.bat` that calls `vcvars64.bat` and then `ninja` on the target, as
   `setup_and_build.bat` does), then run `python tools/test_batch_analyze_regressions.py --batch-analyze
   ninja_build_rel/batch_analyze.exe --repo-root . > "<scratchpad>/reg_start.txt" 2>&1; echo "exit:$?"`. Its last line
   reads `batch_analyze regressions passed`. Record it. A failure here is a STOP.

## 3. The acts, in order

### Act 1 — land the closing run's row list, scripts and this instruction (the session)

Stage exactly: this instruction, `tools/audit/specaudit/bundle47_closing_rows.csv`,
`records/cowork/audit_bundle47/closing_blind_check.py`, `records/cowork/audit_bundle47/closing_pass2_check.py`,
`records/cowork/audit_bundle47/closing_oi_apply.py`, `records/cowork/audit_p4/p4_check_closing.py` and
`records/cowork/audit_p4/p4_run_closing.py`, each by its own path; `git diff --cached --stat` shows those seven files
and no other. (The other files of check 5's table are committed later: they name what K1 must not see, and are landed
in act 9 or act 11.) Commit with the subject `record: the closing run of portions 4 to 7: its dispatch, the seven
missing rows of the phrase-boundary view, and its check scripts`, push to `origin`, and check that `git rev-parse
HEAD` and `git rev-parse origin/master` agree. Record its hash: **the landing commit**. Then make an empty folder
outside the repository and run `python -I records/cowork/audit_bundle47/closing_blind_check.py --repo . --commit HEAD
--batch 4.C2 --out <that folder>; echo "exit:$?"`: it exits 2, its error naming `verdicts.csv`. Any other result is a
STOP.

### Act 2 — phase I: K1, K2P and K3 in one message (the session starts them)

Make the empty folders `tools/audit/specaudit/bundle47_closing/4.C2/`, `tools/audit/specaudit/bundle47_closing/pickup/`
and `tools/audit/specaudit/p4_closing/`, and the scratch folders `<scratchpad>/K1/`, `<scratchpad>/K2P/` and
`<scratchpad>/K3/`. Then start, **in one message**, three subagents:

> **K1** (`model: opus`): You are the blind batch 4.C2 of the audit's blind pass over its portions 4 to 7. Read
> `records/cc/instructions/cc_instruction_audit_bundle47_closing_2026_12_21.md` **only at lines 317 to 344**
> (its §C), with the Read tool's offset and limit, and then
> `records/cc/instructions/cc_instruction_audit_bundle47_blind_2026_12_20.md` lines 1 to 771 only; do batch 4.C2 as
> §C says. Your scratch folder is `<scratchpad>/K1/`; open no other. Write only in
> `tools/audit/specaudit/bundle47_closing/4.C2/`. Do not commit. When the check exits 0 on your folder, return its
> last line verbatim, a list of any file you opened outside what §C allows, any text loaded into your context that you
> did not ask for, and any STOP.

> **K2P** (`model: sonnet`): You are the predictions piece of the closing run's P4 count. Read
> `records/cc/instructions/cc_instruction_audit_bundle47_closing_2026_12_21.md` up to the heading "After freeze 2",
> and do piece K2P as its §P says, under its banner, §0, §1 and §2. The landing commit is `<the landing commit>`; your
> scratch folder is `<scratchpad>/K2P/`. Write only `tools/audit/specaudit/p4_closing/predictions.csv`. Do not commit,
> build or run anything but the pre-check §P names. Return the pre-check's last line, any STOP, and your notes.

> **K3** (`model: opus`): You are the pickup check of the closing run. Read
> `records/cc/instructions/cc_instruction_audit_bundle47_closing_2026_12_21.md` up to the heading "After freeze 2",
> and do piece K3 as its §K3 says, under its banner, §0, §1 and §2. Your scratch folder is `<scratchpad>/K3/`. Write
> only in `tools/audit/specaudit/bundle47_closing/pickup/` and your scratch folder. Do not commit and do not build.
> Return your result line verbatim, any STOP, and your notes.

### Act 3 — the checks of phase I (the session)

Run, three at once:
- `python -I records/cowork/audit_bundle47/closing_blind_check.py --repo . --commit HEAD --batch 4.C2 --out
  tools/audit/specaudit/bundle47_closing/4.C2; echo "exit:$?"`: exit 0;
- `python -I records/cowork/audit_p4/p4_check_closing.py --repo . --commit HEAD --pre --out
  tools/audit/specaudit/p4_closing; echo "exit:$?"`: exit 0;
- `python -I -c` with `os.listdir` on `tools/audit/specaudit/bundle47_closing/pickup/`: it holds exactly
  `prediction.md`, `result.md` and `pickup.csv`, and the last line of `result.md` begins `pickup check:` and holds
  none of `|`, `"`, `` ` `` and `$`.

Where one fails, start one fresh subagent for that piece (its act 2 model and brief), told to correct the form of its
files until its check passes, changing no verdict's word or prediction unless a problem line names it; run the check
again. A second failure is a STOP.

### Act 4 — freeze 1 (the session)

Commit exactly the files of `tools/audit/specaudit/bundle47_closing/4.C2/`, `tools/audit/specaudit/bundle47_closing/pickup/`
and `tools/audit/specaudit/p4_closing/predictions.csv`, nothing else; `git diff --cached --stat` shows those files and
no other. Subject: `audit: the closing run's blind verdicts (7 rows, batch 4.C2), P4 predictions (2 branch rows) and
the When in Rome pickup check, frozen before the review and the count`. Push, and check that the refs agree. Record
its hash: **freeze 1**. It is also **the predictions commit**.

### Act 5 — phase II: start the review R (the session)

Make `tools/audit/specaudit/pass2_bundle47/4.C2/` and `<scratchpad>/R/`. Start one subagent (`model: opus`):

> **R**: You are the review batch 4.C2 of the audit's second pass over its portions 4 to 7. Read
> `records/cc/instructions/cc_instruction_audit_bundle47_closing_2026_12_21.md` up to the heading "After freeze 2",
> and do piece R as its §R says, under its banner, §0, §1 and §2. Freeze 1 is `<freeze 1>`; your scratch folder is
> `<scratchpad>/R/`. Write only in `tools/audit/specaudit/pass2_bundle47/4.C2/`. Read source code under `src/` and
> `tools/` (outside `tools/audit/`) only through `git show <freeze 1>:<path>` and `git grep <freeze 1>`, never with
> the Read or Grep tool, which see a working tree the session is changing. Do not commit and do not build. When the
> check exits 0 on your folder, return its last line verbatim, any STOP, and your notes.

Do not wait for R: go on at once with acts 6 and 7, which touch no file R reads.

### Act 6 — K5: the open-items rows (the session)

Read `records/cowork/audit_bundle47/closing_oi_rows_2026_12_21.md` whole, and the K3 result line (the last line of
`tools/audit/specaudit/bundle47_closing/pickup/result.md`, frozen at freeze 1).

1. **Before**, each in its own call, each exit 0, or STOP before editing:
   `python tools/audit/gen_nongating_apparatus_rows.py --check; echo "exit:$?"`;
   `python tools/audit/index_status_lint.py --check; echo "exit:$?"`; `python tools/audit/register_lint.py; echo
   "exit:$?"` (385 row IDs); `python tools/open_items_split_check.py > "<scratchpad>/oisc_before.txt" 2>&1; echo
   "exit:$?"`, after which `git ls-files -m -- open_items/register_check.json` lists nothing.
2. **The rows:** `python -I records/cowork/audit_bundle47/closing_oi_apply.py --repo . --k3 "<the K3 result line>";
   echo "exit:$?"`: exit 0 and its one line beginning `closing_oi_apply: wrote`. An exit 2 is a STOP with nothing
   written.
3. **After:** `register_lint.py`: exit 0, 397 row IDs. `index_status_lint.py --check`: exit 0.
   `open_items_split_check.py > "<scratchpad>/oisc_after.txt"`: exit 0, its last line beginning `OVERALL PASS`, and
   `git hash-object open_items/register_check.json` gives `f1518c9fee257e9f532023250a9a52d3b58891d8`.
4. **The gating derivation:** `python tools/audit/gen_nongating_apparatus_rows.py --check; echo "exit:$?"`: exit 1,
   a line beginning `FAIL: nongating_apparatus_rows.json differs`; then the writing form `python
   tools/audit/gen_nongating_apparatus_rows.py; echo "exit:$?"`: exit 0, a line `  open rows 257, first-cut
   candidates 49`; then `--check` again: exit 0, printing `PASS: nongating_apparatus_rows.json re-derives byte-identically
   (25 non-gating / 24 gates of 49 candidates over 257 open rows)`. `git diff -- tools/audit/nongating_apparatus_rows.json
   > "<scratchpad>/nga.txt"`, read with the Read tool. **Admitted only:** `rows_parsed` 385 → 397; `open_rows` 249 →
   257 (both places); `gating_rows` and `live_gating_rows` 224 → 232; the id lists gain exactly `OI-386` to `OI-391`,
   `OI-393` and `OI-397` (the eight OPEN rows; OI-392, OI-394, OI-395 and OI-396 are ✅); `the_gating_rows` gains one
   entry for each of those eight, with its `id`, `gate_ground` `the ruled default - the row is outside the
   over-inclusive apparatus first cut, so the non-gating declaration does not reach it at all` and `how_it_was_placed`
   `the ruled default, the row being outside the over-inclusive apparatus first cut`. `git hash-object` on it gives `d73f2cc9d565859e63ac7d42695f9938bbd460f4`. Anything else
   moving: STOP and restore (step 6).
5. Nothing is committed yet: the register commit is act 9's second commit.
6. **Restore, on any STOP after step 2:** `git restore OPEN_ITEMS.md open_items/OI-131.md
   open_items/register_check.json tools/audit/nongating_apparatus_rows.json; echo "exit:$?"`, then move
   `open_items/OI-386.md` to `open_items/OI-397.md` into `<scratchpad>` with `python -c` and `shutil.move`, each by its
   path.

### Act 7 — K2: the counter and the count (the session)

1. **The counter:** first check that `git diff 9800216954 <the start commit> -- tools/batch_analyze.cpp
   src/composing/analysis/engravingbridge/phraseboundaryview.cpp src/composing/analysis/auditfirecounter.h` prints
   nothing (paste 2's predictions commit `9800216954` is the instrument commit's parent, so none of the three files
   changed since but by the counter); else STOP. Then `git checkout 331e70d3d7 -- tools/batch_analyze.cpp
   src/composing/analysis/engravingbridge/phraseboundaryview.cpp src/composing/analysis/auditfirecounter.h; echo
   "exit:$?"`: paste 2's instrumented files. Then wrap
   the two rows, by paste 2's §6.4 item 1, with the Edit tool, in `phraseboundaryview.cpp` only:
   - the line `    if (m == 0) {` (line 262 of the checked-out file, in `pickPeaks`) becomes
     `    if (mu::composing::analysis::audit::fire("src/composing/analysis/engravingbridge/phraseboundaryview.cpp:261:branches:1", m == 0)) {`;
   - the line `        if (leftOk && rightOk && x > threshold) {` (line 277) becomes
     `        if (mu::composing::analysis::audit::fire("src/composing/analysis/engravingbridge/phraseboundaryview.cpp:276:branches:1", leftOk && rightOk && x > threshold)) {`.
   Each `old_string` must match once; otherwise STOP and restore as rule 3 says.
2. **The sites:** write `tools/audit/specaudit/p4_closing/sites.csv` (`address,site`, LF, Python's `csv` module) with
   a short script that finds each of the two addresses, quoted, in the wrapped file and writes
   `src/composing/analysis/engravingbridge/phraseboundaryview.cpp:<line>`; each must be found exactly once.
3. **Build** `batch_analyze` (first check 8's way). Then `python tools/test_batch_analyze_regressions.py
   --batch-analyze ninja_build_rel/batch_analyze.exe --repo-root . > "<scratchpad>/reg_counter.txt" 2>&1; echo
   "exit:$?"` with no `AUDIT_P4_FIRE_OUT` in the environment: its last line must equal first check 8's. A failure is a
   STOP.
4. **The instrument commit:** stage the three files, each by its path; `git diff --cached --stat` shows those three and
   no other; commit (subject `audit: default-off P4 fire counter re-applied for the closing run (pickPeaks's two
   branches, and paste 2's wraps of batch_analyze and the phrase-boundary view); removed again at the end of this
   run`), push. Record its hash: **the instrument commit**.
5. **The count:** `python -I records/cowork/audit_p4/p4_run_closing.py --repo . --ba "$(cygpath -am
   ninja_build_rel/batch_analyze.exe)" --scratch "$(cygpath -m <scratchpad>/K2)" --k <K> --out
   tools/audit/specaudit/p4_closing > "<scratchpad>/K2_run.txt" 2>&1; echo "exit:$?"`, in the background (first check
   8), with `<K>` first check 7's number; wait for it. It exits 0 (an exit 3, a run
   that wrote into the working tree, is a STOP: do act 10 first). It writes `runs.csv` and `fires.csv`. (R and its corrector may write in
   `tools/audit/specaudit/pass2_bundle47/4.C2/` meanwhile: the runner leaves that folder out of its comparison.)
6. **The check:** `python -I records/cowork/audit_p4/p4_check_closing.py --repo . --commit HEAD --instrument <the
   instrument commit> --predictions <freeze 1> --out tools/audit/specaudit/p4_closing >
   "<scratchpad>/K2_check.txt" 2>&1; echo "exit:$?"`. Exit 0; or exit 1 whose every problem line is a run's
   non-zero exit or `timeout` (rule 3: listed in the report, not a STOP). A problem in `sites.csv` you correct and run
   again; any other problem is a STOP.

### Act 8 — the check of R (the session)

When R has returned: `python -I records/cowork/audit_bundle47/closing_pass2_check.py --repo . --commit <freeze 1>
--piece 4.C2 --out tools/audit/specaudit/pass2_bundle47/4.C2; echo "exit:$?"`: exit 0. Where it exits 1, or exits 2
because a table is missing, start one fresh subagent with R's brief, told to keep every line already written, finish
or correct the form of its tables until the check exits 0, and change no hit's judgment unless a problem line names
it; run the check again. A second failure is a STOP.

### Act 9 — freeze 2, then the register commit

1. Commit exactly the tables of `tools/audit/specaudit/pass2_bundle47/4.C2/` and
   `tools/audit/specaudit/p4_closing/sites.csv`, `runs.csv` and `fires.csv`, nothing else; `git diff --cached --stat`
   shows those files and no other. Subject: `audit: the closing run's review of batch 4.C2 (7 rows) and the P4 count
   of pickPeaks's two branches (361 chorales, 8 drivers), frozen`. Push, check the refs. Record its hash: **freeze 2**.
2. Stage exactly `OPEN_ITEMS.md`, `open_items/OI-131.md`, `open_items/OI-386.md` to `open_items/OI-397.md`,
   `open_items/register_check.json`, `tools/audit/nongating_apparatus_rows.json` and
   `records/cowork/audit_bundle47/closing_oi_rows_2026_12_21.md`, each by its path; `git diff --cached --stat` shows
   those seventeen and no other. Commit with the subject `record: OI-386 to OI-397 and a note on OI-131, the rows
   paste 2 proposed (ruled 2026-12-21, 11:45)`, push, check the refs. Record its hash: **the register commit**.

**Then read the rest of this file**, from the heading "After freeze 2".

## C. The brief of the blind batch 4.C2

You are a blind batch. Read nothing of this file but this section: its other sections speak of later steps,
which you do not see. If your context is compacted, re-read what the blind dispatch says to re-read, and this §C again
by the line range your brief gives. **Do your batch exactly as the blind dispatch's §4 does a row batch**
(`records/cc/instructions/cc_instruction_audit_bundle47_blind_2026_12_20.md`, lines 1 to 771: its banner, §0, §1 and
§2's reads, and its §4, with the session's first checks and acts not yours), **with these substitutions**, which win
where they differ from that dispatch:

1. **The row list** is `tools/audit/specaudit/bundle47_closing_rows.csv` (the blind pass's columns), wherever that
   dispatch says `tools/audit/specaudit/bundle47_rows.csv`: seven rows, lines 2 to 8, of one file,
   `src/composing/analysis/engravingbridge/phraseboundaryview.cpp`, in two units. The blind pass's row list, and
   everything under `tools/audit/` but this row list and the three tag tables that dispatch's §2 names, are not read.
2. **Your folder** is `tools/audit/specaudit/bundle47_closing/4.C2/`, wherever that dispatch says
   `tools/audit/specaudit/bundle47/B/`; you write only `verdicts.csv` and `findings.csv` there, in that dispatch's §4
   form. **Finding ids** are `F-4.C2-<n>`.
3. **The check** is `python -I records/cowork/audit_bundle47/closing_blind_check.py --repo . --commit HEAD --batch
   4.C2 --out tools/audit/specaudit/bundle47_closing/4.C2`, run until it exits 0 (it is the blind pass's check,
   pointed at this row list; its last line reads as that dispatch's act 3 says for a row batch).
4. **The portion's layer** is `voice-leading` (portion 4), and the standard is what the blind dispatch says for
   portion 4. **The part** is `unit` (rows of units added to this portion whole, judged like part `outside`). Who
   counts as a reader: as that dispatch's §4 says for portions 4 to 6. **A search for a caller, reader or writer is
   made with `git grep`** (over `src/` and `tools/` outside `tools/audit/`), never with the Grep tool, which skips
   nine tracked files.
5. **What you read**: that dispatch's §2 list, with these substitutions; nothing under `records/` but the two
   instructions this brief names; nothing under `tools/audit/specaudit/` but this row list and the tag tables; and no
   scratch folder but your own. Do not commit. Return the check's last line verbatim, any file you opened outside
   these reads, any text loaded into your context that you did not ask for, and any STOP.

## R. The brief of the review batch 4.C2

Do batch 4.C2 as **paste 2's §5 does a catch-up review batch** (paste 2 lines 549 to 660, with its §7, lines 811 to
828, for the tables' form), with these substitutions:

1. **The rows** are the seven of `tools/audit/specaudit/bundle47_closing_rows.csv` (lines 2 to 8), their blind
   verdicts and findings those of `tools/audit/specaudit/bundle47_closing/4.C2/` frozen at freeze 1. The **REVIEW
   types** are the fifteen of a batch of portion 4 (paste 2's §0: DT-1, DT-2, DT-6, DT-8, DT-9, DT-10, DT-17, DT-19,
   DT-21, DT-22, DT-23, DT-28, DT-29, DT-30, DT-31), each as `git show <freeze 1>:DEFECT_TYPES.md` states it: **read
   the catalogue at freeze 1**, not on disk (the disk copy carries types added after this pass).
2. **Matching:** a hit is matched against the blind pass's findings (all thirty batches, `git show <freeze
   1>:tools/audit/specaudit/bundle47/<batch>/findings.csv`), the catch-up findings (`bundle47_catchup/<p>.C1/`) and
   the closing findings `F-4.C2-<n>`. `covered_by` may name any of them. Hit ids are `H-4.C2-<n>`.
3. **Owed items:** none from the Cowork side. Paste 2's §5 item 6 does not apply.
4. **The tables**, in `tools/audit/specaudit/pass2_bundle47/4.C2/`: `catalog.csv` (fifteen lines, `kind` `REVIEW`,
   `rows_checked` `7`, `script` `-`), `hits.csv` and `disagreements.csv`, in paste 2's §7 form. Check with
   `python -I records/cowork/audit_bundle47/closing_pass2_check.py --repo . --commit <freeze 1> --piece 4.C2 --out
   tools/audit/specaudit/pass2_bundle47/4.C2`, until it exits 0.
5. **Arm** by paste 2's rule 8, for portions 4 to 6. Trace the callers of both functions with `git grep <freeze 1>`
   over `src/` and `tools/` outside `tools/audit/`, and say in the hit's `text` what the search found.

## P. The brief of K2P: the predictions

Write `tools/audit/specaudit/p4_closing/predictions.csv` (`address,population,prediction,reason`, one header, UTF-8,
LF, Python's `csv` module): one line for each of the two branch rows of `tools/audit/specaudit/bundle47_closing_rows.csv`
(`src/composing/analysis/engravingbridge/phraseboundaryview.cpp:261:branches:1` and `:276:branches:1`) and each
population `C` and `D`: four lines. `prediction` is `DEAD` (the condition is never evaluated in that population),
`ALWAYS-TRUE`, `ALWAYS-FALSE` or `MIXED`; `reason` is one sentence from the code. **The populations** are exactly the
commands in the docstring of `records/cowork/audit_p4/p4_run_closing.py`: C runs every chorale of
`tools/dcml/bach_chorales/MS3/` with `--preset Baroque --dump-fullspine`; D runs the eight drivers that file names, as
their lines of `tools/audit/specaudit/p4_bundle47/drivers.csv` give them. Read the code at the landing commit (`git
show <the landing commit>:<path>`; `git grep <the landing commit>` for callers): `pickPeaks`, its caller
`computePhraseBoundaryProfile`, that function's callers in `tools/batch_analyze.cpp` under the options the commands
use, and what `strength` holds there (how many entries a chorale gives, and whether it can be empty). Do not run
batch_analyze. Then run `python -I records/cowork/audit_p4/p4_check_closing.py --repo . --commit HEAD --pre --out
tools/audit/specaudit/p4_closing; echo "exit:$?"` until it exits 0.

## K3. The brief of the pickup check

**The question** (paste 2's report, §10.4, and its self-check of 7.9, point 21): `tools/compare_analyses.py`'s
`_dcml_time_spans` resolves a When in Rome label, which has no absolute tick, through `_build_measure_anchors` and
`_dcml_tick_for` from our regions' `measureNumber` and `beat`. The comment above `EXTRAPOLATION_BEATS_PER_MEASURE` (lines 248 to
252) says our regions start at measure 1 while When in Rome numbers the pickup 0. The joint
writer of batch_analyze numbers measures from the joint piece's events (`tools/batch_analyze.cpp`, near lines 4740 to
4743; `src/composing/analysis/joint/jointfactadapter.cpp` lines 173, 244 and 272). If the joint arm numbers the pickup
0, a label `m0 b3` of a 3/4 chorale lands on the next label's start instead of tick 0.

1. **Find the grader's own path.** The When in Rome grader is `tools/a8_rebaseline_measure.py`: it loads the
   regions with `dcml_parser.load_wir_regions` (its line 390) and resolves them with `compare_analyses._dcml_time_spans`
   (line 234) and `align_dcml_regions` (line 276), on the outputs `tools/run_bach_preset.py` writes. Read both for how
   each arm's output is made (`run_bach_preset.py`'s batch_analyze arguments, with and without `--joint-inference`)
   and graded, and use those same functions; re-implement nothing.
2. **The chorale:** the first `.mscx` file of `tools/dcml/bach_chorales/MS3/` in sorted order whose name begins
   `001`, and its When in Rome file as the grader finds it. Read its analysis file's first lines: the meter, and the
   labels of measures 0 and 1.
3. **The prediction, before any run:** write `tools/audit/specaudit/bundle47_closing/pickup/prediction.md`, its first
   line `date -Iseconds`'s output, then for each arm (joint, default) the tick you expect the resolver to give each
   label of measures 0 and 1, the true tick of each (from the score: the pickup's first note is tick 0; a full
   measure's length from the meter, 480 ticks a quarter), and why.
4. **The runs:** batch_analyze on that chorale twice, each output to your scratch folder, with the arguments
   `run_bach_preset.py` gives each arm (the joint arm with `--joint-inference "$(cygpath -am tools/joint_estimator)"`);
   then a short script in your scratch folder that imports the grader's modules (`sys.path` set to `tools/`), loads
   each output with `compare_analyses.load_analysis` and the When in Rome regions with the grader's loader, and
   writes `tools/audit/specaudit/bundle47_closing/pickup/pickup.csv`
   (`arm,label,wir_measure,wir_beat,resolved_tick,true_tick,ours_first_measure,ours_first_tick`, one line per arm and
   When in Rome label of measures 0 to 2, Python's `csv` module, LF), using `_build_measure_anchors`,
   `_infer_ticks_per_beat` and `_dcml_time_spans` exactly as the grader calls them.
5. **The result:** write `tools/audit/specaudit/bundle47_closing/pickup/result.md`: the commands run, their exits,
   what the table shows against the prediction, and whether the misplacement reaches the graded number (which grader
   metrics use `_dcml_time_spans` for When in Rome: name the functions). Its **last line** is one line, holding none of `|`, `"`, `` ` `` and `$` (act 6 passes it in a shell argument):
   `pickup check: joint arm m0 b<b> -> tick <t> (true <u>); default arm -> tick <t2> (true <u>); misplaced on the
   joint arm: <YES or NO>; <one short clause on reach>`. A run's crash is a result, not a STOP: say so in that line.

## After freeze 2

### Act 10 — remove the counter (the session)

`git revert --no-edit <the instrument commit>`, push. Then `git diff <the start commit> HEAD -- src/
tools/batch_analyze.cpp` must print nothing (into a scratchpad file; read it); otherwise STOP. Rebuild `batch_analyze`
and run the regression script as first check 8: its last line must equal first check 8's. Record the revert's hash.

### Act 11 — land the Cowork records (the session)

Stage exactly these files, as they are on disk (their blobs are first check 5's; check each again with `git
hash-object` before staging): `DEFECT_TYPES.md`, `records/cowork/progress.md`, `records/cowork/rulings/cowork_rulings_log.md`,
`records/cowork/audit_bundle47/pass2_adjudication_bundle47_2026_12_21.md`,
`records/cowork/audit_bundle47/pass2_adjudication_bundle47_2026_12_21.csv`,
`records/cowork/audit_bundle47/grep_trap_recheck_bundle47_2026_12_21.md` and
`records/cowork/audit_p4/p4_judgment_bundle47_2026_12_21.md`. `git diff --cached --stat` shows those seven and no
other. Commit with the subject `record: paste 2's adjudication and P4 judgment, the sign-off of portions 4 to 7
(2026-12-21, 11:45), the Grep-trap re-check, and problem types DT-33 to DT-37`, push, check the refs. Then `python
tools/audit/size_cap_check.py; echo "exit:$?"`: exit 0. Record the hash: **the records commit**.

### Act 12 — the self-checks, four in one message

Start four fresh subagents (`model: opus`) in one message. For K1: "Read `docs/rules/self_check.md` and carry out
`CLAUDE.md`'s self-check on the blind batch 4.C2's frozen tables in `tools/audit/specaudit/bundle47_closing/4.C2/`,
judged by `records/cc/instructions/cc_instruction_audit_bundle47_closing_2026_12_21.md` §C (lines 317 to
344) and the blind dispatch's lines 1 to 771, and the code each line cites; search with `git grep`; open nothing
under `tools/audit/specaudit/pass2_bundle47/` or `tools/audit/specaudit/p4_closing/`. Change no table and write no
file. Return each point: the line it concerns and what you would now say of it." For R, K2P and K3, each: "Read
`docs/rules/self_check.md` and carry out `CLAUDE.md`'s self-check on piece <P>'s frozen files (<its folder or file>),
judged by `records/cc/instructions/cc_instruction_audit_bundle47_closing_2026_12_21.md` (its §R, §P or §K3) and the
code each line cites, with the catalogue read at freeze 1 for R and the counts in
`tools/audit/specaudit/p4_closing/fires.csv` for K2P; search with `git grep`. Change no table and write no file.
Return each point: the line it concerns and what you would now say of it."

### Act 13 — the report, and its commit (the session)

Write `records/cc/reports/cc_report_audit_bundle47_closing_2026_12_21.md`: the start time and the Python version;
each first check's result; the processor count and K; the hashes of the start, landing, freeze 1, instrument, freeze 2,
register, revert and records commits; each check's last line, verbatim (act 3, act 7 step 6, act 8, act 6's register
checks); the seven rows' blind verdicts and findings, by row; the review's hits, each with its `covered_by` or proposed
class, and any disagreement; the P4 counts per row and population against the predictions, verbatim from the check's
`COUNT` lines; every run with a non-zero exit or time-out; K3's result line and what `pickup.csv` shows; the four
self-checks' points, each with the line it concerns; every departure from this instruction. Commit it alone (subject
`report: the closing run of portions 4 to 7`), push, check the refs.

### What this run does not do

It fixes no code (the findings go to the fix plan, ruled 2026-12-21, 11:45), changes no frozen table of an earlier
pass, writes no open-items row but OI-386 to OI-397 and the note on OI-131, and does not reopen the sign-off of
portions 4 to 7: a finding of the closing run goes to the fix plan.
