# CC report — the research lines applied to the six specification files, 2026-12-11

Written by Claude Code (Sonnet 5.5) on the run of `records/cc/instructions/cc_instruction_research_lines_application_2026_12_11.md`.
Started 2026-12-11T09:19:06+01:00. Algorithm: none; every change is documentation.

## 1. Outcome in short

- The Cowork side's 24 files landed (Z1). The 140 edits applied, both check scripts gave every expected result, and
  the six specification files landed (Z2). The 236 untracked files of the ms-antigravity repository landed and were
  pushed (Z3).
- **Act 4 did not equal act 0.** One guard run differs: `tools/audit/gen_derivation_boot_pack.py --check`, in its stdout
  only (both runs exit 0, verdict PASS). So `guard_state.json` was restored and **not** committed (no Z4). Details in §6.
- No stop occurred before act 4. Nothing was undone.

## 2. First checks (each read in this session)

- Start time, `date -Iseconds`: 2026-12-11T09:19:06+01:00.
- `.git/HEAD` read `ref: refs/heads/master`; `.git/refs/heads/master` and `.git/refs/remotes/origin/master` both read
  `b9c67fe362628c10cce791f5826dfcdd89c5820c` (read with the Read tool; the shell guard refused `cat` on `.git` paths).
- Pin of the instruction file, `git hash-object -w`: `d0a43ea5a4cc3dc192c9b98f16b7fd0e269122dc`.
- `changed_paths.py` at the start listed 424 records. Each of the 24 table paths, one `git hash-object` call each,
  printed the blob the table gives; the seven modified rows were listed ` M`, the 17 others `??`. The six specification
  files, `git hash-object` and `git rev-parse b9c67fe362:<path>` in separate calls, printed the same blob each.
  `claude_md_finer_archive.json` printed `1df4f20771b6782cbb965c293db4d445bc7ec892`. No untracked file under
  `records/cowork/` or `records/cc/reports/` outside the table; under `records/cc/instructions/` only this file and the
  never-touched `-1.md`. No STOP.
- ms-antigravity: `HEAD` and `origin/main` both `8ce517e56fa6b87f7151c21d50586b6301d78eec`; branch `main`; `ls-files -m`
  empty; `ls-files --others --exclude-standard` 236 lines, of which (Grep, count mode) 80 `academia_chat_2026_12_04/`, 5
  `academia_chat_2026_12_09/`, 98 `academia_chat_2026_12_09_2/`, 53 `external_documents/`.
- Rules 1–8 of the three earlier dispatches were read before act 0. Rule 8 as I found it in the fifth-run file: each
  `git hash-object` and `git rev-parse` in its own call; every `changed_paths.py` listing into a file read with the Read tool.

## 3. Act 0 — the guard run at the start

- `cmp_guard.py` written; `git hash-object` printed `ee0d0089cc41b0085657d42c91c9d65b3c664eff` as required.
- `gen_guard_state.py` exit 0. **Start-run blob: `35245574b546858673059437e42609cf0aeafb68`.** Summary, read in the copy:
  run 76, passing 62, failing 14.
- `guard_state.json` restored by rule 7 (`git cat-file -p HEAD:… >`, then `git add`); no line ends in a carriage return;
  `changed_paths.py` does not list it; `changed_paths_establishment.json` was not listed as modified.
- Comparison with the start commit's committed guard state (report only): exit 1, two differences —
  `gen_evidence_pin_membership.py --check` differs in `exit_code`, `stdout`, `verdict`; and the `summary`. Summary of the
  committed side is not restated here; the output is `runs 76 -> 76 summary 76 62 14 27 differences 2`.

## 4. The commits

| Commit | Repository | Subject (short) | `git show --stat` |
|---|---|---|---|
| Z1 `15b720374de2cfdf3a3b5bc592b9aeef19f4a91c` | MS, master | `record: the Cowork side's files of the research-lines step, and its dispatch of 2026-12-11` | 24 files changed, 26181 insertions, 2520 deletions; 7 modified, 17 added, nothing else |
| Z2 `c3c0a8efbee202e43d70be33c3dd4d0b2b2934c3` | MS, master | `spec: the external research's sorted results written into …` | 6 files, 442 insertions, no deletions |
| Z3 `ebc0cf452dfebeaf1f414df8449a8d0a7624328b` | ms-antigravity, main | `research: the Academia chats of 2026-12-04 and 2026-12-09 and 53 papers under external_documents …` | 236 files changed, 155771 insertions |

Pushes: each verified by `rev-parse HEAD origin/master` (MS) and `rev-parse HEAD origin/main` (ms-antigravity), both
printing the same new hash. Z1's staged list (`changed_paths.py --staged`) was exactly the 24 paths; Z2's exactly the six.

