# CC report — the audit's second pass over its first portion, 2026-12-16

Instruction: `records/cc/instructions/cc_instruction_audit_pass2_portion1_2026_12_16.md`. Model: Claude Code on Opus
(`claude-opus-5-5`). No subagent was used; every hit, reading and disposition was written by this session. The pass is
not blind: it read the catalog (`DEFECT_TYPES.md`), the first pass's tables and report, and the adjudication.

## 1. Start

- Start time: `2026-12-16T21:02:38+01:00` (from `date -Iseconds` at the first command).
- Python version: `Python 3.14.3` (from `python --version`).

## 2. The first checks (§2), each with its result

1. The banner records a fresh reader's check (2026-12-16 17:15) and says nothing changed after it but that check's
   five fixes. **Pass.**
2. `git rev-parse HEAD` and `git rev-parse origin/master` both gave `59a4dca7683102710cbbe8c9286f08eff8a6f8c7`.
   `git remote -v` showed the push URL of `upstream` as `disabled`. **Pass.**
3. `python tools/audit/size_cap_check.py` printed `SIZE CAPS: PASS` and exited 0;
   `python tools/audit/upstream_push_disabled_check.py` printed `DISABLED: every pushurl of the remote "upstream" is
   "disabled".` and exited 0. **Pass.**
4. `git hash-object -w` on this instruction gave `3cf3f151c0e35740c0b3a26ccd16bfe27a1b3a3f` (git warned that LF will be
   replaced by CRLF in the working copy). **Recorded.**
5. `git hash-object` gave the five expected blobs: the rulings log `12ef71481958007a2d2097a13c56f2ef0fdb05bb` (modified),
   `progress.md` `fbe2fe267df55628ce6dec3f1ce8758d34115dae` (modified), the adjudication `.md`
   `c42dc1bb89f3834eda3f6e7c79c1385ca0c6cb49` and `.csv` `d7e9bfea678e1dd90167babfc950b3b0f0c7977a` (untracked),
   `pass2_check.py` `deee7840b43fcc0e1bb35d985eb2726bfafb6956` (untracked); the instruction untracked with check 4's
   blob. **Pass.**
6. `git ls-files -m -- src/` and `git ls-files -o --exclude-standard -- src/` listed nothing; Glob found no
   `tools/audit/specaudit/pass2_portion1/`. **Pass.**
7. The check script on an empty scratchpad folder printed `missing table catalog.csv in …` and exited 2. **Pass.**

No STOP fired.

## 3. The commits

- **The landing commit (act 1):** `9d2396a962298249a172220ff928dd0b6be2e41e`, the six paths of check 5 (four new),
  each staged by its own path; `git ls-tree` at the commit gave the six expected blobs. Pushed; refs agreed.
- **The freeze commit (act 6):** `6d7a7a7c298d4c6e3363b250036334b36753eeed`, exactly
  `tools/audit/specaudit/pass2_sweep.py` and the five tables (`python tools/audit/changed_paths.py --commit` listed six
  added paths). Pushed; refs agreed.

The sweep script ran at the landing commit. Its last line: `pass2 sweep: patterns 17, tree hits 872, scope hits 18,
remainder 854, reconciled`. Each pattern's tree, scope and remainder counts, and their reconciliation, are in
`patterns.csv`; every remainder hit is listed with its disposition in `remainder.csv`.

## 4. The check script's last line, verbatim

```
catalogue 26 of 26, rows 293 of 293, hits 87 (new 16), patterns 17, remainder 854, disagreements 4, problems 0
```

It exited 0 on the first run over the finished tables.

## 5. Per catalog type

"Candidates" applies to MECHANICAL types (the lines the script found, tree-wide); a REVIEW type reads rows, not
candidates. "Dropped" counts candidates that are not instances of the type in this portion's code.

