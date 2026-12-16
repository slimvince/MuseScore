# CC report — the audit's blind pass over its first portion, rewritten by Opus, 2026-12-16

Instruction: `records/cc/instructions/cc_instruction_audit_rewrite1_portion1_2026_12_16.md`. Model: Claude Code on Opus
(`claude-opus-5-5`). No subagent was used; every verdict, outcome and finding was written by this session.

## 1. Start

- Start time: `2026-12-16T16:22:21+01:00` (from `date -Iseconds` at the first command).
- Python version: `Python 3.14.3` (from `python --version`).

## 2. The first checks (§2), each with its result

1. `git rev-parse HEAD` → `e5d5878502de90646dba9ca8a5b79ac87529a490`; `git rev-parse origin/master` →
   `e5d5878502de90646dba9ca8a5b79ac87529a490`. **Pass.**
2. `git hash-object -w` on this instruction → `7a0d7a1a10e1e619029f41af86e4995c00c7f628` (for the Cowork side to compare
   with the blob it landed; git warned that LF will be replaced by CRLF in the working copy). `git hash-object -w` on
   `records/cowork/audit_rewrite1/rewrite1_check.py` → `4c5d9037bfb511c8c90b1215a7b7c196019bd225`, the expected value.
   **Pass.**
3. `git ls-files -m` listed `records/cowork/audit_withholding/withholding_requirements.tsv`, `records/cowork/progress.md`
   and `tools/audit/claude_md_finer_archive.json`: none of the 14 files and nothing under `src/`. These three paths are
   not this session's and were neither opened nor touched. `git ls-files -o --exclude-standard -- src/` listed nothing.
   **Pass.**
4. `tools/audit/specaudit/rewrite1_portion1/` did not exist. **Pass.**
5. An empty folder was made in the session scratchpad; the check script on it printed
   `rewrite1_check: [Errno 2] No such file or directory: '…\\verdicts.csv'` and exited 2. **Pass.**

No STOP fired.

## 3. The check script (act 4)

Its last line, verbatim:

```
rewrite1 check: rows 293 of 293, statements 54 of 54, searches 25, remainder 205, findings 79, problems 0
```

It exited 0 on the first run over the finished tables. Its `COUNT` lines, verbatim:

```
COUNT verdict code SURVIVES 60
COUNT verdict constant DEAD 7
COUNT verdict constant ESTABLISHED 34
COUNT verdict constant UNCLEAR 2
COUNT verdict constant UNFIT 2
COUNT verdict derived - 1
COUNT verdict derived DUPLICATED 7
COUNT verdict derived PUBLISHED 86
COUNT verdict premise - 2
COUNT verdict premise ASSUMPTION 5
COUNT verdict premise FACT 79
COUNT verdict premise RULED 8
COUNT tag_check CONFIRMED 210
COUNT tag_check WRONG:L0 15
COUNT tag_check WRONG:L1 65
COUNT tag_check WRONG:L2 3
COUNT disagreement CODE-WRONG 72
COUNT disagreement MISSING 9
COUNT disagreement NONE 212
COUNT outcome ABSENT 15
COUNT outcome LOCATED 8
COUNT outcome NOT-CODE 3
COUNT outcome PARTIAL 28
COUNT finding ABSENT 37
COUNT finding CHARTER 1
COUNT finding DISAGREEMENT 32
COUNT finding OUTSIDE-UNIT 4
COUNT finding TAG 5
```

## 4. The freeze commit (act 5)

`4b77b537b61e5e1d48604661e30482f79f6629cd`, subject *audit: the blind pass over the first portion, rewritten by Opus,
frozen before the self-check (293 rows, 54 statements)*. It carries exactly the seven paths: this instruction,
`records/cowork/audit_rewrite1/rewrite1_check.py` and the five tables under `tools/audit/specaudit/rewrite1_portion1/`.
Pushed to `origin`; afterwards `git rev-parse HEAD` and `git rev-parse origin/master` both gave
`4b77b537b61e5e1d48604661e30482f79f6629cd`.

## 5. Files opened outside §2's reads, and the conditions of the session

- **No file outside §2's reads was opened before the freeze commit.** Every other file read was under `src/` (callees,
  callers, readers and types a row's question led to, such as `engraving/dom/note.cpp`, `engraving/dom/sig.cpp`,
  `notation/internal/notationanalysisinternal.h`, `composing/analysis/engravingbridge/phraseboundaryview.cpp`,
  `composing/analysis/harmony/harmonicsegmenter.cpp`). The check script was run, not read.
- **One departure in how a §2 read was made, declared here.** §2 allows the L2, L3 and voice-leading specifications
  only at the statements a mixed row is compared with, found by Grep for the facts the row computes. To find statement
  identifiers, this session ran Grep for the statement headings of the L2 file (L2-S1 to L2-S49) and of the L3 file
  (L3-S1 to L3-S42), and for lines naming MP-3 and PW-2 in the axis file. The displayed headings include statements no
  row was compared with. It then read four L2 statements at their text (L2-S11, L2-S28, L2-S38, L2-S47) and the L3
  key-areas entry's lines as Grep displayed them. No file was read whole.
- **The session's context, declared and not established (principles 18 and 24):** the harness loaded `CLAUDE.md` and the
  user's auto-memory index (`MEMORY.md`, one-line pointers) into the context before the first tool call. The session
  opened no memory file. Nothing in the index names this audit or an earlier pass over it.

## 6. The self-check of act 6

Done after the freeze commit, by reading `docs/rules/self_check.md` and `DEFECT_TYPES.md` whole and re-reading the
diff of the freeze commit (the five tables). **No table was changed.** Each point below names the row or statement it
concerns and what this session would now say of it. What would otherwise go to an open-items row is written here
instead, since this run cannot write to that register.

