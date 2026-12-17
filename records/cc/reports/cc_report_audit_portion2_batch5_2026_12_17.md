# Report — the audit's blind pass over the second portion, run 5 of 9: batch 5, the function folder (367 rows)

Instruction: `records/cc/instructions/cc_instruction_audit_portion2_batch5_2026_12_17.md`. Written by Claude Code (Opus,
`claude-opus-5-5`), no subagent. Every verdict and finding in the two tables was written by this session.

## 1. Start, and the first checks

- **Start time** (`date -Iseconds`): `2026-12-17T20:51:31+01:00`. **Python** (`python --version`): `Python 3.14.3`.
- **Check 1, the banner:** the file records a fresh reader's check ("RECORDED, 2026-12-17"). Passed.
- **Check 2, the start commit:** `git rev-parse HEAD` and `git rev-parse origin/master` both gave
  `652e3648532b5243cc49036dc9b0b56a3e903b9d`; `git log -1 --format=%s` read `record: the second portion's run-3
  withholding record, the progress file, and run 4's dispatch`. Passed. **The start commit is
  `652e3648532b5243cc49036dc9b0b56a3e903b9d`.**
- **Check 3:** `git hash-object -w` on this instruction gave `75b8b14137065b4c2ce7ae1c8e9a32bfa099cd00`.
- **Check 4:** `tools/audit/specaudit/portion2_rows.csv`: `git rev-parse HEAD:<path>` and `git hash-object <path>` both
  gave `1a8b205142ffeb1a10b481cba766a1dc2582f888`. `records/cowork/audit_portion2/p2_batch_check.py`: both gave
  `4107e606d520f38d239362cfe75707de4a80981f`. Each command ran in its own call. Passed.
- **Check 5:** `git ls-files -m -- src/` and `git ls-files -o --exclude-standard -- src/` listed nothing. Passed.
- **Check 6:** `git ls-files -- tools/audit/specaudit/portion2/batch5/` and `git ls-files -o -- …/batch5/` both exited
  0 and listed no file. The second printed the expected warning that the folder could not be opened. Passed.
- **Check 7:** the check script run against an empty folder made in the session's scratchpad exited 2 ("No such file
  or directory: …verdicts.csv"). It runs. Passed.

## 2. The check script, and the counts

The check script (`python -I records/cowork/audit_portion2/p2_batch_check.py --repo . --commit HEAD --batch 5 --out
tools/audit/specaudit/portion2/batch5`) exited 0 on its first run, so the tables were not corrected before the
freeze. Its output, verbatim, with the last line last:

```
COUNT verdict code - 1
COUNT verdict code SURVIVES 60
COUNT verdict constant DEAD 66
COUNT verdict derived - 2
COUNT verdict derived DUPLICATED 5
COUNT verdict derived PUBLISHED 92
COUNT verdict premise - 5
COUNT verdict premise ASSUMPTION 59
COUNT verdict premise FACT 70
COUNT verdict premise RULED 5
COUNT verdict premise THEORY 2
COUNT tag_check CONFIRMED 359
COUNT tag_check WRONG:write-back 8
COUNT disagreement CODE-WRONG 140
COUNT disagreement NONE 227
COUNT finding ABSENT 1
COUNT finding DISAGREEMENT 18
COUNT finding OUTSIDE-UNIT 1
COUNT finding TAG 1
p2 batch 5 check: rows 367 of 367, statements 0 of 0, searches 0, remainder 0, findings 21, problems 0
```

## 3. The freeze commit

`5a4473a7513755034b0fcac363dff96b533428e1`. Subject: `audit: the blind pass over the second portion, run 5 of 9,
batch 5 (the function folder, 367 rows), frozen before the self-check`. It holds exactly the two tables. After
`git push origin master`, `git rev-parse HEAD` and `git rev-parse origin/master` both gave that hash.

## 4. What the pass found, in brief (the tables are the record)

The facts that shaped most verdicts, each read at the code by Grep over the whole of `src/`:

- **Dormant modules.** `functionresolver`, `forwardoverride`, `functionrelationallabel` and `functionprogression`'s
  stream queries have no production caller in `src/`. They are called by tests and by other function-folder units
  (`functioncadence`, `functionoutput`, `functionmodulation`), and those units have no production caller either.
  Every literal of these modules is `DEAD`, with reasons beginning "tests and diagnostics only:".
- **`tonicizationlabeler`.** In `src/` its callers are tests and the dormant `emitAppliedLabel`. Its header names a
  read-only batch-tool diagnostic as a further caller. §2 bars opening that, so whether the diagnostic is one of the
  joint estimator's own options is left to the adjudication. Its literals are `DEAD` on the `src/` evidence.
- **`harmonicfunctionlayer` (legacy arm).** It is reached only through `analyzeChord`. In `src/` every caller of
  `analyzeChord` runs only on the flag-false branches of the notation bridges, and no joint-module file includes it.
  Its rows' reasons begin "legacy arm only:". The six constants are `DEAD`, and `bassIsTemplateChordTone` is
  `SURVIVES`: R1 and R7 do not name it, and the dormant `chordslicedecoder` also reads it.
