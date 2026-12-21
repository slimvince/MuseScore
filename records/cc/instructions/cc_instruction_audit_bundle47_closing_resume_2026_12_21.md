# CC instruction: resume the closing run of the audit's portions 4 to 7 from its act 7 step 5 (the P4 count), with the self-checks started at once

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** The closing run
> (`records/cc/instructions/cc_instruction_audit_bundle47_closing_2026_12_21.md`, named below **the closing
> instruction**) stopped at its act 7 step 5: `records/cowork/audit_p4/p4_run_closing.py` named each chorale's scratch
> folder after the file, and Windows drops the trailing dots of `090 Hast du denn, Jesu, dein....mscx` and `216 Es ist
> genug, so nimm, Herr....mscx` from a folder name (report `c5de112d2d`). The script now names the folders `001` to
> `361` by sorted order; nothing else in it changed. This instruction does what is left: the count, freeze 2, the
> register commit, the counter's removal, the Cowork records, the four self-checks and a report.
> **Parallel by design** (the user's rule of 2026-12-18, 22:28): three of the four self-checks (K1, R, K3) need nothing
> that is left, so they start in act 2, in one message, and run while the session re-applies the counter, builds and
> counts; K2P's self-check needs the counts, so it starts as soon as they exist (act 5). The session writes no verdict,
> hit or prediction.
>
> **Checked before release by the writer:** the fixed runner was run on a clone with a stand-in batch_analyze and 361
> stand-in chorales on Linux, two of them with the two real names (Linux keeps trailing dots, so this shows the
> runner works; the fix holds on Windows because no folder is named after a file any more): 361 folders `001` to `361`, `runs.csv` naming each chorale
> by its file name, and the P4 check passing on its output. Every blob below was read on the computer.
> **Fresh reader's check:** RECORDED, 2026-12-21: a fresh reader checked the commit facts (the revert re-applies the
> counter without conflict, the sites hold), the runner's fix, every reference into the closing instruction and every
> file's single commit, and found four points of the first kind (act 11's blob table, act numbers across the two files,
> the self-checks' reads of tables, `sites.csv` correction against rule 1) and eight wording points; all corrected.

**This instruction's path** is `records/cc/instructions/cc_instruction_audit_bundle47_closing_resume_2026_12_21.md`.
Read the closing instruction whole before first check 0 (its two-part reading does not apply now), and do its §2
reads. **Act numbers** without a file named are this file's; inside a closing act quoted "as written", its act numbers
are the closing instruction's, except that its "act 10" (removing the counter) is this file's act 6.

## 1. Rules

