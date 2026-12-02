# CC report — the regeneration run of a6826368d5

> Run by Claude Code (`claude-opus-5-5`) on 2026-12-02 under
> `records/cc/instructions/cc_instruction_regeneration_after_admission_statement_2026_12_02.md`. Every value below was
> read at its object in this session with the command named beside it. No recommendation is written anywhere in this
> report or in any file this run wrote.

## 1. First checks, the pin, the session-start read, the landing set

**Check 0, the banner.** It records a check by the Cowork sitting whose handoff entry is 1431, which is not the writer
(1430), and no correction follows it. Held.

**Check 1, the start time.** `date -Iseconds` printed `2026-12-02T23:26:37+01:00`.

**Check 2, the tip** (Read tool on the three reference files). `.git/HEAD` reads `ref: refs/heads/master`;
`.git/refs/heads/master` and `.git/refs/remotes/origin/master` both read `5c5ec2588c4cbdfe20abad9a283b44189b1bed24`,
which is the expected hash and is recorded as the start commit. Held.

**Check 3, the pin.** Declared departure, as the instruction itself orders: the file was read before it was pinned.
`git hash-object -w records/cc/instructions/cc_instruction_regeneration_after_admission_statement_2026_12_02.md`
printed `79e44496e68fce7d5d1cabf53b55c2c354e1ab55`. Immediately before act 1, `git hash-object` on the same path
printed the same blob, so the file was unmoved.

**Check 4, the working tree.** `python tools/audit/changed_paths.py`, written to the scratchpad and read with the Read
tool, reported 405 changed path records.
- **The landing set (eight paths):**
  - `records/cowork/handoff/cowork_rules_and_plan_in_force.md` (tracked, modified)
  - `records/cowork/handoff/cowork_handoff_entry_one_thousand_four_hundred_twenty_nine.md` (untracked)
  - `records/cowork/handoff/cowork_handoff_entry_one_thousand_four_hundred_twenty_nine_log.md` (untracked)
  - `records/cowork/handoff/cowork_handoff_entry_one_thousand_four_hundred_thirty.md` (untracked)
  - `records/cowork/handoff/cowork_handoff_entry_one_thousand_four_hundred_thirty_log.md` (untracked)
  - `records/cowork/handoff/cowork_handoff_entry_one_thousand_four_hundred_thirty_one.md` (untracked)
  - `records/cowork/handoff/cowork_handoff_entry_one_thousand_four_hundred_thirty_one_log.md` (untracked)
  - `records/cc/instructions/cc_instruction_regeneration_after_admission_statement_2026_12_02.md` (untracked; this file)

  Nothing under `records/cowork/rulings/`, `ratification_surfaces/` or `reading_pass/` was listed, there was no
  `cowork_*.md` file at the repository root, and neither `docs/research_papers/BIBLIOGRAPHY.md` nor
  `docs/research_papers/README.md` was listed as modified. The set holds this file and handoff files, so it held.
- **No STOP path appeared:** there was no other tracked modification under `records/cowork/handoff/` or
  `records/cowork/rulings/`, and no other untracked or modified file under `records/cc/instructions/`.
- **Not landed, not a STOP:** `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`
  (untracked), which §1 check 4 names as not landed. Nothing was listed under `records/cowork/edit_lists/`, and neither
  the lighter applier-run instruction nor the landing-run instruction was listed.
- **Untracked paths elsewhere, all on the expected list:** `scratch_artifacts/` (many files and folders);
  `Claude outputs/`; `Codex research inventory/`; `docs/research_papers/desktop.ini`;
  `docs/research_papers/polyph9-release/`; `docs/research_papers/rowe`; the two PDFs under
  `external resarch summary/`; and `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`. No other untracked
  path was listed.
