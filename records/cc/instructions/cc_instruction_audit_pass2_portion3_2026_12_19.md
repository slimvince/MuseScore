# CC instruction — the audit's second pass over its third portion (L3), all at once: the catalogue sweep and six batch reviews in parallel, then one freeze commit

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** **Parallel by design** (the user's rule of 2026-12-18,
> 22:28): this session writes no hit itself. It lands the waiting records, then starts **seven subagents at once, in
> one message**, each on Opus (`model: opus`): the sweep runs the catalogue's MECHANICAL types by script over all
> 1,179 rows, and batches 1 to 6 each review their batch's rows against the REVIEW types. The seven share no table
> and no file they write, so none waits for another. Within a piece one subagent writes every line, because one
> reader must judge a piece's hits in one order and match them against one memory of the findings. After the freeze,
> seven fresh subagents run the self-checks at once. In the second portion this pass took nine runs in sequence; here
> the catalogue's classing is fixed in advance (§0), which is what lets the sweep and the reviews run together.
>
> **It is not blind:** every piece reads the catalogue, the blind pass's tables and report, and the adjudication.
>
> **Checked before release by the writer:** the check script was run on made-up tables for the sweep, a batch and
> the `all` form, one valid set and one with planted errors, and found every planted error. **Checked by a fresh
> reader:** see the line below, which the Cowork side fills in. Run this instruction only if that line records the
> check.
>
> **Fresh reader's check:** RECORDED, 2026-12-19. A first fresh reader checked this file against the second
> portion's run-9 instruction, the third portion's blind-pass instruction, both check scripts, the clone and the
> adjudication, and found seven points of the first kind (the `all` check's disagreement count, ruling-driven
> disagreements counted as errors, rule 8's arms set against the adjudication's §1, a table value that does not exist,
> three files shared by batches 3 and 6, batch 7's self-check points without an owner, working notes in the tables'
> folder), all corrected, with five wording points, all taken. A second reader checked the corrections only and found
> seven points (among them the check script's pinned blob, the ruling-driven count's tool, and a missing table in the
> `all` check exiting 1); all were corrected. Nothing changed after the checks but those corrections.

## 0. What this pass does, in plain words

The audit's protocol is `cowork_audit_protocol.md`, P1 to P10 (its lines 1 to 176). P8's second pass applies every
type of known problem in the catalogue `DEFECT_TYPES.md` (DT-1 to DT-31) across the portion's 1,179 rows
(`tools/audit/specaudit/portion3_rows.csv`). Each instance found is a **hit**, matched against the blind pass's 162
findings (`tools/audit/specaudit/portion3/batch1/` to `batch7/findings.csv`, ids `F-<batch>-<n>`) and either named
as covered by one or recorded as new. A hit that means a row's verdict should be another word of its family is a
**disagreement** with the blind pass, and feeds the audit's error estimate (P6).

**The catalogue's classing is fixed for this pass** (the second portion's sweep classed DT-1 to DT-27 at
`39ec07dbef`; the Cowork side carried that classing over and classed DT-28 to DT-31, added on 2026-12-18 12:31, and
DT-23, widened then to analysis code). The check script holds it:
- **MECHANICAL (7), the sweep:** DT-3, DT-4, DT-5, DT-12, DT-16, DT-26, DT-27.
- **REVIEW (15), the batches:** DT-1, DT-2, DT-6, DT-8, DT-9, DT-10, DT-17, DT-19, DT-21, DT-22, DT-23, DT-28, DT-29,
  DT-30, DT-31.
- **NOT-APPLICABLE (9):** DT-7 and DT-14 (P4's separate run), DT-11, DT-13, DT-15, DT-18, DT-20, DT-24, DT-25 (their
  subjects are documents, registers, metrics, git procedures, instructions or instruments, which the portion's rows
  are not). No piece writes a line or a hit for them.

**This instruction's path** is `records/cc/instructions/cc_instruction_audit_pass2_portion3_2026_12_19.md`.

## 1. Rules for every act (they bind the session and every subagent)