1. **The closing instruction's rules 1 to 6 apply** (its lines 50 to 87), with "this instruction" meaning both files,
   and these additions. **No table of the closing run is changed**, frozen or not: R's three tables and `sites.csv`
   are committed as they are on disk now (first check 5), whatever a self-check finds. A self-check subagent reads
   code under `src/` and `tools/` outside `tools/audit/` only through `git show 5549fcf724:<path>` and `git grep
   5549fcf724`, never with the Read or Grep tool, since the session changes the working tree while it runs; it reads
   the tables under `tools/audit/specaudit/` on disk with the Read tool. It writes only in its own scratch folder
   `<scratchpad>/SC-<piece>/`, never in the repository, and runs no build and no batch_analyze. **A problem in
   `sites.csv`** found by the P4 check is a STOP (this rule wins over the closing act 7 step 6's "correct and run
   again").
2. **A STOP after act 3's revert command** (which commits at once) removes the counter first, as this file's act 6
   does. A revert that fails: `git revert --abort; echo "exit:$?"`, then STOP.
3. The four self-checks are the closing instruction's act 12 briefs (its lines 439 to 452), word for word, with the
   source rule of item 1 added.

## 2. First checks, by the session, in order; any that fails is a STOP

0. `date -Iseconds; echo "exit:$?"` and `python --version; echo "exit:$?"`: write both in the report.
1. This file's banner records the fresh reader's check and does not read `PENDING`.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `c5de112d2d9f9534bd4ebe654c7cba745550043a`, and
   `git log -1 --format=%s` begins `report: the closing run of portions 4 to 7 (stopped at act 7 step 5`. Write it in the
   report: **the resume start**. The closing run's commits are: start `10f6d91245`, landing `fa09697d9a`, freeze 1
   `5549fcf724`, its instrument commit `8b1a1fbd12`, its revert `8a574ed990`, its report `c5de112d2d`.
3. `python tools/audit/size_cap_check.py; echo "exit:$?"` and
   `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"` each exit 0.
4. `git hash-object -w` on this instruction: write its result in the report.
5. `git hash-object` gives these blobs on disk, each in its own call:

| Path (on disk) | State | Blob |
|---|---|---|
| `records/cowork/audit_p4/p4_run_closing.py` | modified (the fix) | `f8d26348e37e2929ce4a8be356fcfb5f4f8623e1` |
| `tools/audit/specaudit/pass2_bundle47/4.C2/catalog.csv` | new (R's) | `944b051be31d6fc10ac438432e6d4b44da052ee4` |
| `tools/audit/specaudit/pass2_bundle47/4.C2/disagreements.csv` | new (R's) | `c5683b3928f11ff67fb9b52e333cccce1ab9733e` |
| `tools/audit/specaudit/pass2_bundle47/4.C2/hits.csv` | new (R's) | `de5983e5ec54344953e9497173d8d678478578a0` |
| `tools/audit/specaudit/p4_closing/sites.csv` | new | `a88ce02b79d6f08ed0eff690b478c4d872302fce` |
| `OPEN_ITEMS.md` | modified (act 6) | `eeff49fa883cebbd829530a00aacc1a05c2837b7` |
| `open_items/OI-131.md` | modified (act 6) | `fa95e741170cad564e3c3a7d7f2f0512f4f935ca` |
| `open_items/register_check.json` | modified (act 6) | `f1518c9fee257e9f532023250a9a52d3b58891d8` |
| `tools/audit/nongating_apparatus_rows.json` | modified (act 6) | `d73f2cc9d565859e63ac7d42695f9938bbd460f4` |
| `open_items/OI-386.md` | new (act 6) | `95759237cd9b5d7594e6df67ff908f6f0b08c033` |
| `open_items/OI-387.md` | new (act 6) | `a72ee8a242fbc3bd03b133e1167af6e3d9349034` |
| `open_items/OI-388.md` | new (act 6) | `1e01b081402a9c38063992cb6a8dc8b520606993` |
| `open_items/OI-389.md` | new (act 6) | `e6d40688b8cc7599823196e541a3749295cfb81d` |
| `open_items/OI-390.md` | new (act 6) | `4bfd65abbf17f943d5c3c09679b772a75fef1fb4` |
| `open_items/OI-391.md` | new (act 6) | `6d895f6e33b18539b8398142e82832a430d2dfa4` |
| `open_items/OI-392.md` | new (act 6) | `f291fb3d1cc44087750d4fc3c6532ff083bd8176` |
| `open_items/OI-393.md` | new (act 6) | `bcf96c416a9d861f49896643a755bdd32e01a78a` |
| `open_items/OI-394.md` | new (act 6) | `e18d5dd579be2aa921e5c8bbb75f447c05fbea43` |
| `open_items/OI-395.md` | new (act 6) | `3877ef63d68ee9e6206b70578047504dc694b2cf` |
| `open_items/OI-396.md` | new (act 6) | `ec9c781076020900278afeb6cca28e230ee20886` |
| `open_items/OI-397.md` | new (act 6) | `76939315ecb04ef9d269f263feccc2e7102d3ea9` |
| `records/cowork/audit_bundle47/closing_oi_rows_2026_12_21.md` | new | `4b748b0834032f8490e88e9b16f61fb79c08f4df` |
| `DEFECT_TYPES.md` | modified | `1cc8306a04e74cc4e046d93bf4008927699b54ac` |
| `records/cowork/progress.md` | modified | `801d45c2d4e6cb8cabd41b95796625efdff01bea` |
| `records/cowork/rulings/cowork_rulings_log.md` | modified | `2420827fb1ba00f73e65ad9e91feee0d1eb20502` |
| `records/cowork/audit_bundle47/pass2_adjudication_bundle47_2026_12_21.md` | new | `722a7d888e63f08dcb976f67ddc401cf523446a6` |
| `records/cowork/audit_bundle47/pass2_adjudication_bundle47_2026_12_21.csv` | new | `3c0314ac21e8f19e2a9445e085a30173d229ae2a` |
| `records/cowork/audit_bundle47/grep_trap_recheck_bundle47_2026_12_21.md` | new | `57bea5f075fca6d8c8700c6c53a0ea5d56b8be14` |
| `records/cowork/audit_p4/p4_judgment_bundle47_2026_12_21.md` | new | `da7f8566bd204dec25bc0af213d6ed2c50fd0dab` |
| `records/cc/instructions/cc_instruction_audit_bundle47_closing_2026_12_21.md` | committed (the closing instruction) | `b307f0db9771aae6e96489e53ce561d7e851676a` |

6. `git ls-files -m` lists exactly `DEFECT_TYPES.md`, `OPEN_ITEMS.md`, `open_items/OI-131.md`,
   `open_items/register_check.json`, `records/cowork/audit_p4/p4_run_closing.py`, `records/cowork/progress.md`,
   `records/cowork/rulings/cowork_rulings_log.md`, `tools/audit/nongating_apparatus_rows.json` and
   `tools/audit/claude_md_finer_archive.json` (not yours, never staged); `git ls-files -o --exclude-standard -- src/
   tools/ records/ OPEN_ITEMS.md open_items/` lists exactly this instruction, the files of check 5's table whose state
   begins `new`, and the two strays the closing instruction's first check 6 names (never staged).
7. **The processor count:** `echo "$NUMBER_OF_PROCESSORS"`; **K** is that number less 2, at least 1 and at most 8.
8. `git diff 10f6d91245 HEAD -- src/ tools/batch_analyze.cpp` prints nothing (into a scratchpad file; read it). Build
   `batch_analyze` and run the regression script as the closing instruction's first check 8 says (in the background,
   waited for): its last line reads `batch_analyze regressions passed`. Record it: **the regression line**.
9. The waiting work still passes its checks, each in its own call: `python -I
   records/cowork/audit_bundle47/closing_pass2_check.py --repo . --commit 5549fcf724 --piece 4.C2 --out
   tools/audit/specaudit/pass2_bundle47/4.C2; echo "exit:$?"` (exit 0); `python tools/audit/register_lint.py; echo
   "exit:$?"` (exit 0, 397 row IDs); `python tools/audit/index_status_lint.py --check; echo "exit:$?"` (exit 0);
   `python tools/open_items_split_check.py > "<scratchpad>/oisc.txt" 2>&1; echo "exit:$?"` (exit 0, its last line
   beginning `OVERALL PASS`, and `open_items/register_check.json` still check 5's blob); `python
   tools/audit/gen_nongating_apparatus_rows.py --check; echo "exit:$?"` (exit 0, `... over 257 open rows)`).

## 3. The acts, in order

### Act 1 — land this instruction and the fixed runner

Stage exactly this instruction and `records/cowork/audit_p4/p4_run_closing.py`, each by its path; `git diff --cached
--stat` shows those two and no other. Commit with the subject `record: resume of the closing run of portions 4 to 7,
and the P4 runner's fix for chorale names ending in dots`, push, check that the refs agree. Record its hash: **the
resume landing**.

### Act 2 — three self-checks in one message (the session starts them)

Make `<scratchpad>/SC-K1/`, `<scratchpad>/SC-R/` and `<scratchpad>/SC-K3/`. Start, in one message, three fresh
subagents (`model: opus`) with the closing instruction's act 12 briefs (rule 3; "frozen" there means frozen now or committed unchanged at freeze 2; "write no file" allows its own
scratch folder) for K1 (the blind batch's tables in
`tools/audit/specaudit/bundle47_closing/4.C2/`), R (`tools/audit/specaudit/pass2_bundle47/4.C2/`, on disk, not yet
committed) and K3 (`tools/audit/specaudit/bundle47_closing/pickup/`), each told its scratch folder and that it reads
code only at `5549fcf724` (rule 1). Do not wait for them: go on with act 3.

### Act 3 — the counter again

`git revert --no-edit 8a574ed990; echo "exit:$?"`: this re-applies the closing run's instrument commit `8b1a1fbd12`
(the three files of its act 7 step 1, with pickPeaks's two wraps). Then `git diff 8b1a1fbd12 HEAD -- src/
tools/batch_analyze.cpp` prints nothing (into a scratchpad file; read it), else STOP. Build `batch_analyze` (in the
background, waited for) and run the regression script with no `AUDIT_P4_FIRE_OUT` in the environment: its last line
must equal the regression line, else STOP. Push, check the refs. Record its hash: **the instrument commit**.

### Act 4 — the count and its check

1. The closing instruction's act 7 step 5, as written (in the background, waited for, `--k <K>`), with the fixed
   runner and a `<scratchpad>/K2/` that is new and empty (the runner sums every count file it finds there). It exits 0 and writes `runs.csv` and `fires.csv` in `tools/audit/specaudit/p4_closing/`.
2. The closing instruction's act 7 step 6, with `--instrument <the instrument commit of act 3>` and `--predictions
   5549fcf724`, read as written there (a run's own non-zero exit or time-out is listed, not a STOP). The sites in
   `sites.csv` were found in the closing run's wrapped file, which act 3 restores byte for byte.

### Act 5 — K2P's self-check, then freeze 2 and the register commit

1. Make `<scratchpad>/SC-K2P/` and start one fresh subagent (`model: opus`) with the act 12 brief for K2P
   (`tools/audit/specaudit/p4_closing/predictions.csv`, against `fires.csv`). Do not wait for it.
2. **Freeze 2:** the closing instruction's act 9 step 1, as written (R's three tables and `sites.csv`, `runs.csv`,
   `fires.csv`; subject as there). Record its hash: **freeze 2**.
3. **The register commit:** the closing instruction's act 9 step 2, as written (seventeen files; subject as there).
   Before staging, `git hash-object` on `OPEN_ITEMS.md`, `open_items/register_check.json` and
   `tools/audit/nongating_apparatus_rows.json` still gives check 5's blobs. Record its hash: **the register commit**.

### Act 6 — remove the counter

The closing instruction's act 10, as written: `git revert --no-edit <the instrument commit of act 3>`, push; `git
diff 10f6d91245 HEAD -- src/ tools/batch_analyze.cpp` prints nothing; rebuild `batch_analyze` (background, waited for)
and run the regression script: its last line equals the regression line. Record the revert's hash.

### Act 7 — land the Cowork records

The closing instruction's act 11, as written (seven files; subject as there), except that the blobs are **this
file's** first check 5 (`records/cowork/progress.md` is `801d45c2…` now, not the closing table's `ed12490b…`), then
`size_cap_check.py`: exit 0. Record its hash: **the records commit**.

### Act 8 — the report

Wait for the four self-checks. Write `records/cc/reports/cc_report_audit_bundle47_closing_resume_2026_12_21.md` as
the closing instruction's act 13 says, for what this run did: the first checks; K; the hashes of the resume start,
the resume landing, the instrument commit, freeze 2, the register commit, the revert and the records commit; act 4's
runner line and the check's `COUNT` lines and last line, verbatim, with every run of non-zero exit or time-out; the
counts per row and population against the predictions; the four self-checks' points, each with the line it
concerns; every departure. Commit it alone (subject `report: the resume of the closing run of portions 4 to 7`), push,
check the refs.

### What this run does not do

It changes no table of the closing run, writes no open-items row but those already on disk, fixes no code, and does
not reopen the sign-off of portions 4 to 7.