- **Findings, 21 in all.**
  - **Eighteen of kind DISAGREEMENT, all proposed CODE-WRONG.** The largest is F-5-3: a post-decode resolver and
    forward override that settles and overturns a first-running decoder's chord decisions slice by slice. This is the
    forward override that the ruling beside L2-S35 says has no site in L2. Others:
    - the resolver reads L3's cadence (F-5-11);
    - progression licensing works on unspelled root intervals with no tonality (F-5-5);
    - the applied target is decided by a fixed rule after the decode (F-5-6);
    - the weights are hand-set (F-5-12);
    - an "open mark" uncertain flag (F-5-20);
    - a partial score is published as a confidence (F-5-19);
    - a header declares a beat bound that the code compares against ticks (F-5-16);
    - three comments the code contradicts (F-5-4).
  - **One ABSENT** (F-5-18, MISSING): applied augmented sixths are never recognized.
  - **One TAG** (F-5-10): eight rows that only render Roman-numeral text answer to write-back and go to that
    portion.
  - **One OUTSIDE-UNIT** (F-5-21): `functionmodulation.cpp`, tagged L3, overturns the home-key decision, which is
    L2's question.

## 5. Files opened outside §2's reads, and text loaded at session start

- **No repository file outside §2 was opened before the freeze commit.** Outside `src/`, the only files read were the
  §2 reads:
  - `CLAUDE.md` and `STATUS.md`;
  - this instruction;
  - the protocol, lines 1-176;
  - `docs/rules/bash_rules.md`;
  - `FRAMEWORK.md`, lines 353-857;
  - the L2 specification, whole;
  - the roadmap, lines 180-187;
  - the row list;
  - the three tag tables, for rule 2 only: the header lines and a Grep for the function folder;
  - the L0/L1 specification at S-35, S-44, S-46 and S-50, by Grep only.

  Under `src/`, the files read beyond the batch were callers, readers and types its rows led to:
  - the notation bridges' flag branches;
  - `sectionrecordadapter.cpp`'s includes;
  - `functionmodulation.cpp`, lines 100-162;
  - `functionoutput.h`, lines 145-188;
  - `chordsymbolformatter.cpp`, lines 895-954;
  - `spellingview.h`.
- **Harness files, outside the repository.** The harness saved the output of my own Grep of the row list to a file
  under the session's `tool-results` folder, and I read it there; it is a copy of the row list's batch-5 lines, not
  another file. I also wrote the check script's output to the session scratchpad and read it there.
- **Text the harness loaded at session start, not acted on and no pointer followed.**
  - **The auto-memory index `MEMORY.md`.** It named some 40 memory files, among them:
    - `feedback_carry_contract_surprise_stop.md`, `feedback_held_for_cowork.md`, `feedback_build_cmd.md` and
      `feedback_build_dir.md`;
    - `project_chord_analyzer.md`, `project_k279_key_regression_diagnosis.md`, `project_j_key_iii_wiring.md` and
      `project_key_detection_baroque_partial_signature.md`;
    - several `backlog_*` and `project_iter98_*` entries;
    - `reference_bir_metric_scripts.md`.
  - **A git-status snapshot.** It named the modified `tools/audit/claude_md_finer_archive.json` and many untracked
    paths, including `Claude outputs/`, `scratch_artifacts/` and `docs/research_papers/` items, and this instruction.
  - **The user's account email.**
- **`docs/rules/self_check.md` and `DEFECT_TYPES.md`** were read only after the freeze, as act 5 orders.

## 6. The self-check (act 5) — no table changed

I re-read the diff of both tables and checked it against the principles, the conventions, the gate policy (nothing
in this run touches a gate or threshold) and `DEFECT_TYPES.md`, which I read whole. Each point below names the row it
concerns and what I would now write there.

1. **American English (`CLAUDE.md` conventions): broken in ten places.** The code identifiers `NeighbourHarmony` and
   `ResolutionBasis::NeighbourHarmony` are correctly kept as the code spells them. The British spellings in my own
   prose are:
   - "neighbour" or "neighbours" in the `verdicts.csv` rows `functionprogression.cpp:145`,
     `functionresolver.cpp:90`, `:231`, `:232` (literal), `:404` and `functionresolver.h:124`;
   - "neighbour" in F-5-1, "behaviour" in F-5-2, "neighbours" in F-5-14 and "whole-reading-normalised" in F-5-19.

   I would now write "neighbor", "behavior" and "normalized".
2. **Unequal treatment of hand-set values.** Six rows name F-5-12 in their reason but carry no finding and
   disagreement `NONE`: the `functionresolver.cpp` literals at 210, 225, 232, 246, 322 and 338 (the pick
   confidences 0.25, 0.5 and 1.0). Meanwhile the literals at `functionresolver.h:211-214` and `forwardoverride.h:81-82`
   carry F-5-12 with `CODE-WRONG`. F-5-12's own text names those pick confidences. I would now give the six rows
   F-5-12 and `CODE-WRONG`.
