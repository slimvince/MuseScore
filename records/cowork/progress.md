# Progress — the one current-state file (overwritten each time)

The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git. The full text before the consolidation of 2026-12-11
is `records/cowork/progress_full_before_consolidation_2026_12_11.md`.

**A new session's first act is `device_stage_files` on this file, then the Read tool; no device shell before it.**
**Working-tree files are read as staged copies through the Read tool, never with `cat`, `sed`, `grep`, `wc`, `awk`,
`head`, `tail` or `diff` in either shell, container copies included** (`docs/rules/conventions.md` lines 375 to 416).
The device shell is for git object queries (`git hash-object`, `git rev-parse`, `git cat-file`, `git ls-tree`, `git show
<hash>:<path>`, `git grep` on `HEAD`, `git diff <blob> <blob>`), `git ls-files -m` and `git ls-files -o`, `stat` for the
session-start comparison, and running scripts. **No `git status` in any form and no `git diff` of the whole tree
there.** The device has no scratch folder and `/tmp` there is not writable: a file the shell writes goes beside the
records it serves. **A line range or a count put into a reader's brief is read at its object first.** A file given to
a subagent is staged first and given by its staged path. Edit on a container copy with the Edit tool, land with
`device_commit_files` guarded by the device file's modification time, prove by `git hash-object` on both sides. Do not
list the repository's root folder or `records/cowork/handoff/`. For a file not in git, a heading list is printed by a
short Python script over the staged copy; to find passages, a Python script may print line numbers only, never content.
`git ls-files -o` on a whole folder lists ignored files too and is slow on the device: name the folders. The
modification time in milliseconds for the landing guard: `stat -c '%.3Y' <path>` on the device, not a folder listing.

## State (session of 2026-12-15 from 10:09, `claude-opus-5-5`)

- **At this session's start** [checked on the device]: `HEAD`, `master` and `origin/master` at `70537e5271…`; the three
  comparison files equal the values below, size and modification time; none read. The ten target files at H4's start
  blobs on disk and at `HEAD` [checked: `git hash-object` and `git rev-parse`].
- **The dispatch for the *figure* edit list is written and checked**:
  `records/cc/instructions/cc_instruction_reserved_word_figure_run_2026_12_15.md`, for Claude Code on Sonnet, effort
  medium. It lands 18 paths (this file, the standing file, the rulings log, the edit list, the 13 files of
  `records/cowork/reserved_words/`, the dispatch), does H8 with a four-line script (`CLAUDE.md` raw `7fb07b86…`, 13,354
  bytes, 175 carriage returns, to `8d7d00d4…` [checked on the device and on a clone]), applies the 189 edits, then
  regenerates `tools/audit/specification_document_set.json` and `tools/audit/period_stratum_split.json`, which records
  the first one's SHA-256 (Z2b), and commits the end guard state only if it differs
  from the start exactly as predicted. Documentation only; no algorithm changes.
- **How the guard runs were predicted** (the dispatch's banner has the full account): the whole run, acts 0 to 3, was
  rebuilt in the Cowork workspace on a clone of the central repository at `70537e5271…` with full history, given the
  device's line endings where listed (1,740 files `git ls-files --eol` shows as `w/crlf`, from two listings of named
  file types and folders the device shell wrote into `scratch_artifacts/`; a whole-tree listing did not finish) [checked by tool]. The clone's start run equals the committed guard state on 60 of 76
  runs; of the 56 runs of the 47 tools in `figure_run_guard_readers.txt`, 47 equal, 3 differ only in path spelling or
  the known boot-pack lag, and 6 not reproducible there were settled at their source (none reads an edited file's
  text under the spellings searched). **Found by the rebuild:** the edits make `specification_document_set.json` stale (it quotes `ARCHITECTURE.md`
  lines 1311 and 8264; counts unchanged), and regenerating it makes the period split stale, hence Z2b with both; `gen_derivation_boot_pack.py --check` moves nine render lengths
  (passing); `gen_cluster_dispositions.py --verify` (failing) loses five register quotes (standing file, Owed item 20,
  new). With Z2b the end run differs from the start in exactly those two runs' stdout (`cmp_predicted.py` exit 0) —
  the rebuild's last pass ran with this file, the standing file and the dispatch as handed over.
- **Carried, unchanged:** the committed `guard_state.json` lags the live run in three informational lines of
  `gen_derivation_boot_pack.py --check` (the dispatch's Z3 ends that, if its prediction holds);
  `tools/audit/claude_md_finer_archive.json` is listed as modified (`git ls-files -m`), not touched. The user may
  delete `scratch_artifacts/fw_f978eba6f8.tmp_md`, `fw_7714418649.tmp_md`, `figure_run_gs_head.json`,
  `figure_run_gs_live.txt`, and this session's `figure_run_crlf_md.txt`, `figure_run_crlf_other.txt`,
  `figure_run_expected_blobs.txt`, `figure_run_sizecap.txt`, `figure_run_upstream.txt` and `figure_run_pin.txt`.
- **Owed, not placed:** the measurement-design file's citations of its own lines may be stale after the move of the
  checking records (the list's §3); the five register quotes (Owed item 20).
- **Not yet committed:** this file, the standing file (item 19 brought up to date, item 20 added), the rulings log, the
  edit list, `records/cowork/reserved_words/` and the dispatch. The dispatch's act 1 lands them first.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- Their modification times at this session's start: 1795856653, 1796750283, 1796597307 [checked: `stat` on the
  device].
- **Errors of this session, classed:** no degradation tell found. Slips against the shell rule: `grep` on container
  copies twice (the line-ending list, the dispatch draft); a whole-tree `git ls-files --eol` on the device timed out
  (the rule says to name folders); one file written into `records/cowork/reserved_words/` on the device, then moved
  to `scratch_artifacts/`. Caught before landing: the five register quotes first filed under Owed item 18, which is
  about anchors; corrected at the standing file. A second rebuild found that Z2b as first written (the document set
  alone) left the period split stale, a check passing at the start and failing at the end; Z2b now carries both.

## Next

1. **Claude Code runs the dispatch** (Who does what, step 1).
2. **A new Cowork session checks its report** at the git objects: the commits Z1, Z2, Z2b and Z3 (and Z1b if it
   landed), the ten target blobs, and whether act 3 matched the prediction; then writes this file.
3. Then the L3 gaps of OQ-M26 (1), (2) and OQ-M27 as an L3 act with its own surface (Owed item 16), when the user
   places it.

## Who does what

1. **Now: the user** starts a new Claude Code session on Sonnet (`claude-sonnet-5-5`), effort medium, in `C:\s\MS`,
   and pastes exactly:
   "Read and execute `records/cc/instructions/cc_instruction_reserved_word_figure_run_2026_12_15.md`. Your first tool
   call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with
   it. Then follow the order it gives."
   Wait until it has written its closing message (the run takes roughly half an hour: two guard runs of up to ten
   minutes each). Do not edit any file in `C:\s\MS` while it runs.
2. **Then the user** starts a new Cowork session on Opus (`claude-opus-5-5`), effort medium [judgment: checking a report
   against predicted values at the git objects], attached to `C:\s\MS`, and pastes:
   "C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section. Your first act is to stage that file with
   device_stage_files and read the staged copy with the Read tool; use no device shell before you have read it."
3. This session writes nothing further once the user has acted on this handover; it answers questions from what it
   has read.