1. **Some ABSENT outcomes rest on searches by the specification's names (DT-26's shape).** Searches Q-16, Q-18, Q-19,
   Q-23 and Q-24 use the specification's names for the fact (`REST_BEGINS`, `positionedMarks`, `PEDAL_HELD`,
   `establishmentStatus`, `enteredSounding` and the like), not names taken from the code, as act 3 asks. Zero hits
   under a name the code never uses do not show that the fact is absent. The pass's own searches show the blind spot:
   Q-5 and Q-15 met `collectMarkerTicks` (phraseboundaryview.cpp:98), which reads S-39's and S-43's marks under other
   names. **Now:** S-39 and S-43 stand as PARTIAL because that reader was found. The outcomes for S-40, S-41, S-42,
   S-52, S-54 (PEDAL-HELD) and S-32 (the edge marks) should be searched again over `src/` by the record's own accessor
   names (`isBreath`, `isFermata`, `BarLineType`, `repeatStart`, `Volta`, `isGradualTempoChange`, `Pedal`) before
   their ABSENT outcomes are taken as established.
2. **Value-copied constants (DT-3) carried in reasons, not in findings.** `jointfactadapter.cpp:53` (480, a copy of
   `Constants::DIVISION`) and `jointdecoder.cpp:40` (`4 * 480`); the Jaccard default 0.25 at
   `regiontonecollector.h:194` and `notationcomposingbridgehelpers.h:121`; the two-quarter minimum gap at
   `regiontonecollector.h:207`, `notationcomposingbridgehelpers.h:136` and again inside `regiontoneprimitives.cpp:344`.
   The rows carry their constant verdicts. **Now:** a finding naming the copies, on principle 6.
3. **A layer back-edge (DT-19) recorded only in a reason.** `jointfactadapter.h:31`: the joint arm's L1 fact types
   (`NoteRec`, `EventRec`, `Piece`) are declared in the decoder's header, and `Piece::prepare` is defined in
   `jointdecoder.cpp`. The row is PUBLISHED and its reason notes this. **Now:** a finding of its own, like F-35.
4. **S-9 LOCATED against an L1-tagged read of the key signature.** `buildAdapterFacts`, whose tag this pass confirmed
   (L0, L1, voice-leading), reads the key signature (`jointfactadapter.cpp:359-360`) to hand to the decoder's prior.
   The outcome rests on S-9's falsifier: no L1 output of the adapter depends on the value. A reader who holds the
   adapter to be L1 throughout would say PARTIAL. **Now:** PARTIAL, or the falsifier reading written into the reason
   in so many words.
5. **One premise of F-23 taken from a comment.** F-23 says three change-point producers run in production. For
   `collectNoteChangeTicks` that rests on the comment at `harmonicsegmenter.cpp:155-160` (regionanalyzer.cpp:749 →
   segment()), which was not checked at the call site; §2 makes a comment's premise FACT only where the code bears it
   out. **Now:** check the call site before F-23's 'in production' carries load.
6. **Never-firing branches (DT-7) recorded as FACT with no finding.** `jointfactadapter.cpp:214` and `:258` (with
   their DEAD literals at `:215` and `:259`) cannot fire, since the grid and the measure map are never empty when they
   are reached. The literals are DEAD and the conditions FACT. **Now:** a never-fires note beside the two branches. The
   fire counts themselves are P4's separate batch.
7. **Stale anchors in code comments (DT-12), not filed.** `slicer.h:68` cites `regionanalyzer.cpp:705`, where the call
   is at 706; `harmonicsegmenter.cpp:156` cites `regionanalyzer.cpp:579/651`; `CMakeLists.txt:315` cites `:579`. The
   live calls are at `regionanalyzer.cpp:634` and `:706` (search Q-15). `note_model.h:194-196` cites further lines this
   pass did not check.
8. **A borderline constant.** `jointfactadapter.cpp:176` (the 1,000,000-iteration guard) is UNFIT by the words of the
   test: it is read on the production path, and where it bites it truncates the grid. In practice it bites only past a
   million metrical bars. Recorded as borderline. The verdict stands under the frozen rule.
9. **F-12's grouping (rule 4).** Each site under F-12 was read at its line. The slicer (`slicer.cpp:40`) and the views
   apply the published flags with a condition missing or present; they do not redefine the staff predicate as the two
   `staffIsEligible` copies do. F-12's text puts both kinds under 're-state'. **Now:** two groups, the redefinitions of
   the staff predicate and the per-consumer re-statements of the note-level conjunction.
10. **American English (`CLAUDE.md` conventions).** Three British spellings stand in the frozen tables: `unnormalised`
    (findings.csv, F-32), `serialises` (remainder.csv, Q-5 at `twrite.cpp`) and `recognisable` (verdicts.csv,
    `metricweights.cpp:131`). **Now:** *unnormalized*, *serializes*, *recognizable*.
11. **Checked and found in order:** no source file, test, golden, tool, specification or record was edited. The only
    repository changes are the five new tables and the two commits. Every count above is the check script's own
    output.

## 7. What did not happen

- No branch's fires were counted (P4 is a separate batch). No build, test or measurement of the analysis was run.
- No code, specification, tool, record, golden or `STATUS.md` was changed. No open-items row and no decisions-register
  entry was written, and the open-items index was not read.
- No verdict, outcome or finding was changed after the freeze commit. The self-check's points stand here only.
- Nothing was ratified. Every class in a DISAGREEMENT or ABSENT finding is this session's proposal, for the Cowork side
  to adjudicate.
- The three modified paths present at the start (first check 3) and the many untracked paths in the working tree were
  left alone and not opened.