1. **Nothing in the repository is changed** but: the files act 1 lands (as they are on disk, never edited); the
   sweep's script `tools/audit/specaudit/p3_pass2_sweep.py`, new; the tables of act 2, new, in
   `tools/audit/specaudit/pass2_portion3/sweep/` and `batch1/` to `batch6/`; and the report. No source file, test,
   golden, specification or record is edited. `STATUS.md` is not updated. No open-items row and no decisions-register
   entry is written: what would go to a row goes in the report. A new problem TYPE (a pattern, not an instance) is
   proposed in the report; `DEFECT_TYPES.md` is not edited.
2. **Never stage** `tools/audit/claude_md_finer_archive.json` (modified, not yours), nor any path that is modified or
   untracked when you start and is not named in act 1. Stage each file by its own path; never `git add -A` or a
   folder.
3. **The working-tree read rule.** Read files with the Read and Grep tools, not with shell text utilities; the shell
   is for `git`, for `python` on the check script and the sweep's script, for `python -c` read-only on tables (this
   pass's own, and the blind pass's committed ones piped from `git show`; where a hook refuses one, use the Read
   tool), and for the session's `date` and `mkdir` (`CLAUDE.md`, its conventions, and `docs/rules/bash_rules.md`).
   Every command that may return non-zero ends with `; echo "exit:$?"`; large output goes to a file in the
   scratchpad, read with the Read tool.
