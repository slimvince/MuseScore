# Report: the audit's caller scan and unit tagging run, 2026-12-16

Run by Claude Code on Sonnet (`claude-sonnet-5-5`), from
`records/cc/instructions/cc_instruction_audit_calls_and_units_run_2026_12_16.md`. Every subagent ran on the session's
model. **Nothing stopped the run: every expected result appeared, and the second tagger met the expectation.**

## 1. The first checks

- The instruction file's banner records checks by fresh readers and names the changes made after them (check 0 passes).
- The file was the first tool call, read alone. Its pin, from `git hash-object -w`, is `5d24c9e9849ccf8b4d8403e00db461bab25510f2`.
- Run date 2026-12-16 (`date -Iseconds` gave 09:57:49+01:00). Python 3.14.3, the sizing run's version.
- The tip: `.git/HEAD` reads `ref: refs/heads/master`; the local and remote tips both read the start commit `65c6a95e60…`.
- `size_cap_check.py` exit 0 (SIZE CAPS: PASS); `upstream_push_disabled_check.py` exit 0 (DISABLED).
- Session-start values, each as blob size plus lines ending in a carriage return: `STATUS.md` 12041 + 0 = 12041;
  `DECISIONS.md` 121681 + 772 = 122453; `nongating_apparatus_rows.json` 176093 + 2659 = 178752. All three equal the
  expected sums, so none was read. `git rev-parse` and `git hash-object` printed the same blob for each.