3. **Unequal tag answer.** I sent the five label-text branches of `labelTonicizations` (148-163) to write-back.
   `tonicizationlabeler.cpp:59` and `:60` are the sizes of the arrays `kUpper` and `kLower`, which exist only to
   render that text, yet I left them `CONFIRMED` and `DEAD`. By the same reading they answer to write-back. I would
   now give them `WRONG:write-back`, verdict `-`, finding F-5-10.
4. **Matches with the defect catalog, which the blind pass did not have.**
   - F-5-4's first two parts are DT-27 instances (wrong-arm comments).
   - F-5-11's include of an L3 header from an L2 unit (`functionresolver.h:86`) is a DT-19 instance (upward
     include).
   - F-5-9, and `normPc` (`functionresolver.cpp:36`, a copy of `normalizePc`, noted only in its reason), are DT-6 and
     DT-3 shapes.
   - F-5-10 and F-5-21 have DT-21's shape (a tag naming the wrong layer or concern).
   - F-5-21 meets `functionmodulation`, the founding unit of DT-22.
5. **Points the tables recorded only in a cell, not as a finding.** I would now raise each as a finding:
   - **`functionresolver.cpp:468`.** It compares a decoder composite confidence in [0, 1] with an unbounded
     plausibility margin through `overrideBar`. This is a DT-8 instance (scale-incommensurable comparison). Only the
     row's edges and reason say so; I would add it as a finding of kind DISAGREEMENT against L2-S40.
   - **`harmonicfunctionlayer.h:129`.** Its 0.01 tolerance is repeated as a separate literal at
     `paramoverride.cpp:369`. This is a DT-3 instance (value-copied constant) on the legacy arm, named only in the
     row's consumers cell; I would add it as a finding.
6. **An observation on the inventory, which is not a STOP.** §1 item 4 binds §2's checks, and those all held; the
   instruction's own count (367 = 141 branches + 77 fields + 66 literals + 40 functions + 22 includes + 21
   declarations) matched. Even so, the batch's rows for three files are far fewer than `tag_table.csv` counts for
   them (other files, such as `tonicizationlabeler.cpp`, match exactly):

   | File | Rows in this batch | Counted in `tag_table.csv` |
   |---|---|---|
   | `functionprogression.cpp` | 3 functions, 0 literals, 5 branches | 12 functions, 13 literals, 11 branches |
   | `harmonicfunctionlayer.cpp` | 2 includes, nothing else | 14 functions, 92 literals, 57 branches, 2 includes |
   | `harmonicfunctionlayer.h` | 6 literals, 0 fields | 14 literals, 12 fields |

   The root-motion predicates of `functionprogression.cpp` (`isDescendingFifth` to `isLicensedProgression`) have
   rows as declarations in the header but none in the `.cpp`. Whether the settling step removed them, and why, is
   not visible from my reads. It is for whoever built the row list, under rule 3, and for run 9.
7. **The pass's bound.** The `DEAD` verdicts for `tonicizationlabeler`, and the "legacy arm only" verdicts, rest on
   `src/`. The batch tool under `tools/` was not read (§2), so neither its `--joint-inference` branch nor the
   diagnostic `tonicizationlabeler.h:42-46` names was checked.
8. **What the self-check would send to the open-items register.** This run's authority does not reach the register,
   so these are listed here:
   - F-5-16 (a tick span compared with a bound declared in beats);
   - F-5-4 (three comments the code contradicts);
   - F-5-21 (an L3-tagged unit overturns a key decision);
   - point 6 (the row-list counts).

No principle was found broken by the run's own acts: the commit held exactly the two tables, nothing was edited
outside them, and no read before the freeze strayed outside §2.

## 7. Act 7's blobs, checked before this report

Each was checked with `git hash-object <path>` in its own call:

| Path | Blob on disk | Expected | Match |
|---|---|---|---|
| `records/cowork/progress.md` | `d324da115d3038b1a66648f515cd64c1a85e7858` | `d324da115d3038b1a66648f515cd64c1a85e7858` | yes |
| `records/cowork/audit_portion2/withholding_settlement_batch4_2026_12_17.md` | `249aab4c6237fc7b64c0df49484cacea6af8924e` | `249aab4c6237fc7b64c0df49484cacea6af8924e` | yes |
| `records/cc/instructions/cc_instruction_audit_portion2_batch5_2026_12_17.md` | `75b8b14137065b4c2ce7ae1c8e9a32bfa099cd00` | first check 3's blob, `75b8b14137065b4c2ce7ae1c8e9a32bfa099cd00` | yes |

## 8. What did not happen

- No STOP ended the run.
- No source file, test, golden, tool, specification or record was edited, and `STATUS.md` was not updated.
- No build, test or measurement was run, and no branch's fires were counted.
- No statement of the specification was located (run 9's work).
- No open-items row and no decisions-register entry was written; the open-items index was not read.
- No table was changed after the freeze commit.
- No path that was modified or untracked at the start was opened or staged, apart from this instruction and the two
  records act 7 lands, which were not opened.