| Type | Kind | Rows checked | Candidates read | Dropped | Hits | New | Covered |
|---|---|---|---|---|---|---|---|
| DT-1 | REVIEW | 94 | – | – | 5 | 0 | 5 |
| DT-2 | REVIEW | 45 | – | – | 3 | 1 | 2 |
| DT-3 | MECHANICAL | 293 | 91 | 75 | 6 | 6 | 0 |
| DT-4 | MECHANICAL | 293 | 52 | 52 | 0 | 0 | 0 |
| DT-5 | MECHANICAL | 293 | 87 | 87 | 0 | 0 | 0 |
| DT-6 | REVIEW | 248 | – | – | 8 | 0 | 8 |
| DT-7 | NOT-APPLICABLE | 0 | – | – | 0 | – | – |
| DT-8 | REVIEW | 154 | – | – | 1 | 0 | 1 |
| DT-9 | REVIEW | 154 | – | – | 9 | 0 | 9 |
| DT-10 | REVIEW | 154 | – | – | 1 | 1 | 0 |
| DT-11 | NOT-APPLICABLE | 0 | – | – | 0 | – | – |
| DT-12 | MECHANICAL | 293 | 369 | 366 | 3 | 3 | 0 |
| DT-13 | NOT-APPLICABLE | 0 | – | – | 0 | – | – |
| DT-14 | NOT-APPLICABLE | 0 | – | – | 0 | – | – |
| DT-15 | NOT-APPLICABLE | 0 | – | – | 0 | – | – |
| DT-16 | MECHANICAL | 293 | 142 | 138 | 1 | 0 | 1 |
| DT-17 | REVIEW | 248 | – | – | 15 | 0 | 15 |
| DT-18 | NOT-APPLICABLE | 0 | – | – | 0 | – | – |
| DT-19 | REVIEW | 48 | – | – | 5 | 3 | 2 |
| DT-20 | NOT-APPLICABLE | 0 | – | – | 0 | – | – |
| DT-21 | REVIEW | 293 | – | – | 5 | 0 | 5 |
| DT-22 | REVIEW | 248 | – | – | 23 | 0 | 23 |
| DT-23 | NOT-APPLICABLE | 0 | – | – | 0 | – | – |
| DT-24 | NOT-APPLICABLE | 0 | – | – | 0 | – | – |
| DT-25 | NOT-APPLICABLE | 0 | – | – | 0 | – | – |
| DT-26 | MECHANICAL | 293 | 131 | 131 | 2 | 2 | 0 |

How the candidate counts divide (each read at its line in the candidate list the script wrote):

- **DT-3:** of 91, 13 are the places of the six hits (seven at the rows, and `jointdecoder.cpp:40`, `:44`, `:45`,
  `constants.h:105`, `analysistypes.h:94`, `regiontoneprimitives.cpp:344`); 3 are listed in the remainder as matters of
  other portions' code (`notationimplodebridge.cpp:94`, a copy of two divisions; `regionanalyzer.cpp:67` and
  `metricweights.h:69`, two minimum region lengths of four quarters whose sharing of one decision is recorded at
  neither); 75 are other quantities equal in value (layout geometry, microseconds, tests, sentinels) or, for
  `jointfactadapter.cpp:62` and `:176` at the rows, values with no copy (both are DT-2 hits).
- **DT-4:** every one of the 52 is a first write before the record is published, or a placeholder filled before it is
  (`jointfactadapter.cpp:415`/`:440`, `note_model.cpp:108`/`:276`); none overwrites a committed field.
- **DT-5:** of the 87, a field with no production reader (`meterBeats`, `meterBeatType`, `multiMeter`, `Piece::nQuarter`,
  `resolvedIndex`) is carried and readable, P2's preserved verdict, so none is siloed. The batch tool's input-parity dump
  (`batch_analyze.cpp:4404-4417`) is the only reader of the first four.
- **DT-12:** 3 are the hits; of the 366 dropped, 39 are dispositioned "does not resolve" (30 in the vendored liblouis
  sources, 1 anchor past its file's end at `chordvoicing_tests.cpp:242`, and 8 in composing or notation files — of
  which 3 are references split across two comment lines, see §10 point 2); the rest resolve.
- **DT-16:** the hit covers 3 candidates (`regiontoneprimitives.cpp:183`, `:330`, `:416`); 1 is another portion's raw
  walk (`keyresolver.cpp:170`); 138 are the note model's own reads, comments, tests, or modules outside the analysis.