## 5. Acts 2 and 3 — outputs

**Applier** (`apply_edit_list.py`, exit 0): 140 `edit` lines (Grep, count mode); `checks C1=True C2=True C3=True C4=True`;
`outcome applied`; `"combined": []` in the report JSON. Six file lines, after: blob, bytes, line feeds —

- `FRAMEWORK.md`: `7f10864529a37e189f8b149fc76d58713c5d695f`, 207411, 2626
- `cowork_derived_specification_l0_l1_2026_09_03.md`: `b69421c1d639b772f6077e80d5ebea6d61516757`, 151086, 1818
- `cowork_derived_specification_l2_2026_10_10.md`: `6336cf991168715a73b8de8692b6a51949c34eb2`, 259444, 2769
- `cowork_derived_specification_l3_2026_11_08.md`: `b005e549e9083ef76525b8d5d6c3337a5d90a23c`, 278038, 2433
- `cowork_derived_specification_voice_leading_axis_2026_12_02.md`: `81b9b90e6c9708ab1ef67f1644d194c4ae04790b`, 198373, 1576
- `cowork_derived_specification_measurement_design_2026_12_09.md`: `72adf3865b51f0f5c1f5c42bb37beaee167793a3`, 152579, 1581

`git hash-object` on each of the six files (separate calls) printed these blobs.

**First check script** (exit 0), full output:

```
FRAMEWORK.md: inserted lines 56 (non-blank 31), expected non-blank 31, items 25
cowork_derived_specification_l0_l1_2026_09_03.md: inserted lines 21 (non-blank 11), expected non-blank 11, items 11
cowork_derived_specification_l2_2026_10_10.md: inserted lines 254 (non-blank 207), expected non-blank 207, items 56
cowork_derived_specification_l3_2026_11_08.md: inserted lines 61 (non-blank 40), expected non-blank 40, items 26
cowork_derived_specification_voice_leading_axis_2026_12_02.md: inserted lines 26 (non-blank 13), expected non-blank 13, items 13
cowork_derived_specification_measurement_design_2026_12_09.md: inserted lines 24 (non-blank 12), expected non-blank 12, items 12
FAILURES 0
```

**Step 4 script** (`research_pointer_check.py`, exit 0), full output:

```
ledger entries 459; placement rows 537; unsorted 0; labels written in the specifications 826; destinations checked 830
P1 pass
P2 pass
P3 pass
P4 pass
P5 pass
```

**Act 3**: 236 lines in `diff --cached --name-status`, every one `A` + tab (Grep count 236; 0 lines not beginning `A`);
the staged paths equal the untracked list (sorted comparison: 236, 236, equal). After the push `ls-files --others
--exclude-standard` is empty (empty file read).

## 6. Act 4 — the guard run at the end

- `gen_guard_state.py` exit 0. **End-run blob: `1a675cb9cdec98641bf9077e651c2a028d77e1d7`** (not equal to the start-run blob).
- `cmp_guard.py` start against end, exit 1: `DIFF ('run differs', ('tools/audit/gen_derivation_boot_pack.py', ('--check',)), ['stdout'])`
  and `runs 76 -> 76 summary 76 62 14 27 differences 1`.
- Both runs of that tool: exit 0, verdict PASS, stderr empty. The stdout is a list of 40 lines in both. The lines that
  differ are exactly three, in the "frozen pack files would render at a different length" list:
  `l0-l1/07_the_charter_the_layers_and_the_decisions.md`, `l2/07_…` and `l3/07_…`, each "the directory holds N characters;
  today's sources would render 63053" at the start and "…would render 64255" at the end (N is 29031, 33067, 36208).
  Every other line is identical. The notices say "NOT COMPARED; sets no exit code".
- Reading, labelled a reading and not established: the three 07 pack files take `FRAMEWORK.md` sections by heading; the
  applier inserted text into `FRAMEWORK.md`, and the rendered length rose by 1202 characters in each of the three. I did
  not open the tool's source to confirm which sections, because the run forbids touching it. Which artifact moved, and
  whether the tool's writing form may run, is for the Cowork side (§0 of the instruction).
- Per the instruction: `guard_state.json` restored by rule 7 (then `git add`), no Z4 committed, nothing regenerated.
  After the restore: no carriage-return line in the file; `changed_paths.py` does not list it nor
  `changed_paths_establishment.json`. Full stdout and stderr of both runs are in the scratchpad file
  `C:\Users\vince\AppData\Local\Temp\claude\s\761735041106\scratchpad\boot_pack_runs.txt`.

## 7. State left behind

