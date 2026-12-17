# Report — the audit's blind pass over the second portion, run 9 of 9: the L2 specification's 49 statements located, 2026-12-17

Instruction: `records/cc/instructions/cc_instruction_audit_portion2_batch9_2026_12_17.md`. Written by Claude Code on Opus
(`claude-opus-5-5`). No subagent was used: every outcome, search and finding was written by this session.

## 1. Start

- Start time (`date -Iseconds`): `2026-12-17T23:13:50+01:00`.
- Python version (`python --version`): `Python 3.14.3`.

## 2. The first checks

| # | Check | Result |
|---|---|---|
| 0 | start time and Python version | as §1 |
| 1 | the banner records a fresh reader's check | passed: "RECORDED, 2026-12-17" |
| 2 | `git rev-parse HEAD` and `git rev-parse origin/master`; last subject | both `4bbf2113b5393a9b7f9a9c0373bd31e8a471fd7c`; subject `record: the second portion's run-7 withholding record, the progress file, and run 8's dispatch`. **The start commit is `4bbf2113b5393a9b7f9a9c0373bd31e8a471fd7c`.** |
| 3 | `git hash-object -w` on this instruction | `03d3def306b8bd9a8e7931b93f2a98c360781c38` |
| 4 | `tools/audit/specaudit/portion2_rows.csv`, `git rev-parse HEAD:<path>` and `git hash-object <path>` | both `1a8b205142ffeb1a10b481cba766a1dc2582f888`: passed |
| 4 | `records/cowork/audit_portion2/p2_batch_check.py`, the same two | both `4107e606d520f38d239362cfe75707de4a80981f`: passed |
| 5 | `git ls-files -m -- src/`, `git ls-files -o --exclude-standard -- src/` | both list nothing: passed |
| 6 | `git ls-files` and `git ls-files -o` on `tools/audit/specaudit/portion2/batch9/` | both exit 0 and list no file (the second warns that the folder cannot be opened): passed |
| 7 | the check script on an empty folder outside the repository | exit 2 (`[Errno 2] No such file or directory: ...statements.csv`): it runs. Passed |

No STOP fired.

## 3. The check script and the freeze commit

The check script's last line, verbatim:

```
p2 batch 9 check: rows 0 of 0, statements 49 of 49, searches 46, remainder 175, findings 40, problems 0
```

Its `COUNT` lines, verbatim:

```
COUNT outcome ABSENT 8
COUNT outcome LOCATED 24
COUNT outcome PARTIAL 17
COUNT finding ABSENT 15
COUNT finding DISAGREEMENT 23
COUNT finding OUTSIDE-UNIT 2
```

The script passed on its first run; no table was corrected after it.

**The freeze commit is `7d01ed776eabe13a9af43a39b2f0a4202096e69b`** (`git rev-parse HEAD` and `git rev-parse origin/master`
both gave it after the push). It holds exactly the four tables in `tools/audit/specaudit/portion2/batch9/`.

## 4. Files opened, and what the harness loaded

**Files opened outside §2's reads: none.** Every file read was one §2 allows: `CLAUDE.md` (loaded by the harness),
`STATUS.md`, this instruction, `cowork_audit_protocol.md` lines 1 to 176, `docs/rules/bash_rules.md`, `FRAMEWORK.md` lines
353 to 857, the L2 specification whole, the L0/L1 specification through Grep only (S-23, S-26, S-31, S-35, S-39, S-44 to
S-48, S-50), and files under `src/`. The L3 and voice-leading axis specifications were not opened. `portion2_rows.csv` was
not opened: the instruction's table gave the 72 files.