- **Other tracked modifications:** `tools/audit/claude_md_finer_archive.json` was listed. `git hash-object` on it
  printed `1df4f20771b6782cbb965c293db4d445bc7ec892`, and `git ls-tree 5c5ec2588c… -- tools/audit/claude_md_finer_archive.json`
  printed the same blob, so it is not a modification. `tools/audit/guard_state.json` and
  `tools/audit/changed_paths_establishment.json` were not listed, and no artifact act 3 may rewrite was listed.
  **The recorded set of tracked modifications:** `{records/cowork/handoff/cowork_rules_and_plan_in_force.md}`.

**§2, the session-start read by size.** The newest handoff entry in the landing set is 1431. Its §1, read alone,
records `STATUS.md` 12,041, `DECISIONS.md` 120,603 and `tools/audit/nongating_apparatus_rows.json` 178,066. The four
steps were run for each file, each command in its own call:

| file | `git rev-parse <start>:<path>` = `git hash-object <path>` | `git cat-file -s` | Grep count of `\r$` | sum | §1 |
|---|---|---|---|---|---|
| `STATUS.md` | `ff151de4e3ada8c213dc080e794438a093c357c1` both | 12,041 | 0 | 12,041 | 12,041 |
| `DECISIONS.md` | `262c97c150468dd674368ff5b53ebc98ac5762d0` both | 119,831 | 772 | 120,603 | 120,603 |
| `tools/audit/nongating_apparatus_rows.json` | `1cfc1ff9eecc1b74ba3d7084dc2a53e77b6721df` both | 175,423 | 2,643 | 178,066 | 178,066 |

All four steps held for all three files, so each was taken as equal and was not read. This route does not read the
modification time, and that is declared. `DEFECT_TYPES.md` was read whole. `CLAUDE.md` was present as a loaded memory
file and was not read again.

## 2. The landing commit and act 2