4. **A claim that nothing else does X** (no other caller, no consumer, no second copy) is checked over the whole tree
   it answers for: `src/`, and `tools/batch_analyze.cpp` where it concerns a caller (the audit's rule 3, in
   `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2.2). A hit that rests on such a claim names, in its `text`, the search
   that settled it. The sweep's patterns run over the whole tree, with the remainder listed and reconciled (rule 3).
5. **A surprise is a STOP** (#13): where §2's checks do not give what they say, or the code contradicts a premise
   this instruction states, stop, write what you found in the report, make no commit after act 1 but the report's,
   and end. A subagent that meets a STOP returns it to the session, which stops the run. An error in a table is not a
   surprise: it is corrected until the check script passes.
6. **No table is changed after the freeze commit**, whatever the self-checks find; what they find goes in the report.
7. **Every number in the report is read at its object** by the tool named beside it (a check script's count line,
   `git rev-parse`, `git hash-object`).
8. **The arm of every hit** is the arm of the code it concerns: the unit (function or type) whose lines hold the
   instance, read from `records/cowork/audit_settling/out/settle_reading_c.csv`: `live` where its `settled` column
   says `live`, `legacy-only` where it says `exempt`; where the table has no unit for the code, the arm is traced (below); `none`
   for a hit with no code place. These readings override the table:
   - **live** (the adjudication's §1, `records/cowork/audit_portion3/adjudication_portion3_2026_12_19.md`, ruled
     2026-12-19 09:22): the joint module's render and record code (`jointrender`, `jointnotationrecord`, the spelling
     helpers in `jointprimitives`, the chord cache in `jointdecoder`); the section folder's record arm
     (`sectionrecordadapter`, `groupKeyAreas`, `detectCadences`, `detectPivotChords`) and the scale-degree helper
     behind the pivot labels (`diatonicDegreeForRootPc` in `src/composing/analysis/region/sparsechordrefinement.cpp`); and the two emitters in `src/notation/internal/notationcomposingbridge.cpp` and
     `notationimplodebridge.cpp`;
   - **unreached** (the same §1): the vocabulary, progression and grouping folders, and the function folder's
     cadence, modulation and output code, except that a unit the batch tool reaches only through its default
     pipeline (for example `classifyRelationalLabel`, `tools/batch_analyze.cpp:1289`) is `legacy-only`, as the second
     portion's adjudication §1 reads it.
   A declaration in a header takes the arm of its definition. **A field, a field's default, an include or a
   file-scope constant takes the arm of its readers:** `live` if any reader in a `live` unit reads it, else
   `legacy-only` if a reader in a `legacy-only` unit does, else `unreached`. **The settle table has gaps** (the second
   portion found units missing, and units marked live only because an unrelated function or variable shares their
   name): where the table has no unit for the code, or its witness is not a real call of it, take the arm from the
   code's callers, traced as rule 4 says (`unreached` only if the trace finds no production caller), and say so in
   the hit's `text`. **A traced arm wins over every default
   above.** **What production is:** the in-app notation surface at its defaults, and in the batch tool
   `--joint-inference` and the joint diagnostic options (`tools/batch_analyze.cpp` 5215 to 5243), as the second
   portion's adjudication §1 (ruled 2026-12-17, 22:49) counts them. Other diagnostic options and the tests are not
   production (reading C, 2026-12-16 11:17). Code reached only by tests is `unreached`.
9. **Words.** Write American English (`neighbor`, `behavior`, `normalized`). Name a function, type or field only after
   reading its declaration, and as the code spells it.
10. **Subagents.** Start each with the Agent tool, `model: opus`, all seven in one message so that they run at once.
    Give each only its brief (act 2): it reads this instruction itself. A subagent writes only in its own folder (the
    sweep also writes its script, rule 1), opens no other piece's folder, does not commit, and returns only its check
    script's last line and its notes for the report (any STOP; problems it noticed in files another batch covers).
    Do not start a subagent for work this instruction gives the session. **Working notes** are kept in the
    subagent's context or in a scratch folder outside the repository; the piece's folder holds its tables and nothing
    else (the check script fails on any other file there).

## 2. What is read, and the first checks

**Reads (every piece, before its work):**
- `CLAUDE.md` and `STATUS.md` (the boot reads), and `CLAUDE.md`'s table "Read when the task touches it" as it
  directs;
- this instruction; `docs/rules/bash_rules.md`; `docs/rules/self_check.md`;
- `cowork_audit_protocol.md` lines 1 to 176, and `DEFECT_TYPES.md` whole (a type's row begins `| DT-<n> |`);
- `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2.2 (the audit's five rules);
- `cowork_spec_code_audit_adjudication_method.md` (the seven classes, for a new hit's proposed class);
- the blind pass: its tables in `tools/audit/specaudit/portion3/batch1/` to `batch7/` (`verdicts.csv` and
  `findings.csv`; batch 7's `statements.csv`, `searches.csv`, `remainder.csv`), and its report
  `records/cc/reports/cc_report_audit_portion3_blind_2026_12_18.md`, **§6 above all** (the seven self-checks: their
  points are owed to this pass, act 2's item 6);
- the adjudication `records/cowork/audit_portion3/adjudication_portion3_2026_12_19.md` and its `.csv`, the P6 record
  `records/cowork/audit_portion3/p6_sample_check_portion3_2026_12_19.md`, and the rulings log's entries of
  2026-12-16, 13:07 and 20:39, of 2026-12-17, 22:49, and of 2026-12-19, 09:22
  (`records/cowork/rulings/cowork_rulings_log.md`);
- for the sweep and for DT-12, DT-27 matching: the second portion's sweep, read only as a model
  (`tools/audit/specaudit/p2_pass2_sweep.py` and `tools/audit/specaudit/pass2_portion2/run1/`), never copied
  as a result;
- `tools/audit/specaudit/portion3_rows.csv` (the rows) and the specaudit tag tables beside it (`tag_table.csv`,
  `unit_tag_table.csv`, `outside_unit_tag_table.csv`), for DT-19 and DT-21;
- `records/cowork/audit_settling/out/settle_reading_c.csv` (rule 8); `tools/param_manifest.json`, for DT-2;
  `tools/batch_analyze.cpp`, where a claim concerns a caller;
- the specifications, at the statements a hit needs: `cowork_derived_specification_l3_2026_11_08.md`, and beside it
  the L0/L1, L2 and voice-leading-axis specifications;
- the code: the piece's files, and any other file under `src/` a hit takes you to.

**First checks, by the session, in order; any that fails is a STOP:**
0. `date -Iseconds; echo "exit:$?"` and `python --version; echo "exit:$?"`: the start time and the Python version for
   the report (not a STOP).
1. **This file's banner** records a fresh reader's check (above). Otherwise STOP before any other act.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `74106d3ebf43337e848b24055283797024025a1d`, and `git remote -v` shows no push URL
   for `upstream` other than a disabled one. Write the commit in the report: it is **the start commit**.
3. `python tools/audit/size_cap_check.py; echo "exit:$?"` and
   `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"` each exit 0.
4. `git hash-object -w` on this instruction: write its result in the report (this file cannot carry its own hash).
5. `git hash-object` gives these blobs on disk, each in its own call:

   | Path | Blob | State |
   |---|---|---|
   | `records/cowork/progress.md` | `310688b0b252fc396d05967d170f3ea9124d345f` | modified |
   | `records/cowork/rulings/cowork_rulings_log.md` | `1a6541f91b5b4e474345b6130bdee0578c1c97ca` | modified |
   | `records/cowork/audit_portion3/p6_sample_check_portion3_2026_12_19.md` | `ac5aae68a559563428d55ac2b6dcb3982df4eac5` | untracked |
   | `records/cowork/audit_portion3/adjudication_portion3_2026_12_19.md` | `9fd5f0962887bd4714d5efaa97d46e9f74207cb6` | untracked |
   | `records/cowork/audit_portion3/adjudication_portion3_2026_12_19.csv` | `9dee34b82dd72d9a2b90a289588c70599c909dfe` | untracked |
   | `records/cowork/audit_portion3/harvest_portion3_2026_12_19.md` | `4f52d53c8164c4ae2af437562df53d5350e8fbce` | untracked |
   | `records/cowork/audit_portion3/p3_pass2_check.py` | `60fef464042268294053edfcea670e9da87a5b63` | untracked |
   | this instruction | check 4's blob | untracked |

6. `git ls-files -m -- src/` and `git ls-files -o --exclude-standard -- src/` list nothing, and
   `git ls-files -- tools/audit/specaudit/pass2_portion3/` and `git ls-files -o -- tools/audit/specaudit/pass2_portion3/`
   list nothing, and `git ls-files -o -- tools/audit/specaudit/p3_pass2_sweep.py` lists nothing.

## 3. The acts, in order

### Act 1 — land the waiting records (the session)

Stage the paths of first check 5's table, each by its own path, and nothing else; `git diff --cached --stat` shows
them and no other file. Commit with the subject `record: the third portion's P6 check, adjudication and its ruling,
the harvest, the progress file, and the second pass's dispatch and check script`, push to `origin`, and check that
`git rev-parse HEAD` and `git rev-parse origin/master` agree. Record the commit's hash: it is **the landing commit**.
Then make an empty folder outside the repository and run
`python -I records/cowork/audit_portion3/p3_pass2_check.py --repo . --commit HEAD --piece 1 --out <that folder>;
echo "exit:$?"`: it exits 2 and its error line names `catalog.csv` (it found no table), which shows it runs. Any
other error line is a STOP.

### Act 2 — seven subagents at once

Make the folders `tools/audit/specaudit/pass2_portion3/sweep/` and `batch1/` to `batch6/` (empty). Then, in **one
message**, start seven subagents with the Agent tool, each with `model: opus`, each with this brief and its own piece
P (`sweep`, or a batch number N from 1 to 6):

> You are piece P of the audit's second pass over its third portion. Read
> `records/cc/instructions/cc_instruction_audit_pass2_portion3_2026_12_19.md` whole, and do piece P as its §4 (the
> sweep) or §5 (a batch) says, under its banner, §0, §1 and §2. Write only in
> `tools/audit/specaudit/pass2_portion3/<sweep or batchN>/` (the sweep also writes its script). Do not commit. When
> the check script exits 0 on your folder, return its last line verbatim, any STOP, and the problems you noticed in
> files another piece covers.

Wait for all seven. A subagent that returns without a clean check, or with a STOP, is handled in act 3.

### Act 3 — the checks (the session)

Run the check script on each folder, the seven runs at once (one shell call each, in one message):
`python -I records/cowork/audit_portion3/p3_pass2_check.py --repo . --commit HEAD --piece <sweep|N> --out tools/audit/specaudit/pass2_portion3/<sweep|batchN>; echo "exit:$?"`.
Each must exit 0. Where one exits 1 (its tables are all there, with problems), start one fresh subagent (`model: opus`)
for that piece with the brief "Read `records/cc/instructions/cc_instruction_audit_pass2_portion3_2026_12_19.md`
whole and work under its banner, §0, §1 and §2. Correct the form of piece P's tables in
`tools/audit/specaudit/pass2_portion3/<folder>/` until the check exits 0; change no hit's judgment unless a problem
line names it, and then judge it by §4 or §5; return the check's last line", with the problem lines; then run the
check again. Where a piece stopped early (its check exits 2 with an error line `missing table`, or rows are not yet reviewed), start one fresh subagent with
act 2's brief for that piece, told to keep every line already written and go on from where it stopped; the report
says where the second writer began. Any other exit 2 is a STOP. If that one also returns incomplete, it is a STOP. A STOP from any subagent is a
STOP of the run.

Then run, once, `python -I records/cowork/audit_portion3/p3_pass2_check.py --repo . --commit HEAD --piece all --out
tools/audit/specaudit/pass2_portion3; echo "exit:$?"`. It exits 0 and prints a `NOTE` line for each batch hit that
repeats a sweep hit, a `NOTE` line for each row that two pieces both give a disagreement (with both words), and one
total line counting distinct rows and, apart, the disagreement lines on hits whose `text` begins `ruling 2026-12-19
09:22 item 2:`. The NOTE lines are not corrected: they go in the report, for the adjudication.

### Act 4 — the freeze commit (the session)

Commit exactly the sweep's script and the tables of the seven folders, nothing else. Subject: `audit: the second pass
over the third portion (L3, 1,179 rows; the sweep and six batch reviews in parallel), frozen before the self-check`.
Push to `origin`, and check that `git rev-parse HEAD` and `git rev-parse origin/master` agree.

## 4. The sweep's brief: the MECHANICAL types over all 1,179 rows

1. **Write one script, `tools/audit/specaudit/p3_pass2_sweep.py`,** for the seven MECHANICAL types, modeled on the
   second portion's `p2_pass2_sweep.py` and with its guarantees: it reads the row list at a commit with `git show`
   and stops unless the rows name exactly the portion's files (the distinct `file` values of `portion3_rows.csv`); a
   pattern runs with `git grep -P` over the whole tree its question concerns (`src/`, and `tools/batch_analyze.cpp`
   where it concerns a caller, a writer or a reader) and every line is re-checked with Python's `re`; a line on
   which the two engines disagree is a STOP; the scope is the portion's files, by exact path, a hit anywhere in one of
   them being in scope; the remainder is every other hit, derived from the same set; `tree - scope == remainder` is
   asserted per pattern; every remainder hit gets a disposition (a per-place reading, a per-pattern rule for its path,
   or for DT-12's reference patterns a mechanical resolution of the referenced file); one without a disposition is a
   STOP. The row check compares the row list's distinct `file` values with the 33 paths the script itself writes out (copied
   once from the row list at the landing commit), so that a changed row list stops the script. Run it at the landing commit.
2. **The patterns** are yours, written after reading each type's row in `DEFECT_TYPES.md` and the second portion's
   patterns for it; what the portion's code makes likely: DT-3, tables and sentinel values held twice (the chord
   symbol's root names, scale and degree tables, the Roman numeral tables, the cadence vocabulary); DT-4, writes that
   overwrite a published L3 field after it is set; DT-5, published L3 fields no one reads (the record's chord-symbol
   fields, `KeyArea`, `CadenceMarker`, `PivotLabel`, the grouping layer's outputs); DT-12, `file:line` anchors and
   referenced paths in the portion's comments; DT-16, raw score reads outside the fact layer (the emitters, the
   harvesting in the section folder); DT-26, completeness claims proven inside a scope; DT-27, comments carrying a
   reach word (DORMANT, dormant, live, production, legacy, unused, no caller) compared with rule 8's arms.
3. **Each instance in scope is a hit** (`H-S-<n>`), matched against the blind pass's findings: one already stated by a
   finding is covered by it. A hit that changes a row's verdict also goes in `disagreements.csv` (§6's rules).
4. **The tables**, in `tools/audit/specaudit/pass2_portion3/sweep/`: `catalog.csv` (one line for each of the seven
   types, `kind` `MECHANICAL`, `rows_checked` `1179`, `script` `tools/audit/specaudit/p3_pass2_sweep.py`),
   `hits.csv`, `patterns.csv` (`pattern,dt,regex,tree_hits,scope_hits,remainder`, patterns `P-1`, `P-2`, …),
   `remainder.csv` (`pattern,where,disposition`, one line per remainder hit) and `disagreements.csv`, in §6's form.
   Check with `--piece sweep`.

## 5. The brief of batch N (1 to 6): the REVIEW types over the batch's rows

**The batches** (the row list's `batch` column; the same as the blind pass's):

| N | What | Rows |
|---|---|---|
| 1 | the vocabulary folder | 295 |
| 2 | the function folder | 203 |
| 3 | the joint folder | 182 |
| 4 | the progression folder | 139 |
| 5 | the grouping folder | 103 |
| 6 | the rest: `notationimplodebridge.cpp`, `notationcomposingbridge.cpp` and `notationcomposingbridgehelpers.cpp`, the section folder, `analyzed_section.h`, and rows of the joint, region, chord and key folders | 257 |

1. Take each of the batch's rows (its address `<file>:<line>:<kind>:<n>` as in the blind pass's `verdicts.csv`) and
   read it at its code. For each of the fifteen REVIEW types, ask whether the row shows that type's shape as
   `DEFECT_TYPES.md` states it. A type whose shape cannot occur in the row's family is answered by that fact; the
   catalog line's `reason` says, in one sentence, what the review found, and the report gives per type how many rows
   needed reading at the code. A row the blind pass sent to another layer (verdict `-`) is reviewed too.
2. **Each instance is a hit** (`H-N-<n>`). One about a row carries that row's address; one instance spanning several
   rows is one hit on its first row naming the others in `where`, **unless it changes the verdict of several rows:
   then it is written once per row so changed**. An instance in a batch file off every row's line goes in with
   address `-` and its place. **A problem noticed in a batch file is a hit, never only a note**; one in a file
   another batch covers is returned to the session for the report. **Three files hold rows of both batches 3 and 6**
   (`jointprimitives.cpp`, `jointprimitives.h`, `jointdecoder.h`): there, batch 6 writes hits on its own rows only,
   and every off-row instance (address `-`) is batch 3's: batch 6 returns one it notices to the session as a note,
   which is the one exception to the rule above.
3. **An instance of a MECHANICAL type** met in review (a copy, a stale anchor, a wrong-arm comment, a field no one
   reads) is a hit too, under its own type. The sweep runs at the same time; a repeat is not an error, and act 3's
   `all` check lists repeats for the adjudication.
4. **Matching:** each hit against the blind pass's findings (all seven batches); one already stated by a finding is
   covered by it (`covered_by`), else `NEW` with a proposed class.
5. **DT-21 (the tag):** read each row's tag (`portion3_rows.csv`'s `tag` column) again at the code, against the blind
   pass's `tag_check`. Where you would write another tag, the hit's `text` begins `tag: <the blind pass's value> ->
   <yours>.`; a tag is not a verdict, so it goes in no line of `disagreements.csv`. One tag change over many rows of
   one mechanism is one hit naming the rows' range.
6. **Owed to every batch:** (a) the points of the blind pass's self-check for this batch (its report's §6) that are
   instances of a catalogue type are hits, matched like any other; the rest go back to the session for the report.
   **Batch 7's points** (the statements, which no piece reviews) go to the batch whose files they name (most name
   files of batch 6; one naming a shared file of rule 2 above goes to batch 3), and those that name files of two
   batches, or no batch's file, go back to the session; (b) **the ruling of 2026-12-19, 09:22, item 2:** a derived field that only tests write is `UNCLEAR`; where the
   blind pass wrote another word for such a field (batches 1 and 5 wrote `PUBLISHED`), that is a disagreement, one
   line per row, each on a DT-5 hit of this batch on that row whose `text` begins `ruling 2026-12-19 09:22 item 2:`
   and whose `covered_by` is `NEW` with proposed class `6`.
7. **The tables**, in `tools/audit/specaudit/pass2_portion3/batchN/`: `catalog.csv` (one line for each of the fifteen
   REVIEW types, `kind` `REVIEW`, `rows_checked` the batch's rows, `script` `-`), `hits.csv` and `disagreements.csv`,
   in §6's form. **Before the check, go over your working notes once:** every problem you noted in a batch file is in
   `hits.csv`. Check with `--piece N`.

## 6. The tables' form, and what a disagreement is

UTF-8, comma-separated, one header line, fields with a comma quoted.
- `catalog.csv` — `dt,kind,rows_checked,hits,script,reason`; `hits` the number of the piece's hits of that `dt`.
- `hits.csv` — `hit,dt,address,where,text,covered_by,arm,proposed_class`. `address` is a row of the piece or `-`;
  `where` is one or more `<path>:<line>` under `src/` or `tools/` joined by `;`, or `-`. `text` is one plain sentence
  a reader who does not know the code can follow. `covered_by` is the finding or findings that already state this
  instance (`F-6-7;F-7-3`), or `NEW`. `arm` by rule 8. `proposed_class` is `-` for a covered hit; for a NEW one, the
  class of the adjudication method (`1` to `7`), `NOT-ADJUDICABLE`, or `APPARATUS` for a hit about the project's own
  tools or records (one whose only place is a record or a root document goes in the returned notes, not the table).
- `disagreements.csv` — `address,pass1_verdict,pass2_verdict,dt,hit`: one line per row whose verdict a hit changes.
  `pass1_verdict` as in the blind pass's `verdicts.csv`. A constant is never `UNCLEAR` (the ruling of 2026-12-16,
  20:39); a `DEAD` constant that a production path reads is `ESTABLISHED` or `UNFIT`; a constant duplicated elsewhere
  stays `ESTABLISHED` if a fit or a definition fixes it (the copy is a DT-3 hit, not a verdict). A derived row the
  blind pass left `UNCLEAR` takes another word where the review settles it.

## After the freeze commit

### Act 5 — the self-checks, seven at once

Now, and not before, start seven fresh subagents in one message (`model: opus`), one per piece, each with the brief:
"Read `docs/rules/self_check.md` and carry out `CLAUDE.md`'s self-check on piece P's frozen tables in
`tools/audit/specaudit/pass2_portion3/<folder>/` (and, for the sweep, its script), with `DEFECT_TYPES.md` read whole
as it asks, and the code each line cites. Change no table and write no file. Return each point: the line it concerns
and what you would now say of it."

### Act 6 — the report, and its commit (the session)

Write `records/cc/reports/cc_report_audit_pass2_portion3_2026_12_19.md`: the start time and the Python version; each
first check's result; the landing commit's and the freeze commit's hashes; each piece's check-script last line,
verbatim, and the `all` check's NOTE lines and total line, verbatim; per REVIEW type, by batch, the rows read at the
code; every NEW hit's id with its proposed class (by piece); the verdict disagreements and their count over 1,179
rows, with the lines of §5 item 6(b) counted apart as ruling-driven and not errors, both counts read from the `all`
check's total line (the rest feed P6's error estimate; a row with both kinds counts once, as an error); the tag disagreements, counted apart; the owed items (act 2's item 6) and what
became of each self-check point; the subagents' returned notes; the seven self-checks of act 5, by piece; how long
each piece took, from the subagents' own reported durations; new problem types proposed; what would go to open-items
rows; and what did not happen. Commit the report alone (subject `report: the audit's second pass over the third
portion, 2026-12-19`), push, and check the refs. If a STOP ended the run, the report says where, and it is the only
commit after act 1 (or the only commit, if the STOP came before act 1).

### What this run does not do

It counts no branch's fires, runs no build, test or measurement, changes no code, specification, catalogue or record
but those named in §1, writes no open-items row, decides no class (it proposes), and certifies nothing: the portion's
certification waits on P4 and the user.