**Two points to declare on the tag tables.** I read the first five lines of each of the three tag tables and searched them
for the units my searches met outside the portion (the joint module's files, the two notation bridges,
`note_model.cpp`, `keymodesequence.cpp`), as §2 allows for the `OUTSIDE-UNIT` finding. I then also used tags read there in
places other than the two `OUTSIDE-UNIT` findings: the remainder dispositions name a unit's tag (for example "tagged L0 and
L1"), and F-9-21 and the L2-S24 line say the unit computing the approach and departure relations is tagged voice-leading.
That is a use of the tag tables beyond the `OUTSIDE-UNIT` finding; the tags were read, not inferred.

**What the harness loaded at the session's start.** Beside `CLAUDE.md`, the harness loaded the user's auto-memory index
(`MEMORY.md`), which names about forty memory files: feedback on how to work (held-for-Cowork commits, the build directory,
long-running processes, housekeeping), project notes (the chord analyzer, key-detection diagnoses, the joint estimator's
key wiring, measurement baselines) and backlog items. None was opened and none was acted on. It also gave a git status
snapshot of the working tree and the attribution line for commits.

## 5. The self-check (act 5)

Read after the freeze: `docs/rules/self_check.md` and `DEFECT_TYPES.md` whole. I re-read the four tables as committed. **No
table was changed.** What I would now say:

1. **Searches run and not written (L2-S8, L2-S22, L2-S26, L2-S17).** Five exploratory searches over `src/` were run and not
   written to `searches.csv`, because I replaced each with a narrower pattern before relying on any: `(?i)appoggiatura|escape
   ?tone|escapeTone|cambiata` (374 hits in 102 files), `PassingTone|NeighborTone|NeighbourTone|Appoggiatura|EscapeTone|PedalPoint|Retardation|ElaborationRelation`
   (112 hits, 27 files), `\bisGrace\b` (193 hits, 75 files), `\bdeclaredMode\b` (75 hits, 23 files) and `segCap` without word
   boundaries (17 hits, 6 files). The instruction asks that a search finding hits in more than 40 files outside the portion
   be recorded as it is before narrowing; the first and third were not. **L2-S8's "nothing in src carries the eight
   relations" rests partly on the first of them**, which found the relation names only in engraving's grace-note code, in
   tests and in the chord-slice decoder's comments; the written searches (Q-9-9, Q-9-11) do not by themselves show the
   absence over all of `src/`. The adjudication should treat L2-S8's absence as resting on an unwritten search.
2. **Searches scoped below `src/`.** To decide which code the in-app path reaches, I ran two searches narrower than `src/`:
   `analyzeChord\(|analyzeHarmonicRhythm\(|analyzeSection\(|analyzeKeyMode\(` over `src/notation/internal/` only, and several
   searches inside single files of the chord-slice decoder. They are not in `searches.csv`. The first supports the reach
   judgment in L2-S8's reason (the legacy chord identity reached in-app only on the legacy arm); I also read the
   `analyzeHarmonicContextLocallyAtTick` callers over all of `src/`, which shows the same.
3. **Hit counts are counts of matching lines.** The Grep tool's count mode counts lines: `jointnotationrecord.cpp:250` holds
   two `evBass` occurrences and counts once (Q-9-41). Every count in the tables is on that basis.
4. **F-9-1 is a known type, found blind.** DT-27 (wrong-arm comment) already lists `jointdecoder.h:43`, `jointfactadapter.h:68`
   and `jointadapter.h:41`. This pass found them without the catalog and adds two places DT-27 does not list:
   `labelclass.h:39` and `jointnotationproducer.cpp:40`.
5. **F-9-29 is a comment of another kind.** `sectionrecordadapter.cpp:334` claims the record has no holes; this is a false
   claim about coverage, not about reach, so it is not DT-27. It resembles DT-22's header-versus-implementation signature.
   Whether it is a new type is for the catalog's owner; this run's authority does not reach the catalog.
6. **F-9-16 groups nine statements under one cause** (no mass and no rival of the statements' kind: L2-S15, S18, S19, S29,
   S35, S40, S41, S42, S45). Each statement was read against the code on its own, but under rule 4 the grouping is a sorting
   by an assumed common cause, not yet a division by cause; the adjudication may wish to split it.