`changed_paths.py` at the end lists 400 records: 399 untracked (`??`) and one tracked modification,
`tools/audit/claude_md_finer_archive.json` (the standing exception, not staged). Of the untracked paths under
`records/`, `reading_pass/`, `docs/`: the `-1.md` instruction, `docs/research_papers/desktop.ini`,
`docs/research_papers/polyph9-release/`, `docs/research_papers/rowe`; the rest are under `scratch_artifacts/`,
`Claude outputs/`, `Codex research inventory/`, `external resarch summary/` and one `.mscx` under
`tools/audit/derivation_exemplars/`. None of these was staged.

## 8. Self-check (instruction §1, order (ii))

I re-read the whole diff of Z2 (`git diff Z1 Z2 -- <the six files>`, 1438 lines, read in three pages) against
`docs/rules/self_check.md`, `docs/rules/conventions.md` and `DEFECT_TYPES.md`, each read whole.

1. **Principles touched.** The diff is insertions only (442, no deletions). Each inserted line is either a pointer
   bullet "Research. <class>: <row labels>" (documentation, #10), a banner paragraph, or an open-question text the
   instruction says the user ruled on 2026-12-10 (OQ-L2-19 to 37, OQ-L3-16 and 17, the §8.7 candidate listing and the
   "Open beside §8.7" bullet). No algorithm, code, test, golden or register is touched (#8, #14). The banner states a
   candidate parallel method is not admitted, which keeps #6/#23 intact. I did not judge the content of any inserted
   line (§4 of the instruction).
2. **Conventions.** American English: **violated** in the inserted lines. A search of the diff's added lines found
   normalised and normalisation (OQ-L2-20), recognised and recognises (OQ-L2-22 to 25 region), neighbour (OQ-L2-31),
   licence (OQ-L2-32) and analysing (OQ-L2-36); see finding 5. Music-theory words: instrument, scale degree, mode,
   resolution, interval are used in their musical senses. One bare non-musical use found, see finding 3.
3. **Every number cited to its object.** Every number in this report was read in this session from the command or file
   named; none is copied from the instruction except the expected values I compared against.
4. **File-tools rule.** Working-tree files were read with Read and Grep. Shell calls were git object queries, `git hash-object`
   on paths (as the instruction orders), the named scripts and `git diff` between two explicit hashes. The hook refused
   two of my calls (`cat` of `.git` files; inline Python naming a repository path); I redid both with the Read tool and
   a scratchpad script. One Python call printed non-ASCII text and failed on the console encoding; rerun with `-X utf8`.
5. **Uncertainty (#24).** Every comparison here is an exact equality of a blob, a count or a text line. No sampled figure
   is reported.

## 9. Findings for the Cowork side (recorded, not fixed)

1. **Act 4 differs from act 0** (§6). Not fixed; `guard_state.json` not committed.
2. **Stale question counts beside the new open questions.**
   - L2 file: the line "Questions the session would put to the user, counted from the ★ marks above: 5 of 18" is
     unchanged by Z2, while OQ-L2-19 to OQ-L2-37 were added after OQ-L2-18. If "of 18" means the number of open
     questions, it is now 37.
   - L3 file: the line "Questions for the user, counted from the ★ marks: 5 of 15" is unchanged, while OQ-L3-16 and
     OQ-L3-17 were added. If "of 15" means the number of open questions, it is now 17.
   The new questions carry no ★ mark, so the count of five ★ questions stands; only the denominator is in doubt. Seen in
   the diff context lines. Doc-sync (DT-12 shape); not fixed (outside this run's authority).
3. **Bare "measure" as a noun in OQ-L2-29** ("would need a defined measure"). Under the disambiguation convention the
   bare noun is the bar; the gauging sense is "measurement". One use, in an inserted text the user ruled on.
4. **Published-study figures written into the specifications by hand** (OQ-L2-34: "1,420 of 1,761 internal cadences";
   OQ-L2-35: F1 scores of 90% and 86% against 93% and 95%). Each is worded as the study's or extract's figure ("as its
   extract reports it"), not as our measurement. #17(f) forbids hand-transcribed measurement numbers; whether a
   published-study figure falls under it is a reading for the Cowork side (DT-11 shape).
5. **British spellings in the added lines** (conventions: American English throughout): normalised and normalisation
   (the added OQ-L2-20 text), recognised and recognises, neighbour (the added OQ-L2-31 text), licence and licences
   (the added OQ-L2-32 text), analysing (the added OQ-L2-36 text). The files' existing text also uses British forms
   (for example L2-S35 "normalised"), so a fix is a spelling pass over the file as well as these lines; not fixed here
   (the applier's edit list is the ruled wording, and the Cowork side owns it).
6. **The boot pack's `--check` output moved** as a consequence of the application (§6); the tool's frozen subjects were
   stated as unchanged in §0 of the instruction, and the three 07 files' rendered length is not one of them.