- The working tree: every blob of both tables matched (the 16 files of the first table, and the 13 start-commit files of the second);
  `claude_md_finer_archive.json` was at `1df4f207…`. No STOP-class path. Untracked paths left at the end: 412 (the
  working-tree count at the end was 413 records, one of them the archive file's modification).

## 2. Act 0: the guard run at the start

`gen_guard_state.py` exit 0 (it ran past the foreground timeout and finished in the background; it was not stopped).
Summary: 76 runs, 63 passing, 13 failing. Its blob equals the committed `guard_state.json` blob, `7f520974fb…`.
R-9's condition holds: `gen_status_batch_bound.py` and `gen_evidence_pin_membership.py` each had `"exit_code": 0`.
Comparison with the committed state (`cmp_guard.py`): `runs 76 -> 76 summary 76 63 13 27 differences 0`.
`guard_state.json` was restored by rule 6 and has no carriage-return line. `changed_paths_establishment.json` was not listed.

## 3. The commits

| Commit | What | `--stat` |
|---|---|---|
| Z1 `58b37d93ce` | the Cowork side's 16 files | 16 files changed, 2110 insertions, 67 deletions; 13 `create mode` lines |
| Z2 `6160c788ce` | `--calls` and its six artifacts | 7 files changed, 11432 insertions; 6 `create mode` lines (the tool plus six `calls_` files) |
| Z3 `8f01d7f1a5` | the unit tags | 7 files changed, 856 insertions |

Z1b did not land. The evidence-pin check exited 0, first line `the evidence pin's class membership re-derives`
(generated ratification documents 7, ruling records read 342, members 8 — pinned 6, UNRESOLVED 0). Every push was
verified. After Z1 both tips were read with the Read tool; Z2 and Z3 were verified by the push output.

## 4. Act 2: the caller scan

- The six modes (`l1l2`, `l3`, `l4`, `l5`, `oi199`, specaudit with tags): exit 0 before and 0 after, each. Each
  `cmp_modes.py` said `differences 0` (9, 9, 9, 10, 10 and 12 files) and each `cmp_text.py` said `equal`.
- The patch's two replacements applied once each; the blob was `21a029c16fb1e36cb5832f3b5c6950d399a3a313`.
- `--calls` exit 0; `cmp_text.py` against the expected output: `equal`. `calls_err.txt` is empty.
- Blobs: `calls_callers.csv` `2b36779b…`, `calls_files.csv` `652d0942…`, `calls_hits.csv` `b94fc33c…`,
  `calls_module_edges.csv` `91909f33…`, `calls_names.csv` `3a6f53e3…`; all five equal the expected.
- `cmp_manifest.py`: `head_commit is the current commit content 74b0e9fe3a6e97275cd05480954046490ca101dc`, exit 0.
- `changed_paths.py` listed exactly the six `calls_` files untracked and nothing else new under `tools/audit/specaudit/`.

`calls_out.txt` whole:

```
gen_inventory specaudit --calls: src files read 2615
  reaching the module: 32 (direct 26, through a header 6); population C 26, of them direct 26
    through a header: src/appshell/qml/MuseScore/AppShell/navigableappmenumodel.cpp (22: navigableappmenumodel.h)
    through a header: src/appshell/qml/MuseScore/AppShell/navigableappmenumodel.h (30: appmenumodel.h)
    through a header: src/notation/internal/notation.cpp (40: notationcomposingbridge.h)
    through a header: src/notation/internal/notationaccessibility.cpp (23: notationcomposingbridge.h)
    through a header: src/notation/tests/notationdecodecache_tests.cpp (48: notation/internal/notationcomposingbridge.h)
    through a header: src/preferences/qml/MuseScore/Preferences/composingpreferencesmodel.cpp (22: composingpreferencesmodel.h)
  module names 1020: specific 810, ambiguous 210
  hits 5812; caller units 155 (functions 137, file scopes 18) in 27 files (1 of them outside population C)
    a caller outside population C: src/preferences/qml/MuseScore/Preferences/composingpreferencesmodel.cpp
  ambiguous-only units 542 (functions 540, file scopes 2)
  ambiguous-only units' rows: branches 1489, literals 153 (each to be read at the code before its portion is cut)
  caller units' rows: branches 584, literals 358
  of the caller units, under a tests/ folder: 99 in 9 files (branches 165, literals 277)
    reaching, no caller: src/appshell/qml/MuseScore/AppShell/navigableappmenumodel.cpp
    reaching, no caller: src/appshell/qml/MuseScore/AppShell/navigableappmenumodel.h
    reaching, no caller: src/notation/internal/notation.cpp
    reaching, no caller: src/notation/internal/notationaccessibility.cpp
    reaching, no caller: src/notation/tests/notationdecodecache_tests.cpp
  module edges 3535
arithmetic: ok
```

## 5. Act 3: the unit list and the draw

`units_out.txt` whole (exit 0, `cmp_text.py` equal, `units.tsv` blob `3288b91aa63a9282c5b9d7fad1e4735c4f109fd4`):

```
specaudit_units: mixed files 25, units 233 (file-scope 25, function 162, type 46)
  rows: functions 162 literals 582 branches 785 fields 233 decls 69 crosslayer 159 io 0
reconciliation: ok
```

The draw matched its expected file (`equal`): three files for the hand check and 30 sample units.

## 6. Act 4: the hand check

The subagent's reply: "notationanalysisinternal.h 4, notationcomposingbridgehelpers.cpp 48, notationtuningbridge.h 4."
`handcheck.txt` whole (exit 0):

```
src/notation/internal/notationanalysisinternal.h hand 4 tool 4 equal
src/notation/internal/notationcomposingbridgehelpers.cpp hand 48 tool 48 equal
src/notation/internal/notationtuningbridge.h hand 4 tool 4 equal
files 3 differences 0
```

What the hand check does not cover (the banner's sentence): the include closure, the list of names and their classes;
those rest on the tool's code, read by the fresh reader, and on the lists printed for the Cowork side's check. The
scan is established on today's code for the matching, the blanking, and the function column of these three files only.

## 7. Acts 5 and 6: the taggers' replies

Batches 1 to 6 replied 48, 48, 47, 20, 25 and 44. The second tagger replied 30. The replies for batches 4, 5 and 6
differ from the batches' unit counts given in the instruction (21, 24 and 45). A reply is not evidence; the merge
below read the files and found 233 lines, so the replies' counts were miscounts or the taggers' own count of a
different thing. Recorded as a finding for the Cowork side, not investigated.

## 8. Act 7: merges, counts, agreement

- Merge of the six tables: `tables 6 lines 233 problems 0`, exit 0. Second: `tables 1 lines 30 problems 0`, exit 0.
  Sample check: `table 30 sample 30 missing 0 extra 0`, exit 0. No fault, so no correction round.
- Check run exit 0. Tables into the tree: `tables 1 lines 233 problems 0` and `tables 1 lines 30 problems 0`. The
  count run in the tree exit 0 and `cmp_text.py` against the check run: `equal`.
- `units.tsv` blob unchanged. Exactly seven untracked files under `tools/audit/specaudit/` at that point.

`units_count.txt` whole:

```
unit tag table: 233 units in 25 files
  tag L0: units 3 rows 13 (functions 3 literals 1 branches 9 fields 0 decls 0 crosslayer 0)
  tag L1: units 31 rows 195 (functions 23 literals 31 branches 97 fields 22 decls 3 crosslayer 19)
  tag L2: units 145 rows 1116 (functions 107 literals 350 branches 391 fields 137 decls 35 crosslayer 96)
  tag L3: units 19 rows 111 (functions 9 literals 28 branches 40 fields 23 decls 5 crosslayer 6)
  tag measurement: units 3 rows 28 (functions 2 literals 17 branches 5 fields 4 decls 0 crosslayer 0)
  tag mixed: units 16 rows 434 (functions 9 literals 135 branches 216 fields 28 decls 21 crosslayer 25)
  tag voice-leading: units 13 rows 80 (functions 8 literals 20 branches 18 fields 16 decls 5 crosslayer 13)
  tag write-back: units 3 rows 13 (functions 1 literals 0 branches 9 fields 3 decls 0 crosslayer 0)
  files whose units' tags equal the tag table's charters: 7 of 25
reconciliation: ok
second tagger: units 30 agreements 25 (95% Wilson 0.664 to 0.927)
```

**The second tagger agreed on 25 of 30 units** (95% Wilson interval 0.664 to 0.927; the expectation was at least 24, so
it was met, and the interval's lower end is below the expectation: the sample cannot separate 24 from, say, 20).
The 30 units are a draw from the 233, so the figure speaks for the draw, not for the whole table.

**The files whose units' tags do not equal the tag table's charters (18 of 25),** each as the tag table's charters, then the units' tags:

| File (under `src/composing/analysis/` unless it begins `analyzed`) | Tag table's charters | Units' tags |
|---|---|---|
| chord/chordanalyzer.h | L2, voice-leading, write-back | L2, write-back |
| engravingbridge/phraseboundaryview.cpp | L1, L3, voice-leading | L1, voice-leading |
| engravingbridge/phraseboundaryview.h | L1, L3, voice-leading | voice-leading |
| engravingbridge/regiontonecollector.h | L0, L2 | L0, L1, L2 |
| engravingbridge/regiontoneprimitives.cpp | L0, L2 | L0, L1, L2 |
| harmony/harmonicsegmenter.cpp | L1, L2 | L1, L2, write-back |
| joint/jointfactadapter.cpp | L0, L1 | L0, L1, voice-leading |
| joint/jointfactadapter.h | L0, L1 | L1 |
| joint/jointprimitives.h | L2, L3 | L2 |
| joint/jointrender.cpp | measurement, write-back | L3, measurement |
| joint/jointrender.h | measurement, write-back | L3 |
| key/keyresolver.h | L0, L2 | L2 |
| region/regionanalyzer.cpp | L0, L2 | L0, L1, L2 |
| scoreharvest/metricweights.cpp | L0, L1, L2 | L1, L2 |
| scoreharvest/metricweights.h | L0, L1, L2 | L1, L2 |
| section/sectionanalyzer.cpp | L2, L3 | L1, L2, L3 |
| section/sectionrecordadapter.cpp | L0, L3 | L1, L2, L3 |
| section/sectionrecordadapter.h | L0, L3 | L2 |

**The units on which the two taggers disagree (5 of 30),** first tagger's tag, then the second's:

| Unit | First | Second |
|---|---|---|
| `F:…/engravingbridge/phraseboundaryview.cpp:98:collectMarkerTicks` | L1 | mixed (L0, L1) |
| `F:…/harmony/harmonicsegmenter.cpp:93:countParticipatingStaves` | L1 | L0 |
| `F:…/scoreharvest/metricweights.cpp:115:distinctPitchClasses` | L2 | L1 |
| `F:…/section/sectionrecordadapter.cpp:272:regionFromRecordSegment` | L2 | mixed (L2, write-back) |
| `T:…/scoreharvest/metricweights.h:PedalWindow` | L1 | L0 |

## 9. Act 8: the guard run at the end

`gen_guard_state.py` exit 0. The end-run blob is `7f520974fb…`, the same as the start-run blob and the committed one.
`cmp_guard.py` of the start run against the end run (exit 0): `runs 76 -> 76 summary 76 63 13 27 differences 0`.
So act 8 equals act 0, and no check passed at the start and failed at the end. `guard_state.json` was restored by rule 6.

## 10. For the next Cowork sitting

`git diff --stat 65c6a95e60 HEAD -- STATUS.md DECISIONS.md tools/audit/nongating_apparatus_rows.json` printed nothing:
this run changed none of the three session-start comparison files.

## 11. The self-check (made after Z3, rule 10)

I re-read the diff of Z2 (the patch as applied: it equals the patch file's two replacements, blob-checked) and
`tools/audit/specaudit_units.py` as landed in Z1, against `docs/rules/self_check.md`, `docs/rules/conventions.md` and
`DEFECT_TYPES.md`, all read whole.

1. **Guiding principles.** #6: one path per concern. `--calls` reuses the generator's own `blank_code`,
   `extract_functions` and `extract_fields_and_decls`, and the unit tool reads only committed artifacts; no code is
   duplicated. #7: both are measurement tools of the audit, touching no analysis layer. #16: the manifest carries the
   head commit and the script blob. #19: the scan's matching is checked against a hand count on three files, and the
   list of names, their classes and the include closure are stated as not so established. #24: the agreement carries
   its Wilson interval; the file-level count (7 of 25) is a census, not a sample, so it has none. #12: nothing dropped.
2. **Conventions.** American English; no invented label found in the files I wrote (the instruction's own terms were
   used). Music-theory words in the report are used in their musical sense (*key* and *score* are not used in another
   sense). *Mode* appears only as the generator's operating modes, as the instruction words them, and *instrument*
   does not appear.
3. **Every number cited to its object.** Each number above was read in this session from the command named in its
   section, none copied from the instruction file, except the batches' expected unit counts (21, 24, 45) in section 7,
   which are the instruction's and are marked so.
4. **File-tools rule.** Working-tree files were read with the Read and Grep tools. Shell was used for `git` object and
   hash queries, the named Python tools, `date`, and `git add`/`commit`/`push`. Two slips, both blocked or harmless:
   a `cat` and an `ls` aimed at a scratchpad path were refused by the shell hook before running; no output was read
   through them. I also piped `changed_paths.py` output through `grep` once (act 0, to see whether two paths were
   listed) and `git push` output through `tail`; neither reads a working-tree file. Reported, not classed.
5. **Uncertainty of each comparison.** The agreement of 25 of 30 is reported with its interval. The scan's three-file
   hand check (4, 48 and 4 equal) is a check on three files, not a rate. The six-mode equality and the guard
   comparison are exact comparisons of generated output. The 7-of-25 file count is exact.

**Findings for the Cowork side (recorded, not fixed):**
- Eighteen of the 25 files' unit tags differ from their file-level charters; of the 18, 6 only add a charter the tag
  table did not name, 8 only drop one it did, and 4 both add and drop. This is DT-21's re-verification result at the code.
- The taggers' one-line replies were wrong in three of six batches (section 7); a reply's count is not a check.
- The scan's known limits (the instruction's list of five) were not changed and nothing in this run contradicts them.
- Read against the defect catalog, I saw no row this run violates; that is a reading, not a mechanical check. DT-26's
  reconciliation is the scan's printed lists above, for the Cowork side to read.
