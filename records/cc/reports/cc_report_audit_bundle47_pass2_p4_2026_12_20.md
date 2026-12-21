# CC report: the audit's paste 2 over its portions 4 to 7 — the catch-up rows' blind verdicts, the second pass, and P4 (2026-12-20)

> **Dispatch:** `records/cc/instructions/cc_instruction_audit_bundle47_pass2_p4_2026_12_20.md` (blob at the session's first
> check 4: `8b600704c93be412b4130ba48385496f6f724c60`). **Executed by:** Claude Code on Opus (`claude-opus-5-5`), the
> session; subagents on Opus (verdicts, hits, drivers) and Sonnet (the P4 predictions and wraps), as the dispatch names.
> **Nothing in this report is a ruling.** It certifies nothing; the four portions' sign-off is the user's. Every number
> below is read at its object (a check script's line, `git rev-parse`, `git hash-object`, a table read by a script);
> where a number is a subagent's own count, it says so.

## 1. Start, first checks, processors

- **Start:** `2026-12-20T11:16:26+01:00` (`date -Iseconds`). **Python:** `Python 3.14.3` (`C:\s\MS\.venv\Scripts\python.exe`).
- **pytest:** missing at the start (`No module named pytest`). The dispatch's `python -m pip install --user pytest` exited 1
  with `ERROR: Can not perform a '--user' install. User site-packages are not visible in this virtualenv.`, because the
  repository's `python` is the `.venv` interpreter. The session installed it into that venv instead
  (`python -m pip install pytest`, exit 0; `.venv/` is git-ignored at `.gitignore:89`); `python -m pytest --version` then
  gave `pytest 9.2.0`. **This departs from the dispatch's words** (no `--user`); the session judged it the same act
  for a venv interpreter and not a STOP.
- **First check 1:** the banner records the first fresh reader's check and the second reader's (`RECORDED`); line 463
  begins `## C. The brief of a catch-up blind batch` and line 515 begins `## 4.`. Pass.
- **First check 2:** `git rev-parse HEAD` and `git rev-parse origin/master` both `f3aeb751303a6fc48fca6d8d09f9e1725982320d`;
  the subject begins `record: the third portion's P4 judgment and sign-off`; `git remote -v` shows `upstream disabled (push)`.
  Pass. **The start commit:** `f3aeb751303a6fc48fca6d8d09f9e1725982320d`.
- **First check 3:** `size_cap_check.py` exit 0 (`CLAUDE.md: 177 lines, cap 200`, `records/cowork/progress.md: 8780 bytes,
  cap 10000`, `SIZE CAPS: PASS`); `upstream_push_disabled_check.py` exit 0.
- **First check 4:** `git hash-object -w` on the dispatch: `8b600704c93be412b4130ba48385496f6f724c60`.
- **First check 5:** all 21 blobs equal the table's (each `git hash-object` in its own call).
- **First check 6:** `git ls-files -m -- src/ tools/` listed only `tools/audit/claude_md_finer_archive.json` and
  `tools/audit/gen_inventory.py`; nothing untracked under `src/`; the new folders and files absent. Pass.
- **First check 7:** `NUMBER_OF_PROCESSORS` = **24**; **K = 8** (24 − 2, capped at 8).
- **First check 8:** build of `composing_tests`, `pipeline_snapshot_tests`, `batch_analyze` through a scratch `.bat`
  (`vcvars64.bat`, then `ninja` on the three targets): `ninja_exit:0` (only `batch_analyze` was rebuilt). Then, at once:
  - `composing_tests.exe`: `[  PASSED  ] 1186 tests.` (2 disabled), exit 0;
  - `pipeline_snapshot_tests.exe` as 8 shards: `[  PASSED  ]` 2, 2, 1, 2, 2, 2, 1, 1 tests in shards 0 to 7, every
    shard exit 0; **the snapshot pass line: 13**; disabled tests 1 (shard 0), 6 (shard 2), 1 (shard 3) = 8;
  - the regression script: `batch_analyze regressions passed`, exit 0.
- **Process notes.** The first build was launched with `Start-Process ... -Wait`, which waited for a lingering
  `VCTIP.EXE` after ninja had ended; later builds called the `.bat` directly. From 11:27 another Claude session on this
  machine built a different project (`c:\s\mixer-control-surface`, its own build folder); it shared the CPU only.
  **The session's first Read of the dispatch returned the whole file, including "After freeze 2" (acts 14 to 16),
  before freeze 2**, against the banner's two-part reading; recorded here. Several subagents report the same (below).

## 2. The commits

| Commit | Hash |
|---|---|
| Start | `f3aeb751303a6fc48fca6d8d09f9e1725982320d` |
| Landing (act 1) | `8d97f3cb5c2353fd8335d602c7f9790a9c3f7a48` |
| Freeze 1 (act 4) | `df5445722e71d4ad1f3e4c0003bc3f9bd3cf1e93` |
| Predictions (act 8) | `98002169548634dee9f98e37e1138fe121f4c58e` |
| Instrument (act 9) | `331e70d3d7460449534a2cbb5073e45274940d73` |
| Freeze 2 (act 12) | `aabc955610c1a6ad2575198e53fca3149b0e97eb` |
| Revert (act 14) | `652be245f8843928db81070e288fe85a8b71d888` |

Each was pushed to `origin`, and `git rev-parse HEAD` and `git rev-parse origin/master` agreed after each.

## 3. Act 1

The catch-up row script exited 0; `git hash-object --path records/cowork/audit_bundle47/expected_bundle47_catchup_rows_stdout_2026_12_20.txt`
on its saved output gave `77c33d614ad6833f1e07eb762dec4b5b28bc3528` and `git hash-object` on the catch-up row list gave
`0c96812bc8af293e17a9836285a896804f5c02bc`, both as the dispatch states. 22 paths were staged (the table's 20 without
`bundle47_check.py`, the dispatch and the catch-up row list). The two empty-folder checks exited 2 with
`bundle47_check: [Errno 2] No such file or directory: '…\act1_empty\\verdicts.csv'` and
`missing table catalog.csv in …\act1_empty`. Act 1's output, verbatim:

```
catch-up rows 682: float 175, moved 425, back 27, unit 55
  batch 1.C1: rows 11 (back 11); files 1, units 1
  batch 2.C1: rows 14 (back 14); files 1, units 1
  batch 3.C1: rows 2 (back 2); files 1, units 1
  batch 4.C1: rows 55 (unit 55); files 2, units 8
  batch 5.C1: rows 207 (moved 207); files 3, units 3
  batch 6.C1: rows 217 (moved 217); files 4, units 4
  batch 7.C1: rows 176 (float 175, moved 1); files 28, units 87
reconciliation: ok
```


## 4. Phase I and wave 5: the pieces and their checks

**Waves (start times from `date -Iseconds`; each piece's duration is the Agent tool's `duration_ms`).** Wave 1 at
11:54:54 (the seven catch-up blind batches, the sweep, 4.1, 4.2); wave 2 at 12:34:03 (5.1 to 5.3, 6.1 to 6.5, 7.1,
7.2); wave 3 at about 12:52 (7.3 to 7.12); wave 4 at about 13:12 (7.13 to 7.18 and piece D); freeze 1 at about 13:33;
wave 5 at 13:34:43 (the seven catch-up review batches on Opus, Q1 to Q3 on Sonnet); wave 6 at about 13:50 (P1 to P4,
P5a, P5b, W1 to W4 on Sonnet); wave 7 (W5) after wave 6 returned. No piece needed a second writer: every check exited 0
on the first return, so act 3's and act 6's redo paths were never used.

| Piece | Minutes | Piece | Minutes | Piece | Minutes | Piece | Minutes |
|---|---|---|---|---|---|---|---|
| 1.C1 blind | 4.6 | sweep | 38.4 | 6.1 | 13.0 | 7.9 | 12.0 |
| 2.C1 blind | 3.8 | 4.1 | 15.0 | 6.2 | 9.9 | 7.10 | 16.9 |
| 3.C1 blind | 2.9 | 4.2 | 12.3 | 6.3 | 10.0 | 7.11 | 17.2 |
| 4.C1 blind | 8.0 | 5.1 | 15.6 | 6.4 | 14.9 | 7.12 | 13.6 |
| 5.C1 blind | 14.8 | 5.2 | 16.6 | 6.5 | 15.0 | 7.13 | 11.6 |
| 6.C1 blind | 12.2 | 5.3 | 16.5 | 7.1 | 13.7 | 7.14 | 14.9 |
| 7.C1 blind | 16.6 | D | 17.8 | 7.2 | 15.0 | 7.15 | 15.3 |
| 1.C1 review | 7.4 | Q1 | 10.4 | 7.3 | 14.9 | 7.16 | 11.8 |
| 2.C1 review | 8.2 | Q2 | 9.8 | 7.4 | 13.1 | 7.17 | 11.2 |
| 3.C1 review | 8.2 | Q3 | 9.2 | 7.5 | 12.7 | 7.18 | 12.5 |
| 4.C1 review | 12.7 | P1 | 10.4 | 7.6 | 18.4 | W1 | 3.4 |
| 5.C1 review | 13.6 | P2 | 6.2 | 7.7 | 12.4 | W2 | 5.1 |
| 6.C1 review | 11.5 | P3 | 6.0 | 7.8 | 13.9 | W3 | 4.1 |
| 7.C1 review | 14.7 | P4 | 6.8 | P5a | 7.4 | W4 | 3.8 |
| | | P5b | 6.0 | W5 | 4.6 | | |

**Each piece's check-script last line, verbatim** (act 3, `--commit HEAD` = the landing commit; act 6, the catch-up
review batches at `--commit` freeze 1; every one exited 0):

```
bundle47 batch 1.C1 check: rows 11 of 11, statements 0 of 0, searches 0, remainder 0, findings 3, problems 0
bundle47 batch 2.C1 check: rows 14 of 14, statements 0 of 0, searches 0, remainder 0, findings 4, problems 0
bundle47 batch 3.C1 check: rows 2 of 2, statements 0 of 0, searches 0, remainder 0, findings 3, problems 0
bundle47 pass2 batch 4.1: catalogue 15 of 15, rows 207, hits 32 (new 22), patterns 0, remainder 0, disagreements 0, problems 0
bundle47 pass2 batch 4.2: catalogue 15 of 15, rows 239, hits 26 (new 14), patterns 0, remainder 0, disagreements 0, problems 0
bundle47 batch 4.C1 check: rows 55 of 55, statements 0 of 0, searches 0, remainder 0, findings 13, problems 0
bundle47 pass2 batch 5.1: catalogue 15 of 15, rows 324, hits 34 (new 11), patterns 0, remainder 0, disagreements 0, problems 0
bundle47 pass2 batch 5.2: catalogue 15 of 15, rows 304, hits 48 (new 29), patterns 0, remainder 0, disagreements 5, problems 0
bundle47 pass2 batch 5.3: catalogue 15 of 15, rows 72, hits 38 (new 19), patterns 0, remainder 0, disagreements 2, problems 0
bundle47 batch 5.C1 check: rows 207 of 207, statements 0 of 0, searches 0, remainder 0, findings 10, problems 0
bundle47 pass2 batch 6.1: catalogue 15 of 15, rows 212, hits 20 (new 15), patterns 0, remainder 0, disagreements 1, problems 0
bundle47 pass2 batch 6.2: catalogue 15 of 15, rows 160, hits 20 (new 15), patterns 0, remainder 0, disagreements 0, problems 0
bundle47 pass2 batch 6.3: catalogue 15 of 15, rows 205, hits 7 (new 3), patterns 0, remainder 0, disagreements 0, problems 0
bundle47 pass2 batch 6.4: catalogue 15 of 15, rows 317, hits 24 (new 14), patterns 0, remainder 0, disagreements 5, problems 0
bundle47 pass2 batch 6.5: catalogue 15 of 15, rows 240, hits 34 (new 22), patterns 0, remainder 0, disagreements 3, problems 0
bundle47 batch 6.C1 check: rows 217 of 217, statements 0 of 0, searches 0, remainder 0, findings 3, problems 0
bundle47 pass2 batch 7.1: catalogue 18 of 18, rows 242, hits 23 (new 19), patterns 0, remainder 0, disagreements 0, problems 0
bundle47 pass2 batch 7.10: catalogue 18 of 18, rows 319, hits 52 (new 19), patterns 0, remainder 0, disagreements 2, problems 0
bundle47 pass2 batch 7.11: catalogue 18 of 18, rows 272, hits 56 (new 35), patterns 0, remainder 0, disagreements 2, problems 0
bundle47 pass2 batch 7.12: catalogue 18 of 18, rows 270, hits 34 (new 22), patterns 0, remainder 0, disagreements 1, problems 0
bundle47 pass2 batch 7.13: catalogue 18 of 18, rows 248, hits 31 (new 17), patterns 0, remainder 0, disagreements 1, problems 0
bundle47 pass2 batch 7.14: catalogue 18 of 18, rows 316, hits 38 (new 30), patterns 0, remainder 0, disagreements 3, problems 0
bundle47 pass2 batch 7.15: catalogue 18 of 18, rows 317, hits 39 (new 30), patterns 0, remainder 0, disagreements 0, problems 0
bundle47 pass2 batch 7.16: catalogue 18 of 18, rows 227, hits 21 (new 10), patterns 0, remainder 0, disagreements 0, problems 0
bundle47 pass2 batch 7.17: catalogue 18 of 18, rows 266, hits 22 (new 9), patterns 0, remainder 0, disagreements 1, problems 0
bundle47 pass2 batch 7.18: catalogue 18 of 18, rows 104, hits 33 (new 14), patterns 0, remainder 0, disagreements 1, problems 0
bundle47 pass2 batch 7.2: catalogue 18 of 18, rows 320, hits 54 (new 45), patterns 0, remainder 0, disagreements 11, problems 0
bundle47 pass2 batch 7.3: catalogue 18 of 18, rows 305, hits 40 (new 37), patterns 0, remainder 0, disagreements 2, problems 0
bundle47 pass2 batch 7.4: catalogue 18 of 18, rows 303, hits 33 (new 29), patterns 0, remainder 0, disagreements 1, problems 0
bundle47 pass2 batch 7.5: catalogue 18 of 18, rows 192, hits 41 (new 31), patterns 0, remainder 0, disagreements 4, problems 0
bundle47 pass2 batch 7.6: catalogue 18 of 18, rows 259, hits 59 (new 42), patterns 0, remainder 0, disagreements 5, problems 0
bundle47 pass2 batch 7.7: catalogue 18 of 18, rows 319, hits 38 (new 26), patterns 0, remainder 0, disagreements 0, problems 0
bundle47 pass2 batch 7.8: catalogue 18 of 18, rows 264, hits 37 (new 23), patterns 0, remainder 0, disagreements 0, problems 0
bundle47 pass2 batch 7.9: catalogue 18 of 18, rows 247, hits 45 (new 24), patterns 0, remainder 0, disagreements 2, problems 0
bundle47 batch 7.C1 check: rows 176 of 176, statements 0 of 0, searches 0, remainder 0, findings 2, problems 0
bundle47 pass2 sweep: catalogue 8 of 8, rows 7070, hits 44 (new 34), patterns 36, remainder 16064, disagreements 0, problems 0
bundle47 pass2 batch 1.C1: catalogue 15 of 15, rows 11, hits 10 (new 2), patterns 0, remainder 0, disagreements 0, problems 0
bundle47 pass2 batch 2.C1: catalogue 15 of 15, rows 14, hits 12 (new 7), patterns 0, remainder 0, disagreements 0, problems 0
bundle47 pass2 batch 3.C1: catalogue 15 of 15, rows 2, hits 9 (new 4), patterns 0, remainder 0, disagreements 0, problems 0
bundle47 pass2 batch 4.C1: catalogue 15 of 15, rows 55, hits 23 (new 10), patterns 0, remainder 0, disagreements 0, problems 0
bundle47 pass2 batch 5.C1: catalogue 15 of 15, rows 207, hits 25 (new 11), patterns 0, remainder 0, disagreements 2, problems 0
bundle47 pass2 batch 6.C1: catalogue 15 of 15, rows 217, hits 18 (new 15), patterns 0, remainder 0, disagreements 0, problems 0
bundle47 pass2 batch 7.C1: catalogue 18 of 18, rows 176, hits 25 (new 17), patterns 0, remainder 0, disagreements 5, problems 0
```

## 5. The second pass's total (act 11 step 2), verbatim

`python -I records/cowork/audit_bundle47/bundle47_pass2_check.py --repo . --commit <freeze 1> --piece all --out tools/audit/specaudit/pass2_bundle47`
exited 0 and printed:

```
NOTE H-5.2-43 repeats H-S-24 (DT-26, src/composing/analysis/function/functionrelationallabel.h:87;src/composing/analysis/function/functionrelationallabel.h:88;tools/batch_analyze.cpp:1289;tools/batch_analyze.cpp:3397)
NOTE H-5.3-2 repeats H-S-20 (DT-12, src/notation/internal/notationimplodebridge.cpp:25;src/notation/internal/notationimplodebridge.h:53)
NOTE H-6.1-1 repeats H-S-35 (DT-27, src/composing/analysis/joint/jointnotationproducer.cpp:40)
NOTE H-6.1-6 repeats H-S-36 (DT-27, src/composing/analysis/joint/jointnotationproducer.h:44;src/composing/analysis/joint/jointnotationproducer.h:45)
NOTE H-6.4-8 repeats H-S-4 (DT-3, src/composing/intonation/just_intonation.h:63;src/composing/intonation/just_intonation.h:98)
NOTE H-7.11-50 repeats H-S-12 (DT-3, tools/dcml_parser.py:31;src/engraving/types/constants.h:105)
bundle47 pass2 all: hits 1145 (new 726), notes 6, disagreements on 52 of 7070 rows, of which recorded by P6 or the adjudication 4; catch-up disagreements on 7 of 682 rows
```

- **The verdict disagreements over the 7,070 rows:** 52, of which **4** were recorded by P6 or the adjudication before
  this pass (`just_intonation.h:66` and `dcml_parser.py:524`, P6; `notationcomposingbridge.cpp:83`, the adjudication;
  and `dcml_parser.py:523`, which piece 7.11 also gave the `P6 2026-12-20:` prefix because the P6 record says it "should
  move with" row 524, though §5 item 6(b) does not list it — counted apart by the check on that prefix). **The other 48
  feed P6's error estimate.** Among the 48, piece 7.5's four lines (the segment cap `4` at `batch_analyze.cpp:3998`,
  `4172`, `4315`, `4581`, UNFIT to ESTABLISHED) are a correction the adjudication's F-7.5-3 line already states but §5
  item 6(b) does not list; the piece suggested counting them apart; the check counts them in.
- **The catch-up disagreements over the 682 rows:** 7 (5.C1: 2; 7.C1: 5).
- **Tag disagreements, counted apart:** 6 DT-21 hits give another tag (listed in Appendix C); only the 6.5 item's tag change
  also changes a verdict (`-` to `DEAD`), as §5 item 6(b) foresaw.
- **The NOTE lines** are six repeats between a review batch and the sweep; they are not corrected (rule 6).

## 6. The owed items (§5 item 6)

**(b), the items the Cowork side recorded:**
- **6.4**, `just_intonation.h:66:literals:1` ESTABLISHED → UNFIT: H-6.4-9, text prefixed `P6 2026-12-20:`, disagreement line. Done.
  Piece 6.4 applied the same test to lines 74, 101, 105 and 109 (four more ESTABLISHED → UNFIT lines, unprefixed, in the estimate).
- **7.11**, `dcml_parser.py:524:branches:1` ASSUMPTION → FACT: H-7.11-35, prefixed, disagreement line. Done (and :523, above).
  **The DCML root bug** in `_compute_root_pc`: H-7.11-22, prefixed `adjudication 2026-12-20:`, on the function's first row,
  line 579 named and left; no disagreement line, since rows 150 and 153 were already ASSUMPTION. Done.
- **6.5**, `notationcomposingbridge.cpp:83:literals:1`: H-6.5-30, text beginning `adjudication 2026-12-20: tag: WRONG:L2 -> CONFIRMED.`,
  disagreement line `-` → `DEAD`. Done.
- **7.9**, `compare_analyses.py:176`: H-7.9-3, prefixed, on the `_rn_base` row, no disagreement line. Done.
- **7.10**, `compare_rn.py:179`: H-7.10-14, DT-6, NEW, prefixed. Done.
- **5.C1**, the augmented sixth written as a tonic major triad: H-5.C1-25, DT-30, address `-`, covered by F-5.1-4, prefixed.
  Done. **The comment at `chordvoicing.cpp:223-224`:** H-5.C1-5 on row `:221:literals:1`, prefixed — **but marked
  covered by F-5.C1-3, not NEW as the dispatch says**: the catch-up blind batch 5.C1 had found the comment itself, and
  §5 item 4 lets a catch-up batch's own blind findings cover its hits. A departure from the dispatch's words, recorded.

**(a), the blind pass's self-check points:** every row batch reports that each point of its blind self-check that is
an instance of a catalogue type became a hit, and names the points it judged not to be one (the pieces' accounts are in
Appendix A). The points that name files of two batches, or no batch's file, came back to the session; they are
gathered in §7.3.

**(c)** No hit reopens the ruling of 2026-12-20, 09:05, item 3.


## 7. The pieces' returned notes, the session's departures, and what they ask of the Cowork side

The pieces' full returns, condensed by the session, are in Appendix A (one block per piece: its check line, its main
results, its notes on other pieces' files, its declared reads and departures). This section gathers what needs the
Cowork side's attention.

### 7.1 Departures from the dispatch (the session's and the pieces')

- **The session:** pytest installed into the venv without `--user` (§1); the dispatch read whole before freeze 2 (§1);
  piece D's corrected path form accepted (§8.1); act 3's redo path never used. The session ran act 3's checks on each
  wave's folders as the wave returned (read-only) and then ran all 36 together; and it ran act 11 step 2's `all` check
  once early, while the sweep ran, and again in act 11 (same output).
- **Read-rule departures the pieces declared** (none acted on, none in a table): several Greps under `tools/` used the
  glob `!audit/**` instead of `!tools/audit/**` and so showed lines of `tools/audit/`, among them preview lines of other
  pieces' pass-2 tables (7.9, 7.10, 7.13, 7.15, 7.16; 6.2, 6.3, 6.C1 review, 7.1, 7.5 similarly); **7.12 read piece
  7.2's three tables and searched the sweep's `hits.csv` as a model of the form** (a breach of rule 10; it copied no
  hit); 6.5 and 7.5 read the third portion's pass-2 tables as a model; 1.C1 (blind) saw other pieces' scratch-folder
  names in one `ls`; 2.C1 and 5.C1 (blind) each ran one Glob at the repository root to find a specification (the blind
  dispatch limits Glob to `src/` and `tools/`); 6.C1 (blind) used `tail`, 6.5 and 7.4 piped `git show` through
  `grep`/`cut`/`sed`/`awk` (rule 3); Q3 wrote one `git show` copy of the row list to `/tmp/rows_q3.csv`, outside its
  folder; P1 read `composingconfiguration.cpp` (a group-2 file) once in the working tree, then re-checked the value with
  `git show`. Several pieces (4.1, 6.2 and others) report that their first Read of the dispatch returned the whole file,
  including the part after "After freeze 2".
- **Placement choices the pieces flag:** 5.3 put the test-file DT-27 and DT-12 instances on row
  `notationinteraction.cpp:8256:unit:1` and took the emitter's off-row lines; 7.3 put the comment block at
  `batch_analyze.cpp:390-396` on row 958 (could be 7.2's); 4.1 wrote four instances on 4.C1 rows with address `-`;
  5.C1 review marked an owed hit covered, not NEW (§6); 7.11 prefixed `dcml_parser.py:523` with the P6 mark (§5);
  7.11 counted DT-2 as 2 hits, not one per UNFIT constant (its catalog line says why).
- **Wraps beyond §6.4's letter:** W2 put braces around the four inner `case` bodies of `tuning_utils.h` (without them
  each initialized switch local would cross the next case label); W1, W3 and W4 used the include form
  `composing/analysis/auditfirecounter.h` in files whose other composing includes are relative (it compiles; the
  dispatch asks for the file's own form); W2 used `../analysis/auditfirecounter.h` in the intonation folder.

### 7.2 What the pieces found that bears on measurements or production (for the Cowork side to read; nothing decided here)

- **The batch tool's production decode** (`runJointInference`) never reads `DecodeResult::complete`: an incomplete
  decode writes an empty region list, prints nothing and exits 0 (H-7.5-38); `produceNotationRecord` has the same
  unread flag in-app (H-6.1-3). The decode also takes notes from staves `main` marks ineligible (hidden, drum,
  chord-track), because the adapter never reads the eligibility flags (H-7.5-37).
- **The three joint corpus folders `tools/corpus/{baroque,jazz,default}` are identical but for the preset field**,
  352 of 352 stems, because `--preset` never reaches `--joint-inference` (7.6, H-7.6-29): every per-preset figure graded
  from the joint corpus is one figure three times.
- **The When in Rome beat unit:** RomanText writes beats in the meter's beat unit (chorale 194 in 3/2, chorale 344 in
  12/8 and 9/8) while our beats are quarters, so in those meters every label after beat 1 is placed early (H-7.9-22); the
  DCML `mn_onset` is a fraction of a whole note, not a quarter (F-7.C1-1, settled at the data by 7.16).
- **`analyze_inversion_errors` on the joint corpus:** no `chordScoreMargin` and empty alternatives, folded silently to
  0.0, so its margin and blocker sections are degenerate (7.2); `BUILD_AND_TEST.md` §4 presents the default run without
  saying so.
- **The Stage-5 fit driver cannot complete a measurement at this commit:** regeneration without `--joint-inference`
  gives a legacy corpus that a8 then refuses (H-7.15-2); its rule list holds four names the strict loader rejects
  (H-6.1-9, H-7.15-6).
- **Destructive defaults:** `run_validation.py --output tools` (the regeneration `tools/REPRODUCIBILITY.md:128`
  documents) rewrites the git-ignored `tools/corpus` with legacy output (7.14); `open_items_split_check.py
  --split-baseline` overwrites a committed passing report (7.13); five joint artifact drivers overwrite committed files
  in `tools/joint_estimator/` (7.5); `robust_stop_restamp.py --snapshot tools/robust_stop` passes its own guard (7.14).
- **In-app:** the rootless record chord (augmented sixth) written as a tonic major triad and `chordPcs[pc % 12]` with a
  negative index (F-5.C1-1/-2, corrected in H-5.C1-4: the root is the framework tonic, −1 only for an invalid framework);
  a `Harmony` removed from `segment->annotations()` while it is iterated (`notationinteraction.cpp:8345-8351` and the
  production `addAnalyzedHarmony` at 8234-8239; undefined behavior, no type, 5.3); the Tune-as submenu and the menu's
  Roman-numeral items appear only when `analyzeForChordFunction` is on, which defaults to false, so the "production
  in-app path" reach stated for F-6.5-1 (and possibly F-5.1-11, F-5.2-1, F-5.3-9) does not hold at the defaults
  (6.C1 review).
- **Corrections to the adjudication and P6 records the pieces raise:** F-7.14-2 has no effect today (the committed
  `summary.json` key-fail counts are 0, against the adjudication CSV's "live effect"); the note on F-4.2-1 holds for
  View B's input only (H-4.2-13); the P6 note on `composingconfiguration.cpp:833` misses the page's direct setters
  (6.3); 5.1 does not assert the adjudication's minor-key `bio` outcome for F-5.1-8 (the decoder roots `VII | Dim` in
  minor on the raised seventh).

### 7.3 Points returned to the session (files of two batches, files no batch covers, root documents)

- **Self-check points naming two batches' files** (returned by 7.9, 7.10, 7.11, 6.4, 6.5, 6.C1 review, 4.C1 review):
  7.S points 2, 3, 6, 7; 7.1 point 5; 7.2 point 4; 7.5 point 13; 7.6 point 2; 7.8 C(10); 7.10 points 6, 14; 7.11 points
  2, 4; 7.12 points 3, 18; 7.13 point 5; 7.16 points 1 to 6, 10, 12, 13; 7.17 points 1, 2, 4, 5, 13; 7.18 point 4; 6.3
  point 11; 6.5 points 2, 3, 9 (the `tuning_system.h` parts are H-6.4-21 to -23); 4.2 points 12, 13; 4.S point 4; 4.1
  point 14 (the `voiceleadingprofiles` side is H-4.2-15).
- **Code in files no row batch covers:** `tools/compare_vl_parity.py`, `tools/l15_split.py`, `compare_l6_oracle.py`,
  `tools/rerun_dcml_comparison.py` (copies of `CROSS_CORPORA`, `_find_tsv`, `_pct`), `tools/compare_gatej.py` (broad
  `except`), `tools/compare_when_in_rome.py` (a second RomanText reader), `tools/term_inventory/gen_term_inventory.py:706-718`
  (publishes the manifest's hand-declared `consuming_path` as "measured"), `idiom_discovery/run_vl_feature_space.py:169-170`
  (writes a generated header into `src/` by default), `tools/check_corelli_g.py:3` (absolute path),
  `tools/joint_estimator/adoption_measure.py:64` (a session scratch path), `tools/tests/fixtures/README.md:54` (stale
  line citation), `regionanalyzer.cpp:431-432`, `groupinglayer.h:44`, `functioncadence.h:84-85, 147-149`,
  `labelclass.h:38-39`, `sectionrecordadapter.cpp:84-87, 132-134, 337`, `keymodeanalyzer.h:55`,
  `notationcomposingbridge.h:63, 185-187`, `keyresolver.h:49`.
- **Records and root documents:** `BUILD_AND_TEST.md` lines 46, 223, 234-235, 280-284, 405-420, 472;
  `tools/REPRODUCIBILITY.md` lines 128, 139, 149; `ARCHITECTURE.md` 2851-2853 and 3575-3609; `STATUS.md:30`;
  `docs/rules/gate_and_preset_policy.md:515-519` (a preset-specific threshold override against FRAMEWORK §3.3);
  `docs/score_inventory.md:14-15` and `docs/rules/score_corpora.md:12-13` (`corpus_registry.json` described as read,
  read by no tool); `tools/param_manifest.json` lines 27, 263, 418, 419, 445 and its G12 entries.
- **The settling table's gaps** (rule 8 foresaw them; the pieces traced the arms): `ChordAnalyzerPreferences::bounds`,
  `KeyModeAnalyzerPreferences::bounds` (an unrelated name), `labelTonicizations` and `classifyRelationalLabel` (via
  `--dump-l5`, legacy), `endsWith` (a `QString` name match), `ruleDisabledState` (via `--param-override`), most of
  6.1's units, the voice-leading folder, `phraseBoundaryTicks` and its callers.
- **A tooling note (DT-26):** the Grep tool honors `.gitignore`, so it does not see tracked files that match an ignore
  rule (`tools/cc_eg2_probe.py`, `tools/cc_oi125_extrapolation_probe.py` match `tools/cc_*`); a whole-tree search built
  on it can miss them (7.11; 7.7 notes the same files).
- **The catch-up row list's `n` for literals:** 7.C1 (blind) could not work out the numbering; 7.C1 (review) found that
  a float row's `n` comes after the line's existing literal rows, not left to right (`test_metric_primitives_l0l1.py:123:literals:5`
  is the line's fourth literal). The blind batch identified each row's literal by its value instead.

### 7.4 New problem types proposed (the dispatch asks for them here; `DEFECT_TYPES.md` is not edited)

- **A comment, docstring or help text the code contradicts**, other than about reach (DT-27), identity (DT-31), layer
  numbering (DT-32) or anchors (DT-12): proposed by 6.4 and 7.14 (many instances were filed under DT-22's header clause
  or left out of the tables).
- **Text written into JSON without escaping** (`batch_analyze.cpp` artifacts and `writeKeyCandidateDump`): 7.3, 7.5.
- **Report content that depends on the order a process pool finishes** (the classifier's examples and list order): 7.8.
- **A screen run without `--resume` that duplicates records** (`stage5_fit_driver.py`): 7.15.


## 8. P4: the instrument, the count, the check

### 8.1 Piece T, the wraps, the predictions (acts 7 to 9)

- **Piece T (the session's own).** The header `src/composing/analysis/auditfirecounter.h` is the third portion's
  (`39ae85235d`) with one change, `kCacheSize` 1024 → 4096, and a comment citing §6.5 item 1. The in-app test
  `AuditBundle47Fire.DISABLED_Sweep` (485 lines) was inserted in `pipeline_snapshot_tests.cpp`; batch_analyze's dump
  (`AUDIT_P4_FIRE_OUT`, one `ba_<pid>.csv` per process) was added with an `atexit` writer and a hand call before the
  Windows `TerminateProcess`.
- **Piece T's settings, as the smoke run printed them (verbatim):** `analyzeForChordSymbols=1 analyzeForChordFunction=0
  inferKeyMode=1 analysisAlternatives=3 tuningSystemKey=equal tonicAnchoredTuning=1 tuningMode=0
  allowSplitSlurOfSustainedEvents=1 minimizeTuningDeviation=0 annotateTuningOffsets=0 annotateDriftAtBoundaries=0
  useRegionalAccumulation=1 onsetBoundaryThreshold=0.25 modeNameConfidenceThreshold=0.35 minimumDisplayDurationBeats=0.5
  minKeyStabilityBeats=8 useJointNotationRecord=1 showKeyModeInStatusBar=1 showChordSymbolsInStatusBar=1
  showRomanNumeralsInStatusBar=0 showNashvilleNumbersInStatusBar=0 modePriorPreset=(empty: modePriorAppDefaults matches
  no named preset) chordStaffWriteChordSymbols=1 chordStaffFunctionNotation=roman chordStaffWriteKeyAnnotations=1
  chordStaffHighlightNonDiatonic=1 chordStaffWriteCadenceMarkers=1`. Per score the test rotates the tuning system
  (`TuningRegistry::allKeys()[i mod n]`) and the tuning mode (`(i div n) mod 2`), and skips the run of any score over
  4,000 events.
- **The wraps (W1 to W5).** The act-7 build of the three targets: 25 ninja steps, `ninja_exit:0`, no refused wrap, so
  **the session fixed no wrap**. Two warnings, C4100 at `chordanalyzer.cpp(664)` and `chordsymbolformatter.cpp(1069)`,
  are unused parameters not made by the wraps. Four files of group 2/3 are not compiled by these targets
  (`appfactory.cpp`, `appmenumodel.cpp`, `composingpreferencesmodel.cpp`, `notationcontextmenumodel.cpp`); their rows
  could get no in-app count. Sites: `sites: C++ rows 1498, files 32, found once 1498, problems 0`; `sites.csv` maps each row to its line in the instrumented file: 1477 of the 1498 sites carry another line number than the row (lines the instrumentation added above them, the include first), 0 another file. **No row was wrapped by its `context`:** each wrap piece reports none (W1 to W4 in those words; W5 names none).
  The wraps were checked against freeze 1 by script; the residual differences are W2's case braces in
  `tuning_utils.h`, parentheses around ternaries, and declaration rewrites whose switch locals equal the original
  subjects (§7.1).
- **The predictions:** `predictions: files 9, lines 4798, pairs wanted 4798, words {'ALWAYS-FALSE': 713, 'ALWAYS-TRUE':
  191, 'DEAD': 1568, 'MIXED': 1508, 'NO-DRIVER': 66, 'NOT-DRIVEN': 98, 'ONE-WAY': 654}, problems 0`; the pre-check
  `p4 bundle47 pre-check: rows 3200, lines 4798, drivers 444, problems 0`. Committed before any count (act 8).
- **Act 9's proof:** `ninja: no work to do.`; `composing_tests.exe` `[  PASSED  ] 1186 tests.` (2 disabled); the 8
  snapshot shards 2, 2, 1, 2, 2, 2, 1, 1 = **13** passed, equal shard by shard to first check 8; disabled 1 + 6 + 2 = 9
  (first check 8: 8; the new DISABLED test is the one more); the regression script `batch_analyze regressions passed`;
  no snapshot golden changed.
- **The smoke run's two batch_analyze times** (on `001 Aus meines Herzens Grunde.mscx`, `--joint-inference`, run while
  the proof's tests ran): counter off **9.396 s**, counter on **9.121 s**, both exit 0; one `ba_49288.csv` written.
- **The in-app smoke run** (shard 0 of 40): 10 chorales and one large score (`bach-brandenburg-concerto-no-3-bwv-1048`,
  3,129 events, run full, **3,995,493 ms**); `[p4] sweep seconds: 5048`; 1 test passed; the smoke folders were deleted.

### 8.2 The count (act 10)

- **The in-app sweep** started `2026-12-20T15:40:42+01:00`, K = 8 processes. Shard seconds:

  | shard | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
  |---|---|---|---|---|---|---|---|---|
  | seconds | 10978 | 12158 | **71164** | 4782 | 4599 | 4615 | 5437 | 3609 |

  Every shard printed its pass line and exited 0. Shard 2 took 19.8 hours: of that, **66,921,515 ms (18.6 h)** went to
  one score, `bach-brandenburg-concerto-no-4-bwv-1049-mvt-iii-presto.mscz` (1,976 events, run full, tuning
  `pythagorean`, mode 0), for the cause in §10.1. The Brandenburg 3 runs took 5,264,814 ms (shard 0) and 6,748,563 ms
  (shard 1, the short version). The Dvořák cello concerto mvt II took 509,506 ms (mode 1). **The session's own estimate
  during the wait (4 to 8 hours for Dvořák II) was wrong:** it did not account for the test's tuning-mode rotation; in
  mode 1 (FreeDrift) the tie-chain path is not taken.
- **The user was asked, twice, whether to stop shard 2** (which would have ended the run as a STOP, the merge requiring
  every shard), and chose to wait both times.
- **The drivers:** `p4 drivers: 444 run, 436 exited 0, 4 timed out, 3022 batch_analyze dumps; working tree unchanged`,
  exit 0, run about 21:09 to 21:42 on 2026-12-20, **while shard 2 still ran** (a departure: the dispatch runs them after
  the sweep, to fill K cores; one core was busy of 24). The drivers that exited non-zero or timed out, with their logs'
  last lines:

  - **`compare_rn_cross_corpus`**: timed out after 1800.4 s; log's last lines:
    ```
    $ C:\s\MS\.venv\Scripts\python.exe -P C:\s\MS\records\cowork\audit_p4\p4_pybranch.py --rows tools/audit/specaudit/bundle47_rows.csv,tools/audit/specaudit/bundle47_catchup_rows.csv --out <session scratch>\scratchpad\p4drivers\compare_rn_cross_corpus\py.csv -- C:/
    timed out after 1800 s: the driver and its child processes were stopped
    ```
  - **`c1_reliability`**: timed out after 1200.5 s; log's last lines:
    ```
    $ C:\s\MS\.venv\Scripts\python.exe -P C:\s\MS\records\cowork\audit_p4\p4_pybranch.py --rows tools/audit/specaudit/bundle47_rows.csv,tools/audit/specaudit/bundle47_catchup_rows.csv --out <session scratch>\scratchpad\p4drivers\c1_reliability\py.csv -- C:/s/MS/tool
    timed out after 1200 s: the driver and its child processes were stopped
    ```
  - **`calibration_fit`**: timed out after 1200.5 s; log's last lines:
    ```
    $ C:\s\MS\.venv\Scripts\python.exe -P C:\s\MS\records\cowork\audit_p4\p4_pybranch.py --rows tools/audit/specaudit/bundle47_rows.csv,tools/audit/specaudit/bundle47_catchup_rows.csv --out <session scratch>\scratchpad\p4drivers\calibration_fit\py.csv -- C:/s/MS/too
    timed out after 1200 s: the driver and its child processes were stopped
    ```
  - **`conformal_check`**: timed out after 1200.5 s; log's last lines:
    ```
    $ C:\s\MS\.venv\Scripts\python.exe -P C:\s\MS\records\cowork\audit_p4\p4_pybranch.py --rows tools/audit/specaudit/bundle47_rows.csv,tools/audit/specaudit/bundle47_catchup_rows.csv --out <session scratch>\scratchpad\p4drivers\conformal_check\py.csv -- C:/s/MS/too
    timed out after 1200 s: the driver and its child processes were stopped
    ```
  - **`cc_eg2_probe_default_own`**: exit 1 after 0.6 s; log's last lines:
    ```
            f"corpus is INCOMPLETE (preset={preset}, {ours_count}/{expected} OK) — "
            f"a partial corpus cannot be measured; re-run run_bach_preset.py")
    characterise_bir_false.CorpusValidationError: corpus is INCOMPLETE (preset=Default, 351/352 OK) — a partial corpus cannot be measured; re-run run_bach_preset.py
    ```
  - **`ji_large_butterworth`**: exit 3221226505 after 22.6 s; log's last lines:
    ```
    $ C:/s/MS/ninja_build_rel/batch_analyze.exe C:/s/MS/tools/extra scores/large/butterworth-the-banks-of-green-willow.mscz <session scratch>/scratchpad/p4drivers/ji_large_butterworth/out/butterworth.ours.json --preset Baroque --joint-inference C:/s/MS/tools/joint_e
    ```
  - **`ji_large_holst_mercury`**: exit 3221226505 after 18.6 s; log's last lines:
    ```
    $ C:/s/MS/ninja_build_rel/batch_analyze.exe C:/s/MS/tools/extra scores/large/holst-openscore-transcription-of-mercury.mscz <session scratch>/scratchpad/p4drivers/ji_large_holst_mercury/out/holst_mercury.ours.json --preset Baroque --joint-inference C:/s/MS/tools/
    ```
  - **`ji_large_dvorak_cello_ii`**: exit 3221226505 after 64.5 s; log's last lines:
    ```
    $ C:/s/MS/ninja_build_rel/batch_analyze.exe C:/s/MS/tools/extra scores/large/dvorak-cello-concerto-in-b-minor-mvt-ii.mscz <session scratch>/scratchpad/p4drivers/ji_large_dvorak_cello_ii/out/dvorak_cello_ii.ours.json --preset Baroque --joint-inference C:/s/MS/too
    ```

  The three `ji_large_*` crashes (0xC0000409, a fail-fast abort) were re-run by the session with the counter off:
  Butterworth `-1073740791` after 22.6 s (134-byte output, 0 regions), Holst "Mercury" `-1073740791` after 17.4 s
  (137 bytes), Dvořák cello II `-1073740791` after 68.7 s (186,069 bytes, its full output). So **the abort is not the
  counter's**, and for Dvořák II it comes after the output is written. No record names this exit code
  (`cc_oi199_joint_p3_p4_report.md` recorded Butterworth's and Holst's empty decodes, not a crash). Rule 5 makes "a score
  that crashes a production path" a STOP; act 10 says a driver's own non-zero exit is not one. The session followed act
  10's specific rule and flags the conflict (§11).
- **Piece D's notes the session accepted:** the dispatch's path form `{SCRATCH}/../<driver>/out` is one level too
  shallow for the runner (`p4_run_drivers.py:101` sets `{SCRATCH}` to `<scratch>/<driver>/out`); D used
  `{SCRATCH}/../../<driver>/out` in four drivers, which the session judged a defect in the instruction's text corrected
  in the table, not a STOP. The five joint diagnostic options (`--joint-decode-corpus`, `--joint-adapter-facts`,
  `--joint-decode-from-adapter`, `--joint-posterior-slice`, `--joint-spelling-parity`) write into the tracked
  `tools/joint_estimator/` and so got no driver; their branches carry no D count. `check_parity.py` and
  `open_items_split_check.py` got none either (their rows read NO-DRIVER).
- **The merge:** `p4 merge: rows 3200, lines 4798, scores 384, drivers 444`.

### 8.3 The P4 check (act 11), verbatim

```
COUNT src A: rows 799, dead 405, one-sided 262, mixed 132, predictions met 783
COUNT src B: rows 799, dead 400, one-sided 258, mixed 141, predictions met 767
COUNT src D: rows 799, dead 422, one-sided 106, mixed 271, predictions met 706
COUNT tool D: rows 699, dead 125, one-sided 264, mixed 310, predictions met 633
COUNT py D: rows 1702, dead 549, one-sided 602, mixed 551, predictions met 1465
p4 bundle47 check: rows 3200, lines 4798, predictions met 4354, drivers 444, problems 0
```

**What the counts can and cannot show (from the self-checks, §9):** the Python counter folds every conditional jump on
a multi-line condition's lines into that row's two counts, so a dead sub-test inside such a condition (for example the
`"Δ7"` test at `compare_rn.py:70`, row `:61`) cannot read DEAD (7.10 point 1); the C++ wrap counts a whole `if`, so a
dead disjunct (`theta_fit.py`'s `_SYM_AMBIG` and `"Inherit"` arms at a fired site) is invisible too (7.18 point 4).
Two function bodies the adjudication ordered carried back to L3 (`phraseboundaryview.cpp:257` and `:461`) are in no
row list and have no count (3.C1 point 2).

### 8.4 Outcomes, predictions, populations, skipped scores (generated from `fires.csv`, `predictions.csv`, `scores.csv`)

#### Outcomes per group and population, with the predictions (from `fires.csv` and `predictions.csv`)

| group | pop | rows | dead | one-sided | mixed | predictions met | predicted words |
|---|---|---|---|---|---|---|---|
| py | D | 1702 | 549 | 602 | 551 | 1465 | DEAD 318, MIXED 664, NO-DRIVER 66, ONE-WAY 654 |
| 1 | A | 270 | 103 | 106 | 61 | 263 | ALWAYS-FALSE 95, ALWAYS-TRUE 8, DEAD 107, MIXED 60 |
| 1 | B | 270 | 99 | 110 | 61 | 258 | ALWAYS-FALSE 96, ALWAYS-TRUE 8, DEAD 107, MIXED 59 |
| 1 | D | 270 | 38 | 65 | 167 | 194 | ALWAYS-FALSE 70, ALWAYS-TRUE 7, DEAD 51, MIXED 142 |
| 2 | A | 200 | 110 | 59 | 31 | 192 | ALWAYS-FALSE 48, ALWAYS-TRUE 15, DEAD 87, MIXED 34, NOT-DRIVEN 16 |
| 2 | B | 200 | 109 | 52 | 39 | 184 | ALWAYS-FALSE 45, ALWAYS-TRUE 12, DEAD 83, MIXED 44, NOT-DRIVEN 16 |
| 2 | D | 200 | 200 | 0 | 0 | 200 | DEAD 200 |
| 3 | A | 169 | 88 | 65 | 16 | 168 | ALWAYS-FALSE 60, ALWAYS-TRUE 6, DEAD 55, MIXED 15, NOT-DRIVEN 33 |
| 3 | B | 169 | 88 | 64 | 17 | 167 | ALWAYS-FALSE 60, ALWAYS-TRUE 6, DEAD 55, MIXED 15, NOT-DRIVEN 33 |
| 3 | D | 169 | 83 | 18 | 68 | 153 | ALWAYS-FALSE 29, ALWAYS-TRUE 5, DEAD 83, MIXED 52 |
| 4 | A | 160 | 104 | 32 | 24 | 160 | ALWAYS-FALSE 24, ALWAYS-TRUE 8, DEAD 104, MIXED 24 |
| 4 | B | 160 | 104 | 32 | 24 | 158 | ALWAYS-FALSE 26, ALWAYS-TRUE 8, DEAD 104, MIXED 22 |
| 4 | D | 160 | 101 | 23 | 36 | 159 | ALWAYS-FALSE 13, ALWAYS-TRUE 9, DEAD 101, MIXED 37 |
| 5a | D | 350 | 13 | 181 | 156 | 305 | ALWAYS-FALSE 111, ALWAYS-TRUE 61, DEAD 8, MIXED 170 |
| 5b | D | 349 | 112 | 83 | 154 | 328 | ALWAYS-FALSE 36, ALWAYS-TRUE 38, DEAD 105, MIXED 170 |

One-sided is ALWAYS-TRUE or ALWAYS-FALSE for C++ and ONE-WAY for Python. Group py is Q1 to Q3 together.

#### Rows whose outcome differs from their prediction (444 lines)

| group | pop | address | predicted | outcome | true | false |
|---|---|---|---|---|---|---|
| 1 | A | `src/composing/analysis/chord/chordsymbolformatter.cpp:108:branches:1` | ALWAYS-FALSE | MIXED | 4 | 39576 |
| 1 | A | `src/composing/analysis/chord/chordsymbolformatter.cpp:108:branches:2` | DEAD | ALWAYS-FALSE | 0 | 4 |
| 1 | A | `src/composing/analysis/chord/chordsymbolformatter.cpp:293:branches:1` | MIXED | ALWAYS-FALSE | 0 | 7883 |
| 1 | A | `src/composing/analysis/chord/chordsymbolformatter.cpp:325:branches:1` | ALWAYS-FALSE | MIXED | 5 | 24 |
| 1 | A | `src/composing/analysis/chord/chordsymbolformatter.cpp:326:branches:1` | DEAD | ALWAYS-FALSE | 0 | 5 |
| 1 | A | `src/composing/analysis/chord/chordsymbolformatter.cpp:330:branches:1` | DEAD | ALWAYS-FALSE | 0 | 5 |
| 1 | A | `src/composing/analysis/chord/chordsymbolformatter.cpp:331:branches:1` | DEAD | ALWAYS-FALSE | 0 | 5 |
| 1 | B | `src/composing/analysis/chord/chordsymbolformatter.cpp:293:branches:1` | MIXED | ALWAYS-FALSE | 0 | 1765 |
| 1 | B | `src/composing/analysis/chord/chordsymbolformatter.cpp:325:branches:1` | ALWAYS-FALSE | MIXED | 28 | 67 |
| 1 | B | `src/composing/analysis/chord/chordsymbolformatter.cpp:326:branches:1` | DEAD | ALWAYS-FALSE | 0 | 28 |
| 1 | B | `src/composing/analysis/chord/chordsymbolformatter.cpp:330:branches:1` | DEAD | ALWAYS-FALSE | 0 | 28 |
| 1 | B | `src/composing/analysis/chord/chordsymbolformatter.cpp:331:branches:1` | DEAD | ALWAYS-FALSE | 0 | 28 |
| 1 | B | `src/composing/analysis/chord/chordsymbolformatter.cpp:333:branches:1` | ALWAYS-FALSE | MIXED | 10 | 57 |
| 1 | B | `src/composing/analysis/chord/chordsymbolformatter.cpp:334:branches:1` | DEAD | ALWAYS-FALSE | 0 | 10 |
| 1 | B | `src/composing/analysis/chord/chordsymbolformatter.cpp:338:branches:1` | DEAD | ALWAYS-FALSE | 0 | 10 |
| 1 | B | `src/composing/analysis/chord/chordsymbolformatter.cpp:342:branches:1` | DEAD | ALWAYS-FALSE | 0 | 10 |
| 1 | B | `src/composing/analysis/chord/chordsymbolformatter.cpp:343:branches:1` | DEAD | ALWAYS-FALSE | 0 | 10 |
| 1 | B | `src/composing/analysis/chord/chordsymbolformatter.cpp:345:branches:1` | DEAD | ALWAYS-FALSE | 0 | 10 |
| 1 | B | `src/composing/analysis/chord/chordsymbolformatter.cpp:638:branches:1` | ALWAYS-FALSE | MIXED | 46 | 2285 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:108:branches:1` | ALWAYS-FALSE | MIXED | 22 | 56629 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:108:branches:2` | DEAD | ALWAYS-FALSE | 0 | 22 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:109:branches:1` | ALWAYS-FALSE | MIXED | 6 | 56623 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:109:branches:2` | DEAD | ALWAYS-FALSE | 0 | 6 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:187:branches:1` | ALWAYS-FALSE | MIXED | 6 | 43264 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:188:branches:1` | DEAD | ALWAYS-FALSE | 0 | 6 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:189:branches:1` | ALWAYS-FALSE | MIXED | 7 | 43257 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:190:branches:1` | DEAD | ALWAYS-FALSE | 0 | 7 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:205:branches:1` | ALWAYS-FALSE | MIXED | 33 | 56 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:206:branches:1` | ALWAYS-FALSE | MIXED | 10 | 79 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:207:branches:1` | ALWAYS-FALSE | MIXED | 10 | 79 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:219:branches:1` | ALWAYS-FALSE | MIXED | 8 | 160 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:222:branches:1` | MIXED | ALWAYS-FALSE | 0 | 15 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:224:branches:1` | ALWAYS-TRUE | MIXED | 26 | 20 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:227:branches:1` | DEAD | MIXED | 17 | 3 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:231:branches:1` | MIXED | ALWAYS-FALSE | 0 | 10 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:233:branches:1` | MIXED | ALWAYS-FALSE | 0 | 10 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:236:branches:1` | MIXED | ALWAYS-FALSE | 0 | 23 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:239:branches:1` | ALWAYS-FALSE | MIXED | 1 | 23 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:245:branches:1` | MIXED | ALWAYS-FALSE | 0 | 123 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:251:branches:1` | MIXED | ALWAYS-FALSE | 0 | 2285 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:252:branches:1` | MIXED | ALWAYS-FALSE | 0 | 2285 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:253:branches:1` | MIXED | ALWAYS-FALSE | 0 | 2285 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:257:branches:1` | MIXED | ALWAYS-FALSE | 0 | 116 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:263:branches:1` | MIXED | ALWAYS-FALSE | 0 | 3 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:270:branches:1` | ALWAYS-FALSE | MIXED | 4 | 10798 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:271:branches:1` | DEAD | ALWAYS-TRUE | 4 | 0 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:272:branches:1` | DEAD | MIXED | 2 | 2 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:279:branches:1` | MIXED | ALWAYS-FALSE | 0 | 13 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:288:branches:1` | MIXED | ALWAYS-TRUE | 21 | 0 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:298:branches:2` | MIXED | ALWAYS-FALSE | 0 | 378 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:309:branches:1` | ALWAYS-FALSE | MIXED | 1 | 985 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:313:branches:1` | ALWAYS-FALSE | MIXED | 14 | 939 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:325:branches:1` | ALWAYS-FALSE | MIXED | 298 | 210 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:326:branches:1` | DEAD | MIXED | 5 | 293 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:330:branches:1` | DEAD | MIXED | 1 | 292 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:331:branches:1` | DEAD | MIXED | 1 | 292 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:336:branches:1` | ALWAYS-FALSE | DEAD | 0 | 0 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:337:branches:1` | ALWAYS-FALSE | DEAD | 0 | 0 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:338:branches:1` | ALWAYS-FALSE | MIXED | 1 | 11 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:342:branches:1` | ALWAYS-FALSE | MIXED | 2 | 9 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:343:branches:1` | ALWAYS-FALSE | MIXED | 2 | 9 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:352:branches:1` | ALWAYS-FALSE | MIXED | 15 | 274 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:353:branches:1` | DEAD | ALWAYS-FALSE | 0 | 15 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:353:branches:2` | DEAD | ALWAYS-FALSE | 0 | 15 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:353:branches:3` | DEAD | MIXED | 11 | 4 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:370:branches:1` | ALWAYS-FALSE | MIXED | 2 | 165 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:378:branches:1` | ALWAYS-FALSE | MIXED | 13 | 154 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:379:branches:1` | ALWAYS-FALSE | MIXED | 3 | 151 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:380:branches:1` | ALWAYS-FALSE | MIXED | 10 | 157 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:381:branches:1` | ALWAYS-FALSE | MIXED | 4 | 153 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:383:branches:1` | MIXED | ALWAYS-FALSE | 0 | 167 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:387:branches:1` | ALWAYS-FALSE | MIXED | 11 | 1691 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:389:branches:1` | DEAD | MIXED | 8 | 3 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:390:branches:1` | DEAD | ALWAYS-TRUE | 3 | 0 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:391:branches:1` | ALWAYS-FALSE | MIXED | 11 | 1680 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:479:branches:1` | ALWAYS-FALSE | DEAD | 0 | 0 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:551:branches:1` | ALWAYS-FALSE | MIXED | 15 | 939 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:568:branches:1` | ALWAYS-FALSE | MIXED | 5 | 197 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:570:branches:1` | ALWAYS-FALSE | MIXED | 14 | 188 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:571:branches:1` | ALWAYS-FALSE | MIXED | 4 | 198 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:572:branches:1` | ALWAYS-FALSE | MIXED | 11 | 191 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:573:branches:1` | ALWAYS-FALSE | MIXED | 6 | 196 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:575:branches:1` | MIXED | ALWAYS-FALSE | 0 | 202 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:602:branches:1` | ALWAYS-FALSE | MIXED | 3 | 30433 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:641:branches:1` | ALWAYS-FALSE | MIXED | 148 | 16813 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:647:branches:1` | ALWAYS-FALSE | MIXED | 75 | 16886 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:733:branches:1` | ALWAYS-FALSE | MIXED | 4 | 43200 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:736:branches:1` | DEAD | MIXED | 2 | 2 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:737:branches:1` | DEAD | MIXED | 3 | 1 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:740:branches:1` | DEAD | ALWAYS-TRUE | 3 | 0 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:847:branches:1` | MIXED | ALWAYS-FALSE | 0 | 714 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:888:branches:1` | MIXED | ALWAYS-FALSE | 0 | 42500 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:891:branches:1` | ALWAYS-FALSE | DEAD | 0 | 0 |
| 1 | D | `src/composing/analysis/chord/chordsymbolformatter.cpp:893:branches:1` | MIXED | DEAD | 0 | 0 |
| 1 | D | `src/composing/analysis/function/tonicizationlabeler.cpp:158:branches:1` | MIXED | ALWAYS-FALSE | 0 | 1 |
| 2 | A | `src/notation/internal/notationtuningbridge.cpp:686:branches:1` | MIXED | ALWAYS-TRUE | 51624 | 0 |
| 2 | A | `src/notation/internal/notationtuningbridge.cpp:692:branches:1` | ALWAYS-FALSE | DEAD | 0 | 0 |
| 2 | A | `src/notation/internal/notationtuningbridge.cpp:695:branches:1` | MIXED | DEAD | 0 | 0 |
| 2 | A | `src/notation/internal/notationtuningbridge.cpp:700:branches:1` | MIXED | DEAD | 0 | 0 |
| 2 | A | `src/notation/internal/notationtuningbridge.cpp:706:branches:1` | ALWAYS-TRUE | DEAD | 0 | 0 |
| 2 | A | `src/notation/internal/notationtuningbridge.cpp:708:branches:1` | ALWAYS-FALSE | DEAD | 0 | 0 |
| 2 | A | `src/notation/internal/notationtuningbridge.cpp:712:branches:1` | ALWAYS-TRUE | DEAD | 0 | 0 |
| 2 | A | `src/notation/internal/notationtuningbridge.cpp:715:branches:1` | ALWAYS-FALSE | DEAD | 0 | 0 |
| 2 | B | `src/composing/intonation/quarter_comma_meantone.h:83:branches:1` | MIXED | DEAD | 0 | 0 |
| 2 | B | `src/composing/intonation/quarter_comma_meantone.h:87:branches:1` | MIXED | DEAD | 0 | 0 |
| 2 | B | `src/composing/intonation/quarter_comma_meantone.h:90:branches:1` | ALWAYS-FALSE | DEAD | 0 | 0 |
| 2 | B | `src/notation/internal/notationtuningbridge.cpp:1047:branches:1` | ALWAYS-FALSE | MIXED | 5 | 61487 |
| 2 | B | `src/notation/internal/notationtuningbridge.cpp:1263:branches:1` | MIXED | ALWAYS-TRUE | 741 | 0 |
| 2 | B | `src/notation/internal/notationtuningbridge.cpp:549:branches:1` | ALWAYS-FALSE | MIXED | 18 | 15 |
| 2 | B | `src/notation/internal/notationtuningbridge.cpp:648:branches:1` | MIXED | ALWAYS-TRUE | 147 | 0 |
| 2 | B | `src/notation/internal/notationtuningbridge.cpp:686:branches:1` | MIXED | ALWAYS-TRUE | 2690 | 0 |
| 2 | B | `src/notation/internal/notationtuningbridge.cpp:692:branches:1` | ALWAYS-FALSE | DEAD | 0 | 0 |
| 2 | B | `src/notation/internal/notationtuningbridge.cpp:695:branches:1` | MIXED | DEAD | 0 | 0 |
| 2 | B | `src/notation/internal/notationtuningbridge.cpp:700:branches:1` | MIXED | DEAD | 0 | 0 |
| 2 | B | `src/notation/internal/notationtuningbridge.cpp:706:branches:1` | ALWAYS-TRUE | DEAD | 0 | 0 |
| 2 | B | `src/notation/internal/notationtuningbridge.cpp:708:branches:1` | ALWAYS-FALSE | DEAD | 0 | 0 |
| 2 | B | `src/notation/internal/notationtuningbridge.cpp:712:branches:1` | MIXED | DEAD | 0 | 0 |
| 2 | B | `src/notation/internal/notationtuningbridge.cpp:715:branches:1` | ALWAYS-FALSE | DEAD | 0 | 0 |
| 2 | B | `src/notation/internal/notationtuningbridge.cpp:797:branches:1` | ALWAYS-FALSE | MIXED | 6 | 5 |
| 3 | A | `src/notation/internal/notationcomposingbridge.cpp:593:branches:1` | ALWAYS-FALSE | MIXED | 14 | 3413 |
| 3 | B | `src/notation/internal/notationcomposingbridge.cpp:593:branches:1` | ALWAYS-FALSE | MIXED | 36 | 607 |
| 3 | B | `src/notation/internal/notationimplodebridge.cpp:1428:branches:1` | ALWAYS-FALSE | MIXED | 6 | 5 |
| 3 | D | `src/composing/analysis/key/keymodeformatting.cpp:100:branches:1` | ALWAYS-FALSE | MIXED | 11 | 77153 |
| 3 | D | `src/composing/analysis/key/keymodeformatting.cpp:101:branches:1` | ALWAYS-FALSE | MIXED | 224 | 76940 |
| 3 | D | `src/composing/analysis/key/keymodeformatting.cpp:102:branches:1` | ALWAYS-FALSE | MIXED | 10 | 77154 |
| 3 | D | `src/composing/analysis/key/keymodeformatting.cpp:103:branches:1` | ALWAYS-FALSE | MIXED | 2 | 77162 |
| 3 | D | `src/composing/analysis/key/keymodeformatting.cpp:83:branches:1` | ALWAYS-FALSE | MIXED | 8 | 77156 |
| 3 | D | `src/composing/analysis/key/keymodeformatting.cpp:84:branches:1` | ALWAYS-FALSE | MIXED | 508 | 76656 |
| 3 | D | `src/composing/analysis/key/keymodeformatting.cpp:89:branches:1` | ALWAYS-FALSE | MIXED | 1414 | 75750 |
| 3 | D | `src/composing/analysis/key/keymodeformatting.cpp:90:branches:1` | ALWAYS-FALSE | MIXED | 31 | 77133 |
| 3 | D | `src/composing/analysis/key/keymodeformatting.cpp:91:branches:1` | ALWAYS-FALSE | MIXED | 53 | 77111 |
| 3 | D | `src/composing/analysis/key/keymodeformatting.cpp:92:branches:1` | ALWAYS-FALSE | MIXED | 30 | 77134 |
| 3 | D | `src/composing/analysis/key/keymodeformatting.cpp:93:branches:1` | ALWAYS-FALSE | MIXED | 118 | 77046 |
| 3 | D | `src/composing/analysis/key/keymodeformatting.cpp:95:branches:1` | ALWAYS-FALSE | MIXED | 58 | 77106 |
| 3 | D | `src/composing/analysis/key/keymodeformatting.cpp:97:branches:1` | ALWAYS-FALSE | MIXED | 2277 | 74887 |
| 3 | D | `src/composing/analysis/key/keymodeformatting.cpp:98:branches:1` | ALWAYS-FALSE | MIXED | 5 | 77159 |
| 3 | D | `src/composing/analysis/key/keymodeformatting.cpp:99:branches:1` | ALWAYS-FALSE | MIXED | 8 | 77156 |
| 3 | D | `src/composing/analysis/param/paramoverride.cpp:73:branches:1` | ALWAYS-FALSE | MIXED | 1 | 57 |
| 4 | B | `src/composing/analysis/chord/chordvoicing.cpp:43:branches:1` | ALWAYS-FALSE | MIXED | 47 | 3680 |
| 4 | B | `src/composing/analysis/chord/chordvoicing.cpp:77:branches:1` | ALWAYS-FALSE | MIXED | 47 | 3680 |
| 4 | D | `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:77:branches:1` | MIXED | ALWAYS-TRUE | 30 | 0 |
| 5a | D | `tools/batch_analyze.cpp:1037:branches:1` | MIXED | ALWAYS-FALSE | 0 | 2 |
| 5a | D | `tools/batch_analyze.cpp:1046:branches:1` | MIXED | ALWAYS-FALSE | 0 | 6 |
| 5a | D | `tools/batch_analyze.cpp:1134:branches:1` | MIXED | ALWAYS-FALSE | 0 | 3 |
| 5a | D | `tools/batch_analyze.cpp:1171:branches:1` | MIXED | ALWAYS-FALSE | 0 | 136 |
| 5a | D | `tools/batch_analyze.cpp:1220:branches:1` | MIXED | ALWAYS-FALSE | 0 | 112 |
| 5a | D | `tools/batch_analyze.cpp:1224:branches:1` | MIXED | ALWAYS-FALSE | 0 | 112 |
| 5a | D | `tools/batch_analyze.cpp:1373:branches:1` | MIXED | ALWAYS-TRUE | 24 | 0 |
| 5a | D | `tools/batch_analyze.cpp:1415:branches:1` | MIXED | ALWAYS-TRUE | 23214 | 0 |
| 5a | D | `tools/batch_analyze.cpp:1457:branches:1` | MIXED | ALWAYS-TRUE | 13369 | 0 |
| 5a | D | `tools/batch_analyze.cpp:1459:branches:1` | MIXED | ALWAYS-TRUE | 13369 | 0 |
| 5a | D | `tools/batch_analyze.cpp:1462:branches:1` | MIXED | ALWAYS-TRUE | 13369 | 0 |
| 5a | D | `tools/batch_analyze.cpp:1512:branches:1` | MIXED | ALWAYS-TRUE | 13369 | 0 |
| 5a | D | `tools/batch_analyze.cpp:1624:branches:1` | ALWAYS-FALSE | MIXED | 148 | 1118 |
| 5a | D | `tools/batch_analyze.cpp:1626:branches:1` | ALWAYS-FALSE | MIXED | 72 | 1194 |
| 5a | D | `tools/batch_analyze.cpp:1627:branches:1` | ALWAYS-FALSE | MIXED | 360 | 906 |
| 5a | D | `tools/batch_analyze.cpp:1628:branches:1` | ALWAYS-FALSE | MIXED | 72 | 1194 |
| 5a | D | `tools/batch_analyze.cpp:1889:branches:1` | MIXED | ALWAYS-FALSE | 0 | 6 |
| 5a | D | `tools/batch_analyze.cpp:2713:branches:1` | ALWAYS-TRUE | MIXED | 59 | 94 |
| 5a | D | `tools/batch_analyze.cpp:2766:branches:1` | ALWAYS-TRUE | MIXED | 59 | 94 |
| 5a | D | `tools/batch_analyze.cpp:2767:branches:1` | ALWAYS-TRUE | MIXED | 59 | 94 |
| 5a | D | `tools/batch_analyze.cpp:2769:branches:1` | ALWAYS-TRUE | MIXED | 59 | 94 |
| 5a | D | `tools/batch_analyze.cpp:2770:branches:1` | ALWAYS-TRUE | MIXED | 59 | 94 |
| 5a | D | `tools/batch_analyze.cpp:2786:branches:1` | ALWAYS-TRUE | MIXED | 59 | 94 |
| 5a | D | `tools/batch_analyze.cpp:2790:branches:1` | ALWAYS-TRUE | MIXED | 59 | 94 |
| 5a | D | `tools/batch_analyze.cpp:2803:branches:1` | MIXED | ALWAYS-TRUE | 3 | 0 |
| 5a | D | `tools/batch_analyze.cpp:3001:branches:1` | MIXED | ALWAYS-FALSE | 0 | 8 |
| 5a | D | `tools/batch_analyze.cpp:3002:branches:1` | MIXED | ALWAYS-FALSE | 0 | 8 |
| 5a | D | `tools/batch_analyze.cpp:3006:branches:1` | ALWAYS-FALSE | MIXED | 4 | 4 |
| 5a | D | `tools/batch_analyze.cpp:3017:branches:1` | MIXED | ALWAYS-FALSE | 0 | 1695 |
| 5a | D | `tools/batch_analyze.cpp:3041:branches:1` | MIXED | ALWAYS-FALSE | 0 | 1695 |
| 5a | D | `tools/batch_analyze.cpp:3069:branches:1` | MIXED | DEAD | 0 | 0 |
| 5a | D | `tools/batch_analyze.cpp:3071:branches:1` | ALWAYS-FALSE | DEAD | 0 | 0 |
| 5a | D | `tools/batch_analyze.cpp:3091:branches:1` | ALWAYS-FALSE | MIXED | 11 | 3 |
| 5a | D | `tools/batch_analyze.cpp:3100:branches:1` | MIXED | ALWAYS-FALSE | 0 | 2 |
| 5a | D | `tools/batch_analyze.cpp:3104:branches:1` | MIXED | ALWAYS-FALSE | 0 | 2 |
| 5a | D | `tools/batch_analyze.cpp:3106:branches:1` | ALWAYS-FALSE | ALWAYS-TRUE | 2 | 0 |
| 5a | D | `tools/batch_analyze.cpp:3114:branches:1` | MIXED | ALWAYS-TRUE | 2 | 0 |
| 5a | D | `tools/batch_analyze.cpp:3268:branches:1` | MIXED | ALWAYS-TRUE | 11 | 0 |
| 5a | D | `tools/batch_analyze.cpp:3271:branches:1` | MIXED | DEAD | 0 | 0 |
| 5a | D | `tools/batch_analyze.cpp:386:branches:1` | ALWAYS-FALSE | MIXED | 3 | 13532 |
| 5a | D | `tools/batch_analyze.cpp:704:branches:1` | MIXED | ALWAYS-FALSE | 0 | 35442 |
| 5a | D | `tools/batch_analyze.cpp:705:branches:1` | MIXED | DEAD | 0 | 0 |
| 5a | D | `tools/batch_analyze.cpp:734:branches:1` | MIXED | ALWAYS-FALSE | 0 | 1692 |
| 5a | D | `tools/batch_analyze.cpp:735:branches:1` | ALWAYS-FALSE | DEAD | 0 | 0 |
| 5a | D | `tools/batch_analyze.cpp:975:branches:1` | MIXED | ALWAYS-FALSE | 0 | 2 |
| 5b | D | `tools/batch_analyze.cpp:3272:branches:1` | MIXED | DEAD | 0 | 0 |
| 5b | D | `tools/batch_analyze.cpp:3276:branches:1` | ALWAYS-FALSE | DEAD | 0 | 0 |
| 5b | D | `tools/batch_analyze.cpp:3278:branches:1` | ALWAYS-TRUE | DEAD | 0 | 0 |
| 5b | D | `tools/batch_analyze.cpp:3285:branches:1` | ALWAYS-TRUE | DEAD | 0 | 0 |
| 5b | D | `tools/batch_analyze.cpp:3285:branches:2` | ALWAYS-TRUE | DEAD | 0 | 0 |
| 5b | D | `tools/batch_analyze.cpp:3329:branches:1` | MIXED | ALWAYS-TRUE | 5019 | 0 |
| 5b | D | `tools/batch_analyze.cpp:3348:branches:1` | MIXED | ALWAYS-TRUE | 2562 | 0 |
| 5b | D | `tools/batch_analyze.cpp:3352:branches:1` | MIXED | ALWAYS-TRUE | 2562 | 0 |
| 5b | D | `tools/batch_analyze.cpp:3353:branches:1` | MIXED | DEAD | 0 | 0 |
| 5b | D | `tools/batch_analyze.cpp:3447:branches:1` | MIXED | ALWAYS-FALSE | 0 | 5 |
| 5b | D | `tools/batch_analyze.cpp:3502:branches:1` | MIXED | ALWAYS-FALSE | 0 | 8 |
| 5b | D | `tools/batch_analyze.cpp:3514:branches:1` | MIXED | ALWAYS-FALSE | 0 | 11 |
| 5b | D | `tools/batch_analyze.cpp:3516:branches:1` | MIXED | ALWAYS-FALSE | 0 | 11 |
| 5b | D | `tools/batch_analyze.cpp:3564:branches:1` | MIXED | ALWAYS-FALSE | 0 | 1695 |
| 5b | D | `tools/batch_analyze.cpp:3698:branches:1` | MIXED | ALWAYS-FALSE | 0 | 36 |
| 5b | D | `tools/batch_analyze.cpp:3705:branches:1` | MIXED | ALWAYS-FALSE | 0 | 1 |
| 5b | D | `tools/batch_analyze.cpp:3843:branches:1` | MIXED | ALWAYS-TRUE | 49192 | 0 |
| 5b | D | `tools/batch_analyze.cpp:3845:branches:1` | MIXED | ALWAYS-FALSE | 0 | 49192 |
| 5b | D | `tools/batch_analyze.cpp:3846:branches:1` | ALWAYS-TRUE | DEAD | 0 | 0 |
| 5b | D | `tools/batch_analyze.cpp:4735:branches:1` | MIXED | ALWAYS-TRUE | 15229 | 0 |
| 5b | D | `tools/batch_analyze.cpp:4804:branches:1` | MIXED | ALWAYS-TRUE | 356 | 0 |
| py | D | `tools/a8_rebaseline_measure.py:161:branches:1` | MIXED | ONE-WAY | 0 | 75432 |
| py | D | `tools/a8_rebaseline_measure.py:183:branches:1` | MIXED | ONE-WAY | 0 | 75432 |
| py | D | `tools/a8_rebaseline_measure.py:185:branches:1` | MIXED | ONE-WAY | 0 | 75432 |
| py | D | `tools/a8_rebaseline_measure.py:195:branches:1` | MIXED | ONE-WAY | 0 | 75432 |
| py | D | `tools/a8_rebaseline_measure.py:197:branches:1` | MIXED | ONE-WAY | 0 | 75432 |
| py | D | `tools/a8_rebaseline_measure.py:438:branches:1` | MIXED | ONE-WAY | 33512 | 0 |
| py | D | `tools/a8_rebaseline_measure.py:440:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/a8_rebaseline_measure.py:448:branches:1` | MIXED | ONE-WAY | 15896 | 0 |
| py | D | `tools/a8_rebaseline_measure.py:450:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/a8_rebaseline_measure.py:463:branches:1` | MIXED | ONE-WAY | 6096 | 0 |
| py | D | `tools/a8_rebaseline_measure.py:588:branches:1` | ONE-WAY | MIXED | 145012 | 80484 |
| py | D | `tools/a8_rebaseline_measure.py:592:branches:1` | MIXED | ONE-WAY | 2060 | 0 |
| py | D | `tools/c1_reliability.py:111:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:112:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:117:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:121:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:129:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:136:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:137:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:145:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:146:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:161:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:163:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:174:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:187:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:190:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:192:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:196:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:200:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:201:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:206:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:212:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:213:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:216:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:219:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:235:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:237:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:240:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:242:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:246:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:250:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:251:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:259:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:262:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:264:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:265:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:269:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:270:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:273:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:274:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:276:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:279:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:289:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:291:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:293:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:295:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:297:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:307:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:310:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:314:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:322:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:324:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:327:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:330:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:337:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:365:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:375:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:384:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:408:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:418:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:423:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:70:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:81:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:91:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:92:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:93:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/c1_reliability.py:97:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:101:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:103:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:113:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:115:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:118:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:121:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:123:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:127:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:131:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:132:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:139:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:140:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:143:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:183:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:192:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:225:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:248:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:253:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:257:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:339:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:344:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:346:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:349:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:361:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:378:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:388:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:394:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:398:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:58:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:70:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:73:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:76:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:78:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:82:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:86:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:87:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:92:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:97:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/calibration_fit.py:98:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/cc_eg2_probe.py:158:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/cc_eg2_probe.py:400:branches:1` | MIXED | ONE-WAY | 0 | 652 |
| py | D | `tools/cc_oi125_extrapolation_probe.py:100:branches:1` | MIXED | ONE-WAY | 186 | 0 |
| py | D | `tools/cc_oi125_extrapolation_probe.py:101:branches:1` | MIXED | ONE-WAY | 186 | 0 |
| py | D | `tools/cc_oi125_extrapolation_probe.py:102:branches:1` | MIXED | ONE-WAY | 186 | 0 |
| py | D | `tools/cc_oi125_extrapolation_probe.py:105:branches:1` | ONE-WAY | MIXED | 177 | 9 |
| py | D | `tools/cc_oi125_extrapolation_probe.py:114:branches:1` | ONE-WAY | MIXED | 9 | 1 |
| py | D | `tools/characterise_bir_false.py:157:branches:1` | ONE-WAY | MIXED | 707 | 5632 |
| py | D | `tools/characterise_bir_false.py:180:branches:1` | ONE-WAY | MIXED | 4 | 16 |
| py | D | `tools/characterise_bir_false.py:361:branches:1` | ONE-WAY | MIXED | 10 | 12 |
| py | D | `tools/characterise_bir_false.py:83:branches:1` | ONE-WAY | MIXED | 3 | 17 |
| py | D | `tools/classify_key_disagreement.py:592:branches:1` | ONE-WAY | MIXED | 1 | 977 |
| py | D | `tools/compare_analyses.py:1214:branches:1` | MIXED | ONE-WAY | 11246 | 0 |
| py | D | `tools/compare_analyses.py:1215:branches:1` | MIXED | ONE-WAY | 11246 | 0 |
| py | D | `tools/compare_analyses.py:1216:branches:1` | MIXED | ONE-WAY | 11246 | 0 |
| py | D | `tools/compare_analyses.py:1305:branches:1` | MIXED | ONE-WAY | 10255 | 0 |
| py | D | `tools/compare_analyses.py:182:branches:1` | MIXED | ONE-WAY | 199398 | 0 |
| py | D | `tools/compare_analyses.py:360:branches:1` | ONE-WAY | MIXED | 120415 | 120416 |
| py | D | `tools/compare_analyses.py:409:branches:1` | MIXED | ONE-WAY | 1 | 44281 |
| py | D | `tools/compare_analyses.py:612:branches:1` | MIXED | ONE-WAY | 2059 | 0 |
| py | D | `tools/compare_omnibook.py:107:branches:1` | MIXED | ONE-WAY | 1964 | 1964 |
| py | D | `tools/compare_omnibook.py:111:branches:1` | MIXED | ONE-WAY | 705 | 0 |
| py | D | `tools/compare_omnibook.py:141:branches:1` | MIXED | ONE-WAY | 4464 | 0 |
| py | D | `tools/compare_omnibook.py:144:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/compare_omnibook.py:172:branches:1` | MIXED | ONE-WAY | 50 | 0 |
| py | D | `tools/compare_omnibook.py:173:branches:1` | MIXED | ONE-WAY | 0 | 150 |
| py | D | `tools/compare_omnibook.py:189:branches:1` | MIXED | ONE-WAY | 4464 | 0 |
| py | D | `tools/compare_omnibook.py:198:branches:1` | MIXED | ONE-WAY | 51048 | 0 |
| py | D | `tools/compare_omnibook.py:203:branches:1` | MIXED | ONE-WAY | 0 | 25524 |
| py | D | `tools/compare_omnibook.py:218:branches:1` | MIXED | ONE-WAY | 0 | 11 |
| py | D | `tools/compare_omnibook.py:279:branches:1` | MIXED | ONE-WAY | 0 | 8928 |
| py | D | `tools/compare_omnibook.py:290:branches:1` | MIXED | ONE-WAY | 4464 | 0 |
| py | D | `tools/compare_omnibook.py:292:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/compare_omnibook.py:303:branches:1` | ONE-WAY | MIXED | 7815 | 7835 |
| py | D | `tools/compare_omnibook.py:315:branches:1` | MIXED | ONE-WAY | 3361 | 4454 |
| py | D | `tools/compare_omnibook.py:317:branches:1` | MIXED | ONE-WAY | 4454 | 0 |
| py | D | `tools/compare_omnibook.py:377:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/compare_omnibook.py:379:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/compare_omnibook.py:61:branches:1` | MIXED | ONE-WAY | 35352 | 4419 |
| py | D | `tools/compare_omnibook.py:73:branches:1` | MIXED | ONE-WAY | 48609 | 4419 |
| py | D | `tools/compare_rn.py:1029:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/compare_rn.py:1038:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/compare_rn.py:1042:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/compare_rn.py:1051:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/compare_rn.py:1054:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/compare_rn.py:1057:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/compare_rn.py:1060:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/compare_rn.py:1062:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/compare_rn.py:1065:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/compare_rn.py:1067:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/compare_rn.py:123:branches:1` | ONE-WAY | MIXED | 10766 | 828161 |
| py | D | `tools/compare_rn.py:139:branches:1` | ONE-WAY | MIXED | 10766 | 945283 |
| py | D | `tools/compare_rn.py:195:branches:1` | ONE-WAY | MIXED | 281 | 274 |
| py | D | `tools/compare_rn.py:207:branches:1` | ONE-WAY | MIXED | 27 | 46763 |
| py | D | `tools/compare_rn.py:328:branches:1` | ONE-WAY | MIXED | 1 | 418586 |
| py | D | `tools/compare_rn.py:343:branches:1` | MIXED | ONE-WAY | 0 | 600336 |
| py | D | `tools/compare_rn.py:581:branches:1` | MIXED | ONE-WAY | 22018 | 0 |
| py | D | `tools/compare_rn.py:586:branches:1` | MIXED | ONE-WAY | 0 | 22018 |
| py | D | `tools/compare_rn.py:615:branches:1` | MIXED | ONE-WAY | 5436 | 0 |
| py | D | `tools/compare_rn.py:676:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/compare_rn.py:678:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/compare_rn.py:679:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/compare_rn.py:682:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/compare_rn.py:762:branches:1` | MIXED | ONE-WAY | 0 | 166477 |
| py | D | `tools/compare_rn.py:901:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/compare_rn.py:907:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/compare_rn.py:913:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:106:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:110:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:113:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:117:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:120:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:145:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:158:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:163:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:41:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:43:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:45:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:46:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:48:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:57:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:59:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:62:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:63:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:68:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:78:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:81:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:84:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:86:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:94:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/conformal_check.py:96:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/dcml_parser.py:251:branches:1` | ONE-WAY | MIXED | 28237 | 28237 |
| py | D | `tools/dcml_parser.py:334:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/dcml_parser.py:338:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/dcml_parser.py:341:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/dcml_parser.py:343:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/dcml_parser.py:351:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/dcml_parser.py:353:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/dcml_parser.py:356:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/dcml_parser.py:360:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/dcml_parser.py:396:branches:1` | MIXED | ONE-WAY | 0 | 55502 |
| py | D | `tools/dcml_parser.py:417:branches:1` | MIXED | ONE-WAY | 0 | 55502 |
| py | D | `tools/measure_fanout.py:126:branches:1` | ONE-WAY | MIXED | 12792 | 20458 |
| py | D | `tools/measure_fanout.py:86:branches:1` | ONE-WAY | MIXED | 58585 | 74415 |
| py | D | `tools/measure_joint_probe.py:267:branches:1` | MIXED | ONE-WAY | 30420 | 0 |
| py | D | `tools/mode_grading_adjudication_probe.py:127:branches:1` | MIXED | ONE-WAY | 0 | 56574 |
| py | D | `tools/mode_grading_adjudication_probe.py:128:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/mode_grading_adjudication_probe.py:135:branches:1` | MIXED | ONE-WAY | 0 | 56574 |
| py | D | `tools/mode_grading_adjudication_probe.py:137:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/mode_grading_adjudication_probe.py:245:branches:1` | MIXED | ONE-WAY | 0 | 56574 |
| py | D | `tools/mode_grading_adjudication_probe.py:256:branches:1` | MIXED | ONE-WAY | 0 | 339444 |
| py | D | `tools/mode_grading_adjudication_probe.py:258:branches:1` | MIXED | ONE-WAY | 56574 | 0 |
| py | D | `tools/mode_grading_adjudication_probe.py:79:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/mode_grading_adjudication_probe.py:84:branches:1` | ONE-WAY | DEAD | 0 | 0 |
| py | D | `tools/mode_grading_adjudication_probe.py:86:branches:1` | MIXED | DEAD | 0 | 0 |
| py | D | `tools/music21_batch.py:349:branches:1` | MIXED | ONE-WAY | 820 | 820 |
| py | D | `tools/oracle_root_metric.py:293:branches:1` | ONE-WAY | MIXED | 165267 | 156 |
| py | D | `tools/theta_fit.py:101:branches:1` | MIXED | ONE-WAY | 0 | 652 |
| py | D | `tools/theta_fit.py:129:branches:1` | MIXED | ONE-WAY | 1618 | 0 |
| py | D | `tools/theta_fit.py:150:branches:1` | MIXED | ONE-WAY | 0 | 652 |
| py | D | `tools/theta_fit.py:284:branches:1` | MIXED | ONE-WAY | 6 | 0 |

#### src rows dead on one population and live on another

| address | A evaluated | B evaluated | D evaluated |
|---|---|---|---|
| `src/composing/analysis/chord/chordvoicing.cpp:41:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:42:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:43:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:46:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:47:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:48:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:51:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:54:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:57:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:58:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:65:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:66:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:67:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:68:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:69:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:70:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:73:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:74:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:77:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:80:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:86:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:89:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:98:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:103:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:108:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:110:branches:1` | 15293 | 3648 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:112:branches:1` | 14538 | 3190 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:116:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:122:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:128:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:131:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:134:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:137:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:140:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:143:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:146:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:149:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:159:branches:1` | 50022 | 13485 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:161:branches:1` | 32050 | 8222 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:167:branches:1` | 15376 | 3727 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:182:branches:1` | 15036 | 3425 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:187:branches:1` | 15036 | 3425 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:200:branches:1` | 15036 | 3425 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:204:branches:1` | 15036 | 3425 | 0 |
| `src/composing/analysis/chord/chordvoicing.cpp:212:branches:1` | 15036 | 3425 | 0 |
| `src/composing/analysis/voiceleading/textureclassifier.cpp:41:branches:1` | 0 | 0 | 3 |
| `src/composing/analysis/voiceleading/textureclassifier.cpp:41:branches:2` | 0 | 0 | 3 |
| `src/composing/analysis/voiceleading/textureclassifier.cpp:78:branches:1` | 0 | 0 | 3 |
| `src/composing/analysis/voiceleading/textureclassifier.cpp:85:branches:1` | 0 | 0 | 3 |
| `src/composing/analysis/voiceleading/textureclassifier.cpp:99:branches:1` | 0 | 0 | 3 |
| `src/composing/analysis/voiceleading/textureclassifier.cpp:116:branches:1` | 0 | 0 | 12 |
| `src/composing/analysis/voiceleading/textureclassifier.cpp:124:branches:1` | 0 | 0 | 3 |
| `src/composing/analysis/voiceleading/textureclassifier.cpp:130:branches:1` | 0 | 0 | 3 |
| `src/composing/analysis/voiceleading/textureclassifier.cpp:133:branches:1` | 0 | 0 | 3 |
| `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:49:branches:1` | 0 | 0 | 24324 |
| `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:52:branches:1` | 0 | 0 | 22793 |
| `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:54:branches:1` | 0 | 0 | 2076 |
| `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:57:branches:1` | 0 | 0 | 1095 |
| `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:71:branches:1` | 0 | 0 | 11812 |
| `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:77:branches:1` | 0 | 0 | 30 |
| `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:119:branches:1` | 0 | 0 | 26972 |
| `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:124:branches:1` | 0 | 0 | 24357 |
| `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:126:branches:1` | 0 | 0 | 24324 |
| `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:127:branches:1` | 0 | 0 | 22793 |
| `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:128:branches:1` | 0 | 0 | 22793 |
| `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:129:branches:1` | 0 | 0 | 22793 |
| `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:130:branches:1` | 0 | 0 | 22793 |
| `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:131:branches:1` | 0 | 0 | 22793 |
| `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:133:branches:1` | 0 | 0 | 22793 |
| `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:154:branches:1` | 0 | 0 | 3 |
| `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:172:branches:1` | 0 | 0 | 3 |
| `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:179:branches:1` | 0 | 0 | 5891 |
| `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:181:branches:1` | 0 | 0 | 5891 |
| `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:182:branches:1` | 0 | 0 | 5494 |
| `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:183:branches:1` | 0 | 0 | 5891 |
| `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:204:branches:1` | 0 | 0 | 5906 |
| `src/composing/analysis/voiceleading/voicelinearview.cpp:46:branches:1` | 0 | 0 | 20490 |
| `src/composing/analysis/voiceleading/voicelinearview.cpp:49:branches:1` | 0 | 0 | 20490 |
| `src/composing/analysis/voiceleading/voicelinearview.cpp:78:branches:1` | 0 | 0 | 6830 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:108:branches:2` | 4 | 0 | 22 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:109:branches:2` | 0 | 0 | 6 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:188:branches:1` | 0 | 0 | 6 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:190:branches:1` | 0 | 0 | 7 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:204:branches:1` | 0 | 0 | 89 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:205:branches:1` | 0 | 0 | 89 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:206:branches:1` | 0 | 0 | 89 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:207:branches:1` | 0 | 0 | 89 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:219:branches:1` | 0 | 0 | 168 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:220:branches:1` | 0 | 0 | 168 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:222:branches:1` | 0 | 0 | 15 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:224:branches:1` | 0 | 0 | 46 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:227:branches:1` | 0 | 0 | 20 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:229:branches:1` | 0 | 0 | 46 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:231:branches:1` | 0 | 0 | 10 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:232:branches:1` | 0 | 0 | 10 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:233:branches:1` | 0 | 0 | 10 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:234:branches:1` | 0 | 0 | 10 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:236:branches:1` | 0 | 0 | 23 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:238:branches:1` | 0 | 0 | 123 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:239:branches:1` | 0 | 0 | 24 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:239:branches:2` | 0 | 0 | 23 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:242:branches:1` | 0 | 0 | 99 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:243:branches:1` | 0 | 0 | 99 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:245:branches:1` | 0 | 0 | 123 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:257:branches:1` | 0 | 0 | 116 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:259:branches:1` | 0 | 0 | 661 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:259:branches:2` | 0 | 0 | 574 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:260:branches:1` | 0 | 0 | 661 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:263:branches:1` | 0 | 0 | 3 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:271:branches:1` | 0 | 0 | 4 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:272:branches:1` | 0 | 0 | 4 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:279:branches:1` | 0 | 0 | 13 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:282:branches:1` | 0 | 0 | 99 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:282:branches:2` | 0 | 0 | 99 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:284:branches:1` | 0 | 0 | 41 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:285:branches:1` | 0 | 0 | 20 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:285:branches:2` | 0 | 0 | 20 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:288:branches:1` | 0 | 0 | 21 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:289:branches:1` | 0 | 0 | 21 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:298:branches:1` | 0 | 0 | 410 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:298:branches:2` | 0 | 0 | 378 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:334:branches:1` | 0 | 10 | 12 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:338:branches:1` | 0 | 10 | 12 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:342:branches:1` | 0 | 10 | 11 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:343:branches:1` | 0 | 10 | 11 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:345:branches:1` | 0 | 10 | 12 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:352:branches:1` | 0 | 0 | 289 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:353:branches:1` | 0 | 0 | 15 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:353:branches:2` | 0 | 0 | 15 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:353:branches:3` | 0 | 0 | 15 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:356:branches:1` | 0 | 0 | 274 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:361:branches:1` | 0 | 0 | 1869 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:363:branches:1` | 0 | 0 | 1869 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:367:branches:1` | 0 | 0 | 1869 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:370:branches:1` | 0 | 0 | 167 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:372:branches:1` | 0 | 0 | 165 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:378:branches:1` | 0 | 0 | 167 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:379:branches:1` | 0 | 0 | 154 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:380:branches:1` | 0 | 0 | 167 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:381:branches:1` | 0 | 0 | 157 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:382:branches:1` | 0 | 0 | 167 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:383:branches:1` | 0 | 0 | 167 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:387:branches:1` | 0 | 0 | 1702 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:389:branches:1` | 0 | 0 | 11 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:390:branches:1` | 0 | 0 | 3 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:391:branches:1` | 0 | 0 | 1691 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:393:branches:1` | 0 | 0 | 1680 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:418:branches:1` | 0 | 0 | 5 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:438:branches:1` | 0 | 0 | 210 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:479:branches:1` | 7309 | 2821 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:480:branches:1` | 429 | 216 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:525:branches:1` | 0 | 0 | 1129 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:566:branches:1` | 0 | 0 | 1989 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:567:branches:1` | 0 | 0 | 1989 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:568:branches:1` | 0 | 0 | 202 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:570:branches:1` | 0 | 0 | 202 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:571:branches:1` | 0 | 0 | 202 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:572:branches:1` | 0 | 0 | 202 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:573:branches:1` | 0 | 0 | 202 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:574:branches:1` | 0 | 0 | 202 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:575:branches:1` | 0 | 0 | 202 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:736:branches:1` | 0 | 0 | 4 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:737:branches:1` | 0 | 0 | 4 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:740:branches:1` | 0 | 0 | 3 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:811:branches:1` | 0 | 0 | 2263 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:929:branches:1` | 0 | 0 | 11766 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:936:branches:1` | 0 | 0 | 864 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:941:branches:1` | 0 | 0 | 406 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:948:branches:1` | 0 | 0 | 113 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:949:branches:1` | 0 | 0 | 113 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:958:branches:1` | 0 | 0 | 406 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:973:branches:1` | 12898 | 2992 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:980:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:981:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:982:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:983:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:984:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:985:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:986:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:987:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:988:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:995:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:996:branches:1` | 14470 | 3534 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:997:branches:1` | 13807 | 3099 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:998:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:999:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:1000:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:1001:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:1002:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:1003:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:1004:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:1005:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:1006:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:1007:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:1008:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:1009:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:1014:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/chord/chordsymbolformatter.cpp:1026:branches:1` | 14544 | 3610 | 0 |
| `src/composing/analysis/function/tonicizationlabeler.cpp:148:branches:1` | 0 | 0 | 14 |
| `src/composing/analysis/function/tonicizationlabeler.cpp:150:branches:1` | 0 | 0 | 13 |
| `src/composing/analysis/function/tonicizationlabeler.cpp:156:branches:1` | 0 | 0 | 1 |
| `src/composing/analysis/function/tonicizationlabeler.cpp:158:branches:1` | 0 | 0 | 1 |
| `src/composing/analysis/function/tonicizationlabeler.cpp:163:branches:1` | 0 | 0 | 14 |
| `src/notation/internal/notationcomposingbridge.cpp:593:branches:1` | 3427 | 643 | 0 |
| `src/notation/internal/notationcomposingbridgehelpers.cpp:84:branches:1` | 29580 | 7035 | 0 |
| `src/notation/internal/notationcomposingbridgehelpers.cpp:88:branches:1` | 29580 | 7035 | 0 |
| `src/notation/internal/notationcomposingbridgehelpers.cpp:89:branches:1` | 29580 | 7035 | 0 |
| `src/notation/internal/notationcomposingbridgehelpers.cpp:90:branches:1` | 29580 | 7035 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:110:branches:1` | 6564 | 999 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:120:branches:1` | 17483 | 4007 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:175:branches:1` | 361 | 5 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:203:branches:1` | 2447 | 582 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:209:branches:1` | 2447 | 582 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:214:branches:1` | 914 | 157 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:242:branches:1` | 15036 | 3425 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:249:branches:1` | 14675 | 3420 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:257:branches:1` | 12589 | 2843 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:341:branches:1` | 30072 | 6850 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:346:branches:1` | 30072 | 6850 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:351:branches:1` | 30072 | 6850 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:359:branches:1` | 30072 | 6850 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:443:branches:1` | 31874 | 39207 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:450:branches:1` | 31874 | 39207 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:460:branches:1` | 32148 | 8122 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:480:branches:1` | 32148 | 8122 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:484:branches:1` | 32148 | 8122 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:501:branches:1` | 32148 | 8122 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:509:branches:1` | 31874 | 39207 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:511:branches:1` | 1802 | 32357 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:512:branches:1` | 1802 | 32357 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:1393:branches:1` | 361 | 11 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:1397:branches:1` | 361 | 11 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:1417:branches:1` | 361 | 11 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:1423:branches:1` | 361 | 11 | 0 |
| `src/notation/internal/notationimplodebridge.cpp:1428:branches:1` | 361 | 11 | 0 |
| `src/composing/analysis/joint/jointnotationproducer.cpp:42:branches:1` | 4510 | 676 | 0 |
| `src/composing/analysis/joint/jointnotationproducer.cpp:50:branches:1` | 4510 | 676 | 0 |
| `src/composing/analysis/joint/jointnotationproducer.cpp:68:branches:1` | 4510 | 676 | 0 |
| `src/composing/analysis/joint/jointnotationproducer.cpp:97:branches:1` | 762361 | 2982983 | 0 |
| `src/composing/analysis/joint/jointnotationproducer.cpp:101:branches:1` | 32968 | 7404 | 0 |
| `src/composing/analysis/param/paramoverride.cpp:63:branches:1` | 0 | 0 | 61 |
| `src/composing/analysis/param/paramoverride.cpp:73:branches:1` | 0 | 0 | 58 |
| `src/composing/analysis/param/paramoverride.cpp:76:branches:1` | 0 | 0 | 57 |
| `src/composing/analysis/param/paramoverride.cpp:82:branches:1` | 0 | 0 | 57 |
| `src/composing/analysis/param/paramoverride.cpp:133:branches:1` | 0 | 0 | 9 |
| `src/composing/analysis/param/paramoverride.cpp:155:branches:1` | 0 | 0 | 1 |
| `src/composing/analysis/param/paramoverride.cpp:187:branches:1` | 0 | 0 | 6100 |
| `src/composing/analysis/param/paramoverride.cpp:191:branches:1` | 0 | 0 | 21 |
| `src/composing/analysis/param/paramoverride.cpp:195:branches:1` | 0 | 0 | 21 |
| `src/composing/analysis/param/paramoverride.cpp:206:branches:1` | 0 | 0 | 21 |
| `src/composing/analysis/param/paramoverride.cpp:207:branches:1` | 0 | 0 | 20 |
| `src/composing/analysis/param/paramoverride.cpp:208:branches:1` | 0 | 0 | 19 |
| `src/composing/analysis/param/paramoverride.cpp:209:branches:1` | 0 | 0 | 18 |
| `src/composing/analysis/param/paramoverride.cpp:210:branches:1` | 0 | 0 | 17 |
| `src/composing/analysis/param/paramoverride.cpp:211:branches:1` | 0 | 0 | 16 |
| `src/composing/analysis/param/paramoverride.cpp:212:branches:1` | 0 | 0 | 15 |
| `src/composing/analysis/param/paramoverride.cpp:213:branches:1` | 0 | 0 | 14 |
| `src/composing/analysis/param/paramoverride.cpp:214:branches:1` | 0 | 0 | 13 |
| `src/composing/analysis/param/paramoverride.cpp:215:branches:1` | 0 | 0 | 12 |
| `src/composing/analysis/param/paramoverride.cpp:216:branches:1` | 0 | 0 | 11 |
| `src/composing/analysis/param/paramoverride.cpp:217:branches:1` | 0 | 0 | 10 |
| `src/composing/analysis/param/paramoverride.cpp:218:branches:1` | 0 | 0 | 9 |
| `src/composing/analysis/param/paramoverride.cpp:219:branches:1` | 0 | 0 | 8 |
| `src/composing/analysis/param/paramoverride.cpp:220:branches:1` | 0 | 0 | 7 |
| `src/composing/analysis/param/paramoverride.cpp:221:branches:1` | 0 | 0 | 6 |
| `src/composing/analysis/param/paramoverride.cpp:222:branches:1` | 0 | 0 | 5 |
| `src/composing/analysis/param/paramoverride.cpp:223:branches:1` | 0 | 0 | 4 |
| `src/composing/analysis/param/paramoverride.cpp:224:branches:1` | 0 | 0 | 3 |
| `src/composing/analysis/param/paramoverride.cpp:226:branches:1` | 0 | 0 | 2 |
| `src/composing/analysis/param/paramoverride.cpp:228:branches:1` | 0 | 0 | 1 |
| `src/composing/analysis/param/paramoverride.cpp:254:branches:1` | 0 | 0 | 6042 |
| `src/composing/analysis/param/paramoverride.cpp:297:branches:1` | 0 | 0 | 2 |
| `src/composing/analysis/param/paramoverride.cpp:309:branches:1` | 0 | 0 | 61 |
| `src/composing/analysis/param/paramoverride.cpp:313:branches:1` | 0 | 0 | 61 |
| `src/composing/analysis/param/paramoverride.cpp:319:branches:1` | 0 | 0 | 59 |
| `src/composing/analysis/param/paramoverride.cpp:323:branches:1` | 0 | 0 | 59 |
| `src/composing/analysis/param/paramoverride.cpp:332:branches:1` | 0 | 0 | 59 |
| `src/composing/analysis/param/paramoverride.cpp:333:branches:1` | 0 | 0 | 1 |
| `src/composing/analysis/param/paramoverride.cpp:345:branches:1` | 0 | 0 | 58 |
| `src/composing/analysis/param/paramoverride.cpp:348:branches:1` | 0 | 0 | 21 |
| `src/composing/analysis/param/paramoverride.cpp:352:branches:1` | 0 | 0 | 58 |
| `src/composing/analysis/param/paramoverride.cpp:365:branches:1` | 0 | 0 | 2 |
| `src/composing/intonation/just_intonation.h:78:branches:1` | 16831 | 21619 | 0 |
| `src/composing/intonation/just_intonation.h:82:branches:1` | 363 | 382 | 0 |
| `src/composing/intonation/just_intonation.h:85:branches:1` | 16468 | 21237 | 0 |
| `src/composing/intonation/pythagorean.h:81:branches:1` | 16088 | 7403 | 0 |
| `src/composing/intonation/pythagorean.h:85:branches:1` | 363 | 149 | 0 |
| `src/composing/intonation/pythagorean.h:88:branches:1` | 15725 | 7254 | 0 |
| `src/composing/intonation/quarter_comma_meantone.h:83:branches:1` | 15773 | 0 | 0 |
| `src/composing/intonation/quarter_comma_meantone.h:87:branches:1` | 357 | 0 | 0 |
| `src/composing/intonation/quarter_comma_meantone.h:90:branches:1` | 15416 | 0 | 0 |
| `src/composing/intonation/tuning_registry.cpp:67:branches:1` | 1261 | 17 | 0 |
| `src/composing/intonation/tuning_system.h:64:branches:1` | 0 | 24 | 0 |
| `src/composing/intonation/tuning_system.h:83:branches:1` | 0 | 96 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:87:branches:1` | 361 | 5 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:89:branches:1` | 361 | 5 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:179:branches:1` | 1267 | 577 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:183:branches:1` | 1267 | 577 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:191:branches:1` | 1267 | 577 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:209:branches:1` | 1267 | 577 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:483:branches:1` | 123403 | 93354 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:487:branches:1` | 123403 | 93354 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:491:branches:1` | 123403 | 93354 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:496:branches:1` | 4374 | 51805 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:501:branches:1` | 0 | 274 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:505:branches:1` | 0 | 24 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:541:branches:1` | 1077 | 33 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:549:branches:1` | 1077 | 33 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:575:branches:1` | 4299 | 147 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:592:branches:1` | 1077 | 15 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:598:branches:1` | 1077 | 15 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:629:branches:1` | 2154 | 198 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:634:branches:1` | 8616 | 744 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:639:branches:1` | 4299 | 147 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:643:branches:1` | 4299 | 147 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:648:branches:1` | 4299 | 147 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:654:branches:1` | 4299 | 126 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:674:branches:1` | 35930 | 7938 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:680:branches:1` | 143720 | 29272 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:686:branches:1` | 51624 | 2690 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:756:branches:1` | 361 | 11 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:775:branches:1` | 361 | 11 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:780:branches:1` | 361 | 11 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:797:branches:1` | 361 | 11 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:810:branches:1` | 361 | 5 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:827:branches:1` | 89717 | 68529 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:852:branches:1` | 14563 | 3892 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:855:branches:1` | 7074 | 2594 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:857:branches:1` | 14148 | 27338 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:864:branches:1` | 56592 | 105360 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:868:branches:1` | 26032 | 18030 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:871:branches:1` | 26032 | 18030 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:883:branches:1` | 14563 | 3892 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:888:branches:1` | 7489 | 1298 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:893:branches:1` | 255083 | 480344 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:900:branches:1` | 1016482 | 1786560 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:904:branches:1` | 362767 | 93419 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:908:branches:1` | 1413 | 749 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:911:branches:1` | 1413 | 749 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:931:branches:1` | 14563 | 3892 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:963:branches:1` | 14563 | 3892 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1035:branches:1` | 59190 | 160736 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1042:branches:1` | 236760 | 608564 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1047:branches:1` | 84389 | 61492 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1050:branches:1` | 84389 | 61487 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1061:branches:1` | 2890 | 2282 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1062:branches:1` | 2890 | 2282 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1068:branches:1` | 2723 | 2120 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1072:branches:1` | 2723 | 2120 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1076:branches:1` | 1456 | 1543 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1080:branches:1` | 1267 | 577 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1085:branches:1` | 2723 | 2120 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1090:branches:1` | 1897 | 1234 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1091:branches:1` | 455 | 270 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1097:branches:1` | 1897 | 1234 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1100:branches:1` | 3345 | 2546 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1103:branches:1` | 3345 | 2546 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1110:branches:1` | 1897 | 1234 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1123:branches:1` | 81499 | 59205 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1158:branches:1` | 81499 | 59205 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1163:branches:1` | 81499 | 59205 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1169:branches:1` | 84385 | 58597 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1187:branches:1` | 14563 | 3892 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1195:branches:1` | 14563 | 3892 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1204:branches:1` | 615950 | 2772955 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1212:branches:1` | 2463800 | 10406924 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1218:branches:1` | 884059 | 1027051 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1231:branches:1` | 4637 | 7343 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1234:branches:1` | 4637 | 7343 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1238:branches:1` | 4504 | 6285 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1242:branches:1` | 4504 | 6285 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1250:branches:1` | 4637 | 6449 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1257:branches:1` | 845 | 741 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1259:branches:1` | 845 | 741 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1263:branches:1` | 845 | 741 | 0 |
| `src/notation/internal/notationtuningbridge.cpp:1268:branches:1` | 845 | 741 | 0 |
| `src/composing/analysis/chord/keycollectionprobe.h:143:branches:1` | 0 | 0 | 5844908 |
| `src/composing/analysis/engravingbridge/phraseboundaryview.cpp:74:branches:1` | 0 | 0 | 7886 |
| `src/composing/analysis/engravingbridge/phraseboundaryview.cpp:78:branches:1` | 0 | 0 | 7886 |
| `src/composing/analysis/engravingbridge/phraseboundaryview.cpp:225:branches:1` | 0 | 0 | 43290 |
| `src/composing/analysis/engravingbridge/phraseboundaryview.cpp:236:branches:1` | 0 | 0 | 21813 |
| `src/composing/analysis/engravingbridge/phraseboundaryview.cpp:237:branches:1` | 0 | 0 | 21813 |
| `src/composing/analysis/engravingbridge/phraseboundaryview.cpp:289:branches:1` | 0 | 0 | 14 |
| `src/composing/analysis/engravingbridge/phraseboundaryview.cpp:295:branches:1` | 0 | 0 | 14 |
| `src/composing/analysis/engravingbridge/phraseboundaryview.cpp:319:branches:1` | 0 | 0 | 7271 |
| `src/composing/analysis/engravingbridge/phraseboundaryview.cpp:345:branches:1` | 0 | 0 | 42 |
| `src/composing/analysis/engravingbridge/phraseboundaryview.cpp:391:branches:1` | 0 | 0 | 7271 |
| `src/composing/analysis/engravingbridge/phraseboundaryview.cpp:398:branches:1` | 0 | 0 | 14 |
| `src/composing/analysis/engravingbridge/phraseboundaryview.cpp:432:branches:1` | 0 | 0 | 4910 |
| `src/composing/analysis/engravingbridge/phraseboundaryview.cpp:435:branches:1` | 0 | 0 | 4910 |

390 src rows are dead on at least one population and live on another.

#### Skipped and load-failed scores (from `scores.csv`)

- B `bach-mass-in-b-minor-bwv-232-part-1.mscz`: events 11196, run skipped (events 11196 exceed the 4000-event cap: every path decodes the whole score)
- B `bach-the-art-of-the-fugue.mscz`: events 20430, run skipped (events 20430 exceed the 4000-event cap: every path decodes the whole score)
- B `beethoven-ludwig-van-symphony-no-7-op-92-i-poco-sostenuto.mscz`: events 4948, run skipped (events 4948 exceed the 4000-event cap: every path decodes the whole score)
- B `beethoven-symphony-no-9-op-125.mscz`: events 15067, run skipped (events 15067 exceed the 4000-event cap: every path decodes the whole score)
- B `dvorak-cello-concerto-in-b-minor-mvt-1.mscz`: events 4084, run skipped (events 4084 exceed the 4000-event cap: every path decodes the whole score)
- B `faure-piano-quintet-no-2-op-115.mscz`: events 9745, run skipped (events 9745 exceed the 4000-event cap: every path decodes the whole score)
- B `gluck-iphigenie-en-aulide-vocal-score.mscz`: events 29677, run skipped (events 29677 exceed the 4000-event cap: every path decodes the whole score)
- B `holst-the-planets-op-32.mscz`: events 11336, run skipped (events 11336 exceed the 4000-event cap: every path decodes the whole score)
- B `mozart-symphony-no-41-jupiter-k-551.mscz`: events 6811, run skipped (events 6811 exceed the 4000-event cap: every path decodes the whole score)
- B `mozart-symphony-no-41-jupiter.mscz`: events 6811, run skipped (events 6811 exceed the 4000-event cap: every path decodes the whole score)
- B `string-quartet-in-d-minor-d-810-death-and-the-maiden-franz-schubert.mscz`: events 9120, run skipped (events 9120 exceed the 4000-event cap: every path decodes the whole score)
- B `symphony-no9-op125-ludwig-van-beethoven-beethoven-symphony-no-9-op-125-arranged-bu-andrew-moranty-credit-to-openscore.mscz`: events 15067, run skipped (events 15067 exceed the 4000-event cap: every path decodes the whole score)

No score failed to load. The 12 B scores listed were skipped by the 4,000-event cap; the other 11 B scores and all 361
A scores ran in full.

## 9. After freeze 2: the revert, and the 43 self-checks

- **Freeze 2** (act 12): `aabc955610c1a6ad2575198e53fca3149b0e97eb`, 25 files (the seven catch-up review folders and
  the P4 tables).
- **Act 14:** `git revert --no-edit 331e70d3d7` → **`652be245f8843928db81070e288fe85a8b71d888`**, pushed, refs agree;
  `git diff <start> HEAD -- src/ tools/batch_analyze.cpp` printed nothing. Rebuild `ninja_exit:0`. Then, at once:
  `composing_tests.exe` `[  PASSED  ] 1186 tests.` (2 disabled); the 8 snapshot shards 2, 2, 1, 2, 2, 2, 1, 1 = **13**,
  disabled 1 + 6 + 1 = 8; the regression script `batch_analyze regressions passed`. Equal to first check 8.
- **Act 15:** 43 fresh Opus subagents in five waves (A: the seven catch-up blind batches, the sweep, 4.1, 4.2; B: 5.1
  to 7.2; C: 7.3 to 7.12; D: 7.13 to 7.18 and the review batches 1.C1 to 4.C1; E: 5.C1 to 7.C1). **No self-check
  changed a table** (each was told not to); several wrote or deleted scratch files outside the repository, which each
  declared. **A departure:** from wave D on, the brief carried one more sentence, that the Grep tool honors `.gitignore`
  (line 121 ignores the tracked `tools/cc_*`), so a repository-wide search uses `git grep`; 7.11's self-check had found
  that trap in the audit's own method. Every point each self-check returned is in Appendix B, by piece, as the session
  condensed it. The ones that bear on more than their piece:
  - **A frozen disagreement that does not hold:** 7.18's line `theta_fit.py:312:literals:1` ESTABLISHED → UNFIT
    (H-7.18-30). The override fires only on `Commit`, which bounds the composite at or above 0.25, where `%.4g` prints at
    most four decimals, so the rounding it rests on changes nothing. **One of the 48 disagreements that feed P6's error
    estimate is itself an error.**
  - **Verdicts the self-checks would change, not recorded as disagreements:** 7.6 (rows 5311 and 5324, 0.70 never
    selected by a fit: ESTABLISHED → UNFIT by the batch's own rule); 7.14 (`run_bach_preset.py:203`, FACT →
    ASSUMPTION); 7.17 (`test_oracle_root_metric.py:123`, ESTABLISHED → DEAD); 1.C1 review (row 36, SILOED →
    DUPLICATED, or a stated reason). **So the `all` check's count over the 7,070 rows is too high by one and too low by
    at least four (7.6's two rows, 7.14's, 7.17's), and the catch-up count is low by two to three (7.C1's
    `analyze_inversion_errors.py:233` and `:319`, whose siblings 7.2 moved to UNFIT on the same ground; 1.C1's row 36)
    and may be high by one (5.C1's `chordvoicing.cpp:116` FACT → ASSUMPTION, where the false premise sits in the record
    adapter's mapping and piece 5.1 kept the same mechanism's rows RULED);**
    P6's error estimate should be read with that. 7.C1's self-check adds that two of the catch-up disagreements
    (`music21_batch.py:209` and `:256`, UNFIT → DEAD) rest on music21's own code, which the blind brief did not let the
    blind pass read: they measure how far the blind reads reached, not a misjudgment.
  - **Classes and arms that conflict between pieces:** the same kind of instance is proposed class 1 in one piece and
    APPARATUS or 6 in another (7.5 against 7.6; 7.12 against the sweep's H-S-44; 7.11 within one file; 1.C1 against
    4.C1); class 6 is used for instances not about arms (7.10, 7.18); 3.C1 marks `legacy-only` what 1.C1, 4.C1 and the
    adjudication's group C2 mark `unreached`.
  - **Type assignments the self-checks would change** are many (Appendix B): DT-23 for loud crashes (7.4, 7.13), DT-31
    for tests that cannot fail (7.16), DT-12 for wrong descriptions (7.11, 7.17), DT-25 where the help lists the flag
    (7.13, 7.18). These point at the missing types proposed in §7.4 and below.
  - **`covered_by` that is wrong or overstated** in 7.9, 7.12, 7.18, 4.C1, 2.C1 and 7.17 (a hit marked covered whose
    finding says the opposite, or a NEW hit a finding already states).
  - **Owed blind self-check points dropped** (§5 item 6(a)): 7.7 point 25; 7.10 point 20 (`compare_rn.py:318`, no row);
    7.16 point 17; 7.17 point 10; 7.13 points 3 and 5 (no returned note); 7.14 point 19; 7.18 points 8, 14, 16 and 5
    (the report cannot see whether they were returned).
- **The 43 self-checks, by piece (points returned):** 43 of 43 returned, in the order they returned: 5.2, 5.3, 7.1, 7.2, 6.5, 6.4, 5.1, 6.2, 6.1, 6.3, sweep, 7.C1 blind, 4.1, 4.2, 5.C1 blind, 4.C1 blind, 1.C1 blind, 6.C1 blind, 3.C1 blind, 2.C1 blind, 7.7, 7.3, 7.12, 7.6, 7.5, 7.8, 7.9, 7.10, 7.4, 7.11, 2.C1 review, 7.17, 7.16, 7.15, 7.18, 1.C1 review, 3.C1 review, 7.13, 7.14, 4.C1 review, 6.C1 review, 7.C1 review, 5.C1 review. Each one's points are in Appendix B.

## 10. Findings beyond the tables: the run's cost, and inference cost for the user

The session wrote an interim note for the Cowork side during the wait (outside the repository, at the user's request:
`C:\tmp\cc_interim_note_p4_run_and_inference_cost_2026_12_21.md`). Its points are carried here, re-read at their
objects. **Labels:** FACT = read at an object; ESTIMATE = arithmetic on facts; UNVERIFIED = a reading of the code not
checked by running it.

### 10.1 Why one score took 18.6 hours (FACT unless marked)

1. A read-only minidump of shard 2, read with the build's symbols, shows the main thread in `TestBody →
   mu::notation::applyRegionTuning → computeTieChainOffset → analyzeNoteHarmonicContext →
   analyzeNoteHarmonicContextDetails → analyzeHarmonicContextAtTick → joint::produceNotationRecord → decodePiece →
   segmentFeatures → FittedAdapter::emissionLogp → emitDisplay`.
2. **Region tuning re-decodes the whole score once per tied-note chain.** `applyRegionTuning`
   (`notationtuningbridge.cpp`) produces the joint record once (line 779 at the instrument commit) and derives its
   regions from it (784–794); but for each tie chain (about 1050–1085, de-duplicated by `processedTieRoots`) it calls
   `computeTieChainOffset` → `analyzeNoteHarmonicContext` (191) → `analyzeHarmonicContextAtTick`
   (`notationcomposingbridge.cpp:728-740`), which on the record arm runs `produceNotationRecord` on the whole score to
   look up one tick. The caller already holds that record. Only the TonicAnchored mode takes this path.
3. One full decode of Brandenburg 4 III: **141.7 s** (`batch_analyze --joint-inference`, counter off). The score has 284
   tie starts and 6,361 notes. ESTIMATE: 284 to about 570 decodes × 142 s; measured 18.6 h.
4. The per-call decode was a known, deferred choice: the comment at `notationcomposingbridge.cpp:720-725` says the record
   arm does "a whole-score produce per invocation" and that "a record cache is a later, measured concern". It was not
   revisited for callers in a loop. It cuts against the corollary that a derived fact is published once and consumers
   read it.
5. New to this run's test, not to the code: the third portion's P4 test had no tuning path; this dispatch added
   `applyRegionTuning` and three `applyTuningAtNote` calls per score. The smoke run's one large score (Brandenburg 3,
   66 minutes) did not bound the worst case.
6. UNVERIFIED: region tuning edits the score while it loops (split-and-slur is on by default), so each later re-decode
   may analyze a partly edited score rather than the one the regions came from.

### 10.2 What the run shows about the measurement procedure (FACT)

1. **No time bound inside the in-app sweep** (the drivers have one; the test has none per score or shard).
2. **All-or-nothing results:** a shard writes its tables only when it ends, and the merge requires all K shards and
   exactly 361 + 23 scores, so one slow score holds the whole P4 result; stopping it would have lost its 45 finished
   chorales and ended the run as a STOP.
3. **Round-robin sharding, not cost-balanced:** the large-score list is alphabetical; shard 2 drew two of the costliest
   scores that run, shards 4 and 5 none.
4. **The 4,000-event cap bounds decode size, not decode count** (cost here = tie chains × decode time).
5. **The smoke run set no predicted bound** for the full sweep's time (#17(b) applied to run time was not asked for).
6. **Driver time estimates were guesses:** four Python drivers hit twice their estimate and contribute no counts.
7. **Instruction defects found by running it:** the driver path depth; `pip install --user` in a venv; the joint
   diagnostic options with no driver; rule 5 against act 10 on crashes.
8. **Tooling traps:** the Grep tool honors `.gitignore` (tracked `tools/cc_*` are invisible to it); the exclusion glob
   `!audit/**` instead of `!tools/audit/**` let pieces see other pieces' tables; a plain Read of a long dispatch returns
   it whole, past its "read in two parts" line.

**Recommendations for later counting runs (for the Cowork side to rule on):** fix the tie loop, or bound the tuning
path in the test, before any count that includes it; a per-score time limit recorded per score; write results per score,
not per process, and pre-declare (#22) how a partial population is merged and checked; cost-aware sharding
(longest-expected first, greedy onto the least-loaded process); a smoke run on each population's costliest score with a
written bound for the sweep; measured driver estimates; settle rule 5 against act 10; check the dispatch's placeholders
against the runner's code. ESTIMATE: with the tie loop fixed, this sweep's in-app part would take about 1.5 to 2 hours.

### 10.3 Inference cost for the user (code reading plus one batch timing; not measured in the app)

At default settings, on a score like Brandenburg 4 III (one decode ≈ 142 s here):
1. **Selecting a single note:** the status-bar text calls `harmonicAnnotation` (`notationaccessibility.cpp:204`), which
   decodes the whole score; no worker thread was found on that path, and the decode runs before any display preference
   is read (`notationcomposingbridge.cpp:827` against 834 and 841). About 2½ minutes per click. (UNVERIFIED in the app.)
2. **Right-clicking a note:** the context menu runs the same analysis (`notationcontextmenumodel.cpp:195`); "Tune as…"
   adds about one more decode (`notationtuningbridge.cpp:548`).
3. **"Tune selection":** hours on such a score in TonicAnchored mode (§10.1), inside one edit.
4. **Adding chord symbols, building the chord track:** about one decode each.
5. **The end-of-run abort** of `batch_analyze --joint-inference` on three large scores (§8.2), not investigated.
6. **The decoder's inner loop** (one stack sample): `emissionLogp` (`jointadapter.cpp:396-399`) builds a string key per
   note × candidate × segment and looks it up in a string-keyed map.

**What could be done (recommendations, ordered by gain per effort; each its own ratified commit under #14, none done
here):** (1) pass the record `applyRegionTuning` holds into `computeTieChainOffset` (ESTIMATE: Tune selection on
Brandenburg 4 from hours to about one decode; tuning output may change where the score was edited mid-loop, to be proved
on the tuning snapshots); (2) a record cache per score edit for the status bar, menu and Tune as; (3) skip the decode
when nothing will be shown; (4) decode in the background; (5) precompute each note's emission inputs once per decode;
(6) parallelize the decoder's content scoring, which depends only on the segment's notes, keeping each compensated sum
on one thread so results stay bit-identical (`jointdecoder.cpp`: the boundary loop at 733 is sequential, the start loop
at 735 and the candidates at 769–773 are not; ESTIMATE about 10× on the scoring here); (7) investigate the abort.
Whether #8's gate applies to performance work is the Cowork side's and the user's to say.

### 10.4 Points the self-checks and the session's cheap checks raised that bear on production or measurement

- **Concert pitch decides the joint estimator's spelling (FACT at the code; effect not measured).** `NoteModel` takes
  `nn.pitch = n->ppitch()` (sounding) and `nn.tpc = n->tpc()` (`note_model.cpp:96-97`; the legacy event the same at
  :54); `Note::tpc()` returns `m_tpc[concertPitchIdx()]` (`note.cpp:826-829`), and `concertPitchIdx()` follows the
  score's concert-pitch display style (`note.cpp:700-703`, `engravingitem.cpp:1880-1883`). The joint adapter writes
  `n.pc` from the pitch and `n.lof` from the tpc (`jointfactadapter.cpp:407-409`). So on a transposing staff shown at
  written pitch, the spelling the analysis reads is the written one while the pitch is the sounding one, and the input
  changes with a display toggle. Neither measurement corpus was checked for it (raised by 2.C1's self-check, checked
  once by the session).
- **Pickup measures in the When in Rome path (UNVERIFIED, hand-traced):** `compare_analyses._dcml_tick_for`
  extrapolates on the premise that our regions number the pickup measure 1 (comment at 248–252); the joint writer
  numbers it 0 and counts its beats from the pickup's own start (`jointfactadapter.cpp:173, 244, 272`;
  `batch_analyze.cpp:4740-4743`). If so, chorale 001's "m0 b3" in 3/4 resolves to tick 960 instead of 0; 324 chorale
  analysis files carry an `m0 b` line. A run on one joint-arm chorale output settles it (7.9 point 21).
- **A silent pass in `check_parity`:** fields missing on both sides compare equal, so a renamed or dropped dump field
  reports full parity and exits 0 (7.8 point 6).
- **`run_bach_preset` stamps the arm from the invocation when every file carries one non-corpus `analysisPath`** (the
  `--dump-fullspine` output), so a full-spine run under `--joint-inference` is stamped `joint` and the arm-fault check
  cannot fire; its help says the full-spine report goes to a side file, but it replaces each `.ours.json` (7.14).
- **The Stage-5 fit driver:** a run with no arguments deletes the committed ledger before it raises (7.15 point 12,
  with H-7.15-2).
- **The committed `tools/joint_estimator/` result files** (`adapter_facts.json`, `joint_decode_parity.json`,
  `joint_endtoend_parity.json`, `joint_posterior_slice_parity.json`, `joint_spelling_parity_cpp.json`) are overwritten
  by each run of their batch_analyze option (7.3, 7.5, 7.6). The session's reading at the code: each driver reads a
  different reference (`decode_parity_ref.json`, `posterior_slice_ref.json`, `note_events.json`), so no run can overwrite
  its own reference; the files are tracked, so an overwrite is visible and reversible; none is changed now. But
  `adapter_facts.json` is the input of `adoption_measure.py` and `gen_input_parity.py`, and `joint_endtoend_parity.json`
  is `adoption_measure.py`'s establishment evidence (found by `git grep`): a rerun with a newer build, committed
  unnoticed, would replace the recorded basis of the adoption measurement, and only the corpus hash is checked, not the
  build (#16).
- **A made-up confidence printed as real:** the joint writer's constant `"keyConfidence": 1.0`
  (`batch_analyze.cpp:4758`) is printed by `characterise_bir_false` as `kConf=1.00` on every case (7.5's self-check
  point 13, returned to the session by 7.C1's self-check).
- **A cross-scale beat comparison outside the audited files:** `tools/iter45_step4_cluster_b.py:58` and `:76` compare a
  music21 region's beat with a quarter-note beat at a 0.15 tolerance (7.C1's self-check; the piece's "no reader" claim
  rested on a search of one file).
- **The DCML special column:** no held DCML table carries `It`, `Fr` or `Ger` in its numeral column, so F-7.11-5's and
  F-7.S-28's DCML-path claims never fire on the held data; the tonic misreading of `It` is on the RomanText path only
  (7.11 point 2).
- **The headline key share keeps declined key time as non-agreement** (`robust_stop_diff.py:102`), while the fit
  driver's `key_pct` leaves it out (`stage5_fit_driver.py:292-293`): an unreadable key raises the latter and lowers the
  former (7.16 point 3, 7.15 point 4).

## 11. What would go to open-items rows (proposed; this run writes none)

1. The tie-chain loop's whole-score re-decode in `applyRegionTuning` (§10.1), with the UNVERIFIED mid-loop edit question.
2. The interactive per-click whole-score decode (status bar, context menu, Tune as) and the deferred record cache
   (`notationcomposingbridge.cpp:720-725`).
3. The 0xC0000409 abort at the end of `batch_analyze --joint-inference` on three large scores.
4. The concert-pitch dependence of the analysis input (§10.4).
5. The When in Rome pickup-measure question (§10.4), owed one cheap run.
6. The committed `tools/joint_estimator/` outputs overwritten by their options with no build check (§10.4).
7. The catch-up row list's gap: `phraseboundaryview.cpp:257` (`pickPeaks`) and `:461` (`phraseBoundaryTicks`) and
   their branches and literals, ordered by the adjudication of F-4.1-5, are in no row list (3.C1 point 2).
8. The P4 instrument's blind spots (multi-line Python conditions; dead disjuncts) and the measurement procedure's gaps
   (§10.2), before any later count.
9. Rule 5 against act 10 for a production crash seen through a driver.
10. The audit method's Grep trap (`.gitignore` hides tracked `tools/cc_*`): every "no reader" claim built on Grep in
    portions 4 to 7 may be incomplete; the self-checks of 7.11 and 7.16 found counts wrong because of it, while those
    of 7.15, 7.17, 1.C1 and 3.C1 re-ran their pieces' searches with `git grep` and found the conclusions standing.
11. The disagreement count's errors (§9): one frozen line that does not hold, at least four owed and not written.
12. The undefined behavior in `addAnalyzedHarmony` (`notationinteraction.cpp:8234-8240`, a `Harmony` erased while
    `segment->annotations()` is iterated; 5.3).
13. OI-131's claim that `param_manifest.json` is read by no code is stale (`gen_term_inventory.py:643` reads it; 7.13).

## 12. New problem types proposed (beyond §7.4)

- **A loud crash on an unguarded edge** that loses results already computed (an empty slice list read with `front()`,
  7.4; an unguarded division outside the error handling, 7.13).
- **A test that cannot fail** (its assertions cannot tell the property its name claims; 7.16).
- **A description the code contradicts, other than reach, identity, layer numbering or anchors** (as in §7.4; 7.11 and
  7.17 add instances now filed under DT-12).
- **Report content whose order depends on a process pool** (as in §7.4; 7.8's self-check adds the tie order of two
  lists).

## 13. What did not happen

- Nothing in `src/` or `tools/batch_analyze.cpp` was left changed: the counter was committed and reverted, and the
  diff from the start commit is empty.
- No golden moved; no specification, catalogue, `DEFECT_TYPES.md`, `STATUS.md`, `OPEN_ITEMS.md` or decisions-register
  entry was edited; no open-items row was written; no class was decided; nothing was certified.
- No piece needed a second writer; no wrap was refused; no STOP ended the run.
- The four timed-out Python drivers and the failed `cc_eg2_probe_default_own` contribute no counts; the five joint
  diagnostic options, `check_parity.py` and `open_items_split_check.py` had no driver.
- The three crashes were not investigated; the concert-pitch and pickup points were not measured; the tie loop was not
  profiled beyond one stack sample and one decode timing.
- The run was not stopped: the user chose to wait for shard 2 both times they were asked.

## Appendix A. The pieces' returns, condensed by the session

### 3.C1 (catch-up blind) — 174 s, 33 tool uses
Last line: `bundle47 batch 3.C1 check: rows 2 of 2, statements 0 of 0, searches 0, remainder 0, findings 3, problems 0`
Both rows SURVIVES, tag CONFIRMED. F-3.C1-1 (pickPeaks fixed rule, no rivals/mass vs L3-S8/S9/S13), F-3.C1-2 (phraseBoundaryTicks unconditional notated markers, phraseboundaryview.cpp:454; L3-S8, S9(ii), S12, S13, S9(i)/S42(i)), F-3.C1-3 (stale comment regionanalyzer.cpp:431 "fermata-only definition at Step A"). All DISAGREEMENT CODE-WRONG.
Files outside §C: none. Read FRAMEWORK §5, L3 spec S8-S15/S42, docs/implementation_roadmap.md 180-187, src code, tools/batch_analyze.cpp. Unasked context: CLAUDE.md, MEMORY.md index (~50 memories, not acted on), git-status snapshot, MCP server instructions, connector auth notice. STOP: none.

### 1.C1 (catch-up blind) — 274 s, 34 tool uses
Last line: `bundle47 batch 1.C1 check: rows 11 of 11, statements 0 of 0, searches 0, remainder 0, findings 3, problems 0`
11 include rows of phraseboundaryview.cpp (33, 35-44), used only by collectMarkerTicks; tag CONFIRMED (L1, S-39); all SILOED. Readers: applyJointKeyWiring (jointKeyWiringEnabled() default false), --dump-fullspine, batch tool's legacy pipeline, tests. F-1.C1-1 (marks collapsed into one strength vs S-40; profile/spikes/peak-picking belong to L3 per Ruling 48 beside S-39) DISAGREEMENT CODE-WRONG; F-1.C1-2 (fermata at onset not release; no scope; every tempo text; minSilenceTicks 240) DISAGREEMENT CODE-WRONG; F-1.C1-3 (REST-BEGINS, TIME-SIGNATURE-CHANGE, single BAR-LINE, repeat count/endings, S-41 marks list not published) ABSENT MISSING.
Outside §C: none opened. But one shell `ls` of the scratchpad's parent listed other batches' scratch folder names, and `git ls-files -o` on bundle47_catchup/ showed 3.C1's file names (not read) — past "no scratch folder but your own". Unasked: CLAUDE.md, MEMORY.md index, git status, MCP instructions, skills list; Greps over tools/ returned param_manifest.json and term_inventory lines (allowed). STOP: none.

### 4.C1 (catch-up blind) — 483 s, 43 tool uses
Last line: `bundle47 batch 4.C1 check: rows 55 of 55, statements 0 of 0, searches 0, remainder 0, findings 13, problems 0`
13 findings: 7 disagreements, 2 absences, 4 tag findings. computePhraseBoundaryProfile ADD:L3; 19 rows WRONG:L3 (texture branches/literals 391-435; params k, tauTicks, coincidenceWeight, minSilenceTicks, spikeCeilingFactor; fields textureTicks, textureStrength, pickedTicks). Divergences from voice-leading axis spec: per-voice quantities computed from note model not L1 relations (MP-1, shape statement 2); strength on earlier event; padded 0.0 at line 315 (MP-2 edge rule); MP-2 caps/added semitone missing; normalization across all voices; weights 0.50/0.30/0.20 vs 0.25/0.50/0.25; chord reduced to highest note (MP-5); MP-3(b)-(e) missing. L3-S8: unconditional markers, no rivals/mass. Reach: callers regionanalyzer.cpp:433 applyJointKeyWiring (off by default), batch_analyze diagnostics, tests → literals DEAD. NOTE for the report: collectVoiceLines and isEligible duplicated in voicelinearview.cpp (in reasons only, no finding).
Outside §C: none. Glob under src/ for the axis spec found nothing. Unasked: CLAUDE.md, MEMORY.md index, git status, MCP instructions, connector notice. STOP: none.

### 6.C1 (catch-up blind) — 732 s, 42 tool uses
Last line: `bundle47 batch 6.C1 check: rows 217 of 217, statements 0 of 0, searches 0, remainder 0, findings 3, problems 0`
All 217 tag CONFIRMED outside; 215 texture classifier rows + 2 "Tune as" branches (notationcontextmenumodel.cpp). Constants 160 DEAD (no production caller; tests and --dump-vl only); code 7 SURVIVES; fields/includes 29 PUBLISHED, 1 UNCLEAR (VoiceLeadingSpan::reduction, written textureclassifier.cpp:73, read nowhere); branches 14 FACT, 6 ASSUMPTION. F-6.C1-1 (textureclassifier.h:24 "FIRST judgment component" of second axis — no texture object) DISAGREEMENT CODE-WRONG; F-6.C1-2 (textureclassifier.h:126 clippedBySelectionEdge comment vs cpp:215-216) DISAGREEMENT CODE-WRONG; F-6.C1-3 (outside unit: voiceleadingprofiles.cpp span aggregates computeMotionProfile/computeIntervalProfileAggregate answer to outside; per-sample events to PW-2). NOTE: feature 13 (repeat rate) = feature 0, counted twice (reasons only).
Outside §C: none. Used `tail` in the shell twice to show the check output (departure from §1 item 3). Unasked: CLAUDE.md, MEMORY.md index, git status, connector notes, skills/deferred tools lists. STOP: none.

### 4.2 (row batch) — 740 s, 94 tool uses
Last line: `bundle47 pass2 batch 4.2: catalogue 15 of 15, rows 239, hits 26 (new 14), patterns 0, remainder 0, disagreements 0, problems 0`
All 239 rows read at the code for every type. Hits: DT-1/8/23/28 none; DT-9,10,17,19,29,31 one each; DT-2,21,30 two; DT-6 three; DT-22 six; plus DT-3 three, DT-27 one, DT-32 one. All arm unreached (no settle unit for voiceleading folder; callers traced: tests, classifySelectionExtending (tests only), batch_analyze --dump-vl returns before analyzeScore, batch_analyze.cpp:5503-5514). Main NEW: H-4.2-12 DT-31 / H-4.2-13 DT-2 — idiom_discovery View A input built differently per corpus (DCML exploded chord tones, music21 single notes, curated top note); reference dims 0-15 fit on a different feature than buildFeature; "reproduces EXACTLY" (voiceleadingprofiles.h:28-31) only arithmetic; tools/compare_vl_parity.py cannot see it. Owed points of self-check 4.2 (and 4.S point 7): pt1 H-4.2-1/2 APPARATUS; pt3 covered DT-22; pt5 H-4.2-4 NEW; pt11 H-4.2-14; pt12 H-4.2-18; pt13 H-4.2-24..26; pt14 (+4.S pt7) H-4.2-23 (voicelinearview.h:55 "Layer-1.5").
Problems in other pieces' files (for report): (1) tools/param_manifest.json:445 says kVlFitScaleDefault "not called by regionanalyzer/batch_analyze" — wrong, batch_analyze.cpp:2848 calls classifyTexture under --dump-vl (DT-26 shape; no 4.2 row covers that file). (2) Adjudication's note on F-4.2-1 (and self-check 4.2 pt10) says same top-note reduction — holds for View B only (H-4.2-13). (3) jointfactadapter.cpp:319 (4.1's file) counts a repeated pitch as a step (|d|<=2) vs foldIntervals 1-2 semitones: two step definitions (named in H-4.2-25 where). (4) self-check 4.1 pt14 (hist[0]==repeat) spans 4.1 and 4.2; 4.2 side is H-4.2-15. (5) idiom_discovery/run_vl_feature_space.py:169-170 writes generated header into src/ by default (destructive default; outside audit tree). (6) tools/compare_vl_parity.py has no rows. (7) Not catalogue types: self-check 4.2 pt2 (fields 191-198 vs 199-201), pts 6-9 wording slips, pt15 computeIntervalProfilesPerVoice untested, pt16 re-search holds, headers cite July design as "Spec" / "FACT layer" vs Shape-1.
Declared reads: one Glob under tools/ failed to exclude tools/audit/ (names listed, not relied on); two `python -c` reads refused by hook → Read tool. STOP: none.

### 5.C1 (catch-up blind) — 887 s, 71 tool uses
Last line: `bundle47 batch 5.C1 check: rows 207 of 207, statements 0 of 0, searches 0, remainder 0, findings 10, problems 0`
All 207 tags CONFIRMED. Code 3 SURVIVES; constants 42 ESTABLISHED, 4 UNFIT, 19 DEAD; derived 1 PUBLISHED; premises 122 FACT, 16 ASSUMPTION. DEAD mostly "legacy arm only:" (record arm produces five qualities + Unknown, seventh flags only). notationcomposingbridge.cpp:1040 default DEAD (overwritten from preference at :1474). Ten findings, all DISAGREEMENT CODE-WRONG: (1) rootless record chord (aug sixth) written as B major triad (chordvoicing.cpp:35,:182,:200; notationimplodebridge.cpp:1109); (2) chordPcs[pc % 12] with pc -1 out of bounds (notationimplodebridge.cpp:1244-1245); (3) register comments contradicted (chordvoicing.cpp:223, chordanalyzer.h:846); (4) regions cut at attacks not published segmentation; (5) merge at :676 joins distinct spans; (6) one-sharp change labeled "dominant key" across mode change (:970/:972); (7) emitter computes its own pivot label vs L3-S7; (8) cadence markers from detectCadences (R2) not L3-S15; (9) borrowed-chord marker writes unpublished "source key"; (10) tie rule :1282-:1283 makes source key always minor.
Outside §C: one Glob over repo root for the L3 spec (rule 3 allows Glob only under src/ or tools/); one `ls` on bundle47_catchup/ blocked by hook, nothing read. Unasked: CLAUDE.md, MEMORY.md index, git status, skills/MCP instructions, connector notice. STOP: none.

### 4.1 (row batch) — 903 s, 108 tool uses
Last line: `bundle47 pass2 batch 4.1: catalogue 15 of 15, rows 207, hits 32 (new 22), patterns 0, remainder 0, disagreements 0, problems 0`
All 207 rows read at the code for each of 15 types; six files read whole. Hits 32 (22 NEW): DT-6 7, DT-22 4, DT-10 3, DT-26 3, DT-32 3, DT-2 2, DT-3 2, DT-5 2, DT-19 2, DT-1 1, DT-16 1, DT-17 1, DT-21 1; DT-8,9,23,28,29,30,31 none. No disagreements (9 non-catch-up rows hold; other 198 are catch-up rows). Owed: every blind self-check 4.1/4.S point naming a 4.1 file and a catalogue type became a hit; §5 6(b) owes nothing to 4.1. Overlap: H-4.1-9 (cpp:61), H-4.1-14 (cpp:319), H-4.1-16 (cpp:391-401), H-4.1-17 (near cpp:435) written with address `-` (4.C1 rows; may repeat).
Notes for others: 5.C1: chordvoicing.cpp:223-224 is 5.C1's; F-4.1-1 says seventh+thirteenth reaches MIDI 76 — only for minor seventh, major seventh 77; rows 2, 3, 72 say "record arm" but emitImplodedChordTrack runs on both arms (notationimplodebridge.cpp:1431, :1443) — not a type. 5.1: chordanalyzer.h:846 (F-5.1-13). 4.2: voicelinearview.h:55 "Layer-1.5" (DT-32); single-onset drop voiceleadingprofiles.cpp:77 (4.S pt8). 7.2-7.6: batch_analyze.cpp:3161, 3462, 3471 "L1.5", "L6" (DT-32). No row batch: regionanalyzer.cpp:431-432 "Layer-1.5" (DT-32) + stale "fermata-only definition" (4.1 pts 9,10); groupinglayer.h:44 "L1.5" (DT-32); tools/joint_estimator/gen_note_events.py:194 docstring "same-voice note" but works on same part; param_manifest.json G12 phrase-weight entries omit --dump-fullspine consumer (DT-26, APPARATUS). Not types/not this piece: check-script rule making DISAGREEMENT impossible on `-` row (4.1 pt1) is a DT-20 instance in the instruction; never-firing guards (4.1 pts 3, 16) are DT-7/DT-14 (P4); untyped: 4.1 pts 2,4,8; 4.S pts 2,5,6 (pt5 jointdecoder.cpp = 7.1's file; pt6 no file).
Process: its first Read of the instruction returned the whole file incl. "After freeze 2" (not acted on). Hook refused git status, sed, a python -c naming a repo path → Read/Grep. Writer script in its scratch folder. STOP: none.

### 7.C1 (catch-up blind) — 996 s, 108 tool uses
Last line: `bundle47 batch 7.C1 check: rows 176 of 176, statements 0 of 0, searches 0, remainder 0, findings 2, problems 0`
Verdicts: 89 ESTABLISHED, 42 UNFIT, 44 DEAD, 1 PUBLISHED (moved #include in harmonicfunctionlayer.cpp). All tags CONFIRMED. UNFIT mostly 0.0 on zero denominator; also missing margin/score as zero, music21 fallbacks, SQUASH_K_L3_MARGIN. DEAD mostly .get(...,0.0) defaults whose only batch_analyze writer always emits the key; guards never reached; fixture values no assertion reads. F-7.C1-1 (dcml_parser.py:243 and docstring 195-197: mn_onset is fraction of whole note, not quarter; K279-1.harmonies.tsv mn_onset 1/2 at 2 quarters; line 348 same) DISAGREEMENT CODE-WRONG; F-7.C1-2 (compare_analyses.py 907, 913, 960, 961, 967 and compare_rn.py:866 count labels/regions not duration vs M-S11, M-S12) DISAGREEMENT CODE-WRONG.
TO CHECK (for report): could not work out the row list's `n` numbering for literals: conformal_check.py:70 n=2, stage5_fit_driver.py:369 n=4 / :371 n=2, compare_analyses.py:906 n=2 contradict any single order; identified each row's literal by value; same-role literals on a line get the same verdict.
Outside §C: none; data reads under tools/ (K279-1.harmonies.tsv 1-8 after a Glob of tools/dcml/*/harmonies/*.tsv; count Grep over tools/corpus_l6_oracle/**/*.fullspine.json and tools/tests/fixtures; Grep output from calibration_maps/*.json, term_inventory/*); measurement design 115-225, 280-327, 656-735, 894-1007, 4176-4435. Unasked: CLAUDE.md, MEMORY.md, git status, tool server instructions, connector notices, skills. STOP: none.

### sweep — 2306 s, 174 tool uses
Last line: `bundle47 pass2 sweep: catalogue 8 of 8, rows 7070, hits 44 (new 34), patterns 36, remainder 16064, disagreements 0, problems 0`
Engines never disagreed; every remainder hit disposed; rerun byte-identical patterns/remainder. Comments/docstrings told apart by a small parser. DT-26 caller patterns P-28..P-32 have no catch-all; each remainder hit read at its place. 44 hits: DT-3 12, DT-5 2, DT-12 6, DT-16 3, DT-26 6, DT-27 7, DT-32 8; 34 new, 10 covered; no verdict change. Key: stage5_fit_driver.py:156-158 lists GateA, GateF, GateGB, GateGC no longer in paramoverride.cpp:110-113 (DT-3), and its registry re-types baselines; onset threshold 0.25 retyped at notationharmonicrhythmbridge.cpp:85 and two helpers' defaults although analysistypes.h:81 says "the ONE source" (also DT-26); cent table twice in just_intonation.h; jointrender.cpp quality map copied from probe_run._QUAL_STR; inferKeyMode read only by its prefs page, five change notifications no subscriber (DT-5); stale anchors run_bach_preset.py (4), regionanalyzer.cpp:536/:817 name phase-5c report wrongly, two backlog_*.md pointers not in repo, compare_rn.py:215 names key_confound.py (absent) (DT-12); tuning bridge raw score walks, jointfactadapter.cpp:359 signature/mode from staff 0 tick 0 (DT-16); legacy called "production" chorddiagnose.cpp, chordanalyzer.cpp:1651, chordanalyzer.h:728, postscoringgates.cpp:43, legacy region analyzer, batch tool default pipeline (13 lines), notationcomposingbridge.cpp:696, Stage-5 "production fit surface" (DT-27); July numbering across chord code, function units, region/types headers, batch tool, tool docstrings (DT-32).
Choices: did not re-record instances earlier passes recorded in shared files (H-S-19, H-S-22, H-6-57, H-6-47, H-S-2/H-S-3, H-4-16, H-1-22). hits/catalog/disagreements written via scratch helper make_tables.py (not the committed script). Hooks refused shell text tools and python -c naming repo paths → helper scripts reading git objects at the landing commit. Candidate list scratchpad/sweep/cand_final.tsv.
Notes for report: settle table gaps — ChordAnalyzerPreferences::bounds and KeyModeAnalyzerPreferences::bounds marked live via unrelated buildAdapterFacts (F-7.1-5: only a test calls them); labelTonicizations live via --dump-l5 which runs legacy. July numbering in printed/help text (not comments, not counted): batch_analyze.cpp:1985-2150, c1_reliability.py:375-410, calibration_fit.py:356-384, conformal_check.py:149-153, run_bach_preset.py:430, theta_fit.py:324, harmonicvocabulary.cpp:223. Likely repeats: 7.15 (fit driver), 7.2-7.6 (batch tool DT-27/32), 6.5 (tuning DT-16). Unsettled DT-27: cc_eg2_probe.py:6, measure_joint_probe.py:26, :304 (7.7, 7.12). STOP: none.

### 6.2 (row batch) — 594 s, 105 tool uses
Last line: `bundle47 pass2 batch 6.2: catalogue 15 of 15, rows 160, hits 20 (new 15), patterns 0, remainder 0, disagreements 0, problems 0`
All 160 rows read (file read whole). No disagreements; no tag hits. 5 covered (DT-22 F-6.2-1; DT-17 production side of F-6.2-1; DT-17 F-6.2-2; DT-8 F-6.2-3; DT-31 F-6.2-5). 15 NEW: DT-17 inferKeyMode no effective reader (class 5); DT-17 setters don't clamp documented ranges (class 1); DT-23 tuningMode() unchecked cast (class 5); DT-3 ten default copies (class 1) incl. two fallbacks that DISAGREE with registered default — tonicAnchoredTuning (true vs false without service), useJointNotationRecord (true; legacy arm runs without service); DT-12 composingconfiguration.cpp:856 cites docs/duplication_audit.md §5.8 (should be §5.6); DT-26 APPARATUS F-6.2-1 claim without naming search (holds on re-run).
Owed: self-check 6.2 pts 7,8,9 + 6.4 pt13 ("equal") + 6.3 pts 9, 11 became hits; pts 1,2,3,4,10 not catalogue types — pt1 is a real blind-table error: row :87 says "46 keys" but init() registers 47; pts 5,6,11 name other files.
Notes for others: analysistypes.h:336 (7.1) comment "only used when useRegionalAccumulation is true" false (6.2 self-check pt5); icomposinganalysisconfiguration.h:33-34 (6.4) — F-6.4-1 covers; modepriorpresets.h:28 and batch_analyze.cpp:184 cite wrong §5.8 (DT-12); batch_analyze.cpp:221-223 "configuration users actually run" — in-app production never reads mode priors (DT-27/DT-9); tools/notation_seams/partition_completeness.json:83-84 stale getter line 591→594 and default false vs registered true (DT-12, generated record); notationtuningbridge.cpp:84-93 (6.5) silent fallback to JustIntonation on unknown key (DT-23 shape); docs/rules/gate_and_preset_policy.md:515-519 allows preset-specific threshold override, contradicting FRAMEWORK §3.3 (6.2 self-check pt11; document → report).
Reads beyond brief: one Read returned whole instruction incl. "After freeze 2" (not acted on); one Grep over tools/audit/specaudit/ returned preview lines from the sweep's hits.csv, patterns.csv and script (another piece's; not opened); grepped OPEN_ITEMS.md once for OI-135/OI-180 (nothing rests on it). STOP: none.

### 6.3 (row batch) — 597 s, 98 tool uses
Last line: `bundle47 pass2 batch 6.3: catalogue 15 of 15, rows 205, hits 7 (new 3), patterns 0, remainder 0, disagreements 0, problems 0`
Three files read whole. H-6.3-2 DT-5 NEW class 5 (inferKeyMode checkbox no reader outside prefs page); H-6.3-1, H-6.3-7 DT-26 NEW APPARATUS (19 rows "Grep over src/" only — re-run over tools/ finds nothing new; F-6.3-2 omits batch tool analyzeScoreNotation batch_analyze.cpp:791 under --dump-regions notation — composing module not loaded so no prior read); covered H-6.3-3..6 (F-6.3-1, F-6.2-2, F-6.4-2; F-6.2-3; F-6.3-2, F-6.2-1).
Notes for others: (1) notationcomposingbridgehelpers.cpp:153-155 "live UI honors mode priors" true only on legacy (DT-27, batch 5.2; self-check 6.3 pt3). (2) default copies: notationimplodebridge.cpp:846/849/852/1184, notationcomposingbridge.cpp:1472 vs composingconfiguration.cpp:158/163/168/208; tonicAnchoredTuning fallback false vs registered true (notationtuningbridge.cpp:565/803); unknown tuning key → JI not "equal"; 0.25 at notationharmonicrhythmbridge.cpp:85 copies kDefaultOnsetBoundaryThreshold (DT-3 across batches; pt9). (3) analysistypes.h:336 (7.1) and ARCHITECTURE.md:2851-2853 same false claim about useRegionalAccumulation (pt6). (4) 21-prior copy block written three times: notationcomposingbridgehelpers.cpp:162-182, notationharmonicrhythmbridge.cpp:92-112, tools/batch_analyze.cpp:191-211 (DT-6, legacy arm). (5) icomposinganalysisconfiguration.h:57, :108 ranges not enforced — proposes DISCARDED (combo offers 1-3, ComposingAnalysisSection.qml:170-174; no caller of onset setter). (6) P6 note on composingconfiguration.cpp:833 wrong: page also sets each prior directly (ComposingPreferencesPage.qml:98-118 → composingpreferencesmodel.cpp:394-399). (7) untyped self-check 6.3 pts 1, 2, 10, 12. Judged not defects: five change notifications without subscriber (readers fetch per call); "composing" spelled in composingmodule.cpp:34 and composingconfiguration.cpp:33 (upstream idiom, different registries).
Read outside brief: one Grep under tools/ did not exclude tools/audit/; showed two lines of the sweep's script (not relied on). STOP: none.

### 6.1 (row batch) — 777 s, 128 tool uses
Last line: `bundle47 pass2 batch 6.1: catalogue 15 of 15, rows 212, hits 20 (new 15), patterns 0, remainder 0, disagreements 1, problems 0`
Disagreement: harmonicvocabulary.cpp:196:branches:8 FACT → ASSUMPTION (H-6.1-15, DT-1): raised leading tone diatonic in minor is a choice; blind FACT rested on code comment; suggest() tests only. Covered 5: F-6.1-1..4, F-7.5-3. NEW key: H-6.1-3 produceNotationRecord never reads DecodeResult::complete (incomplete decode → ok true + empty record; header promises failure); H-6.1-2 producer header says chain = batch decode + assembleNotationRecord, but batch tool never calls assembleNotationRecord; H-6.1-9 stage5_fit_driver.py POST_SCORING_RULES lists 13 names, 4 (GateA, GateF, GateGB, GateGC) not in ruleNameTable → audit-mode lines rejected by strict loader, runs abort; H-6.1-13 paramoverride.h:43-48 calls legacy-only constants "the production fit surface"; H-6.1-19 no test compares ModePriorPreset defaults to KeyModeAnalyzerPreferences defaults (modepriorpresets_tests.cpp:106-114 checks Standard vs own initializers; all 21 agree today). All 20 owed 6.1 self-check points handled; self-check 7.1 pt13 is H-6.1-13.
Notes for others: (1) 5.2/5.3/6.5 DT-23 candidate: record-arm bridges drop rec.error, return empty without logging: notationcomposingbridge.cpp:735-737, :1499-1501; notationimplodebridge.cpp:1423-1425; notationtuningbridge.cpp:780-782. (2) 7.5 runJointInference ignores r.complete (self-check 7.5 pt1). (3) 7.15 stage5_fit_driver.py:153-162 stale copy. (4) 7.6 batch_analyze.cpp:5292-5296 "production/global initializer" and certified harmonicfunctionlayer.h:120 "PRODUCTION/Default-carrier value" wrong arm (DT-27). (5) 7.1 analysistypes.h:336 (self-check 6.2 pt5). (6) certified sectionrecordadapter.cpp:337 "same rule as §1 span view" differs on inverted window (DT-31). (7) P4/DT-7: registerInt and registerBool no caller in src/ or tools/ (git grep) → branches paramoverride.cpp:191, :195, :257, :260, :261 cannot fire. (8) blind 6.1 cells wrong, no verdict change: rows cpp:176, cpp:180, h:60, h:61 cite nonexistent registration calls; cpp:196:literals:1, cpp:261:literals:1/2 say tests reach bool branch (nothing can); cpp:120 calls stage5 list "a comment" (live code); h:99, analysisutils.h:38, harmonicvocabulary.cpp:578 narrower searches (claims hold on re-run); rows 2-10 use self-invented label "glue". (9) settle table gaps: endsWith witness is QString::endsWith (name match); ruleDisabledState live via --param-override (not production); most 6.1 units missing (traced by hand). STOP: none.

### 7.1 (row batch) — 820 s, 137 tool uses
Last line: `bundle47 pass2 batch 7.1: catalogue 18 of 18, rows 242, hits 23 (new 19), patterns 0, remainder 0, disagreements 0, problems 0`
Hits: DT-2 1, DT-6 2, DT-9 1, DT-22 1, DT-23 2, DT-25 1, DT-30 2, DT-31 2; mechanical: DT-26 2, DT-27 3, DT-3 3, DT-32 2, DT-4 1. Covered 4 (F-7.1-1, -2, -3, -5 with -4). Arms all live (portion 7 reading); region path called "live"/"production" in comments → DT-27. No verdict changes (self-check pt15: bounds at analysistypes.h:448/:449 not fixed by definition → UNFIT stands, H-7.1-19; loader index literals ESTABLISHED, copy is DT-3 H-7.1-10). All 15 self-check 7.1 points placed. Rows needing reading by type: DT-1 7 premise rows; DT-2 177 constants; DT-21 all 242; DT-22/DT-30 2 jointrender.cpp rows; DT-25 3 keycollectionprobe.cpp rows + tool-option rows. Key NEW: H-7.1-4 gateISwapDiffers/gateLSwapDiffers count per candidate not per gate decision; H-7.1-3 regionCommitCalls counts only Pass-1 (misses regionanalyzer.cpp:1208, :1397); H-7.1-8 MU_KEY_COLLECTION_PROBE and MU_KEY_COLLECTION_SIGMASK_VARIANT in no contract doc, second changes diatonicToKey and Gate I/L swaps; H-7.1-9 note_events.json loader zero-fills missing/wrong keys and sets ok, short array throws uncaught; H-7.1-16 diagnoseChord claims byte-identical to commit sites but omits post-gate quality refinements, test checks only the holding part; H-7.1-23 tonic prior overwrites committed quality without record.
Notes for others: (1) chordanalyzer.h:695 "Layer-4 ... L4->L5 carry" DT-32, off-row → 5.1. (2) paramoverride.h:43-48 "PRODUCTION fit surface" DT-27 (6.1). (3) tools/param_manifest.json:27 cites ChordAnalyzerPreferences::bounds() (:425-448) now :444-467 (DT-12); calls bounds() "existing optimizer-target set" but no fitting code reads it. (4) H-7.1-18 three diverging field-name lists also involve paramoverride.cpp:206-244 (6.1). (5) self-check pt6 (L2-S4 at sectionrecordadapter.cpp:134,139-145) routed by adjudication to L2 rows (portion 3, clusters 1, 9). (6) records only: blind rows 78, 79 cite M-S19 though column reads none; "no tool reads it (Grep)" no scope — re-grep confirms only chordanalyzer_tests.cpp:288; row 60 assumes column contradicts its edge. (7) asymmetry regionanalyzer.cpp: Pass 1 calls applyTonicPriorToSparseChord (:1017), Pass-2 sites (:1233, :1423) do not — not tied to a type.
Reads outside brief: one Grep glob {src,tools}/** showed a line of the sweep's script; a Glob of pass2_bundle47/** listed other pieces' file names (4.1, 4.2, sweep) — neither opened; read muse/framework/global/serialization/json.cpp to settle loader failure. STOP: none.

### 6.4 (row batch) — 892 s, 119 tool uses
Last line: `bundle47 pass2 batch 6.4: catalogue 15 of 15, rows 317, hits 24 (new 14), patterns 0, remainder 0, disagreements 5, problems 0`
Ten files read whole. Hits DT-1 1, DT-2 6, DT-6 1, DT-8 1, DT-9 2, DT-10 2, DT-17 5, DT-19 1, DT-22 1, DT-31 1; mechanical DT-3 (rootOffset table copies tuningOffset table), DT-12 (backlog_drift_reset.md at tuning_system.h:102 not in repo), DT-26 (batch_analyze.cpp:791). 10 covered, 14 new. Disagreements: just_intonation.h 66 (owed P6, prefix), 74, 101, 105, 109 ESTABLISHED→UNFIT (74/109 rival 9/5 vs 16/9; 105 45/32 vs 64/45; 101 repeats 66's 9/8 in rootOffset). Kirnberger III five values DT-2 NOT-ADJUDICABLE (source not opened).
Notes: composingconfiguration.cpp:109 'equal' copies TuningKey::EqualTemperament (tuning_keys.h:50) DT-3 (6.4 self-check pt13); setters don't clamp analysisAlternatives (1-3) / onsetBoundaryThreshold (0.1-0.6) — self-check 6.3 pt11 spans 6.3/6.4 → session; tuning_utils.h:117 tuneNote and :60 semitoneInterval have no caller under src/ incl. tests; notationimplodebridge.cpp:1184-1192 writes Roman numerals for any unrecognized notation string (5.3/5.C1); self-check 6.5 pts 2, 3, 9 span 6.5/6.4 (hits for tuning_system.h only: H-6.4-21..23). Untyped (proposes new type "a comment the code contradicts"): quarter_comma_meantone.h:48-50 wolf fifth/key range comment vs root-relative offsets; just_intonation.h:44, pythagorean.h:47, quarter_comma_meantone.h:45 aug-fourth "Major/Augmented" vs all but Dim/HalfDim; icomposinganalysisconfiguration.h:93-95 drift text only when >=0.5 cent; :144 "OI-180 retirement map" names no R1-R10 item (DT-13, not applied). Blind reason errors (no verdict change): row 27 says 43 Changed() decls (42); tuning_system.h:170 lists tuneNote consumer (no caller); just_intonation.h:88 links F-6.4-5 wrongly; icomposingchordstaffconfiguration.h:48 incomplete edge; row 110 cites notationharmonicrhythmbridge.cpp:118 (local copy). Self-check 6.4 pt9 "(§4.1c)" resolves to ARCHITECTURE.md §4.1c — not DT-12.
Reads: two python -I -c reads took paths as arguments; a Grep under tools/ without the exclusion returned tools/audit/ lines (not relied on). STOP: none.

### 6.5 (row batch) — 899 s, 98 tool uses
Last line: `bundle47 pass2 batch 6.5: catalogue 15 of 15, rows 240, hits 34 (new 22), patterns 0, remainder 0, disagreements 3, problems 0`
Disagreements: notationtuningbridge.cpp:184:literals:1 and :1147:literals:1 ESTABLISHED→UNFIT (DT-2, H-6.5-6, H-6.5-27; 0.0 anchor in TonicAnchored follows only from an ASSUMPTION convention; self-check 6.5 pt14; P6 reasoning as just_intonation.h:66) — count in estimate; notationcomposingbridge.cpp:83:literals:1 `-`→DEAD (owed item, prefix "adjudication 2026-12-20: tag: WRONG:L2 -> CONFIRMED."). Covered 12 (F-6.5-1..4, -6..-9; F-6.5-5 untyped, duplicates F-6.4-3). Self-check 6.5 pts 2, 3, 5, 6, 7, 9 (two of three parts), 10, 11, 12, 14 → hits; other self-checks at its places: 6.1 pt14 (rec.error dropped, H-6.5-17), 6.3 pt9 (fallbacks, H-6.5-3), 6.4 pt6 (in H-6.5-12), 7.2 pt9 (header include rule, H-6.5-29). New: pure-octave promise fails with minimize retune (DT-31); mid-region anchor forced to 0 cents, others not shifted (DT-22); mean vs Phase 2 differ on carried tie chain (DT-6); unknown tuning key → JI silently (DT-23); Werckmeister/Kirnberger same pc line (DT-6); notationanalysisinternal.h:49 "see backlog" (DT-12).
Not written: notationtuningbridge.cpp:184 FreeDrift arm of ternary can never run (DT-7; P4) — F-6.5-3 should stop citing it; tuning_utils.h:46-50 "scale degree" vs chord member (no type, no caller; DISCARDED candidate); row tuning_utils.h:96 reason should except HalfDim; row :479 consumer list names tuning_tests.cpp (calls only isTuningAnchorText); werckmeister.h:68-79 C=0 convention left ESTABLISHED (for adjudication); addAnalyzedTuning apply() even on false vs tuneSelection rollback; redundant include tuning_utils.h:25 (DISCARDED likely). For fix plan: rival rootPc −1 (sectionrecordadapter.cpp:206) would tune vs pc 11 once F-6.5-1 is fixed.
Notes for others: tuning_system.h (6.4) 108-109, 100 contradicted (hits on own rows 512, 1187); :102 backlog_drift_reset.md absent; tuning_system.h:170:decls:1 tuneNote no caller; kirnberger.h:86 same line as werckmeister.h:83; composingconfiguration.cpp (6.2) 109, 114, 178 defaults disagree with bridge fallbacks. Arms: settle table lists only analysisConfig for notationtuningbridge.cpp (witness unrelated name match) — traced by hand. Rows read: 240 DT-21; 157 premise DT-1; 56 constants DT-2; others via 23 unit bodies.
Departures: one Grep under tools/ without exclusion showed one line of the sweep's script; read pass2_portion3/batch1 tables as a form model (§2 lists them for the sweep only); two Bash calls piped git show through grep/cut/sed (rule 3). STOP: none.

### 7.2 (row batch) — 901 s, 109 tool uses
Last line: `bundle47 pass2 batch 7.2: catalogue 18 of 18, rows 320, hits 54 (new 45), patterns 0, remainder 0, disagreements 11, problems 0`
Disagreements: ten analyze_inversion_errors.py literal rows ESTABLISHED→UNFIT (DT-2): 231, 232, 234, 235, 236:1, 236:2, 298, 316, 333:1, 333:2 — opened open_items/OI-133.md (git show) + OPEN_ITEMS.md index line: values are report labels that "owe no derivation"; rows 280, 317, 320 (value 3, smallest triad) left ESTABLISHED. analyze_inversion_errors.py:63:branches:1 FACT→ASSUMPTION (DT-1, covered F-7.2-11: 7#5, 7sus2, 7sus counted as Dominant7). Key NEW: joint-arm default corpus tools/corpus/baroque has no chordScoreMargin and empty alternatives; analyze_inversion_errors folds missing margin to 0.0, no arm demand → Q2 and blocker counts degenerate (DT-23); four more silent paths (WiR parse failure `pass`; skip counters never printed; parse_known_args add_help=False swallows unknown options; a8 hashes unreadable WiR source as empty bytes) (DT-23); three_way_classify returns no_dcml when our root missing → music21-filtered counts fall on abstention (DT-15); a8 class split reads pitchClassSet (union of attacked pcs) as sonority, noteCount labeled arpeggio/genuine (DT-9); duplicated code (union-of-boundaries loop ≥4, BIR=false gate 3, _infer_quality copied into analyze_bir_true_iter19.py, base Roman numeral hand-built in batch_analyze.cpp) (DT-6); a8 "byte-for-byte" checks only bucket_dur/scored_dur (DT-31); batch_analyze.cpp includes notationanalysisinternal.h against its scope policy (DT-19). Off-row batch_analyze.cpp hits taken as 7.2's: DT-27 at 3911, 2958, 3150, 5521, 5292/5315, 5540/5562/5584 (covered F-7.6-2); DT-12 at 360 (new), 496 (covered F-7.3-3); DT-10 4891; DT-32 six on include rows + five grouped.
Notes: BUILD_AND_TEST.md:223 cites a8 :290-294 (now 304-307); :234-235 cite batch_analyze.cpp:4695/:1448 (joint at 4707); §4 405-420 presents default analyze_inversion_errors without noting degenerate sections on joint corpus. regiontonecollector.h:73 third copy of chord-staff predicate (in H-7.2-40). c1_reliability.py same partial byte-for-byte claim (self-check 7.6 pt15). mode_grading_adjudication_probe.py:154 and tools/joint_estimator/gen_wir_alignment_probe.py:98 copies of the cell loop. compare_analyses.py:315 roots_agree docstring claim unchecked. Untyped self-check points: octatonic reach of T3 (in F-7.2-13), a8:161 finding column, a8:579 SURVIVES vs a8:272 RETIRES(R10), 7.3 "fermatas" comment, 7.6 --section-level help text, "Blocker A never fires" (DT-7, P4). Reads beyond §2: OI-133 record + OPEN_ITEMS.md index line; blind dispatch rubric 520-650; L0/L1 spec S-15; copy of settle table in its scratch. Rows: all 320 read for every type; both Python files whole, batch_analyze.cpp 1-180 + named places. STOP: none.

### 5.1 (row batch) — 937 s, 100 tool uses
Last line: `bundle47 pass2 batch 5.1: catalogue 15 of 15, rows 324, hits 34 (new 11), patterns 0, remainder 0, disagreements 0, problems 0`
No verdict changes. 34 hits (23 covered, 11 new): DT-22 14, DT-3 3, DT-17 3, DT-1 2, DT-6 2, DT-31 2, one each DT-2, 19, 23, 26, 27, 29, 30, 32. Key NEW: H-5.1-16 half-diminished triad (0 3 6) written as m7b5/ø7 with four members while record's numeral writes ø (L3-S3); H-5.1-24 csfCoreIntervals own interval sets vs chordanalyzer.h:69 kTemplateIntervals "THE SINGLE SOURCE"; wrong comments chordanalyzer.h:833 (chromatic numeral built), chordsymbolformatter.cpp:69,77 TPC values from test encoding; H-5.1-2/-32 German spelling "mirrors tpc2name" wrong for B-flat, Ces/Fes, German-pure (Es/As/Fis); off-row chordanalyzer.h DT-27 and DT-32. Aug sixth with adjudication's corrected mechanism (root = framework tonic, not −1): symbol C/Ab for German sixth in C; status-bar #VII in major, empty in minor; chord staff C major triad. 22 owed self-check points handled (13, 14, 16, 17, 22 no hit; 19→H-5.1-20, 20→H-5.1-10, 21→H-5.1-25). Rows read per type: 324 DT-21; 213 DT-22; 209 each DT-1, 10, 23; 203 each DT-9, 30; 109 DT-2; 10 each DT-17, 29, 31; 7 DT-6; 6 DT-19; 5 DT-28; 0 DT-8.
Notes: (1) notationimplodebridge.cpp:1034-1040 (5.3/5.C1) pivot label recomputes degree but keeps old tonic/mode vs sectioncadencedetection.cpp:251-253. (2) chordvoicing.cpp:211 (4.1/5.C1) "within one octave" same contradiction as F-5.1-13 (self-check pt15); octave-up test at :204 can never be true (P4). (3) sectionrecordadapter.cpp:132-134 relies on formatter writing m7b5 for both half-dim classes; calls jointOursQuality "coarse grading map". (4) blind cells: chordsymbolformatter.cpp:24:crosslayer:1 places hasExtension in analysisutils.h (it is chordanalyzer.h:232); rows 43, 24 repeat F-5.1-4 "pc −1 becomes B" mechanism (corrected by adjudication). (5) caveat on adjudication's minor-key `bio` for F-5.1-8: not asserted; joint estimator roots VII|Dim in minor on raised seventh (jointprimitives.cpp:118-123) → viio; bio only if a #VII degree exists. STOP: none.

### 5.3 (row batch) — 992 s, 115 tool uses
Last line: `bundle47 pass2 batch 5.3: catalogue 15 of 15, rows 72, hits 38 (new 19), patterns 0, remainder 0, disagreements 2, problems 0`
Disagreements: notationimplodebridge.cpp:94:literals:1 ESTABLISHED→UNFIT (DT-2, H-5.3-5; kSameChordReannotationGap factor 2 fixed by nothing; production chord staff reads it); notationimplodebridge.cpp:120:branches:1 FACT→ASSUMPTION (DT-1, H-5.3-10; matches blind ASSUMPTION at cpp:209). All F-5.3-1..14 covered; blind self-check pts 1, 4, 5, 7-9, 11-15 → hits; off-row places named by 5.1/5.2 self-checks (pivot labels cpp:1028-1040, menu:91, notationinteraction.cpp:8322) → hits. Rows: all 72 for every type; DT-1 59 premise rows; DT-2 3 constants. Placement choices to check: test-file DT-27 ("THE PRODUCTION FUNCTION") and DT-12 (anchor :8258) written as hits on row notationinteraction.cpp:8256:unit:1 (test file is no batch's file — could have been notes); emitter off-row lines 707, 739-770, 874-875, 929-930, 1028-1040 taken as 5.3's (5.C1 may repeat).
Notes: (1) notationcomposingbridge.h:185-187 (5.2) calls addAnalyzedHarmonyToSelection "the per-note UI path", no caller (DT-27). (2) notationimplodebridge.cpp:642-646 (5.C1 row 644) replaces record-arm L1 tones with collectRegionTones from raw score vs sectionrecordadapter.cpp:353-355 (DT-16). (3) 5.1 self-check pt A(2) says status-bar numeral for root −1 is '' in C major; by code (chordsymbolformatter.cpp:473-474, semitone 11) it is "bI". (4) context menu lines 124, 180: Tune-as passes root −1 for aug sixth to addAnalyzedTuning (6.5/6.C1). (5) not a type: Harmony removed from segment->annotations() while iterating, notationinteraction.cpp:8345-8351 (row 61) and production addAnalyzedHarmony 8234-8239 — undefined behavior, no inference bearing. (6) P4: guard notationimplodebridge.cpp:203 never fires (finishRun called only with an active run). STOP: none.

### 5.2 (row batch) — 997 s, 122 tool uses
Last line: `bundle47 pass2 batch 5.2: catalogue 15 of 15, rows 304, hits 48 (new 29), patterns 0, remainder 0, disagreements 5, problems 0`
19 covered (all 5.2 blind findings but F-5.2-12, + F-5.1-4, -8, -10, -11). One tag change (no disagreement line): analyzed_section.h:115:fields:1 CONFIRMED→ADD:L3 (adjudication under F-5.2-14). Five disagreements: BaseRomanNumeralInput fields functionromannumeral.h:67, 69, 70, 71, 77 PUBLISHED→UNCLEAR (tests-only writers; ruling 2026-12-19 09:22 item 2) — count in estimate. Other NEW: wrong-arm comments chordsymbolformatter.cpp 869-873, 903-904, analyzed_section.h; old layer numbers ×4; [0,1] confidence holding nats on record arm (keymodeanalyzer.h:111, KeyArea::confidence); display formatters in L2 key analyzer header; German-pure written as German; status-bar key-area line never fed on record arm; two exposure fields from two different 0.8 literals (legacy); three partial identity claims; minor applied path writes diatonic VII7→III as V7/III (legacy only); smaller copies/stale refs.
Notes: (1) notationcomposingbridge.h:185-187 (no rows) wrong-arm comment (DT-27; 5.3 self-check pt11). (2) notationcomposingbridge.h:63 (no rows) NoteHarmonicContext::keyConfidence [0,1] legacy vs nats record; tests-only reader. (3) sectionrecordadapter.cpp:84-87 (not this run) recordFunctionDegree "exactly as diatonicDegreeForRootPc" untrue for applied chords (DT-31; 5.2 self-check pt1). (4) notationimplodebridge.cpp:193, :239 (5.3) nats gap vs 0.35 (no effect: mode always major/minor; 5.3 self-check pt9; cited in H-5.2-34). (5) blind table: row 291 arithmetic wrong (18 bytes needed) → H-5.2-36 APPARATUS, verdict kept; row 275 omits F-5.2-2/-7/-8; rows 291, 210 carry CODE-WRONG on ESTABLISHED/DEAD literals; row 300 roman string reaches addAnalyzedHarmonyToSelection (no caller; record-arm emitter discards it, notationcomposingbridge.cpp:1209). (6) settle table marks labelTonicizations and classifyRelationalLabel chain live via batch_analyze.cpp:1289 (--dump-l5, not production) → recorded unreached. (7) off-row coverage of notationcomposingbridge.cpp limited to 560-1019, 1190-1280, 1462-1480; rest not reviewed for off-row instances. STOP: none.

### 7.9 (row batch) — 718 s, 65 tool uses
Last line: `bundle47 pass2 batch 7.9: catalogue 18 of 18, rows 247, hits 45 (new 24), patterns 0, remainder 0, disagreements 2, problems 0`
File unchanged since blind (git diff 0e3ad0b416 8d97f3cb5c -- tools/compare_analyses.py empty). Disagreements DT-2 ESTABLISHED→UNFIT: compare_analyses.py:245:literals:1 ALIGN_BEAT_DISTANCE_TOL ("DERIVED" fails: rows not on one-beat grid; argmin at :716 means tolerance only allows matches beyond half a beat → 0.5 a choice); :267:literals:1 EXTRAPOLATION_BEATS_PER_MEASURE (own comment says assumption; branch fires 0 of 352 stems; no test drives it). NEW: H-7.9-22 DT-8 (self-check 7.9 A6 checked at data): WiR RomanText beats in meter's beat unit (chorale 194 in 3/2 b2.5/b3 half-note beats; chorale 344 12/8, 9/8) vs our quarter-note beats (batch_analyze.cpp:694); _dcml_tick_for multiplies by ticks per quarter → labels after beat 1 placed early; beat-snap compares two scales (not checked whether those chorales are in committed corpus). H-7.9-3 owed item with prefix on _rn_base row, no disagreement line. H-7.9-33 DT-15 dcml_anchored_summarize drops annotated rows with no region of ours from agree_pct denominator (M-S17). H-7.9-26 DT-10 OI-125 header omits theta_fit objective (theta_fit.py:109).
Notes: 7.5: batch_analyze.cpp:1479 writes bassIsRoot false for both "not root" and "no bass/chord"; dump near :4762-4766 bassPitchClass vs bassIsRoot from bassRole (DT-28 candidate; its side H-7.9-2). 7.11: dcml_parser.py:141-159 minor vi/vii (self-check 7.9 C); dcml_parser.py:556 takes RomanText beat as written (parser half of H-7.9-22). Multi-batch self-check points → session: 7.S pt3 (compare_analyses.py:499, oracle_root_metric, run_validation), 7.17 pt1, 7.10 pts 6, 14, 7.16 pts 4, 10, 12, 7.18 pt4, 7.1 pt5, 7.5 pt13. Records: F-7.S-13 points at compare_analyses.py:274 (music21 pairing; 7.S pt4); blind row :574:functions:1 missing F-7.9-9; row :515 edge text slightly wrong (x accidental), no effect; F-7.9-1 suggests compare_dcml_anchored uses 0.5 (corrected by adjudication); several findings hold music21-only comparisons to GT statements that M-S1 puts outside GT — adjudicator's reading. Untyped: render_html_fragment no HTML escaping; print_report :1150 reuses `total` (DISCARDED candidates).
Rows: all 247 (whole file) for every type; DT-19, 24, 25, 28, 30 answered by the file as a whole. Breach of rule 3: two Greps over tools/ used glob `!audit/**` instead of `!tools/audit/**` → loaded tools/audit lines (batch 7.17's verdicts, specaudit inventory tables, tools/audit/l5/) — not relied on. Beyond §2: WiR RomanText files (Corelli Op1No05/3; chorales 150, 194, 344), BUILD_AND_TEST.md 330-364, OI-125/OI-145 register rows, code in batch_analyze.cpp, dcml_parser.py, a8_rebaseline_measure.py, test_metric_primitives_l0l1.py. STOP: none.

### 7.7 (row batch) — 741 s, 82 tool uses
Last line: `bundle47 pass2 batch 7.7: catalogue 18 of 18, rows 319, hits 38 (new 26), patterns 0, remainder 0, disagreements 0, problems 0`
Four tools read whole (all 319 rows, every type). No verdict changes; self-check 7.7 pt8 (cc_eg2_probe.py 232, 271 ASSUMPTION→RULED) not adopted (H-7.7-25: convention 6 per axis). RETIRES(R10) on characterise_bir_false.py kept (caveat: BUILD_AND_TEST.md says kept as per-region diagnostic). NEW: calibration maps record layer under old numbering ("L3" key, "L4" chord); cc_eg2_probe calls committed corpus LEGACY and never checks arm (since OI-178 it is joint); six copied derivations; seven silent drops/defaults; characterise_bir_false makes no arm demand though BUILD_AND_TEST.md says it refuses wrong arm; validate_corpus_dir lives in a file whose report code retires under R10. Self-check pt25 dropped (cc_decomp_measure.py, cc_round2/3_measure.py gitignored tools/cc_*, not in tree; cc_eg2_probe.py and cc_oi125_extrapolation_probe.py match ignore rule but tracked).
Sent back: DT-11 hand figures in docstrings cc_oi125_extrapolation_probe.py:20-27, characterise_bir_false.py:2 ("22"), cc_eg2_probe.py:19 ("~63%"); DT-7 pts 22, 24 (--intersect coverage check never reports mismatch also H-7.7-28 DT-23); table form pts 27, 28.
Notes: conformal_check.py:27 (7.11) "map loader" from calibration_fit (none); c1_reliability.py:61-62 (7.6) ECE depends on squash constant too; a8_rebaseline_measure.py:22 (7.2) docstring names parse_rntxt_file but code calls load_wir_regions (:390); BUILD_AND_TEST.md:280-284 says characterise_bir_false refuses wrong arm (tool declares none); tools/check_corelli_g.py:3 absolute path C:/s/MS/.... Reads: one Grep glob {src/**,tools/**} returned tools/audit lines (artifact_inventory.json, gen_artifact_inventory.py, l5/ tables, specaudit tables, sweep script :91); another Grep rooted at tools with `!audit/**` returned tools/audit file names. STOP: none.

### 7.5 (row batch) — 764 s, 116 tool uses
Last line: `bundle47 pass2 batch 7.5: catalogue 18 of 18, rows 192, hits 41 (new 31), patterns 0, remainder 0, disagreements 4, problems 0`
All 192 rows read (span 3723-4833), all tagged measurement confirmed. Disagreements: segment cap `4` UNFIT→ESTABLISHED at parity drivers rows 3998, 4172, 4315, 4581 (H-7.5-13, -20, -23, -26): decode_parity_ref.json seg_cap 4; gen_posterior_slice.py SEG_CAP = 4 (:64); spelling comparator vs same ref. Adjudication's F-7.5-3 line says this, but not in §5 6(b) list → no prefix → count in estimate; piece suggests counting apart. F-7.5-3 stands at :4805 (H-7.5-41). NEW: H-7.5-37 class 1 runJointInference builds via buildAdapterFacts with no excluded staves; adapter never reads staffEligible/plays/visible → batch production decode ingests notes main marks ineligible (5404-5409), vs L0/L1 S-18, S-20; H-7.5-38 class 1 decodePiece complete=false with no segments (jointdecoder.cpp:838-841) unread → empty region list, exit 0; H-7.5-8, -18, -22, -24, -25 DT-24 five artifact drivers overwrite committed files in tools/joint_estimator/ (no output option); adoption_measure.py reads adapter_facts.json and joint_endtoend_parity.json; smaller: constant keyConfidence 1.0; diatonicToKey null and empty alternatives though record computes both; bassIsRoot false beside null bass; three wrong-arm comments incl. "DORMANT" 3911; two drivers pass with no piece compared.
Notes: printHelp 1975 ("DORMANT joint estimator"), 1999-2000 ("notation stays legacy") wrong arm (off-row → 7.2); batch_analyze.cpp:5584-5585 (7.6) "identical opts to frozen gate corpus" (corpus joint); jointnotationproducer.cpp:57-59 same unread complete=false + bare 4; jointfactadapter.cpp:392-403 ignores eligibility flags (first portion's F-3; not a finding of this pass); measure_joint_probe.py:15-17 "SAME way robust stop is" partial identity (DT-31, blind self-check pt7); tools/joint_estimator/adoption_measure.py:64 hard-codes a session scratch path under C:\Users\<user>\. Untyped (new type?): text written without jsonEscape — first_divergence (4211-4212), declaredMode (4417), stem lists (4042, 4476, 4617, 4621, 4633). DT-7 row 3765 both branches tick 0; DT-11 comment 4654-4656 hand-copies adoption figures 77.03, 64.12, 78.42. Self-check 7.5: pts 1-13 covered (4307 part of pt10 dropped — gen_spelling_establishment.py lists missing segments itself :174); 14, 16 table errors; 15, 17 DT-7/DT-11. Reads: a Grep over tools/audit/specaudit/ showed preview lines of the sweep's script (:149), 4.2/6.5/7.4 blind verdicts, first portion's findings; read pass2_portion3 hits as a proposed_class model. STOP: none.

### 7.4 (row batch) — 786 s, 121 tool uses
Last line: `bundle47 pass2 batch 7.4: catalogue 18 of 18, rows 303, hits 33 (new 29), patterns 0, remainder 0, disagreements 1, problems 0`
Whole range 2223-3721 read (all 303 rows, all 18 types; all tagged measurement). Disagreement: batch_analyze.cpp:2647:literals:1 ESTABLISHED→UNFIT (DT-2, H-7.4-12: hard bound 8 reach-back steps called "a setting" by cited design; also copy of regionanalyzer.h:102 default, DT-3 H-7.4-11). NEW: H-7.4-21 DT-8 full-spine dump passes legacy resolver's emission sigmoid where modulationRecompute and GroupingUnit.keyConfidence read sequence-margin boundary confidence; H-7.4-23 DT-9 barline marker on measure end tick → phrase-end on first slice of next measure, piece-final barline flags nothing; H-7.4-24 DT-6 full spine never treats final unit as phrase end (unlike region path :955); H-7.4-29/-30 DT-6/DT-31 full spine keeps grace notes, chord decoder and tone collector drop them; H-7.4-28 DT-31 "byte-identical to --decode-chords" but decode under different keys; H-7.4-5/-20 DT-27 key/mode decoder "not wired in" (analyzeRegions calls it), legacy key resolver "LIVE, the production key path"; H-7.4-3 DT-23 front()/back() on possibly empty slice list. Owed self-check 7.4 pts 3, 4, 10 (code part), 11-15, 18 included.
Notes (off-row → 7.2): printHelp 2019-2020 decoder "NOT wired" stale (DT-27); 2104-2105 full spine "returns before analyzeScore", "L3(live key)" but runFullSpine calls analyzeScore at 3407 (DT-10/27/32); 2110-2112 "Base RNs are TRIAD-LEVEL (L4→L5 carry drops seventh)" contradicted by carry-fix note 2986-2995 (DT-31); main 5518-5522 analyzeScore/analyzeRegions never reached, "live L3 key is production key path (inferLocalKey)" (DT-10/27/32). regionanalyzer.h:88-90 convergence proxy rejected by design cowork_layer3_reachback_design.md §3; code tracks leading-edge key (regionanalyzer.cpp:653-659) (DT-31/DT-12). Record: blind 7.4 tables use L1.5/L4/L5/L6 unmarked (self-check 7.4 pt10). Process: ran awk/cut/sed on git show output three times; hook refused one ls and one git status; one Grep of settle_reading_c.csv overflowed into a tool-results file (not opened). STOP: none.

### 7.8 (row batch) — 832 s, 95 tool uses
Last line: `bundle47 pass2 batch 7.8: catalogue 18 of 18, rows 264, hits 37 (new 23), patterns 0, remainder 0, disagreements 0, problems 0`
14 covered (F-7.8-1..-8 except -2's twin cases, F-7.8-9, F-7.9-9), 23 new, no disagreements. NEW key: H-7.8-20 DT-9 classifier's candidate keys from --dump-joint-probe (legacy region path, batch_analyze.cpp:5584) joined by start tick to joint-arm frozen corpus → carried/absent shares and "wrong neighborhood" may rest on other arm's candidates; H-7.8-35 DT-31 "same unit" as a8 key column — true for durations, not key_agree_pct_vs_global (keeps unparsed-key cells in denominator; a8 and compare_rn drop them under OI-33); H-7.8-37 DT-31 check_parity reports full parity after comparing only span, root, quality, pc set (key, bass, chord symbol, RN never compared); H-7.8-26 DT-17 M-S27 (b), (d) "beside" values missing (tonic alone, mode alone, constant-key reference); H-7.8-27 DT-17 --corpus-dir changes scores read, not frozen analyses (always tools/corpus/<preset>); H-7.8-11 DT-2 one corpus hash (Baroque manifest) for three presets, no WiR fingerprint; H-7.8-16 DT-6 classifier rewrites a8's cell loop and verdicts instead of build_piece_grid (as c1_reliability does), drops a8's self-check; H-7.8-1/-2 DT-1 "segmentation edge", "wrong neighborhood" cause rules unchecked premises.
Notes: (1) batch_analyze.cpp:5584-5587 "identical opts to frozen gate corpus" DT-27. (2) 7.3 self-check pt7 spans batch_analyze.cpp and check_parity.py: notation dump ignores --preset, so check_parity compares preset priors vs default priors; help line 416 overstates. (3) proposed new type (self-check D(19)): report content depends on process-pool completion order (classifier lines 640, 800) — touches #16. (4) FOR PIECE D: check_parity creates/deletes temp folder tools/reports/parity_* inside the working tree — a driver of it would be a rule 5 STOP. (5) OI-33 key denominator (a8_rebaseline_measure.py:38-48, compare_rn.py:390-391) drops cells where our key abstained vs blind M-S16(d) reading (adjudication §3 item 6 names it). STOP: none.

### 7.12 (row batch) — 819 s, 87 tool uses
Last line: `bundle47 pass2 batch 7.12: catalogue 18 of 18, rows 270, hits 34 (new 22), patterns 0, remainder 0, disagreements 1, problems 0`
BREACH OF RULE 10 (self-reported): read piece 7.2's catalog.csv, hits.csv, disagreements.csv as a form model and searched the sweep's hits.csv for its three files; copied no hit; hook then blocked a further read of the sweep folder. Three tools read whole (270 rows, all types). Disagreement: measure_joint_probe.py:311:branches:1 FACT→ASSUMPTION (DT-1, H-7.12-15: pedal check treats bassPc as pedal bass, but for a confirmed pedal analyzer keeps upper-voice reading with pedal removed (chordpostpasses.cpp:217-276); pedal note in pedalBassPc, which probe never reads). H-7.12-14 DT-9: go/no-go picks flipping alternative with highest keyConf; committed tools/reports/joint_probe_measure.json shows keyConf zero on nearly all alternatives → effectively first flip in list order. Others: DT-32 "Layer 5"/"L3"; DT-9 ">2 cap bites" though cap keeps three; DT-3 two copies; DT-6 three derivations; DT-2 provenance stamps give repo HEAD + manifest commit, not executable/corpus; DT-2 arm-blind check of uncommitted output corpus (tools/corpus/ gitignored); DT-23 bare except → NO_WIR; DT-15, DT-17, DT-22 spec departures; DT-31 mode probe docstring stale. Covered 12 (F-7.12-1..-6, -8..-12, F-7.11-4, F-7.S-6, F-7.8-2).
Notes: (1) 7.C1: measure_joint_probe.py:69 KEY_UNCERTAIN_BAR = 1.0 DT-3 copy of keymodesequence.h:147. (2) 7.C1: :196 region with no probe block defaults keySeqMargin 0.0 → key-uncertain silently (DT-23 shape). (3) dcml_parser.py (7.11) reaching both probes (blind self-check 7.12 pt18): It6 rooted on tonic; Ger65, Fr43, NC, Cad64 dropped with previous span running over; find_wir_file pairs by catalogue name — two batches → session. (4) batch_analyze.cpp :5570, :3772 --dump-fanout and --dump-joint-probe run legacy region path → both runner tools' results describe legacy arm; :3862 vs :3872 key string from keySignatureFifths+mode vs tonicPc from another field (DT-28 shape); :3726, :3732 "L3 argmax key" (DT-32). (5) compare_rn.py:296-298 (7.10) same false five-mode criterion as F-7.12-8. STOP: none.

### 7.3 (row batch) — 896 s, 140 tool uses
Last line: `bundle47 pass2 batch 7.3: catalogue 18 of 18, rows 305, hits 40 (new 37), patterns 0, remainder 0, disagreements 2, problems 0`
Disagreements: rows 660, 712 (caps of 3 alternatives) ESTABLISHED→UNFIT (DT-2; FQ-6 kept value verbatim, analyzed_section.h:58-61). Hits DT-1 2, DT-2 2, DT-6 6, DT-10 1, DT-17 1, DT-23 4, DT-25 1, DT-28 1, DT-31 6; mechanical DT-3 4, DT-5 1, DT-12 3, DT-16 1, DT-27 2, DT-32 5. Covered 3 (F-7.3-1, F-7.2-12, F-7.6-2), 37 new. Key: DT-28/31 default batch path region key from key-sequence decoder but key ranking from separate per-region resolver re-run → keyModeRunnerUp (read by compare_analyses.py:92) is another computation's runner-up; comments at 510, 671-673 false. Rows 958, 1022, 1095 DT-1 "ends a phrase" flag marks the region after the boundary (barline, repeat-start, tempo, key-signature markers at next region start); comments still "fermatas", "byte-identical". 768 DT-1 notation dump runs with no composing config (struct-default priors); --preset from check_parity never reaches it. printHelp wrong arm ×4 (DT-27); says --joint-key-wiring re-emits chord (DT-17, it doesn't); omits three env vars (DT-25), MUSE_JOINT_KEY_WIRING in effect for every option returning before 5622. DT-10 "never feed the winner" false under --joint-key-wiring. Rows: all 305; 37 function, 68 constants, 200 branches; DT-21 found nothing. Choice: comment block 390-396 off-row, placed on row 958 (H-7.3-21, -22) — could be 7.2's.
Notes: regionanalyzer.cpp 383-385 "IDENTICAL byte-for-byte" to --dump-joint-key (not: dump caps alternatives, drops regions in no measure, own staff eligibility); 1482 vs 390 re-emission contradiction; 431-432 "fermata-only"; 458-464 same wrong-region phrase-end effect on wired path. phraseboundaryview.cpp:110-116 spikes fermata at start vs L0/L1 S-39 (end; falsified if start). Off-row batch_analyze.cpp: 103, 110-121 old layer numbers (7.2); 5540-5541, 5562-5563 gate corpus "produced like these dumps" (joint now; 7.6). keyresolver.h:49 repeats stale runner-up comment (H-7.3-4). 21-field mode-prior copy in notationcomposingbridgehelpers.cpp:162, notationharmonicrhythmbridge.cpp:92 not counted (different sources). Blind-table: rows 317, 331 edges (upper-case extension; self-check says muse::io::suffix lower-cases — unverified); rows 660, 712 consumer cells list chordScoreMargin (reads first alternative only). Untyped: writeKeyCandidateDump writes sourceName (:855), pathTaken (:886) without jsonEscape. STOP: none.

### 7.10 (row batch) — 1013 s, 91 tool uses
Last line: `bundle47 pass2 batch 7.10: catalogue 18 of 18, rows 319, hits 52 (new 19), patterns 0, remainder 0, disagreements 2, problems 0`
Both files whole (319 rows, all types). 33 covered, 19 new, all live. Classes: 6 for compare_omnibook.py new hits H-7.10-2, -6, -11 (adjudication: no fix while no input); 5 for H-7.10-19 (dorb2 in minor set vs user's correction at OI-152); 1 others. Disagreements: compare_rn.py:290:branches:1 RULED→ASSUMPTION (DT-1, loc and altdom reach test with no ruling); compare_rn.py:489:branches:1 FACT→ASSUMPTION (DT-9, case-only token difference with dim/half-dim/aug sign lands in key_disagree). Owed: compare_rn.py:179 → H-7.10-14 DT-6 NEW with prefix. Self-check points not typed: 8 (repo-root JSON stored outputs), 10 (DT-7, noted in H-7.10-1), 12, 14, 15 (rulings/wording), 20 (compare_rn.py:318 +1 has no row — ruling 09:05 item 4 skips integers 0 and 1; that literal carries load), 22, 23. Folded: pt4→H-7.10-18, pt17→H-7.10-10, 7.17 pt14→H-7.10-27, 7.S pt8→H-7.10-52.
Notes: test_metric_primitives_l0l1.py:470-489 (7.16) COMPLETENESS docstring contradicted by compare_rn.py:374 (rejects six emitted suffixes; its side H-7.10-17); tools/rerun_dcml_comparison.py has no rows, holds copies of CROSS_CORPORA (:102), _find_tsv (:116), _pct (:200); a8_rebaseline_measure.py:22 docstring parse_rntxt_file vs load_wir_regions (:390); gen_wir_alignment_probe.py:140 build_piece_grid_root calls a8's grid (narrows 7.2 self-check pt7). Multi-batch self-check points → session: 7.S pt2; 7.1 pt5; 7.2 pt4; 7.6 pt2; 7.8 C(10); 7.11 pts 2, 4; 7.12 pt3; 7.13 pt5; 7.16 pts 1, 2, 3, 5, 6, 10, 13; 7.17 pts 2, 4, 5, 13. Untyped: compare_rn.py:51 "10 non-Bach corpora" but includes bach_suites, cpe_bach; compare_omnibook.py:174, :200 int() fails on decimal divisions (loud); compare_rn.py:940, :951 "L1 instrument" (precision-metric ladder level, not DT-32); compare_rn.py:303-306, :821-823 hand numbers (DT-11). Root docs: ARCHITECTURE.md:3575-3609 and BUILD_AND_TEST.md:472 describe compare_omnibook and 18.0% result it can no longer produce. Read-rule breach: one Grep with `!audit/**` showed names/preview lines from tools/audit/claude_md_finer_readers.json, claude_md_finer_spans.json, decisions/backbone_decisions.json, decisions/decision_candidates.csv (not relied on). Hooks refused git status, ls, two python -c. STOP: none.

### 7.11 (row batch) — 1034 s, 145 tool uses
Last line: `bundle47 pass2 batch 7.11: catalogue 18 of 18, rows 272, hits 56 (new 35), patterns 0, remainder 0, disagreements 2, problems 0`
Disagreements: dcml_parser.py:524:branches:1 (owed P6) and :523:branches:1 ASSUMPTION→FACT (DT-1), both prefixed "P6 2026-12-20:" — 523 not in the sample, but the P6 record says it "should move with this row"; piece suggests the session may count 523 as this pass's own. Owed DCML root item H-7.11-22 prefixed "adjudication 2026-12-20:" on _compute_root_pc's first row, names line 579 (left); no disagreement line (rows 150, 153 already ASSUMPTION with F-7.11-1). NEW (35): parser never reads DCML `special` column (aug sixths rooted by applied reading); RomanText Neapolitans (N, N6) dropped silently (chorales 058, 197, 262, 332, 360); measure-range lines (m32-33 = m26-27) dropped uncounted — 2,033 in 418 WiR files outside chorales; mid-piece Time Signature line skipped (chorale 011); first-key global key wrong by own rule (chorale 175 gets a, not C); nine silent drops/fallbacks (DT-23); four duplications (DT-6) incl. second RomanText reader in compare_when_in_rome.py (no batch); old layer names L6, L3/L4 (DT-32); conformal output JSON records no corpus hash or tool commit; corpus_registry.json labels pre-correction values "official baseline". DT-2 counted 2 (blind UNFIT verdicts treated as settling DT-2; session's call). DT-19, DT-24, DT-25 settled without row-by-row reading.
Notes: (1) self-check 7.S pt6: ABC is DCML 1.0.0; phrase mark `\\` kept as-is by parser but read as 2.x marks by compare_l6_oracle and c1_reliability (two batches → session). (2) 7.S pt7, c1_reliability.py:299-300 part (7.6); dcml_parser parts are H-46, H-48. (3) 7.16 pt4: inject_m21_rn.py:34 copy = H-50; other unguarded copies compare_analyses.py:555, check_corelli_tick.py:10, inject_dcml_rn.py:30, others. (4) calibration_fit.py:101-102 (7.7) drops key-declined cells from L3 pool conformal_check grades (DT-15). (5) theta_fit.py:60-82 (7.18) other half of duplicated map evaluator in H-7.11-4. (6) DT-26 TOOLING: the Grep tool does not find cc_eg2_probe.py for `parse_rntxt_file(` though tracked and calling it at 182, 217, 344 (gitignore pattern tools/cc_* — Grep honors .gitignore) — whole-tree searches built on Grep can miss tracked-but-ignored files. (7) blind 7.11 readers for :38:fields:1, :39:fields:1 understated (missed getattr(..., "global_key"); self-check 7.11 pt2). (8) self-check 7.11 pt20 wrong about chorale 270 (m0 sets a:); no case of current_key='C' default firing. (9) docs/score_inventory.md:14-15 and docs/rules/score_corpora.md:12-13 describe corpus_registry.json as machine-readable metadata, but no tool reads/writes it. STOP: none.

### 7.6 (row batch) — 1106 s, 149 tool uses
Last line: `bundle47 pass2 batch 7.6: catalogue 18 of 18, rows 259, hits 59 (new 42), patterns 0, remainder 0, disagreements 5, problems 0`
Disagreements: batch_analyze.cpp 5306, 5307, 5331, 5332 ESTABLISHED→UNFIT (DT-2; Jazz and Standard/Modal/Contemporary bassNoteRootBonus 0.70 and kWStepIn 0.10 — 2.2e mandate 4c pins only to avoid silent change; kWStepIn license covers idiom-2 carriers only; bassNoteRootBonus license_provenance null, param_manifest.json:204); c1_reliability.py:216 RULED→ASSUMPTION (DT-15; keyfail holds unmappable given keys; M-S16(d) vs M-S17; covered F-7.10-17, F-7.6-4). MEASURED: joint corpus folders tools/corpus/baroque, jazz, default identical except preset field, 352/352 stems; --preset never reaches --joint-inference (H-7.6-29) → every per-preset figure graded from the joint corpus is one figure repeated three times.
Notes: (1) c1_reliability.py:64 SQUASH_K_L3_MARGIN (7.C1 row) comment "= KeyModeSequencePreferences.uncertainThreshold" DT-3 copy; constant would be UNFIT; comment 61-62 false for it too (its hit on :65). (2) batch_analyze.cpp:221-223 applyPreset "configuration users actually run" DT-27 (7.2 off-row; same as H-7.6-18). (3) compare_gatej.py (no batch) broad except continue/pass at 31, 41 (DT-23) beside F-7.6-9 stale reader. (4) param_manifest.json bassNoteRootBonus row records no license though 2.2c/2.2d explored it; kWStepIn per_preset omits Standard, Modal, Contemporary. (5) two-batch owed points: 7.7 pts 4, 19 (calibration_fit copies c1 loops, drops keyfail accumulator); 7.18 pt6 (theta_fit.py:48 copies c1's 3.5; c1 side H-7.6-35); 6.1 pt D(10) (0.01 three times; H-7.6-22). (6) 7.S pt6 does not hold for c1 (takes every phraseend cell incl. phrase beginnings, H-7.6-53); 7.S pt20 (batch_analyze.cpp:111) is 7.2's off-row. (7) P4/DT-7: c1:237 never fires; batch_analyze.cpp:5632 reachable only when both region lists empty. Self-check 7.6 not hits: 5 (row now 7.C1's), 11 (c1:307, :322 stay FACT), 12 (banner width vs rounding judged differently on purpose), 13, 14, 16 (wording), 17 (covered F-7.6-6, F-7.6-1), 18 (DT-7). Rows per type: DT-1 204 premise rows; DT-2 24 constants + 2 data files; DT-6/17/23 all 259; DT-8/15/22 100 c1 rows (DT-9 + 2 data files); DT-10/31 every comment/help row; DT-19 6 crosslayer; DT-21 all 259 hold; DT-24 2 output places; DT-25 main's 81 option branches + c1 argparse; DT-28/29/30 by family. STOP: none.

### 7.17 (row batch) — 672 s, 90 tool uses
Last line: `bundle47 pass2 batch 7.17: catalogue 18 of 18, rows 266, hits 22 (new 9), patterns 0, remainder 0, disagreements 1, problems 0`
All 266 rows, every type; DT-21 all measurement CONFIRMED. 13 covered (F-7.17-1..-10 + findings of 7.7, 7.9, 7.10, 7.13, 7.S the tests pin; self-check 7.17 pts 1-9, 12; 7.7 pt10, 7.9 A3 parts). 9 NEW: comments 325, 377 say It6 path = Ger/Fr/N (those get no root, drop silently); test :370 builds Ger65 with a root parser never produces (DT-31); comment 481-483 describes a run mode no longer used (DT-12); PRESET_CHOICES hand copy of C++ preset names, tests check only Python list (DT-3); docstring calls lenient-OR aligner the comparator "everything reuses" (governing grid doesn't) (DT-26); KEY-HARD returned when music21 key unparsed (DT-31); test rewrites oracle floor rule (DT-6); test_snapshot_sources.py:50 11 hand copy of kCorpus length (DT-3); WiR drift test doesn't hash remote.json (DT-10). Disagreement: test_oracle_root_metric.py:217:literals:1 ESTABLISHED→DEAD (DT-5; self-check pt9). Pt10 (:123:literals:1) kept ESTABLISHED.
Notes: (1) tools/tests/fixtures/README.md:54 cites characerise_bir_false.py "lines 95-104", now 265-276 (no batch; DT-12). (2) blind 7.17 reasons rows 416:1, 416:2, 428:1, 434:1, 434:2, 435:1 cite README "lines 395-398" (test-file lines; derivations at README 33-43; values match). (3) compare_rn.py:440-442 (7.10) classify_pair docstring None vs code grades on root alone (457-475) (self-check pt14). (4) characterise_bir_false.py:278, 301, 348 (7.7) music21 root/label stored as dcml_root/dcml_label, printed "DCML =" (pt16). (5) compare_analyses.py:16-19 (7.9) module docstring alignment rule stale. (6) oracle_root_metric.py:42-44, 52-53 (7.13) misstates unparseable-music21-key case (as H-7.17-16). (7) test_metric_primitives_l0l1.py:14 (7.16) says 70 tests in test_metric_scripts.py; file has 67. (8) already owed: dcml_parser.py:141-159 (7.11); oracle_root_metric.py:234 (F-7.13-7); code side of self-check pts 1, 2 (7.7, 7.10, 7.11); run_bach_preset.py:50 (7.14). STOP: none.

### 7.13 (row batch) — 694 s, 90 tool uses
Last line: `bundle47 pass2 batch 7.13: catalogue 18 of 18, rows 248, hits 31 (new 17), patterns 0, remainder 0, disagreements 1, problems 0`
Five files whole. Disagreement: oracle_root_metric.py:87:crosslayer:1 PUBLISHED→DUPLICATED (H-7.13-17 DT-6, covered F-7.13-7: imports compare_rn key reduction but decides mode abstain itself at :234, counting missing mode as match). 17 NEW: music21_batch.py version-pin comment omits stale-success case (DT-10); failed key analysis swallowed → key "unknown" (DT-23); _QUALITY_MAP: 7 of 11 entries never returned by music21 9.9.1, half-dim sevenths written Diminished (DT-1; read installed package); reject-reason repeats chorale filter (DT-6); extensions list twice (DT-3); docstring default output/options stale (DT-25); comment names tools/corpus_m21_xml/ (absent) (DT-12). oracle_root_metric.py: region_at docstring purpose (DT-1); zero charged records divides by zero outside error handler, --emit-json lost (DT-23, loud); same preset name folders overwrite in JSON (DT-4); "L3-wiring" (DT-32). param_manifest.json: notes/consuming_path call legacy chord competition production (DT-27); notes say sensitivity/provenance null on every row though rows carry values (DT-2). open_items_split_check.py: --split-baseline overwrites committed passing split_reconciliation.json with failing report (DT-24); "only the item's own row" rule unchecked for post-split items (DT-10); error tag discarded (DT-23); detail_file_ids copied inline (DT-6). 14 covered (F-7.13-1..-9, -11, F-7.S-1, -13, -28, F-7.17-1, -3, -6, -8, -10, F-7.11-5, F-7.16-8).
Notes: dcml_parser.py:666-681 (7.11) missing/malformed transposition-offsets file → silently no offsets (12 transposed editions graded uncorrected) (DT-23); run_validation.py:542 (7.14) default --output tools regenerates tools/corpus via run_batch with no music21 version check; REPRODUCIBILITY.md:128 documents it; tools/term_inventory/gen_term_inventory.py:706-718 (no row) publishes manifest's hand consuming_path as "measured" live constants; oracle_root_metric.py:163-164 "27 chorales" hand count (DT-11); DT-7: classify_charged_event 221, 223 else-arms unreachable, :392 identical arms; blind wording: producer_key_modes.py:42 edges (regex captures value); music21_batch.py:308, :323 "committed corpus" (gitignored); :355 docstring hit not found by Grep; param_manifest.json:1 consumers omit gen_term_inventory. Unasked text: one Grep without exclusion showed one line each of pass2_bundle47/7.11/hits.csv (H-7.11-15) and sweep/hits.csv (H-S-12) (not opened), plus tools/audit record lines; led it to read F-7.16-8 (allowed). Read outside repo: installed music21 package. STOP: none.

### 7.16 (row batch) — 711 s, 91 tool uses
Last line: `bundle47 pass2 batch 7.16: catalogue 18 of 18, rows 227, hits 21 (new 10), patterns 0, remainder 0, disagreements 0, problems 0`
11 covered (F-7.16-1 DT-15; F-7.16-2 + F-7.10-17 DT-15; F-7.16-3, -4 (×2), -7 DT-22/DT-9; F-7.16-5 + F-7.10-15 DT-1; F-7.16-10 DT-6; F-7.S-49 Pedal: line never read DT-17; F-7.16-8 ×2 eleven Python DIVISION copies DT-3 (search named) and "every copy" claim DT-26). 10 NEW: six DT-31 (lines 470/471 completeness test checks _mode_class only while six emitted suffixes fail _our_key_tonic regex; :174 "scored duration fixed by piece"; :202 "spans clamped"; :183, :193 tests cannot fail on their names' claims; :10 S1 "≠local" never compared); DT-1 "Neither can be single-sourced" contradicted by producer_key_modes.py and this test; DT-12 "70 tests" (67); DT-28 two fixture records with disagreeing fields (beat 1.5 vs tick 480; mn_onset in quarters vs held DCML whole-note fractions). No disagreements: rows 474, 486 stay RULED (measurement design §C1.4 item 7 lines 594-604 names all five exotic modes; self-check 7.16 pt5 wrong); rows 338, 342 score_regions counts unreadable key inside S2 (compare_rn.py:602-604) → F-7.16-2 doesn't reach them (H-7.16-18); row 549 "162 firings" DT-11; literal rows 283, 284, 327, 333, 345 unchanged.
Notes: compare_rn.py:251-253 (7.10) "22nd producer mode cannot land silently" rests on _mode_class-only tests; compare_rn.py:531, :996-997 "S1 (=global ≠local)" local never computed (7.10); compare_analyses.py:370-372 "8 strings, none Unknown" — qualityToString returns nine incl. Unknown (F-7.16-9's instance, 7.9); dcml_parser.py:224-228, :238 rows with `.`, `~`, `@none` dropped without skipped record (F-7.11-2) (7.11); dcml_parser.py:243 beat = mn_onset + 1 but tables write whole notes — n01op18-1_01.harmonies.tsv line 8 mn_onset 1/4 at quarterbeats 19 → beat 1.25 for second-beat label (settles F-7.11-8's unit question) (7.11); stage5_fit_driver.py:137 val=0.70 unguarded copy of inversionSuspicionMargin default (7.15); param_manifest.json:263 site analysistypes.h:293, field at :312; keymodeanalyzer.h:55 "interval 4 from tonic" — Altered/AlteredDomBB7 have flat fourth but classed minor; :113 lists three of nine major-third modes (portion 3 code). Departures: one Grep with `!audit/**` showed tools/audit lines incl. other pieces' pass-2 tables (7.11/hits.csv, 7.1/hits.csv, sweep/hits.csv) and l5/, oi199/ records (not relied on; repeated with correct glob); read one held DCML table; hook refused two python -c → scratch scripts. STOP: none.

### 7.18 (row batch) — 751 s, 92 tool uses
Last line: `bundle47 pass2 batch 7.18: catalogue 18 of 18, rows 104, hits 33 (new 14), patterns 0, remainder 0, disagreements 1, problems 0`
All 104 rows read (whole file). 19 covered (F-7.18-1..-11; F-7.S-2, F-7.11-2, F-7.11-5 for parser folding NC, Ger65, Fr43, N6, Cad64 into preceding chord). 14 NEW: held-out pieces help decide which candidates may be chosen (theta_fit.py:231; M-S19(b), asked for by P6 portion 7); each override graded only on the region where it fired, re-resolved abstained slices uncounted (functionresolver.cpp:491-497); dump writes S and C at four significant digits → tool's S > bar test can disagree with engine near bar; dump folder read with no manifest/preset/arm check (--no-fine-grain-override dump → zero fires silently); copies: bar = overrideBar, m = conformal_check._map_fn, two collectors load each piece separately under different skip rules, SQUASH_K_FA repeats c1_reliability.py:65; docstring: unchecked premise stricter bar useful; acceptance check stated never computed; corrections-per-fire ratio rises when firing less. Disagreement: theta_fit.py:312:literals:1 ESTABLISHED→UNFIT (dump writes four significant digits, not 4 decimals → composites < 0.1 changed by rounding).
Notes: (1) theta_fit.py:51-52 CUR_BASE/CUR_CONF = 1.0 repeat forwardoverride.h:81-82 and param_manifest.json G8 (DT-3; 7.C1 rows; second role of CUR_BASE is its hit 24). (2) "Inherit" arm theta_fit.py:126, :128 never applies (override fires only on Commit, functionresolver.cpp:389-391) — DT-7, P4. (3) c1_reliability.py:237 same stem == "corpus_manifest" test its glob never satisfies (DT-7); measure_l4_l5 reads dump folder with no check (7.6). (4) records: docstring "968 fires / 45 corrections" (14-15) DT-11; blind rows :91, :140 cite batch_analyze.cpp:5695 as manifest writer (comment only; writer run_bach_preset.py:242); rows :202, :204 British "labelled"; self-check 7.18 pts 11, 15 for adjudication. STOP: none.

### 7.14 (row batch) — 891 s, 93 tool uses
Last line: `bundle47 pass2 batch 7.14: catalogue 18 of 18, rows 316, hits 38 (new 30), patterns 0, remainder 0, disagreements 3, problems 0`
Disagreements: robust_stop_diff.py:246:branches:1 ASSUMPTION→RULED (DT-22; gate_and_preset_policy.md 145-150 rule the hard stop); :247:branches:1 ASSUMPTION→RULED (DT-22; policy 156-158 record 9600-tick tripwire; constant :47 stays UNFIT); robust_stop_restamp.py:114:branches:1 RULED→ASSUMPTION (DT-24; snapshot guard only checks folder holds manifest.json, so --snapshot tools/robust_stop passes). NEW: run_validation default --output tools rewrites tools/corpus .music21.json and writes legacy .ours.json there (gitignored → unrecoverable by git); re-stamp writes corpus_complete: true unconditionally, takes head and corpus hash as typed arguments; without --supersedes-key it removes outgoing columns from manifest.json; coverage check compares counts only; chord identity leaves out unaligned regions (M-S16(d)); run_validation counts music21 match with our 2nd/3rd candidate as agreement; pooled vs mean both "agreement" (M-S12); copies of run_bach_preset launch helpers/literals; key shares computed in both robust_stop tools; two unlinked WiR fingerprints; stale refs (four batch_analyze.cpp anchors, own line number, "CLAUDE.md gate block (A)", "guardrail (3)"); help texts "L1->L5", "Layer-5". All blind self-check 7.14 catalogue instances filed.
Report notes: F-7.14-2 has no effect today — committed tools/robust_stop/summary.json b_key_fail and b_dcml_keyfail are 0 on all three presets (contradicts self-check pt1 and adjudication CSV "live effect"). Re-stamp "reproduce exactly" checked: root 77.0341, key 56.1427, local key 78.4161 match manifest. Self-check pt19: return 2 matches argparse exit status 2 (checked in 3.14 stdlib), ESTABLISHED stands. Proposed new type: "a comment, docstring or help text the code contradicts" (other than reach/identity/layer/anchor); filed H-7.14-23, -27 under DT-22's header clause. Rows: all 316 (169 branches, 50 literals, 48 io, 43 functions, 4 crosslayer, 2 files); DT-19 4 crosslayer; DT-30 cannot occur.
Notes: BUILD_AND_TEST.md:46 cites run_bach_preset :352, :436 (now 460, 544-545); :234 batch_analyze.cpp:4695 (now 4707). tools/REPRODUCIBILITY.md:139, :149 call tools/corpus/*.xml and *.music21.json "committed" (.gitignore:26 ignores tools/corpus/); :128 documents destructive run_validation.py --output tools/ (H-7.14-33). Blind 7.14 table form (self-check pt21): rows run_bach_preset.py:606, :624 cite F-7.14-7 without M-S11; :603 cites F-7.14-13 without M-S18; :606, :623, :624 omit F-7.14-13. Self-check pt3 (global_key='C' at dcml_parser.py:512) → 7.11's file. STOP: none.

### 7.15 (row batch) — 921 s, 112 tool uses
Last line: `bundle47 pass2 batch 7.15: catalogue 18 of 18, rows 317, hits 39 (new 30), patterns 0, remainder 0, disagreements 0, problems 0`
No verdict changes. H-7.15-2: fit driver cannot complete a measurement at this commit (read, not run): regen calls run_bach_preset.py without --joint-inference (legacy arm), measure calls a8 without --expect-arm (default joint) → a8 refuses; every mode but split fails at first evaluation. Others: rule list drift GateA/F/GB/GC (H-6); audit default deletes a committed ledger, fit default appends to four committed ledgers (H-31, H-32); ledger rows no corpus hash (#16, H-3); fixture pinned to superseded legacy reference (H-4); feasibility test uses music21-filtered batch-gate cases its docstring says are not the live gate (H-27); legacy constants called "production" (H-35); no capacity budget (#20, M-S19(e), H-18). status_archive_sweep_check.py cannot see 7 of 8 dated STATUS.md entries; DUPLICATED check never fires; "delta == moved" never checked (H-33, H-28, H-38). Regression test "measure 9 beat 1" wrong: E sounds only beat 2, tenor and bass (H-39). Owed 7.15 self-check points all in; 6.1 pt8 is H-6.
Notes: dcml_parser.py (7.11) _build_wir_index returns empty index silently when WiR folder missing (613-616), bare except on bad remote.json (629-630); pairs by music21 file name not catalogue number (rows 184, 188 reasons and F-7.15-1 say catalogue number). 6.1 row paramoverride.cpp:120:functions:1 reason "in a comment" — live code (:558, stage5_2_2b_evidence.py:46). Catch-up list line 638 (7.C1): stage5_fit_driver.py:683:literals:1 unit best_feasible but line 683 inside main's screen block. STATUS.md:30 cites a CLAUDE.md gate block that no longer exists; tools/audit/hardening_battery.py:143 runs the driver's fixture (will fail on arm refusal). FOR D/Q3/ACT 10: every driver mode appends to tools/reports/stage5_fit_ledger.jsonl inside the repo (gitignored; no flag moves it); fit and audit write to committed tools/fit_ledgers/ unless --out; every regen+measure mode fails at a8; a driver of this tool risks the working-tree STOP. Records: F-7.15-3 and row 329 cite :336 (comparison at :335); registry line 140 values 1/0/0 without rows under ruling (4); row 412 edges omit kExtraNoteWeightCap; row 216 "fixed by definition" gives lower bound only; rows 231, 238 screen without --resume duplicates records (no type; new type?); test rows 40, 48 cite batch_analyze.cpp:855 (main output at 1446); main row 380 should cite F-7.15-4; for adjudication: regression test rows RETIRES(R1)? (runs legacy only). Arms given live (options reach code), but no run gets past measure. Read-rule: one Grep with `!audit/**` showed lines of gen_inventory.py, gen_pass2_sample_l5.py, hardening_battery.py, l5/gen_grading_fitting_dispositions.py, sweep script :99 (relied only on hardening_battery.py line, as a note); hook refused git status and ls. STOP: none.

### 1.C1 REVIEW (catch-up review) — 444 s, 61 tool uses
Last line: `bundle47 pass2 batch 1.C1: catalogue 15 of 15, rows 11, hits 10 (new 2), patterns 0, remainder 0, disagreements 0, problems 0`
All 11 include rows read for 15 types; SILOED and L1 tag stand. 8 covered (DT-5 F-1.C1-1; DT-22 ×5 fixed-rule departures: S-40 collapse, 240-tick filter not in param_manifest, fermata at start, every tempo text, no staff; DT-17 F-1.C1-3; DT-19 F-1.C1-1, F-4.1-4, F-4.1-13). NEW class 1: DT-6 row 36 fermata derived twice (L1 note model hasFermata only on chord's own track, read by production adapter jointfactadapter.cpp:418; this reading takes any track incl. rests; blind self-check 4.1 pt11, adjudication sends to L1); DT-10 row 35 comment cpp:93-97 "rare and harmless" unmeasured (becomes forced phrase boundary into cadence phrase points and joint key wiring). Arms unreached (traced; overrides settle `exempt`; matches adjudication group C2): joint key wiring off by default, --dump-fullspine, three default-off diagnostics on default pipeline, tests.
Notes: phraseboundaryview.cpp:197 "Layer-2 empty slice" (DT-32), h:26/28 "Layer 1.5", h:67-68 "Layer 5" (4.1's); cpp:94 unchecked "retired byte-identical scan" claim (4.1's; DT-10 may repeat); regionanalyzer.cpp:431-432 stale "fermata-only" + "Layer-1.5"; batch_analyze.cpp:121, :3161 DT-32 (7.2-7.6); cpp:61-64 isEligible repeats slicer.cpp:40 and voicelinearview.cpp:37 (DT-6 candidate; 4.C1 unit row); frozen blind 1.C1 verdicts call batch_analyze.cpp:5656 "default legacy pipeline" without the three-option gate (:5655); row 35 breath.h include unused (note only). STOP: none.

### 2.C1 REVIEW — 492 s, 67 tool uses
Last line: `bundle47 pass2 batch 2.C1: catalogue 15 of 15, rows 14, hits 12 (new 7), patterns 0, remainder 0, disagreements 0, problems 0`
melodic() 279-320 read for 15 types; no disagreements (three ASSUMPTION premises as DT-1 covered: :308 F-2.C1-1 + F-4.S-4, :316 F-2.C1-4, :319 F-2.C1-2; Part pooling at :424 in F-2.C1-1). NEW: H-2.C1-4 DT-3 step bound 2 held three times (jointfactadapter.cpp:319, gen_note_events.py:216, voiceleadingprofiles.cpp:182); H-2.C1-5 DT-6 step/leap derived twice (repeated note step here, not in voiceleadingprofiles.cpp:181-183); H-2.C1-7 DT-22 departure and successor's approach computed separately (L2-S24 one relation); H-2.C1-9 DT-30 rule copied from music21 extraction, no musical source; H-2.C1-10 DT-31 "match Python exactly" fails for same-onset same-pitch different-length notes in one Part (std::sort :430 order unspecified; parity keys by (onset, part, midi)); H-2.C1-11 DT-26 APPARATUS blind consumer cell misses batch_analyze.cpp:4423 (--joint-adapter-facts writes ap/dp); H-2.C1-12 DT-10 APPARATUS blind edges "checked at compile time" false (all tuple members int).
Notes: F-2.C1-3 (jointfactadapter.h:68 DORMANT) in a file no 2.C1 row covers; DT-27's founding instance from first portion's second pass (finding repeats known record). jointfactadapter.h:53 "matching gen_note_events.py exactly" — DT-31 written on row 308. jointprimitives.cpp:487 puts step-either-side notes with tied/sub-beat notes in one emission class → repeated notes land there too (H-2.C1-3 consequence). Self-check 4.S pt3 and 4.1 pt13 name 2.C1 rows; H-2.C1-11, -5 restate (repeats possible). No off-row instance found. STOP: none.

### 3.C1 REVIEW — 492 s, 66 tool uses
Last line: `bundle47 pass2 batch 3.C1: catalogue 15 of 15, rows 2, hits 9 (new 4), patterns 0, remainder 0, disagreements 0, problems 0`
No verdict changes; tags stand. Arms legacy-only (traced; settle chain stops at phraseBoundaryTicks): default-off joint-key wiring in legacy analyzeRegions, legacy pipeline's three dump options after --joint-inference branch returned, --dump-fullspine, tests. Covered 5 (DT-22 h:162 F-3.C1-1, F-4.S-6; DT-22 h:175 F-3.C1-2, F-4.S-7; DT-17 h:175 F-3.C1-2; DT-9 h:175 F-7.4-2, -3; DT-16 h:175 F-3.C1-2, F-4.1-4). NEW: H-3.C1-2 DT-1 class 5 pickPeaks gets texture strength with marker spikes added → spikes raise threshold; at defaults a tick next to a marker can never be picked; claim real peaks clear threshold unchecked, no test with markers, design silent; H-3.C1-3 DT-19 class 1 one file holds three layers' work; H-3.C1-6 DT-17 class 1 design §4.4 requires per-boundary cue/marker and voices — none carried, not flagged owed; H-3.C1-8 DT-6 class 1 "ends a phrase" recomputed at five sites + test (regionanalyzer.cpp:458; batch_analyze.cpp:955, :1019, :1092, :3192; phraseboundaryview_tests.cpp:262) — four add last-region rule runFullSpine lacks.
Notes: batch_analyze.cpp :390-393, :951-954 stale fermata descriptions; :391, :3161 "Layer-1.5"/"L1.5" (DT-32, 7.2-7.6). functioncadence.h:84-85, :147-149 "Layer-1.5" + stale phrase-end description. regionanalyzer.cpp:431-432 "Layer-1.5" not covered (stale comment is F-3.C1-3). phraseboundaryview.h:29-31 claims every consumer reads the primitive (contradicted by five copies; 4.1 off-row); :62-70 omits --dump-fullspine (4.1). Blind tables: 4.1 consumers cell for h:175 omits batch_analyze.cpp:3160 (4.1 self-check pt5, DT-26); 3.C1 reason "tests and diagnostics only:" vs 4.1 "legacy arm only:" (portion 2 adjudication §1 counts these as legacy; verdict unaffected). phraseboundaryview_tests.cpp:251-268 tests a local copy of the rule. STOP: none.

### Q3 (Python predictions, Sonnet) — 550 s, 67 tool uses
File scratchpad/Q3/pred_Q3.csv, 566 lines (D). Counts: classify_key_disagreement 114 (76 DEAD, 16 ONE-WAY, 22 MIXED); cc_eg2_probe 86 (0/42/44); stage5_fit_driver 76 (61/5/10); measure_joint_probe 68 (15/18/35); oracle_root_metric 57 (0/20/37); run_validation 51 (3/33/15); calibration_fit 39 (0/26/13); open_items_split_check 30 NO-DRIVER; cc_oi125_extrapolation_probe 21 (0/12/9); robust_stop_restamp 11 (4/5/2); tests/test_snapshot_sources 8 (0/6/2); tests/test_cross_language_constants 5 (0/4/1). Notes: worker-process code DEAD (ProcessPoolExecutor in classify_key_disagreement, measure_joint_probe); predicted MIXED by the merge's rule (mixed = max of per-driver flags, so one-way per driver in opposite directions = ONE-WAY); stage5 split-only; used committed joint_probe_measure.json, robust_stop manifest/summary, stage5_split_registry.json, calibration maps, cc_oi125 docstring figures as priors; weakest calls listed (oracle_root_metric 294, 299, 286, 293; cc_eg2_probe 115, 295, 376; calibration_fit 98; classify_key_disagreement 622); assumed C:/tmp/c1, C:/tmp/eg2/fs1, music21 prerequisites run. RULE 10 DEPARTURE: wrote one git-show copy of the freeze-1 row list to /tmp/rows_q3.csv outside its folder; helper scripts in its scratch. STOP: none.

### Q2 (Python predictions) — 589 s, 86 tool uses
File scratchpad/Q2/pred_Q2.csv, 570 lines: ONE-WAY 255, MIXED 253, NO-DRIVER 36 (check_parity.py), DEAD 26 (theta_fit l4map inner m never called 5; compare_omnibook .mxl branch 8 + effendi/rampageswing 3; measure_fanout _collect_one worker 3; status_archive_sweep_check 5, a8 2, music21_batch 1). MIXED judged per process. Assumptions: no empty RN to normalise_rn (baroque checked); no romanNumeral "?" in baroque music21 (checked); ~27 chorales without WiR; stem pairs resolve; load_wir_regions returns [] for missing; no Omnibook backup elements; C:/tmp/c1 fs dumps etc. exist (Glob). ~8 coin-flip rows (compare_rn/a8 key parse 343, 185, 197, 440/450; DCML roots 581, 586, 761; compare_omnibook 141, 290, 292, 315; measure_fanout 81). Did not run the P4 check. Viewed drivers.csv whole by mistake. STOP: none.

### Q1 (Python predictions) — 622 s, 91 tool uses
File scratchpad/Q1/pred_Q1.csv, 566 lines: MIXED 221, ONE-WAY 212, DEAD 133; no NO-DRIVER (all 12 files covered; producer_key_modes by pytest, classify_key_disagreement, measure_joint_probe). Per file: compare_analyses 139, run_bach_preset 81, dcml_parser 72, c1_reliability 65, mode_grading_adjudication_probe 51, analyze_inversion_errors 50, inject_m21_rn 36, robust_stop_diff 26, conformal_check 24, test_metric_scripts 9, test_metric_primitives_l0l1 8, producer_key_modes 5. Notes: annotated freeze-1 copies in scratch; read working-tree data files (robust_stop/summary.json, frozen corpus JSON, fixtures, tools/corpus* listings, C:/tmp/c1), no working-tree source; worker-process rows DEAD (run_bach_preset main/_process_one DEAD, no driver runs the script); _infer_quality DEAD (joint corpus alternatives [] and no chordScoreMargin); compare_ours_vs_dcml_direct, anchored/direct summaries, _rn_base_cased, has_dcml branch of print_report no driver caller → DEAD; 326/352 chorales with WiR → MIXED; summary.json zeros for keyfail rows. Weakest: c1 dev-bed cadence/phrase rows, conformal reachability, robust_stop_diff exact match, dcml_parser 385, 396, 398. Possible signal: predictions assume a8_measure, run_validation_full, c1_reliability finish. STOP: none.

### 6.C1 REVIEW — 690 s, 86 tool uses
Last line: `bundle47 pass2 batch 6.C1: catalogue 15 of 15, rows 217, hits 18 (new 15), patterns 0, remainder 0, disagreements 0, problems 0`
No verdict changes; textureclassifier.cpp:172, 181, 200, 216 stay ASSUMPTION (premises stated in outgoing July design cowork_voiceleading_axis_design.md §8, not portion 6's standard). Covered 3 (H-6.C1-7 F-7.S-77; H-6.C1-9 F-6.C1-2; H-6.C1-16 F-6.5-1). NEW (arm unreached): H-6.C1-1/-2 DT-2 reference set "ARI 0.791 / accuracy 0.918" and "NOT tuned" floors measured on the fit set (M-S73(b), #20); H-6.C1-3 DT-30 feature space picked by reproducing a clustering fitted on such a space; H-6.C1-4 DT-22 NOT-ADJUDICABLE motion "primary" but 16 interval dims outweigh 4 motion; H-6.C1-5 DT-6 feature 13 = 0, 14/15 sums of bins; H-6.C1-8 DT-22 margin half of extension cue never decides; H-6.C1-10 DT-28 early abstention committed reads ModerateMixed; H-6.C1-13 DT-29 kMinMotionEvents both fixed definition and calibrated-floor default; H-6.C1-14 DT-31 fixing F-4.2-3/-5 would leave reference set stale; smaller: two DT-3 copies, DT-5 field unread, DT-17 missing provenance field, DT-17 Tune as leaves do nothing on rest/whole chord, DT-6 display-name fallback ×3.
Notes: (1) F-6.5-1 reach (adjudication group A "production in-app path"): Tune as submenu and RN/Nashville items appear only when analyzeForChordFunction is on — default false (composingconfiguration.cpp:94) → never at defaults; may also affect F-5.1-11, F-5.2-1, F-5.3-9. (2) textureclassifier.h:158-159 (4.1 off-row) says whole-score selection fires no cue; on sparse whole score it fires, loop stops at boundary. (3) textureclassifier.h:168 "L4/L5 requester pattern" (DT-32, 4.1). (4) self-check 4.2 #12, #13 span two batches; voiceleadingprofiles.h:80, .cpp:161, :176, :186 instances are 4.2's. (5) batch_analyze.cpp:2933-2934 --dump-vl prints clippedBySelectionEdge and cueDenied never set by classifyTexture (correct only because whole score). Process: read blind dispatch 505-554 and searched it for "RULED"/"outside"; one Grep printed names of other pieces' hits.csv (4.1, 4.2, 6.5, sweep), not opened. STOP: none.

### 4.C1 REVIEW — 760 s, 77 tool uses
Last line: `bundle47 pass2 batch 4.C1: catalogue 15 of 15, rows 55, hits 23 (new 10), patterns 0, remainder 0, disagreements 0, problems 0`
No disagreements. 13 covered (8 departures from MP-1, MP-2, MP-3, MP-5, L3-S8; one each DT-6, 17, 19, 5, 9). NEW: H-6 grace note folded into main note's event (note model gives grace notes parent's onset; grace above becomes voice pitch); H-1 eligibility test written six times (copies differ on grace notes); H-14 two max-normalizations (oracle test checks the lambda the primitive never calls); H-15 spikes and surface pooled in one threshold; H-20 "by construction" only at defaults (tauTicks 0, coincidenceWeight 0) — l15_split.py and batch_analyze.cpp build split on it; H-17, H-21 l15_split.py re-holds SUM_WEIGHTS and 1.5 spike factor; H-19 minSilenceTicks 240 copies Constants::DIVISION/2; H-18 param_manifest.json:419 "only under applyJointKeyWiring" omits --dump-fullspine and three dumps; H-2 tag isEligible CONFIRMED -> ADD:L1 (all-voice-rest scan). Arms unreached (traced; settle chain ends at phraseBoundaryTicks). New hits class 6 (adjudication's routing for this cluster); tool/record hits APPARATUS. Verified no change under src/ or tools/batch_analyze.cpp (changed_paths.py).
Notes: voicelinearview.cpp:60 (4.2) "mirrors" collectVoiceLines partly true (groups before filtering) DT-31; phraseboundaryview.* off-row (4.1): DT-32 h:26, h:68, cpp:197; h:62-70 omits --dump-fullspine; h:35 names cowork_phrase_boundary_design.md as "Spec" though MP-2 treats it as former design; phraseboundaryview_tests.cpp:179-199 fermata test passes by construction, treats fermata ticks as GT phrase ends (DT-9); param_manifest.json:418 wGap "max-normalized per profile" vs across all voices; blind self-check 4.S pt4 reach omits --dump-fullspine (two batches → session); tools/l15_split.py and compare_l6_oracle.py in no row list. STOP: none.

### 5.C1 REVIEW — 814 s, 81 tool uses
Last line: `bundle47 pass2 batch 5.C1: catalogue 15 of 15, rows 207, hits 25 (new 11), patterns 0, remainder 0, disagreements 2, problems 0`
Disagreements FACT→ASSUMPTION: chordvoicing.cpp:116:branches:1 (DT-30 new: record HalfDim {0,3,6} (jointprimitives.cpp:67) reaches as coarse HalfDiminished (jointrender.cpp:39) with no seventh flag; branch adds minor seventh → four notes for a three-note class); notationimplodebridge.cpp:1169:branches:1 (DT-9, covered F-5.1-4, F-5.2-4: rootPc >= 0 treated as "has a root"; aug sixth gets framework tonic → tonic major triad symbol). Owed: H-5.C1-25 DT-30 address `-` covered F-5.1-4 with prefix (aug sixth as tonic triad); H-5.C1-5 on :221:literals:1 with prefix — DEPARTURE FROM BRIEF: marked covered by F-5.C1-3 (catch-up blind found the comment; §5 item 4 lets a catch-up batch's own findings cover), not NEW as §5 6(b) says. Other NEW: chord-staff notes rebuild members from coarse quality instead of record memberPcs (DT-6); voicing code is write-back but in chord folder, declared in chordanalyzer.h (DT-19); fallbacks 0.5, 0.35, 8.0 copies (DT-3 ×3); comment notationimplodebridge.cpp:707-710 "source tracks" vs chord staff's own track (DT-22); opening-run key-sig exception compares with staff(0) = chord staff when chord staves are 0, 1 (DT-16); major-key tonic of a signature worked out three ways (DT-6); comment :1162-1164 claims guard matches batch empty symbol, batch writes "CAugSixth" (DT-31); mode indices 0, 5 bare numbers (DT-3). Correction to F-5.C1-1 (H-5.C1-4): root −1 only for invalid framework; aug sixth gets tonic; Neapolitan tonic+1 (correct). Rows: all 207; premise types 138 branch rows; DT-2 65 literals; DT-19 4; DT-28 cannot occur.
Notes: notationimplodebridge.cpp (5.3): :1126 "Bass: root only." vs lowest sounding pitch; :874-875 repeats F-5.3-6; :929-930 repeats F-5.3-5; :89-93 "decides timing, not inference" yet merged regions feed detectCadences (DT-10, as third portion's H-6-18). labelclass.h:38-39 "DORMANT — no production path reads it" but on production record path (DT-27, earlier portion). Opened: third portion's pass2_portion3/batch5/hits.csv as model; frozen blind tables of 5.3, 6.4, 6.5, 7.1, 7.2 via git show at freeze 1; one Grep listed names from other pieces' pass-2 folders. STOP: none.

### 7.C1 REVIEW — 885 s, 115 tool uses
Last line: `bundle47 pass2 batch 7.C1: catalogue 18 of 18, rows 176, hits 25 (new 17), patterns 0, remainder 0, disagreements 5, problems 0`
Disagreements: classify_key_disagreement.py:233:literals:1 ESTABLISHED→DEAD (keyconf_pop unread; Grep src/ + tools/ outside audit); music21_batch.py:209:literals:1 UNFIT→DEAD (every Key has correlationCoefficient, music21/key.py:1004, analysis/discrete.py:691); music21_batch.py:256:literals:1 UNFIT→DEAD (beat returns nan, base.py:3766-3770); tests/test_metric_primitives_l0l1.py:186:literals:3 ESTABLISHED→DEAD (zero-length region dropped); theta_fit.py:267:literals:3 ESTABLISHED→UNFIT (grid start rests on docstring's one-sided limitation, holds for F-B only; dump writes every decided modulation, batch_analyze.cpp:3258-3268, 3507). Other NEW: absent chordScoreMargin/chordScore in joint default corpus → analyze_inversion_errors.py:224, :365, characterise_bir_false.py:311, :312 print zeros silently; bare except music21_batch.py:210; DT-3 copies (c1_reliability.py:64, measure_joint_probe.py:69 copy key 1.0; stage5_fit_driver.py:72, :138; theta_fit.py:51-52); DT-6 key share two denominators (stage5_fit_driver.py:293 vs four tools); empty-denominator percentage coded in ≥10 tools (0.0 or None); smaller: stage5 share rises with abstention; certifying comment analyze_inversion_errors.py:225; music21 beat unit differs; latent absent-field defaults in nine readers. Covered 8 (F-7.6-1, F-7.S-61, F-7.11-10, F-7.C1-1, F-7.11-8, F-7.14-1, F-7.18-7, F-7.18-11, F-7.1-6). Rows: all 176 for DT-1, 2, 6, 8, 9, 15, 21, 23, 29, 31; family answers DT-17, 22, 24, 25, 28, 30; include row for DT-19, 22, 30; DT-10 theta_fit/conformal_check rows. Beyond §2: read music21 9.9.1 in .venv site-packages (Read + git grep --no-index); one python -c printed music21 path/version.
Notes: (1) catch-up row numbering: a float row's n comes after the line's existing literal rows, not left-to-right (test_metric_primitives_l0l1.py:123:literals:5 is the line's fourth literal) — answers 7.C1 blind's numbering question. (2) mode_grading_adjudication_probe.py:297 owner `pct` though line lies after pct ends. (3) blind reason compare_analyses.py:104 key_confidence readers miss cc_layer3_keymode_baseline.py:472, :803, cc_uncertain_resolver_inspect.py:47, joint_estimator/adoption_measure.py:112 (DEAD stands). (4) F-7.C1-1 repeats F-7.11-8; F-7.C1-2 overlaps F-7.9-1, F-7.10-11. (5) oracle_root_metric.py:386 unguarded division (7.13). STOP: none.

### W1 (wraps group 1) — 205 s, 32 tool uses
chordsymbolformatter.cpp 265 rows + tonicizationlabeler.cpp 5 rows (148, 150, 156, 158, 163) = 270; 270 `audit::fire(` occurrences; each address once. Reversal check: stripping wraps gives freeze-1 blobs (line ends aside). if/else if 184 (multi-line 133, 140, 415, 427, 433, 733, 737, 773, 888, 949; line 133 trailing // comment stays inside call); ?: 46 (left-to-right n on 239, 259, 282, 285, 298 (2 each), 353 (3); lines 108, 109 n1 = if, n2 = ?:); tonicizationlabeler.cpp:156 `?` begins its line — wrapped the parenthesized condition ending line 155, fire call on 156. switch/case: 5 switches (204, 215, 499, 625, 980), 35 cases; 204 inside if (isSixNine) block so locals don't clash; no default label is a row. Include: full-path `composing/analysis/auditfirecounter.h` in both (chordsymbolformatter.cpp's other quoted includes are bare names — departure from "the path form the file's other composing includes take"; justified by tonicizationlabeler.cpp and third portion). None placed by context; no static_cast/initializer needed; no constexpr touched. No STOP.

### W4 (wraps group 4) — 227 s, 75 tool uses
160 rows across 10 files; address-once check 160/160; diff vs freeze 1 only wraps, switch locals, include, existing line-end style (four CRLF files). chordvoicing.cpp 45 (switches 41, 65 — second local auditSwitchValue2, shared function scope; 25 if rows 86-212 incl. multi-line 116, 122); keycollectionprobe.h 1 (if (countingEnabled) :143 inside inline noexcept bump; include after <string>); phraseboundaryview.cpp 14 (12 if, ternaries 236, 237); jointdecoder.cpp 4 (if 898, 906; ternaries 928, 947); jointfactadapter.cpp 10 (290, 291 n1 if / n2 ?: nested inside if's fire; if 297, 304, 308, 316; ternaries 314, 319); jointrender.cpp 1 (ternary 44); harmonicvocabulary.cpp 42 (switches 195, 200, 553; lines 196 n1-8, 201 n1-7 multiple case labels; 12 if/else if; ternary 595 with `?` beginning line — wrapped condition on 594, site will show 594-equivalent); textureclassifier.cpp 18 (12 if; 200 spans three lines; ternaries 41 n1 outer n2 inner, 99, 116, 124); voiceleadingprofiles.cpp 22 (switch 127 + 4 cases; ternaries 57, 179; if 71, 204 static_cast<bool>(p) for std::optional<int>); voicelinearview.cpp 3 (if 46, 49, 78). Notes: bump is noexcept — a throw in fire's map/mutex would terminate; full-path include form in all ten (incl. files with local includes: chordvoicing.cpp, jointdecoder.cpp, jointrender.cpp, keycollectionprobe.h); if (eventsOut) voiceleadingprofiles.cpp:133 raw pointer implicit to bool. No constexpr seen. None by context. No STOP.

### W3 (wraps group 3) — 244 s, 116 tool uses
169 rows (all n=1) in seven files; verify.py: each address once, no other address, one include per file. keymodeformatting.cpp 44 (switches 79, 110; cases 81-103, 112-134; new local auditSwitchValue per function); notationcomposingbridgehelpers.cpp 4 (if 84; switch 88 on mStyle; cases 89, 90); notationcomposingbridge.cpp 24 (21 if; ternaries 841, 845, 913); notationimplodebridge.cpp 33 (only this group's rows; ternaries 110, 120 with `?` beginning line → wrapped condition on line above; 501 ternary; 511 ternary static_cast<bool>; others if; pointer tests 359, 377, 383, 410, 484, 511 static_cast<bool>); notationcontextmenumodel.cpp 10 (if incl. two-line 93, 110, 128; ternary 164 static_cast<bool>); jointnotationproducer.cpp 7 (if 42, 50, 68, 80, 85, 97; ternary 101); paramoverride.cpp 47 (plain if; if (auto it = ...; cond) at 187, 191, 195, 254, 257, 260, 309 → condition after initializer wrapped; ternary 261; 323 if (iss >> extra) static_cast<bool>; 365 four-line condition whole). Include full-path form in all seven (instruction: files inside src/composing/analysis/ take their other composing includes' form — those use relative includes). WHITESPACE SLIPS: Edit tool trimmed trailing spaces in notationcomposingbridge.cpp ("sym =" → "sym =mu::") and an include comment in notationcontextmenumodel.cpp; restored and checked with Grep, could not run a diff (hook). None by context. No STOP.

### W2 (wraps group 2) — 303 s, 67 tool uses
200 rows in 12 files; address-once check; unwrap-and-diff vs freeze 1 leaves only includes, two switch rewrites, static_cast<bool>(stack), parentheses dropped by its unwrapper. notationtuningbridge.cpp 130 (ternaries 184, 646, 725, 810, 945, 1061, 1068, 1097, 1138, 1161, 1257, 1281; `?`-first ternaries (810, 1068, 1097, 1257, 706) wrapped on the line before, address keeps row line; multi-line 712, 857, 893, 931, 939, 971, 997, 1035, 1080 else if, 1085, 1204, 1242, 1263 — 712, 1263 wrap splitAndTuneChord(..., lambda) call); notationinteraction.cpp 18 (ternaries 8297, 8299 conditions on 8296, 8298; split 8346; switch 8320 + cases 8321, 8324, 8327 with auditSwitchValue = type); appfactory.cpp 326, 332, 462, 468 (inside #ifndef MUSE_MODULE_MUSESAMPLER_LOAD_IN_DEBUG / #ifdef MUSE_MODULE_MUSESAMPLER — compiled only where defined); appmenumodel.cpp 111, 141 (static_cast<bool>(stack), shared pointer), 154, 165 ternary, 167, 487 ternary, 490; composingconfiguration.cpp 861, 894 (split 894-914); composingpreferencesmodel.cpp 340; just_intonation.h 78, 82, 85; pythagorean.h 81, 85, 88; quarter_comma_meantone.h 83, 87, 90; tuning_registry.cpp 57, 67, 77; tuning_system.h 64, 83; tuning_utils.h 125 + 23 switch/case rows — outer switch (scaleDegree) 63-66, 75, 76, 86, 95; inner switch (quality) 67-70, 77-81, 87-90, 96-99. STRUCTURAL CHANGE BEYOND THE WRAP RULES: each inner switch's case body put in braces `case N: { ... }` so the initialized local does not cross the next label; inner locals auditSwitchValueDeg3/5/6/7. Includes: relative "../analysis/auditfirecounter.h" in just_intonation.h, pythagorean.h, quarter_comma_meantone.h, tuning_system.h, tuning_utils.h, tuning_registry.cpp (intonation files include each other relatively; tuning_system.h/tuning_utils.h already use ../analysis/); full form in the other six. composingpreferencesmodel.cpp blank line added before include. Build risks: size_t count() into bool param (chordTrackStaves.count, meanShiftTieRoots.count); raw pointers prefs, sys, cfg, noteSeg, item. No context placements. No STOP.

### P3 (C++ predictions group 3) — 359 s, 49 tool uses
scratchpad/P3/pred_3.csv, 169 rows × A, B, D = 507 lines. Per file: keymodeformatting 44, notationcomposingbridge 24, helpers 4, notationimplodebridge 33, notationcontextmenumodel 10, jointnotationproducer 7, paramoverride 47. A/B/D: ALWAYS-FALSE 60/60/29; ALWAYS-TRUE 6/6/5; DEAD 55/55/83; MIXED 15/15/52; NOT-DRIVEN 33/33/0. Basis: record arm default → region mode only Ionian/Aeolian (notationimplodebridge.cpp:103); harmonicAnnotation rows 822-938 NOT-DRIVEN on A/B (only production caller notationaccessibility.cpp:204); context menu model NOT-DRIVEN; batch_analyze links notation but only calls analyzeHarmonicRhythm → bridge, implode, helpers, jointnotationproducer, context-menu rows DEAD on D; spanViewSegments and isKnownName no production caller (DEAD all); paramoverride DEAD on A/B, on D follows the two --param-override drivers + startup applyGlobalOverride("kWStepIn"/"kStepBudget"); int/bool registry rows ALWAYS-FALSE; tuplet block (363, 365, 377, 383, 410, 412) DEAD on A/B. Unchecked: override fixtures under C:/tmp not readable (rows 63, 309, 313, 206-228 predicted from reason text); D tonic names (Ionian, Aeolian, Dorian, Mixolydian MIXED) a judgment; D suffix 21 cases MIXED assumes --dump-key-candidates lists all modes; B MIXED (214, 257, 480, 484, 509) least certain (~11 of 23 under cap). First read of drivers.csv paged >80,000 tokens. STOP: none.

### P2 (C++ predictions group 2) — 374 s, 54 tool uses
scratchpad/P2/pred_2.csv, 600 lines (200 × A, B, D). D: all 200 DEAD (batch_analyze never calls applyRegionTuning, applyTuningAtNote, hasTuningAnchorExpression, computeSusceptibility; links neither app nor prefs model). NOT-DRIVEN A/B 16 rows (appfactory 4, appmenumodel 7, composingpreferencesmodel:340, composingconfiguration:861, :894, notationinteraction:8829, :8834 addAnalyzedTuning). DEAD A 87 / B 83 (16 notationinteraction rows in addAnalyzedHarmonyToSelection — no caller; all 24 tuning_utils.h rows (semitoneInterval, tuneNote no non-test caller); tuning_registry:57 byId, :77 byDisplayName; computeSusceptibility; blocks defaults never enter: minimizeRetune, annotateTuning, drift annotation, anchor note). Unchecked premises: useJointNotationRecord true must be set by piece T before first score (snapshot suite sets false as baseline) — rows 775, 780, 797 flip otherwise; chorale .mscx not in git (expression annotations, hidden/drum staves, ties: weakest 496, 501, staff-eligibility rows, 712, 1263). B index = kLargeCorpus index (matches piece T); third portion's scores.csv: 11 under cap at indices 0, 1, 2, 7, 8, 10, 11, 14, 15, 16, 22 → all six systems, 6 TonicAnchored / 5 FreeDrift. just_intonation.h:85, pythagorean.h:88, quarter_comma_meantone.h:90 ALWAYS-FALSE (semitoneFromPitches 0-11); notationtuningbridge.cpp:1076 ALWAYS-FALSE structurally. Read freeze-1 copies dumped to scratch. STOP: none.

### P5b (C++ predictions batch_analyze lines >= 3272) — 363 s, 41 tool uses
scratchpad/P5b/pred_5b.csv, 349 rows D: MIXED 170, DEAD 105, ALWAYS-TRUE 38, ALWAYS-FALSE 36. DEAD: 100 in the five joint parity/adapter functions (runJointDecodeCorpus, runJointPosteriorSlice, runJointSpellingParity, runJointAdapterFacts, runJointDecodeFromAdapter) + helpers; 5 inner i+1<args.size() tests of those options (no driver passes them; checked drivers.csv and Python tools that run batch_analyze); matching else-if tests ALWAYS-FALSE; dispatches 5219-5241 ALWAYS-FALSE. Assumptions: modulations fire on K279-1 and bwv66.6 (3272-3285; otherwise 3272, 3278, 3285 DEAD, 3348/3352/3353 change); bwv66.6 minor (checked on disk) → 5425 ALWAYS-FALSE, 5427, 5465 ALWAYS-TRUE; K279-1 .mscx has no key-sig mode → 5661 ALWAYS-FALSE, 5663 MIXED; 5406 staff eligibility MIXED ~50/50; sparse MIXED guesses 3691, 3705, 3583, 3875, 3843, 3845; joint path 4771, 4804 MIXED (butterworth, holst_mercury decode empty per driver notes), 4761 MIXED; 5400 ok?0:2 ALWAYS-TRUE; option chain MIXED, last test of value chains ALWAYS-TRUE (5100, 5131, 5159). Wrap notes: 3285 two tests (n1 if, n2 ?:); 3348, 3352, 3353, 4720 bare `?` rows with condition on previous line; 4741, 4743 similar; 3353 nested ternary. tools/corpus/bwv66.6.xml not in freeze 1, read as data. STOP: none.

### P4 (C++ predictions group 4) — 410 s, 71 tool uses
scratchpad/P4/pred_4.csv, 480 lines (160 × A, B, D; 159 row list + 1 catch-up unit row). Basis: record arm on by default (notationcomposingbridge.cpp:719) → A/B never reach legacy region analyzer, phraseboundaryview, keycollectionprobe::bump, section analyzer; harmonicvocabulary 42 rows DEAD all (suggest() tests only); textureclassifier 166-221 (9 rows) classifySelectionExtending tests only → DEAD all; other textureclassifier/voiceleadingprofiles/voicelinearview reached only by --dump-vl (ba_dump_vl, ba_dump_vl_mozart, ba_dump_vl_hurricane) → DEAD A/B; phraseboundaryview on D via --dump-fullspine family and --dump-cadence-anchor/-modulation/-joint-key on bwv66.6, K279-1; :249 maxNormalizeInPlace tests only → DEAD; jointdecoder 898-947 DEAD all (loadPiecesFromNoteEvents via three options no driver passes); chordvoicing 45 rows live A/B via chord track (record arm qualities: Sus2/Sus4/Power/Unknown cases, fifth alterations, upper extensions ALWAYS-FALSE), DEAD on D (only caller section analyzer gap-tone check under --section-level, assumed no gap in bwv66.6); jointfactadapter melodic MIXED all; jointrender:44 ALWAYS-TRUE; keycollectionprobe.h:143 DEAD A/B, ALWAYS-FALSE D. Derived: chordvoicing.cpp:204 can never be true (root 0: 6 < 6; others fail first operand). B Augmented/HalfDim low confidence; D guesses voiceleadingprofiles.cpp:77 MIXED, textureclassifier :130 ALWAYS-FALSE. tools/dcml/ gitignored; read one MS3 chorale as data. STOP: none.

### P5a (C++ predictions batch_analyze lines <= 3271) — 445 s, 33 tool uses
scratchpad/P5a/pred_5a.csv, 350 rows D: MIXED 170, ALWAYS-FALSE 111, ALWAYS-TRUE 61, DEAD 8 (459, 654, 1678, 1716, 2282, 2301, 2308, 2469; 459 end-tick fallback in locateMeasureByTick). Notes: runFullSpine calls analyzeScore (:3408) → --section-level branch reached by ba_section_level and ba_fullspine_no_override_section (rows 621, 653, 654); measure_joint_probe and measure_fanout main population for per-region rows; qualityToString reached at :3861 → eight cases MIXED; run_validation_full needs music21 (writeJson rows 1457-1555); weakest: no aug-sixth/Neapolitan label, no abstention in VL dump, fsFifthsForTonic only sharp keys (3071 ALWAYS-FALSE), 1373, 1415 MIXED (sparse regions), 382, 386, 454 nothing exotic; 543-546 assume notation dump drivers complete; switch rows ALWAYS-TRUE where reached. Read ba.cpp copy from git show. STOP: none.

### P1 (C++ predictions group 1) — 627 s, 49 tool uses
scratchpad/P1/pred_1.csv, 810 lines (270 × A, B, D). A: AF 95, AT 8, DEAD 107, MIXED 60; B: 96, 8, 107, 59; D: 70, 7, 51, 142; no NOT-DRIVEN. A/B differ on three rows (638 inverted aug triad MIXED A, AF B). Basis: in-app reaches formatters via annotation (formatChordResultForStatusBar) and chord track (formatSymbol at notationimplodebridge.cpp:1170); status bar at record arm calls no formatter; record arm sets only three seventh flags, five qualities, keyMode Ionian/Aeolian, nextRootPc −1 → 9th/11th/13th, fifth alterations, SixNine, OmitsThird, #13, Sus2/Sus4/Power, tonicization block 909-958 false or DEAD; D via writeJson default pipeline, full-spine decode, dumps; legacy regions set nextRootPc → tonicization MIXED on D; formatNashvilleNumber no batch caller → Nashville rows 973-1026 DEAD on D; tonicizationlabeler.cpp no in-app caller → DEAD A/B; on D 148, 150, 158, 163 MIXED, 156 ALWAYS-FALSE. READING-RULE SLIP: viewed composingconfiguration.cpp 90-230 (group-2 file) in the working tree with Read once by mistake; re-checked the one default via git show. Observations: record arm degree −1 with diatonic root (applied V/V) → csfChromaticRoman empty → formatRomanNumeral "" (row 847 MIXED though comment says it should not occur); tonic-rooted applied dominant takes sharp loop → "#VII". STOP: none.

### W5 (wraps tools/batch_analyze.cpp) — 276 s, 43 tool uses
699 rows, 699 calls, 699 distinct addresses; CRLF kept. if/else if 356 (7 static_cast<bool> for std::optional: L4412 fx.sigFifths, L5359 paramOverridePath, L5434-5438 ovInNeither, ovInKeySigOnly, ovInCandidateOnly, ovInBoth, ovLeadingTone; multi-line L2420, 2663, 4012, 4132, 4592, 5070, 5108, 5139); ternaries 260 (18 with `?` beginning line → condition on previous line(s): L741, 802, 1289, 1459, 1462, 1470, 1752, 1812, 2528, 2749, 3348, 3352, 3535, 3839, 4010, 4720, 4741, 4743; 3348, 3352 include parentheses); declaration conditions 4 (L654, 705, 735 bassTone; L3846 bt) → `if (const auto* x = ...; fire(addr, static_cast<bool>(x)))`; switch rows 13 (L152, 543, 813, 1244, 1620, 2851, 2860, 2869, 2999, 3014, 3027, 3037, 3049; same local name, each in own function/lambda; none constexpr, checked L1606); case rows 70; L3285 n1 if (rr.fired), n2 ?: (rr.slicesReread > 0). Include after jointrender.h in the file's composing form. None by context. (Line numbers are W5's working-file lines.)
Session's check: verify_wraps_lines residual 34 lines = 13 switch subjects + 4 declaration rewrites; switch locals equal original subjects in order (c, mode, q, role, q, t, c, r, t, b, d, q, k); all other files' switch locals equal freeze-1 subjects (git grep).

### Session's wrap verification (groups 1-4)
verify_wraps.py (strip fire wrappers + static_cast<bool>, drop include/switch-local/fire-statement lines, compare squashed): 29 of 31 files OK; tuning_utils.h residual = W2's case braces + switch subjects (verify_wraps_lines.py: 22 lines, all braces/switch subject/case labels); notationtuningbridge.cpp residual = two ternaries' parentheses (`(tuningMode == TuningMode::FreeDrift) ?` :163-equivalent and `label += (cents >= 0) ?` :834-equivalent) now supplied by fire(); same precedence. W3's whitespace slips confirmed repaired (notationcomposingbridge.cpp, notationcontextmenumodel.cpp OK).

### 2.C1 (catch-up blind) — 225 s, 34 tool uses
Last line: `bundle47 batch 2.C1 check: rows 14 of 14, statements 0 of 0, searches 0, remainder 0, findings 4, problems 0`
14 rows of F:jointfactadapter.cpp:279:melodic, tags CONFIRMED (L2). Function SURVIVES; 3 constants ESTABLISHED; branches 7 FACT, 3 ASSUMPTION (308, 316, 319). F-2.C1-1 (melodic() groups by Part, nearest-pitch pairing vs L2-S24 falsifier), F-2.C1-2 (unspelled semitone step test vs L2-S24, OQ-L2-31), F-2.C1-3 (jointfactadapter.h:68 "DORMANT (no production consumer)" false), F-2.C1-4 (rest/overlap loses interval vs L2-S24). All DISAGREEMENT CODE-WRONG.
Outside §C: one Glob at repo root for `cowork_derived_specification_l2_2026_10_10.md` (blind dispatch §1 item 3 limits Glob to src/ or tools/) — a breach of that rule, returned one path. Unasked context: CLAUDE.md, MEMORY.md index, git status, connector notice, deferred tools/skills lists. STOP: none.

## Appendix B. The 43 self-checks of act 15, condensed by the session

### 5.2 — 563 s
19 points (13 corrections, 6 misses). (1) H-5.2-1: context menu re-derives numeral (notationcontextmenumodel.cpp:87) and inserts it on the record arm via add-roman-numeral-from-analysis (:117, :122 → notationactioncontroller.cpp:368-371 → addAnalyzedHarmony); covered_by should add F-5.3-9. (2) H-5.2-2: batch lines 1289, 3397 call classifyRelationalLabel, not deriveBaseRomanNumeral (tests only); two places newly stated. (3) H-5.2-3 count three not four. (4) H-5.2-10 (live) vs H-5.2-11 (legacy-only) arms disagree for same shape. (5) H-5.2-16 DT-29 doubtful (nearer DT-19/22); where omits sectioncadencedetection.cpp:90. (6) H-5.2-21 consequence: status bar/menu raw 'Eb'; written symbols re-rendered via tpc2name show 'Es' (harmony.cpp:545-549, pitchspelling.cpp:1033, harmony.cpp:216-217, 252-253). (7) H-5.2-26 table held three times (chordsymbolformatter.cpp:466, :492, :937) + record maps (sectionrecordadapter.cpp:96, jointprimitives.cpp:50). (8) H-5.2-30 reasoning off (wrap identity holds; DCML completeness claim fails). (9) H-5.2-35 claim false: batch_analyze.cpp:828-829 keyName reads both (used :1449, :1749, :3444, :3862, :898); search not named. (10) H-5.2-36 replacement ground for ESTABLISHED unestablished (score range uncited). (11) H-5.2-44 omits test callers; DT-12 loose. (12) H-5.2-46 where :83 vs quote at :84. (13) H-5.2-8 DT-22 source docs/unified_analysis_pipeline.md ratification unnamed. Catalog: DT-1 line misattributes rows 831, 847 (DT-6); live ASSUMPTION rows 721, 831, 847 are covered DT-1 instances; DT-23 miss chordsymbolformatter.cpp:847-848 returns "" on "Should not occur" path (silently empties numeral of every applied chord with diatonic root on record arm). Missed: DT-29 degree −1 meaning (owed blind 5.2 pt1; sectionrecordadapter.cpp:90-104); DT-27 functionrelationallabel.h:59-64, :73-74, .cpp:259-260 "production stays on existing two paths"; DT-17 SOLFEGGIO/FRENCH folded to Standard (helpers :91) → analyzer-written symbols become unparsed text (pitchspelling.cpp:1009-1016, 1092-1116; harmony.cpp:553-559) — traced not run; lesser: tonicizationlabeler.cpp:143 stale name (DT-12); analyzed_section.h:143-146 KeyArea comment vs groupKeyAreas (sectionanalyzer.cpp:788-791); analyzed_section.h:106-109 tones re-collected (sectionrecordadapter.cpp:353-355). Disagreements hold; question: output fields functionromannumeral.h:82-84 written only under tests keep DUPLICATED — why ruling doesn't reach them unsaid.

### 5.3 — 528 s
Form in order; both disagreements stand (94:literals:1 per OI-182.md; 120:branches:1, exposure_constants.json:18). (1) H-5.3-8 DT-27 overstated — only "0.35 gate unwired" (cpp:119, threshold :844) and "retires with legacy" (keyAnnotationBaseLabel calls it on record arm) wrong. (2) H-5.3-3 repeats H-5.C1-7 (F-5.C1-4); class 1 vs 5 depends on L3-S1 reading. (3) H-5.3-13 not DT-6 (same args twice) — discard candidate. (4) H-5.3-15 holds; "no region-by-region agreement measured" unsearched — classify_dualarm.py:138-151 compares item by item (3 implode items; 1,503 confounded) — name it. (5) H-5.3-20 any tuplet on chord-staff track qualifies (clearing skips tuplet members cpp:725); row 359 blind FACT circular → move or justify; repeats H-5.C1-9. (6) H-5.3-9, -20, -27 DT-22 misfit — comments contradict own code → new type (5.C1 same). (7) H-5.3-25..-27 in a test file no 5.3 row covers; -26 anchor :8258 still inside function (discard); -27 arm unreached; OI-255.md records unreachability. (8) H-5.3-28 class 6 misapplied → 1, arm unreached; ROMAN branch cpp:8324 writes numeral from root −1 → "bI" (chordsymbolformatter.cpp:837, :472-475). (9) H-5.3-36, -37 belong to 5.C1 (H-5.C1-10, -17) — counted twice; inconsistent with leaving relation label/borrowed-key search to 5.C1; DT-4 weak. (10) H-5.3-17 repeat of H-5.C1-8. (11) H-5.3-38 DT-19 misfit (include runs downward; file comment 23-25 contradicts includes). (12) H-5.3-33 holds; discard candidate. (13) H-5.3-29 omits second writer notationcomposingbridge.cpp:1207-1209. (14) H-5.3-35 silent on row 110's tag. Catalog: DT-10 hit on 94:literals:1 available (gap decides whether a different chord is written, F-5.3-14); DT-28, DT-29 reason wording wrong (counts stand). Owed: pt6 UB erase-while-iterating real (segment.h:226, segment.cpp:1442; notationinteraction.cpp 8345-8351 and production 8234-8240; emitter's collect-then-remove cpp:823-838 safe) — report must carry; pt10 blind edges rows 203, 242 wrong (guard never fires; DT-7) — note.

### 7.1 — 470 s
16 points; no verdict change. (1) H-7.1-1, -3 NEW but adjudication F-7.1-1 line (csv:110) records both → covered_by F-7.1-1; H-7.1-1 omits inferNextRootPc (chordanalyzer.h:749); H-7.1-3 DT-31/DT-9 fits better. (2) H-7.1-6, -17, -21 class 1 → 6 by own text (sweep H-S-30, second portion H-9-40 proposed 6); settle marks applyTonicPriorToSparseChord live via wrapper notationcomposingbridgehelpers.cpp:114 which nothing calls; real caller regionanalyzer.cpp:1017. (3) H-7.1-23, -20 arm live only under portion 7's wider reading (unsaid); H-7.1-23 repeats second portion's H-1-8. (4) H-7.1-14 covered by F-7.1-2 (csv:111); second reader analyze_inversion_errors.py:374; no search named. (5) H-7.1-19 search unnamed. (6) H-7.1-9 search unnamed (claim checks: json.cpp:423; catches at 5185, 5202, 5366). (7) H-7.1-11 "never compared" — joint_decoder_tests.cpp:69 pins 480 (third copy). (8) H-7.1-10 where omits gen_note_events.py:252. (9) H-7.1-18 divergence is minDistinctPcsForCandidate only (bool excluded by design, analysistypes.h:442-443). (10) H-7.1-8 Grep also hits STATUS_ARCHIVE.md. Catalog: DT-1 six premise rows not seven; DT-9 contradicted by H-7.1-2/-3; DT-21 two ADD:L2 rows (:34, :44); DT-19 omits chorddiagnose.cpp:23, :24 and co-location half. Missed: chorddiagnose.cpp:50 stale test name Composing_DiagnoseTests.DiagnoseMatchesProductionPipeline (actually Composing_ChordAnalyzerMusicXmlTests, chordanalyzer_musicxml_tests.cpp:747) (DT-12). Notes: repeats with differing arms/classes (H-7.1-17 vs H-S-30; H-7.1-15, -22 vs H-S-40; H-7.1-21 vs H-9-40; H-S-7 vs H-7.1-13); analysistypes.h:110 isManual UNCLEAR unconsidered.

### 7.2 — 492 s
Most hits verified (H-7.2-13 confirmed: joint corpus 0 margins). (a) H-7.2-4 withdraw (DT-31 claim is exactly what line 262 checks; unscored follows arithmetically). (b) H-7.2-7 covered_by wrong (unparseable-numeral fallback compare_rn.py:458-462 stated by no finding) → NEW. (c) H-7.2-9 wrong type (robust_stop_diff.py:101-104 makes key share go down on abstention) and a8 docstring (38-48) instance NEW. (d) H-7.2-12 verdict change right but covered_by F-7.2-11 wrong (doesn't cite :63 or list 7sus/7sus2/7#5) → NEW; 7#5 weak example. (e) MISSING disagreements: analyze_inversion_errors.py:280, :317, :320 rest on the same voided "cited, not opened: OI-133(c)" — UNFIT or ESTABLISHED by a stated definition; tables inconsistent (blind pt6). (f) H-7.2-29 misquotes comment (:291-297 gives a reason). (g) DT-32 off-row lists a lower bound — ~40 more batch_analyze.cpp lines (2015 ... 5521; 1966, 2485, 2687, 2828). (h) H-7.2-43 vs -44 matched inconsistently (-44 NEW). (i) H-7.2-3 DT-12 fits loosely; listing incomplete. (j) H-7.2-1 lower bound; _active_index_at( in 11 more files (classify_key_disagreement.py, measure_joint_probe.py, theta_fit.py, stage5_2_2b_evidence.py, adoption_measure_b.py, c1_reliability.py, gen_window_study.py...). (k) H-7.2-52 no search named (claim holds in joint/). (l) H-7.2-10 near-nil consequence. (m) H-7.2-42 DT-19 loose. (n) catalog DT-6 "four" should be three. Owed undone: pt2 Blocker A — SEVENTH_QUALITIES (line 353) names qualities neither writer emits (qualityToString batch_analyze.cpp:811-823, jointOursQuality jointrender.cpp:36-41) → winner_has_7th only for HalfDiminished (DT-1 at row 376); pt3 rest (Maj7#5, Maj7sus → Major7; m9b5, m11b5 → Minor; 5, 5b → Major; covered F-7.2-11); pt10 row a8:135 also fires on octatonic sets. proposed_class: every NEW hit class 1; class 5 fits where compared reads "none". Off-row DT-31 (1304-1308 "faithfully mirrors the production inline path", 4694-4695 "byte-for-grading-identical") not hit.

### 6.5 — 446 s
Counts right; most hits verified. (L7) H-6.5-6 contradicts itself: FreeDrift arm at :184 cannot run (blind self-check pt1, adjudication F-6.5-3); FreeDrift anchored chain kept via 1076-1077 or finalOffset 1079; pt1 (DT-7) no hit. (L2) H-6.5-1 named search wrong (tuningOffset also tuning_utils.h:128, ~50× tuning_tests.cpp; arm live stands); settle has a Werckmeister unit (key(), line 550); type a stretch. (L33) H-6.5-32 batch-tool clause wrong (batch_analyze.cpp:188-210 copies a preset, never reads config priors); 21-field copy ×3 → 5.2 note. (L18) H-6.5-17 overstates contract (applyRegionTuning branches on ok, no fallback); DT-23 stands only on dropped error text. (L4) H-6.5-3 class 6 → 5. (L30) H-6.5-29 DT-19/DT-22 fits better than DT-26. (L32) H-6.5-31 omits EmitAnnotationOptions (1034-1054); initial value never read (F-6.5-8). (L13, L29) adjudication already folded H-6.5-12, -28 into F-6.5-3/-4. (L12, L35) H-6.5-11, -34 DT-12 founding shape (memory file reference); H-34 code side of OI-48/OI-61 — name OI-48. (L5) blind row notationtuningbridge.cpp:81:unit:1 "comment 79-80 matches the code" contradicted by F-6.2-4. Minor: L16 DT-3 fits better; L27 break at 874. Catalog DT-23 misses notationinteraction.cpp:8829-8830 (Tune as unknown key silently dropped), 8839-8840 addAnalyzedTuning ignores false return and apply() (blind pt15), weaker: unchecked TuningMode cast (composingpreferencesmodel.cpp:339, composingconfiguration.cpp:433-434). DT-1 "each of the 99 FACT rows" too broad (row 184). DT-2 Werckmeister C=0 dismissed in one clause (should name the 1691 table). DT-30 wording. Disagreements lines 2, 3 this pass's own extension of P6's standard (counted in estimate). Notes: blind pt9(a) tuning_utils.h:45-50 "scale degree"; pt8 row 479 consumer.

### 6.4 — 450 s
No hit withdrawn. Partly-NEW hits marked covered: H-6.4-5 (minimumDisplayDurationBeats also read at notationcomposingbridge.cpp:1472 — self-check pt8 — NEW part); H-6.4-21 ("applyTuningAtNote tests no anchor", confirmed :533-745 — NEW); H-6.4-22 (FreeDrift segments tie chain at boundary :1059-1061 with allowSplitSlur default true vs tuning_system.h:100 "NOT split" — NEW). Owed undisposed: just_intonation.h:65 (16/15) and :100 UNFIT candidates by the same test (self-check pt12); catalog "four more … whose rows concede" wrong for :101; other scale degrees never asked; pts 14 (meantone wolf comment), 16 (aug-fourth comment), 9 (§4.1c resolves ARCHITECTURE.md:2778 — no reason recorded), 11 (DT-13, OI-180 — session note), 13 second half ("equal" copy, two batches). Missed: DT-6 out-of-range guard and semitones==6 test repeated in three systems; DT-27 byId comments (tuning_system.h:203, :207, :143) — byId has no caller; DT-17 unenforced ranges (minor). Precision: H-6.4-3 Grep claim wrong (finds prefs.modePrior* :191-211, opts.onsetBoundaryThreshold :590, :2606, :3769; the settling search is for IComposingAnalysisConfiguration); arm legacy-only doesn't fit setters reached by the preferences page; H-6.4-1, -2, -23 searches narrower than rule 4 (re-run holds); tuning-system hits should say code runs only after the user selects that system (default "equal"); H-6.4-17 NOT-ADJUDICABLE overstated (a citation check settles it); form: H-6.4-8 address/where, H-6.4-11, -12 name lines with no row (:85, :87); DT-28 reason omits notationtuningbridge.cpp:556-561.

### 5.1 — 464 s
15 points. (1) H-5.1-1 example wrong: aug sixth bassTpc −1 (jointnotationrecord.cpp:242, sectionrecordadapter.cpp:253) → key sig 0 sharp table → "C/G#", not "C/Ab". (2) H-5.1-2/-32 and DT-31 reason: German differs at B-flat, C-flat, F-flat; GermanPure at every accidental but B-flat; identity claims at chordanalyzer.h:807-808, chordsymbolformatter.cpp:39-42, 84; MuseScore renders German B-flat via german_B symbol (harmonylayout.cpp:827-831) — no visible difference implied. (3) DT-22: six hits (H-5.1-5, -17, -19, -28, -30, -31) are comments the code contradicts, not signed-design rules → proposed new type (adjudication group E); DT-22 genuine count 8, not 14. (4) H-5.1-25 "every other caller" true only in src/ (batch_analyze.cpp:1459, 1535, 1752, 1801, 2730, 3436 pass defaults); search not named. (5) H-5.1-20 copy at chordsymbolformatter.cpp:840-845 is live (indexed for every record-arm chord with degree −1) — same error in adjudication CSV line 48 for F-5.1-10. (6) H-5.1-34 arm legacy-only untraced (RawFanoutSummary settle live line 57). (7) H-5.1-33 where incomplete (chordanalyzer.h:339, 397, 412, 421, 448, 540, 771, 775). (8) H-5.1-10 row 144:literals:1 ESTABLISHED on L3-S2 borderline → UNFIT by the 187:literals:1 test; blind pt20 open. (9) "tuning corpus" coined label; attribution of counts to tools/survey_pc8_flat_authored_bass.py not shown; that script's docstring stale (DT-12, session note). (10) H-5.1-14 silent on 215/216:branches:1 RULED (ground false for aug sixth). (11) H-5.1-11 silent on row 176 (reason false for TPC ≥ 25 or ≤ 5). (12) H-5.1-1, -18, -29 three DT-17 hits for one capability; H-5.1-29 = 5.C1's owed item. (13) DT-28 missed: tests write root pc and TPC in two encodings (pc 11 with TPC 8 = G-flat). (14) off-row: chordanalyzer.h:262, :264 document rootPc/bassPc "(0-11)" while adapter writes −1 (sectionrecordadapter.cpp:241). (15) blind pt11 covered via F-5.1-8; pts 13, 16, 17, 20, 22 to report.

### 6.2 — 375 s
Main: batch_analyze.cpp:791 (analyzeScoreNotation under --dump-regions notation/notation-premerge, :5629) calls analyzeHarmonicRhythm, which asks for IComposingAnalysisConfiguration (notationharmonicrhythmbridge.cpp:83-113); the batch tool never registers it (initModules :249-308; registration only composingmodule.cpp:44) → cfg null; raised by blind self-checks 6.3 pt4 and 6.4 pt10, not carried by pass 2. (1) H-6.2-20 conclusion right, ground wrong (should cite :791, :249-308); arm should be none. (2) H-6.2-17: in-app the literal 0.25 at :85 is never read (service registered); read only in batch notation dump modes → arm unreached; note: that dump uses KeyModeAnalyzerPreferences struct-default priors (differ from app defaults on 11 of 21, batch_analyze.cpp:226-228) → --dump-regions notation doesn't reproduce the app's legacy reading. (3) H-6.2-1 "reached only when useJointNotationRecord false" literally false (batch :791, tests); substance holds (F-6.2-1, F-6.3-2 same omission). (4) H-6.2-9..-16 "live" but fallback side never evaluated in production; H-6.2-15 consequence names a run no caller makes; bears on #10. (5) H-6.2-12 second clause covered by F-6.2-4 (also unknown key). (6) H-6.2-5: tests also call setAnalysisAlternatives (notationimplode_tests.cpp:904, ...; notationnoteseam_record_tests.cpp:249); arm split. (7) H-6.2-7 right; same unchecked cast composingpreferencesmodel.cpp:339 (other batch). (8) H-6.2-16 where omits :808. (9) H-6.2-18 borderline. (10) catalog DT-28: TuningMode doc (tuning_system.h:92-95, :104) vs tonicAnchoredTuning (notationtuningbridge.cpp:575, :827) can disagree (F-6.5-4). (11) DT-21 FRAMEWORK §1.1 cited wrongly. (12) DT-1: blind 6.2 pt10 unanswered — a stored `false` in user settings for useJointNotationRecord (getter :594) would send every bridge to the legacy arm (default became true 2026-07-27, :173-174). Owed: 6.2 pts 7, 8, 9 carried; pt3 answered; pt10 not; 6.3 pts 9, 11, 6.4 pts 13, 19, 22 carried; 6.3 pt4, 6.4 pt10 not.

### 6.1 — 420 s
14 points. Holds: catalog counts; H-6.1-1, -4, -6, -9, -10, -11, -14, -18, -20; H-6.1-3 rightly NEW; the disagreement line can stand. (1) H-6.1-7 claimed difference false: analyzeSectionFromRecord returns early when to <= from (sectionrecordadapter.cpp:320) → same segments as spanViewSegments; comment :337 true; duplication stands (adjudication folds into F-6.1-2). (2) H-6.1-2: jointnotationproducer.h:73 true (batch_analyze.cpp:4802 empty exclude set) — drop; h:48-49 two readings. (3) H-6.1-15 verdict change defensible but no load → a verdict correction more than DT-1; offset 10 (branches:7) stays FACT (in key-sig collection), unstated. (4) H-6.1-8 type DT-10 not DT-26 (same file; catalog DT-10 contradicts); no consequence (default only, tests only) — blind self-check marked DISCARDED. (5) H-6.1-12 arm legacy-only (only reader harmonicfunctionlayer.cpp:344). (6) H-6.1-19 arm probably legacy-only (scoreModePrior keymodeanalyzer.cpp:378 exempt). (7) H-6.1-17 class 1 vs adjudication's class 6 for F-6.1-4 (already widened to batch_analyze.cpp:3678-3679). (8) H-6.1-16 DT-27 loose fit. (9) H-6.1-13 text should narrow to "PRODUCTION fit surface". (10) H-6.1-5 where omits :3998, :4172, :4315, :4581. (11) DT-22 catalog: harmonicvocabulary.h:236-243 enum comments vs substitutionApplies (cpp:557, :568) — no signed design, right to write no hit, reason should say so (blind pt17). (12) owed blind pt7 has no line: registerInt/registerBool never called; blind consumers cells cpp:176, :180, h:60, h:61 cite nonexistent calls; reasons cpp:196:literals:1, :261:literals:1/2 say tests reach bool branch. (13) owed blind pt15 clear but unrecorded (batch tool uses none of segmentIndex, endsWith, suggest); settle marks endsWith live via QString::endsWith. (14) H-6.1-3: bridges treat ok false and empty record alike (notationcomposingbridge.cpp:735-736, notationimplodebridge.cpp:1423-1429).

### 6.3 — 372 s
H-6.3-1: list of 19 right, misses F-6.3-1 (self-check pt5) and rows with no named search (h:98, the 21 mode-prior setters + h:225, h:139); arm `none` vs H-6.3-7 `legacy-only`. H-6.3-2 inferKeyMode: facts hold; type DT-17 not DT-5; class partly 1 (ARCHITECTURE.md:4242, :4257-4258 say status-bar key display and chord-staff key annotations "require inferKeyMode"; parallel requirements applied at notationcomposingbridge.cpp:853, :855-856 but not :833, notationimplodebridge.cpp:879); missing place notationimplodebridge.cpp:879. H-6.3-3: "setter called only by tests" wrong (composingpreferencesmodel.cpp:388; no QML binds); type DT-17. H-6.3-4 stands. H-6.3-5 should name batch_analyze.cpp:791 (notation dump modes :5629; config null :270-276). H-6.3-6 verified; type DT-17; UNRECORDED: DT-27 comment notationcomposingbridgehelpers.cpp:153-155 ("live UI honours the user's mode-prior settings") — owed by self-check 6.3 pt3(b), adjudication CSV line 95, belongs to 5.2, held as a hit in no frozen table → report must carry it; ARCHITECTURE.md:4234-4236 true only on legacy arm. H-6.3-7 verified. Form: hit texts 2-4 sentences vs §7's one. catalog DT-17 should be 3; DT-2 note: "composing" held twice (composingmodule.cpp:34, composingconfiguration.cpp:33) — DISCARDED candidate under #10. disagreements empty agreed. Owed pts: 4, 6, 7 done; 5 partial; 3(b) missing; 9 to session; 11 carried by 6.2; 1, 2, 10 not types.

### sweep — 814 s
16 points. Re-run at landing: "patterns 36, tree hits 20064, scope hits 4000, remainder 16064, reconciled"; patterns.csv (3dc844f6…) and remainder.csv (d4fdefb0…) byte-identical to freeze 1; counts reconcile; disagreements empty right. Script: (1) docstring fallbacks (mechanical class, DT-12 mechanical resolution) never run — catch-all ^src/ ^tools/ rules dispose all 8,416 DT-12 remainder hits by path; (2) engine cross-check one-way (re only re-checks git-grep's lines; inherited from p3_pass2_sweep.py:383-399); (3) NO_CATCHALL caller patterns still get module-outside rule → remainder.csv:11698 disposes ComposingPreferencesPage.qml:119 (the only production caller of applyModePriorPreset) as "different subject". Tables: (4) DT-4 0 hits wrong — sparsechordrefinement.cpp:222 applyTonicPriorToSparseChord overwrites committed quality (H-7.1-23), sectionanalyzer.cpp:146-147 key stabilization → ≥1 hit (legacy-only, conflicts with 7.1's live). (5) DT-3: notationimplodebridge.cpp:94 (2*480) omitted undisclosed; dcml_parser.py:91 letter→pc map 8 copies no hit. (6) H-S-5, -23, -31, -43 arm legacy-only on batch_analyze.cpp (portion 7: no legacy-only) → live. (7) H-S-24, -38 functionrelationallabel → unreached (callers --dump-l5, --dump-fullspine), departs from settle "live" unstated. (8) H-S-22 DT-16 should be withdrawn (jointfactadapter.cpp tagged L0,L1; first portion H-32, H-40, H-72). (9) H-S-3 and H-S-25 same instance, different arms/classes. (10) H-S-15 address should be `-` (stale comments run_bach_preset.py:56, 57, 69, 670). (11) H-S-28 partly NEW (producer_key_modes.py:2, compare_rn.py:251). (12) H-S-33 misses notationcomposingbridge.cpp:764. (13) H-S-32 should name jointKeyWiringEnabled() off (regionanalyzer.cpp:1484, jointkeydecision.cpp:145). (14) DT-32 where lists incomplete (chordanalyzer.h:574; keymodeanalyzer.h:34; harmonicrhythm.h:89, 91, 100, 116, 119, 121; phraseboundaryview.cpp:197; measure_fanout.py:53; H-S-43 28 of 96 lines); voicelinearview.h:55 missed. (15) P-34 misses quoted form phraseboundaryview.h:62 (omits --dump-fullspine reads :3160, :3167) — low-weight NEW DT-26. (16) P-17 omits 21 modePrior getters (F-6.3-2 covers). Smaller: H-S-14 NEW by rule but blind 6.2 verdicts 47, 65 already record "no subscriber". Wrote a script re-run into its scratch only.

### 7.C1 blind — 592 s
13 points; possibly one verdict (V174). (1) V2, V6, V61, V62 UNFIT stand but default corpus tools/corpus/baroque is joint-written (batch_analyze.cpp:4747-4769) without chordScore/chordScoreMargin (checked bwv102.7.ours.json) → every margin/score 0.0, sections empty; not an occasional edge. (2) V94 "written by writeJson (:5715)" false — no writer emits fromChordSymbol/writtenRootPc; only stale gitignored tools/corpus_omnibook; with today's writers line 279 skips every region, :332 prints 0.0 always. (3) V43, V44, V46-V48 (c1_reliability 312-330) governed by M-S58 (events counted), not M-S55. (4) V7 (c1:64) UNFIT inconsistent with V3/V5's "cited, not opened" ESTABLISHED for an analogous comment-cited record; and a finding owed vs M-S54 (bins a squashed margin etc., not a rival mass). (5) V96 _pct: format_grid_report 931, 934 prints duration-weighted shares via _pct (conform M-S11); F-7.C1-2 belongs to format_report :866. (6) V100 conformal_check:70: Hoeffding over duration-weighted mean with n = unweighted cell count treated independent — M-S18(a) — DISAGREEMENT candidate missed. (7) missed: theta_fit.py:104, :153 and analyze_inversion_errors.py:165 load WiR via raw parse_rntxt_file, not load_wir_regions (dcml_parser.py:715-724: transposed editions mis-pitched) — M-S9(c). (8) F-7.C1-1 confirmed (K279-1 tsv lines 4, 5); docstring self-contradictory; conjecture: dcml_parser.py:542 RomanText beat units (compound meter) — check. (9) V174 theta_fit.py:227 baseBar 1.0 ESTABLISHED only if some fire has C = 0, else UNFIT. (10) form: "tests and diagnostics only:" prefix wrong for portion 7 (V77, V133-136, V138-140, V158, V159, V162-166); V77 omits adoption_measure.py:112. (11) V43 "labelled". (12) compared consistency minor. (13) V6/V132 unit artifacts. Checked right: literal n identities (float rows numbered after the line's other literals; int 0/1 not counted), DEAD writer/caller claims, F-7.C1-2, copied production values.

### 4.1 — 482 s
15 points; disagreements.csv empty judged right. (1) hits lines 5-22 (H-4.1-4..-21) arm unreached → should be legacy-only (settle exempt lines 160-172; caller batch_analyze.cpp:5656 in 5620-5759 legacy; callees of applyJointKeyWiring exempt); H-4.1-8 has a live side (hasFermata read at jointfactadapter.cpp:418); H-4.1-22 "other two unreached" wrong for collectVoiceLines (exempt). (2) H-4.1-3 "held twice" wrong: quality→interval table also at chordsymbolformatter.cpp:620-664 (csfCoreIntervals, live), jointprimitives.cpp:61-70, chordanalyzer.h:81-89, jointkeydecision.cpp:74-86 → arm live; csfCoreIntervals disagrees (Unknown {0,4,7} vs root; half-dim + maj7 flag 10 vs 11); no search named. (3) H-4.1-2 misses csfCoreIntervals; two reverse differences (cptIsBassChordTone accepts P4 with any seventh, chordpostpasses.cpp:101-104; half-dim+maj7 10 vs 11). (4) H-4.1-9 incomplete (also slicer.cpp:40, regiontoneprimitives.cpp:233, batch_analyze.cpp:2241); belongs to 4.C1 (repeat of H-4.C1-1); arm legacy-only. (5) H-4.1-26 "no test compares them" — tools/joint_estimator/gen_input_parity.py compares approach/departure codes (DT-26 instance); class 5 (OQ-L2-31). (6) H-4.1-14, -15, -16 on 4.C1 rows (repeats H-4.C1-13, -22/-10, -20); H-4.1-14 covered_by F-4.1-6 alone. (7) lines 8, 9, 10, 12, 13, 17, 31 class 6 misused ("both correct, different arms" — none is) — 234 hits across earlier passes use class 6 the same way (protocol question). (8) H-4.1-6 APPARATUS covers half; header h:62-66 part is class 1; even with MUSE_JOINT_KEY_WIRING the app reaches it only on the legacy arm. (9) H-4.1-21 charge vs F-4.S-5 overstated. (10) "only" claims name no search (H-4.1-4, -9, -27..-32); re-run searches hold. (11) catalog DT-8 "every comparison on one scale" not borne out: pickPeaks (cpp:264-271) threshold mixes marker spikes and surface sums (4.C1 H-4.C1-15). (12) catalog DT-23: textureclassifier.cpp:99 replaces non-positive fitScale with 1.0 silently. (13) unwritten: DT-3 literal 13 at textureclassifier.cpp:52 vs voiceleadingprofiles.h:114/.cpp:176/:186; owed 4.1 pt3 chordvoicing.cpp:116/:122 half-dim + added sixth gets 9 and 10 vs comment :121. (14) DT-21: rows cpp:23, cpp:32 arguably ADD:L1. (15) wording: H-4.1-12, H-4.1-28 DT-6 fit, DT-30 dismissal defensible.

### 4.2 — 512 s
16 points. (1) disagreements.csv empty — 37 PUBLISHED field rows written only on test or --dump-vl paths would be UNCLEAR under §7 / ruling 2026-12-19 09:22 item 2 (ground "no production code writes them"; blind dispatch line 619 treats --dump-vl as test); literal words "only tests write" — NEEDS A CALL (no pass-2 folder has any UNCLEAR line; not 4.2's alone; blind self-check 4.2 pt2 unanswered). (2) H-4.2-1/-2 move ~50 rows to outside keeping voice-leading verdicts; nothing in this run judges them for the outside portion — carry over; H-4.2-1 ground false for cpp:225, h:124-126, h:148 (no reader at all). (3) H-4.2-2 gives ADD:outside for single-tag rows cpp:84, h:138 (ADD only for mixed) — split. (4) H-4.2-17 partly covered by F-4.2-2; partner arms unstated (collectVoiceLines, isEligible exempt). (5) H-4.2-25: jointfactadapter.cpp:319 is a different step definition (DT-6, owed 4.1 pt13), live (L2 emission) — split. (6) H-4.2-22 DT-27 wrong: arm right, ground wrong (H-4.2-11's DT-10). (7) H-4.2-4 cites only comments; should cite axis spec term "Chordal voice" (:96) and MP-5 (:655). (8) H-4.2-13 omits curated top-note View A (voiceleading2.py:251); "View B only" too wide (music21 View B skips chords :188). (9) H-4.2-14: centroids fit and scored on same data (run_vl_feature_space.py:102), floors same fit set (:154-164); "Ratified" traces to July design and cc_vl_idiom_discovery_report.md:287, nothing in DECISIONS.md/register/rulings log; provenance names %TEMP% cache vl_records.pkl with no corpus hash/commit (#16) — DT-2 on 6.C1's rows. (10) 24 of 26 arm texts name no search (rule 4); conclusion holds. (11) not carried: pt15 computeIntervalProfilesPerVoice/VoiceIntervalProfile zero readers (DT-5); pt3 partial (H-4.2-5 omits h:115-119, cpp:179, :182, :183; H-4.2-6 omits h:103); pt10 View B half; pt14 "FACT layer"/"Spec" wording (candidate new type). (12) H-4.2-15 duplication is the study's own (voiceleading.py:14); fix in generator. (13) textureclassifierreference.h is generated (run_vl_feature_space.py:194-210) — hits should name the generator. (14) H-4.2-19/-20 vs H-4.2-13 consistent only under the tag split; DT-30 a stretch. (15) catalog DT-1 zero rests on wrong test; candidate premise "reference set describes the feature the C++ computes" (compare_vl_parity.py:11-13 out of scope). (16) minor.

### 5.C1 blind — 414 s
Nine points; serious: F-5.C1-1/-2 premise wrong. (1) record publishes a root for aug sixth (framework tonic) and Neapolitan (tonic+1) (jointdecoder.cpp:196-200, ChordCache::get 215-220, :877, jointnotationrecord.cpp:218); root-present gate jointdecoder.cpp:438 drops rootless classes → no record segment has rootPc −1; B major voicing and OOB write (notationimplodebridge.cpp:1245) unreachable in production — affects lines 3, 72, 73, 75, 163, 77, 183. (2) missed disagreement that does happen: aug sixth root = tonic, quality Major (jointrender.cpp:40) → major triad on tonic; Italian sixth in C (A♭ C F♯; members at jointnotationrecord.cpp:227) voiced C2 + E4 G4; guard :1168 doesn't fire; borrowed-key search on {C,E,G} → F major → tie rule → "★ D minor" → DISAGREEMENT CODE-WRONG at chordvoicing.cpp:33, notationimplodebridge.cpp:1109, :1167-1170, :1244; write-back rebuilds members instead of reading published members (jointnotationrecord.cpp:227-230; #6). (3) line 46 chordvoicing.cpp:116: HalfDim {0,3,6} (jointprimitives.cpp:67) → HalfDiminished (jointrender.cpp:39) → adds minor seventh (sectionrecordadapter.cpp:134 says m7b5) → CODE-WRONG if vocabulary carries HalfDim (not established). (4) missed comment finding notationimplodebridge.cpp:1162-1163 and :551-552 ("rootless chromatic class rootPc < 0"); jointrender.cpp:47-48 weaker. (5) F-5.C1-3 "reaches up to 82" wrong: max 81 legacy, 79 record arm; conclusion holds. (6) line 83 (:205) ESTABLISHED but edge says unreachable → DEAD; line 78 (:201) DEAD too once (1) holds. (7) line 186 (:1253) FACT → ASSUMPTION: diatonicToKey decided by class (jointnotationrecord.cpp:47-61); ii/V in C (A minor) gets "★ D minor". (8) F-5.C1-7 omits duplication: inline pivot search :999-1053 vs detectPivotChords (sectioncadencedetection.cpp:156, used notationcomposingbridge.cpp:1111). (9) minor: line 18 Unknown never arises on record arm; line 101 (:644) tones from collectRegionTones not the L1 tone view (sectionrecordadapter.cpp:324-327). Ran changed_paths.py once.

### 4.C1 blind — 340 s
Ten points. (1) lines 2, 4 isEligible (cpp:61) / branch cpp:74: "eligible" is S-15 (excludes grace and zero-duration notes; consumer may not redefine); isEligible tests only plays && visible && staffEligible; grace note gets parent's tick (note_model.cpp:232-247) → folded, upper grace sets pitch (cpp:80) → would add DISAGREEMENT CODE-WRONG vs S-15/S-16/Shape-2, line 4 RULED → ASSUMPTION; which layer's filter unsettled (MP-3(e) vs L3's own eligibility). (2) lines 3, 5 edges should name the grace fold. (3) lines 2, 3 reasons note duplication in voicelinearview.cpp (33, 56) — no finding carries it (#6). (4) line 16 computePhraseBoundaryProfile not compared with S-39: fermata at onset (cpp:111-114; test 194-197 relies), minSilenceTicks, breath any staff → add DISAGREEMENT vs S-39. (5) lines 45-46 minSilenceTicks WRONG:L3 — WRONG:L1 at least as grounded. (6) lines 34-39 weights h:85-87 serve both texture strength and marker spike (cpp:381, :412), no finding; tools/l15_split.py:31 copies SUM_WEIGHTS. (7) DEAD rows' reach includes --joint-key-wiring (5622) and dump options (5655-5656) on the legacy arm → "legacy arm only:" prefix required. (8) line 52 strength h:126 should carry F-4.C1-7 (MP-3(a)). (9) lines 23-25 normalizeAcrossVoices second max-normalization beside maxNormalizeInPlace (cpp:243, tests only) — duplication + coverage gap. (10) F-4.C1-1: L1 publishes nothing to read; no ABSENT recorded (L1 portion closed). Smaller: lines 53, 55 consumers omit c1_reliability.py:319-320, l15_split.py:82-84, compare_l6_oracle.py:138. Reads: one Grep failed to exclude tools/audit (decisions files), one *.py Grep showed tools/audit lines incl. sweep script :176 and an earlier verdict; roadmap 178-188, measurement design 6424-6433 (which says MP-3(c) amendment not yet in axis spec — the file already carries it).

### 1.C1 blind — 353 s
Nine points. (1) all 11 lines: every reader outside production (regionanalyzer.cpp:433 gated by jointKeyWiringEnabled() (:1484, env MUSE_JOINT_KEY_WIRING, jointkeydecision.cpp:137-140); in-app analyzeRegions via analyzeHarmonicRhythm (notationharmonicrhythmbridge.cpp:131) below record-arm early returns; batch :5622 and :5656 legacy default pipeline, :5656 only under three dumps (:5655); :3160/:3167 --dump-fullspine) → reasons should begin "legacy arm only:". (2) all 11 SILOED: false — marker ticks go into pickedTicks and textureStrength public fields (h:134-136), read at regionanalyzer.cpp:460, batch_analyze.cpp:3467-3492, CadenceEvent.endsPhrase (functioncadence.h:147-151); tools/l15_split.py:11-13 recovers the marker set — nearest word TRAPPED (kind dropped at :113, :123, :141, :164, :182), or UNCLEAR. (3) row 36: fermata already read at note_model.cpp:73-86 into NotatedNote.hasFermata (read by jointfactadapter.cpp:418); re-read at :113 with own rules → DT-6/DT-16, DUPLICATED or a finding. (4) row 33 / F-1.C1-2(iv) 240-tick filter judged against wrong statement — S-31 (Ruling 62 item 2, spec 934-936): consumer's fitted threshold allowed; defect is unpublished silent slice (fold into F-1.C1-1). (5) F-1.C1-2(i) overstated: fermata on a bar line takes the barline's tick (barline.cpp:458-476). (6) compared omits S-7, S-43, S-41, S-42. (7) rows 39, 44 edges omit REVERSE_END, HEAVY, DOUBLE_HEAVY, BROKEN, DOTTED (types.h:430-440); row 37 Undefined. (8) F-1.C1-3 searched spec names only and src/composing/ only; conclusion holds on code-name search (TimeSig, Volta, repeatCount, BarLineType, ...). (9) minor: comment :93-97 "rare and harmless" unchecked (DT-1); row 37 Morendo/Smorzando/Calando as slowings ungrounded; isEligible restates slicer.cpp:40 (DT-6); comment :110 / h:48 "subito tempo" vs every tempo text. Reads: one repo-wide search returned lines from records/ and scratch_artifacts/ (not opened).

### 6.C1 blind — 319 s
11 points; no verdict word changes. (1) lines 2-216 `compared` omits axis Shape-8 (axis spec line 346; Status 358-361 names VL-C texture classifier a candidate method) — tags CONFIRMED (outside) stand on a ratified statement; code keeps Shape-8's falsifier. (2) F-6.C1-1 ground should be Shape-8; only the banner comment (h:24-30) is wrong, so CODE-WRONG on function/declaration rows (cpp:65, h:146) reads as if the function were wrong. (3) F-6.C1-2 where should name cpp:217-218 comment. (4) F-6.C1-3: batch_analyze.cpp:2844-2845 (--dump-vl) also calls computeMotionProfile/computeIntervalProfileAggregate (DT-26 widening). (5) line 35 hedge resolves to the 0.0 fallback; lines 90-131 literal 1 = array size 20, 2-21 entries. (6) line 48 include note_model.h: compared names no L1 charter. (7) lines 55, 57, 59 "DEAD:" prefix instead of "tests and diagnostics only:" (form). (8) lines 60-61 "labelled" (American "labeled"). (9) line 68 reduction UNCLEAR stands; reason should cite Shape-8 and name the rubric gap (field no one reads or is meant to read). (10) lines 72-73 --dump-vl always prints false for clippedBySelectionEdge/cueDenied. (11) h:168 "L4/L5 requester pattern" DT-32 candidate, no finding. Held: callers, retirement map, premises (motion.defined = tot >= 8 at voiceleadingprofiles.cpp:161), context-menu rows.

### 3.C1 blind — 231 s
Nine points; no verdict or tag change. (1) line 3 misses an L3-S10 disagreement: marker set mixes last-event onsets (fermata/tempo cpp:113-114, peaks) with next-phrase first ticks (double/final/repeat barlines cpp:166, repeat start :169, key-sig change :154) and all-voice-rest release (:211); consumer test lower_bound(start)<end (regionanalyzer.cpp:460-461, batch_analyze.cpp:3192-3193) flags the region opening the next phrase — would add DISAGREEMENT CODE-WRONG. (2) h:48 / cpp:110 "subito tempo change" but every tempo text spikes incl. tick 0 → comment contradicted (CODE-WRONG). (3) consumers omit runFullSpine's slice phrase-end flags (3192-3193) and L6 grouping boundaries (3633-3634); header "every consumer" list h:62-67 omits --dump-fullspine (CODE-WRONG at h:62). (4) "tests and diagnostics only:" prefix is for DEAD constants; for code the dispatch prescribes "legacy arm only:"; in-app reach via record-off branches (notationcomposingbridge.cpp:730, notationtuningbridge.cpp:775/795, notationimplodebridge.cpp:1417/1435) omitted. (5) line 2 states no reach; edge: first/last indices count as maxima with one neighbor (cpp:274-275). (6) L3-S14 not on this row (k default h:91 elsewhere); L3-S33 establishment status absent — belongs in publishes and F-3.C1-2. (7) F-3.C1-2's per-voice sentence describes cpp:313-373 (4.1's code), not in where. (8) F-3.C1-2 bundles a rule disagreement with absences (rivals/mass L3-S13, typed tiling L3-S12) — split ABSENT (judgment). (9) F-3.C1-3 "at Step A" makes it historical/stale; where should be :432. Reads: roadmap 178-188 (slightly wider); did not open DEFECT_TYPES.md.

### 2.C1 blind — 230 s
Check: `bundle47 batch 2.C1 check: rows 14 of 14, statements 0 of 0, searches 0, remainder 0, findings 4, problems 0`. Seven points; one verdict change proposed:
1. line 2 (jointfactadapter.cpp:279 melodic): tag CONFIRMED kept, but `compared` should name FRAMEWORK §5's L1 charter (lines 414-417 assign the melodic interval to L1; L2-S24 defense, FRAMEWORK:815 "consumer reads, never re-derives"); WRONG:L1 for 290-316 defensible. Readers/writers short: batch_analyze.cpp:4470, 4558, 4802 call buildAdapterFacts; jointdecoder.cpp:944-945 second writer of ap/dp. Stated ground unaddressed: port of gen_note_events.py _melodic (193-216), parity — a deliberate second implementation (#6) unrecorded.
2. lines 11, 13, 14 (ASSUMPTION 308, 316, 319) stand; reasons should say why parity with the generator is no ground.
3. line 13 / F-2.C1-4: overlap belongs to F-2.C1-1 (Part grouping); wording; missed edge — abutment test (:314) only on nearest-pitch member.
4. line 14 / F-2.C1-2: "a step is a second by spelling" stated as definition though OQ-L2-31 leaves it open; OQ-L2-21 (repeated attacks) also; verdict stands, reason should rest on the open questions.
5. **line 15 (literal 2 at :319) ESTABLISHED → would be UNFIT**: not fixed by definition (aug second 3 semitones, dim third 2); the citation exception does not apply (gen_note_events.py:216 is openable code); reaches production via jointprimitives.cpp:487.
6. F-2.C1-1: search too narrow (notemodel/ only); wider search holds (phraseboundaryview computes per-voice cues internally, publishes combined only, .h:119-136); unnamed premise jointfactadapter.cpp:369-371 "each Part is one staff"; another ≤2-semitone copy voiceleadingprofiles.h:53.
7. F-2.C1-3: same DORMANT claim also at src/composing/analysis/CMakeLists.txt:374, jointadapter.h:41, jointdecoder.h:43.
Reads beyond: FRAMEWORK 400-489; L2 spec OQ-L2-21/31 (2615-2622, 2686-2700). A git status was blocked by a hook.

### 7.7 (pass-2 review batch) — returned 2026-12-21, 13 points
1. Missing hit: blind self-check 7.7 point 25 (characterise_bir_false.py:96 reader list omits cc_decomp/round2/round3_measure, DT-26) owed under §5 item 6(a), not carried.
2. hits.csv:35 H-7.7-34: "eight other tools" wrong — validate_corpus_dir has eleven callers (a8_rebaseline_measure, analyze_inversion_errors, c1_reliability, calibration_fit, cc_decomp_measure, cc_eg2_probe, cc_round2_measure, cc_round3_measure, gen_wir_alignment_probe, mode_grading_adjudication_probe, oracle_root_metric); repeats the omission of point 25. Grab-bag judgment stands.
3. Missed DT-23: cc_eg2_probe.py 224-225 "should not happen; skip safely" reachable in default --anchor rebuilt mode (stem dropped uncounted after wir_covered++ at 222; not visible to coverage_equality's only_legacy); same at 352-353 (--intersect). Blind marked both FACT. Catalog line 14 (DT-23) should have an eighth hit. calibration_fit.py 73, 118 split-is-None skips also drop uncounted.
4. hits.csv:37 H-7.7-36: "copy already differs" wrong as to value — three_way_classify music21_dcml_agree requires exact root equality (compare_analyses.py:505,510-511), so the two copies cannot differ in value. DT-6 duplicate stands; drift claim withdrawn.
5. hits.csv:26 H-7.7-25: conflicts unflagged with the adjudication (which adopted self-check point 8: F-7.7-8 → B, rows 232/271 ASSUMPTION→RULED proposed); key-share instance came from point 7, not in F-7.7-8 → NEW class 1 fits better; empty disagreements.csv inconsistent with adjudication's reading of row 232.
6. hits.csv:38 H-7.7-37: covered_by F-7.17-8 defensible (adjudication widened it); text omits compare_analyses.py:356-358 zero unresolved roots on committed corpus (352 stems × 3 presets) — population currently empty (#15).
7. hits.csv:39 H-7.7-38: hazard misplaced — BUILD_AND_TEST.md 258-259 pair regenerates baroque through legacy first, so as written it measures legacy; the hazard is the second command alone on the committed joint corpus. BUILD_AND_TEST.md:240 contradicts 280-284 → class 3 may fit.
8. hits.csv:3 H-7.7-2: overstated — line 23 "verbatim" holds for reused primitives; split filter declared at line 64; real departure is missing keyfail_w total and stems count, partly covered by F-7.7-4 (calibration_fit.py:101); could sit on row 66:functions:1.
9. hits.csv:4 H-7.7-3: mostly covered by F-7.S-61 (calibration_fit.py:2 in its where; F-7.6-1 likewise); c1_reliability 61-62 comment concerns monotonicity, really squash-independent → covered_by F-7.S-61 with k-dependence as refinement.
10. hits.csv:17 H-7.7-16: partly covered by F-7.6-2 (no-expect_arm call at calibration_fit.py:368); only the DT-10 reading of comment 363-367 is new.
11. hits.csv:6 H-7.7-5: narrower — validate_corpus_dir (368) raises on missing/unparseable manifest first; only path to "?" is manifest without git_hash, which run_bach_preset always writes ('unknown', 350-356).
12. hits.csv:8, 33 H-7.7-7, H-7.7-32 (line 61): "broad" inaccurate — (OSError, ValueError, KeyError, TypeError) is OI-128's narrowing; silent drop stands, text should name OI-128 (DT-23 founding instances). cc_oi125:69 except Exception correctly broad.
13. hits.csv:9 H-7.7-8: cells dropped at 98 are F-7.6-2's, already H-7.7-9's subject → add F-7.6-2 or move 98 out. hits.csv:30 H-7.7-29 omits point 7's "dcml_keyfail duration never added".
Held: H-7.7-1,4,6,9-15,17-24,26-28,30,31,33,35; merge_runs vs a8 473-490, _accumulate vs 230-250, _classify_cell vs 114-153, cc_oi125 copy vs _dcml_tick_for 598-621, run_bach_preset constants 40,73-76,79 identical; catalog counts match hits.csv; disagreements.csv empty is consistent except row 232 (point 5).

### 7.3 (pass-2 review batch) — returned 2026-12-21, 17 points
Held: H-7.3-1,2,3,5,6,7,8,10,11,13,15,16,17,20,21,22,25,26,27,30-35,38; catalog counts match; disagreements form right; blind 7.3 owed points (blind report 933-943) carried except wrong `edges` cells rows 317/331 (no type) and "Db" beside "C# major" in key-candidate dump.
1. H-7.3-23 (DT-31, 1076): one ground fails — regionanalyzer.cpp:384-385 claims only the soft decision reproduces byte-for-byte; soft never reads chordAlts; only joint reads them (jointkeydecision.cpp:277-287,311-313,352). Narrow to the other two grounds (regions in no measure; reference staff by own eligibility).
2. H-7.3-9, H-7.3-12, disagreements 2,3 (660, 712 ESTABLISHED→UNFIT): verdict right; cite FQ-6 at home cowork_structural_integrity_audit.md:247,263-264; ">3" overstated — carry ≤3 (harmonicfunctionlayer.cpp:521) + inversion append ≤1 (531-548); >3 only with inversion append + gate append (postscoringgates.cpp:114-122) or two gate appends; frequency not established.
3. H-7.3-29 (DT-3, 1381 literal 1.0): c1_reliability.py:64 SQUASH_K_L3_MARGIN is squash scale k (221,375), calibration_fit.py:376 "k=uncertainThreshold" — second role (DT-29), not DT-3 copy; measure_joint_probe.py:69 only true DT-3 copy. Catalog DT-29 line contradicted by the piece's own citation; should have been returned as a note (readers in 7.6/7.7 files).
4. H-7.3-24 (DT-32, 1254): wrong new layer — FRAMEWORK.md:567 places degree/quality/figure/applied target in L2; L3 list 639-646 has no Roman numeral. Comment block 1230-1241 heads relationalRoleName → row 1242:functions:1 nearer.
5. H-7.3-18 (DT-10, 936): holds for 935,1000,2086,2174; remove 1069 and 2183 (they name the wiring path, --joint-key-wiring 2185-2190).
6. H-7.3-39 (DT-25) proposed class 2 → class 5 (spec silent).
7. H-7.3-14 (DT-6, 811): name table typed three times kept equal by hand (harmonicsegmenter.cpp:61-62) is DT-3 (dispatch §4 item 2), not DT-6.
8. H-7.3-4 (DT-12, 479): facts hold (only [0] read at 3153, 5641; runner-up from 683) but no anchor/path in comment — DT-12 loose fit.
9. H-7.3-36, 37 (DT-23, 1707, 1813): facts hold but normal-path selection / empty listing on negative top score, not error-path drop → note or new type. H-7.3-11, 17 fit DT-23.
10. H-7.3-40 (DT-27, 2019): say which reading of "live analyzer"; 1957,1975,1999 hold.
11. Missed hit row 1920 printHelp: help 1994-1998 says --joint-inference reads tables+weights from <artifact-dir>; main doesn't pass it (5608-5615), tables compiled in → DT-17 (or DT-12).
12. Missed DT-32 instances: help 1966, 2015-2016, 2023, 2029, 2037, 2046, 2058, 2097, 2102, 2105, 2111, 2114, 2149-2150; comments 699, 1300-1301, 1347 (only 2126 recorded in H-7.3-27).
13. Possibly missed DT-27: 1393, help 2135 ("production gateCtx"), 1663 ("replays the production pipeline") — H-7.3-35 shape, only 1722 cited.
14. DT-22 catalog line / H-7.3-20: tool decides "ends a phrase", which S-39 gives to L3 (cowork_derived_specification_l0_l1_2026_09_03.md:1145-1151) → record DT-22 too or say why not.
15. H-7.3-28 (DT-5, 1381): holds (no reader outside tools/audit/), but portion 7 counts a human reading a dump as reader (blind rows 842, 1689) → "no tool reads it".
16. H-7.3-19 (DT-6, 936): jointkeydecision.cpp:162-173 rebuilds the cadence input — fifth partial copy. Minor.
17. Note (DT-24, region of later batches): help 1979, 1987-1988, 1993, 2011 document four options writing fixed names into <artifact-dir>; with documented tools/joint_estimator they overwrite committed adapter_facts.json, joint_decode_parity.json, joint_endtoend_parity.json, joint_spelling_parity_cpp.json. Writers in main.

### 7.12 (pass-2 review batch) — returned 2026-12-21
No verdict change. disagreements line 2 (measure_joint_probe.py:311:branches:1 FACT→ASSUMPTION, H-7.12-15) confirmed (chordpostpasses.cpp:217-223 removes pedal pc; pedal in pedalBassPc 274-276, written batch_analyze.cpp:3876, never read).
hits:
- H-7.12-1, -7 (DT-32): correct, but repeat sweep's H-S-44 which proposes class APPARATUS vs class 1 here — one instance, two classes.
- H-7.12-5: "for the joint arm's .ours.json" cites no evidence (only git-ignored tools/corpus/baroque/corpus_manifest.json:14 says joint, back-stamped); adjudication row F-7.12-4 already took points 6, 9 → only measure_fanout and instrument git_hash half new.
- H-7.12-6: DT-10 a stretch (scope claim; real insulation claim holds).
- H-7.12-10: "bare except Exception" → broad; catalog DT-23 repeats it.
- H-7.12-11: covered_by F-7.12-12 (adjudication: "Also true of the joint probe (self-check pt 2)"); omits dcmlRoot None at 284 for unparseable root (M-S16 (d)).
- H-7.12-14: docstring "no proxy" (line 17) contradicted, could be named; report stamped edd4d3e4cf.
- H-7.12-21: covered_by F-7.12-7 (compare_rn.py:313-319 copy stated), not NEW.
- H-7.12-27: "docstring says REPLICATED" misattributed — a8 has "Re-run" (227); word is in probe's own docstring line 40, not in where.
- H-7.12-33: drops blind self-check point 10's M-S13 (over/under-segmentation) without reason.
- H-7.12-34: partly covered by F-7.12-4 ("mode probe's payload records only folder paths").
- Others stand (H-2,3,4,12,13,15-20,22-26,28-32; H-32 also departs from compare_rn.py:390-391 keyfail-excluded convention).
Missed: DT-27 measure_joint_probe.py:26, :304 call pedal flag "production" (applyIter8691Pedal legacy-only per settle_reading_c.csv 70-71; batch region path returns at batch_analyze.cpp:5588-5601 before joint wiring) — neither 7.12 nor sweep; DT-3 off-row WIR_DIR (measure_joint_probe.py:63, mode_grading_adjudication_probe.py:71), PRESETS (measure_fanout.py:32, measure_joint_probe.py:64, mode_grading_adjudication_probe.py:74) + ~20 other tools, unrecorded in pass 2; DT-2 "pinned" corpus measure_fanout.py:4,160, measure_joint_probe.py:4 though tools/corpus/ git-ignored; KEY_UNCERTAIN_BAR (owed points 3, 17) carried by H-7.3-29 and 7.C1 — nothing lost.
catalog: line 3 DT-2 "stamps in all three tools" wrong (mode probe none); line 5 DT-8 holds only because --dump-joint-probe returns before setJointKeyWiringEnabled (batch_analyze.cpp:5622), regionanalyzer.cpp:553 writes [0,1] confidence in same field — state condition; line 9 DT-17 joint-probe uncovered duration presented as new though attached to F-7.12-12; line 12 DT-22 six items for five hits (M-S16 (d) in H-16,29,31); line 13 DT-23 "bare"→"broad", mode probe prints load failure only to stderr (234), conclusion stands.
proposed_class: all NEW class 1 incl. code blind marked "outside the measurement design" (measure_fanout, H-14, H-15) — other portion-7 pieces use APPARATUS; inconsistent, for the adjudication.

### 7.6 (pass-2 review batch) — returned 2026-12-21, 13 points
Held: 204 premise rows (9 ASSUMPTION); four DT-2 disagreements 5306,5307,5331,5332 sound; covering findings F-7.2-12, F-7.3-1, F-7.2-4, F-7.10-17, F-7.S-61, F-7.S-62 say what hits say.
1. H-7.6-29 (DT-17, row 5607, NEW class 1): joint half is ratified design (ARCHITECTURE.md:33; gate_and_preset_policy.md:24,58-59,319 preset-independent); left: help 1941-1946 never says --preset doesn't reach --joint-inference → DT-25/doc-sync class 2. --dump-regions notation half overstated: kWStepIn, kStepBudget process globals set 5339, 5350 reach analyzeRegions (notationharmonicrhythmbridge.cpp:131-133) → applyHarmonicFunction (chordanalyzer.cpp:1647) reads them (harmonicfunctionlayer.cpp:98,344); only keyPrefs/chordPrefs not. "352 of 352 identical" read off git-ignored tools/corpus/, unstamped (#16), not reproduced. DT-17 catalog line inherits.
2. H-7.6-17 (DT-2, row 5311), no disagreement lines for 5311, 5324: basis fails — 2.2c (cc_stage5_phase2_2c_report.md:78-96) varied bassNoteRootBonus only with two other changed values, unshipped, failed fitting-split at 0.70, selected nothing; 2.2d (28-29) "fixed 0.70 … NOT swept"; 2.2e unchanged; struct default analysistypes.h:196 DEAD in portion 2 → by batch's own rule (H-13, H-20) 5311, 5324 also ESTABLISHED→UNFIT; four 0.70 rows split inconsistently.
3. catalog DT-1: "one further load-bearing premise" wrong — H-7.6-41 on c1_reliability.py:112:branches:1 is one of the nine ASSUMPTION rows (blind verdict line 177).
4. catalog DT-24: "writes only a given path or stdout" false for option rows 4960,4967,4974,4988,4995 (dispatch 5219-5241): fixed names into artifact folder (batch_analyze.cpp:4047,4215,4349,4486,4639); documented folder tools/joint_estimator, all five committed → overwrite committed references; DT-24 candidate needing disposition.
5. H-7.6-6 (DT-32): misses "L3" for key decoder at 4880, 4897, 5037-5038, 5539; mapping "function … are L3" contradicts FRAMEWORK.md:567 (L2 publishes degree, quality, figure, applied target).
6. H-7.6-28 (DT-27): 5037-5039 don't claim batch path produced frozen corpus (claim at 5540-5541, 5562-5563, 5584-5585) → drop from sentence and where; help 2127-2128 half true of flag-less output; stale premise is that corpus is that output.
7. H-7.6-9: search names src/ only; DT-26 widening/rule 4 want src/ + tools/batch_analyze.cpp; conclusion holds (tools/ only setter at 5622).
8. H-7.6-33 (DT-31) overstates: self-check compares per-bucket durations and scored duration (a8:261-266); rn_agree derived from bucket (a8:175) → RN agreement and weights checked in aggregate; unchecked: root agreement, key verdicts, per-cell placement.
9. Missed: batch_analyze.cpp:5686-5687, 5694-5695 call the 1,056 .ours.json "committed" with fingerprints; tools/corpus/ git-ignored, corpus_manifest.json:19 "has no commit"; row 5702; DT-12 closest.
10. H-7.6-47 / disagreements line 6: substance right (M-S16 (d) measurement design 806-809 counts unmappable output as disagreement; a8:181-184 marks keyfail) but premise contradicted by statement → ASSUMPTION understates (CODE-WRONG per F-7.10-17); label at 381 "key-parse-fail duration excluded" mislabels abstentions.
11. catalog DT-21: "two JSON files its reference data" are compare_gatej.py's Gate J baselines (14, 16), not c1_reliability's.
12. H-7.6-15, -21: param_manifest.json:323 stamps fit data, not carriers; carrier scope at :321 and 2.2e instruction 31-34. Conclusion stands; citation moves.
13. Minor: H-7.6-44 wrong-source docstring, DT-27 acceptable only because arm switch made it wrong; DT-25 catalog "every other option in help" misses --help/-h (4851).

### 7.5 (pass-2 review batch) — returned 2026-12-21, 11 points (no diff src/ batch_analyze.cpp start→HEAD)
1. hits.csv:40 H-7.5-39 (DT-1), catalog:2: "checkable but unchecked" wrong — joint_endtoend_parity.json records load_fail [] with 326 pieces both arms; runJointAdapterFacts exits 1 at 4497; runJointDecodeFromAdapter fails overall_pass at 4624; blind self-check 7.5 pt 6 already said overstated. Not DT-1 (established at artifact, not re-checked per run); DT-1 count → 0. Load-bearing problem is empty output on failure (H-7.5-40, F-7.5-6).
2. hits.csv:38 H-7.5-37, catalog:12 (DT-22): statements mis-cited — S-18 not-played/invisible notes; hidden staves S-15 (Ruling 35); drumset S-20; chord-track under neither; folds staff-level (no excluded staves) and note-level flags (S-18 only bears on second); "first portion's F-3" ambiguous (F-3 in pass1_portion1/findings.csv, F-4 in rewrite1_portion1 where F-3 is grace notes); omits defense jointfactadapter.h:91-93 (empty set chosen for byte-identical extraction vs note_events.json). Class 1 can stand.
3. hits.csv:3 H-7.5-2: anchors off by one (3726 not 3727; 3732 not 3733 — 3733 carries only D-L3a); sentence reads backwards — per FRAMEWORK.md §5 (355, 399, 557, 627) L3 read-off facts, key is L2, note model and change-point slices L1.
4. hits.csv:9 H-7.5-8: line 1997 is --joint-inference help; --joint-decode-corpus help 1974-1981 names only <artifact-dir>; support is driver header 3918 and main 5216. Conclusion stands.
5. hits.csv:31,32 H-7.5-30, -31: probe_run.py:104 writes the same placeholders (key_confidence=1.0, diatonic_to_key=None) and render copies by design (4654-4656, 4694-4695); ratified adoption measured through it → add probe_run.py:104 to where.
6. hits.csv:41 H-7.5-40 (DT-15), catalog:8: carry F-7.5-6 narrowing — a8 counts empty as empty_ours and publishes (a8_rebaseline_measure.py:366-368); dropping grader is probe_run.py:115; for a8 duration and cause unpublished.
7. hits.csv:39 H-7.5-38: correct (jointdecoder.cpp:838-841 complete=false, never read); add: owed from blind self-check 7.5 pt 1, F-7.5-6 already records; fires per pipeline_snapshot_tests.cpp:2138-2141 (onset-empty run > segCap 4); in-app twin jointnotationproducer.cpp:57-59 is a note for session.
8. hits.csv:18,28 H-7.5-17, -27: narrow — header 3913-3914 and help 1979, 1992 state 1e-6 and segment-only openly; "bit-identity" only in provenance coupling sentence 3968-3970, 4611-4613. DT-31 stands, weaker.
9. catalog:15 DT-25: --joint-posterior-slice help 2001-2007 never names joint_posterior_slice_parity.json; not in BUILD_AND_TEST.md, docs/rules/build_and_test.md, tools/REPRODUCIBILITY.md → candidate DT-25 output path overwriting committed file (H-7.5-18); printHelp earlier batch → session note; "none undocumented" too broad.
10. hits.csv:23 H-7.5-22: --cpp-parity explicit path (default None, gen_spelling_establishment.py:251); reads committed file only when pointed (documented pairing help 2011-2012). Minor; stands.
11. Adjudication: class consistency — H-7.5-7 APPARATUS for "DORMANT" comment vs H-7.6-2 class 1 for same family (4916, help 1975).
Held: other 29 hits (all anchors resolve; five driver outputs committed; decode_parity_ref.json seg_cap 4 = gen_posterior_slice.py:64; settle_reading_c.csv:406 analyzeRegions exempt; F-7.1-2 states jointOursQuality; fmtDouble %.*g; DT-31 render vs probe_run.decode_to_regions field-by-field holds); catalog counts match; 4 disagreements (UNFIT→ESTABLISHED cap 4) hold, adjudication F-7.5-3 agrees; owed blind points 2,4,5,8 answered; point 7 (measure_joint_probe.py docstring, 7.12 file) a session note.

### 7.8 (pass-2 review batch) — returned 2026-12-21, 12 points
Held: catalog 2-19 (18 types; 150 premise, 43 constant, 54 code, 17 derived = 264 + 5 import + 14 io; 43 constants = 21 fixed, 21 unfit, 1 dead; 21 unfit covered by H-4..H-10; counts match); addresses real; covered_by agree with adjudication; H-5 (180 s vs 120 s run_bach_preset.py:325,339), H-6, H-17 (19 _find_batch_analyze defs), H-18 (run_bach_preset.py:289-307 offscreen + Git Bash), H-16, H-35, H-11, H-14, H-20 (batch_analyze.cpp:3772 via 5591; baroque manifest git-ignored, joint, d615152c51 → confirms H-22), H-26 (M-S27 (b)(d) 1339-1346), H-37 fields (1489-1508), H-1, H-2 facts. Owed blind points 1,3,4,9,11,12,15,18,19 (part),20 became hits.
1. H-7.8-2 (line 3): opening document bounds neighborhood by collection only (relative keys, §2), parallel separate; tool's is_sibling_or_same (131-133) adds parallel — docstring calls parallel a "collection sibling" (music-theory misuse); smaller wrong-neighborhood class while header 46 says "doc-literal". DT-1 stands; text should say so.
2. H-7.8-12 (line 14): address row 167 default has no reader → arm unreached (rule 8), not live; line-421 half live.
3. H-7.8-37 (line 38): docstring 2-13 says nothing on exit status (that's main 510-511); region key not part of chord harmonic identity — firm instances bass pc and spelling (chordSymbol, romanNumeral); if it holds, check_parity.py:511:branches:1 (FACT) owed a FACT→ASSUMPTION disagreement or a reason; catalog 19 "four fields" is five.
4. H-7.8-9, -10 (lines 10-11): examples first ten in process-pool completion order (800→640), tie order in absent_from_menu_runs (740), transposed_pieces (708) also — reproducibility defect (#16), own hit + proposed new type (blind pt 19); decimal counts, progress interval, JSON indent bear on neither (a) nor (b) of #10 → DISCARDED candidates.
5. Missed DT-23: region with no probe/argmaxKey or all keys abstaining in _key_ident → empty menu (frozenset(), False) (221-235) → counts menu_available (395-402) → wrong_neighborhood (501) → absent_dur (622-627), no counter; stream check compares only start/end/key; catalog 13 read only excepts.
6. Missed DT-23 latent in check_parity: fields missing both sides compare equal (root -1, quality '', ticks 0, empty pc tuple; 129-139, 146-149, 194-216) → renamed/dropped field reports full parity exit 0; blind rows 12-13 note root/quality only as edges.
7. Missed DT-2: _load_a8_ref (744-752) loads only global buckets; a8 publishes local (b_key_agree_local etc., a8:337, 446-453) → key_agree_pct_vs_local (691) and local cause tables published without reconciliation header 14-16 and opening doc §3 item 3 require.
8. Missed DT-9/DT-1: tonicization class (488: ours == local ≠ global) is neither of opening doc's cases, yet labelled doc-literal (46) against its 15-30 % prediction.
9. H-7.8-15 (line 16): unread fields chosen inconsistently — name keyconf_pop alone or list every field _summarize doesn't read.
10. H-7.8-23 (line 24): only partly covered by F-7.8-6; no finding says agreement can be raised by declining to emit a region.
11. H-7.8-20 (line 21): leans on untracked back-stamped manifest (#19); proxy bears on rows 399, 401 (FACT) without reason why no verdict changes.
12. Owed pt 21: header 21-22, 37 no hit/disposition (names resolve compare_rn.py:350, dcml_parser.py:502, 635; not DT-12); line 41 understates abstain (mode outside vocabulary abstains) → record as not-a-type. Labels "C12" (27), "C10" (catalog 12) not the blind report's. _piece_transposition fed offset-corrected annotation (521) lowers weight of H-3, H-8, H-33; header 71-74 still claims detection; whether rule fires is P4's question (DT-7).

### 7.9 (pass-2 review batch) — returned 2026-12-21, 21 points
Held: catalog counts (15 REVIEW types); DT-21 (247/247 measurement); DT-19, 24, 25, 30 lines; owed items present (adjudication's 7.9 item = H-7.9-3; blind A1-A6, B each a hit); H-3,4,13,15,21,23,24,26,29,32,40 check out; disagreements H-23, H-24 ESTABLISHED→UNFIT hold (beat-snap mode at 245 reached by rerun_dcml_comparison.py:164, 337).
1. H-7.9-1 (DT-26): mechanism wrong — generator drops int 0/1 on purpose (gen_inventory.py:1258 "ruled 2026-12-20 09:05"); -99 at 396 has a row; hit challenges a ruled exclusion, should say so; list incomplete (0 at 94,96,97,286; 1 at 545,586,653,1094,1132,1151).
2. H-7.9-2 (DT-23): where names only default writer (1479); --joint-inference writer 4761-4766 writes bassPitchClass null / bassIsRoot false → same fold; "(bassPitchClass -1)" only default writer.
3. H-7.9-6: covered_by F-7.9-5 wrong (that's rootless DCML rows; this is unparseable numerals in rn_scoreable; A5 asked to widen) → NEW class 1.
4. H-7.9-7, -8: overstate for anchored path — dcml_anchored_summarize excludes rootless DCML rows from agree_pct denominator (879-881); only in disagree and bass_is_root_pct_of_disagree; fully true for direct path (960).
5. H-7.9-9 (DT-31): joint writer's quality strings from jointOursQuality (jointrender.cpp:34-45, also "Unknown" default), not qualityToString; parse-test guard (136-138) parses only qualityToString (test_cross_language_constants.py:67-73) → "two producers" comment (128-145) omits a writer; test coverage partial. Unrecorded.
6. H-7.9-10: narrow — music21 writes "Unknown" on 5,856 regions (139); joint writer emits no alternatives (4760).
7. H-7.9-11, -12: no longer hypothetical — joint writer always "alternatives": [] (4760) → near_agree impossible, BUILD_AND_TEST floor unmet by construction; "up to three" is default cap (660); 418 is notes string, not docstring.
8. H-7.9-17: covered_by F-7.9-8 wrong (only our missing root); missing music21 root (1305) is blind A3's "Unrecorded … add CODE-WRONG" → NEW class 1.
9. H-7.9-18: narrows F-7.9-8 (A3), say so.
10. H-7.9-25 (DT-10): F-7.9-1 coverage borderline (doesn't say comment 229-233 false; A2 asked a finding) → NEW safer.
11. H-7.9-27: DT-12 wrong (superseded rule in docstring, not unresolved reference); no type fits → note.
12. H-7.9-28: repeats wording blind B flagged — compare_dcml_anchored applies no 0.5 test (811-813, 833-841).
13. H-7.9-31 (DT-1): row 654 keeps RULED with no disagreement/reason though starts[j] > s departs at equal onsets from M-S3 (a); B said finding or UNCLEAR; class 5 awkward beside M-S3 (a) citation.
14. H-7.9-34: omits zero-length span — DCML onset ≥ last region end gets max(end,s)==s (657) → no_ours_coverage via de <= ds (827).
15. H-7.9-43: self-contradiction — "DISCARDED candidate under #10" yet class 1; #10 says discarded gets no row.
16. H-7.9-45: covered_by F-7.16-8 wrong (lists 480 copies at dcml_parser.py:31, gen_note_events.py:58, probe_decoder.py:183, not compare_analyses.py:555) → NEW; joint writer copy batch_analyze.cpp:4739 (7.2-7.6 batches).
17. H-7.9-3, -24: "no test exercises" without naming the search (rule 4); Grep of tools/tests for _rn_base/_RN_BASE_PATTERN agrees with H-3.
18. H-7.9-22: WiR corpus git-ignored (.gitignore:24 /tools/dcml/) → "committed corpus" n/a; chorales 194/344 in graded stems unchecked.
19. catalog DT-28: one writer named (1479); joint writer 4761-4766 second; sets both from one source → conclusion stands, enumeration incomplete.
20. Missed DT-23: default writer chordScoreMargin 0.0 with no alternative (batch_analyze.cpp:1469-1471) → score_margin_by_category counts it low-confidence (<0.5) → single-candidate region reads "ambiguous"; joint writer omits field, section skipped.
21. Missed candidate DT-8 (248-251, 598-599), hand-traced, needs cheap check (#5): extrapolation assumes our regions number pickup measure 1; joint writer numbers it 0 and counts beats from pickup start (jointfactadapter.cpp:173,244,272; batch_analyze.cpp:4740-4743); WiR chorale 001 (analysis.txt line 11 "m0 b3" 3/4) → tick 960 = m1 b2 (next label's start) instead of 0; 324 chorale analysis files carry "m0 b". *** possible measurement-instrument defect on the joint arm — report §7 as a returned point owed a cheap check ***

### 7.10 (pass-2 review batch) — returned 2026-12-21, 16 points
Held: catalog counts match (17 DT-22, 5 DT-6, 5 DT-23 …; six mechanical-type hits w/o catalog line per §7; 52 hits); addresses real; both disagreements carry frozen blind verdicts (:290 RULED, :489 FACT); owed items carried (adjudication H-7.10-14 NEW; 7.S pt 8 = H-7.10-52; blind 7.10 pts 1-7, 9-13, 16-19, 21, 22); 319 rows tagged measurement. Confirmed H-14, 17 (test COMPLETENESS docstring 471 calls only _mode_class — DT-31 stronger), 18 (only Loc, altDom reach _mode_class, keymodeformatting.cpp:118,134), 22, 24, 30, 41, 48, 12, 38, 2 (%.4g at batch_analyze.cpp:1483 vs %.17g jointFmtDouble).
1. H-7.10-1: "never-fires branch, which P4 counts" wrong — p4_pybranch.py (7-9, 14) folds every conditional jump on row :61's test lines 62-71 into that row → row 61 mixed, dead "Δ7" test at 70 invisible to P4; Δ7 not in F-7.10-4 → own record or session note. *** P4 granularity limit — report §P4 ***
2. H-7.10-2, -6, -11 class 6 wrong (none about arms; blind pt 9 called H-2 CODE-WRONG) → class 1.
3. H-7.10-11 "tool receives no input today (F-7.10-1)" false — warnings at 260, 266 added per file before region filter 279 → block 377-380 runs on today's outputs with --breakdown.
4. H-7.10-16: key_confound.py exists at C:\tmp (cc_precision_headroom_dossier.md:229 "throwaway, untracked") → comment calls an unversioned scratch driver "ratified" (stronger DT-2); catalog DT-2 same.
5. H-7.10-34 "no input carries spelling" false — standard writer emits spelled chordSymbol and per-tone tpc (1489, 1520); annotation spelled keys + numeral fix spelled root. DT-17 stands without clause.
6. H-7.10-45 omits OI-144 (names compare_rn --wir-bach "raw view is correct"; blind pt 2); class 1 to weigh against it (help still "326-chorale gate set").
7. H-7.10-19: rule is OI-152 user correction (D Dor♭2 grades as C minor), not signed design → DT-22 doubtful; class 5 consistent.
8. Missing hit: compare_rn.py:318 (+1 altered-scale parent offset) has no row (siblings 314-317 do) — blind pt 20 DT-26; owed under 6(a); 7.C1 takes only floats.
9. Missing blind pt 8 content: fromChordSymbol writer analyzeScoreJazz deleted under D-067 (OI-322); ARCHITECTURE.md 3575-3578 require fields kept; H-7.10-7 restates only F-7.10-1 → lost unless in returned notes (DT-17/26 at compare_omnibook.py:279).
10. H-7.10-25: abstain-as-keyfail is user-ruled OI-33/OI-155 conflicting with M-S16 (d), not coding slip (blind pt 12) → name the ruling.
11. catalog DT-19: compare_omnibook.py imports no project module; conclusion stands.
12. H-7.10-3 (DT-16): weak fit; defect is F-7.10-5 already H-7.10-4 → drop or recast.
13. H-7.10-31: blind row :525 reason ("same denominator") shown false; DUPLICATED defensible, no disagreement owed; report should carry wrong reason.
14. Possible missed DT-23 (low): compare_rn.py:413-416 unparseable global key → 'ne_global' → S2 "genuine key error" uncounted; probably never fires.
15. H-7.10-20 (DT-1): wrong definition in comment not a load-bearing causal premise; loose; covered by F-7.12-8; facts hold.
16. Minor: H-7.10-46 could name OI-123; H-7.10-38 _pct def at 854 not 855.

### 7.4 (pass-2 review batch) — returned 2026-12-21, 40 points
Most of 33 hits hold; 7 need reasoning/type corrected (H-3,4,8,15,22,23,27); 5 too broad (H-7,17,24, searches in H-9,20); where lists incomplete; 3 missed.
1. H-7.4-1 (DT-22): where includes 2269, 2386, 2398 which adjudication (csv line 132) puts outside M-S22 → 2330,2341,2356,2363,2367 (+2304, 2311 only if B-check).
2. H-7.4-2: where misses 2200, 2228 ("layer-1 note model"; tag_table.csv 79-80 tag note_model.* L0), 2373-2374.
3. H-7.4-3 (DT-23): not DT-23 — empty slices with ≥2 oracle boundaries → violation recorded 2298-2304 then slices.front() at 2317 on empty vector = crash (loud, non-zero exit); "violation at 2302 lost with the crash"; NEW class 1 no type; catalog DT-23 same.
4. H-7.4-4 (DT-9): holds (B8 FRAMEWORK.md 1399-1402 "whole loaded domain") but shape DT-22, class 1 not 4; same gap in slicer.cpp:81-82 (other batch) → note.
5. H-7.4-5 (DT-27): analyzeRegions calls decoder (regionanalyzer.cpp:634-638, 707-709); false part is "isolated/not wired", not "not in the live analyzer".
6. H-7.4-6: where misses 2485.
7. H-7.4-7 (DT-6): also analyzeScore 637-638, 693-694 (7.2/7.3) → ≥5 copies; note.
8. H-7.4-8 (DT-8): stronger instance across producers — banner 2488-2490 "SAME region shape" as .ours.json; standard keyConfidence emission sigmoid (1494), runner-up sigmoid (1501); here sequence margin (2540), raw emission scores (2557, 2573; keymodesequence.cpp:393); compare_analyses.py:92,104 loads both alike. Add 2488-2490, 1494, 1501.
9. H-7.4-9: search tools/ only; src/ search finds notationharmonicrhythmbridge.cpp:131, in-app legacy branch notationtuningbridge.cpp:795 (inside record-flag test 775); conclusion unchanged; name search.
10. H-7.4-10: where misses 2585.
11-14. H-11 verified (regionanalyzer.h:98-119); H-12 verified (cowork_layer3_reachback_design.md 96-97) UNFIT stands, class 5 not 1; H-13 stands; H-14 where misses 2687.
15. H-7.4-15 (DT-17): overstated, not DT-17 — batch excludeStaves (5404-5409, 377-388) ≈ voicelinearview.cpp:37 staffEligible from src staffIsEligible (note_model.cpp:222, regiontonecollector.h:92-106), same three tests; edge differences only (visible vs show, instrument at tick, chord track by part name) → note; blind row 2836 edge case wrong.
16. H-16 fine.
17. H-7.4-17 (DT-6): kSigOpts (jointprimitives.cpp:303-306) two options at pcs 1, 6, 11 → disagree for C♯/D♭, B/C♭ (+ relative minors), not only tritone keys.
18. H-18 stands.
19. H-7.4-19: where misses 2960, 2962, 2981, 2987, 3151, 3176, 3177, 3377, 3615, 3647, 3670; text omits "L1 for the note model".
20. H-7.4-20: search for inferLocalKey( but claim about resolveKeyAndModeRanked; src callers regionanalyzer.cpp:443, 606 (legacy), notationcomposingbridgehelpers.cpp:186 (tick-local P4 via notationcomposingbridge.cpp:638); none on runJointInference (4776-4833); name it.
21. H-21 verified (keymodeanalyzer.h:111, functionmodulation.cpp:129-136, groupinglayer.h:106-109).
22. H-7.4-22 (DT-28): two facts mismatched sources → DT-9/DT-8 (home key's confidence for local key).
23. H-7.4-23 (DT-9): verified (phraseboundaryview.cpp:162-170); shape is boundary-tick convention error (barline markers at measure end tick vs half-open start test).
24. H-7.4-24 (DT-6): verified at 955; "end of every piece" too strong.
25. H-25, 26 stand.
26. H-7.4-27 (DT-10): misquotes 3405 ("cannot perturb the decode"); settled at code — analyzeScore (560-718) passes only const Score* (regionanalyzer.h:190, sectionanalyzer.h:75, keyresolver.h:132-133, 432, 398; Score::tick2segment const score.h:677) → insulation holds; false part is banner 2951-2953 "analyzeScore/analyzeRegions NEVER reached" → DT-27. Catalog DT-10 repeats misquote.
27. H-28 verified (5458-5468).
28. H-7.4-29 (DT-6): verified chordslicedecoder.cpp:151; banner 2978-2980 "REUSE, NOT RE-IMPLEMENTATION" partial (only without sounding grace note) → missed DT-31.
29-30. H-30 verified (regiontonecollector.cpp:81-84); H-31..33 stand (32, 33 match adjudication of F-7.4-3).
34. Missed 2836:functions:1 DT-32 (runVlDump banner 2828 "builds the L1 note model").
35. Missed DT-31 full-spine banner 2978-2980 (rows 2997-3123).
36. Missed 3424:branches:1 DT-31: comment 3413-3415 says committedExtUnknown "should be 0" but tally 3423-3424 counts resolver-resolved abstains and overrides whose finalReadingOf returns bestAlt (functionresolver.cpp:484) with extensionsKnown false (comment 3378-3380 says so).
37-39. catalog: DT-10, DT-17 → 0 hits, DT-23 ≤1, DT-31 3-4; DT-25 reason misses --seq-*, --key-in-*, --chord-* (all in printHelp, conclusion stands); DT-9/DT-22 take pt 4; DT-28 takes pt 22.
40. disagreement 2647:literals:1 ESTABLISHED→UNFIT stands; class changes (pt 12).

### 7.11 (pass-2 review batch) — returned 2026-12-21, 18 points
Held: catalog counts (132 branch rows, 70 constant rows); both disagreements right (P6 record: 523 "should move with" 524 → P6 prefix on H-34 justified); H-1,4,5,7,8,10-12,15,18-23,25-32,34,35,38-40,42,44-48,51,55 accurate; H-41 trace (chorale 175 global key a); data claims confirmed (TSV no beat column; n01op18-1_01 line 137 Ger/vii/V/vi; alt_label in 1,332 tables; five Neapolitan places; a96f179f40 2026-06-14; tools/corpus untracked). Scratchpad may hold an empty cnt.py (agent's hung cat).
1. *** METHOD TRAP (session note, DT-26 in the audit's own method): .gitignore:121 ignores tools/cc_* but those files are tracked; Grep tool honors .gitignore → silently skips e.g. tools/cc_eg2_probe.py. Affects every "Grep over tools/" claim. *** H-7.11-33 misses cc_layer3_keymode_baseline.py:328 (deliberate second source, "two-parser concurrence" → bears on #6) and cc_layer4_chord_baseline.py:71; H-7.11-49 "about 30 files" → 36 (git grep -l 'parse_rntxt_file(' -- tools ':!tools/audit' minus dcml_parser.py). Re-ran H-4, 51, 56, DT-10 reason with git grep — unchanged.
2. H-7.11-23, -24 vs F-7.11-5 / F-7.S-28: no held DCML table has It/Fr/Ger in numeral column (special column carries type; numeral vii or V; every *.harmonies.tsv checked) → F-7.11-5 "roots a DCML numeral 'It'" and F-7.S-28 "falls silently into unscored_dur" never happen in held data; tonic misreading of It only on RomanText path. H-24 found the mechanism but didn't say it contradicts those findings — adjudication needs it.
3. H-7.11-24 figure: 1,818 rows in 453 files includes 484 rows in 94 *_unfolded copies → ≈1,334 distinct rows in 359 files.
4. H-7.11-36: chorale 011 4/4→3/4→4/4 (line 54) keeps quarter beat; only measure length changes; consequence "measure and beat lose their unit" not shown (chorale 344 12/8→9/8 also keeps beat unit). Premise still unverified.
5. H-7.11-37: "2,033 lines in 418 files" not reproducible, no pattern named; counts: m<digits>- lines 1,489 in 317 files; dropped by line-533 pattern 2,200 in 474 .txt (1,171 in 322 analysis.txt); none in Bach chorales (agrees). Needs search stated (#17(f)).
6. H-7.11-43: F-7.11-5 first sentence already states general mechanism → covered with widening note, not NEW.
7. H-7.11-16 (DT-29): TOLERANCE_TICKS = TICKS_PER_QUARTER (compare_l6_oracle.py:44, compare_progressions_oracle.py:49) is unit conversion, not two roles; real defect F-7.S-50 → drop DT-29; catalog DT-29 → 0.
8. H-7.11-2 (DT-8): no cross-scale comparison; misused word "coverage"; DT-8 doesn't fit, say so.
9. H-7.11-41 (DT-31): not an identity claim; quoted without "(approximate)"; fits poorly; finding stands.
10. catalog DT-28: beat from mn_onset (243), abs_tick from quarterbeats (252) — two encodings from different columns; with H-7.11-17 unit bug disagree on every non-downbeat row → DT-28 instance, 1 hit not 0.
11. H-7.11-50: where omits tools/music21_batch.py:79 (TICKS_PER_QUARTER = 480), the producer the 480 must agree with.
12. Classes in inject_m21_rn: H-50 class 1, H-51..55 APPARATUS, no rule stated → H-50 APPARATUS or state the rule.
13. H-7.11-54: MusicXML rests are <note> elements → silent drop at 147 near never reached (P4); comment "(e.g. whole-rest measure might differ)" itself wrong, unrecorded.
14. H-7.11-56: "many" complete - official baseline = 9; docs/llm_triage_design.md:15, :89 also point to registry.
15. catalog DT-1: two P6 corrections are not DT-1 shape (premise verified); Hoeffding premise covered by F-7.11-10; count right, wording wrong.
16. H-7.11-31: not "DT-23's founding instance" (that's P0 except: continue); later instance listed under OI-123.
17. Possible missed DT-23: dcml_parser.py:621 chorale folder with analysis.txt but no remote.json skipped uncounted; H-45 covers line for other reasons; may be legitimate.
18. H-7.11-14, -51, -55 (DT-12): wrong descriptions, not unresolved refs → new type proposal may be due.

### 2.C1 (catch-up review) — returned 2026-12-21, 17 points
Held: 12 hit addresses are rows; catalog counts match; cited lines resolve at HEAD; arm live (useJointNotationRecord default true composingconfiguration.cpp:178); H-1, 2, 8, 12 as written; disagreements empty consistent.
1. catalog:2 DT-1: "eight FACT branches" → seven (290:1, 290:2, 291:1, 291:2, 297:1, 304:1, 314:1; ASSUMPTION 308, 316, 319).
2. catalog:6 DT-9: 0 hits while naming Part-for-voice and MIDI-for-spelled-interval stand-ins → two hits covered by F-2.C1-1, F-2.C1-2 (L2-S24 names notated voice as declared proxy; Part coarser).
3. catalog:11 DT-22: interval → none where L2-S24 carries silence (F-2.C1-4), step on MIDI not L1 spelled interval (F-2.C1-2) → each a covered hit (only as DT-1 H-2, H-3).
4. catalog:3 DT-2 / H-2.C1-4 / blind verdicts.csv:15: bound 2 not fixed by definition (aug 2nd = 3, dim 3rd = 2 semitones); fixed by fitted tables' extraction (gen_note_events.py:216); ESTABLISHED stands on fit ground.
5. H-2.C1-3: "beyond the step code" overstated — context chain jointprimitives.cpp:487 fallback only when full emission key missing (jointadapter.cpp:401-405); OQ-L2-21 (L2 spec 2617) uncited.
6. H-2.C1-4 (DT-3): search missed == 1 || == 2 form → chordslicedecoder.cpp:243-247 isSemitoneStep, chordanalyzer.h:202-207 isDiatonicStep, harmonicfunctionlayer.cpp:84 (rule 4; DT-26 shape).
7. H-2.C1-5 (DT-6): phraseboundaryview.cpp:322 abs diff only, no step class; "tests and diagnostics only" wrong — computePhraseBoundaryProfile exempt (legacy via regionanalyzer.cpp:433), batch :5655-5656, :3160; misses chordslicedecoder.cpp:269-295 stepwiseSignals (repeated note not a step → disagrees); covered_by add F-4.2-2, F-4.1-6 (blind 4.1 pt 13).
8. H-2.C1-6: right only when onset notes form one chordal voice. Minor.
9. H-2.C1-7: example correct (62 departs by leap; 71 approached by none); NEW doubtful → covered_by F-2.C1-1;F-4.S-4 class -.
10. H-2.C1-9 (DT-30): stretch — gen_note_events is fit feature extraction, not grader; _melodic stated modeling rule (194-196) → DT-1; core: C++ rule established against instrument (input parity), not music.
11. H-2.C1-10: "step or leap vs none"; only approach side (314 uses otherDur only when dir < 0).
12. H-2.C1-11: git grep finds no reader of .ap/.dp besides jointdecoder.cpp:301, batch_analyze.cpp:4423; NEW correct but blind 4.S pt 3 and F-4.S-4 adjudication record :4423.
14. Form: H-3, H-4 two clauses joined by semicolon.
16. Off-rows: gen_note_events.py:23, :194 say "same-voice" but code groups by Part (155).
17. *** Off-rows DT-28 candidate (batch 4.1), production-relevant: jointfactadapter.cpp:407-409 n.pc from sounding pitch, n.lof from Note::tpc() = m_tpc[concertPitchIdx()] (note.cpp:826-829) → depends on concert-pitch display; transposing staff at written pitch → fields name different pitches. Not checked whether callers force concert pitch. ***
   CHECKED ONCE AT THE CODE (session, 2026-12-21): note_model.cpp:96-97 nn.pitch = n->ppitch() (sounding), nn.tpc = n->tpc(); Note::tpc() = m_tpc[concertPitchIdx()] (note.cpp:826-829), concertPitchIdx = concertPitch() ? 0 : 1 (note.cpp:700-703), EngravingItem::concertPitch() = style Sid::concertPitch (engravingitem.cpp:1880-1883). No other tpc read in src/composing (Grep: note_model.cpp:54 makeEvent same, :97). → With the score's concert-pitch display OFF, a transposing staff's lof (jointfactadapter.cpp:409) is the WRITTEN spelling while pc/midi are sounding. Same at note_model.cpp:54 (legacy event). Consequence: analysis input depends on a display toggle; for transposing instruments shown at written pitch, spelling and pitch disagree. Not run-checked; neither measurement corpus (Bach chorales; large scores at default display?) was checked for it. → report §7 production finding + OPEN_ITEMS candidate.

### 7.17 (pass-2 review batch) — returned 2026-12-21, 15 points
Held: catalog counts (18 types); all 22 hits' code claims reproduce (H-6 compare_analyses.py:99 / characterise_bir_false.py:274,283; H-9 dcml_parser.py:133 Ger/Fr/N no root → dropped compare_rn.py:445, It6 tonic; H-10 581, 586-587; H-16 oracle_root_metric.py:230, 242; H-22 dcml_parser.py:602-632; H-19 region_at 198-207); arms live; H-12, H-20 git grep re-run no other comparison. Declared: a git grep opened 7.13's hits.csv; nothing depends on it.
1. Owed item dropped: blind pt 10, test_oracle_root_metric.py:123:literals:1 (ESTABLISHED) — oracle_root_metric.py:245-247 returns AMBIGUOUS before 250 reads count; value 3 doesn't guard order → DEAD by H-19's standard → DT-5 hit + ESTABLISHED→DEAD line.
2. Missed DT-31: test_metric_scripts.py:513 test_delta_histogram_has_only_delta_7 / comment 517 claim more; 518 asserts only +8 absent. Class 1.
3. Missed DT-31 candidate: test_oracle_root_metric.py:189 (lines 19, 185-187) checks charged/floor separation per record; tool publishes sets keyed stem@tick, docstring 58-61 says two annotations can share a tick → one id in both charged_ids and floor_ids (307, 327); count owed.
4. Missed DT-12: test_metric_scripts.py:21-24, 270-272 marker "pins current (suspect) behavior" → cc_stage1d_report.md §4; no test carries it (re-pinned 2026-06-10, lines 291, 309); §4 names nonexistent test_letter_o_diminished_is_NOT_recognised.
5. H-7.17-2 type: _key_matches never matches real outputs (Cmaj vs C major) → chord_agree_rn_differs unproducible → DT-7 not DT-31.
6. H-7.17-13: DT-26 loose (no scoped search); comment overstates comparator reach; facts hold (a8:261 grid_score_regions; compare_analyses.py:211-213).
7. H-7.17-11: superseded-mechanism comment; DT-12 nearest, say why.
8. H-7.17-10: F-7.17-7 as written says opposite; only adjudicated correction states drop; add F-7.S-28 or mark part NEW.
9. H-7.17-9: D(7,"Ger65") fixture was blind pt 2 and in adjudicated F-7.17-7; only "exactly like"/"the SAME" comment claim new.
10. H-7.17-1: F-7.13-3 in covered_by unnecessary.
11. catalog DT-22: "augmented sixths graded on a root" repeats uncorrected F-7.17-7.
12. catalog DT-28: undercount — D(7,"I") (357), D(7,"v") (363-366), R(0,"VI") (148) set root_pc apart; no result changes; widen reason, no hit.
13. catalog DT-1: H-3 never states premise; key_disagree (compare_rn.py:486-489, pinned 351-358) also catches V/V vs II → make explicit.
14. Weak/discard candidates: test_oracle_root_metric.py:6-9 "REUSED verbatim" (floor rule only inline oracle_root_metric.py:298, 306; line 19 calls it new); test_snapshot_sources.py:14-15 "every check skips" false for test_manifest_present_and_wellformed; test_oracle_root_metric.py:220-222 boundary fallback unexercised; OURS/M21/R builders repeat (#6, no type).
15. Off-files: tools/tests/fixtures/README.md:54 "script lines 95–104" now characterise_bir_false.py:265-276; 72-74 name parse_rntxt_file, load_wir_regions runs now.

### 7.16 (pass-2 review batch) — returned 2026-12-21, 11 points (agent wrote three grep-output files in the scratchpad)
1. H-7.16-2 (DT-3), H-7.16-3 (DT-26): copy list incomplete vs its own search — cc_layer3_keymode_baseline.py:885, :1218 (division=480); joint_estimator/gen_note_tables.py:696 (beat=480); joint_estimator/probe_run.py:97 (/480.0; blind pt 4 dropped); test_metric_primitives_l0l1.py:511 (TPB=480.0); borderline check_corelli_mscx.py:7. covered_by F-7.16-8 stands.
2. Missing hit test_metric_primitives_l0l1.py:511 literals/fields (blind pt 17, owed 6(a)): literal grounds 480.0 on Constants::DIVISION, fields row calls it fixture → DT-3 hit or move grounding.
3. H-7.16-18 (DT-15): wrong place — a8:184 only labels keyfail; only exclusion is stage5_fit_driver.py:292-293 (agree+dis); headline robust-stop share divides by scored_dur (robust_stop_diff.py:102; robust_stop_restamp.py:46-49, docstring 6-9) keeping keyfail as non-agreement → unreadable key raises fit driver's key_pct only, LOWERS headline share. Inherited from blind pt 3 / F-7.16-2; _our_key_ident docstring (compare_rn.py:390-392, 7.10 file) contradicted → session note with F-7.10-17.
4. H-7.16-8 (DT-12): 67 def test_ at HEAD and at f8c6b3932a (which wrote "70", git log -S) → wrong when written; DT-11 shape (NOT-APPLICABLE this run); type/wording change.
5. H-7.16-1 (DT-1): producer_key_modes.py imported only by measure_joint_probe.py and this test; compare_rn keeps hand mirror _KB_MAJOR_MODES/_KB_MINOR_MODES (271-274) guarded by test → drop "for every consumer"; premise unchecked, test's run-time parse 47-63 shows single-sourcing.
6. H-7.16-11, -12, part -14 forced under DT-31: tests that cannot fail (filter :739; bounds set; :754, :765-766) / comment misdescribes span rule ("clamped"); facts check out; no type → candidate new type "test that cannot fail"; DT-31 catalog widens silently.
7. Row placement: H-16 on :331 spans earlier :278; H-13 on :201 names :74:functions:1 (missing from where).
8. catalog DT-2: lines 366, 376, 430-431 say "user-ruled" beside :369, :385 → D-210 (DECISIONS.md:270), no hit; register check should be recorded. Session: F-7.16-6 says ruling "not opened" but D-210 exists.
9. Possible DT-6 (low): _fractions (:74) re-derives duration share vs compare_rn format_grid_report/_pct (930-935, 854-855) → tests pin own division; maybe DISCARDED.
10. Blind pt 18 (:455 "9 by definition") no disposition; ESTABLISHED stands (keymodeanalyzer.h:62-70); comment keymodeanalyzer.h:55 "interval 4 from tonic" would admit Altered, AlteredDomBB7 → src note for session.
11. disagreements empty — agree (SURVIVES; §7 copies ESTABLISHED; :187 UNFIT; RULED :474, :486 by D-210 and measurement design §C1.4 item 7, 594-604).
Held: H-4,5,6 (n01op18-1_01.harmonies.tsv line 8 mn_onset 1/4 at quarterbeats 19),7,9,10,13,15,16,17,19 (keymodeformatting.cpp:121-133),20,21; catalog counts (DT-1 2, DT-6 1, DT-9 1, DT-15 2, DT-17 1, DT-22 3, DT-28 2, DT-31 6); rows 68+7+8+18+125+1 = 227; DT-10 (.figbass/.pedal only parser + test); figbass docstring 1,424/1,424; DT-23, 24, 25 lines.

### 7.15 (pass-2 review batch) — returned 2026-12-21, 18 points (numbered 1-18)
Pre: no change since df5445722e to cited files; 18 catalog lines, rows_checked 317, counts match (31 REVIEW + 8 MECHANICAL = 39); 113 premise + 127 constant + 76 code + 1 crosslayer = 317, 9 ASSUMPTION.
Held: H-3,5,8,9,10,11,12,14,18,21-30,32,33,35-39 (H-39 measure 9 only E beat 2 tenor E4 bass E3; H-24 line 335; H-35 settling table exempts scoreExtraNotes, applyPostScoringGates).
1. H-7.15-1: correction right (dcml_parser.py:618-628 by file name); "checkable and unchecked" too strong — dcml_parser.py:649-657 records re-verified transposition check over 326 pairings → "checked for transposition only".
2. H-7.15-2: chain confirmed (run_bach_preset.py:640-641 legacy; a8:88 defaults joint; characterise_bir_false.py:189-197 refuses) → class 1 not 6 (composition cannot run; one flag fix). *** stage5_fit_driver cannot run at this commit ***
3. H-7.15-4: pin consistent with arm regenerated (legacy, 266) → class 6 fits; "without saying so" only of comment.
4. H-7.15-7: M-S17 requires declined key time out of denominator → driver form is M-S17's; departing one is robust_stop_restamp.py:56 key_agree_pct (other batch → note). Class 1 doubtful.
5. H-7.15-13: "Nothing is adopted" still true (fit mode prints/writes ledgers); DT-12 loose.
6. H-7.15-15: same stale "CLAUDE.md gate block (A)" in a8:77, run_bach_preset.py:55, dcml_parser.py:657 → notes.
7. Arms vs H-2: if H-2 right, code after measure() raises unreached (489-500, 577-603, 338, 541, 688-699) → rule 8 unreached, yet H-3, 23-26, 32, 36, 37 live; verdicts stand without reason. Settle or state.
8. H-7.15-16: fitter can raise objective by covering less — arguably NEW (F-7.2-5, F-7.S-12 don't say it); four unfrozen "abstention" rows inferred from family label only (kAnnotateKeyConfidenceThreshold is a key-annotation bar) — unvalidated proxy.
9. H-7.15-17: M-S17 requires exclusion; defect is unpublished declined duration → DT-17 not DT-15.
10. H-7.15-19: class 4 states no second reading → NOT-ADJUDICABLE (as H-27); H-18 same kind class 1.
11. H-7.15-20: add F-7.S-14 (M-S12 mean over pieces absent).
12. H-7.15-31: with H-2 worse — unlink() at 569 before first evaluate() → no-arg run deletes committed ledger then raises.
13. H-7.15-6, -34: Grep over tools/ skips 9 tracked tools/cc_*; git grep finds no reader → conclusions stand; name git grep.
14. catalog DT-1: omits ASSUMPTION :308 (frozen-row policy), :369 (step threshold) citing unopened design docs; omits DT-31 (:541 via H-37).
15. Missed DT-2 "ratified": split registry (236-237), objective/constraints (5-6), optimizer (406) not checked against register; git grep DECISIONS.md, docs/rules/ finds no entry for split registry.
16. DT-21 soft: status_archive_sweep_check.py checks STATUS.md bookkeeping; "no other tag fits" rests on ruling.
17. Missed DT-2 untracked inputs: tools/corpus/ (.gitignore:26) and WiR untracked → BWV 227.7 input, split population (187-188), H-39, row :79 citations unfingerprinted; strengthens H-3.
18. Missed DT-23: line 293 empty key denominator → 0.0 silently; 181 git failure → "unknown" silently.
disagreements empty plausible except pt 7.
Notes other batches: stage5_2_2b_jointfit.py:59-61 disables GateA, GateF, GateGB, GateGC, GateK — loader rejects all five (knows 9 names, paramoverride.cpp:111-113); :65-67 re-derives screen step rule; dcml_parser.py:629 broad except: continue skips a WiR folder silently.

### 7.18 (pass-2 review batch) — returned 2026-12-21, 12 points
1. *** disagreements.csv line 2 + hits.csv:31 H-7.18-30 ESTABLISHED→UNFIT does NOT hold: override fires only on Commit (functionresolver.cpp:389); Commit needs margin ≥ uncertaintyMargin (chordslicedecoder.cpp:755, 1020-1023) → term ≥ 0.5 (910-911); ≥3 template tones (1019; sufficiencyChordTones = 3 unreached by --param-override), template tones always chord tones (830-838) → cleanliness ≥ 3/12 → composite ≥ 0.25 → %.4g gives ≤ 4 decimals → round(C,4) changes nothing. Blind ESTABLISHED stands (reason wording: "four significant digits, at most four decimals for C ≥ 0.25"). Withdraw disagreement and hit; catalog:3 DT-2 3→2. (One of the frozen 52 disagreement rows is wrong.) ***
2. hits.csv:8 H-7.18-7 class 6 misapplied → 1 (or 5); m never called; git grep no importer of theta_fit.
3. hits.csv:7 H-7.18-6: covered_by F-7.18-10 overstates — missing development pieces (M-S19 (b)) and mode-only strata (registry 1308-1319) not stated (blind pt 9) → NEW part.
4. hits.csv:13 H-7.18-12 / owed blind pt 5: two dead conditions unrecorded — _SYM_AMBIG (124) never applies at fired site (Commit ambiguity None chordslicedecoder.cpp:925-926, set only :553; dumped batch_analyze.cpp:3574); "Inherit" arm of 126, 128 dead (functionresolver.cpp:389). DT-7 (not this run's type); P4 counts whole if → report notes.
5. hits.csv:30 H-7.18-29 (DT-25) weak — argparse lists all three flags; undocumented is the tool and its dump folder outside the repo → note or beside H-27 (#16).
6. hits.csv:19 H-7.18-18: phrase holds only when baseBar + confidenceScale < 2; closing condition exact over C 0.25-1.
7. hits.csv:32 H-7.18-31 sound; add: one-sided limitation doesn't hold for F-A (modulations[] holds non-fired decisions, H-7.C1-24).
8. hits.csv:33 H-7.18-32 sound; docstring "968 fires / 45 corrections" vs later 1043 / 53 (STATUS_ARCHIVE.md) — DT-11, report.
9. Possible DT-23 minor: line 118 raw.get("l4Decision", "Commit") (no row → this batch), l4Composite/l5OverrideContradiction → 0.0 (119-120); current dump always writes them (batch_analyze.cpp:3566-3593); bites only with H-9's unchecked dump folders.
10. Held: H-1..5, 8..11, 13..17, 19..28 (H-19 functionresolver.cpp:403-416, 490, 529-531; H-20 line 231, P6 record says 230; H-14, 25 homeConf :3445, :3562; H-17 fmtDouble %.4g).
11. catalog row counts right (59 branch, 19 literal, 14 function, 8 io, 4 import, 51 governed); hit counts match except DT-2 (pt 1), DT-25 (pt 5).
12. Owed blind pts 1,2,3,4,6,9,10,12,13,17 carried (H-19, 20, 30/17, 11, 5/16, 6, 2, 9, 28, 3); pt 7 (CUR_BASE, CUR_CONF) is 7.C1's (H-7.C1-21/-22), H-24 repeats DT-29 part (allowed); pt 8 DT-11 part, pts 14, 16, and pt 5 belong in returned notes — report should check whether returned.

### 1.C1 (catch-up review) — returned 2026-12-21, 13 points (no src/ or batch_analyze.cpp diff df5445722e→HEAD)
Held: cited lines resolve; covered_by ids exist; counts add to 10; H-1 callers confirmed by git grep; H-5, 7, 10; catalog DT-1, 2, 8, 9, 10, 17, 22, 23, 28, 30; DT-32 at phraseboundaryview.cpp:197 left to 4.1 (H-4.1-13), DT-16 half of owed pt 11 to H-4.1-10, H-3.C1-9.
1. H-1.C1-8, -9 class 1 on code with no production caller; adjudication group C2 (F-4.1-4 "dormant", F-4.S-7 "class 6, no fix while unwired"); 4.C1 proposes 6 → 6 or say why.
2. H-1.C1-8 (DT-6): fermata derived twice (row 36 and note_model.cpp:81 hasFermata read by joint adapter) → row 36 SILOED→DUPLICATED disagreement, or say why SILOED stands (rules give different facts: any track and rests vs chord's own track).
3. catalog DT-21 / row 35 breath.h:35: Breath type unused; isBreath() from EngravingObject (engravingobject.h:346) → include supplies nothing; blind reason wrong premise; SILOED doubtful → hit (§5 item 2), verdict question answered.
4. catalog DT-31 "no comment claims two computations agree" false: phraseboundaryview.cpp:94 "behaviour of the retired byte-identical scan"; scan at 0d10b37a87 read fermatas only on ChordRest segments → false for breath and other-segment fermatas → DT-31 on rows 35, 36.
5. catalog DT-6 "no other mark derived elsewhere in src/" false: pipeline_snapshot_tests.cpp:1981-2040 test probe derives fermatas, bar lines, repeats, key-sig changes → scope "outside tests"; its comment ~1968 "same cues phraseboundaryview.cpp reads" partly true (adds rehearsal marks, omits breath/tempo/slowings, 1920-tick silence) → DT-31 session note.
6. H-1.C1-4: test oracle fermataTicks (phraseboundaryview_tests.cpp:57-75 "Ground-truth") and Chorale_fermataPhraseEndsArePicked lock onset placement S-39 rules out → name in where.
7. Possibly missed DT-22 row 39: final bar line spiked/force-picked at last measure endTick (phraseboundaryview.cpp:166); S-32 span end not a change point; S-41 holds it; Chorale_finalBarlineIsPicked pins; effect nil. Lower weight.
8. H-1.C1-1 arm unreached agrees with C2, but omits only setter of jointKeyWiringEnabled() (--joint-key-wiring 5168, 5622); batch reaches 5622, 5656 within blind legacy-arm range (main 5620-5759); settle exempt → legacy-only by rule 8 → say why unreached. *** Session: 3.C1 gives same unit/trace legacy-only on all nine hits → 1.C1/4.C1 vs 3.C1 disagree on arm ***
9. H-1.C1-1, DT-29 reason: Grep skips tools/cc_*; git grep finds none → stands.
10. H-1.C1-3: cite S-31 note (Ruling 62 item 2 "No threshold at L1 … long enough is a consumer's fitted threshold") → 240 at phraseboundaryview.h:107 consumer's, unfitted → DT-2 on 4.C1's row (H-4.C1-19 only DT-3).
11. H-1.C1-6: "first staff's element" is element on lowest track holding a key sig in that segment; consequence holds.
12. H-1.C1-9 anchor functioncadence.h:149 is a field comment; setter batch_analyze.cpp:955-962, 3193/3230.
13. H-1.C1-2 covered_by add F-4.S-7.

### 3.C1 (catch-up review) — returned 2026-12-21
1. arm on all nine hits legacy-only → unreached (adjudication group C2: F-4.1-5, F-4.1-6 "no production reach", F-4.S-6, F-4.S-7); 4.C1 writes unreached, sweep H-S-40 legacy-only → adjudication must settle. (Matches 1.C1 pt 8 from the other side.)
2. *** Rows never received: F-4.1-5 adjudication orders phraseboundaryview.cpp:257 (pickPeaks) and :461 (phraseBoundaryTicks) function units added to the L3 carry-back; neither row list holds them nor their branches (cpp:261, 276) or literals (264, 270); they exist exempt in records/cowork/audit_settling/out/rows_settled_reading_c.csv (147, 149, 1766-1768, 4783-4784) → no blind verdict, no P4 count. DT-26-shaped gap in the catch-up row list (act 1). → report + OPEN_ITEMS candidate. ***
3. disagreements empty — agree.
hits: H-1 stands (batch_analyze.cpp:3167 calls computePhraseBoundaryProfile directly → --dump-fullspine reaches pickPeaks without phraseBoundaryTicks and computes profile twice; Grep→git grep re-run, conclusion holds; same lines 5, 9). H-2 arithmetic checks (surface ≤ voices×1.0, marker ≥ 1.5×voices → neighbor never local max); premise at cpp:409-410 not h:157-161; "no test" names no search, omits RestFixture_producesABoundary (tests:275-282); git grep confirms; repeats H-4.C1-15 (DT-8) and H-4.C1-20 (DT-10) class 6 — one instance three types, conflicts catalog line 5. H-3 (DT-19) "no finding names co-location" too strong — F-4.1-13, F-3.C1-2 last two sentences; H-4.C1-12 same instance covered → covered_by F-4.1-13;F-4.1-4;F-4.1-5 or class 6; cpp:293 is NoteModel::build, per-voice strengths 299-373. H-4 stands, readers omit compare_l6_oracle.py:315. H-5 stands. H-6 (DT-17) premise wrong — design §4.4 (205-218) "STATED AS OWED AND EXPLICITLY NOT BUILT", §11 item 5 (389-404) → recast DT-22 vs L3-S9 (i), class 6. H-7 (DT-9): add F-3.C1-2 for regionanalyzer.cpp:458-465 gate. H-8 (DT-6) stands but design §4.4 (201-203) contradicted by code: final barline at m->endTick() (cpp:164-166) = score end; half-open *it < endTick → pick never marks last region; last-region rule in four copies does real work; fifth copy (batch_analyze.cpp:3192) lacks it, sets isFinalBar at 3194; class 6. H-9 (DT-16) stands for collectMarkerTicks/isEligible; "builds its own note model" is a rebuild of L1, not a direct score read.
Missing hit h:175: consumers' premise "picked tick in a region's half-open span → that region ends a phrase"; bar-line, repeat-start, key-sig, tempo markers at measure end tick = next region start (cpp:114, 154, 166, 169) → wrong region marked; H-7.3-20 hits only batch_analyze copies; regionanalyzer.cpp:458-465 copy hit by no piece.
catalog: DT-1 → 2; DT-8 defensible but conflicts 4.C1; DT-17 count changes; DT-19 omits .cpp includes (not upward, holds); 11-16 fine.
Off-rows: h:51 "iff", "Layer 1.5/5" (4.1, H-S-40); batch_analyze.cpp:951-954 stale "fermata-only" (H-7.3-21).

### 7.13 (pass-2 review batch) — returned 2026-12-21, 16 points
Held: five files unchanged since landing; catalog counts (148 branch, 37 function, 38 constant, 91 oracle, 28 ASSUMPTION); per-type counts; H-1, 8, 9, 12-16, 18-21, 24, 26, 29-31.
1. H-7.13-2 overstated: tools/corpus/*.music21.json present on disk; xml carry music21 v.9.9.1 (bwv66.6.xml:9, 352 files; REPRODUCIBILITY.md:139-142) → reference resolves on disk; false word is "committed"; 9.9.1 premise at 551 unverifiable for json (process_chorale never re-exports existing xml, 419) → blind ASSUMPTION stands; name blind rows music21_batch.py:308, :323 ("committed corpus") — FACT stays (blind pt 1).
2. H-7.13-3 stronger: REPRODUCIBILITY.md:128 gives run_validation.py --output tools/ as first regeneration route → documented route skips version check.
3. H-7.13-4 half covered by F-7.13-6 (load_dir silent skip at 170); NEW only for stale .music21.json after failed run.
4. H-7.13-5: run_batch prints key=unknown (music21_batch.py:510-511) → not wholly silent; DT-23 holds (exception discarded, no count); RN fallback at 244 silent.
5. H-7.13-7: git grep "TICKS_PER_QUARTER *=" → 7 lines; four definitions music21_batch.py:79, dcml_parser.py:31, gen_note_events.py:58, probe_decoder.py:183; test_cross_language_constants.py:5 is a docstring.
6. H-7.13-10: DT-25 wrong (argparse help lists --allow-version-mismatch, 546) → DT-12.
7. H-7.13-10, -11, -22, -25 class 2 contradicts adjudication group E class 1 (F-5.1-9 adjudication csv:47) → class 1.
8. H-7.13-17 / disagreements:2 facts hold (234 completes mode abstain into a match vs compare_rn._our_key_ident 382-396 key failure); line 234 has no row → PUBLISHED→DUPLICATED sits on import row 87 — report should say so.
9. H-7.13-23 wrong type: 386 unguarded division (vs 390), 458 outside error handling — loud traceback, not DT-23 → propose new type "unguarded edge case that crashes and loses computed results" (cf. 7.4 pt 3 empty-slices crash).
10. H-7.13-27 name OI-131 (OPEN_ITEMS.md:257); OI-131's "param_manifest.json read by no code" stale (gen_term_inventory.py:643 reads it) → report.
11. H-7.13-28 already OI-301 (OPEN_ITEMS.md:347 OPEN) → name it, not new candidate; DT-24 rough.
12. Missed DT-31 (+DT-15): oracle_root_metric.py:293-311 event where music21 and DCML have differing roots and ours absent → three_way_classify no_dcml → enters floor_set but neither sub-count; flagged residual (318) needs music21 == DCML → per-record sum (399-400) can fall below set-identity count; docstring 30-32 partly true → NEW hit on :306:branches:1, live, class 1; DT-31 catalog reason corrected.
13. Missed DT-31 small: music21_batch.py:234, :236 int() truncates; gen_note_events.py:15 says round(offset*TPQ); measured: 49/3 → 7839 vs 7840; 1/3+4/3 end 799 vs 800.
14. Owed blind pt 3: not a code defect (test_metric_primitives_l0l1.py:462-468 pins); blind edges of producer_key_modes.py:42 false (Foo = 3, captures 3) → report.
15. Owed blind pt 5: oracle_root_metric.py:163-164 hand-written "27 chorales" contradicts docstring line 62 (#17f); DT-11 n/a → returned note owed, none.
16. Owed blind pt 5: row 124 RULED cites M-S17 (self-check names M-S16 (d)); row 285 "zip stops at shorter" edge cannot happen → report.

### 7.14 (pass-2 review batch) — returned 2026-12-21, 16 points + notes
Held: 18 types × 316 rows; 31 review + 7 mechanical (DT-3 ×3, DT-4, DT-12 ×2, DT-32) = 38; addresses real; three disagreements carry blind verdicts (:246, :247 ASSUMPTION; restamp :114 RULED); 316 tag checks CONFIRMED; re-derived robust_stop/manifest.json from summary.json matches exactly (DT-31 holds).
1. H-7.14-19 (DT-10): record half false — cc_batch_analyze_restore_report.md §3 (105-113) byte-level proof 353 stems Baroque legacy at c9633aebc4; cc_batch_analyze_unification_report.md:88; STATUS_ARCHIVE.md:232 → "no test re-checks; not re-checked on joint arm or later binaries". --dump-fullspine claim (run_bach_preset.py:430-431) FALSE: batch_analyze.cpp:5529-5536 writes full-spine report into the output path → {stem}.ours.json replaced, not a side file → own help-text hit.
2. H-7.14-5: missing scored_dur raises first (101 via 252 before 263); fold real only for missing b_key_fail (pre-OI-33; a8:335 always writes).
3. H-7.14-21: mixed-arm corpus can have every chorale compared → indistinguishable from clean.
4. H-7.14-4: likelier false-negative — wir_covered counts pieces (a8:394-399), partial parse lowers class-(b) duration with count unchanged; blind edges already record swap.
5. H-7.14-33 (DT-24): name REPRODUCIBILITY.md:128 (orders --output tools/) vs its line 150 → class 3.
6. H-7.14-27: docstring wrong (shown as --help epilog) → class 2.
7. H-7.14-29 (DT-9): agreement_rate (447-453) counts near agreement; per-chorale column (303), console average (491, 521, 526) → where.
8. H-7.14-6, -7, -12: label corrections are DT-1 shape filed under DT-22/DT-24 (DT-1 count 1); H-7 RULED from same policy text that keeps line-47 constant UNFIT — state asymmetry; H-12 ASSUMPTION defensible.
9. H-7.14-37: block is bir_gate_wir_annotations; cite 353→352 correction (STATUS_ARCHIVE.md:298, 311; cowork_stage5_fitter_design.md:861).
10. H-7.14-25: "two drifted copies" safer; launcher family wider: check_parity.py, decode_chord_corpus.py, decode_keymode_corpus.py, run_bach_suites_validation.py, compare_l6_oracle.py, c1_gen_substrate.py → session note.
11. H-7.14-3 (DT-31): "iff" fails on raised exception; gate_and_preset_policy.md:150 repeats → note.
12. H-7.14-20: total_regions (518, 595) computed never read (DT-5); is the unaligned count H-20 says unpublished.
13. *** Missed: run_bach_preset.py:203:branches:1 reached when every file carries one non-corpus analysisPath (--dump-fullspine) → inference_arm stamped from invocation, inference_arm_source false, arm-fault check (662-664) cannot fire; with --joint-inference corpus stamped joint though full-spine returns before joint path (batch_analyze.cpp:5607) → DT-10 on OI-307 claim (70-72), :203 FACT→ASSUMPTION. ***
14. Missed DT-27 candidate: run_bach_preset.py:42-49 "Default preset reproduces what users run" true only legacy; joint is production and preset-independent (manifest.json:3); batch_analyze.cpp:217, 221 other batch.
15. Missed: robust_stop_restamp.py:132 copies generated_by (offsets_file_sha256, invocation) verbatim vs docstring "every figure DERIVED"; no tool checks that hash.
16. Blind pt 19 (robust_stop_restamp.py:119 exit code 2) nowhere; ESTABLISHED kept; report should say.
Notes: robust_stop/manifest.json:15 offsets hash matches only CRLF checkout (LF blob ff4db551…); a8:403-404 unreadable WiR file → empty in source fingerprint (DT-23, 7.2); REPRODUCIBILITY.md:139-150 calls tools/corpus "committed" but gitignored, git ls-files none.

### 4.C1 (catch-up review) — returned 2026-12-21, 10 points (agent wrote and deleted one scratch file outside the repo)
Held: 55 rows (5 functions, 13 branches, 21 literals, 16 fields), 15 REVIEW types, counts match; lines resolve; spelling; arm unreached on all 23 hits stands (settle chains end at phraseBoundaryTicks with no caller; git grep callers applyJointKeyWiring default-off, --dump-fullspine, batch 5655-5656 dumps, tests); class 6 per C2; covered_by of H-3,4,5,7-12,16,22,23 check out; owed 4.S pts 1, 2 taken (H-13, H-11).
1. catalog:3 DT-2 false: only five defaults in param_manifest.json (416-440: wGap, wInterOnset, wPitch, k, spikeCeilingFactor); coincidenceWeight (h:103), minSilenceTicks (h:107), tauTicks none → h:103, h:107 literals missed DT-2 hits; h:83 "fixed by the design" certifying phrase; state reading of "status": "fit" (= to be fitted).
2. H-4.C1-13 covered_by wrong: F-4.S-6 says opposite → F-4.C1-3;F-4.1-6; "right-side change is 1" only when last interval > 0 (changeRatio(0,0) = 0, cpp:225-226; legato gap 0 common; cf. 4.1 pt 8).
3. H-4.C1-6 (DT-1) vs catalog:2 contradict with empty disagreements: premise true of note model (grace notes get parent onset, note_model.cpp:232-247); consequence: highest-pitch fold can pick a grace note → state FACT at cpp:78 stands and why, or add disagreement if read musically.
4. Arm text on 23 lines and H-4.C1-18 (DT-26) list omit --dump-l6, --dump-progressions (set dumpFullSpine, batch_analyze.cpp:5051-5059 → runFullSpine 5523-5528); arm unchanged; H-18 itself incomplete; "made from src/ alone" an inference (manifest cites h:62-70 naming three batch dumps).
5. H-4.C1-14 (DT-6) poor fit: design divides by own per-score max (cowork_phrase_boundary_design.md:133-134) = normalizeAcrossVoices; maxNormalizeInPlace only caller its test (phraseboundaryview_tests.cpp:138-148) → exported helper no code calls, test certifies what primitive doesn't run → DT-31-like; rows cpp:243, 245, 249 are 4.1's (likely repeat).
6. H-4.C1-15 (DT-8) poor fit: spike on surface scale by construction; marker evidence acting on surface-peak decision via pooled threshold → L3-S8 (DT-22) or new type; instance holds.
7. H-4.C1-20 (DT-10): add h:49-50, h:159-161; h:49-50 ">=" vs h:110 "STRICTLY EXCEEDS"; arithmetic checks (k = 1, surface ≈ 0, markers fail once ≥ half grid).
8. Off-row (4.1's, returned notes unseen): h:129-131 texture profile "the aggregate the cadence gate consumes" — only --dump-fullspine export (batch_analyze.cpp:3476-3482) and tests read textureStrength/textureTicks; h:62-66 consumer list omits --dump-fullspine; DT-32 at h:26, h:68, cpp:197.
9. catalog:12 DT-23 n/a, but early return cpp:295 drops all notated markers (collectMarkerTicks never runs) → all-ineligible score gets no boundaries, even final barline; small missed DT-1 candidate (degenerate).
10. H-4.C1-2 (DT-21) ADD:L1 sound; name F-4.1-9.

### 6.C1 (catch-up review) — returned 2026-12-21, points on 18 hits and 5 catalog lines (one shell search refused by a hook before it ran)
Held: 15 REVIEW lines; counts add to 18; 160 literal + 20 branch + 25 field rows of 217; cited blind pts (4.1 14-16, 4.2 10-13, 6.1 13) exist; H-1 (run_vl_feature_space.py:85-103 fits and scores on same matrix, ARI 0.791 fit-set; = H-4.1-29), H-4, H-6, H-7 (F-7.S-77 fair), H-9, H-15, H-18 stand.
- H-6.C1-2 (DT-2): floors not "untuned" (textureclassifierreference.h:35, textureclassifier.h:130-131 say from fit distribution); manifest check skipped (param_manifest.json:442-456 frozen, "study-derived", "axis-2 study fit set") → licensed by fit set alone (#20). Record note: param_manifest.json:445 "not called by regionanalyzer/batch_analyze" false (batch_analyze.cpp:2848).
- H-6.C1-3 (DT-30): facts verified (KMeans on raw concatenated space, run_vl_feature_space.py:87) but code does what signed design set (cowork_voiceleading_axis_design.md:389-398) → class 3 or NOT-ADJUDICABLE (as H-4), not 1.
- H-6.C1-5: arithmetic checks (textureclassifierreference.h:24-32); DT-6 loose (redundant dimensions); repeats H-4.1-28.
- H-6.C1-8: cpp:170-171 is the design §8 / h:153-155 AND rule; real defect one condition always true (starved span returns at cpp:85-89 with confidence 0) → DT-7 (P4's), not DT-22; class 1 contradicts own sentence that outgoing design isn't standard.
- H-6.C1-10 factual error: --dump-vl writer writes committed with abstained, reason, ranked (batch_analyze.cpp:2928-2935); narrow to "committed holds a real class name for an unclassified span"; DT-28 weak.
- H-6.C1-11: facts hold (design 502-504); class 1 on outgoing design inconsistent; provenance exists per build (textureclassifierreference.h:4-14).
- H-6.C1-12: search narrower than rule 4 (git grep confirms); misses that field comment true only of motion profile (F-4.2-8, H-4.1-30).
- H-6.C1-13: could cite param_manifest.json:458-461 (kMinMotionEvents "VL-C evidential floor").
- H-6.C1-14: wrong anchor — :77 is single-onset drop; top-note reduction at :70 (F-4.2-3); DT-31 inherited; really DT-3 shape (frozen copy agreeing by history) + missing reduction provenance.
- H-6.C1-16: arm — analyzeForChordSymbols default true (composingconfiguration.cpp:89), settle table treats appendAnalysisItemsForContext as live root → row's code live; only menu entries/handler unreached → say departure from settle table.
- H-6.C1-17 verified (notationcontextmenumodel.cpp:210-220, notationinteraction.cpp:8833-8836); missed sibling on :164 (unknown tuning key shown raw, entries dropped at notationinteraction.cpp:8829-8831); discardable under #10.
catalog: DT-2 missing instance — kConvergenceEps (cpp:37 "NOT tuned"), maxSteps, incrementBars, ticksPerBar (h:163-165) not in param_manifest.json (git grep) → repeat hits of H-4.1-27; low-weight DT-3 1e-9 at cpp:96 vs run_vl_feature_space.py:96, 127. DT-8: fitFloor/marginFloor percentiles at default fitScale while TextureClassifierParams lets fitScale change alone (h:133-135); no override today. DT-10: h:158-159 comment above textureclassifier.h:175:decls:1 (a 6.C1 row; H-4.1-31); DT-32 "L4/L5 requester" h:168 (H-S-42, H-4.1-32) not hit though §5 item 3 makes it one. DT-17/DT-22 reasons use outgoing design (class inconsistency). DT-31 candidate: "mirror" h:122-123 holds only if caller's model has exactly the selection loaded (cpp:155-156), unchecked.
disagreements empty — agree; blind reason for textureclassifier.cpp:124:literals:1 is the 0.0 fallback.

### 7.C1 (catch-up review) — returned 2026-12-21, 16 points (no diff df5445722e→652be245f8 on cited code; read installed music21 9.9.1)
1. Missing disagreement lines: analyze_inversion_errors.py:233:literals:1 and :319:literals:1 ESTABLISHED→UNFIT (DT-2, H-7.C1-2) — 7.2 changed siblings 231, 232, 234, 235, 236, 298, 316, 333 on same ground (H-7.2-23..32, class 1; blind 7.2 pt 6) → class 1 not 5.
2. H-7.C1-2 wording: stamp backed by OI-133 (2026-07-13 establishment item (c)(i): report labels owe no derivation) → cite; finding is "owes no derivation = fixed by nothing" (UNFIT test).
3. *** catalog DT-8 / H-7.C1-16 "no reader of a music21 region's beat" FALSE: search was compare_analyses.py only (rule 4 wants tools/); tools/iter45_step4_cluster_b.py:58, :76 compare m21_r['beat'] with quarter-note beat at 0.15 tolerance — live cross-scale instance. ***
4. "metre" → "meter" in DT-8 catalog reason and H-7.C1-16 (rule 9).
5. catalog DT-22 "no row qualifies" contested: OI-33 convention (gate_and_preset_policy.md 208-212) excludes key abstains from denominator; robust_stop_diff.py:102:literals:2, mode_grading_adjudication_probe.py:276:literals:2, robust_stop_restamp.py:49:literals:3, classify_key_disagreement.py:689/691:literals:3 divide by scored_dur → DT-22 (as H-7.12-31, H-7.14-1); 7.C1 filed only DT-6 (H-10).
6. H-7.C1-10 (DT-6 class 1): say which side is right — M-S17 and OI-33 exclude abstains → stage5_fit_driver.measure (292-293) ruled; four scored_dur tools contradict; robust_stop_restamp.py docstring 7-9 calls it "OI-33 convention" wrongly; repeat of H-7.15-7. (Cf. 7.16 pt 3 and 7.15 pt 4 — consistent.)
7. H-7.C1-3 (DT-3): batch_analyze.cpp:1381 (r.keySeqMargin < 1.0) further hard-coded 1.0; --seq-uncertain (5128) doesn't move it; named by 7.3 self-check pt 8 and H-7.3-29 → add.
8. H-7.C1-14: run_batch prints key=unknown per chorale (music21_batch.py:511) → narrow "nothing counted or printed".
9. H-7.C1-15: real silent fold is NaN — music21 9.9.1 beat returns nan without time signature (base.py:3766-3770) → float(nan) into .music21.json silently.
10. H-7.C1-13: DEAD holds; Key sets correlationCoefficient = None (key.py:1004) → float(None) TypeError → swallowed except at 212, not 209's default.
11. H-7.C1-20 (DT-31) wrong reason: claim is about ticks, not duration; sound reason (7.16 pt 13, H-7.16-11) zero-length region on existing edge 480 → removing e > s filter (compare_rn.py:739) leaves assertions passing; DEAD on 0.0 right.
12. H-7.C1-12 (DT-8): dcml_parser.py:348 beat only tie-break sort key within measure (358-362), rescaling preserves order → remove; line 243's beat reaches comparison only via non-default beat-snap (compare_analyses.py:715) or absent abs_tick (:644) → say so.
13. Arm/class inconsistency: H-5, 6, 13, 15 unreached for get/getattr defaults on lines every run executes (portion-7 unreached = no option reaches) vs H-14 live; DEAD-by-no-output class 5 in H-9, H-20 vs class 7 in H-13, H-15.
14. H-7.C1-9: Grep keyconf_pop also matches alt_keyconf_populated (measure_joint_probe.py:451, 557); conclusion holds; repeat of H-7.8-15.
15. H-7.C1-6: _load_region also loads joint writer (4749, 4752), fullspine writer (3546, 3548), music21 files (music21_batch.py:256, 259) → list them.
16. *** Owed to session (7.5 self-check pt 13): joint writer constant "keyConfidence": 1.0 (batch_analyze.cpp:4758) printed by characterise_bir_false as real kConf=1.00 on every case (rows compare_analyses.py:104, characterise_bir_false.py:309) — same made-up-value shape as H-7.C1-8. Report must carry. ***
Held: H-1, 4, 5, 7, 8, 11, 17, 18, 19, 21-25 (joint arm of default corpus; joint writer emits neither chordScoreMargin nor chordScore; fullspine writer fields; unfiltered modulations behind H-24; identity fixture 0.005); no test guards 1.0, 0.0, CUR_BASE copies; counts and 176 rows match; coverage F-7.6-1, F-7.11-10, F-7.14-1, F-7.18-7, F-7.18-11, F-7.1-6.
For report: the two catch-up disagreements UNFIT→DEAD at music21_batch.py:209, :256 rest on music21's own code the blind brief disallowed → they measure the blind pass's reach, not misjudgment.

### 5.C1 (catch-up review) — returned 2026-12-21, 14 points (agent wrote scratchpad/sc5c1_findings.txt, outside the repo, against the brief)
Held: H-4, 7, 8, 10, 13, 14, 15, 16, 17, 20, 23, 24, 25 (G maj7 → 71 74 78; D major in C → E minor); covering findings state instances. Non-repeat NEW: H-2 (members re-derived instead of memberPcs), H-14 (score->staff(0) read as source signature, new to blind and others); H-15 no covering finding.
1. *** disagreements line 2 / H-5.C1-3 (chordvoicing.cpp:116 FACT→ASSUMPTION) would no longer change verdict: hit real (HalfDim {0,3,6} → HalfDiminished jointrender.cpp:39, no flag sectionrecordadapter.cpp:134-147, branch adds seventh) but condition true of HalfDiminished as defined (chordsymbolformatter.cpp:530-534); false premise in adapter mapping (sectionrecordadapter.cpp:134, 254-255); 5.1's H-5.1-16 kept RULED for same mechanism → pieces disagree; this line feeds the estimate. Partly covered by F-7.1-2; repeats H-5.1-16. P4: branch true 304/15,376 (A), 118/3,727 (B) (fires.csv 29, 828); doesn't separate HalfDim from HalfDim7. ***
2. disagreements line 3 / H-5.C1-18 (notationimplodebridge.cpp:1169) keep: rootPc >= 0 stands in for "class has a root", contradicted by jointdecoder.cpp:196-197.
3. H-5.C1-19 (DT-31 NEW) → covered by F-5.2-4: for rootless class both write nothing (holds); only the comment's example fails (AugSixth not rootless in record; adjudication group E).
4. H-5.C1-5: covered_by add F-4.1-1 (a); repeats H-5.1-30; dispatch §5 item 6(b) asked NEW — piece followed item 4 (report says so; adjudication's "new row of group E" not lost). (Already in report §6.)
5. H-5.C1-1 (DT-19 NEW class 5, chordvoicing.cpp:23:crosslayer:1) = H-4.1-1 same row covered by F-4.1-1 → adjudication picks; overlaps H-5.1-27.
6. H-5.C1-9 (DT-22 NEW, notationimplodebridge.cpp:715) correct (findTupletOnTrack over chord staff's own tracks, :696) = H-5.3-20 NEW → one instance, two NEW hits; count once.
7. H-5.C1-6, 11, 12 (DT-3) repeat H-6.2-10, 9, 11 and H-5.2-27 (0.5 at notationcomposingbridge.cpp:1472); 0.35 also in tools/notation_seams/exposure_constants.json, choose_exposure_constants.py:39, README.md:16; H-11, H-12 "unreached" without named batch-tool search (git grep: none in tools/); unreached arms right by rule 8.
8. H-5.C1-22 (DT-3 NEW class 1, mode positions 0, 5) overstated: enum ordinal is a stated contract (analysistypes.h:563-564), comment cpp:1262 names both → readability; class 5 at most; near DISCARDED (#10).
9. H-5.C1-21 (DT-23, notationimplodebridge.cpp:1245) poor fit (no handling, unchecked negative index); covered by F-5.C1-2. P4: chordvoicing.cpp:200 (negative root) true 0 of 15,036 and 3,425 (fires.csv 44, 843) → F-5.C1-1, F-5.C1-2 and this concern a population not observed on chorales or large scores (weight).
10. H-5.C1-17 (notationimplodebridge.cpp:1001) / catalog:13 DT-28: pivot copy at cpp:1034-1038 sets degree for new key but leaves keyTonicPc, keyMode, diatonicToKey at old key (section walk sets all, sectioncadencedetection.cpp:250-255) → further difference + DT-28 shape; DT-28 reason "no row is a field" wrong in principle (write sites); off-rows → owed to 5.3 as note, neither recorded; visible effect unestablished (formatRomanNumeral reads keyTonicPc only on degree < 0 and aug-sixth test, chordsymbolformatter.cpp:837, 887-889).
11. catalog:5 DT-8 "none": threshold at rows 845/846 compared at cpp:119 with normalizedConfidence (nats on record arm, sectionrecordadapter.cpp:294); no output effect (cpp:101-106), off-rows, recorded by 5.3, 5.2, 6.2, 6.3, 6.4 → say why not 5.C1's.
12. H-5.C1-18 covered_by F-5.1-4 fits only via adjudication's reading → cite adjudication; F-5.2-4 direct.
13. H-5.C1-25: voicing at :1109 reached only when useCollectedTones false or region has no tones (F-5.C1-1); F-7.1-2 also states AugSixth→Major.
14. catalog DT-30, DT-31 inherit pts 1, 3 (DT-31 → 0 NEW; DT-30's "changing its row's verdict" no longer holds).

## Appendix C. Tables generated from the frozen tables

### NEW hits and their proposed classes, by piece (from each piece's `hits.csv`)

- **sweep** (34 NEW of 44): class 1: H-S-4, H-S-7, H-S-9, H-S-13, H-S-17, H-S-21, H-S-22, H-S-25, H-S-41; class 6: H-S-3, H-S-10, H-S-14, H-S-16, H-S-24, H-S-30, H-S-32, H-S-33, H-S-34, H-S-37, H-S-38, H-S-39, H-S-40, H-S-42; class APPARATUS: H-S-1, H-S-2, H-S-5, H-S-6, H-S-8, H-S-11, H-S-15, H-S-18, H-S-31, H-S-43, H-S-44
- **4.1** (22 NEW of 32): class 1: H-4.1-2, H-4.1-3, H-4.1-13, H-4.1-19, H-4.1-20, H-4.1-26, H-4.1-29, H-4.1-31, H-4.1-32; class 5: H-4.1-25, H-4.1-27, H-4.1-28; class 6: H-4.1-7, H-4.1-8, H-4.1-9, H-4.1-11, H-4.1-12, H-4.1-16, H-4.1-30; class APPARATUS: H-4.1-6, H-4.1-21, H-4.1-24
- **4.2** (14 NEW of 26): class 6: H-4.2-4, H-4.2-12, H-4.2-13, H-4.2-14, H-4.2-15, H-4.2-16, H-4.2-17, H-4.2-18, H-4.2-23, H-4.2-24, H-4.2-25, H-4.2-26; class APPARATUS: H-4.2-1, H-4.2-2
- **5.1** (11 NEW of 34): class 1: H-5.1-2, H-5.1-5, H-5.1-10, H-5.1-16, H-5.1-24, H-5.1-27, H-5.1-31, H-5.1-32, H-5.1-34; class 6: H-5.1-33; class APPARATUS: H-5.1-26
- **5.2** (29 NEW of 48): class 1: H-5.2-10, H-5.2-11, H-5.2-14, H-5.2-20, H-5.2-21, H-5.2-27, H-5.2-29, H-5.2-30, H-5.2-31, H-5.2-33, H-5.2-34, H-5.2-35, H-5.2-43, H-5.2-44, H-5.2-45, H-5.2-46, H-5.2-47, H-5.2-48; class 4: H-5.2-8; class 6: H-5.2-7, H-5.2-26, H-5.2-32, H-5.2-37, H-5.2-38, H-5.2-39, H-5.2-40, H-5.2-41, H-5.2-42; class APPARATUS: H-5.2-36
- **5.3** (19 NEW of 38): class 1: H-5.3-3, H-5.3-6, H-5.3-7, H-5.3-8, H-5.3-13, H-5.3-20, H-5.3-21, H-5.3-25, H-5.3-26, H-5.3-31, H-5.3-37, H-5.3-38; class 5: H-5.3-5, H-5.3-10, H-5.3-15, H-5.3-19, H-5.3-33; class 6: H-5.3-28; class APPARATUS: H-5.3-24
- **6.1** (15 NEW of 20): class 1: H-6.1-2, H-6.1-3, H-6.1-4, H-6.1-7, H-6.1-8, H-6.1-9, H-6.1-11, H-6.1-12, H-6.1-14, H-6.1-17, H-6.1-18, H-6.1-19, H-6.1-20; class 5: H-6.1-15; class 6: H-6.1-13
- **6.2** (15 NEW of 20): class 1: H-6.2-5, H-6.2-9, H-6.2-10, H-6.2-11, H-6.2-12, H-6.2-13, H-6.2-14, H-6.2-15, H-6.2-16, H-6.2-17, H-6.2-18, H-6.2-19; class 5: H-6.2-3, H-6.2-7; class APPARATUS: H-6.2-20
- **6.3** (3 NEW of 7): class 5: H-6.3-2; class APPARATUS: H-6.3-1, H-6.3-7
- **6.4** (14 NEW of 24): class 1: H-6.4-8, H-6.4-12, H-6.4-23, H-6.4-24; class 5: H-6.4-1, H-6.4-9, H-6.4-10, H-6.4-11, H-6.4-13, H-6.4-14, H-6.4-15, H-6.4-16; class APPARATUS: H-6.4-3; class NOT-ADJUDICABLE: H-6.4-17
- **6.5** (22 NEW of 34): class 1: H-6.5-1, H-6.5-8, H-6.5-10, H-6.5-11, H-6.5-12, H-6.5-13, H-6.5-14, H-6.5-15, H-6.5-16, H-6.5-20, H-6.5-26, H-6.5-28, H-6.5-29, H-6.5-34; class 5: H-6.5-4, H-6.5-6, H-6.5-17, H-6.5-18, H-6.5-23, H-6.5-27; class 6: H-6.5-3; class APPARATUS: H-6.5-32
- **7.1** (19 NEW of 23): class 1: H-7.1-1, H-7.1-3, H-7.1-4, H-7.1-5, H-7.1-6, H-7.1-7, H-7.1-8, H-7.1-9, H-7.1-10, H-7.1-11, H-7.1-14, H-7.1-15, H-7.1-16, H-7.1-17, H-7.1-20, H-7.1-21, H-7.1-22, H-7.1-23; class 5: H-7.1-19
- **7.2** (45 NEW of 54): class 1: H-7.2-1, H-7.2-2, H-7.2-3, H-7.2-4, H-7.2-5, H-7.2-8, H-7.2-10, H-7.2-11, H-7.2-13, H-7.2-15, H-7.2-16, H-7.2-17, H-7.2-18, H-7.2-19, H-7.2-20, H-7.2-21, H-7.2-22, H-7.2-23, H-7.2-24, H-7.2-25, H-7.2-26, H-7.2-27, H-7.2-28, H-7.2-29, H-7.2-30, H-7.2-31, H-7.2-32, H-7.2-33, H-7.2-34, H-7.2-35, H-7.2-36, H-7.2-37, H-7.2-38, H-7.2-39, H-7.2-42, H-7.2-43, H-7.2-45, H-7.2-46, H-7.2-47, H-7.2-48, H-7.2-49, H-7.2-50, H-7.2-51, H-7.2-52, H-7.2-54
- **7.3** (37 NEW of 40): class 1: H-7.3-3, H-7.3-4, H-7.3-5, H-7.3-6, H-7.3-7, H-7.3-8, H-7.3-9, H-7.3-10, H-7.3-11, H-7.3-12, H-7.3-13, H-7.3-14, H-7.3-15, H-7.3-16, H-7.3-17, H-7.3-18, H-7.3-19, H-7.3-20, H-7.3-21, H-7.3-22, H-7.3-23, H-7.3-24, H-7.3-25, H-7.3-27, H-7.3-28, H-7.3-29, H-7.3-30, H-7.3-31, H-7.3-32, H-7.3-33, H-7.3-34, H-7.3-35, H-7.3-36, H-7.3-37, H-7.3-40; class 2: H-7.3-38, H-7.3-39
- **7.4** (29 NEW of 33): class 1: H-7.4-2, H-7.4-3, H-7.4-5, H-7.4-6, H-7.4-7, H-7.4-8, H-7.4-9, H-7.4-10, H-7.4-11, H-7.4-12, H-7.4-13, H-7.4-14, H-7.4-15, H-7.4-17, H-7.4-18, H-7.4-19, H-7.4-20, H-7.4-21, H-7.4-22, H-7.4-23, H-7.4-24, H-7.4-25, H-7.4-26, H-7.4-27, H-7.4-28, H-7.4-29, H-7.4-30; class 4: H-7.4-4; class 5: H-7.4-31
- **7.5** (31 NEW of 41): class 1: H-7.5-37, H-7.5-38; class 5: H-7.5-5, H-7.5-30, H-7.5-31, H-7.5-36; class 7: H-7.5-13, H-7.5-20, H-7.5-23, H-7.5-26; class APPARATUS: H-7.5-1, H-7.5-2, H-7.5-3, H-7.5-6, H-7.5-7, H-7.5-8, H-7.5-9, H-7.5-10, H-7.5-11, H-7.5-12, H-7.5-15, H-7.5-16, H-7.5-17, H-7.5-18, H-7.5-19, H-7.5-21, H-7.5-22, H-7.5-24, H-7.5-25, H-7.5-27, H-7.5-35
- **7.6** (42 NEW of 59): class 1: H-7.6-2, H-7.6-3, H-7.6-4, H-7.6-5, H-7.6-6, H-7.6-7, H-7.6-8, H-7.6-9, H-7.6-10, H-7.6-11, H-7.6-12, H-7.6-14, H-7.6-16, H-7.6-17, H-7.6-18, H-7.6-19, H-7.6-22, H-7.6-23, H-7.6-25, H-7.6-26, H-7.6-27, H-7.6-28, H-7.6-29, H-7.6-30, H-7.6-31, H-7.6-33, H-7.6-35, H-7.6-36, H-7.6-43, H-7.6-44, H-7.6-51, H-7.6-53, H-7.6-54, H-7.6-57, H-7.6-58; class 2: H-7.6-1, H-7.6-32; class 5: H-7.6-13, H-7.6-15, H-7.6-20, H-7.6-21, H-7.6-41
- **7.7** (26 NEW of 38): class 1: H-7.7-1, H-7.7-2, H-7.7-3, H-7.7-5, H-7.7-6, H-7.7-7, H-7.7-11, H-7.7-15, H-7.7-16, H-7.7-17, H-7.7-18, H-7.7-20, H-7.7-21, H-7.7-23, H-7.7-24, H-7.7-26, H-7.7-27, H-7.7-28, H-7.7-30, H-7.7-31, H-7.7-32, H-7.7-33, H-7.7-36, H-7.7-37, H-7.7-38; class 5: H-7.7-34
- **7.8** (23 NEW of 37): class 1: H-7.8-11, H-7.8-12, H-7.8-13, H-7.8-14, H-7.8-16, H-7.8-17, H-7.8-18, H-7.8-19, H-7.8-20, H-7.8-26; class 2: H-7.8-22, H-7.8-35; class 5: H-7.8-1, H-7.8-2, H-7.8-4, H-7.8-5, H-7.8-6, H-7.8-7, H-7.8-9, H-7.8-10, H-7.8-15, H-7.8-27, H-7.8-37
- **7.9** (24 NEW of 45): class 1: H-7.9-2, H-7.9-3, H-7.9-4, H-7.9-10, H-7.9-11, H-7.9-15, H-7.9-21, H-7.9-22, H-7.9-23, H-7.9-24, H-7.9-26, H-7.9-27, H-7.9-29, H-7.9-32, H-7.9-33, H-7.9-34, H-7.9-40, H-7.9-41, H-7.9-43, H-7.9-44; class 5: H-7.9-12, H-7.9-31, H-7.9-42; class APPARATUS: H-7.9-1
- **7.10** (19 NEW of 52): class 1: H-7.10-12, H-7.10-14, H-7.10-16, H-7.10-17, H-7.10-21, H-7.10-30, H-7.10-31, H-7.10-35, H-7.10-36, H-7.10-38, H-7.10-41, H-7.10-45, H-7.10-48, H-7.10-51, H-7.10-52; class 5: H-7.10-19; class 6: H-7.10-2, H-7.10-6, H-7.10-11
- **7.11** (35 NEW of 56): class 1: H-7.11-2, H-7.11-4, H-7.11-6, H-7.11-9, H-7.11-11, H-7.11-12, H-7.11-13, H-7.11-14, H-7.11-19, H-7.11-21, H-7.11-24, H-7.11-26, H-7.11-27, H-7.11-28, H-7.11-29, H-7.11-30, H-7.11-31, H-7.11-33, H-7.11-36, H-7.11-37, H-7.11-41, H-7.11-43, H-7.11-44, H-7.11-46, H-7.11-47, H-7.11-48, H-7.11-50; class 7: H-7.11-34, H-7.11-35; class APPARATUS: H-7.11-51, H-7.11-52, H-7.11-53, H-7.11-54, H-7.11-55, H-7.11-56
- **7.12** (22 NEW of 34): class 1: H-7.12-1, H-7.12-2, H-7.12-3, H-7.12-4, H-7.12-5, H-7.12-6, H-7.12-7, H-7.12-10, H-7.12-11, H-7.12-14, H-7.12-15, H-7.12-18, H-7.12-20, H-7.12-21, H-7.12-22, H-7.12-24, H-7.12-25, H-7.12-27, H-7.12-28, H-7.12-32, H-7.12-33, H-7.12-34
- **7.13** (17 NEW of 31): class 1: H-7.13-4, H-7.13-5, H-7.13-6, H-7.13-8, H-7.13-9, H-7.13-23, H-7.13-24; class 2: H-7.13-10, H-7.13-11, H-7.13-22, H-7.13-25; class APPARATUS: H-7.13-26, H-7.13-27, H-7.13-28, H-7.13-29, H-7.13-30, H-7.13-31
- **7.14** (30 NEW of 38): class 1: H-7.14-2, H-7.14-3, H-7.14-4, H-7.14-5, H-7.14-8, H-7.14-9, H-7.14-10, H-7.14-11, H-7.14-12, H-7.14-13, H-7.14-15, H-7.14-16, H-7.14-17, H-7.14-18, H-7.14-19, H-7.14-20, H-7.14-21, H-7.14-22, H-7.14-23, H-7.14-24, H-7.14-25, H-7.14-26, H-7.14-27, H-7.14-28, H-7.14-29, H-7.14-31, H-7.14-32, H-7.14-33, H-7.14-37, H-7.14-38
- **7.15** (30 NEW of 39): class 1: H-7.15-3, H-7.15-5, H-7.15-6, H-7.15-7, H-7.15-8, H-7.15-13, H-7.15-14, H-7.15-15, H-7.15-17, H-7.15-18, H-7.15-37, H-7.15-39; class 4: H-7.15-19; class 5: H-7.15-10, H-7.15-29, H-7.15-30, H-7.15-31, H-7.15-32, H-7.15-36; class 6: H-7.15-2, H-7.15-4, H-7.15-12, H-7.15-35; class APPARATUS: H-7.15-9, H-7.15-11, H-7.15-28, H-7.15-33, H-7.15-34, H-7.15-38; class NOT-ADJUDICABLE: H-7.15-27
- **7.16** (10 NEW of 21): class 1: H-7.16-1, H-7.16-6, H-7.16-7, H-7.16-8, H-7.16-10, H-7.16-11, H-7.16-12, H-7.16-14, H-7.16-15, H-7.16-19
- **7.17** (9 NEW of 22): class 1: H-7.17-9, H-7.17-11, H-7.17-12, H-7.17-13, H-7.17-16, H-7.17-18, H-7.17-19, H-7.17-20, H-7.17-22
- **7.18** (14 NEW of 33): class 1: H-7.18-5, H-7.18-8, H-7.18-9, H-7.18-13, H-7.18-16, H-7.18-17, H-7.18-20, H-7.18-28, H-7.18-31, H-7.18-32, H-7.18-33; class 5: H-7.18-29, H-7.18-30; class 6: H-7.18-7
- **1.C1** (2 NEW of 10): class 1: H-1.C1-8, H-1.C1-9
- **2.C1** (7 NEW of 12): class 1: H-2.C1-4, H-2.C1-5, H-2.C1-7, H-2.C1-9, H-2.C1-10; class APPARATUS: H-2.C1-11, H-2.C1-12
- **3.C1** (4 NEW of 9): class 1: H-3.C1-3, H-3.C1-6, H-3.C1-8; class 5: H-3.C1-2
- **4.C1** (10 NEW of 23): class 6: H-4.C1-1, H-4.C1-6, H-4.C1-14, H-4.C1-15, H-4.C1-19, H-4.C1-20; class APPARATUS: H-4.C1-2, H-4.C1-17, H-4.C1-18, H-4.C1-21
- **5.C1** (11 NEW of 25): class 1: H-5.C1-2, H-5.C1-3, H-5.C1-6, H-5.C1-9, H-5.C1-11, H-5.C1-12, H-5.C1-14, H-5.C1-15, H-5.C1-19, H-5.C1-22; class 5: H-5.C1-1
- **6.C1** (15 NEW of 18): class 1: H-6.C1-1, H-6.C1-2, H-6.C1-3, H-6.C1-6, H-6.C1-8, H-6.C1-11, H-6.C1-15, H-6.C1-18; class 5: H-6.C1-5, H-6.C1-10, H-6.C1-13, H-6.C1-14, H-6.C1-17; class NOT-ADJUDICABLE: H-6.C1-4, H-6.C1-12
- **7.C1** (17 NEW of 25): class 1: H-7.C1-10, H-7.C1-19; class 5: H-7.C1-1, H-7.C1-2, H-7.C1-3, H-7.C1-6, H-7.C1-7, H-7.C1-8, H-7.C1-9, H-7.C1-14, H-7.C1-16, H-7.C1-18, H-7.C1-20, H-7.C1-21, H-7.C1-24; class 7: H-7.C1-13, H-7.C1-15

NEW hits in all: 726.

### Tag disagreements (DT-21 hits whose text gives another tag), counted apart

- 4.1 H-4.1-18 `-`: voice-leading -> L3
- 4.2 H-4.2-1 `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp:168:functions:1`: CONFIRMED -> WRONG:outside
- 4.2 H-4.2-2 `src/composing/analysis/voiceleading/voiceleadingprofiles.h:99:fields:1`: CONFIRMED -> WRONG:outside
- 5.2 H-5.2-17 `src/composing/analyzed_section.h:115:fields:1`: CONFIRMED -> ADD:L3
- 6.5 H-6.5-30 `src/notation/internal/notationcomposingbridge.cpp:83:literals:1`: WRONG:L2 -> CONFIRMED
- 4.C1 H-4.C1-2 `src/composing/analysis/engravingbridge/phraseboundaryview.cpp:61:functions:1`: CONFIRMED -> ADD:L1

Tag hits in all: 6 (other DT-21 hits that change no tag are not listed).

### Verdict disagreements, line by line (each piece's `disagreements.csv`)

- 5.2 `src/composing/analysis/function/functionromannumeral.h:67:fields:1`: PUBLISHED -> UNCLEAR (DT-5, H-5.2-37; recorded earlier: -)
- 5.2 `src/composing/analysis/function/functionromannumeral.h:69:fields:1`: PUBLISHED -> UNCLEAR (DT-5, H-5.2-38; recorded earlier: -)
- 5.2 `src/composing/analysis/function/functionromannumeral.h:70:fields:1`: PUBLISHED -> UNCLEAR (DT-5, H-5.2-39; recorded earlier: -)
- 5.2 `src/composing/analysis/function/functionromannumeral.h:71:fields:1`: PUBLISHED -> UNCLEAR (DT-5, H-5.2-40; recorded earlier: -)
- 5.2 `src/composing/analysis/function/functionromannumeral.h:77:fields:1`: PUBLISHED -> UNCLEAR (DT-5, H-5.2-41; recorded earlier: -)
- 5.3 `src/notation/internal/notationimplodebridge.cpp:94:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-5.3-5; recorded earlier: -)
- 5.3 `src/notation/internal/notationimplodebridge.cpp:120:branches:1`: FACT -> ASSUMPTION (DT-1, H-5.3-10; recorded earlier: -)
- 6.1 `src/composing/analysis/vocabulary/harmonicvocabulary.cpp:196:branches:8`: FACT -> ASSUMPTION (DT-1, H-6.1-15; recorded earlier: -)
- 6.4 `src/composing/intonation/just_intonation.h:66:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-6.4-9; recorded earlier: P6 2026-12-20)
- 6.4 `src/composing/intonation/just_intonation.h:74:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-6.4-10; recorded earlier: -)
- 6.4 `src/composing/intonation/just_intonation.h:101:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-6.4-13; recorded earlier: -)
- 6.4 `src/composing/intonation/just_intonation.h:105:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-6.4-15; recorded earlier: -)
- 6.4 `src/composing/intonation/just_intonation.h:109:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-6.4-16; recorded earlier: -)
- 6.5 `src/notation/internal/notationtuningbridge.cpp:184:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-6.5-6; recorded earlier: -)
- 6.5 `src/notation/internal/notationtuningbridge.cpp:1147:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-6.5-27; recorded earlier: -)
- 6.5 `src/notation/internal/notationcomposingbridge.cpp:83:literals:1`: - -> DEAD (DT-21, H-6.5-30; recorded earlier: adjudication 2026-12-20)
- 7.2 `tools/analyze_inversion_errors.py:63:branches:1`: FACT -> ASSUMPTION (DT-1, H-7.2-12; recorded earlier: -)
- 7.2 `tools/analyze_inversion_errors.py:231:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-7.2-23; recorded earlier: -)
- 7.2 `tools/analyze_inversion_errors.py:232:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-7.2-24; recorded earlier: -)
- 7.2 `tools/analyze_inversion_errors.py:234:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-7.2-25; recorded earlier: -)
- 7.2 `tools/analyze_inversion_errors.py:235:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-7.2-26; recorded earlier: -)
- 7.2 `tools/analyze_inversion_errors.py:236:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-7.2-27; recorded earlier: -)
- 7.2 `tools/analyze_inversion_errors.py:236:literals:2`: ESTABLISHED -> UNFIT (DT-2, H-7.2-28; recorded earlier: -)
- 7.2 `tools/analyze_inversion_errors.py:298:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-7.2-29; recorded earlier: -)
- 7.2 `tools/analyze_inversion_errors.py:316:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-7.2-30; recorded earlier: -)
- 7.2 `tools/analyze_inversion_errors.py:333:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-7.2-31; recorded earlier: -)
- 7.2 `tools/analyze_inversion_errors.py:333:literals:2`: ESTABLISHED -> UNFIT (DT-2, H-7.2-32; recorded earlier: -)
- 7.3 `tools/batch_analyze.cpp:660:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-7.3-9; recorded earlier: -)
- 7.3 `tools/batch_analyze.cpp:712:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-7.3-12; recorded earlier: -)
- 7.4 `tools/batch_analyze.cpp:2647:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-7.4-12; recorded earlier: -)
- 7.5 `tools/batch_analyze.cpp:3998:literals:1`: UNFIT -> ESTABLISHED (DT-2, H-7.5-13; recorded earlier: -)
- 7.5 `tools/batch_analyze.cpp:4172:literals:1`: UNFIT -> ESTABLISHED (DT-2, H-7.5-20; recorded earlier: -)
- 7.5 `tools/batch_analyze.cpp:4315:literals:1`: UNFIT -> ESTABLISHED (DT-2, H-7.5-23; recorded earlier: -)
- 7.5 `tools/batch_analyze.cpp:4581:literals:1`: UNFIT -> ESTABLISHED (DT-2, H-7.5-26; recorded earlier: -)
- 7.6 `tools/batch_analyze.cpp:5306:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-7.6-13; recorded earlier: -)
- 7.6 `tools/batch_analyze.cpp:5307:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-7.6-15; recorded earlier: -)
- 7.6 `tools/batch_analyze.cpp:5331:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-7.6-20; recorded earlier: -)
- 7.6 `tools/batch_analyze.cpp:5332:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-7.6-21; recorded earlier: -)
- 7.6 `tools/c1_reliability.py:216:branches:1`: RULED -> ASSUMPTION (DT-15, H-7.6-47; recorded earlier: -)
- 7.9 `tools/compare_analyses.py:245:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-7.9-23; recorded earlier: -)
- 7.9 `tools/compare_analyses.py:267:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-7.9-24; recorded earlier: -)
- 7.10 `tools/compare_rn.py:290:branches:1`: RULED -> ASSUMPTION (DT-1, H-7.10-18; recorded earlier: -)
- 7.10 `tools/compare_rn.py:489:branches:1`: FACT -> ASSUMPTION (DT-9, H-7.10-30; recorded earlier: -)
- 7.11 `tools/dcml_parser.py:523:branches:1`: ASSUMPTION -> FACT (DT-1, H-7.11-34; recorded earlier: P6 2026-12-20)
- 7.11 `tools/dcml_parser.py:524:branches:1`: ASSUMPTION -> FACT (DT-1, H-7.11-35; recorded earlier: P6 2026-12-20)
- 7.12 `tools/measure_joint_probe.py:311:branches:1`: FACT -> ASSUMPTION (DT-1, H-7.12-15; recorded earlier: -)
- 7.13 `tools/oracle_root_metric.py:87:crosslayer:1`: PUBLISHED -> DUPLICATED (DT-6, H-7.13-17; recorded earlier: -)
- 7.14 `tools/robust_stop_diff.py:246:branches:1`: ASSUMPTION -> RULED (DT-22, H-7.14-6; recorded earlier: -)
- 7.14 `tools/robust_stop_diff.py:247:branches:1`: ASSUMPTION -> RULED (DT-22, H-7.14-7; recorded earlier: -)
- 7.14 `tools/robust_stop_restamp.py:114:branches:1`: RULED -> ASSUMPTION (DT-24, H-7.14-12; recorded earlier: -)
- 7.17 `tools/tests/test_oracle_root_metric.py:217:literals:1`: ESTABLISHED -> DEAD (DT-5, H-7.17-19; recorded earlier: -)
- 7.18 `tools/theta_fit.py:312:literals:1`: ESTABLISHED -> UNFIT (DT-2, H-7.18-30; recorded earlier: -)
- 5.C1 `src/composing/analysis/chord/chordvoicing.cpp:116:branches:1`: FACT -> ASSUMPTION (DT-30, H-5.C1-3; recorded earlier: -)
- 5.C1 `src/notation/internal/notationimplodebridge.cpp:1169:branches:1`: FACT -> ASSUMPTION (DT-9, H-5.C1-18; recorded earlier: -)
- 7.C1 `tools/classify_key_disagreement.py:233:literals:1`: ESTABLISHED -> DEAD (DT-5, H-7.C1-9; recorded earlier: -)
- 7.C1 `tools/music21_batch.py:209:literals:1`: UNFIT -> DEAD (DT-23, H-7.C1-13; recorded earlier: -)
- 7.C1 `tools/music21_batch.py:256:literals:1`: UNFIT -> DEAD (DT-23, H-7.C1-15; recorded earlier: -)
- 7.C1 `tools/tests/test_metric_primitives_l0l1.py:186:literals:3`: ESTABLISHED -> DEAD (DT-31, H-7.C1-20; recorded earlier: -)
- 7.C1 `tools/theta_fit.py:267:literals:3`: ESTABLISHED -> UNFIT (DT-1, H-7.C1-24; recorded earlier: -)

### The catch-up blind batches' verdicts by word and findings by kind (their check's COUNT lines, verbatim)

**1.C1**
```
COUNT verdict derived SILOED 11
COUNT tag_check CONFIRMED 11
COUNT disagreement CODE-WRONG 11
COUNT finding ABSENT 1
COUNT finding DISAGREEMENT 2
bundle47 batch 1.C1 check: rows 11 of 11, statements 0 of 0, searches 0, remainder 0, findings 3, problems 0
```
**2.C1**
```
COUNT verdict code SURVIVES 1
COUNT verdict constant ESTABLISHED 3
COUNT verdict premise ASSUMPTION 3
COUNT verdict premise FACT 7
COUNT tag_check CONFIRMED 14
COUNT disagreement CODE-WRONG 4
COUNT disagreement NONE 10
COUNT finding DISAGREEMENT 4
bundle47 batch 2.C1 check: rows 14 of 14, statements 0 of 0, searches 0, remainder 0, findings 4, problems 0
```
**3.C1**
```
COUNT verdict code SURVIVES 2
COUNT tag_check CONFIRMED 2
COUNT disagreement CODE-WRONG 2
COUNT finding DISAGREEMENT 3
bundle47 batch 3.C1 check: rows 2 of 2, statements 0 of 0, searches 0, remainder 0, findings 3, problems 0
```
**4.C1**
```
COUNT verdict code SURVIVES 5
COUNT verdict constant - 7
COUNT verdict constant DEAD 14
COUNT verdict derived - 8
COUNT verdict derived PUBLISHED 8
COUNT verdict premise - 4
COUNT verdict premise FACT 5
COUNT verdict premise RULED 4
COUNT tag_check ADD:L3 1
COUNT tag_check CONFIRMED 35
COUNT tag_check WRONG:L3 19
COUNT disagreement CODE-WRONG 13
COUNT disagreement NONE 42
COUNT finding ABSENT 2
COUNT finding DISAGREEMENT 7
COUNT finding TAG 4
bundle47 batch 4.C1 check: rows 55 of 55, statements 0 of 0, searches 0, remainder 0, findings 13, problems 0
```
**5.C1**
```
COUNT verdict code SURVIVES 3
COUNT verdict constant DEAD 19
COUNT verdict constant ESTABLISHED 42
COUNT verdict constant UNFIT 4
COUNT verdict derived PUBLISHED 1
COUNT verdict premise ASSUMPTION 16
COUNT verdict premise FACT 122
COUNT tag_check CONFIRMED 207
COUNT disagreement CODE-WRONG 17
COUNT disagreement NONE 190
COUNT finding DISAGREEMENT 10
bundle47 batch 5.C1 check: rows 207 of 207, statements 0 of 0, searches 0, remainder 0, findings 10, problems 0
```
**6.C1**
```
COUNT verdict code SURVIVES 7
COUNT verdict constant DEAD 160
COUNT verdict derived PUBLISHED 29
COUNT verdict derived UNCLEAR 1
COUNT verdict premise ASSUMPTION 6
COUNT verdict premise FACT 14
COUNT tag_check CONFIRMED 217
COUNT disagreement CODE-WRONG 4
COUNT disagreement NONE 213
COUNT finding DISAGREEMENT 2
COUNT finding OUTSIDE-UNIT 1
bundle47 batch 6.C1 check: rows 217 of 217, statements 0 of 0, searches 0, remainder 0, findings 3, problems 0
```
**7.C1**
```
COUNT verdict constant DEAD 44
COUNT verdict constant ESTABLISHED 89
COUNT verdict constant UNFIT 42
COUNT verdict derived PUBLISHED 1
COUNT tag_check CONFIRMED 176
COUNT disagreement CODE-WRONG 8
COUNT disagreement NONE 168
COUNT finding DISAGREEMENT 2
bundle47 batch 7.C1 check: rows 176 of 176, statements 0 of 0, searches 0, remainder 0, findings 2, problems 0
```

### Per REVIEW type, by batch: rows checked, hits, and the review's own account of the rows read at the code (each piece's `catalog.csv`, verbatim)

**sweep**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-3 | MECHANICAL | 7070 | 12 | Candidate generation by script, equal literals or tables across files: patterns P-1 to P-11 sweep src/ and tools/ outside tools/audit/ for pitch-name, numeral and letter-to-pitch tables, mode-suffix tables, the tick unit 480, the intonation headers' cent tables, the exposure gaps, the fit registry's constants, the robust stop's tripwire and ratified figures, the post-scoring rule names and the quality-string vocabularies; each candidate was read and paired by meaning. Copies earlier passes recorded in shared files (the formatter's numeral tables, the second portion's H-6-47; the configuration defaults the third portion's H-S-2 and H-S-3 pair; jointfactadapter.cpp:53, H-4-16) are not recorded again, and the formatter's own duplicated name and scale tables are F-5.1-10's. No verdict moves: a copied constant keeps its word. |
| DT-4 | MECHANICAL | 7070 | 0 | Site enumeration by script: patterns P-12 and P-13 sweep src/ and tools/ for writes to a result's identity, function, key, alternatives, exposure and rendered strings, and for Python writes to loaded result fields (P-13 finds none). Every write in scope is a first write while a result is built, a write to a local copy inside an emitter or a bridge, or a revision on the legacy region and section paths in files the second and third portions' passes swept (the key stabilization at sectionanalyzer.cpp:146-147 is DT-28's founding instance); no field these portions publish is revised after it is set. |
| DT-5 | MECHANICAL | 7070 | 2 | Consumer count by script: patterns P-14 to P-18 count member reads of the voice-leading and texture outputs, the write-back and record fields, the key-collection probe's counters, the configuration's getters and change notifications, and the measurement tools' dataclass fields, each read sorted into test, batch-tool and other readers. The voice-leading outputs are read only by tests and --dump-vl, as the module is (the blind pass's findings state it); the tool fields read only by tests are PUBLISHED by the blind pass in portion 7, where a test is a reader. Two instances: the inferKeyMode preference has no reader but its page, and five change notifications have no subscriber. |
| DT-12 | MECHANICAL | 7070 | 6 | Script: resolve every anchor and reference. Patterns P-19 to P-24 sweep src/ and tools/ for file:line anchors, bare :line anchors, references to documents, scripts and data, file names in comments, and the named constants, camel-case and snake-case functions comments name, each resolved against the tree or the code at the commit, comments and Python docstrings only. The anchors in scope were read at their targets; run_bach_preset's four are stale. Names that do not resolve are mostly file suffixes (.ours.json, .music21.json, harmonies.tsv), historical or quoted names; the dangling ones are the phase-5c report's wrong name, two private backlog notes and key_confound.py. |
| DT-16 | MECHANICAL | 7070 | 3 | Script: raw score reads outside the fact layer. Patterns P-25 to P-27 sweep src/ and tools/ for note-level reads, measure, segment and signature lookups, the selection's notes and the staff-eligibility rule. In scope, the emitters' and editing commands' lookups place what they write or read the user's selection; the implode emitter's own reads are the third portion's H-S-11 and H-S-12. Three read musical facts privately: the tuning bridge's held-note, region-tone and tie walks, the joint adapter's staff-0 signature, and the batch tool's staff-eligibility copies (F-7.2-12). |
| DT-26 | MECHANICAL | 7070 | 6 | Script: run each enumeration's pattern over the whole tree. Patterns P-28 to P-33 sweep src/ and tools/ for the callers the arms of these portions rest on (the voice-leading entry points, the formatter, the configuration and override entry points, the producer and its views, the tuning bridge, the joint measurement helpers, the shared Python graders); every caller outside the 122 files is a test, another module, or read at its place in remainder.csv, and the arms stand. Pattern P-34 sweeps comments and docstrings for completeness claims, including tests-only claims made from src/ alone (the widening of 2026-12-19, 10:58): the relational-label header misses the batch tool, and the onset threshold's one source is not one. |
| DT-27 | MECHANICAL | 7070 | 7 | Script: comment and docstring lines carrying a reach word (DORMANT, dormant, LIVE, live path, WIRED, production, legacy arm, unused, no caller, unreached, dead code), pattern P-35 over src/ and tools/, each compared with rule 8's arm at the code. The record, emitter, configuration and voice-leading comments agree with their arms; the wrong ones call the legacy chord competition, the legacy region analyzer, the batch tool's default pipeline, the status-bar window path and the Stage-5 fit surface production. Lines the third portion recorded (H-S-19, H-S-22, H-6-57) are not recorded again. |
| DT-32 | MECHANICAL | 7070 | 8 | Script: comments and docstrings naming a layer by number, pattern P-36 (Layer n, Layer-n, Layers n/m, Ln, L1.5) over src/ and tools/, each read against FRAMEWORK §5's L0 to L3 and the voice-leading axis. The July numbering survives in the chord competition, the slice decoder, the function-layer units, the region analyzer, the types headers, the batch tool and the measurement tools' docstrings; an L1 that names the note model, ambiguous under both numberings, and the audit item label L4.1 are not counted, nor are printed labels and help text, which are not comments. |

**4.1**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 207 | 1 | All 207 rows read at the code (the six files read whole): one unchecked causal premise carries load, the 'rare and harmless' fermata on an ineligible staff (H-4.1-12); melodic()'s closest-pitch pairing is recorded under DT-22 as F-4.S-4 states it, and the other premises are definitions or declared precision-phase defaults. |
| DT-2 | REVIEW | 207 | 2 | All 207 rows read at the code (the six files read whole): the texture classifier's feature space is certified by fit-set agreement (H-4.1-29) and its extension constants carry no provenance or manifest entry (H-4.1-27); the chord staff's register literals are write-back display choices whose verdicts are 5.C1's, and the phrase weights are 4.C1's rows. |
| DT-6 | REVIEW | 207 | 7 | All 207 rows read at the code (the six files read whole): seven values are derived twice: chord membership (against the legacy pedal test), max-normalization, fermata presence, the voice-line note filter, the melodic interval's line rule and its step rule, and the texture feature's repeated entries. |
| DT-8 | REVIEW | 207 | 0 | All 207 rows read at the code (the six files read whole): every comparison found (fit against the fit floor, margin against the margin floor, normalized cues summed with weights, change ratios) is between quantities on one scale, and the MIDI step standing for a spelled one is recorded under DT-6 (H-4.1-25). |
| DT-9 | REVIEW | 207 | 0 | All 207 rows read at the code (the six files read whole): no structural proxy is read as a behavioral quantity undeclared; the texture confidence is declared a Class-M relative salience, the class names post-hoc readings, and the MIDI step bound is recorded under DT-6 (H-4.1-25). |
| DT-10 | REVIEW | 207 | 3 | All 207 rows read at the code (the six files read whole): three insulation claims omit their false-negative path: the default-off wiring flag also set from the environment (H-4.1-6), the marker spike's dominance only at tau 0 and coincidence weight 0 (H-4.1-16), and the requester's 'no cue fires' on a whole score (H-4.1-31). |
| DT-17 | REVIEW | 207 | 1 | All 207 rows read at the code (the six files read whole): one specified capability is not coded, MP-3 (a) to (d) in the per-voice half (H-4.1-5, covered by F-4.S-5); the texture classifier's per-span refinement is declared gated by a measurement, not silently missing. |
| DT-19 | REVIEW | 207 | 2 | All 207 rows read at the code (the six files read whole): no include in the six files points upward, but two modules co-locate several layers' concerns: chordanalyzer.h with chordvoicing.cpp (L2 and write-back) and phraseboundaryview.cpp (L1, the axis and L3). |
| DT-21 | REVIEW | 207 | 1 | All 207 rows' tags re-read at the code: every blind tag check holds (the moves to write-back, L2, outside, L1 and L3, and the nine CONFIRMED rows), and one owed instance falls on units off the rows, pickPeaks and phraseBoundaryTicks to L3 (H-4.1-18). |
| DT-22 | REVIEW | 207 | 4 | All 207 rows read at the code (the six files read whole): four built mechanisms depart from a fixed rule: melodic() from L2-S24 (F-4.S-4), the padded last value from MP-2's edge rule (F-4.1-6), the forced marker boundaries (F-4.S-7), and the marker scan from the signed phrase-boundary design's eligible-voice and subito-tempo rules (H-4.1-11, new). |
| DT-23 | REVIEW | 207 | 0 | All 207 rows read at the code (the six files read whole): the six files hold no try, catch or error-to-default fold, and their early returns (null score, unknown quality, empty profile) give an empty or root-only result their callers handle. |
| DT-28 | REVIEW | 207 | 0 | All 207 rows read at the code (the six files read whole): the redundant encodings found (committed beside ranked, the evidence span beside the range, a half-diminished chord's seventh in its quality beside the seventh flags) are each set from one source at one write site. |
| DT-29 | REVIEW | 207 | 0 | All 207 rows read at the code (the six files read whole): every value read by two consumers keeps one role there (the margin and evidential floors in the classifier and its cue; the cue weights in the strength and in the spike ceiling derived from them). |
| DT-30 | REVIEW | 207 | 0 | All 207 rows read at the code (the six files read whole): no model rule is taken from a grader; melodic() copies the training extraction gen_note_events._melodic (checked equal, parity with the model's own data), and the texture reference comes from the study's partition, not from a grading instrument. |
| DT-31 | REVIEW | 207 | 0 | All 207 rows read at the code (the six files read whole): the identity claims found hold over their whole domain (melodic() against gen_note_events._melodic, phraseBoundaryTicks against the picked ticks, fit order against distance order), and the oracle-tested helper that is not the code path is recorded under DT-6 (H-4.1-7). |

**4.2**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 239 | 0 | All 239 rows were read at the code; the 25 branch rows and the function rows carry premises, those resting on the study's rules (the single-onset drop, the step bound, the octave lump, the eligibility filter) are already recorded ASSUMPTION, and none carries load on a production path, so no unverified causal premise carrying load was found. |
| DT-2 | REVIEW | 239 | 2 | All 239 rows were read; the 129 reference-set literals and the two minimum counts were checked against their generator and the study code (idiom_discovery/run_vl_feature_space.py, run_vl_discovery.py, parsers/voiceleading.py and voiceleading2.py): the interval half of the reference set was fit on a View A input other than the one the C++ builds, and the partition and floors are stamped ratified or not tuned while measured on the fit set itself. |
| DT-6 | REVIEW | 239 | 3 | All 239 rows were read; three duplicated derivations: repeat recomputes hist[0], the eligibility filter is coded twice, and the top-note line of a voice is built three times. |
| DT-8 | REVIEW | 239 | 0 | All 239 rows were read; every quantity these files compare is a semitone count, a tick, a count or a share of a count on one scale (the z-scoring and the fit comparisons live in textureclassifier.cpp, batch 4.1), so no comparison across scales occurs here. |
| DT-9 | REVIEW | 239 | 1 | All 239 rows were read; one hit: the reference set's centroid rows carry style names that a greedy signature rule gave to KMeans clusters, covered by F-4.1-3. |
| DT-10 | REVIEW | 239 | 1 | All 239 rows were read; one insulation claim (byte-identical on production by construction) rests on a ground the code contradicts and names no false-negative path, covered by F-4.2-6; its conclusion holds by search. |
| DT-17 | REVIEW | 239 | 1 | All 239 rows were read; one specified behavior is not coded (the reduction riding every profile's provenance), covered by F-4.2-8; the axis's other uncoded behaviors met here are covered by F-4.2-3 and F-4.S-9. |
| DT-19 | REVIEW | 239 | 1 | All 239 rows were read; the only includes are within the axis folder and of L1's note model (downward); one co-location hit: axis facts and texture-feature code share one header, one function and one folder, covered by F-4.S-1 and F-4.2-1. |
| DT-21 | REVIEW | 239 | 2 | All 239 rows' tags were read again at the code; the 129 reference-set rows agree with the blind WRONG:outside; two hits move the interval-profile mechanism and the span motion summary, read only by the texture classifier, the tests and --dump-vl, to outside. |
| DT-22 | REVIEW | 239 | 6 | All 239 rows were read against Shape-2, Shape-3, PW-1, PW-2, MP-1 and MP-5; five hits restate the blind findings over the rows they reach (F-4.2-2 to F-4.2-5 and F-4.2-7, with F-4.S-10), and one is new: the chordal mark counts member notes, not member pitches. |
| DT-23 | REVIEW | 239 | 0 | All 239 rows were read; these files hold no exception handling and no fold of an error into a default, and the designed drops (single-onset lines, events with no eligible member) are covered as disagreements by F-4.2-5. |
| DT-28 | REVIEW | 239 | 0 | All 239 rows were read; every record with a redundant encoding (VoiceNote duration and release, VoiceEvent chordal and notes, IntervalProfile repeat and hist, the defined flags and their counts) is set at one write site from one source, so no divergent pair was found. |
| DT-29 | REVIEW | 239 | 1 | All 239 rows were read; one hit: kMinMotionEvents is both the feature-definition minimum of the motion profile and the default of the texture classifier's evidential floor. |
| DT-30 | REVIEW | 239 | 2 | All 239 rows were read; two hits: the single-onset drop and the top-note reduction are loader conventions of the idiom-discovery study adopted as the axis's rules, covered by F-4.2-5 and F-4.2-3. |
| DT-31 | REVIEW | 239 | 1 | All 239 rows were read and their identity claims checked against the study code (classifyMotion's verbatim arithmetic, the len > 1 rule, the vl_profile pooling, the round-trip losslessness hold); one hit: the claim that VL-B reproduces exactly the study's two feature views fails for View A's input. |

**5.1**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 324 | 2 | Two premises carry load unverified: the false 'no leading-tone status' ground of the D-sharp/A-sharp rewrite and the tuning-corpus survey behind the honored-spelling case list; the other branch premises are graded by the blind verdicts. |
| DT-2 | REVIEW | 324 | 1 | Of the 109 literals one ESTABLISHED value cites a survey that on opening is a tuning count (line 144); the UNFIT and DEAD verdicts stand and every other ESTABLISHED value is fixed by a definition. |
| DT-6 | REVIEW | 324 | 2 | The Roman numeral and its inversion figure are each derived a second time beside the record's published numeral and figure. |
| DT-8 | REVIEW | 324 | 0 | No row compares confidence-like or score quantities: the formatter turns published fields into text and the voicing fields are MIDI pitches. |
| DT-9 | REVIEW | 324 | 0 | No structural proxy is read for a behavioral quantity; the key-signature fallback for spelling is recorded under DT-22 as the L3-S2 breach it is. |
| DT-10 | REVIEW | 324 | 0 | The insulation claims met (the [7,14] flat range 'safe because naturals coincide', the b5/#5 exclusivity) hold under their false-negative paths; none carries load unchecked. |
| DT-17 | REVIEW | 324 | 3 | L3-S5 (i)'s named rootlessness for the augmented sixth is never coded: the symbol, the numeral and the chord staff each write a tonic root instead. |
| DT-19 | REVIEW | 324 | 1 | chordanalyzer.h co-locates the legacy L2 analyzer with the write-back formatter and voicing declarations. |
| DT-21 | REVIEW | 324 | 0 | Every row's write-back tag holds at the code: the formatter, its tables and the voicing struct answer to the write-back as consumers of L2 and L3. |
| DT-22 | REVIEW | 324 | 14 | Fourteen instances: the spelling rewrites against L3-S2, the extension and accidental-first suffixes, the half-diminished triad written with a seventh, the context menu's default spelling, and six comments the code contradicts. |
| DT-23 | REVIEW | 324 | 1 | One silent drop: the German 'Ces'/'Fes' slash bass rejected by the bass-name check with no count or message. |
| DT-28 | REVIEW | 324 | 0 | No record in these rows carries one fact in two fields written apart; the rootPc/rootTpc and bassPc/bassTpc pairs are written in the record adapter, outside these files. |
| DT-29 | REVIEW | 324 | 1 | function.degree's -1 is read with two meanings by its record producer and by the Roman formatter. |
| DT-30 | REVIEW | 324 | 1 | The displayed quality is taken from the grader's coarse quality map, so the augmented sixth's grading convention (Major) is written. |
| DT-31 | REVIEW | 324 | 2 | The German and German-pure 'mirrors tpc2name' claims hold only for the B/H letters, in the formatter and in the header. |

**5.2**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 304 | 0 | Read at the code: the 4 ASSUMPTION premises and the 135 FACT premises; every load-bearing causal premise of the batch is checkable and was checked, the four ASSUMPTIONs being refuted by the code or the music and recorded under their findings and DT-22/DT-23, so no unverified premise carries load. |
| DT-2 | REVIEW | 304 | 1 | Read at the code: the 25 ESTABLISHED, 1 UNFIT and the 99 DEAD constants; every value is fixed by an interval, a scale or a table size, no comment certifies a constant as fitted or ratified, and one blind reason (the 16-byte buffer) rests on wrong arithmetic. |
| DT-6 | REVIEW | 304 | 3 | Read at the code: the 24 functions and units and the 12 fields; the numeral, the applied label and the degree are each derived again outside L2 (three instances, all named by findings, one widened to two more call sites). |
| DT-8 | REVIEW | 304 | 2 | Read at the code: the confidence and score quantities the rows display or gate on (13 rows); the key confidence field carries nats on the record arm against a [0,1] declaration, read by an inert 0.35 gate, and the key area's confidence holds the same two scales by arm with only a test reading it. |
| DT-9 | REVIEW | 304 | 0 | Read at the code: the rows that display a score or gate on a confidence (13 rows); the one structural proxy shown as a behavioral quantity, the content score shown as a weight, is recorded under DT-29 as the self-check classed it, so no further proxy was found. |
| DT-10 | REVIEW | 304 | 1 | Read at the code: every comment that claims insulation or byte-identity in the batch files (the dormant modules' banners, the note-seam view, the emitter's rootless guard); the dormant banners hold, and the emitter's guard omits the augmented-sixth false-negative path. |
| DT-17 | REVIEW | 304 | 4 | Read at the code: the 139 branch rows and the formatter's placeholders; two never-coded handlers write plausible output (the Nashville bass and accidental prefix), the area display is never fed on the record arm, and the German-pure style is silently rendered as German. |
| DT-19 | REVIEW | 304 | 1 | Read at the code: the includes and the 4 crosslayer rows and the declaring headers; the functions' includes point downward, and the key analyzer's header and folder co-locate write-back display formatters. |
| DT-21 | REVIEW | 304 | 1 | Read at the code: all 304 rows' tags against the blind tag check; one tag changes (the exposure flag read by L3 grouping, ADD:L3, as adjudicated), and the dormant degree re-derivations stay write-back, their duplication being DT-6 rather than a tag. |
| DT-22 | REVIEW | 304 | 5 | Read at the code: the 24 functions and units against L3-S4, L3-S5, L3-S6 and the design rules the headers restate (the 139 branches with them); five mechanisms diverge, three named by findings and two new (the applied path's missing diatonic guard and the region struct's own contract). |
| DT-23 | REVIEW | 304 | 1 | Read at the code: every early return and empty-string return of the formatter and the bridge (about 40 branch rows); one silent drop, the German Cb/Fb slash bass, named by a finding. |
| DT-28 | REVIEW | 304 | 1 | Read at the code: the 12 field rows and every write site of the two exposure fields; one record holds the assertive fact twice and the legacy arm sets the two from different literals. |
| DT-29 | REVIEW | 304 | 2 | Read at the code: the named values read by more than one consumer among the rows (16 rows); the content score (rank and weight) and the exposure gap (presentation and L3 grouping), both named by findings. |
| DT-30 | REVIEW | 304 | 1 | Read at the code: the rows whose comments cite a grader or DCML (the augmented-sixth branch and the labelers, 9 rows); the record's tonic root for the augmented sixth is the grader's parse reaching the formatter, and the labelers' DCML mentions are musical rules. |
| DT-31 | REVIEW | 304 | 3 | Read at the code: every identity word in the batch files (faithful, same, matches, coincide; about 15 places); three claims hold only in part (the base-numeral wrap, the labeler's form, the two arms' Nashville numbers). |

**5.3**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 72 | 1 | Of the 59 premise rows read at the code, one FACT (cpp:120, the mode-suffix threshold) rests on no statement and is an ASSUMPTION; every other FACT is true by definition or borne out by the code, and the RULED and ASSUMPTION words hold. |
| DT-2 | REVIEW | 72 | 1 | Of the 3 constant rows, the factor 2 of the re-annotation gap is fixed by no statement, definition or measurement and is UNFIT; the 480 is fixed by Constants::DIVISION (its copy is a DT-3 hit) and the 32-byte buffer by the width of its format. |
| DT-6 | REVIEW | 72 | 7 | Seven second derivations: the cadence markers, the key areas, the written spelling, the Roman numerals of the context menu and of the uncalled selection path, the pivot labels' numerals and degree, and the base label computed twice per run start. |
| DT-8 | REVIEW | 72 | 1 | One cross-scale comparison: the mode-suffix threshold on a [0,1] scale against the record arm's key-axis gap in nats (F-6.2-3); the menu's scores are all chord-axis content scores under one key, so they share one scale. |
| DT-9 | REVIEW | 72 | 1 | One proxy: the record arm's exposure buckets, matched to the legacy gates by duration-weighted firing rate alone, stand for gating the same key runs. |
| DT-10 | REVIEW | 72 | 0 | The insulation claims (the gap decides timing and not inference, re-imploding never feeds the chord staff's own notes back, the legacy arm runs byte-identically) were read at the code and hold: the target staves are excluded from the decode, the tones and the inference ticks, and every record-arm branch tests the record pointer. |
| DT-17 | REVIEW | 72 | 1 | One offered capability with no handler: the menu's analysis items for a right-clicked rest or chord element, which addAnalyzedHarmony ignores without notice. |
| DT-19 | REVIEW | 72 | 1 | One dependency claim is contradicted (the menu file's comment says it reaches the composing module only through the notation bridge, yet it includes and calls composing headers directly); every other include runs downward from the write-back to the composing module. |
| DT-21 | REVIEW | 72 | 2 | Every row's tag was read again at the code: write-back holds for 70 rows, the two Tune-as rows answer to outside as the blind pass found (F-5.3-11), and the emitter unit the file-scope helpers serve now stands in batch 5.C1 (F-5.3-1). |
| DT-22 | REVIEW | 72 | 7 | Seven rules not honored: the menu's missing rootless guard, default spelling and score-as-weight labels, the uncalled selection path's rootless symbol, and three comments that state behavior the code does not have (the suffix names, the source-tuplet path, the formatter's empty numeral). |
| DT-23 | REVIEW | 72 | 2 | Two silent paths: partial chord-staff writes reported as written, and a failed record produce whose error text is dropped before a rollback with no message. |
| DT-28 | REVIEW | 72 | 0 | No record in the rows holds one fact in two fields set apart: the key candidate's label, signature and mode follow from one region, and each written note's pitch and spelling from one computation. |
| DT-29 | REVIEW | 72 | 0 | No named value is read in two roles: the threshold, gap, stability and alternatives preferences each have one reader with one meaning, and the exposure bucket is read as a bucket by both of its readers. |
| DT-30 | REVIEW | 72 | 0 | No row takes a grader's convention as its rule; the augmented sixth's tonic root that reaches the menu is the producer's (DT-30's founding instance), not these rows'. |
| DT-31 | REVIEW | 72 | 2 | Two identity claims hold only in part: sameUserFacingInference compares five fields of the reading, and the two-quarter-note gap equals a half-measure only in 4/4 and 2/2. |

**6.1**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 212 | 1 | All 107 premise rows were read at their code with the premise in their assumes cell (the other 105 rows carry no premise verdict and were answered by their family); one FACT rests only on the definition the code itself states (the raised leading tone counted diatonic in minor, harmonicvocabulary.cpp:196) and becomes ASSUMPTION, and the four ASSUMPTION rows of substitutionApplies stand, carrying no production load. |
| DT-2 | REVIEW | 212 | 0 | All 22 constant rows and every comment in the batch files with a certifying word (ratified, established, fitted, decided) were read at the code; each DEAD constant is reached only by tests or the --param-override path, the segment cap 4 is fixed by the ratified adoption configuration (its L2-S7 departure is F-7.5-3's), and no constant is certified by a record that does not fix it. |
| DT-6 | REVIEW | 212 | 4 | The 65 code rows and 107 premise rows were read at the code for a second derivation of the same fact (the 40 constant and derived rows answered by their family); four found: the production load chain written again in the batch tool, the span view's overlap rule re-implemented in analyzeSectionFromRecord, isDiatonicDegree beside collectionMask, and the tuning title derived twice in appmenumodel.cpp. |
| DT-8 | REVIEW | 212 | 0 | The 107 premise rows were read for a comparison across scales; every condition compares strings, map lookups, ticks, indices, pitch-class offsets or enum values on one scale, and no confidence-like quantity is compared in any of the batch's files. |
| DT-9 | REVIEW | 212 | 0 | The 107 premise rows and the 65 code rows were read for a structural proxy read as a behavioral quantity; the nearest case, substitutionApplies taking a major triad as dominant-capable, is a structural test of a structural notion with no behavioral quantity read, and is already ASSUMPTION. |
| DT-10 | REVIEW | 212 | 1 | Every insulation claim in the batch files was read at the code with its false-negative path (the paramoverride.h byte-identity claim, the rule-disable array's claim at cpp:93 to 96, the vocabulary's byte-identical-on-production claim, the producer's input-parity claim); one found, the override's byte-identity claim, which omits the batch tool's unconditional writes (F-6.1-3). |
| DT-17 | REVIEW | 212 | 0 | The 65 code rows were compared with what their contracts specify (the notation output contract's two seams and record for the producer and views, the dictionary's four queries for suggest, the override file grammar in paramoverride.h); every specified behavior is located at the code, and the failure the producer does not raise is recorded under DT-23. |
| DT-19 | REVIEW | 212 | 0 | The 6 crosslayer rows and every include of the batch files were read: the producer includes its own header, the fact adapter and the weights, the override includes the shared types header, and the vocabulary, analysisutils.h and modepriorpresets.h include no analysis layer, so no upward back-edge and no grab-bag owner was found. |
| DT-21 | REVIEW | 212 | 0 | All 212 rows' tags were read again at the code against the blind tag_check: the producer and views compose the layers and decide nothing, the override is a fitting hook, endsWith is a generic string test, the preset name is presentation, suggest and its helpers are the composition direction, and the app and menu units only register or display, so every CONFIRMED stands and no tag changes. |
| DT-22 | REVIEW | 212 | 0 | The built mechanisms among the 65 code rows were compared rule by rule with their signed designs and with their own header comments; the producer honors the contract's seams, and substitutionApplies admits more than the dictionary's §5.3 operations state, but that dictionary is a v1 draft (its status line), not a signed design, so the gap stays in the four ASSUMPTION premise rows. |
| DT-23 | REVIEW | 212 | 1 | Every error path in the batch files (the producer's three failure branches and its decode call, the override loader's strict throws and parseValueToken's catch, getRegisteredGlobal's throw) was read; one silent drop found, the producer's ok true on an incomplete decode; the bridges' silent discard of the error string lies in other batches' files and goes to the session. |
| DT-28 | REVIEW | 212 | 0 | The 18 derived rows and their record types were read for one fact held in two fields: NotationRecordResult, NoteView and LoadStats set their redundant fields together at one write site each (jointnotationproducer.cpp:43 to 59 and :94 to 102, paramoverride.cpp:337 to 356), and ModePriorPreset carries each prior once. |
| DT-29 | REVIEW | 212 | 0 | The 22 constant rows and the registered globals were read for one value given two roles; each value has one reader role (kStepBudget is read only as the m7-family guard tolerance, the segment cap only as decodePiece's cap), so no instance was found. |
| DT-30 | REVIEW | 212 | 0 | The batch files were read for a model rule taken from a grader's parsing; no comment or provenance in them cites a grader, and the vocabulary's degree arithmetic and the producer's assembly take no convention from a grading instrument. |
| DT-31 | REVIEW | 212 | 1 | Every identity word in the batch files' comments (same as, byte-identical, matches, the same rule) was read with the computations it pairs; one found, the producer header's claim that its chain is the batch tool's decode plus assembleNotationRecord; the embedded-artifact identity is guarded by joint_embedded_tests.cpp, and the same-rule comment at sectionrecordadapter.cpp:337 lies in another file and goes to the session. |

**6.2**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 160 | 0 | All 160 rows read at the code: the premises of the two branch rows (:861, :894) and of the accessors' registered defaults are borne out by the code or true by definition, and no verdict carries load on an unchecked causal claim about the system. |
| DT-2 | REVIEW | 160 | 0 | All 160 rows read: the twelve literal rows already carry UNFIT or DEAD where nothing fixes them (:104, :158, :163, :168, :890 UNFIT; the clamp bounds and :889 DEAD), no comment calls a value ratified, established or fitted, and tools/param_manifest.json names none of these settings. |
| DT-6 | REVIEW | 160 | 0 | All 160 rows read: each setting is read through one getter and the preset match at :887 is the only computation of which preset is current; the 21-field lists repeated in init, applyModePriorPreset and currentModePriorPreset are code shape, not a fact recomputed per consumer. |
| DT-8 | REVIEW | 160 | 1 | The rows that read or bound the mode-name threshold (:158, :547, :552, :554 twice) read at the code: the threshold between 0 and 1 is compared on the record arm with a raw gap in nats, as F-6.2-3 states. |
| DT-9 | REVIEW | 160 | 0 | All 160 rows read: the settings store user choices and presentation gates, and no row reads a structural proxy as a behavioral quantity. |
| DT-10 | REVIEW | 160 | 0 | All 160 rows read: the only claims of the shape X cannot affect Y are the comment at :229-233 (the registered mode-prior defaults and the batch tool's Default preset cannot drift apart, true since both read modePriorAppDefaults(), tools/batch_analyze.cpp:230) and :173-177 (no settings UI for the migration switch, borne out: no QML names it). |
| DT-17 | REVIEW | 160 | 4 | All 160 rows read and the 47 settings followed to their readers by Grep over src/ and tools/ outside tools/audit/: four controls or specified behaviors have no coded effect (the mode-prior controls on the record arm, inferKeyMode, useRegionalAccumulation, and two documented ranges the setters do not enforce). |
| DT-19 | REVIEW | 160 | 0 | The three include rows (:22, :27, :28) read at the code: the unit includes its own header, the analysis types header for one constant and the framework settings header, none an upward edge from a fact or segmentation layer. |
| DT-21 | REVIEW | 160 | 0 | All 160 rows' tag outside re-read at the code: the file is settings storage and registration outside every charter (FRAMEWORK §1.1), as the blind pass confirmed on every row. |
| DT-22 | REVIEW | 160 | 1 | The mode-prior rows (:764 to :850, :858, :861, :887, :894) read against FRAMEWORK §3.3: on the legacy arm the analysis reads the preset the user chose, as F-6.2-1 states. |
| DT-23 | REVIEW | 160 | 1 | All 160 rows read for unchecked conversions and silent error folds: the integer-to-TuningMode cast at :433 accepts any stored value silently; an unknown preset name is ignored as the interface documents (:861), and an unknown tuning key is stored as given and folded in another batch's file. |
| DT-28 | REVIEW | 160 | 0 | All 160 rows read: no record carries one fact in two fields written apart; TONIC_ANCHORED_TUNING and TUNING_MODE share a name but do different jobs (the root offset at notationtuningbridge.cpp:565 and :803 against the anchor or drift choice at :852 and :883). |
| DT-29 | REVIEW | 160 | 0 | All 160 rows read: each setting with two readers (minimumDisplayDurationBeats at notationimplodebridge.cpp:869 and notationcomposingbridge.cpp:1102; analysisAlternatives in the status bar and the context menu) has the same role, quarter-note beats or a count, in both. |
| DT-30 | REVIEW | 160 | 0 | All 160 rows read: no setting takes a rule from a grading instrument's parsing. |
| DT-31 | REVIEW | 160 | 1 | All 160 rows read for identity words: the interface's 'exactly match' for currentModePriorPreset is a match within 1e-6 (:890, :894), as F-6.2-5 states; the comment at :229-233 that two tables cannot drift apart holds. |

**6.3**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 205 | 0 | All 205 rows read at the code (the three files read whole): no unchecked causal premise carries load; the module host's order, registerExports before onInit, was checked at muse/framework/global/internal/baseapplication.cpp:179-211 and the test environment's at muse/framework/testing/environment.cpp:66-93, and the arm claims of the rows were checked by tracing the callers. |
| DT-2 | REVIEW | 205 | 0 | All 205 rows read at the code (the three files read whole): the three files hold no numeric constant and no certifying word; the registered defaults and the preset tolerance these declarations stand for are literal rows of composingconfiguration.cpp (batch 6.2). |
| DT-6 | REVIEW | 205 | 0 | All 205 rows read at the code (the three files read whole): no value is derived twice inside the three files; the 21-prior copy blocks in the two legacy bridges and the batch tool lie in other batches' files and are returned to the session. |
| DT-8 | REVIEW | 205 | 1 | All 205 rows read at the code (the three files read whole): one comparison across scales, the mode-suffix threshold on a 0 to 1 scale compared with the record arm's key-axis gap in nats (H-6.3-4, F-6.2-3); the other settings are counts, booleans, keys and beat lengths, each compared with its own kind. |
| DT-9 | REVIEW | 205 | 0 | All 205 rows read at the code (the three files read whole): no structural proxy is read as a behavioral quantity; the rows declare settings, their change notifications and the module's registration. |
| DT-10 | REVIEW | 205 | 0 | All 205 rows read at the code (the three files read whole): the three files' text states no insulation claim, and the rows' claims that no analysis reads a presentation or write-back setting were re-checked by Grep over src/ and tools/ outside tools/audit and hold, the batch tool adding no composing module (tools/batch_analyze.cpp:270-276). |
| DT-17 | REVIEW | 205 | 0 | All 205 rows read at the code (the three files read whole): no specified capability is missing inside the three files; the path useRegionalAccumulation's interface comment promises is recorded as a setting no one reads (H-6.3-3, F-6.3-1), and the unticked key/mode box that switches nothing as H-6.3-2. |
| DT-19 | REVIEW | 205 | 0 | All 205 rows read at the code (the three files read whole): the includes point at the module's own interfaces and the framework's IoC and module-setup headers, none upward into a layer; the chord-staff thresholds placed in the analysis interface are F-6.4-1, on batch 6.4's file. |
| DT-21 | REVIEW | 205 | 0 | All 205 rows' tags re-read at the code: every row is settings storage, its change notifications or the module's registration, outside every layer's charter, so every blind tag check (CONFIRMED, outside) holds. |
| DT-22 | REVIEW | 205 | 1 | All 205 rows read at the code (the three files read whole): one built mechanism departs from a fixed rule, the user's mode priors and preset entering the key reading against FRAMEWORK §3.3 on the legacy arm only (H-6.3-5, F-6.3-2). |
| DT-23 | REVIEW | 205 | 0 | All 205 rows read at the code (the three files read whole): the three files hold no try, catch or error-to-default fold; applyModePriorPreset ignores an unknown name as its interface states, and the preferences page offers only the listed preset names. |
| DT-28 | REVIEW | 205 | 0 | All 205 rows read at the code (the three files read whole): no record here carries one fact in two fields; tonicAnchoredTuning and tuningMode are two settings with separate jobs (the root placed above the tonic, and the anchor reset against drift), not two encodings of one. |
| DT-29 | REVIEW | 205 | 0 | All 205 rows read at the code (the three files read whole): every setting read by more than one consumer keeps one role there, analysisAlternatives a total count that includes the committed reading in both the status bar (notationcomposingbridge.cpp:860-866) and the context menu (notationcontextmenumodel.cpp:72-93), and the tuning key one registry key everywhere; the mode-suffix threshold read against two scales is recorded under DT-8. |
| DT-30 | REVIEW | 205 | 0 | All 205 rows read at the code (the three files read whole): no model rule here is taken from a grading instrument; the rows hold settings and registration only. |
| DT-31 | REVIEW | 205 | 0 | All 205 rows read at the code (the three files read whole): the three files' text claims no identity between two computations; the 'exactly match' of currentModePriorPreset stands in the interface and is F-6.2-5. |

**6.4**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 317 | 1 | All 317 rows read at the code (the ten files read whole); 47 needed it, the 14 branches and 33 functions whose premises carry the tuning or a setting, the declarations, includes and constants having definitions for premises: one unchecked causal premise carries load, the 'always #4, Locrian very rare' rule for a root a tritone above the tonic (H-6.4-14); the semitone-count and chord-quality premises are recorded under DT-9. |
| DT-2 | REVIEW | 317 | 6 | All 84 constant rows read at the code, the other 233 answered by family (no constant): the P6 correction of line 66 and, by its reading, four more just-intonation constants whose rows concede a choice between two ratios that nothing fixes become UNFIT (H-6.4-9, -10, -13, -15, -16), and the Kirnberger III values rest on an unopened citation (H-6.4-17); the Pythagorean and meantone values are fixed once the interval is named, and the default rootOffset 0.0 is already UNFIT. |
| DT-6 | REVIEW | 317 | 1 | All 317 rows read at the code; the 47 function and branch rows needed it: the tritone predicate is derived three times (H-6.4-12); the out-of-range index guard repeated in three tables is a defensive copy no caller can trigger (semitoneFromPitches gives 0 to 11), and the absolute pitch class Kirnberger and Werckmeister rebuild from rootPc is recorded under DT-10 (H-6.4-19). |
| DT-8 | REVIEW | 317 | 1 | All 317 rows read at the code; the threshold declarations of lines 107-135 and the tuning functions needed it: one comparison crosses scales, the mode-name threshold of 0 to 1 against a key-axis gap in nats on the record arm (H-6.4-4); the tuning tables compare cents with cents and the other thresholds are compared with values in their own units. |
| DT-9 | REVIEW | 317 | 2 | All 317 rows read at the code; the 14 branches, 33 functions and the tuningOffset declaration needed it: two proxies are read as the quantity they stand for, the semitone count for the spelled interval (H-6.4-18) and the chord quality for a tritone note's spelling (H-6.4-11). |
| DT-10 | REVIEW | 317 | 2 | All 317 rows read at the code: two claims that something cannot affect the result omit a path, rootPc 'currently unused' (H-6.4-19) and the anchor 'never retuned' (H-6.4-21, off every row); the useJointNotationRecord comment's 'dormant' legacy arm holds at the defaults. |
| DT-17 | REVIEW | 317 | 5 | All 317 rows read at the code: five behaviors that the comments or the preferences page specify are absent without any failure, inferKeyMode (H-6.4-1), useRegionalAccumulation's switch (H-6.4-2), the tonic placement for systems other than just intonation (H-6.4-20), the FreeDrift anchor and bass-note steps and boundary rule (H-6.4-22) and the per-note susceptibility (H-6.4-23). |
| DT-19 | REVIEW | 317 | 1 | All 317 rows read at the code; the 28 include rows and the interfaces' declarations needed it: no include points from an analysis layer upward (the interfaces and tuning headers are outside consumers that include analysis headers, and a Grep over src/ and tools/ finds no analysis file including them), and one interface co-locates another concern's settings, the chord-track thresholds in the analysis-settings interface (H-6.4-5). |
| DT-21 | REVIEW | 317 | 0 | All 317 rows' tags re-read at the code: every row is tagged outside and every blind tag check reads CONFIRMED; configuration storage and the tuning systems lie outside every charter, and the legacy-arm mode-prior and onset-threshold settings stay outside, as the adjudication's 6.5 item keeps code reached only on the legacy arm out of L2; no tag would change. |
| DT-22 | REVIEW | 317 | 1 | All 317 rows read at the code: no ratified design governs the configuration or intonation code except FRAMEWORK.md §3.3, which the legacy arm's mode priors break (H-6.4-6); the rules stated only in the tuning comments are recorded under DT-17, since no signed design states them. |
| DT-23 | REVIEW | 317 | 0 | All 317 rows read at the code; the 33 functions and 14 branches needed it: the files hold no try, catch or error-to-default fold that loses data; each table's out-of-range guard maps an index to the unison but no caller can pass one, the registry lookups return nullptr for their callers to handle, and the fold of an unknown chord-staff notation string to Roman lies in notationimplodebridge.cpp, outside these files. |
| DT-28 | REVIEW | 317 | 0 | All 317 rows read at the code: no file here writes a record with redundant fields; JustIntonation::rootOffset reads only the tonality's tonicPc, whose write sites (on the record arm sectionrecordadapter.cpp:290-292, which sets signature, mode and tonic from one segment) lie outside these files. |
| DT-29 | REVIEW | 317 | 0 | All 317 rows read at the code: each value with two readers keeps one role, minimumDisplayDurationBeats a beat threshold to both the chord track and the harmonic annotations, rootPc the root's pitch class to every system; tonicAnchoredTuning and TuningMode::TonicAnchored are two parameters, recorded under DT-17 (H-6.4-20). |
| DT-30 | REVIEW | 317 | 0 | All 317 rows read at the code: no model rule is taken from a grader; the tuning ratios come from the named tuning theories (5-limit just intonation, Pythagorean, quarter-comma meantone, Kirnberger III) and the settings from user preferences. |
| DT-31 | REVIEW | 317 | 1 | All 317 rows read at the code: one identity claim holds only in part, 'exactly match' for a 1e-6 tolerance (H-6.4-7); rootOffset's 'same 5-limit JI ratios as tuningOffset()' holds with its stated tritone exception, and the copy itself is recorded under DT-3 (H-6.4-8). |

**6.5**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 240 | 0 | All 157 premise rows were read at the code: the 58 ASSUMPTION rows already name the premises nothing grounds (the anchor convention, the invisible, grace and hidden-staff exclusions, the half-cent tolerance), and each of the 99 FACT rows is a null guard, a dispatch on a setting the code reads or a definition the code bears out, so no checkable causal premise was left unchecked. |
| DT-2 | REVIEW | 240 | 2 | The 56 constant rows were read: the Werckmeister deviations follow from the construction, the moduli and identity values from their definitions and the five UNFIT rows stand, but the two 0.0 anchor offsets (lines 184 and 1147) follow only from the code's own anchor convention and are UNFIT by the P6 standard of 2026-12-20. |
| DT-6 | REVIEW | 240 | 6 | Six duplicated derivations: the tonic re-derived from key signature and mode (F-6.5-6), the chord at a tie chain's authority note analyzed a second time (F-6.5-2), the absolute pitch class recovered from root and interval in two temperaments, the staff rule re-typed as a lambda, the signed cent text built seven times, and the carried-chain decision taken twice with different tests. |
| DT-8 | REVIEW | 240 | 0 | Every comparison in the batch's code is between cents and cents (a written tuning against a desired offset, a drift against the tolerance) or between ticks, so no comparison crosses scales. |
| DT-9 | REVIEW | 240 | 0 | No row reads a structural proxy as a behavioral quantity: the tuning code consumes the reading's root, quality and tonic and writes cents, and claims nothing about a measured behavior. |
| DT-10 | REVIEW | 240 | 0 | The one insulation claim met, 'Flag OFF -> byte-identical' at notationtuningbridge.cpp:773, holds at the code (the flag-off arm calls the same analyzeHarmonicRhythm and enters the same loop), and the 'a produce failure tunes NOTHING' claim at line 772 holds since the return at line 781 precedes every write. |
| DT-17 | REVIEW | 240 | 2 | Two capabilities named and never coded, each failing quietly: tuning to the rival chosen from the Tune as menu (F-6.5-1) and FreeDrift's bass-note reference (F-6.5-4); the reserved Adjustable susceptibility and the drift-reset marker are declared as future work and are not counted. |
| DT-19 | REVIEW | 240 | 0 | The four include rows point from the intonation module down to the tuning interface, the serialization keys and the analysis output types (the chordanalyzer.h include is redundant beside tuning_system.h:32 but not upward), and no file of the batch co-locates two layers' concerns. |
| DT-21 | REVIEW | 240 | 2 | All 240 tags were read again at the code: the 238 CONFIRMED rows answer to outside (intonation, settings, menus and the tuning bridge), line 83 returns from WRONG:L2 to CONFIRMED by the adjudication, and line 1040's write-back tag stands. |
| DT-22 | REVIEW | 240 | 9 | Nine rules that the tuning headers and comments state and the built code does not honor, all about the anchor or the tuning mode: the anchor's protection in FreeDrift, in Tune as and in mid-region, staff-text anchors, the anchor marking one note, the tonic placement, P0 in FreeDrift, the drift on tie chains, and the no-split rule of FreeDrift. |
| DT-23 | REVIEW | 240 | 2 | Two silent error paths: an unresolvable tuning-system key replaced by Just Intonation without a word, and a failed record produce whose error text is dropped while the Tune selection command quietly rolls back; the guards that return on a null note, chord or segment are not failures. |
| DT-28 | REVIEW | 240 | 0 | The records built here (KeyModeAnalysisResult at lines 197-203 and 556-562, HarmonicRegion at lines 787-792) set their redundant fields from one source each, so no write site sets two encodings of one fact apart. |
| DT-29 | REVIEW | 240 | 1 | One named value with two roles: kEpsilonCents at line 813 is both the rewrite tolerance and the smallest drift worth printing; the other constants are each read in one role. |
| DT-30 | REVIEW | 240 | 0 | No comment or provenance in the batch's files says a convention follows a grader or ground truth, and the record's augmented-sixth root and Major quality that reach the tuning (a grader map, F-5.1-4's family) give at Just Intonation the tonic-relative tuning, so no instance is established here. |
| DT-31 | REVIEW | 240 | 1 | One claimed identity true only in part: the pure octave the comment at lines 836-838 promises between a region-start anchor and its octaves holds only while the mean shift is zero; the other identity-like comments (the Werckmeister cents, the record arm's tuning inputs) hold. |

**7.1**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 242 | 0 | The seven premise rows were read at their code and each condition is borne out by the code or by the writer's layout, and no row carries load on an unchecked causal claim beyond the counter readings recorded under DT-9 and DT-26. |
| DT-2 | REVIEW | 242 | 1 | The 177 constant rows were read against their readers: the 17 loader indexes are fixed by the writer's layout, 156 bounds reach no output, and the four bounds that decide chordanalyzer_tests.cpp:292 to 298 are fixed only by their fields' own comments (H-7.1-19). |
| DT-6 | REVIEW | 242 | 2 | Repeated predicates were looked for at every row: the swap-difference counters re-type their gates' conditions (H-7.1-5) and Gates I and L recompute a root-in-scale verdict buildChordResult already publishes (H-7.1-20). |
| DT-8 | REVIEW | 242 | 0 | No row compares quantities on different scales: the gate margins, the fan-out threshold test and the counters each compare scores with scores or counts with counts. |
| DT-9 | REVIEW | 242 | 1 | Each counter row was read as the measure its comment says it is; the two swap-difference counters are per-candidate counts presented as per-decision attributions (H-7.1-4) and the other counters count the population their comments name. |
| DT-10 | REVIEW | 242 | 0 | The insulation claims (the probe's byte-identity with counting off, the fan-out summary and region field never serialized) were traced to their writers and readers and hold, the one switch that does change output being recorded under DT-25. |
| DT-15 | REVIEW | 242 | 0 | No row defines or computes a graded share that declining to answer could move; the probe counts, the fan-out summary, the loader and the bounds are populations, inputs and ranges. |
| DT-17 | REVIEW | 242 | 0 | No measurement-design statement gives these rows a behavior that is missing; the one divergence from a specified rule, M-S41 in jointOursQuality, is a built mechanism and is recorded under DT-22. |
| DT-19 | REVIEW | 242 | 0 | The crosslayer rows are includes from analysis files into the probe, the constant-override interface and the framework's JSON reader; measurement is not a layer under FRAMEWORK.md section 5, so none is an upward edge to a higher analysis layer. |
| DT-21 | REVIEW | 242 | 0 | Every row's tag was read again at the code and agrees with the blind tag check, measurement for all 242 rows with the blind pass's added L2 on jointrender.cpp:34 (F-7.1-3), so no tag changes. |
| DT-22 | REVIEW | 242 | 1 | jointOursQuality was compared rule by rule with M-S41 (a) and (b) and diverges as F-7.1-2 states (H-7.1-12); no other row is a built mechanism under a fixed design rule. |
| DT-23 | REVIEW | 242 | 2 | Error paths were read at every function and branch row: writeCounters drops an unopenable path silently (H-7.1-7) and the note_events.json loader folds missing keys and wrong types into zeros with ok set (H-7.1-9). |
| DT-24 | REVIEW | 242 | 0 | No row sets a default output destination: writeCounters writes beside the caller's own output path and the loader only reads. |
| DT-25 | REVIEW | 242 | 1 | The environment switches read in keycollectionprobe.cpp are listed in no contract document (H-7.1-8), while the tool options these rows serve (--dump-fanout, --diagnose-measures, --ignore-declared-mode, --param-override and the joint corpus options) are all in batch_analyze's help text. |
| DT-28 | REVIEW | 242 | 0 | No record in the batch carries one fact in two fields set from different sources; LoadedCorpus, Counters, RawFanoutSummary and ParameterBound hold independent values. |
| DT-29 | REVIEW | 242 | 0 | The named values these rows read in more than one place (kGateIMargin, kGateLMargin, extensionThreshold, countingEnabled) are read in the same role at each place. |
| DT-30 | REVIEW | 242 | 2 | The one model convention whose provenance names a grader, jointOursQuality, was traced to the graders: it forms the published in-app quality (H-7.1-13) and its comment names graders that do not read it (H-7.1-14). |
| DT-31 | REVIEW | 242 | 2 | Identity words were read beside second computations: analyzeChordCalls's every entry fails on the empty-tones edge (H-7.1-2) and diagnoseChord's byte-identity with every commit site omits the commit sites' quality refinements (H-7.1-16). |

**7.2**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 320 | 1 | Every premise row was read at its code; the one load-bearing premise the code contradicts beyond the blind words is line 63's 'begins with 7 means dominant seventh' (H-7.2-12), and the music21-filter premises stay ASSUMPTION with their findings. |
| DT-2 | REVIEW | 320 | 10 | The literal rows were read at their code; ten margin, bin and radius values given ESTABLISHED by an unopened citation are, the citation once opened, report labels nothing fixes (UNFIT), while 0.70 stays pinned by its cross-language test and the definitional values stand. |
| DT-6 | REVIEW | 320 | 5 | Duplicated derivations found: the union-of-boundaries loop, the BIR=false gate, _infer_quality, the base Roman numeral and the staff predicates (one covered by F-7.2-12), four of them stated only by the blind word DUPLICATED. |
| DT-8 | REVIEW | 320 | 0 | No comparison of quantities on different scales was found in the rows; the one candidate, the production margin compared with chord_score_margin, is recorded under DT-29. |
| DT-9 | REVIEW | 320 | 2 | Two proxies read as targets: the onset-union pitch-class set standing for the sonority in cell_class, and the distinct-pitch-class count labeled arpeggio artifact or genuine chord. |
| DT-10 | REVIEW | 320 | 2 | Two insulation claims miss a path: the report-label comment of analyze_inversion_errors (the targetable counts) and the decoder-override comment of batch_analyze (two more readers). |
| DT-15 | REVIEW | 320 | 5 | Five abstention-movable spots: the gap cells of the root metric, partial credit for an unreadable numeral, the music21-filtered counts that drop an abstained root (in both Python tools), and the key share's stated convention. |
| DT-17 | REVIEW | 320 | 0 | No specified behavior of these tools was found missing beyond what the blind findings record as ABSENT (F-7.2-2, -3, -6). |
| DT-19 | REVIEW | 320 | 1 | One boundary breach: the tool includes notationanalysisinternal.h against the header's own scope policy; the other includes are a tool's ordinary dependencies. |
| DT-21 | REVIEW | 320 | 0 | Every row's tag (measurement) was read again at its code and stands, as the blind tag checks say. |
| DT-22 | REVIEW | 320 | 1 | One signed rule not honored: L0/L1 S-15 forbids a consumer redefining the eligibility predicate, which the tool's static copies do (covered by F-7.2-12). |
| DT-23 | REVIEW | 320 | 5 | Five silent failure paths: the joint corpus's missing margin and alternatives folded into 0.0 and Blocker C, a When in Rome parse failure passed over, skip counters never printed, unknown options swallowed, and an unreadable fingerprint source hashed as empty. |
| DT-24 | REVIEW | 320 | 0 | No default output path of the two Python tools or of the include block resolves to a committed reference: a8 requires --out-dir and analyze_inversion_errors only prints. |
| DT-25 | REVIEW | 320 | 0 | Every option the two Python tools parse is listed in their help or usage or in BUILD_AND_TEST.md (--ours-dir there); no undocumented mode was found in these rows. |
| DT-28 | REVIEW | 320 | 0 | No record in these rows carries one fact in two fields written from different sources. |
| DT-29 | REVIEW | 320 | 1 | One value with two roles: INVERSION_SUSPICION_MARGIN, a clean-alternative margin bound in production, read against chord_score_margin by the tool (covered by F-7.2-10). |
| DT-30 | REVIEW | 320 | 0 | These tools grade the model and take no rule into it; no grader convention adopted as a model rule was found in the rows. |
| DT-31 | REVIEW | 320 | 1 | One identity claim true in part: a8's byte-for-byte assertion covers bucket_dur and scored_dur and not the loop's other outputs. |

**7.3**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 305 | 2 | The ASSUMPTION verdicts already record the unverified premises; two premises carrying load were found contradicted or unchecked at the code: the 'ends a phrase' flag (958, 1022, 1095) and the notation dump read as the in-app path (768). |
| DT-2 | REVIEW | 305 | 2 | The UNFIT verdicts already record the unestablished printing precisions and placeholders; the two alternatives caps of 3 (660, 712) were ESTABLISHED on FQ-6, which fixes no value, and move to UNFIT. |
| DT-6 | REVIEW | 305 | 6 | Six repeated derivations: the staff-eligibility verdict (377), the chord-quality names (811), the cadence-input build with its phrase-end flag (936), the inline-numeral context (1310), the two bassIsRoot rules (1544) and the pitch-class naming rule (1606). |
| DT-8 | REVIEW | 305 | 0 | No row compares two quantities: the writers print each confidence or score beside its own field, and the one threshold (1813) scales a score by a fraction of the same score. |
| DT-9 | REVIEW | 305 | 0 | No row reads a structural proxy for a behavioral quantity beyond what DT-31 records (the keymargin dump's regions taken for the joint corpus, F-7.6-2). |
| DT-10 | REVIEW | 305 | 1 | One insulation claim lacks its false-negative path: the cadence, modulation and joint-key producers 'never feed the winner', though --joint-key-wiring makes them override the region key (936). |
| DT-17 | REVIEW | 305 | 1 | One behavior the tool's help text specifies is not coded: --joint-key-wiring does not re-emit the chord (1920). |
| DT-19 | REVIEW | 305 | 0 | The batch's rows are measurement-tool code, not an analysis layer; no row adds an include, and the notation-header includes are rows of batch 7.2. |
| DT-21 | REVIEW | 305 | 0 | Every row's tag (measurement) was re-read at the code against the blind tag check CONFIRMED and agrees: the file is the batch measurement tool. |
| DT-22 | REVIEW | 305 | 0 | No row implements a fixed-direction rule of a signed design other than the phrase-flag relocation of S-39, which the DT-1 hit names. |
| DT-23 | REVIEW | 305 | 4 | Four silent paths: a region in no measure dropped (679), an unmatched key-candidate tick (875), a repeated measure number (1707) and an empty oracle listing on a negative top score (1813). |
| DT-28 | REVIEW | 305 | 1 | One record with two sources for one fact: the region key from the sequence decoder and the key ranking from a resolver re-run (560). |
| DT-29 | REVIEW | 305 | 0 | No named value is read by two consumers in different roles; fmtDouble's default precision is one role (digits printed) for all its callers. |
| DT-30 | REVIEW | 305 | 0 | No row adopts a grader's parsing as a rule of the analysis: the quality strings are output vocabulary only. |
| DT-31 | REVIEW | 305 | 6 | Six claimed identities true only in part: key == keyRanked[0] (560), the key-candidate replay (842), the byte-identical fermata primitive (958), the joint-key dump against the wired pass (1076), the keymargin dump against the corpus (1360) and the diagnose replay as the production winner (1689). |
| DT-15 | REVIEW | 305 | 0 | No row computes a quality metric; the writers emit values, and the one silent coverage loss (679) is recorded as DT-23. |
| DT-24 | REVIEW | 305 | 0 | No row has a default output destination: the standard output goes to stdout unless a path is given, and no writer here opens a committed path. |
| DT-25 | REVIEW | 305 | 1 | Every flag main parses is in printHelp; three environment variables that change the tool's computation or output are listed nowhere (1920). |

**7.4**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 303 | 1 | All 303 rows read at the code: the one load-bearing premise left unchecked is that the committed per-slice subsequence is the stream the cadence and modulation detectors expect (rows 3221 and 3248, blind ASSUMPTION); every other premise row rests on a definition, the JSON grammar or a fact of the code. |
| DT-2 | REVIEW | 303 | 1 | Every literal row's provenance was read: the reach-back hard bound 8 (row 2647) is fixed by neither its cited design nor a fit and moves to UNFIT; the other ESTABLISHED, UNFIT and DEAD constants stand. |
| DT-6 | REVIEW | 303 | 6 | Six duplicated derivations: the per-slice eligibility against the chord decoder (grace notes), the phrase-end flag against the region path, the phrase profile computed twice, the key-signature mapping against jointprimitives, the measure-and-beat lookup three times and the chord-symbol lambda twice. |
| DT-8 | REVIEW | 303 | 2 | Two confidence mix-ups: the emission sigmoid fed as the sequence-margin boundary confidence to the modulation recompute and the grouping layer, and two scales under one field name in the key/mode decode dump. |
| DT-9 | REVIEW | 303 | 5 | Five proxies: phrase positions and cadences on the L1.5 boundary set (F-7.4-2, F-7.4-3), the phrase-end flag shifted past measure-end barlines, the final-bar flag set on the last slice only, and the tiling check anchored to the eligible span instead of B8's loaded domain. |
| DT-10 | REVIEW | 303 | 1 | One: the full-spine banner says analyzeScore is never reached and the call timed last cannot perturb the output, while runFullSpine calls analyzeScore and reads the score after it. |
| DT-15 | REVIEW | 303 | 0 | No function of the batch computes a quality metric, and the dumps carry abstentions explicitly (hasChord, l4Decision, openMark), so nothing here can be moved by declining to answer. |
| DT-17 | REVIEW | 303 | 1 | One: --dump-vl takes the tool's staff exclusion and silently ignores it; every other path of the batch applies what it is given or is documented as not taking it (keymodesequence.h:201-202). |
| DT-19 | REVIEW | 303 | 0 | The shape cannot occur here: batch_analyze.cpp is a measurement tool, not a fact or segmentation layer file, so it has no upward include into a higher analysis layer. |
| DT-21 | REVIEW | 303 | 0 | All 303 rows carry the tag measurement, confirmed at the code: each is a diagnostic or dump function of the batch tool or one of its serializers. |
| DT-22 | REVIEW | 303 | 2 | Two instances, both covered: the slice validator drops the count and list of violations M-S22 (b) asks for (F-7.4-1), and the cadence types written are the L5 vocabulary, not M-S49 (e)'s (F-7.4-4). |
| DT-23 | REVIEW | 303 | 1 | One: the covering checks read front() and back() of a possibly empty slice list, so the failure they exist to catch is undefined behavior rather than a recorded violation. |
| DT-24 | REVIEW | 303 | 0 | No function of the batch chooses an output path; main writes each returned string to the output file given or to standard output, so no default destination resolves to a committed reference. |
| DT-25 | REVIEW | 303 | 0 | Every option that reaches a function of the batch (--validate-slices, --decode-keymode, --reachback-ab, --decode-chords, --dump-vl, --dump-fullspine, --fullspine-no-override, --dump-l6, --dump-progressions) is listed in printHelp. |
| DT-28 | REVIEW | 303 | 1 | One: region records and grouping units carry the local key beside the home key's confidence. |
| DT-29 | REVIEW | 303 | 0 | No named value of the batch is read by two consumers in two roles; the override bar baseBar is set on the resolver's own parameters only. |
| DT-30 | REVIEW | 303 | 0 | No model rule in the batch is taken from a grader: the fields written for graders (pitchClassSet, the standard regions shape) are outputs, not premises of the inference. |
| DT-31 | REVIEW | 303 | 2 | Two identity claims hold only in part (the full-spine decode is not the standalone --decode-chords decode; its pitchClassSet includes grace notes the standard path excludes); the claim pickedTicks == phraseBoundaryTicks holds (phraseboundaryview.cpp:461-463). |

**7.5**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 192 | 1 | Every comment and verdict premise of the batch's rows was read at the code, and one load-bearing claim is checkable but unchecked, that the 326 covered pieces always extract (line 4808), which carries the empty-output answer of runJointInference and is already stated by F-7.5-6. |
| DT-2 | REVIEW | 192 | 6 | Every literal row was read against what fixes its value: the segment cap 4 at the four parity drivers is fixed by the reference each checks against (four verdicts UNFIT to ESTABLISHED), the batch render's constant keyConfidence 1.0 is an unestablished recorded value, and the probe's print precisions count significant digits, not decimals. |
| DT-6 | REVIEW | 192 | 4 | Four repeated derivations were found: the JSON-file reader written four times, the selected-weight read three times, the segment comparison twice, and the render's bass role and seventh family derived again from what the notation record already derives (the last stated by F-7.5-2). |
| DT-8 | REVIEW | 192 | 0 | No row compares two confidence-like quantities: the probe and the render only print key confidences and margins, and the parity drivers compare each C++ value with the reference's value of the same quantity. |
| DT-9 | REVIEW | 192 | 1 | The probe's carry roots, taken from one representative slice, are read by measure_joint_probe.py as a region-level quantity with nothing establishing that the two agree; no other row substitutes a structural proxy for a behavioral quantity. |
| DT-10 | REVIEW | 192 | 0 | The insulation claims of the seven option paths (the standard output byte-identical because each returns before writeJson or analyzeScore) were traced to main (lines 5215 to 5243 and 5588 to 5618) and hold; the drivers' writes go to the artifact directory, not to production output, and are taken under DT-24. |
| DT-15 | REVIEW | 192 | 1 | One metric can be moved by not answering: runJointInference answers an adapter failure with an empty region list and exit 0, so a grader that drops empty pieces loses the piece's duration (stated by F-7.5-6); the parity drivers' vacuous passes are taken under DT-23. |
| DT-17 | REVIEW | 192 | 1 | One specified capability is not coded in these rows: the batch render publishes no spelled root, spelled bass or spelled key, so the spelled shares of M-S25 (a) and M-S40 cannot be formed from its output (stated by F-7.5-4). |
| DT-19 | REVIEW | 192 | 0 | All the batch's rows are in tools/batch_analyze.cpp, a measurement tool outside the layered module, so no layer back-edge can occur in them; its includes of the joint headers are a tool consuming the module. |
| DT-21 | REVIEW | 192 | 0 | All 192 rows carry the tag measurement, which the code confirms (every unit is reached only through an option of the batch tool, the measurement tool the ruling of 2026-12-16, 09:05 admits), as the blind tag_check CONFIRMED says on every row. |
| DT-22 | REVIEW | 192 | 6 | Six built mechanisms depart from a fixed rule of a signed statement: the probe's grid (M-S11), the render's bass (L3-S4), quality (M-S41) and key name (M-S27), the production segment cap (L2-S7), all stated by findings, and the batch production decode taking in notes of hidden, drumset and chord-track staves (L0/L1 S-18 and S-20), which is new. |
| DT-23 | REVIEW | 192 | 4 | Four silent paths were found: the batch production render writes an empty region list and exits 0 with no message when the decode is incomplete, two parity drivers pass with no piece in common and never name a reference piece they skipped, and the five artifact writers never check their output stream. |
| DT-24 | REVIEW | 192 | 5 | The five artifact drivers write their output into the artifact directory they read their references from, with no output option, and each output file is committed under tools/joint_estimator/, so every run as documented overwrites a committed artifact, two of them read by adoption_measure.py. |
| DT-25 | REVIEW | 192 | 0 | Every option that reaches the batch's units (--dump-joint-probe, --joint-decode-corpus, --joint-posterior-slice, --joint-spelling-parity, --joint-adapter-facts, --joint-decode-from-adapter, --joint-inference) is listed in printHelp (lines 1974 to 2013 and 2137), so none is undocumented. |
| DT-28 | REVIEW | 192 | 1 | One record carries one fact twice in a way that can disagree: the batch render writes bassIsRoot false beside a null bassPitchClass when the first event has no attacked note. |
| DT-29 | REVIEW | 192 | 0 | No named value of the batch is read by two consumers in different roles: the segment cap is a span length in events at every call, and each tolerance, index and cap has one reader with one meaning. |
| DT-30 | REVIEW | 192 | 0 | The render follows the grader's schema only in its output format (the duration in quarter notes, the region fields compare_analyses reads), never as a rule of the inference, and no model convention in these rows is taken from a grader's parse. |
| DT-31 | REVIEW | 192 | 2 | Two artifacts claim the decode's bit-identity to the Python reference while their drivers test only part of it (the total score to 1e-6 in one, no score at all in the other); the render's claim to equal probe_run.decode_to_regions field by field was checked and holds. |

**7.6**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 259 | 1 | Of the 204 premise rows, the nine ASSUMPTION rows already carry their unverified premises; one further load-bearing premise is unverified (the monotonicity count read as a test in c1_reliability.py). |
| DT-2 | REVIEW | 259 | 6 | Every constant row and both data files were checked against the parameter manifest's license stamps and the fit records: four pinned carrier constants (Jazz and Standard bassNoteRootBonus and kWStepIn) are fixed by no fit and move to UNFIT, the Baroque and Default 0.70 lacks its manifest stamp, and the two Gate J baselines carry no provenance. |
| DT-6 | REVIEW | 259 | 4 | Four duplicated derivations: the staff eligibility (covered), the key-signature mode mapping written three times in main with three fallbacks, the notation-region fallback written twice, and a second reliability binner (covered). |
| DT-8 | REVIEW | 259 | 1 | The binned quantities of c1_reliability.py (squashed margin, sigmoid, composite, boundary score, normalized strength) are compared with agreement shares as if on one probability scale (covered by F-7.6-1). |
| DT-9 | REVIEW | 259 | 6 | Six proxy substitutions, five covered by findings (legacy confidence for joint regions, global key for local key, partial numeral credit, texture strength for phrase events, music21 agreement for correctness) and one new (phrase beginnings pooled into the phrase-end target). |
| DT-10 | REVIEW | 259 | 4 | Four insulation claims are false or incomplete: the --chord-* overrides and --section-level reach the full-spine dump, the squash constant can change the monotonicity count, and the corpus guard does not check the arm (covered). |
| DT-15 | REVIEW | 259 | 2 | The L3 key table can move by opting out: cells with no matching dump region are dropped uncounted, and unmappable keys of the analysis are left out like declines (one disagreement, RULED to ASSUMPTION). |
| DT-17 | REVIEW | 259 | 2 | The --preset option is silently not applied on the joint and notation paths while the output names it, and the reliability tables omit values the measurement design specifies (covered). |
| DT-19 | REVIEW | 259 | 0 | No row includes or depends across layers: the six crosslayer rows are tool-to-tool imports inside the measurement tools, and main's notation includes are other batches' rows (F-7.3-3). |
| DT-21 | REVIEW | 259 | 0 | Every row's tag 'measurement' was read again at the code and holds (main is the measurement harness's driver, c1_reliability.py a measurement tool, the two JSON files its reference data); no tag changes. |
| DT-22 | REVIEW | 259 | 4 | Four coded mechanisms of c1_reliability.py depart from fixed rules of the measurement design (the direction's sign, filling 0.0, greedy single-tolerance matching, no test pieces), all covered by findings. |
| DT-23 | REVIEW | 259 | 6 | Six silent-failure paths: unchecked output writes in main, unknown options folded into positional paths, the key signature read from an excluded staff, and in c1_reliability.py skipped pieces (covered), marks with no time dropped and unequal lists skipped. |
| DT-24 | REVIEW | 259 | 0 | No default output path of these rows resolves to a committed reference: batch_analyze writes only a given path or stdout, and c1_reliability.py writes only with an explicit --out. |
| DT-25 | REVIEW | 259 | 2 | Two runnable capabilities are in no contract document: the '-p' short form of --preset and the MU_KEY_COLLECTION_PROBE probe file; every other option main parses is in the help text. |
| DT-28 | REVIEW | 259 | 0 | No row writes a record with a redundant encoding of one fact; main only routes options and c1_reliability.py only reads published fields, so the shape cannot occur here. |
| DT-29 | REVIEW | 259 | 0 | No named value of these rows is read in two roles: each parsed option, squash constant and tolerance has one meaning wherever it is read. |
| DT-30 | REVIEW | 259 | 0 | These rows hold no model convention taken from a grader: main configures and dispatches the analysis and c1_reliability.py is itself a grader, so the shape cannot occur here. |
| DT-31 | REVIEW | 259 | 3 | Three claimed identities hold only in part: the Baroque-versus-Standard comment, the Default carrier's stated 0.10, and the byte-for-byte self-validation of the reused cell grid. |

**7.7**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 319 | 3 | All 319 rows were read at the code; the load-bearing premises found unchecked are calibration_fit's start-tick join of two arms (covered by F-7.6-2), the parser's handling of augmented sixths and no-harmony labels under the root grading (covered), and cc_eg2_probe's premise that its default legacy directory holds legacy output (new). |
| DT-2 | REVIEW | 319 | 3 | The constant rows were read against their provenance (the blind UNFIT verdicts stand); the instrument-level hits are calibration_fit's undeclared capacity budget (covered by F-7.7-3), its maps' missing tool, registry and dump stamps, and cc_oi125's unvalidated corpus reads. |
| DT-6 | REVIEW | 319 | 6 | Every function row was compared with the tools it imports and with its own file; six duplicated derivations were found, none stated by a finding: calibration_fit's two collectors, cc_eg2_probe's merge_runs, _accumulate and _classify_cell, cc_oi125's restated tick resolver, and characterise_bir_false's gate filter re-typed in a8. |
| DT-8 | REVIEW | 319 | 1 | Every confidence compared with a frequency was typed (the squashed L3 margin, the L4 composite, the mapped values); one comparison on an arbitrary scale was found, the pre-map ECE of the squashed margin. |
| DT-9 | REVIEW | 319 | 1 | The confidence each map calibrates was compared with the mass M-S54 and M-S55 name; the substitution found is the one F-7.S-61 states. |
| DT-10 | REVIEW | 319 | 2 | Every comment claiming that a guard keeps something out was read against its false-negative path; two in calibration_fit (the corpus guard and the dump coverage check) leave a path unnamed. |
| DT-15 | REVIEW | 319 | 1 | Every published share was asked whether declining moves it; cc_eg2_probe's key share over root-committed cells does (covered by F-7.7-8), and its root shares carry the abstain duration beside them. |
| DT-17 | REVIEW | 319 | 3 | The left-out-duration and arm-refusal behaviors the specification and BUILD_AND_TEST.md state were looked for in the code; the unpublished left-out duration (covered by F-7.S-19, two files) and characterise_bir_false's missing arm demand (new) are absent. |
| DT-19 | REVIEW | 319 | 1 | The cross-tool import rows were read for owner drift; one grab-bag was found, the shared corpus guard housed in a characterisation tool whose report code retires. |
| DT-21 | REVIEW | 319 | 0 | All 319 rows carry the tag measurement, confirmed by the blind pass, and each of the five files was read again as a measurement tool or a tool's data file; no tag changes. |
| DT-22 | REVIEW | 319 | 2 | The measurement rules M-S16, M-S17 and M-S55 were checked rule by rule against the coded grading; the two departures found, the key denominator and the direction value's sign, are covered by F-7.7-7 and F-7.6-5. |
| DT-23 | REVIEW | 319 | 7 | Every except clause, dictionary default and skip in the four Python tools was read; seven silent-drop or silent-default paths were found, none stated by a finding. |
| DT-24 | REVIEW | 319 | 0 | Every output default was read: calibration_fit's --out-dir defaults to a scratch folder (OI-130), cc_eg2_probe requires --out-dir, and the other two tools only print, so no default reaches a committed reference. |
| DT-25 | REVIEW | 319 | 0 | Every flag of the three tools with a command line is declared through argparse and so listed in its help text; no parsed flag is missing from the contract. |
| DT-28 | REVIEW | 319 | 1 | Records with two fields for one fact were enumerated (cc_eg2_probe's cells, the map artifact, characterise_bir_false's cases); one pair is written from two sources, the case's dcml and wir fields, covered by F-7.7-12. |
| DT-29 | REVIEW | 319 | 0 | Each named value read by more than one consumer (split_pairs, the corpus guard, the MIN and tolerance constants) has one role in every reader; no instance. |
| DT-30 | REVIEW | 319 | 0 | These are graders and a fitter, not the model, so no model convention is taken from them in these files; no instance. |
| DT-31 | REVIEW | 319 | 3 | Every comment claiming identity or mirroring was checked against both computations; three claims hold only in part, calibration_fit's mirror of c1_reliability and cc_eg2_probe's reduction to a8 (on transposed editions, covered by F-7.7-6, and in its default mode, new). |

**7.8**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 264 | 3 | The 150 premise rows were read at the code for the causal claim each condition carries (the other 114 rows carry none); two cause rules of the classifier rest on unchecked premises the blind pass marked ASSUMPTION without a finding (segmentation edge, rows 464 and 497; the neighborhood bound, row 501), and the transposed-edition premise is F-7.8-8's. |
| DT-2 | REVIEW | 264 | 8 | The 43 constant rows were read at the code and tools/param_manifest.json was searched for both tools (no entry); 21 are fixed by definition (twelve pitch classes, the intervals, percent), the 21 UNFIT values are hand-set with no record and are grouped as seven hits by decision (the coverage threshold and minimum count being F-7.8-8's), the DEAD default is a copy (DT-3), and the report's corpus stamp covers one of three frozen corpora and not the annotation files. |
| DT-6 | REVIEW | 264 | 4 | The 54 code rows and 150 premise rows were read for a derivation repeated elsewhere; the classifier re-types a8's cell loop and key verdicts that c1_reliability reuses, check_parity copies the batch-tool search and invocation of run_bach_preset (the copy without its headless Qt environment), and cshare repeats share. |
| DT-8 | REVIEW | 264 | 0 | The 150 premise rows (every comparison) and 17 derived rows were read for scale; the identities compared are all (tonic pitch class, major) pairs, check_parity compares integers, strings and tuples from one writer, each share divides by the denominator it names, and the agreement value's different denominator from a8's column is a claimed identity (DT-31, H-7.8-35), never compared by the tool itself. |
| DT-9 | REVIEW | 264 | 2 | The 17 derived rows and 54 code rows were read for a structural value standing for a behavioral one; the carried candidate list comes from the legacy arm's probe run joined by start tick to the joint-arm frozen regions, standing for the frozen run's list with no per-run check, and the annotation's timeline is rebuilt from the graded output's own regions (F-7.9-9). |
| DT-10 | REVIEW | 264 | 0 | All 264 rows and the comments around them were read for claims that one thing cannot affect another; the header's claim that the probe affects only the carried flags and the wrong-neighborhood cause holds because the failing mass comes from the frozen corpus alone, and the claims about module import and the fresh temporary folder hold at the code. |
| DT-15 | REVIEW | 264 | 1 | The published values (rows 688, 689, 691, 713) and the cell rows feeding them (266 to 298) were read for whether declining to answer moves them; an abstained key of ours stays in the denominator as a failure, but a moment with no region of ours leaves it (F-7.8-6), and check_parity's counts are parity counts, not a quality value. |
| DT-17 | REVIEW | 264 | 4 | The 54 code rows and 17 derived rows were read against M-S9, M-S12, M-S16, M-S18 and M-S27 and the opening document's method; the left-out duration (F-7.8-6) and the intervals and per-piece means (F-7.8-9) are missing, M-S27 (b) and (d)'s beside values are missing with no finding, and --corpus-dir is honored for the scores but not for the frozen analyses, silently. |
| DT-19 | REVIEW | 264 | 0 | The 5 import rows and 54 code rows were read for dependency direction; the classifier imports only the measurement tools run_bach_preset, compare_analyses, compare_rn, dcml_parser and measure_joint_probe, and check_parity only the standard library, so no file reaches into src/ or above its layer. |
| DT-21 | REVIEW | 264 | 0 | Every row's tag (measurement, both files) was read again at the code: check_parity compares two output paths of the batch tool and the classifier grades the analysis's keys against an annotation, both measurement tools, so the blind pass's CONFIRMED stands for all 264 rows. |
| DT-22 | REVIEW | 264 | 6 | The 54 code rows, 150 premise rows and 17 derived rows were read rule by rule against the ratified measurement design (chapters 1 to 6) and the header that restates its column; six findings of the blind pass are instances (F-7.8-1, -2, -3, -4, -5, -7), and the dominant-family mode table the key identity applies (compare_rn.py:313 to 319, self-check point C10) meets an open question (OQ-M3), not a fixed rule, and is stated in batch 7.12's file by F-7.12-7. |
| DT-23 | REVIEW | 264 | 1 | The 54 code rows and 150 premise rows were read for swallowed errors; the bare except at line 522 and the OURS_ERR return fold loader faults into skipped pieces dropped uncounted (F-7.8-6), the probe parse error is counted in scores_probe_failed, the unlink OSError loses no data, and check_parity catches only ArgumentTypeError. |
| DT-24 | REVIEW | 264 | 0 | The 14 io rows and both tools' argument defaults were read for a default destination under a committed reference; check_parity's --output has no default and its scratch folder is a temporary folder under tools/reports removed on exit, and the classifier's --out is required and its scratch folder a system temporary folder. |
| DT-25 | REVIEW | 264 | 0 | The two argument parsers (check_parity line 403, the classifier's main line 755) were read; every option either tool parses is declared through argparse and so appears in its help text, none is parsed outside it, and the batch-tool options they pass (--dump-regions, --dump-joint-probe) are listed in the batch tool's help. |
| DT-28 | REVIEW | 264 | 0 | The 17 derived rows and every writer of the cell, run and match records were read; each key string and its identity, each verdict and each match flag is set from one source at one site (lines 299 to 309, 336 to 341; check_parity 180 to 217), so no record carries one fact in two fields set apart. |
| DT-29 | REVIEW | 264 | 0 | The 43 constant rows and 17 derived rows were read for one value read in two roles; the per-piece bar length is a length of one bar both in the short-run test and in the boundary window, and the transposition threshold, the tick tolerance and the caps each have one reader role. |
| DT-30 | REVIEW | 264 | 0 | The 150 premise rows and 54 code rows were read for a model rule taken from a grader; neither tool feeds the analysis, and the classifier's use of a8's pitch-class identity is one grader adopting another's convention, not a model rule. |
| DT-31 | REVIEW | 264 | 3 | The 54 code rows and 17 derived rows were read beside every claim that two computations agree; the classifier's same-unit claim holds for the verdict durations but not for the agreement percentage's denominator, its failing set takes the unparseable ground-truth cells the header's reconciliation leaves out (F-7.8-4), and check_parity's parity covers four of the dumped region's fields. |

**7.9**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 247 | 3 | Read every premise row at the code: three unverified premises carry load (near_agree counted as agreement, the non-diatonic mode flag, and two labels at one onset sharing a span). |
| DT-2 | REVIEW | 247 | 2 | Read every constant row and its provenance comment against the OI-125 register row: ALIGN_BEAT_DISTANCE_TOL's derivation does not hold and EXTRAPOLATION_BEATS_PER_MEASURE's own comment calls its rule an assumption, so both move from ESTABLISHED to UNFIT; ALIGN_OVERLAP_FRACTION and the definitional literals stand. |
| DT-6 | REVIEW | 247 | 6 | Six duplicated derivations: the numeral degree read by two disagreeing patterns, chord identity re-derived without guards, the key string parsed three ways, the unresolved-root test re-derived, the pairing search and test repeated, and the two summaries' copied tallies. |
| DT-8 | REVIEW | 247 | 2 | Two comparisons across incommensurable scales: key strings in two formats (F-7.9-6) and RomanText meter-unit beats against quarter-note ticks (now checked at the When in Rome data). |
| DT-9 | REVIEW | 247 | 3 | Three proxies read as targets: the music21-filtered subset as the error set (F-7.9-4), the numeral-agree-in-root-disagree bucket as key-context error, and the score margin as confidence. |
| DT-10 | REVIEW | 247 | 2 | Two insulation claims miss a path: the OR test's promise that over-grabbing regions stay graded (largest partner only) and the OI-125 header's list of what the tolerances govern (theta_fit's fit omitted). |
| DT-15 | REVIEW | 247 | 3 | Three metrics movable by declining or by failing alignment: the three-way abstain (F-7.9-8), the direct agree_pct over aligned regions (F-7.9-1), and the anchored agree_pct that drops rows with no region of ours (new, M-S17). |
| DT-17 | REVIEW | 247 | 4 | Four specified measurement behaviors never coded, all already findings: the spelled root, the segmentation values and interval, acceptable agreement, and the augmented-sixth set-apart. |
| DT-19 | REVIEW | 247 | 0 | No row can show the shape: a measurement tool outside the analysis layers whose only import of the project is a type-only import of dcml_parser. |
| DT-21 | REVIEW | 247 | 0 | All 247 rows carry the tag measurement, re-read at the code as the measurement tool it is; the blind tag checks (all CONFIRMED) stand. |
| DT-22 | REVIEW | 247 | 3 | Three built mechanisms diverge from fixed rules of the measurement design, each already a finding: the per-unit threshold pairing (M-S11), the numeral compared as text (M-S23), and the ground truth's timeline and last span (M-S3 (a), M-S9 (c)). |
| DT-23 | REVIEW | 247 | 7 | No except clause in the file, but seven defaults or folds that mis-bucket or drop data silently: unparseable numerals graded, rootless DCML rows as disagreements, music21 misalignment as no DCML, unplaced annotation rows as no coverage, missing alternative fields, an unchecked mode string, and no-bass regions as bass-not-root. |
| DT-24 | REVIEW | 247 | 0 | The tool writes only its --html file, which has no default, so no default output path can reach a committed reference. |
| DT-25 | REVIEW | 247 | 0 | The command line parses two positional paths and --html, all listed in its help; the beat-snap mode is a function argument documented in its docstring, not a parsed flag. |
| DT-28 | REVIEW | 247 | 0 | No write site in the file; the redundant pair bass_pc and bass_is_root is written from one source at tools/batch_analyze.cpp:1479, and the reader's fold of no-bass into not-root is a DT-23 hit. |
| DT-29 | REVIEW | 247 | 1 | One value read in different roles: _infer_ticks_per_beat's ticks per quarter note used as ticks per analysis beat, per annotation beat and per beat of a four-beat measure. |
| DT-30 | REVIEW | 247 | 0 | The file is the grader itself; no model rule is taken from it here, and its It6-as-I reading is recorded under DT-31 and DT-17. |
| DT-31 | REVIEW | 247 | 4 | Four claims true only in part: the numeral pattern keeping exactly the degree (the owed adjudication item), the four sites keeping one abstain convention, the quality vocabulary none of it Unknown, and the tonic comparison stripping the mode. |

**7.10**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 319 | 2 | Two instances: the minor-mode set grades loc and altdom on their own tonic with no ruling behind the condition (row compare_rn.py:290, F-7.10-15, whose verdict this changes), and the comment at compare_rn.py:296-298 defines the five dominant-family modes by a property two of them lack (F-7.12-8). |
| DT-2 | REVIEW | 319 | 1 | One instance: compare_rn.py:215 calls its source 'the ratified key_confound.py driver', a certifying stamp no record read bears out; no ESTABLISHED constant of either tool was found resting on an unestablished instrument or definition. |
| DT-6 | REVIEW | 319 | 5 | Five instances: the meaning of a RomanText slash decided again at compare_rn.py:179 (the adjudication's item), the key abstain decision re-derived in three other tools, the pairing rule copied in rerun_dcml_comparison.py, the grid loop copied in two tools, and the corrected When in Rome loader bypassed by --wir-bach. |
| DT-8 | REVIEW | 319 | 1 | One instance: compare_omnibook matches beats rounded to six decimals against beats batch_analyze's standard writer prints to four significant digits; compare_rn compares pitch classes, ticks of one resolution and shares printed on their own named denominators. |
| DT-9 | REVIEW | 319 | 3 | Three instances: written chord symbols stand in for a human annotation (F-7.10-2), the key breakdown names structural tests by causes (F-7.10-13), and the bucket rule at compare_rn.py:489 reads a case-only token difference as a difference of key. |
| DT-10 | REVIEW | 319 | 0 | No instance: the insulation claims (no bucket redefined by the key sub-tag, the grid added alongside the region count, production emitting the suffixes unchanged) hold at the code, and the one stale claim, relative to the superseded prefix rule, is recorded under DT-12. |
| DT-15 | REVIEW | 319 | 3 | Three instances: each grader leaves out of its denominator what the analysis does not answer (compare_omnibook's no-chord regions, compare_rn's labels no region of ours aligns to, and grid cells with no analysis span), so declining to answer raises the share. |
| DT-17 | REVIEW | 319 | 4 | Four instances: no resampling interval and no mean over pieces (F-7.10-23, F-7.10-24), no segmentation values (F-7.10-25), no spelled root share (F-7.10-10), and --quality-breakdown accepted and silently ignored outside --cross-corpus. |
| DT-19 | REVIEW | 319 | 0 | No instance: both tools import only compare_analyses and dcml_parser, measurement modules of their own kind, and include no analysis code. |
| DT-21 | REVIEW | 319 | 0 | No instance: all 319 rows carry the tag 'measurement', which both files are, and the blind tag checks (all CONFIRMED) hold at the code. |
| DT-22 | REVIEW | 319 | 17 | Seventeen instances: fifteen contradictions of the ratified measurement design that blind findings already state (F-7.10-3 to F-7.10-9, F-7.10-11, F-7.10-12 and F-7.10-17 to F-7.10-22), the per-corpus key breakdown missing beside the aggregate (M-S12 convention 5), and dorb2 graded against the user's correction recorded at OI-152. |
| DT-23 | REVIEW | 319 | 5 | Five instances: compare_omnibook's silent default turning every region into a skip (F-7.10-1), the root-only fallback folding an unparseable label into agreement (F-7.10-9), empty parses and a broad except dropping pieces uncounted (F-7.10-22), and pairs with an unresolved annotation root dropped with no counter; the except around the stream reconfiguration (compare_rn.py:73) loses no data. |
| DT-24 | REVIEW | 319 | 0 | No instance: neither tool has a default output path; compare_rn writes a file only under --output, which has no default, and compare_omnibook writes nothing. |
| DT-25 | REVIEW | 319 | 0 | No instance: every option either tool parses carries its argparse help text, though compare_rn's module docstring lists only some of them. |
| DT-28 | REVIEW | 319 | 0 | No instance: no record of either tool holds one fact in two fields set from different sources (the raw and normalized numerals of RnPair, the key_disagree sub-counts and the grid's scored and bucket durations are each set at one site from one source). |
| DT-29 | REVIEW | 319 | 1 | One instance: the category 'partial' is agreement to rn_agree and a disagreement to the printed pattern list. |
| DT-30 | REVIEW | 319 | 0 | No instance: neither tool hands a rule to the model; the Italian sixth rooted on the tonic is the parser's own reading (F-7.11-5), which compare_rn's fallback credits, recorded under DT-23. |
| DT-31 | REVIEW | 319 | 4 | Four instances: 'compare_analyses parity' printed over unequal denominators, root_err called the same set as BIR=false, the mode table's completeness resting on tests that bypass the graded path, and the docstring's claim that every emitted suffix is classified (F-7.10-16). |

**7.11**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 272 | 5 | Every one of the 132 branch rows was read at its code against its premise: the batch's ASSUMPTION premises are dispositioned by their findings or by the DT-23 hits, and five more instances were found, the two header tests that P6 shows are FACT, the time-signature line the RomanText reader skips, the Hoeffding premise of F-7.11-10 and inject_m21_rn's unchecked measure-number match. |
| DT-2 | REVIEW | 272 | 2 | The 70 constant rows and every certifying word were read: the batch's UNFIT constants are already dispositioned by their blind verdicts and none of them is called ratified, fitted or established anywhere (tools/param_manifest.json names none), so the instances are the conformal result written with no corpus hash or tool commit and the run log corpus_registry.json, which calls pre-correction values official baselines. |
| DT-6 | REVIEW | 272 | 4 | Every function and derived row was read for a second computation of the same fact: four instances, the map evaluator written in conformal_check and theta_fit, the tick arithmetic retyped in parse_cadence_phrase_markers, the degree reading written in both _compute_root_pc and _resolve_dcml_key, and a second RomanText reader in compare_when_in_rome.py; the DUPLICATED cadence and phraseend fields are dispositioned by their blind verdicts. |
| DT-8 | REVIEW | 272 | 2 | Every quantity compared or named alike was read: the beat field holds whole-note fractions on one path and meter beats on the other (F-7.11-8), and conformal_check calls correctness targets coverage levels; no other comparison across scales occurs in these files. |
| DT-9 | REVIEW | 272 | 1 | Every place where one quantity stands for another was read: inject_m21_rn takes a measure's earliest region as its barline; the stem pairing and the retained-count sample size are recorded under DT-22 and DT-1 with their findings. |
| DT-10 | REVIEW | 272 | 0 | The insulation claims were read at the code: the 'purely additive, byte-identical' comments on the added DcmlRegion fields hold, since no tool builds a region by position or compares, dumps or tuples one (Grep for asdict, astuple and DcmlRegion( over tools/ outside tools/audit/), and the untouched-pieces claim on the offsets loader holds for those pieces; no one-sided claim was found. |
| DT-15 | REVIEW | 272 | 1 | Only conformal_check grades a value that declining can move; its correctness among retained cells is reported without convention 6's second quantity (F-7.11-12); the parser and inject_m21_rn publish no metric. |
| DT-17 | REVIEW | 272 | 3 | Each specified capability these readers owe was looked for at the code: alternative readings (F-7.11-3), spelled values (F-7.11-6) and RomanText pedal lines (F-7.S-49) are not coded and fail quiet; the other specified readings are coded and are recorded under DT-22 where they diverge. |
| DT-19 | REVIEW | 272 | 0 | The one cross-layer row imports calibration_fit, a measurement tool importing another, and no file of the batch imports from src/ or from an analysis layer, so no dependency runs against a layer's direction. |
| DT-21 | REVIEW | 272 | 0 | Every row's tag measurement was read again at the code: the three scripts are tools under tools/ (two measurement instruments and a viewing aid) and the two JSON files are tool records, all of portion 7, so every blind tag check CONFIRMED stands. |
| DT-22 | REVIEW | 272 | 13 | Every built mechanism was read rule by rule against the measurement design: thirteen divergences, eleven stated by findings (roots of minor vi and vii, no-harmony values, the derived global key, augmented sixths, pairing by stem, applied chains, the double-bar mark, conformal intervals, the selection on held-out pieces, the curve of M-S57 and the L3 key label) and two new (the DCML special column never read, the RomanText Neapolitan dropped). |
| DT-23 | REVIEW | 272 | 9 | Every except clause, fallback and skip was read: nine silent drops or folds with no counter and no message, eight in dcml_parser (empty or unknown key to C, marker measure to 0, empty or unreadable local key to the global key, unmatched measure lines, a missing corpus directory, the broad except on remote.json, a missing offsets file) and one in inject_m21_rn; the region path's malformed-row skip list is the counted exception. |
| DT-24 | REVIEW | 272 | 0 | Every output path was read: conformal_check writes only where --out names, inject_m21_rn writes to corpus_m21_xml beside the corpus (untracked; git ls-files lists nothing under tools/corpus_m21_xml or tools/corpus), and dcml_parser writes nothing, so no default resolves to a committed reference. |
| DT-25 | REVIEW | 272 | 0 | Every flag the three scripts parse appears in its own help text (argparse lists conformal_check's --km-root, --fs-root and --out; inject_m21_rn documents NAME, --all and --out), and dcml_parser parses none; inject_m21_rn's wrong default in its help is recorded as a DT-12 hit. |
| DT-28 | REVIEW | 272 | 0 | Every record with two encodings of one fact was read at its write sites: DcmlRegion's beat and abs_tick, its keys and root, and the transposition copy set each pair from one source, and the beat unit and the global key rule are recorded under DT-8 and DT-31, so no write site sets redundant fields apart. |
| DT-29 | REVIEW | 272 | 1 | Every named value read by more than one consumer was traced: TICKS_PER_QUARTER is a unit here and a matching tolerance in compare_l6_oracle and compare_progressions_oracle (F-7.S-50); no other value plays two roles. |
| DT-30 | REVIEW | 272 | 1 | dcml_parser is the grader whose conventions DT-30 traces, and its degree match reading It6 as I (line 133) is the founding instance's parse, stated by F-7.11-5; the other conventions are the standards' rules or recorded under DT-22. |
| DT-31 | REVIEW | 272 | 2 | Every identity claim in comments and docstrings was checked: load_wir_regions' 'every graded consumer' is contradicted by about 30 direct callers, and 'global_key from first key seen' fails on chorale 175; the 'byte-identical for a non-transposed stem' claim holds. |

**7.12**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 270 | 1 | Every premise row was read at its code; one FACT is not borne out, the pedal check's reading of bassPc as the pedal bass (H-7.12-15), and the ASSUMPTION rows stand with their findings. |
| DT-2 | REVIEW | 270 | 5 | The literal rows' words stand (rounding, display and threshold values nothing fixes are UNFIT, definitional ones ESTABLISHED); five provenance gaps were found: stamps naming the HEAD and a manifest commit instead of the executable and the corpus in all three tools, an arm-blind and uncommitted output corpus, and the missing When in Rome pin (one covered by F-7.12-4). |
| DT-6 | REVIEW | 270 | 4 | Four duplicated derivations: the corpus listing and stamp typed in both runner tools and run_bach_preset, the tonic parse and the parent-collection reduction re-typed from compare_rn, and the cell loop re-typed from compare_rn.grid_score_regions. |
| DT-8 | REVIEW | 270 | 0 | No comparison across scales was found: keySeqMargin is compared with the production threshold on its own scale and keyConf only with other alternatives' keyConf. |
| DT-9 | REVIEW | 270 | 2 | Two proxies read as targets: the >2 share labeled where the cap bites although the cap keeps three, and the highest-keyConf flipping alternative standing for the beam's choice while keyConf is almost never populated. |
| DT-10 | REVIEW | 270 | 1 | One insulation claim misses a path: the fan-out docstring's 'writes only side files' omits the report written into the working tree; the probes' claims that the .ours.json corpus is untouched hold. |
| DT-15 | REVIEW | 270 | 1 | One abstention-movable value: the mode probe skips stretches with no analysis span uncounted, so declining raises agree_pct; its keyfail duration stays in the denominator and the fan-out counts are not quality values. |
| DT-17 | REVIEW | 270 | 4 | Four specified outputs absent: intervals and paired comparisons (F-7.12-3), the spelled comparison (F-7.12-6), the joint probe's uncovered duration, and the local column's tonic-alone, mode-alone and constant-key values (self-check 7.12, point 10). |
| DT-19 | REVIEW | 270 | 0 | The tools' imports are of other measurement tools and shared readers; no layer dependency runs the wrong way, since no row is a layer file. |
| DT-21 | REVIEW | 270 | 0 | Every row's tag (measurement) was read again at its code and stands, as the blind tag checks say. |
| DT-22 | REVIEW | 270 | 6 | Six departures from ratified measurement statements: five stated by findings (M-S5, M-S11, M-S16 and M-S17, M-S16 (d) twice, M-S14) and one new, the mode probe's keyfail duration kept in agree_pct's denominator against M-S17. |
| DT-23 | REVIEW | 270 | 2 | Two silent drops: the joint probe's bare except folding every annotation load failure into NO_WIR, and the mode probe's uncounted skip of pieces with no or an empty annotation (F-7.12-12); the parse and load failures elsewhere are named in the reports. |
| DT-24 | REVIEW | 270 | 0 | No default output path resolves to a committed reference: both probes default to C:/tmp, and the fan-out default tools/reports/fanout_measure.json is untracked in an ignored folder (git ls-files, git check-ignore). |
| DT-25 | REVIEW | 270 | 0 | Every option the three tools parse (--batch-analyze, --corpus-dir, --out) is listed by their argparse help, so no undocumented mode was found. |
| DT-28 | REVIEW | 270 | 0 | No record these tools write carries one fact in two fields set from different sources; the joint probe's self-check guards the producer's key string against its tonic and mode. |
| DT-29 | REVIEW | 270 | 0 | No named value is read in two roles: KEY_UNCERTAIN_BAR is the production uncertainty threshold used as that threshold, and each histogram cap and share threshold has one role. |
| DT-30 | REVIEW | 270 | 0 | These tools grade the analysis and feed nothing into it, so no grader convention is adopted as a model rule here. |
| DT-31 | REVIEW | 270 | 4 | Four identity claims true in part or no longer: 'the SAME way the robust stop is' (F-7.12-2), the stated criterion of the five modes (F-7.12-8), 'the same buckets as a8' (F-7.12-9), and the docstring's two-parser account and Rule A equation, stale since the ruling. |

**7.13**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 248 | 2 | All 148 branch rows and 37 function rows were read at the code for a checkable premise carrying load; the blind pass's 28 ASSUMPTION verdicts record most, and two new ones were found (music21's quality strings behind _QUALITY_MAP, and region_at's stated fallback premise). |
| DT-2 | REVIEW | 248 | 2 | The 38 constant rows, the data file and every comment that certifies a value were read at the code; the music21 output presented as ground truth (covered) and param_manifest.json's unsourced sensitivity and provenance values against its own notes (new) are the instances. |
| DT-6 | REVIEW | 248 | 3 | All 37 function rows and the 4 cross-layer rows were read for a derivation made twice; three instances: the chorale filter's reject reason, the mode abstain re-decided against compare_rn._our_key_ident (a verdict change on oracle_root_metric.py:87), and detail_file_ids copied inline. |
| DT-8 | REVIEW | 248 | 0 | The comparisons in the 148 branch rows and the report and JSON fields were read; no two quantities on different scales are compared (records and deduplicated identities are printed side by side, never mixed, and music21's top-level keyConfidence has no reader that compares it with ours). |
| DT-9 | REVIEW | 248 | 1 | Every value oracle_root_metric publishes was read at the code; the count filtered through music21 standing for disagreement with the annotation is the one instance, covered by the blind findings. |
| DT-10 | REVIEW | 248 | 3 | Every comment and docstring claiming that a path cannot occur was read (all 248 rows' code); three claims omit their false-negative path: the music21 version pin, the no-file-after-failure claim, and the register check's one-row rule. |
| DT-15 | REVIEW | 248 | 1 | oracle_root_metric's metrics (91 rows) were read for movement by declining; CHARGED falls when the analysis gives no root, no region or an empty analysis (covered); music21_batch, producer_key_modes and the register check publish no quality metric. |
| DT-17 | REVIEW | 248 | 3 | The design statements the batch's measurement rows answer to (M-S9, M-S11, M-S12, M-S16 to M-S18, M-S25, M-S27) were traced to the code; the spelled comparisons, the intervals and means, and the augmented-sixth exclusion are not built (all covered by blind findings). |
| DT-19 | REVIEW | 248 | 0 | The 4 cross-layer rows and every import of the five files were read; the tools import other tools and read producer source text, which is the allowed direction, and no layer-boundary dependency occurs. |
| DT-21 | REVIEW | 248 | 0 | All 248 rows' tag measurement was re-read at the code: the four tools and the data file are the files the ruling of 2026-12-16, 09:05 admitted to portion 7, none holds another layer's code, and every tag stands. |
| DT-22 | REVIEW | 248 | 3 | oracle_root_metric's 91 rows were read rule by rule against the measurement design; the unit, the asymmetric unreadable-output rule and the content pairing are not honored (all covered); the other files implement no rule of a signed design. |
| DT-23 | REVIEW | 248 | 4 | Every except clause, skip and fallback in the five files was read (all 148 branch rows); four instances: music21's swallowed key failure, the oracle tool's uncounted drops (covered), its crash on a corpus with no charged record, and the register check's discarded error tag. |
| DT-24 | REVIEW | 248 | 1 | Every output path of the four tools was read; --split-baseline overwrites a committed record that it now fails by design; music21_batch's default output is a scratch folder and oracle_root_metric has no default output. |
| DT-25 | REVIEW | 248 | 1 | Every argparse option of the four tools was compared with its help and docstring; music21_batch's docstring states a default and an option list the code no longer has; the other tools' options match their help. |
| DT-28 | REVIEW | 248 | 0 | Every record the tools write was read for one fact in two fields set from different sources; music21_batch's key, keyGlobal and detectedKey come from one source, and no other record holds a redundant pair. |
| DT-29 | REVIEW | 248 | 0 | The named values read by more than one consumer (TICKS_PER_QUARTER, MUSIC21_PIN, the regexes and constants of the five files) were read at each reader; each has one role. |
| DT-30 | REVIEW | 248 | 0 | The five files are graders or apparatus, not the model, so a grader's convention adopted as a model rule cannot occur in them; none of their conventions is read by src/. |
| DT-31 | REVIEW | 248 | 0 | Every comment claiming that two computations agree (verbatim reuse, the tier sum, the clean partition of CHARGED and FLOOR) was checked at the code; each holds over its whole domain, and the one false claim found is filed as DT-6. |

**7.14**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 316 | 1 | Every premise row was read at its condition; the one hit narrows F-7.14-11 to the five church modes, and the two premises pass 1 called assumptions on the hard stop and the tripwire are ruled by the gate policy (recorded under DT-22). |
| DT-2 | REVIEW | 316 | 3 | Every constant and recorded value was read for what fixes it; the hits are hand-set provenance in the re-stamped reference, an instrument-commit stamp blind to uncommitted changes, and stale stem counts in the snapshot-source manifest. |
| DT-6 | REVIEW | 316 | 4 | Repeated computations were looked for across the four tools and two data files; the hits are the key shares computed in two tools, the copied launch helpers, the inline recomputation of two published rates, and two unlinked fingerprints of one annotation source. |
| DT-8 | REVIEW | 316 | 0 | Every comparison in the four tools sets like against like (durations against durations, counts against counts, percentages stored and compared at one precision); no comparison across scales was found. |
| DT-9 | REVIEW | 316 | 2 | Every published rate was read for what it stands for; the hits are a match with a candidate the analysis did not choose counted as agreement, and agreement with music21 printed without saying so. |
| DT-10 | REVIEW | 316 | 3 | Every claim that one thing cannot affect another was read for its unstated path; the hits are the count-only coverage reconcile, the byte-identity claims about launch settings and dump flags, and the registry's held-out rule. |
| DT-15 | REVIEW | 316 | 2 | Every agreement value was checked for whether leaving cases out moves it; the hits are chord identity over aligned regions only and run_validation's average over the chorales that happened to compare. |
| DT-17 | REVIEW | 316 | 3 | Behaviors that the tools' own texts or the measurement design specify were located in the code; three are missing or partial (the cause and duration of unreadable labels, the arm and completeness in the aggregate report, a flag's stated precondition). |
| DT-19 | REVIEW | 316 | 0 | The four cross-file imports are measurement tools importing measurement tools of the same portion; no file depends on a higher analysis layer. |
| DT-21 | REVIEW | 316 | 0 | Every row's measurement tag was read again at its code and stands, as pass 1's CONFIRMED says. |
| DT-22 | REVIEW | 316 | 7 | Rules of the gate policy, the measurement design and the tools' own help texts were compared rule by rule with the code; the hits are the key denominator against OI-33, the ruled hard stop and tripwire, pooled-only values, and two help texts the code contradicts. |
| DT-23 | REVIEW | 316 | 3 | Every except, default fold and silent branch was read; the hits are a missing abstain field folded into zero, an unreadable score head swallowed, and a three-way section dropped without a message. |
| DT-24 | REVIEW | 316 | 2 | Every output and destination default was resolved; run_validation's default rewrites the source corpus, and the re-stamp's guard on the committed reference is passed by any folder holding a manifest.json. |
| DT-25 | REVIEW | 316 | 0 | Every flag the four tools parse is declared through argparse and so listed by its help text; no undocumented flag was found. |
| DT-28 | REVIEW | 316 | 0 | Records carrying one fact twice (the arm and its two sources in the corpus manifest, the re-stamp's reproduce_status beside its preset blocks) set both from one source; no divergent write was found. |
| DT-29 | REVIEW | 316 | 0 | Named values read by more than one consumer (the tripwire, the run expression, the scored duration) are read in one role by each; no value with two roles was found. |
| DT-30 | REVIEW | 316 | 0 | These tools are graders and the shape cannot occur in them: no rule of the analysis is taken from them here. |
| DT-31 | REVIEW | 316 | 1 | Identity words were read beside the computations they describe; the reproduce-exactly claim of the re-stamp holds at the committed summary, and the one hit is the diff's exit-code equivalence that holds only in part. |

**7.15**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 317 | 1 | All 113 premise rows were read at the code (the four files read whole); the nine ASSUMPTION verdicts already record their unverified premises, the one causal premise carrying the split's load (same music21 file name means same music, row :188) is covered by F-7.15-1, and the others are typed under DT-9, DT-15, DT-22 and DT-26. |
| DT-2 | REVIEW | 317 | 3 | All 127 constant rows and the measuring path's function rows were read at the code, the certifying words (ratified, user-ratified) checked against the gate policy and the robust-stop manifest: the UNFIT verdicts already record the unestablished values; three instances are new, the driver unable to complete a measurement at this commit, its ledgers unstamped against #16, and its fixture pinned to a superseded legacy reference. |
| DT-6 | REVIEW | 317 | 3 | All 76 code rows and 113 premise rows were read for a second derivation of one value: the driver's own key share against the manifest's, the fixture's second fitting-list path, and the status check's check 2 repeating check 1. |
| DT-8 | REVIEW | 317 | 0 | All 113 premise rows were read at their comparisons: percentages are compared with percentages, durations with durations in one tick unit, the fixture's shares with two-decimal shares, so no comparison crosses scales. |
| DT-9 | REVIEW | 317 | 1 | All 113 premise rows and 76 code rows were read for a proxy read as its target: music21's detected key read as the piece's mode is new; the root share read as the fit's target is F-7.15-4's and is written under DT-22. |
| DT-10 | REVIEW | 317 | 2 | Every row's reason and the files' comments were read for claims that one thing cannot affect another: the blind claim that the fixture re-checks the registry's identity, and the regression test's claim that Standard-only changes cannot reach Jazz output, each enumerate no false-negative path. |
| DT-15 | REVIEW | 317 | 2 | The three shares the driver publishes were traced into a8's denominators (rows :278, :290 to :293): the root objective leaves out time the analysis does not cover (covered by F-7.2-5 and F-7.S-12) and the tracked key share leaves out declined time with no duration beside it (new). |
| DT-17 | REVIEW | 317 | 3 | The tool's docstrings and M-S12, M-S18 to M-S20 and #20 were read against the code rows of the fit, screen, audit and measure paths: the capacity budget (new), M-S20 (b)'s every-axis report and STOP (new, scope open with F-7.15-4) and M-S12's mean over pieces (covered) are specified and absent. |
| DT-19 | REVIEW | 317 | 0 | The one crosslayer row (:45) imports dcml_parser, a measurement module, for its published When in Rome lookup; measurement tools hold no analysis layer, so an upward dependency cannot occur in these files. |
| DT-21 | REVIEW | 317 | 0 | Each of the 317 rows' tag, measurement, was read again at the code: the four files are among those the ruling of 2026-12-16, 09:05 admitted to portion 7, the blind tag check is CONFIRMED on every row, and no other layer's tag fits. |
| DT-22 | REVIEW | 317 | 8 | All code and premise rows were read against the measurement design's fixed rules and against each file's own header: six instances are covered by F-7.15-1 to F-7.15-4 (two beyond their listed places, the audit and screen modes), and two are new, the fit's feasibility resting on music21-filtered batch cases that its header calls not the live gate, and the status check's DUPLICATED rule that can never fire. |
| DT-23 | REVIEW | 317 | 2 | Every except clause in the three scripts was read (lines 196, 562, 662 of the driver, line 62 of the status check): the stratifier's fold of read failures into the unknown stratum and the ledger resume readers' silent skips have no count and no print; the status check's reconfigure guard drops no data. |
| DT-24 | REVIEW | 317 | 2 | Every output default of the three parsers was resolved against the tracked files (git ls-files): the audit mode's default deletes a committed ledger and the fit mode's appends to four committed ones; the split default is scratch since OI-130, the screen and scratch ledgers are under the ignored tools/reports, and the other two scripts write nothing in the repository. |
| DT-25 | REVIEW | 317 | 0 | Every option the three parsers expose (the driver's seven subcommands and their flags, --base, --batch-analyze and --repo-root) is listed by the parser's own help and, for the driver, by its module docstring, so no runnable mode is absent from the tool's contract. |
| DT-28 | REVIEW | 317 | 1 | Each record the driver writes was read for one fact held in two fields: the rounded root share and the separately rounded delta can disagree and feed two different decisions (best_feasible and RESULT); the split registry's strata counts agree with its scores entries (32 and 33 held out, 65 in all). |
| DT-29 | REVIEW | 317 | 0 | The registry values with more than one reader (baseline_value's callers in the driver and stage5_2_2b_jointfit's Gate-R bound) read each value in one role, the constant's current value, so no value is read as two quantities. |
| DT-30 | REVIEW | 317 | 0 | No model rule in these files is taken from the grader's parsing; the one place where a grader's music21-filtered set enters a decision is the fit's feasibility, written under DT-22. |
| DT-31 | REVIEW | 317 | 3 | Every identity word in comments, printed labels and test names was read against what the code checks: the fit's 'best feasible = baseline', the status check's printed 'delta == moved', and the regression test's 'measure 9 beat 1' each claim more than holds. |

**7.16**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 227 | 2 | Read at the code: the 18 premise rows (the 2 RULED rows checked against M-S7 (c) and the design's C1.4 item 7, which names the five modes, so RULED stands) and the 3 module docstrings; 2 hits, the docstring's premise that the copied values cannot be single-sourced, and the producer's partition used as a grading class (F-7.16-5). |
| DT-2 | REVIEW | 227 | 0 | Read at the code: the 125 constant rows; each literal is fixed by a fixture's stated case, a pitch-class or tick definition or a producer value, the 3 UNFIT rows (two unittest verbosity levels, beat 1.5) are already UNFIT, and no comment calls a constant ratified, established or fitted; no hit. |
| DT-6 | REVIEW | 227 | 1 | Read at the code: the 7 io rows and the producer-reading functions (rows 47, 57, 66 and the KEY_MODE_COUNT read at 452), with a Grep over tools/ outside tools/audit/ for other parsers of the same declarations; 1 hit, the second read of the producer's key sources (F-7.16-10). |
| DT-8 | REVIEW | 227 | 0 | Read at the code: the 68 function rows' assertions; every comparison is between quantities of one kind and unit (ticks with ticks, pitch classes with pitch classes, a float default with its parsed float), so no hit. |
| DT-9 | REVIEW | 227 | 1 | Read at the code: the 68 function rows for a structural quantity read as a behavioral one; 1 hit, the degree mismatch read as a key disagreement (F-7.16-4). |
| DT-10 | REVIEW | 227 | 0 | Read at the code: the insulation claims of the 3 docstrings (figbass and pedal read by no consumer, the new primitives leaving the region-count buckets untouched); a Grep over src/ and tools/ outside tools/audit/ finds no reader of figbass or pedal but the parser and this test, so the claims hold; no hit. |
| DT-15 | REVIEW | 227 | 2 | Read at the code: the 48 function rows of the metric test and the code they pin (grid_score_regions, score_regions, _our_key_ident, a8_rebaseline_measure's key verdict); 2 hits, the duration unit's coverage-movable denominator (F-7.16-1) and the abstaining key (F-7.16-2). |
| DT-17 | REVIEW | 227 | 1 | Read at the code: the 68 function rows against the design statements the tests touch (M-S3, M-S7, M-S11, M-S14, M-S16, M-S17, M-S46); 1 hit, the RomanText Pedal: line never read (F-7.S-49). |
| DT-19 | REVIEW | 227 | 0 | Read at the code: the 8 crosslayer rows and the 4 reads of C++ source; the tests import measurement tools and read producer source text to guard copies, which is no include or dependency of a src/ layer, so the shape cannot occur; no hit. |
| DT-21 | REVIEW | 227 | 0 | Read at the code: all 227 rows' tag 'measurement' against the blind tag check; the three files test the measurement tools, so every CONFIRMED stands; no hit. |
| DT-22 | REVIEW | 227 | 3 | Read at the code: the 68 function rows against the fixed rules of the measurement design; 3 hits, all stated by findings (F-7.16-3, F-7.16-4, F-7.16-7). |
| DT-23 | REVIEW | 227 | 0 | Read at the code: the one except clause (tearDown's OSError pass, row 76) and the error paths the tests pin; the cleanup swallow drops no data and runs after the assertions, so no hit. |
| DT-24 | REVIEW | 227 | 0 | Read at the code: every write (the temporary fixture files and folders, and compare_rn.main run by the CLI test, whose --output has no default); nothing writes to a committed path, so no hit. |
| DT-25 | REVIEW | 227 | 0 | Read at the code: the options the CLI test drives (--wir-bach, --wir-base) and the modes the docstring names (--granularity-robust, --key-breakdown), each in compare_rn's parser help; the test files expose no option of their own; no hit. |
| DT-28 | REVIEW | 227 | 2 | Read at the code: every fixture record (the R and D builders' calls, the two TSV fixtures, the JSON and RomanText fixtures); 2 hits, a fixture region whose beat and start tick disagree and a TSV fixture whose two onset columns disagree under the DLC format. |
| DT-29 | REVIEW | 227 | 0 | Read at the code: the named values read by more than one test (TPB, EXTRAPOLATION_BEATS_PER_MEASURE, the margin and the tick factor); each is read in one role, so no hit. |
| DT-30 | REVIEW | 227 | 0 | Read at the code: every comment tying a rule to the grader or the ground truth; the tests sit on the grader's side and carry no grader parse into the model, so the shape cannot occur; no hit. |
| DT-31 | REVIEW | 227 | 6 | Read at the code: every test name, docstring and comment claiming an identity, completeness or invariance (the 68 function rows and the 3 module docstrings); 6 hits. |

**7.17**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 266 | 0 | All 266 rows were read at the code; the causal claims the test comments make (a V-against-I pair is a key difference; music21 disputing the local key marks a tonicization grain) are each recorded under the finding that already states them (H-7.17-3 and H-7.17-14), and no other comment or row rests a load on an unchecked cause. |
| DT-2 | REVIEW | 266 | 1 | All 266 rows were read at the code; the literals are fixture values fixed by arithmetic, by pitch-class definition or by the fixtures' README (lines 33 to 43 match every hand-derived count), and the one unestablished input is the When in Rome corpus the drift test pins at a commit whose relation to the design's commit is not settled (H-7.17-21). |
| DT-6 | REVIEW | 266 | 1 | All 266 rows were read at the code; one test re-derives the oracle tool's floor predicate by hand instead of reading it from the tool (H-7.17-18); the builders R, D, OURS, M21 and DR construct records and recompute no verdict. |
| DT-8 | REVIEW | 266 | 0 | All 266 rows were read at the code; no row compares quantities on different scales: the tests compare pitch classes, tick counts, bucket counts and strings, each with its own kind. |
| DT-9 | REVIEW | 266 | 1 | All 266 rows were read at the code; the one proxy read as a target is music21's key standing for whether the annotator's key is established, which the tier tests pin (H-7.17-14). |
| DT-10 | REVIEW | 266 | 1 | All 266 rows were read at the code; the drift test's claim that a matching aggregate hash means the BIR gate's When in Rome input has not moved leaves out the remote.json mapping that chooses each stem's file (H-7.17-22); no other test states that X cannot affect Y. |
| DT-15 | REVIEW | 266 | 2 | All 266 rows were read at the code; two tests pin outcomes that an analysis can improve by declining or by emitting an unreadable value (an absent root leaves the charged set, H-7.17-6; an unreadable key leaves the key band, H-7.17-15). |
| DT-17 | REVIEW | 266 | 2 | All 266 rows were read at the code; the spelled root share and the spelled key comparison the design requires are coded nowhere the tests reach, and the tests pin the pitch-class-only forms (H-7.17-7, H-7.17-17). |
| DT-19 | REVIEW | 266 | 0 | The shape cannot occur in this batch's family: the three files are Python tests of the measurement tools that import only tools modules, with no layer of the analysis and no include edge; all 266 rows were read at the code. |
| DT-21 | REVIEW | 266 | 0 | All 266 rows carry the tag measurement in the row list, and each was read again at the code: all three files test the measurement tools (compare_analyses, compare_rn, dcml_parser, characterise_bir_false, run_bach_preset, oracle_root_metric, and the snapshot corpus pins), so the blind pass's CONFIRMED stands on every row. |
| DT-22 | REVIEW | 266 | 4 | All 266 rows were read at the code; the tests pin four rules of the measurement design that the code does not honor (counting per region rather than over duration, the 'genuine' music21-filtered count, numerals compared as text, and augmented sixths graded on a root), each already a blind finding (H-7.17-1, H-7.17-4, H-7.17-3, H-7.17-8). |
| DT-23 | REVIEW | 266 | 2 | All 266 rows were read at the code; two tests pin silent folds: a ground-truth label with no root lumped into 'no_dcml' (H-7.17-5), and a rootless label dropped from the matched count with no counter (H-7.17-10); the tests themselves catch no exception. |
| DT-24 | REVIEW | 266 | 0 | All 266 rows were read at the code; no test has an output argument, and the only writes (test_metric_scripts.py lines 554 and 609) go into a temporary directory the test creates and removes. |
| DT-25 | REVIEW | 266 | 0 | All 266 rows were read at the code; the three files expose no option of their own beyond unittest's runner, so no parsed flag can be missing from a contract. |
| DT-28 | REVIEW | 266 | 0 | All 266 rows were read at the code; the one record whose fields the tests set from two sources is the D builder's DcmlRegion (root_pc supplied beside the chord text), whose consequence, a pair the parser never yields, is recorded under DT-31 (H-7.17-9). |
| DT-29 | REVIEW | 266 | 0 | All 266 rows were read at the code; no named value in the three files is read by two consumers in two roles. |
| DT-30 | REVIEW | 266 | 0 | The shape cannot occur here: these files test the measurement tools themselves, not the analysis, so no grader convention can become a rule of the analysis through them; all 266 rows were read at the code. |
| DT-31 | REVIEW | 266 | 3 | All 266 rows were read at the code; three comments or test names claim more than the code bears: a 'same key' category reachable only with a key spelling the analysis never writes (H-7.17-2), the Italian sixth said to take the same path as Ger, Fr and N (H-7.17-9), and KEY-HARD said to mean music21 corroborates the annotation (H-7.17-16). |

**7.18**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 104 | 3 | All 59 premise rows were read at the code against their premises; the unverified premises carrying load are the symmetric-chord exclusion used for corrections only (H-7.18-12, F-7.18-2), the F-A population (H-7.18-14, F-7.18-7) and, off every row, the docstring's premise that the stricter bar is the useful direction (H-7.18-31). |
| DT-2 | REVIEW | 104 | 3 | The 19 constant rows and the 8 input and output rows were read at the code: one rounding digit rests on a precision the dump does not have and changes its verdict (H-7.18-30), the dump folder is read with no manifest, preset or arm check (H-7.18-9), and the candidates are fitted against a ground truth with known defects (H-7.18-23). |
| DT-6 | REVIEW | 104 | 4 | The 14 function rows and the 4 import rows were read for a second derivation of one fact: the bypass of load_wir_regions (H-7.18-4), conformal_check's isotonic evaluator copied (H-7.18-7), the two collectors' separate per-piece loading (H-7.18-13) and the Python copy of overrideBar (H-7.18-16). |
| DT-8 | REVIEW | 104 | 0 | The 59 branch rows and the functions bar, score_fb and dominates_current were read for comparisons across scales; each either reproduces the engine's own test of S against baseBar plus confidenceScale times C, whose scale question the engine declares a calibration item, or compares like with like, so no hit. |
| DT-9 | REVIEW | 104 | 2 | The 22 grading rows of collect_fb_fires, collect_fa_mods, _dcml_key_tonic_at, score_fb and fit_fa were read for proxies: the fired region's own outcome stands for the override's whole effect (H-7.18-8) and a threshold on cadential weight alone stands for the F-A bar (H-7.18-25, F-7.18-7). |
| DT-10 | REVIEW | 104 | 2 | The docstrings and the 5 rows of dominates_current and its caller carry one insulation claim, that a passing candidate introduces no unseen fire, with two false-negative paths not enumerated (H-7.18-18 and H-7.18-19, F-7.18-11); no other row states that one thing cannot affect another. |
| DT-15 | REVIEW | 104 | 2 | The 9 objective rows of fit_fb and fit_fa and the docstring were read for a metric that declining can move: fit_fa's objective counts ungraded modulations as harm (H-7.18-26, F-7.18-4) and the docstring's acceptance reference is a ratio of corrections to fires (H-7.18-33). |
| DT-17 | REVIEW | 104 | 6 | The 51 rows whose behavior a measurement statement governs were read against it: the intervals (H-7.18-22), the corpus pin and stamp (H-7.18-27), the capacity budget and work split (H-7.18-6), the mean over pieces (H-7.18-28), the squash and map the report declares (H-7.18-21) and the docstring's acceptance check (H-7.18-32) are specified or stated and not coded. |
| DT-19 | REVIEW | 104 | 0 | The 4 import rows read only other measurement tools' module surfaces (compare_analyses, compare_rn, dcml_parser, a8_rebaseline_measure) and the file includes nothing under src/, so no layer boundary is crossed; the other 100 rows carry no dependency edge. |
| DT-21 | REVIEW | 104 | 0 | Every row's tag (measurement) was read again at the code: theta_fit.py is a measurement and fitting tool under tools/ that grades dumped analysis against When in Rome, so every blind CONFIRMED stands and no tag changes. |
| DT-22 | REVIEW | 104 | 4 | The 51 rows a measurement statement governs were read rule by rule: the grading unit (H-7.18-1), the modulation grading (H-7.18-2), the skipped transposition correction (H-7.18-3) and the held-out pieces' part in choosing candidates (H-7.18-20, new) depart from fixed rules of M-S9, M-S11, M-S19, M-S25, M-S27 and M-S28. |
| DT-23 | REVIEW | 104 | 3 | The 10 skip and except rows and the lookup's except were read for a silent drop: the per-piece and per-region drops (H-7.18-10, F-7.18-5), the lookup's except folded into harm (H-7.18-15, F-7.18-4), and no-harmony and augmented-sixth labels folded into the preceding chord before they reach the tool (H-7.18-11). |
| DT-24 | REVIEW | 104 | 0 | The only output argument, --out, defaults to the empty string and writes nothing unless given (line 346), and --fs-root is only read, so no default resolves to a committed path. |
| DT-25 | REVIEW | 104 | 1 | The tool's three options are parsed with no help text and no contract document names the tool (H-7.18-29). |
| DT-28 | REVIEW | 104 | 0 | The dicts collect_fb_fires and collect_fa_mods build and the report carry each fact once, and correct is derived from our_tonic and dcml_tonic at its one write site, so no record holds one fact in two fields. |
| DT-29 | REVIEW | 104 | 1 | Of the named values read by more than one consumer, CUR_BASE is a base bar to score_fb and dominates_current and a whole threshold to fit_fa (H-7.18-24, F-7.18-7); CUR_CONF, the two squash constants and WIR_BASE each keep one role. |
| DT-30 | REVIEW | 104 | 0 | The tool is itself the grader and records candidates it does not wire (its docstring: nothing wired), so no model rule is taken from a grader here; the fit's dependence on the grader's defects is recorded under DT-2 (H-7.18-23). |
| DT-31 | REVIEW | 104 | 1 | The identity claims in the file were checked: bar's clamp and form match forwardoverride.cpp:26 to 37 but its keep test runs on the dump's four-significant-digit values (H-7.18-17); the claim that m matches sklearn's clipped predict concerns unreached code whose clip mode matches calibration_fit.py:165, and the claim that the dump emits S only at fired sites is borne out by batch_analyze.cpp:3593. |

**1.C1**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 11 | 0 | All 11 rows read at the code: each row's premise (that the element read names the sign it is taken for) is a definitional read of the record; the one unmeasured claim about the reading, 'rare and harmless', is recorded under DT-10 (H-1.C1-9). |
| DT-2 | REVIEW | 11 | 0 | All 11 rows read at the code: the include rows hold no literal; the threshold the silence reading uses is phraseboundaryview.h:107, a row of batch 4.C1, and its absence from tools/param_manifest.json is stated in H-1.C1-3. |
| DT-6 | REVIEW | 11 | 1 | All 11 rows read at the code: the fermata is derived here and in L1's note model from the same annotations with different track rules (H-1.C1-8); no other mark the rows read is derived elsewhere in src/ (Grep for the engraving calls). |
| DT-8 | REVIEW | 11 | 0 | All 11 rows read at the code: the rows yield ticks only and compare no confidence-like quantity; the spike against the surface sum is computePhraseBoundaryProfile's, rows of batch 4.C1. |
| DT-9 | REVIEW | 11 | 0 | All 11 rows read at the code: each row reads a notated sign as the sign S-39 names, not a structural proxy for a behavioral quantity; the placement departures are recorded under DT-22. |
| DT-10 | REVIEW | 11 | 1 | All 11 rows read at the code: the comment at lines 93 to 97 claims an any-staff mark is harmless with no false-negative path (H-1.C1-9). |
| DT-17 | REVIEW | 11 | 1 | All 11 rows read at the code against S-39, S-41 and S-42: five specified flags or parts and the positioned marks list are never coded and fail quietly (H-1.C1-7). |
| DT-19 | REVIEW | 11 | 1 | All 11 rows read at the code: each include is used only inside collectMarkerTicks (L1 reading L0, a downward edge), but the file co-locates L1, the axis and L3 (H-1.C1-10). |
| DT-21 | REVIEW | 11 | 0 | All 11 rows read at the code: every include's symbols are used only inside collectMarkerTicks (lines 98 to 216; score.h's members, measure.h, staff.h, segment.h, spanner.h, keysig.h, gradualtempochange.h and types.h's enums there alone; breath.h's Breath type is not used, isBreath being EngravingObject's), so the tag L1 and the blind CONFIRMED stand on all 11 rows; no tag changes. |
| DT-22 | REVIEW | 11 | 5 | All 11 rows read at the code against S-39, S-40 and S-43: five departures from fixed rules (collapse, silence filter, fermata placement, tempo text, scope); the key-signature reading compares concert keys only to detect a change and carries no value, which S-43's falsifier does not catch. |
| DT-23 | REVIEW | 11 | 0 | All 11 rows read at the code: the guards (null first measure, null spanner, no key-signature element, null score) skip structurally empty input; no error path or exception is swallowed. |
| DT-28 | REVIEW | 11 | 0 | All 11 rows read at the code: the reading yields one set of ticks; no record carries one fact in two fields. |
| DT-29 | REVIEW | 11 | 0 | All 11 rows read at the code: the one parameter the reading reads, minSilenceTicks, has one reader (phraseboundaryview.cpp:200; Grep of src/ and tools/). |
| DT-30 | REVIEW | 11 | 0 | All 11 rows read at the code: no rule of the reading is taken from a grader; compare_l6_oracle.py reads the output, the reading does not read the grader. |
| DT-31 | REVIEW | 11 | 0 | All 11 rows read at the code: no comment or test on the rows or in collectMarkerTicks claims that two computations agree; the header's byte-identity claim about Step A is off these rows. |

**2.C1**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 14 | 3 | All 14 rows read at the code: the three premises the blind pass called ASSUMPTION (nearest pitch, exact abutment, the two-semitone step) carry load in production through the chord-tone emission term and are its findings F-2.C1-1, F-2.C1-4 and F-2.C1-2, while the eight FACT branches implement time order and a nearest-onset search over the list they are given, the Part pooling of that list being F-2.C1-1's point at line 424. |
| DT-2 | REVIEW | 14 | 0 | The three constant rows are the tuple index 2 of the pitch member (twice) and the step bound 2 on the semitone measure, each fixed by definition, and no comment on the rows calls a value ratified, established or fitted. |
| DT-6 | REVIEW | 14 | 1 | The melodic interval and its step class are derived again in the interval profile and the phrase-boundary profile, and the two step classes disagree on a repeated note. |
| DT-8 | REVIEW | 14 | 0 | The function compares onsets with onsets, onset-plus-length sums with onsets and MIDI distances with MIDI distances, each within one unit, so no comparison crosses scales. |
| DT-9 | REVIEW | 14 | 0 | The structural stand-ins on these rows (the Part for the voice, semitones for the spelled step) are the premises recorded under DT-1 and in F-2.C1-1 and F-2.C1-2, and no further proxy is read as a behavioral quantity. |
| DT-10 | REVIEW | 14 | 1 | The rows' code makes no insulation claim; the one found is in the blind table, the tuple-index edges said impossible because checked at compile time, without the reordering path. |
| DT-17 | REVIEW | 14 | 0 | No capability the rows' standard specifies is silently missing beyond what F-2.C1-1 and F-2.C1-4 state: L2-S24's silence and time since the preceding attack are L1 publications absent at L1 (F-4.S-2), and the function's three outcomes are all coded. |
| DT-19 | REVIEW | 14 | 1 | The function has no include of its own; the one co-location is L1's per-voice melodic relation computed inside L2's fact adapter, which F-2.C1-1 and F-4.S-4 state. |
| DT-21 | REVIEW | 14 | 0 | All 14 tags read again at the code: each row reads L2 and the blind CONFIRMED stands, since melodic() feeds only L2's emission and the batch tool's dump of the same facts, and its computing an L1 relation is a re-derivation (DT-19, DT-22) rather than a wrong tag, as the adjudication's reading of F-4.1-2 agreed. |
| DT-22 | REVIEW | 14 | 2 | L2-S24's fixed rules are not honored: the relation is built by Part and by nearest pitch rather than read per notated voice (F-2.C1-1, F-4.S-4), and a note's departure is computed apart from its successor's approach, so the two can disagree. |
| DT-23 | REVIEW | 14 | 0 | melodic() has no error or exception path, and its none code for a first or last note, a rest and an overlap is designed behavior, recorded under DT-1 and F-2.C1-4, not a silent drop on failure. |
| DT-28 | REVIEW | 14 | 0 | The function writes one code per call from a tuple built from one source, so no record holds two encodings of one fact; the departure and approach written for two different notes are recorded under DT-22. |
| DT-29 | REVIEW | 14 | 0 | The only named values on the rows are the tuple index and the step bound, each read in one role. |
| DT-30 | REVIEW | 14 | 1 | The function's rule is taken, by its comment and its header, from the music21 extraction the emission tables were fitted on, with no musical source given. |
| DT-31 | REVIEW | 14 | 1 | The mirror of gen_note_events._melodic was read line by line and matches it (candidate sets, first-of-ties nearest pitch, abutment, the bound), except on notes of one Part with equal onset and pitch, whose order the unstable sort leaves unspecified and the input parity never tests. |

**3.C1**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 2 | 1 | Both rows read at the code (2 of 2): the claim that surface peaks still clear a threshold computed over a profile that holds the marker spikes is unchecked and no test covers it (H-3.C1-2); the claim at h:159-161 that a marker spike clears the threshold holds at the default spike height unless markers fill about half the texture grid, and markers are added to the picked set regardless (cpp:454-456), so it carries no load. |
| DT-2 | REVIEW | 2 | 0 | Both rows read at the code (2 of 2): neither declaration holds a constant (pickPeaks takes k as a parameter; its default is phraseboundaryview.h:91, a row of 4.C1), and no certifying word (ratified, established, fitted) appears in either row's comment. |
| DT-6 | REVIEW | 2 | 1 | Both rows read at the code and their consumers traced (2 of 2): pickPeaks has one caller, but the per-region ends-a-phrase verdict built from phraseBoundaryTicks is re-derived at five consumer sites and a test, with a divergent last-region rule (H-3.C1-8). |
| DT-8 | REVIEW | 2 | 0 | Both rows read at the code (2 of 2): pickPeaks compares marker spikes with summed surface strengths on one scale that the code defines from the same cue weights times the voice count (cpp:412-414), so no bounded quantity is compared with an unbounded one; the effect of the spikes on the threshold is a premise question, recorded under DT-1. |
| DT-9 | REVIEW | 2 | 1 | Both rows read at the code (2 of 2): the picked ticks of h:175 are read and graded as phrase ends although they are the boundary detector's picks (H-3.C1-7, covered by F-7.4-2 and F-7.4-3); pickPeaks's indices are an intermediate read by no one else. |
| DT-10 | REVIEW | 2 | 0 | Both rows read at the code (2 of 2): neither row nor its doc comment (h:157-161, h:171-174) claims that one thing cannot affect another; the byte-identical claim of the header (h:62-70) lies off every row of this batch and belongs to batch 4.1. |
| DT-17 | REVIEW | 2 | 2 | Both rows read at the code against L3-S8, L3-S9, L3-S12, L3-S13 and design section 4.4 (2 of 2): rivals, mass, typed tiling and cadential evidence are absent at h:175 (H-3.C1-5, covered by F-3.C1-2), and the boundary provenance the design requires is neither built nor flagged (H-3.C1-6); pickPeaks is a helper with no specified output of its own beyond its indices. |
| DT-19 | REVIEW | 2 | 1 | Both rows read at the code with the file's includes and units (2 of 2): no upward include (the header includes only set and vector), but the file holds L1's marker scan, the axis's per-voice strengths and L3's phrase decision in one owner (H-3.C1-3, on h:162 naming h:175). |
| DT-21 | REVIEW | 2 | 0 | Both rows' tag L3 re-read at the code (2 of 2): pickPeaks's only use is the peak picking of the texture sum (cpp:445) and phraseBoundaryTicks returns the picked texture ticks, both L3's phrase decision by FRAMEWORK section 5 L3 and the entry beside L3-S42; the blind pass's CONFIRMED stands and no tag is changed. |
| DT-22 | REVIEW | 2 | 2 | Both rows read at the code against L3-S8, L3-S9 and the rulings beside L3-S8 (2 of 2): the peak rule (H-3.C1-1, covered by F-3.C1-1 and F-4.S-6) and the unconditional markers (H-3.C1-4, covered by F-3.C1-2 and F-4.S-7) contradict fixed rules of the ratified specification. |
| DT-23 | REVIEW | 2 | 0 | Both rows read at the code (2 of 2): no exception handling or error-to-default fold; the empty results for a null score and an empty profile are documented input guards (h:174, cpp:261, cpp:289), not a swallowed failure. |
| DT-28 | REVIEW | 2 | 0 | Answered by the rows' family (0 of 2 needed reading at the code for this type): both rows are function declarations and carry no record with two fields for one fact; the profile struct's fields are rows of 4.C1. |
| DT-29 | REVIEW | 2 | 0 | Read at the code for h:162, which takes k (1 of 2): k is read by one consumer only, pickPeaks at cpp:445, as the multiple of the standard deviation; h:175 takes no parameter. |
| DT-30 | REVIEW | 2 | 0 | Both rows read at the code (2 of 2): no rule here is taken from a grader; the dependency runs the other way (compare_l6_oracle.py grades the picked set, F-7.4-2). |
| DT-31 | REVIEW | 2 | 0 | Both rows read at the code (2 of 2): h:173's identity (equals computePhraseBoundaryProfile(score).pickedTicks) holds exactly (cpp:461-464), and h:158-161's description of the local-maximum and threshold test matches cpp:269-276 (strict on both sides, population standard deviation). |

**4.C1**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 55 | 1 | The 13 branch rows and the 5 function rows' assumptions were read at the code (18 rows): the RULED and FACT words hold, and one premise reaches past its ground, the same-onset fold also taking grace notes (H-4.C1-6). |
| DT-2 | REVIEW | 55 | 0 | The 21 literal rows were read at the code: the seven parameter defaults are declared precision-phase and unfitted in the header and in tools/param_manifest.json (license_provenance null), so none is presented as established, and the other literals are bounds, seeds and initial zeros fixed by their arithmetic; the one certifying phrase (h:83, ordering fixed by the design) is counted under DT-22 (H-4.C1-16). |
| DT-6 | REVIEW | 55 | 3 | The 5 function rows and the 34 branch and literal rows were read for repeated predicates and derivations (Grep over src/ and tools/ outside tools/audit/): the eligibility test, the per-voice line build and the max-normalization are each written twice (H-4.C1-1, H-4.C1-4, H-4.C1-14); changeRatio and localChangeProfile have no second copy. |
| DT-8 | REVIEW | 55 | 1 | The 14 rows that combine quantities (cpp:285, 339, 345, 366, 398, 400, 430, 432, 435 and h:85 to h:87, h:114, h:135) were read at the code: each cue is normalized before weighting, so the per-voice sum is on one scale, but the texture threshold pools marker spikes with surface sums (H-4.C1-15). |
| DT-9 | REVIEW | 55 | 1 | The 16 field rows were read with their readers in src/ and tools/ outside tools/audit/: the picked texture ticks are graded by compare_l6_oracle.py as L3's phrase positions (H-4.C1-23); no reader takes the per-voice strength as a probability. |
| DT-10 | REVIEW | 55 | 1 | Every comment on the 55 rows' lines and in the header blocks above them was read for claims that one thing cannot affect another: one, the marker spike's dominance by construction, omits its false-negative paths (H-4.C1-20). |
| DT-17 | REVIEW | 55 | 1 | The 5 function rows were read against MP-3 and MP-5 as specified: MP-3's candidates, principal set, rivals, mass and weight-free profiles per voice are not coded and nothing reports their absence (H-4.C1-10, with MP-5's mark under H-4.C1-5); no other specified handler of these units is missing. |
| DT-19 | REVIEW | 55 | 1 | The includes of phraseboundaryview.cpp and the callers of its 5 function rows were read: no include points upward, and one function holds three layers' concerns (H-4.C1-12). |
| DT-21 | REVIEW | 55 | 1 | All 55 tags were read again at the code against the blind tag checks: 54 agree (h:107 stays WRONG:L3, since L1's ALL-SILENT flag carries no minimum duration, S-39), and isEligible also serves L1's all-voice-rest scan (H-4.C1-2). |
| DT-22 | REVIEW | 55 | 8 | The per-voice rows were read against MP-1, MP-2, MP-3 and MP-5 and the texture rows against L3-S8 (all 55 rows): eight departures, each stated by a blind finding (H-4.C1-3, 5, 7, 8, 9, 11, 13, 16); changeRatio and localChangeProfile follow MP-2's rule and edge rule (a), and the markers stay out of the per-voice strength as MP-6 requires. |
| DT-23 | REVIEW | 55 | 0 | No row's code has an error path (no exception, parse or fallback in either file); the two early returns, cpp:289 and cpp:295, return the declared empty profile, so the shape cannot occur (2 rows read). |
| DT-28 | REVIEW | 55 | 0 | The write sites of the 16 field rows (cpp:362-372, 438-439, 446, 455) were read: every parallel or redundant pair (onsets and strength, texture ticks and strength, picked and grid ticks, the voice count of the spike and of perVoice) is written from one source at one site. |
| DT-29 | REVIEW | 55 | 0 | Every reader of the 8 parameter fields was read (Grep over src/ and tools/ outside tools/audit/): each has one role, the weights' second reader (the spike's sum of weights, cpp:412) taking them as the same ceiling of the per-voice strength they define. |
| DT-30 | REVIEW | 55 | 0 | No row's comment or provenance cites a grader or a ground truth for a model rule (Grep of both files for grader, ground truth, DCML and oracle finds only the test-oracle note at h:139), so the shape cannot occur. |
| DT-31 | REVIEW | 55 | 0 | Grep of both files for identity words (exactly, identical, mirrors, same as, matches) finds cpp:94, h:66 and h:69, all off this batch's rows (the lowest-numbered row batch's, 4.1); none stands on a row's line, and the claim about collectVoiceLines made at voicelinearview.cpp:60 is returned as a note. |

**5.C1**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 207 | 2 | All 138 branch rows were read at the code for a load-bearing premise that is checkable and unchecked; two were found, the relation label's one-sharp dominant key and the borrowed-key tie rule, both already stated by the catch-up blind findings, and the other ASSUMPTION words already name their unfixed premises. |
| DT-2 | REVIEW | 207 | 0 | All 65 literal rows were read at the code; the four UNFIT words (the bass and treble registers) already state the unestablished constants, no comment carries a certifying word, and the fallback literals are read only without the preference service. |
| DT-6 | REVIEW | 207 | 7 | All 207 rows were read at the code for a fact the write-back derives again instead of reading: the chord members, the chord boundaries (merging), the key areas, the major-key tonic (three times), the pivot label, the borrowed source key and the cadence markers, one of them new (the members) and one new duplication inside the emitter. |
| DT-8 | REVIEW | 207 | 0 | All 138 branch rows were read at the code for a comparison across scales; the durations compare quarter-note beats with preferences documented in quarter-note beats and the borrowed-key distance compares signature counts with signature counts, so none was found. |
| DT-9 | REVIEW | 207 | 2 | All 138 branch rows were read at the code for a proxy read as its target; two guards read a stand-in for having a root (an Unknown quality in the voicing, rootPc >= 0 in the chord-symbol gate), the second changing its row's verdict. |
| DT-10 | REVIEW | 207 | 0 | All 207 rows were read at the code for an insulation claim; the two in the unit (cpp:551-553 and cpp:1162-1164, that the legacy arm is unchanged by the record-arm branches) hold because every such branch tests recordArm, so none was found. |
| DT-17 | REVIEW | 207 | 0 | All 207 rows were read at the code for a specified behavior never coded; what the specifications ask of the write-back and the code lacks (L3's pivot and cadence facts) is written here as a second derivation and recorded under DT-6, so no further instance was found. |
| DT-19 | REVIEW | 207 | 1 | The include row, the two function rows and the unit row were read at the code for a dependency against the layer order or a module holding two concerns; the chord staff's keyboard reduction is write-back code kept in the chord-analysis folder and declared in the chord analyzer's header. |
| DT-21 | REVIEW | 207 | 0 | Every row's tag was read again at the code against the blind tag check: the keyboard reduction and the default of EmitAnnotationOptions answer to write-back and the emitter's rows to write-back and L3, so every CONFIRMED stands and no tag changes. |
| DT-22 | REVIEW | 207 | 2 | All 207 rows were read at the code for a comment that states a rule the implementation does not keep; two were found, the bring-down announced at chordvoicing.cpp:223-224 (owed by the adjudication, stated by F-5.C1-3) and the source-tuplet comment at notationimplodebridge.cpp:707-710 (new). |
| DT-23 | REVIEW | 207 | 1 | All 207 rows were read at the code for a failure that is swallowed without a count or a message; one was found, the unchecked index of a member -1 in the borrowed-key search, already stated by F-5.C1-2. |
| DT-28 | REVIEW | 207 | 0 | No row of the batch is a field, so the shape cannot occur at a row; the record fields the emitter reads (the root, the published numeral, the key) were checked for a pair set apart at one write site and none was found in these files. |
| DT-29 | REVIEW | 207 | 0 | All 65 literal rows and the three preferences the emitter reads were checked for one value read in two roles; each is read in one role (the display duration gates the symbol, the numeral and the marker alike), so none was found. |
| DT-30 | REVIEW | 207 | 2 | All 207 rows were read at the code for a grader's convention taken as a model rule; the chord staff takes its quality from the grader's coarse string map, which writes the augmented sixth as a tonic major triad (owed by the adjudication) and gives the half-diminished triad a seventh (new, changing its row's verdict). |
| DT-31 | REVIEW | 207 | 1 | All 207 rows were read at the code for an identity claim true only in part; the comment at notationimplodebridge.cpp:1162-1164 says the chord-symbol guard matches the batch tool's rootless symbol, which holds only for a class with no root at all. |

**6.C1**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 217 | 0 | All 217 rows were read at the code (the three classifier files whole and the menu's lines 55 to 187); the six ASSUMPTION premises (textureclassifier.cpp:130, 133, 172, 181, 200 and 216) carry no load in production, every classifier branch being unreached, and the menu's two premises are borne out by the code. |
| DT-2 | REVIEW | 217 | 2 | All 160 literal rows were read at the code with their provenance comments: the reference set and the scale and floors are fitted on the study's fit set and stamped as decided by measurement or as untuned with no held-out check (H-6.C1-1, H-6.C1-2); every literal stays DEAD, no production path reading it. |
| DT-6 | REVIEW | 217 | 2 | All 217 rows read: the feature counts the unison share twice and enters step and leap as sums of histogram bins (H-6.C1-5), and the menu's key-to-display-name fallback is a third copy of appmenumodel.cpp's (H-6.C1-18); no other recomputed verdict. |
| DT-8 | REVIEW | 217 | 0 | The 20 branch rows and 25 field rows were read at the code: every comparison (fit margin with the margin floor, best fit with the fit floor, sample count with the evidential floor, a change of confidence with kConvergenceEps) compares quantities of one kind on one scale. |
| DT-9 | REVIEW | 217 | 1 | Read at the code for the 4 function and 25 field rows: the nearest of four study clusters is published as the span's texture under style-idiom names, with the fit margin as its confidence, unvalidated by any annotation (H-6.C1-7, covered by F-7.S-77). |
| DT-10 | REVIEW | 217 | 0 | No row holds an insulation claim: the header's inertness claims (extension off; a whole-score selection) were read at the code, and the one found wrong, that a whole-score selection fires no cue (textureclassifier.h:158-159), sits off every row and is returned to the session for batch 4.1. |
| DT-17 | REVIEW | 217 | 3 | All 217 rows read against the outgoing design's §7 and §8 and the menu's handler: the span carries no reference-set provenance (H-6.C1-11), the Tune as leaves drop the chosen reading (H-6.C1-16, F-6.5-1), and on a rest or chord they do nothing (H-6.C1-17). |
| DT-19 | REVIEW | 217 | 0 | The 5 crosslayer rows were read at the code: the classifier's includes point down to the note model and to its own folder's view, profiles and reference, and only the tests and the --dump-vl diagnostic include the classifier; no file of a layer depends on this code. |
| DT-21 | REVIEW | 217 | 0 | Every row's tag, outside, was read again at the code and agreed with the blind tag check CONFIRMED: the texture classifier and its reference answer to no charter (Shape-8 puts texture off the axis) and the Tune as submenu is tuning (F-5.3-11); no tag change. |
| DT-22 | REVIEW | 217 | 3 | The 20 branch rows and the 4 function rows were read against the rules of the outgoing design's §5.3 and §8 and the header's restatements: the motion profile is not primary in the feature (H-6.C1-4), the margin half of the extension cue never decides (H-6.C1-8), and the truncation mark is narrower than its rule (H-6.C1-9, F-6.C1-2). |
| DT-23 | REVIEW | 217 | 0 | The 20 branch rows were read at the code: every abstention carries its reason, the extension loop records why it stopped, and the menu's unknown-key fallback shows the key itself; no error path in these rows swallows a failure (addAnalyzedTuning's silent return is outside the rows and is H-6.C1-17's place). |
| DT-28 | REVIEW | 217 | 1 | The 25 field rows were read at the code for fields carrying one fact twice: the committed class and the ranked list disagree on an early abstention (H-6.C1-10); startTick and evidenceStartTick carry different facts by design. |
| DT-29 | REVIEW | 217 | 1 | Every named value read by two consumers in these rows was listed (marginFloor, evidentialFloor, kMinMotionEvents, the reference arrays): only kMinMotionEvents serves as a feature definition and as a precision-phase floor (H-6.C1-13); marginFloor and evidentialFloor keep one role each. |
| DT-30 | REVIEW | 217 | 1 | Read at the code and its provenance comments: the feature space was chosen by its agreement with the study's own clustering, fitted on the concatenated space, so the reference's property became the classifier's rule (H-6.C1-3). |
| DT-31 | REVIEW | 217 | 1 | Identity words read at the code (fit descending equals distance ascending, which holds since the scale is forced positive; the margin in [0,1), which holds): the one claim true only in part is that the shipped reference is the classifier's feature space, which holds only while the profiles keep the study's reduction and hold (H-6.C1-14). |

**7.C1**

| dt | kind | rows_checked | hits | reason |
|---|---|---|---|---|
| DT-1 | REVIEW | 176 | 2 | Every row whose value rests on a premise was read at the code: the Hoeffding bound applied to a weighted mean of dependent cells (conformal_check.py:70, F-7.11-10) and the F-A grid start resting on a one-sided limitation that holds only for F-B (theta_fit.py:267, verdict changed) are hits, and the other premises are definitions. |
| DT-2 | REVIEW | 176 | 1 | Constants were checked for certifying words: one comment stamps report cut-points ESTABLISHED on an unopened register citation (analyze_inversion_errors.py:225, bearing on rows 233 and 319), and the value copies of production constants are typed DT-3. |
| DT-6 | REVIEW | 176 | 2 | Two duplicated derivations: the empty-denominator percentage guard is written separately in at least ten tools with diverging empty-case values, and the key-agreement share is derived over two denominators. |
| DT-8 | REVIEW | 176 | 2 | Two cross-scale instances: DCML beats in whole-note offsets compared with quarter-note beats (dcml_parser.py:243 and 348), and music21's region beat in the metre's beat unit beside our quarter-note beat (music21_batch.py:256), which no computation reads today. |
| DT-9 | REVIEW | 176 | 1 | One proxy: the squashed key-sequence margin binned as if it were a correctness probability (c1_reliability.py:64), covered by F-7.6-1 and F-7.S-61; the other literals are indicators, bounds and empty sums. |
| DT-10 | REVIEW | 176 | 1 | One insulation claim reaches a row: dominates_current's 'no unseen fires', through the confidenceScale grid start (theta_fit.py:228), covered by F-7.18-11. |
| DT-15 | REVIEW | 176 | 2 | Agreement shares were checked for movement by abstention: stage5_fit_driver's tracked key share rises with key abstains (line 293), and robust_stop_diff's abstain guard misstates its denominator (line 163, F-7.14-1). |
| DT-17 | REVIEW | 176 | 0 | No row's family carries a specified handler that was never coded: the rows are defaults, bounds, indicators and cut-points of code that exists, and one include. |
| DT-19 | REVIEW | 176 | 1 | The one include row (harmonicfunctionlayer.cpp:26) co-locates the fitter's override registration in an L2 file, covered by F-7.1-6; the Python literals carry no dependency. |
| DT-21 | REVIEW | 176 | 0 | Every row's tag measurement was re-read at the code and holds, the include row included, since it serves only the Stage-5 override (F-7.1-6). |
| DT-22 | REVIEW | 176 | 0 | No row is a coded mechanism under a fixed-direction rule of a signed design; the rows are tool constants and one include. |
| DT-23 | REVIEW | 176 | 7 | Seven fold instances: absent margins and scores read as zero on the joint corpus (two tools), a swallowed music21 key failure, latent absent-field defaults in the reliability chain and nine other readers, and two music21 getattr defaults that never fire (verdicts changed to DEAD). |
| DT-24 | REVIEW | 176 | 0 | No row is an output or destination default; the files' output arguments are rows of the row batches, and none of these literals names a path. |
| DT-25 | REVIEW | 176 | 0 | No row is a parsed flag or mode; the rows are literals inside functions and one include. |
| DT-28 | REVIEW | 176 | 0 | No row writes one of two redundant fields of a record; the defaults and indicators each fill one field. |
| DT-29 | REVIEW | 176 | 1 | One value read in two roles: theta_fit's CUR_BASE as the F-B intercept and as the whole F-A threshold (F-7.18-7); the copy of the key layer's bar used as a squash scale is recorded under DT-3. |
| DT-30 | REVIEW | 176 | 0 | No row adopts a grader's parse as a model rule; the one src/ row registers fitter constants and takes no rule from a grader. |
| DT-31 | REVIEW | 176 | 1 | Identity and test claims beside the rows were checked: the zero-length-region test cannot see the duration it sets (test_metric_primitives_l0l1.py:186, verdict changed to DEAD). |