7. **F-9-30 and the tag of `Piece::prepare`.** The file tag of `jointdecoder.cpp` calls `Piece::prepare` and `overlapPcs`
   "L1-like". F-9-30 treats the per-event bass computed there as L2 re-deriving an L1 fact. If the tag holds, that half of
   F-9-30 is an L1 matter (rule 2) and only the cadence-cue half (`cadenceFired`, which the tag places at L2) is L2-S47's.
8. **F-9-32 may reach too far.** The floors it names (0.02, 0.01, 0.05, the emission floor) are back-off defaults of the
   counted tables rather than combination weights; L2-S38 names weights. Whether such floors fall under "every weight of the
   candidate score is fitted" is for the adjudication. The declared-mode weight of exactly 1.0 among fitted values was not
   made a finding under L2-S38: its fit provenance cannot be read from `src/`.
9. **F-9-6 relays a test comment's threshold.** That the decode can end with no segments is read at the code
   (`jointdecoder.cpp:838`). The condition the test comment gives, a run of onset-empty events "longer than segCap (4)", is
   the comment's claim; by the decode's logic a longer run is needed before an event becomes uncoverable. The comment may be
   imprecise; it was not checked further.
10. **Places reached only by the batch tool, unchecked.** L2-S22 and L2-S25 (and F-9-20, F-9-23) cite the chord-slice decoder,
    which within `src/` is called only from tests; under the instruction's rule each reason begins `batch tool reach
    unchecked:`. If the adjudication finds the batch tool does not reach it, F-9-23 falls away and L2-S25 rests on F-9-22
    alone.
11. **Proposed classes.** F-9-19 is proposed `BOTH-RIGHT-DIFFERENTLY` because the code's form is a candidate the
    specification lists under OQ-L2-3. F-9-28 (i) is proposed `CODE-WRONG` although the counted fifths table is also such a
    candidate; the two proposals are not consistent with each other and one of them should be adjudicated to match the
    other.
12. **Conventions.** The tables were searched for British spellings and none was found; no label was invented (the "weak
    form" is the specification's term, "record arm" and "fact adapter" are the code's). Principle #10's documentation sync and
    #11's regression tests are not touched by this run, which changed no code.
13. **Two commands were refused by a hook** after the freeze: `wc -l DEFECT_TYPES.md` (the file was then read with the Read
    tool) and a `git status --porcelain` on act 7's three paths (not needed: the instruction's table gives their status).
    Neither ran.

Nothing in this self-check is written to the open-items register; this run's authority does not reach it.

## 6. Act 7's blobs, checked before this report

| Path | Expected | `git hash-object` | Match |
|---|---|---|---|
| `records/cowork/progress.md` | `f95e0d68068fa2d087c24f3eeea188f89c0c39d5` | `f95e0d68068fa2d087c24f3eeea188f89c0c39d5` | yes |
| `records/cowork/audit_portion2/withholding_settlement_batch8_2026_12_17.md` | `ed1cf10176d76922fdfcfcb31d0fbae44756ca86` | `ed1cf10176d76922fdfcfcb31d0fbae44756ca86` | yes |
| `records/cc/instructions/cc_instruction_audit_portion2_batch9_2026_12_17.md` | first check 3's blob | `03d3def306b8bd9a8e7931b93f2a98c360781c38` | yes |

None of the three was opened.

## 7. What did not happen

No verdict was written for a row. No branch's fires were counted. No build, test or measurement ran. No source file, test,
golden, tool, specification or record was edited; `STATUS.md` was not updated; no open-items row and no decisions-register
entry was written; the open-items index was not read. No table was changed after the freeze commit. Act 7 lands the
Cowork side's three records after this report, each by its own path, unread; `tools/audit/claude_md_finer_archive.json` and
every other modified or untracked path not mine was left alone.