**The landing commit:** `a6826368d5d0d05ca46e0e2fbe8086651e86ed17`, subject
`record: the Cowork side's writing-side files landed before the regeneration run`. It was pushed; the push printed
`5c5ec2588c..a6826368d5  master -> master`, and `.git/refs/heads/master` and `.git/refs/remotes/origin/master` both read
that hash. `git show --stat` showed eight files: the seven untracked paths added and
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` modified (`24 ++-`), which is exactly the landing set.
`--stat` shortened the long paths with `...`, and each was matched by its visible end.

**After the landing.** `changed_paths.py` was run again. No untracked file remained under `records/cowork/handoff/`,
`records/cowork/rulings/`, `ratification_surfaces/` or `reading_pass/`, there was no `cowork_*.md` file at the root, and
this file was no longer untracked. The only tracked path listed was `tools/audit/claude_md_finer_archive.json`, already
proven equal to its committed blob, so the tracked modifications equal the recorded set less what landed, which is
empty. Held.

**The admitted causes** (`git show --stat <hash>`, each in its own call, in this order):
- `163c5d3982f1d603eb7be575a91c8daa1d07fbc9`: `...c_instruction_applier_run_lighter_2026_11_30.md` and
  `.../edit_list_admission_statement_2026_12_02.md`. These are the two expected paths, matched by visible end.
- `30754a4635de07e95ffab0f84644e4f9a99216e9`: `CLAUDE.md`, `FRAMEWORK.md` and
  `cowork_derived_specification_l2_2026_10_10.md`.
- `5c5ec2588c4cbdfe20abad9a283b44189b1bed24`: `...run_edit_list_admission_statement_2026_12_02.md`, which is the
  expected report path, matched by visible end.

Held. **The admitted paths** are those six paths and the eight paths of the landing commit.

## 3. Act 3, the regeneration

Each command was run in its own call, with its output in the scratchpad. Each diff was taken with
`git diff a6826368d5… -- <artifact>` and read with the Read tool.

| step | tool | `--check` | writing form | second `--check` |
|---|---|---|---|---|
| (a) | `gen_status_batch_bound.py` | 0 | — | — |
| (b) | `gen_evidence_pin_membership.py` | 0 | — | — |
| (c) | `gen_specification_document_set.py` | 1 (`STALE: specification_document_set.json does not re-derive`) | 0 | 0 |
| (d) | `gen_l0_l1_outgoing_population.py` | 1 (`STALE vs the derivation: l0_l1_outgoing_population.json does not re-derive`) | 0 | 0 |
| (e) | `gen_l3_outgoing_population.py` | 1 (`STALE vs the derivation: l3_outgoing_population.json does not re-derive`) | 0 | 0 |
| (f) | `gen_session_start_read_size.py` | 1 (`STALE vs the measurement: session_start_read_size.json does not re-derive`) | 0 | 0 |
| (g) | `gen_defense_share.py` | 1 (`STALE vs the measurement: defense_share.json does not re-derive`) | 0 | 0 |
| (h) | `gen_per_session_reading.py` | 1 (`STALE vs the measurement: per_session_reading.json does not re-derive`) | 0 | 0 |

(h) gave 1, not 2, once (f) had been rewritten, which is what the instruction's writer expected. (b) gave 0. It was not
among the six named as out of date, so its 0 is consistent with the closing message's report.

**The common cause, established at the objects.** `git diff 163c5d3982 30754a4635 -- CLAUDE.md` shows exactly one hunk:
two lines inserted after line 20 (the closing line of principle 6), namely the pointer *"How #6 reads beside parallel
methods behind the one entry to inference is homed at `FRAMEWORK.md` §8.7 …"*. `git cat-file -s` gives `CLAUDE.md` as
162,011 bytes at `163c5d3982` and 162,239 bytes at `30754a4635`, which is +228 bytes. Those two lines contain one `§`,
which is two bytes in UTF-8, so the insertion is +227 characters. So every `CLAUDE.md` line after line 20 moves +2, and
every count of its characters moves +227.

**The movement per artifact, field by field, with the admitted path that caused it:**

- **(c) `tools/audit/specification_document_set.json`.** These five `the_deciding_clauses_located_in_CLAUDE.md`
  citations moved: `rule_(i)_admitted` 472→474, `rule_(i)_not_admitted` 476→478, `rule_(h)_granularity` 454→456,
  `rule_(k)_a_glob_confers_nothing` 498→500, and `rule_(k1)_the_strongest_naming_governs` 504→506. The quoted `text`
  is unchanged. Cause: `CLAUDE.md` (+2 lines, `30754a4635`). Admitted.
- **(d) `tools/audit/l0_l1_outgoing_population.json`.** Only `line_number` fields moved, every one by +2. There were
  11 `admitting_hits` and 34 `recorded_hits`, all inside the record whose `path` is `CLAUDE.md` (artifact lines
  2446–2745); the smallest moved line is 99. The terms, tiers, quoted lines and `recorded_hit_count` are unchanged.
  Cause: `CLAUDE.md` (`30754a4635`). Admitted.
- **(e) `tools/audit/l3_outgoing_population.json`.**
  - The `bytes` of `CLAUDE.md` moved 162,011→162,239 at four places: two item-1 name records, the `named_in_sections`
    record, and `item_2_listed_not_compared_whole`.
  - `item_2.summed_bytes_of_the_distinct_names_that_resolve` moved 835,900→836,128 (+228).
  - In the `CLAUDE.md` hit record (`hits` 20), 20 `line_number` fields moved +2 each (289→291 … 1463→1465); terms and
    lines are unchanged.

  Cause: `CLAUDE.md` (`30754a4635`). Admitted.
- **(f) `tools/audit/session_start_read_size.json`.**
  - `the_reading_of_claude_md.characters` moved 96,851→97,078 (+227).
  - The Guiding principles span moved from 24,809 characters / 280 lines to 25,036 / 282.
  - `the_former_measurement_the_whole_file` moved 160,592→160,819 (+227), and
    `the_repaired_measurement_the_six_session_start_spans` moved 96,851→97,078.
    `characters_the_former_measurement_overstated_by` is unchanged at 63,741, and 160,819 − 97,078 = 63,741.
  - `characters_per_member.CLAUDE.md` moved 96,851→97,078, and `total_characters` moved 229,735→229,962. The other
    three members are unchanged.
  - The two movement rows: `to_total` moved 229,735→229,962; `change_in_characters` moved −137,386→−137,159 and
    −67,097→−66,870; `change_percent` moved −37.42→−37.36 and −22.6→−22.53.

  Cause: `CLAUDE.md` (`30754a4635`). Admitted.
- **(g) `tools/audit/defense_share.json`.**
  - The two denominators moved 96,851→97,078 and 229,735→229,962.
  - The Guiding principles span characters moved 24,809→25,036, and `share_of_this_span` moved 7.11→7.04
    (1,763 / 25,036).
  - `share_of_the_six_session_start_spans` moved 6.91→6.9 (6,695 / 97,078). `share_of_the_whole_ordinary_session_start_read`
    is unchanged at 2.91.
  - Every published clause's `first_line` and `the_line_the_anchor_ends_on` moved +2. The clause counts and characters
    are unchanged.

  Cause: `CLAUDE.md` (`30754a4635`). Admitted.
- **(h) `tools/audit/per_session_reading.json`.** Two causes, each named:
  - **`CLAUDE.md` (`30754a4635`):**
    - The imported `characters_per_member.CLAUDE.md`, `total_characters` and `the_reading_of_claude_md.characters`
      moved 96,851→97,078 and 229,735→229,962.
    - The `CLAUDE.md` further member moved 160,592→160,819, and its six-spans field moved 96,851→97,078; the 63,741
      outside the spans is unchanged.
    - In the finer cut: the Guiding principles span moved 24,809→25,036 (given 24,810→25,037). Principle 6's sub-block
      now runs lines 20–22 at 304 characters (was 20–20 at 77), with a new `text_sha256` and a new `the_opening`
      carrying the pointer line. Every later sub-block's first and last line moved +2.
    - The sums moved: `numbered-principle sub-block` 8,024→8,251, `operative-rule-text` 24,801→25,028 (span) and
      87,859→88,086 (totals), `doubt_defaulted_characters` 24,779→25,006 and 87,204→87,431, and the totals
      96,851→97,078 / 96,857→97,084.
    - Five archive-match `first_line` values moved +2 (49→51, 349→351, 1820→1822, 1559→1561, 1669→1671).
    - The defense-share mirror moved exactly as in (g).
  - **The landing commit (`a6826368d5`, its six handoff entry files):**
    - `the_population_count` moved 1,480→1,486 (+6, the six entry files added).
    - The three latest entries moved from 1423's log and 1422 with its log (added in `18d87997ce`) to 1431's log
      (1,452), 1429 (8,975) and 1429's log (2,447), all added in `a6826368d5d0d05ca46e0e2fbe8086651e86ed17` at unix
      time 1796250442. Their `characters` moved 14,235→12,874 (−1,361).
  - **The derived totals, reconciled by hand from the two causes:**
    - `without_the_injected_copy_of_CLAUDE_md` moved 659,026→657,892, and +227 − 1,361 = −1,134.
    - `with_it` moved 819,618→818,711, which is −1,134 + 227 = −907.
    - `under_ruling_2_of_2026_11_01` moved 722,767→721,633 (−1,134).
    - The Cowork per-sitting total moved 957,406→956,272 (−1,134).
    - The two text fields name 160,819 and 97,078.

  Every moved field is caused by an admitted path. Admitted.

**(i) The re-check.** All eight `--check` runs, in the order (a) to (h), each in its own call, gave exit 0.

**The regeneration commit:** `aece897ab37a2f3164a2227f4b1c4072670029b6`, subject
`record: derived artifacts regenerated after the application commit 30754a4635 and the landing commit`. It was pushed,
and `.git/refs/heads/master` and `.git/refs/remotes/origin/master` both read that hash. `git show --stat` showed the six
artifacts alone: `defense_share.json`, `l0_l1_outgoing_population.json`, `l3_outgoing_population.json`,
`per_session_reading.json`, `session_start_read_size.json` and `specification_document_set.json`. Before staging,
`git hash-object tools/audit/claude_md_finer_archive.json` again printed `1df4f207…`, so it was not staged.

## 4. Departures, declared

1. **The pin came after the read**, as the instruction itself provides (§1 check 3).
2. **One guard refusal, not routed around.** My first staging call for act 1 carried a stray `cat .git/HEAD` in front
   of the `git add`. The guard refused the whole call before anything ran. `.git/HEAD` was then read with the Read tool,
   and the `git add` was issued alone. Nothing was staged by the refused call.
3. **(i)'s eight re-checks went out as eight separate calls in one message**, in the order (a) to (h), so they may have
   run concurrently rather than strictly one after another. Each is a read-only `--check` that rewrites nothing, and
   each gave 0.
4. **The diffs for (e) to (h) were taken with `-U4`** (four lines of context rather than the default three), to see
   which record each hunk sat in. The changed lines are the same either way.
5. **The commit messages carry a `Co-Authored-By:` trailer in their body**, under the standing attribution rule. Each
   subject line is exactly the one the instruction gives.

No recommendation is written anywhere: not in this report, not in any regenerated artifact, and not in any commit.

## 5. The self-check

Done against `CLAUDE.md`'s last section with the instruction's order (ii). I re-read the diffs of all six regenerated
artifacts (sections above, from the scratchpad diff files) and this report.
- **The guiding principles touched.** #6: no file was hand-edited; each artifact was rewritten only by its own tool's
  writing form. #10/#11: the derived artifacts now agree with the tree, and all eight `--check` runs give 0. #12:
  nothing was dropped; every movement is listed above. #15/#19: every movement was verified at the diff, field by field,
  and traced to a hash-identified commit. #16: every number is stamped to a commit hash. #17f / D-431: every figure here
  was read at its object in this session, and none came from memory. Conformant.
- **The conventions.** American English throughout. No self-invented labels: the step letters (a) to (i) and the act
  numbers are the instruction's own. Music-theory words: "score" and "key" do not appear in a non-musical sense, and
  the non-musical senses are qualified ("record", "count", "line"). No new collision was found.
- **Every number cited to its object (D-431).** Each value names its command above: `git hash-object`, `git ls-tree`,
  `git rev-parse`, `git cat-file -s`, Grep count, `git show --stat`, `git diff`, `date -Iseconds`, and the Read tool on
  the reference files.
- **The file-tools rule (D-253).** Working-tree reads went through Read and Grep. The shell was used only for git
  object queries, hash-object, the tools themselves, and pushes. The one shell read of a working-tree file (`cat
  .git/HEAD`) was refused by the guard before running and was redone with Read (departure 2).
- **Uncertainty (#24).** No comparison here rests on a sample. Every value is an exact count or hash at a named
  object, so no sampling uncertainty applies, and no claim is made beyond equality or exact difference.
- **`DEFECT_TYPES.md`.**
  - DT-11 (a hand-transcribed number): the figures here are copied from generated artifacts and git output read in this
    session, each with its source named, and none enters a normative document.
  - DT-12 (a stale anchor): the line-number movements are exactly this type, resolved by regeneration, and the
    `--check` runs confirm it.
  - DT-18 (a plumbing commit without working-tree sync): both commits were ordinary porcelain commits, and the
    post-commit enumeration showed no residue.
  - DT-26 (a scope-assumed enumeration): the admitted-cause check covered every commit from `f16ecec683` to the
    regeneration commit, as the instruction defines.

  No new defect type was found.

## 6. Timing

The start was `2026-12-02T23:26:37+01:00`, and `date -Iseconds` before writing this report printed
`2026-12-02T23:30:29+01:00`. The difference is 3 minutes 52 seconds.