- **DT-26:** no candidate is itself an instance; the two hits are comments that the callers found contradict (the batch
  tool's `--reachback-ab` at `batch_analyze.cpp:2646` turning reach-back on, through `regionanalyzer.cpp:592`). The
  caller lists the first pass relied on hold over `src/` and the batch tool: the dead defaults at
  `regiontonecollector.h:194`, `notationcomposingbridgehelpers.h:121` and `:136` have no production reader, the span
  build is reached in production only behind `reachBack.enabled` (F-34's inertness holds), and the extend() callers of
  `note_model.h:194-196` are complete.

## 6. Every NEW hit, with its proposed class

New against F-1 to F-79. Where the first pass's self-check or the adjudication already named the instance outside a
finding, that is said.

| Hit | Type | Place | What | Arm | Class |
|---|---|---|---|---|---|
| H-7 | DT-2 | `jointfactadapter.cpp:176` | The bar-grid guard of one million bars is set by hand with no ground. (The first pass's self-check point 8; the adjudication let the verdict stand.) | live | 5 |
| H-9 | DT-3 | `jointfactadapter.cpp:53`, `jointdecoder.cpp:40` | 480 ticks per quarter written twice as literals instead of reading `Constants::DIVISION`. (The adjudication filed it as one row.) | live | 1 |
| H-10 | DT-3 | `jointfactadapter.cpp:56` (literal 1), `jointdecoder.cpp:44` | The metric-class codes and the decoder's name array are two copies of one mapping, agreeing by order only. | live | 1 |
| H-11 | DT-3 | `jointfactadapter.cpp:56` (literal 2) | The same, for the second literal row of that enumeration. | live | 1 |
| H-12 | DT-3 | `jointfactadapter.cpp:58`, `jointdecoder.cpp:45` | The melodic codes and the decoder's name array, likewise. | live | 1 |
| H-13 | DT-3 | `regiontonecollector.h:194`, `notationcomposingbridgehelpers.h:121` | Two defaults repeat 0.25 instead of naming `kDefaultOnsetBoundaryThreshold` (`analysistypes.h:94`). (The adjudication noted the copy as legacy.) | legacy-only | 6 |
| H-14 | DT-3 | `regiontonecollector.h:207`, `notationcomposingbridgehelpers.h:136`, `regiontoneprimitives.cpp:344` | The two-quarter minimum gap is written three times with no named home. (The adjudication noted it as legacy.) | legacy-only | 6 |
| H-33 | DT-10 | `note_model.cpp:132` (comment at `:134`) | The whole-score build claims its overlap filter keeps every note; a zero-length note at the score's first tick is dropped from both note lists (`:199`, `:206`), where Ruling 39 has L0 hold the whole record and S-22 keeps such a note as a flagged defect. | live | 1 |
| H-34 | DT-12 | `note_model.h:194` | Stale anchor: `regionanalyzer.cpp:702` is a `break;`; the extend() call is at 704. (The first pass's self-check point 7; the adjudication's one row.) | live | 2 |
| H-35 | DT-12 | `note_model.h:195` | Stale anchors: `chordslicedecoder.cpp:1387/1393`; the calls are at 1398 and 1404. (As H-34.) | live | 2 |
| H-36 | DT-12 | `slicer.h:68` | Stale anchor `:705`; the call is at `regionanalyzer.cpp:706`. (As H-34.) | legacy-only | 6 |
| H-53 | DT-19 | `jointfactadapter.h:31` | The joint arm's L1 fact records are declared in the L2 decoder's header. (The adjudication's self-check point 3 filed it with F-35.) | live | 1 |
| H-56 | DT-19 | `regiontoneprimitives.cpp:37-38` | This L1 primitives file includes the chord analyzer and a chord-layer helper for the legacy context builder it also holds, while `regiontonecollector.h:44-45` says that back-edge was killed: the catalog's own signature for DT-19. | legacy-only | 6 |
| H-57 | DT-19 | `metricweights.h:42` | The scoreharvest header includes the key analyzer's header (L1 up to L3) for two legacy helpers it declares: DT-19's founding instance, still present. | live | 1 |
| H-86 | DT-26 | `slicer.cpp:78` | The comment says every production or tooling caller builds a whole-score model; the batch tool's reach-back mode builds a span model and slices it. | legacy-only | 6 |
| H-87 | DT-26 | `note_model.h:191` | The comment says the batch tool uses only the whole-score build; its reach-back mode makes the region analyzer build a span model. | live | 2 |

Class 1 for H-9 to H-12 rests on principle 6 (one path per concern), a ratified decision; class 2 for comments that are
wrong about correct code; class 6 for an instance reached only through the legacy arm, following the adjudication's own
use of that class.

## 7. Disagreements with the first pass

| Row | First pass | This pass | Type | Hit |
|---|---|---|---|---|
| `jointfactadapter.cpp:53:literals:1` | ESTABLISHED | UNCLEAR | DT-3 | H-9 |
| `jointfactadapter.cpp:56:literals:1` | ESTABLISHED | UNCLEAR | DT-3 | H-10 |
| `jointfactadapter.cpp:56:literals:2` | ESTABLISHED | UNCLEAR | DT-3 | H-11 |
| `jointfactadapter.cpp:58:literals:1` | ESTABLISHED | UNCLEAR | DT-3 | H-12 |

**4 disagreements over 293 rows** (the check script's count line). All four are one reading: the first pass graded a
constant ESTABLISHED because its value equals a definition held elsewhere (the record's division; the decoder's name
order), while nothing in the code ties the copy to that definition, so the copy agrees by history, which is what DT-3
names. Whether the right word is UNCLEAR or the verdict should stand with a separate DT-3 row is for the Cowork side; the
instruction's own example treats this case as a disagreement.

## 8. New problem types proposed

1. **A stale arm label in a code comment.** A comment states that a module is dormant, or wired into the live pipeline,
   when the settled arm says otherwise, so a reader of the code is told the wrong arm. Instances: `jointdecoder.h:43` and
   `jointfactadapter.h:68` ("DORMANT (no production consumer)") in this portion's files, and `jointtables.h:44` and
   `labelclass.h:39` outside them, while the joint arm is production on both surfaces; `slicer.h:67` ("It IS wired into
   the live pipeline") while the slicer is reached only through `analyzeRegions` (reading C). Signature: search comments
   for DORMANT, LIVE, "production consumer" and "live pipeline" and compare each with the unit's arm in
   `settle_reading_c.csv`. Distinct from DT-12 (a reference that no longer resolves) and DT-26 (an incomplete
   enumeration). These instances are not in `hits.csv`, which takes only catalog types.
2. **Not a new type: a sharper signature for DT-5.** A consumer count cannot see a fact that is computed and never
   published. The joint adapter's metrical grid (downbeats, bar numbers, the anacrusis length) is such a fact; F-26 and
   F-46 already state its substance. Proposed: add to DT-5's signature "per function, the derived values that do not
   leave it", read at the code.

## 9. What would go to open-items rows

This run writes no row. These are the matters a row would carry:

1. The value copies H-9 to H-14. The adjudication's row covers H-9; the code-to-name copies H-10 to H-12 are new; H-13
   and H-14 are legacy.
2. The back-edges H-53 (the adjudication's row), H-57 (new, live) and H-56 (legacy).
3. H-33: a zero-length note at the score's first tick dropped from both note lists (live).
4. The stale anchors H-34 to H-36 (the adjudication's one row) and the two incomplete "whole-score only" comments H-86
   and H-87.
5. H-7: the grid guard, for the phase-3 inventory of decisions never taken.
6. The proposed type of §8.1 and its five instances, and the DT-5 signature of §8.2.
7. **About the audit's own apparatus:** `settle_reading_c.csv` has no unit in `sectionrecordadapter.cpp`, although its
   own witness chains pass through `analyzeSectionFromRecord@sectionrecordadapter.cpp:310`. Read literally, rule 8
   would mark a line there `unreached`. The one hit addressed there (H-80, F-33) takes its arm from its first place,
   `sectionanalyzer.cpp:772` (`groupKeyAreas`, live).
8. `kPass2MinRegionTicks` (`regionanalyzer.cpp:67`) and `kPass2bMinRegionTicks` (`metricweights.h:69`) are both four
   quarters, and neither records whether the two passes share one decision (legacy).
9. Two repeated helper shapes in the joint adapter (principle 6; not DT-6 instances, since neither publishes a fact
   twice): the "segment in force at a position" scan done twice (`jointfactadapter.cpp:152-161`), and the hand-written
   upper-bound search done twice (`gridIndexOf`, `eventMeasureBeat`).
10. Matters of other portions' code that the sweep met (dispositioned in `remainder.csv`): the copy at
    `notationimplodebridge.cpp:94`; the raw walk at `keyresolver.cpp:170`; the references that do not resolve at
    `regionanalyzer.cpp:536` and `:817`, `jointkeydecision.cpp:69`, `tuning_system.h:102` and
    `notationtuningbridge.cpp:520` (the last two name memory files that are not in the tree); and the anchor past its
    file's end at `chordvoicing_tests.cpp:242`.

## 10. The self-check (act 7)

Done after the freeze commit, by reading `docs/rules/self_check.md` and `DEFECT_TYPES.md`, the diff of the freeze commit
(the six files) and `changed_paths.py --commit`. **No table was changed.**

1. **American English (`CLAUDE.md` conventions).** The British spelling "catalogue" stands 18 times in `catalog.csv` (in
   the reasons) and 3 times in `pass2_sweep.py` (docstring and a comment), taken from the instruction's wording. **Now:**
   *catalog*. A search of the six files for a list of common British forms (behaviour, colour, centre, neighbour,
   recognise, analyse, normalise, serialise, organise, favour, licence) found nothing else.
2. **A defect of the sweep script's reference resolution (DT-12's own shape).** The patterns read one line at a time,
   so a file name split across two comment lines gives a partial name, and the disposition then says "does not resolve"
   for a reference never resolved whole. Read at the lines, this is so at `cadencekeyanchor.h:29` ("design.md"), `:41`
   ("dossier.md") and `localmodulationdetector.h:27` ("modulation_design.md"). Those three remainder dispositions are
   wrong in what they claim. In the same way, an anchor written `a/b` (`regionanalyzer.cpp:579/651`) has only its
   first number checked, and an anchor in another portion's file is checked for file and line range only. The
   disposition text says so ("content at the line not read here").
3. **Act 3's "read every candidate".** Before the freeze, the 328 reference candidates (P-11) outside the portion's
   files carried the script's mechanical resolution and had not each been read; they were read after the freeze, and
   point 2 is what that reading found. Every other candidate was read before the freeze.
4. **Rule 8, two readings declared.** (a) `regiontoneprimitives.cpp`'s file-scope lines (H-21, H-56) were taken as
   `legacy-only`: the table marks its two local types `OnsetWindow` and `BassOnset` live, but they sit inside the two
   functions the adjudication corrected to legacy-only, so the correction was read to reach them. Read literally, the
   rule would give `live`. (b) H-80's arm, as §9 point 7 says.
5. **The tree of two patterns (DT-26 applied to this pass).** The DT-3 and DT-12 patterns ran over `src/` only, as rule
   4 gives for patterns that do not concern a caller. A copy of a portion constant inside `tools/batch_analyze.cpp`
   would not be seen. The script says which tree each pattern used.
6. **Principle 6.** The script resolves references by itself. A Glob for anchor tools under `tools/` found only
   `tools/audit/decisions/reaim_home_anchors.py` and two cadence-anchor measurement tools, none of which was read, so
   whether the resolution duplicates an existing tool is not established.
7. **What the proposed classes rest on.** Besides the code, the specification was opened only at S-22 and at Ruling 39
   beside S-3 (for H-33). The other classes rest on principle 6 or on the statements the first pass's findings cite.
8. **Granularity.** One hit per instance per type, so one row can carry hits of several types (for example
   `note_model.cpp:256` under DT-9, DT-17 and DT-22). Covered hits restate their findings and add nothing a finding
   lacks, except where §6 says so.
9. **Checked and found in order:** no source file, test, golden, specification, catalog or record was edited; `src/` has
   no change (`git ls-files -m` and `-o` over `src/` list nothing); the only repository changes are the landing records,
   the six frozen files and this report. Every count above is the sweep script's or the check script's own output.

## 11. Files read beyond the §2 list, and the conditions of the session

- Beyond §2's reads: `records/cowork/audit_pass2/pass2_check.py` (read so that the tables meet its form, then run);
  `tools/batch_analyze.cpp` around lines 2630-2660 (the reach-back mode); `src/composing/analysis/region/regionanalyzer.cpp`
  around 580-595 and 696-707; `src/composing/analysis/chord/chordslicedecoder.cpp` around 1384-1405; the heads of
  `cadencekeyanchor.h` and `localmodulationdetector.h`; and Grep results over `src/` and `tools/`. `OPEN_ITEMS.md` and
  `DECISIONS.md` were not read, since this run writes no row and no decision.
- **The session's context, declared and not established (principles 18 and 24):** the harness loaded `CLAUDE.md` and
  the user's auto-memory index (`MEMORY.md`, one-line pointers) before the first tool call. No memory file was opened.

## 12. What did not happen

- No branch's fires were counted (P4 is a separate run). No build, test or measurement of the analysis was run.
- No code, specification, catalog, tool other than the new sweep script, record other than the landing records and
  this report, golden or `STATUS.md` was changed. No open-items row and no decisions-register entry was written.
- No table was changed after the freeze commit; the self-check's points stand here only.
- Nothing was decided or certified. Every class in `hits.csv` and every verdict in `disagreements.csv` is a proposal for
  the Cowork side; the portion's certification waits on P4's run and the user.
- The modified `tools/audit/claude_md_finer_archive.json` and the untracked paths present at the start were left alone.
