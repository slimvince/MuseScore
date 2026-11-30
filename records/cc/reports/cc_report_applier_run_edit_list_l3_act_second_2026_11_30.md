# Report — the applier run on `edit_list_l3_act_second_2026_11_30.md`

Claude Code, 2026-11-30, under `records/cc/instructions/cc_instruction_applier_run_standing_2026_11_30.md` (the standing
applier-run instruction), with the header §0 of `records/cowork/edit_lists/edit_list_l3_act_second_2026_11_30.md`.
Every value below was read at its object in this session; the command or tool that produced it is named beside it. No
value is copied from the instruction or the header as a result.

## 1. First checks (§1) and the session-start read (§2 item 3)

- **Check 0, the banners** (Read tool). The instruction's banner records its latest correction (entry 1352, ruling
  "E") and, after it, a check by entry 1353, a sitting other than 1351 and 1352. The edit list was found as follows.
  Glob over `records/cowork/edit_lists/` listed three files. `git ls-files records/cowork/edit_lists/` (exit 0)
  listed `edit_list_l3_act_first_surface_9_2026_11_30.md` and `edit_list_pilot_l3_cadence_mass_2026_11_28.md`.
  `git diff --name-only -- records/cowork/edit_lists/` (exit 0) printed nothing. So the edit list is the one untracked
  file, `edit_list_l3_act_second_2026_11_30.md`. Its banner's last record (entry 1353, "CHECKED AFTER THE CORRECTIONS
  OF ENTRIES 1351 AND 1352 — READY TO RUN") is a check by a sitting that wrote none of the list and made neither
  correction, and it names `<N>` = 1353. Before going further, only the banner and §0 (lines 1–253) were read, plus §5
  (lines 1835–1949) because H8 says YES.
- **Check 1, the start time** (`date -Iseconds`, exit 0): `2026-11-30T16:37:32+01:00`.
- **Check 2, the tip** (Read tool): `.git/HEAD` = `ref: refs/heads/master`; `.git/refs/heads/master` and
  `.git/refs/remotes/origin/master` both `7bf1245075fb07594b4b8219f2cdbb93bb044902`, equal to H2.
- **Check 3, the pins** (declared departure: both files were read from the working tree before they were pinned, as
  the instruction provides). `git hash-object -w` (exit 0): the instruction `9a496867c854119d7b38501cd8e0115fe4fe0806`;
  the edit list `d5263020cc6696fafeb47b151a7272f3d1e821fc`.
- **Check 4, the target files at the tip** (`git rev-parse 7bf1245075…:<path>` and `git hash-object <path>`, each exit 0):
  - `cowork_derived_specification_l3_2026_11_08.md`: `9a78f4bd15ecbe05d7181cd0e470fab648382061` from both;
  - `FRAMEWORK.md`: `c13bf1df6329812292a061ef4f9cdc1c3c689389` from both;
  - `cowork_derived_specification_l0_l1_2026_09_03.md`: `56918ce425baddeb514924c5ff8acc2f3e3ac4e1` from both;
  - §5's two files: `tools/audit/stretch_verify/apply_edit_list.py` `1b54c76d57bc8650ccc44d81f42c6a8dfc60e078` from
    both; `tools/audit/stretch_verify/README.md` `7efbdcf2894308e72f6a901df6e6df93b13b6f99` from both.
  All equal the start blobs H4 and §5 give.
- **Check 5, the working tree** (`python tools/audit/changed_paths.py`, exit 0, written to the scratchpad and read
  with the Read tool): 416 changed-path records.
  - Under `records/cowork/edit_lists/`: exactly one untracked file, `edit_list_l3_act_second_2026_11_30.md`, the file
    H6 names.
  - Untracked: the fourteen handoff files of entries 1347 to 1353 with their logs;
    the edit list; `records/cowork/rulings/cowork_rulings_2026_11_30_lighter_applier_route_sitting.md`;
    `ratification_surfaces/cowork_lighter_applier_route_surface_2026_11_30.md`. Those are exactly H6's untracked
    paths with `<N>` = 1353. The rest are the paths earlier sessions reported: everything under `scratch_artifacts/`,
    `Claude outputs/`, `Codex research inventory/`, `docs/research_papers/desktop.ini`,
    `docs/research_papers/polyph9-release/`, `docs/research_papers/rowe`, the two PDFs under
    `external resarch summary/`, `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`, and the excepted
    duplicate `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`.
    **No untracked path outside those.**
  - No untracked file under the four STOP folders that H6 does not name (the duplicate excepted). Under
    `ratification_surfaces/` only H6's surface.
  - Tracked modifications listed: `records/cc/instructions/cc_instruction_applier_run_standing_2026_11_30.md` and
    `records/cowork/handoff/cowork_rules_and_plan_in_force.md` (both named by H6; `git ls-tree 7bf1245075…` gives
    their start blobs `2f1753ed0ca8fb053df5f181a1359e4fb6d51059` and `424cff14767fb28f41e3560ff7a2aa829a437ecf`, as H6
    states), and `tools/audit/claude_md_finer_archive.json`. For the last, `git hash-object` printed
    `1df4f20771b6782cbb965c293db4d445bc7ec892` and `git ls-tree 7bf1245075… -- tools/audit/claude_md_finer_archive.json`
    showed the same blob, so it is not a modification and was not landed. `tools/audit/changed_paths_establishment.json`
    was not listed. **Recorded set of tracked modifications:** the three paths just named.
- **§2 item 2:** `C:\s\MS\CLAUDE.md` is in this session's context as a loaded project memory file, and it was not read
  again.
- **§2 item 3, the session-start read by size and modification time** (declared: read with PowerShell `Get-Item`,
  modification time as Unix milliseconds of `LastWriteTimeUtc`):
  - `STATUS.md`: 12041 bytes, 1795856653795. Equal to H3, so not read.
  - `DECISIONS.md`: 120603 bytes, 1794081137207. Equal to H3, so not read.
  - `tools/audit/nongating_apparatus_rows.json`: 178066 bytes, 1788814584416. Equal to H3, so not read.
- **§2 item 6:** `DEFECT_TYPES.md` read whole (Read tool).

## 2. The landing commit, act 2 and act 3

- **Immediately before staging act 1:** `.git/HEAD`, `.git/refs/heads/master` and `.git/refs/remotes/origin/master`
  read again, still `ref: refs/heads/master` and `7bf1245075fb07594b4b8219f2cdbb93bb044902` for both refs. `git hash-object` gave the
  instruction `9a496867c854119d7b38501cd8e0115fe4fe0806` and the edit list `d5263020cc6696fafeb47b151a7272f3d1e821fc`,
  both equal to check 3.
- **The landing commit: `5e535c40495544fe820ddfcb620b9211ad0bb0d7`**, with H6's subject exactly (with `<N>` = 1353). It
  was staged by name, nineteen paths. Pushed (exit 0); `.git/refs/heads/master` and `.git/refs/remotes/origin/master`
  both read `5e535c40495544fe820ddfcb620b9211ad0bb0d7`. `git show --name-status` showed seventeen paths `A` (the
  fourteen handoff files, the edit list, the ruling record, the surface) and two `M` (the standing instruction,
  `cowork_rules_and_plan_in_force.md`), and nothing else; `--stat`: 19 files changed, 3361 insertions, 5 deletions.
- **Act 2** (`changed_paths.py`, exit 0): 397 records. No untracked path under `records/cowork/handoff/`,
  `records/cowork/rulings/` or `records/cowork/edit_lists/`. The only tracked modification listed is
  `tools/audit/claude_md_finer_archive.json`, which is the recorded set less the two paths act 1 landed.
- **Act 3**, each `--check` in its own call:
  - `gen_status_batch_bound.py --check`: exit 0.
  - `gen_evidence_pin_membership.py --check`: **exit 1**. The writing run (exit 0) printed "wrote
    tools/audit/evidence_pin_membership.json … ruling records read 291 … members 7 — pinned 5, UNRESOLVED 0". `--check`
    again: exit 0. Movement by field (`git diff 5e535c40… -- tools/audit/evidence_pin_membership.json`):
    `counts.ruling_records_read` 290 → 291; the list of ruling records read gains
    `records/cowork/rulings/cowork_rulings_2026_11_30_lighter_applier_route_sitting.md`. **Cause:** that ruling record,
    added by the landing commit. Admitted.
  - `gen_session_start_read_size.py --check`: exit 0.
  - `gen_defense_share.py --check`: exit 0.
  - `gen_l3_outgoing_population.py --check`: exit 0.
  - `gen_per_session_reading.py --check`: **exit 1**. The writing run (exit 0) printed "wrote
    tools/audit/per_session_reading.json"; `--check` again: exit 0. Movement by field (`git diff 5e535c40… --
    tools/audit/per_session_reading.json`):
    - `the_population_count` 1316 → 1330 (+14, the fourteen handoff entry files the landing commit added);
    - `the_three` (the three handoff entry files with the latest add-commits): formerly entries 1344-log, 1346 and
      1346-log, all added in `8862583ca6…`; now `cowork_handoff_entry_one_thousand_three_hundred_forty_nine_log.md`
      (2244 characters), `…_forty_seven.md` (9391) and `…_forty_seven_log.md` (2017), each `added_in_commit`
      `5e535c40495544fe820ddfcb620b9211ad0bb0d7`, `added_at_unix_time` 1796053101;
    - that member's `characters` 10280 → 13652 (+3372), in all three places it appears;
    - `without_the_injected_copy_of_CLAUDE_md` 655071 → 658443, `with_it` 815663 → 819035,
      `under_ruling_2_of_2026_11_01` 718812 → 722184, and the Cowork per-sitting `characters` 953451 → 956823, each
      +3372.

    **Cause:** every moved field follows from the fourteen handoff files the landing commit added. Admitted.
  - **The regeneration commit: `8c9e2c9689864be93d028cbc7961f7b226210737`**, subject `record: artifacts regenerated
    after the applier run's landing commit`, staging exactly the two artifacts by name. Pushed (exit 0); both refs read
    `8c9e2c9689864be93d028cbc7961f7b226210737`. `git show --stat`: `tools/audit/evidence_pin_membership.json` (3 ++-)
    and `tools/audit/per_session_reading.json` (40 lines), 2 files changed, 22 insertions, 21 deletions; no other path.

## 3. Act 4 — the one-off acts (H8: YES, §5)

- Before the first change, `git hash-object` (exit 0): applier `1b54c76d57bc8650ccc44d81f42c6a8dfc60e078`, README
  `7efbdcf2894308e72f6a901df6e6df93b13b6f99`. Both as §5 (a) gives.
- The five changes were made with the Edit tool in the order given; each old text was found exactly once (the Edit
  tool refuses otherwise, and none was refused).
- After the last change: applier `d6f879185036d491ae7cf9f4367989d08ceed11d`, README
  `6e29994a7659a3490cffab0e06c8e263b36b762c` (`git hash-object`, exit 0), both as §5 (a) gives.
  `python -I tools/audit/stretch_verify/apply_edit_list.py` with no arguments printed the docstring's first paragraph
  and the usage line, and **exit 2**:

```
Apply an edit list (one family ruling's edits) to the files under a base folder.
Usage: python3 -I apply_edit_list.py <edit list> <base folder> <report file>
```

- **The act-4 commit: `3c98010ab990a68d1f61e41819dd9b1e162473db`**, subject `tool: the applier's docstring and README
  name the run that made the colon refusal and the removal (staleness)`. Pushed (exit 0); both refs read
  `3c98010ab990a68d1f61e41819dd9b1e162473db`. `git show --stat`: `tools/audit/stretch_verify/README.md` (6 +++---) and
  `tools/audit/stretch_verify/apply_edit_list.py` (3 ++-), 2 files changed, 5 insertions, 4 deletions. No negative test is
  ordered by §5. The diff, `git diff 8c9e2c96… 3c98010a…`:

```diff
diff --git a/tools/audit/stretch_verify/README.md b/tools/audit/stretch_verify/README.md
index 7efbdcf289..6e29994a76 100644
--- a/tools/audit/stretch_verify/README.md
+++ b/tools/audit/stretch_verify/README.md
@@ -18,7 +18,7 @@
 > established once, then staged and run by every verifying sitting instead of being rewritten each time. Until the
 > establishment below has been run and recorded in a handoff entry, nothing may rest on these scripts (#19).")*
 >
-> *(Brought up to date 2026-11-30 in the first applier run: the applier, `apply_edit_list.py`, is established (see
+> *(Brought up to date 2026-11-30 in the first applier run (its second run, commit `d048d8c540`): the applier, `apply_edit_list.py`, is established (see
 > The applier below), and `rebuild.py` is removed, its job done by the applier. The folder now holds seven files, six
 > scripts and this README; the paragraph above, which says "the seven files", was written when it held `rebuild.py`
 > and not yet the applier.)*
@@ -35,7 +35,7 @@ arguments; none has a repository path built in.
 | `treediff.py` | compares pairs of tree objects, one level each, printing the entries that differ |
 | `blobhash.py` | the git blob identity of files as they are, with size, line-feed count and carriage-return flag |
 | `blobout.py` | writes a blob's content (hash recomputed first) to a file, e.g. the Task 2 commit's reading file |
-| `rebuild.py` | **Removed 2026-11-30** in the first applier run, by the transition in *The applier* below; `apply_edit_list.py` does its job. Former row, kept (#12): "rebuilds the reading file from a committed base blob and the instruction's own text; optionally compares with the file on disk" |
+| `rebuild.py` | **Removed 2026-11-30** in the first applier run (its second run, commit `d048d8c540`), by the transition in *The applier* below; `apply_edit_list.py` does its job. Former row, kept (#12): "rebuilds the reading file from a committed base blob and the instruction's own text; optionally compares with the file on disk" |
 | `counts.py` | the six standard line counts, *as proposed*, any record names given, and added/deleted lines against other files |
 | `apply_edit_list.py` | applies an edit list (one family ruling's edits) to the files under a base folder; refuses the whole list unless each current text is found exactly once; writes a short report. **Established**: see *The applier* below (former wording, kept: "**Not yet established**: see *The applier* below") |
 
@@ -89,7 +89,7 @@ Unlike the other scripts in this folder, it writes files: the changed files unde
 
 **It absorbs `rebuild.py` (Ruling 1 (b), #6), by a declared transition (#23).** `rebuild.py` stands, unchanged, until the applier is established. It is then removed in the first applier run after that, and this section and the `rebuild.py` row are updated in the same commit. Until then the two stand side by side, and only `rebuild.py` may be relied on.
 
-**Established, and the transition done** (2026-11-30, the first applier run). The pilot was verified at the objects by the Cowork sitting whose handoff entry is `records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_ninety_five.md`, within the bound stated in its §2. `rebuild.py` was removed in the first applier run, under the standing applier-run instruction `records/cc/instructions/cc_instruction_applier_run_standing_2026_11_30.md`, in the same commit as this paragraph. The same commit made the applier refuse a colon in a path (a Windows drive prefix such as `C:`), with a negative test in that run, and stated in the applier's docstring the two places where a run that does not end "applied" can still leave files changed. The heading of this section formerly read *"(written 2026-11-28 by the pilot; NOT YET ESTABLISHED)"*; the three paragraphs above are kept as they stood.
+**Established, and the transition done** (2026-11-30, the first applier run, in its second run, commit `d048d8c540`; its first run stopped before this change). The pilot was verified at the objects by the Cowork sitting whose handoff entry is `records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_ninety_five.md`, within the bound stated in its §2. `rebuild.py` was removed in the first applier run (its second run), under the standing applier-run instruction `records/cc/instructions/cc_instruction_applier_run_standing_2026_11_30.md`, in the same commit as this paragraph. The same commit made the applier refuse a colon in a path (a Windows drive prefix such as `C:`), with a negative test in that run, and stated in the applier's docstring the two places where a run that does not end "applied" can still leave files changed. The heading of this section formerly read *"(written 2026-11-28 by the pilot; NOT YET ESTABLISHED)"*; the three paragraphs above are kept as they stood.
 
 ## Limits — where the scripts STOP or do not reach
 
diff --git a/tools/audit/stretch_verify/apply_edit_list.py b/tools/audit/stretch_verify/apply_edit_list.py
index 1b54c76d57..d6f8791850 100644
--- a/tools/audit/stretch_verify/apply_edit_list.py
+++ b/tools/audit/stretch_verify/apply_edit_list.py
@@ -5,7 +5,8 @@ Usage: python3 -I apply_edit_list.py <edit list> <base folder> <report file>
 ESTABLISHED by the Cowork verification of its pilot, recorded in
 records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_ninety_five.md §2,
 within the bound stated there (README, "The applier"). The refusal of a colon in a path was
-added in the first applier run (2026-11-30); it rests on that run's negative test and on the
+added in the first applier run (2026-11-30; made by its second run, commit d048d8c540, its first run
+having stopped before this change); it rests on that run's negative test and on the
 Cowork verification of that run (#19).
 (Former wording, kept (#12): "NOT YET ESTABLISHED (README, "The applier"): nothing may rest on
 this script until a Cowork sitting has verified its pilot (#19).")
```

## 4. Act 5 — the application

- **(a) To a copy first.** The three H4 files were copied from the working tree with `cp` into
  `<scratchpad>/run/R` at the same relative paths. `git hash-object --no-filters` on the copies (declared: `--no-filters`
  because the copies lie outside the repository) gave `9a78f4bd…`, `c13bf1df…` and `56918ce4…`, H4's start blobs.
  The applier run on the copy gave **exit 0**. Printed output (`copy_out.txt`):

```
edit 1  cowork_derived_specification_l3_2026_11_08.md  lines 5 -> 6  occurrences 1  at line 279
edit 2  cowork_derived_specification_l3_2026_11_08.md  lines 5 -> 7  occurrences 1  at line 308
edit 3  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 3  occurrences 1  at line 374
edit 4  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 392
edit 5  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 402
edit 6  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 425
edit 7  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 429
edit 8  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 2  occurrences 1  at line 436
edit 9  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 447
edit 10  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 2  occurrences 1  at line 625
edit 11  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 663
edit 12  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 664
edit 13  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 668
edit 14  cowork_derived_specification_l3_2026_11_08.md  lines 4 -> 7  occurrences 1  at line 731
edit 15  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 3  occurrences 1  at line 758
edit 16  cowork_derived_specification_l3_2026_11_08.md  lines 4 -> 6  occurrences 1  at line 815
edit 17  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 4  occurrences 1  at line 829
edit 18  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 4  occurrences 1  at line 841
edit 19  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 847
edit 20  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 3  occurrences 1  at line 853
edit 21  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 885
edit 22  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 2  occurrences 1  at line 1028
edit 23  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 1054
edit 24  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 4  occurrences 1  at line 1081
edit 25  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 4  occurrences 1  at line 1105
edit 26  cowork_derived_specification_l3_2026_11_08.md  lines 4 -> 8  occurrences 1  at line 1114
edit 27  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 4  occurrences 1  at line 1126
edit 28  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 2  occurrences 1  at line 1137
edit 29  cowork_derived_specification_l3_2026_11_08.md  lines 3 -> 5  occurrences 1  at line 1140
edit 30  cowork_derived_specification_l3_2026_11_08.md  lines 5 -> 11  occurrences 1  at line 1197
edit 31  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 5  occurrences 1  at line 1212
edit 32  cowork_derived_specification_l3_2026_11_08.md  lines 4 -> 9  occurrences 1  at line 1223
edit 33  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 3  occurrences 1  at line 1285
edit 34  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 2  occurrences 1  at line 1293
edit 35  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 2  occurrences 1  at line 1295
edit 36  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 2  occurrences 1  at line 1297
edit 37  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 3  occurrences 1  at line 1299
edit 38  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 4  occurrences 1  at line 1360
edit 39  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 3  occurrences 1  at line 1369
edit 40  cowork_derived_specification_l3_2026_11_08.md  lines 3 -> 5  occurrences 1  at line 1385
edit 41  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 3  occurrences 1  at line 2094
edit 42  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 53
edit 43  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 54
edit 44  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 38
edit 45  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 2  occurrences 1  at line 1766
edit 46  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 2  occurrences 1  at line 1865
edit 47  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 4  occurrences 1  at line 95
edit 48  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 3  occurrences 1  at line 108
edit 49  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 89
edit 50  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 8  occurrences 1  at line 2177
edit 51  FRAMEWORK.md  lines 4 -> 17  occurrences 1  at line 216
edit 52  FRAMEWORK.md  lines 2 -> 4  occurrences 1  at line 354
edit 53  FRAMEWORK.md  lines 1 -> 15  occurrences 1  at line 394
edit 54  FRAMEWORK.md  lines 7 -> 16  occurrences 1  at line 521
edit 55  FRAMEWORK.md  lines 1 -> 16  occurrences 1  at line 545
edit 56  FRAMEWORK.md  lines 5 -> 18  occurrences 1  at line 573
edit 57  cowork_derived_specification_l0_l1_2026_09_03.md  lines 1 -> 6  occurrences 1  at line 1443
edit 58  cowork_derived_specification_l3_2026_11_08.md  lines 3 -> 3  occurrences 1  at line 506
edit 59  cowork_derived_specification_l3_2026_11_08.md  lines 3 -> 3  occurrences 1  at line 547
edit 60  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 17  occurrences 1  at line 17
file cowork_derived_specification_l3_2026_11_08.md  before 9a78f4bd15ecbe05d7181cd0e470fab648382061 221531 bytes 2134 LF  after c22cedeb255003a56794228cf54aa2ae33e4b8ea 245260 bytes 2219 LF
file FRAMEWORK.md  before c13bf1df6329812292a061ef4f9cdc1c3c689389 164248 bytes 2196 LF  after 5a7bf96e353597e182b6b495f744f2b5a0de3d4e 170858 bytes 2262 LF
file cowork_derived_specification_l0_l1_2026_09_03.md  before 56918ce425baddeb514924c5ff8acc2f3e3ac4e1 146620 bytes 1782 LF  after 76460cca53ae30a5fa30d4499b51ead87147a0ee 147128 bytes 1787 LF
checks C1=True C2=True C3=True C4=True
outcome applied
```

  Report (`copy_report.json`), whole:

```json
{
 "edit_list": {
  "path": "records/cowork/edit_lists/edit_list_l3_act_second_2026_11_30.md",
  "blob": "d5263020cc6696fafeb47b151a7272f3d1e821fc",
  "size": 137537
 },
 "base_folder": "C:/Users/vince/AppData/Local/Temp/claude/33b99727c7387ed1/a9f0afce-f188-42e8-8fc9-0a563a078ab5/scratchpad/run/R",
 "outcome": "applied",
 "refusal": null,
 "files": [
  {
   "path": "cowork_derived_specification_l3_2026_11_08.md",
   "before": {
    "blob": "9a78f4bd15ecbe05d7181cd0e470fab648382061",
    "size": 221531,
    "line_feeds": 2134
   },
   "after": {
    "blob": "c22cedeb255003a56794228cf54aa2ae33e4b8ea",
    "size": 245260,
    "line_feeds": 2219
   }
  },
  {
   "path": "FRAMEWORK.md",
   "before": {
    "blob": "c13bf1df6329812292a061ef4f9cdc1c3c689389",
    "size": 164248,
    "line_feeds": 2196
   },
   "after": {
    "blob": "5a7bf96e353597e182b6b495f744f2b5a0de3d4e",
    "size": 170858,
    "line_feeds": 2262
   }
  },
  {
   "path": "cowork_derived_specification_l0_l1_2026_09_03.md",
   "before": {
    "blob": "56918ce425baddeb514924c5ff8acc2f3e3ac4e1",
    "size": 146620,
    "line_feeds": 1782
   },
   "after": {
    "blob": "76460cca53ae30a5fa30d4499b51ead87147a0ee",
    "size": 147128,
    "line_feeds": 1787
   }
  }
 ],
 "edits": [
  {
   "number": 1,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 5,
   "new_text_lines": 6,
   "occurrences": 1,
   "line": 279
  },
  {
   "number": 2,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 5,
   "new_text_lines": 7,
   "occurrences": 1,
   "line": 308
  },
  {
   "number": 3,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 374
  },
  {
   "number": 4,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 392
  },
  {
   "number": 5,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 402
  },
  {
   "number": 6,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 425
  },
  {
   "number": 7,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 429
  },
  {
   "number": 8,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 436
  },
  {
   "number": 9,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 447
  },
  {
   "number": 10,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 625
  },
  {
   "number": 11,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 663
  },
  {
   "number": 12,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 664
  },
  {
   "number": 13,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 668
  },
  {
   "number": 14,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 4,
   "new_text_lines": 7,
   "occurrences": 1,
   "line": 731
  },
  {
   "number": 15,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 758
  },
  {
   "number": 16,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 4,
   "new_text_lines": 6,
   "occurrences": 1,
   "line": 815
  },
  {
   "number": 17,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 829
  },
  {
   "number": 18,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 841
  },
  {
   "number": 19,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 847
  },
  {
   "number": 20,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 853
  },
  {
   "number": 21,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 885
  },
  {
   "number": 22,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 1028
  },
  {
   "number": 23,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 1054
  },
  {
   "number": 24,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 1081
  },
  {
   "number": 25,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 1105
  },
  {
   "number": 26,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 4,
   "new_text_lines": 8,
   "occurrences": 1,
   "line": 1114
  },
  {
   "number": 27,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 1126
  },
  {
   "number": 28,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 1137
  },
  {
   "number": 29,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 3,
   "new_text_lines": 5,
   "occurrences": 1,
   "line": 1140
  },
  {
   "number": 30,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 5,
   "new_text_lines": 11,
   "occurrences": 1,
   "line": 1197
  },
  {
   "number": 31,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 5,
   "occurrences": 1,
   "line": 1212
  },
  {
   "number": 32,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 4,
   "new_text_lines": 9,
   "occurrences": 1,
   "line": 1223
  },
  {
   "number": 33,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 1285
  },
  {
   "number": 34,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 1293
  },
  {
   "number": 35,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 1295
  },
  {
   "number": 36,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 1297
  },
  {
   "number": 37,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 1299
  },
  {
   "number": 38,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 1360
  },
  {
   "number": 39,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 1369
  },
  {
   "number": 40,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 3,
   "new_text_lines": 5,
   "occurrences": 1,
   "line": 1385
  },
  {
   "number": 41,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 2094
  },
  {
   "number": 42,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 53
  },
  {
   "number": 43,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 54
  },
  {
   "number": 44,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 38
  },
  {
   "number": 45,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 1766
  },
  {
   "number": 46,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 1865
  },
  {
   "number": 47,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 95
  },
  {
   "number": 48,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 108
  },
  {
   "number": 49,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 89
  },
  {
   "number": 50,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 8,
   "occurrences": 1,
   "line": 2177
  },
  {
   "number": 51,
   "file": "FRAMEWORK.md",
   "current_text_lines": 4,
   "new_text_lines": 17,
   "occurrences": 1,
   "line": 216
  },
  {
   "number": 52,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 354
  },
  {
   "number": 53,
   "file": "FRAMEWORK.md",
   "current_text_lines": 1,
   "new_text_lines": 15,
   "occurrences": 1,
   "line": 394
  },
  {
   "number": 54,
   "file": "FRAMEWORK.md",
   "current_text_lines": 7,
   "new_text_lines": 16,
   "occurrences": 1,
   "line": 521
  },
  {
   "number": 55,
   "file": "FRAMEWORK.md",
   "current_text_lines": 1,
   "new_text_lines": 16,
   "occurrences": 1,
   "line": 545
  },
  {
   "number": 56,
   "file": "FRAMEWORK.md",
   "current_text_lines": 5,
   "new_text_lines": 18,
   "occurrences": 1,
   "line": 573
  },
  {
   "number": 57,
   "file": "cowork_derived_specification_l0_l1_2026_09_03.md",
   "current_text_lines": 1,
   "new_text_lines": 6,
   "occurrences": 1,
   "line": 1443
  },
  {
   "number": 58,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 3,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 506
  },
  {
   "number": 59,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 3,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 547
  },
  {
   "number": 60,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 17,
   "occurrences": 1,
   "line": 17
  }
 ],
 "checks": {
  "C1": true,
  "C2": true,
  "C3": true,
  "C4": true
 }
}
```

  Every edit's line, current-text lines and new-text lines equal H5's, with outcome `applied`, C1 to C4 `true` and
  each occurrence count 1. `git hash-object --no-filters` on the changed copies gave
  `c22cedeb255003a56794228cf54aa2ae33e4b8ea`, `5a7bf96e353597e182b6b495f744f2b5a0de3d4e` and
  `76460cca53ae30a5fa30d4499b51ead87147a0ee`, H4's expected blobs.
- **(b) To the working tree** (from `C:\s\MS`): **exit 0**. `diff copy_out.txt apply_out.txt` printed nothing, so the
  printed output is identical to (a)'s. `diff copy_report.json apply_report.json` showed one line differing, the
  `base_folder` field (the copy's scratch folder against `"."`); the file entries are identical before and after.
  Printed output (`apply_out.txt`):

```
edit 1  cowork_derived_specification_l3_2026_11_08.md  lines 5 -> 6  occurrences 1  at line 279
edit 2  cowork_derived_specification_l3_2026_11_08.md  lines 5 -> 7  occurrences 1  at line 308
edit 3  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 3  occurrences 1  at line 374
edit 4  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 392
edit 5  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 402
edit 6  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 425
edit 7  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 429
edit 8  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 2  occurrences 1  at line 436
edit 9  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 447
edit 10  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 2  occurrences 1  at line 625
edit 11  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 663
edit 12  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 664
edit 13  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 668
edit 14  cowork_derived_specification_l3_2026_11_08.md  lines 4 -> 7  occurrences 1  at line 731
edit 15  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 3  occurrences 1  at line 758
edit 16  cowork_derived_specification_l3_2026_11_08.md  lines 4 -> 6  occurrences 1  at line 815
edit 17  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 4  occurrences 1  at line 829
edit 18  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 4  occurrences 1  at line 841
edit 19  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 847
edit 20  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 3  occurrences 1  at line 853
edit 21  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 885
edit 22  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 2  occurrences 1  at line 1028
edit 23  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 1054
edit 24  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 4  occurrences 1  at line 1081
edit 25  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 4  occurrences 1  at line 1105
edit 26  cowork_derived_specification_l3_2026_11_08.md  lines 4 -> 8  occurrences 1  at line 1114
edit 27  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 4  occurrences 1  at line 1126
edit 28  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 2  occurrences 1  at line 1137
edit 29  cowork_derived_specification_l3_2026_11_08.md  lines 3 -> 5  occurrences 1  at line 1140
edit 30  cowork_derived_specification_l3_2026_11_08.md  lines 5 -> 11  occurrences 1  at line 1197
edit 31  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 5  occurrences 1  at line 1212
edit 32  cowork_derived_specification_l3_2026_11_08.md  lines 4 -> 9  occurrences 1  at line 1223
edit 33  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 3  occurrences 1  at line 1285
edit 34  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 2  occurrences 1  at line 1293
edit 35  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 2  occurrences 1  at line 1295
edit 36  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 2  occurrences 1  at line 1297
edit 37  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 3  occurrences 1  at line 1299
edit 38  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 4  occurrences 1  at line 1360
edit 39  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 3  occurrences 1  at line 1369
edit 40  cowork_derived_specification_l3_2026_11_08.md  lines 3 -> 5  occurrences 1  at line 1385
edit 41  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 3  occurrences 1  at line 2094
edit 42  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 53
edit 43  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 54
edit 44  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 38
edit 45  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 2  occurrences 1  at line 1766
edit 46  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 2  occurrences 1  at line 1865
edit 47  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 4  occurrences 1  at line 95
edit 48  cowork_derived_specification_l3_2026_11_08.md  lines 2 -> 3  occurrences 1  at line 108
edit 49  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 1  occurrences 1  at line 89
edit 50  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 8  occurrences 1  at line 2177
edit 51  FRAMEWORK.md  lines 4 -> 17  occurrences 1  at line 216
edit 52  FRAMEWORK.md  lines 2 -> 4  occurrences 1  at line 354
edit 53  FRAMEWORK.md  lines 1 -> 15  occurrences 1  at line 394
edit 54  FRAMEWORK.md  lines 7 -> 16  occurrences 1  at line 521
edit 55  FRAMEWORK.md  lines 1 -> 16  occurrences 1  at line 545
edit 56  FRAMEWORK.md  lines 5 -> 18  occurrences 1  at line 573
edit 57  cowork_derived_specification_l0_l1_2026_09_03.md  lines 1 -> 6  occurrences 1  at line 1443
edit 58  cowork_derived_specification_l3_2026_11_08.md  lines 3 -> 3  occurrences 1  at line 506
edit 59  cowork_derived_specification_l3_2026_11_08.md  lines 3 -> 3  occurrences 1  at line 547
edit 60  cowork_derived_specification_l3_2026_11_08.md  lines 1 -> 17  occurrences 1  at line 17
file cowork_derived_specification_l3_2026_11_08.md  before 9a78f4bd15ecbe05d7181cd0e470fab648382061 221531 bytes 2134 LF  after c22cedeb255003a56794228cf54aa2ae33e4b8ea 245260 bytes 2219 LF
file FRAMEWORK.md  before c13bf1df6329812292a061ef4f9cdc1c3c689389 164248 bytes 2196 LF  after 5a7bf96e353597e182b6b495f744f2b5a0de3d4e 170858 bytes 2262 LF
file cowork_derived_specification_l0_l1_2026_09_03.md  before 56918ce425baddeb514924c5ff8acc2f3e3ac4e1 146620 bytes 1782 LF  after 76460cca53ae30a5fa30d4499b51ead87147a0ee 147128 bytes 1787 LF
checks C1=True C2=True C3=True C4=True
outcome applied
```

  Report (`apply_report.json`), whole:

```json
{
 "edit_list": {
  "path": "records/cowork/edit_lists/edit_list_l3_act_second_2026_11_30.md",
  "blob": "d5263020cc6696fafeb47b151a7272f3d1e821fc",
  "size": 137537
 },
 "base_folder": ".",
 "outcome": "applied",
 "refusal": null,
 "files": [
  {
   "path": "cowork_derived_specification_l3_2026_11_08.md",
   "before": {
    "blob": "9a78f4bd15ecbe05d7181cd0e470fab648382061",
    "size": 221531,
    "line_feeds": 2134
   },
   "after": {
    "blob": "c22cedeb255003a56794228cf54aa2ae33e4b8ea",
    "size": 245260,
    "line_feeds": 2219
   }
  },
  {
   "path": "FRAMEWORK.md",
   "before": {
    "blob": "c13bf1df6329812292a061ef4f9cdc1c3c689389",
    "size": 164248,
    "line_feeds": 2196
   },
   "after": {
    "blob": "5a7bf96e353597e182b6b495f744f2b5a0de3d4e",
    "size": 170858,
    "line_feeds": 2262
   }
  },
  {
   "path": "cowork_derived_specification_l0_l1_2026_09_03.md",
   "before": {
    "blob": "56918ce425baddeb514924c5ff8acc2f3e3ac4e1",
    "size": 146620,
    "line_feeds": 1782
   },
   "after": {
    "blob": "76460cca53ae30a5fa30d4499b51ead87147a0ee",
    "size": 147128,
    "line_feeds": 1787
   }
  }
 ],
 "edits": [
  {
   "number": 1,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 5,
   "new_text_lines": 6,
   "occurrences": 1,
   "line": 279
  },
  {
   "number": 2,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 5,
   "new_text_lines": 7,
   "occurrences": 1,
   "line": 308
  },
  {
   "number": 3,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 374
  },
  {
   "number": 4,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 392
  },
  {
   "number": 5,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 402
  },
  {
   "number": 6,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 425
  },
  {
   "number": 7,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 429
  },
  {
   "number": 8,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 436
  },
  {
   "number": 9,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 447
  },
  {
   "number": 10,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 625
  },
  {
   "number": 11,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 663
  },
  {
   "number": 12,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 664
  },
  {
   "number": 13,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 668
  },
  {
   "number": 14,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 4,
   "new_text_lines": 7,
   "occurrences": 1,
   "line": 731
  },
  {
   "number": 15,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 758
  },
  {
   "number": 16,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 4,
   "new_text_lines": 6,
   "occurrences": 1,
   "line": 815
  },
  {
   "number": 17,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 829
  },
  {
   "number": 18,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 841
  },
  {
   "number": 19,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 847
  },
  {
   "number": 20,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 853
  },
  {
   "number": 21,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 885
  },
  {
   "number": 22,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 1028
  },
  {
   "number": 23,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 1054
  },
  {
   "number": 24,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 1081
  },
  {
   "number": 25,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 1105
  },
  {
   "number": 26,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 4,
   "new_text_lines": 8,
   "occurrences": 1,
   "line": 1114
  },
  {
   "number": 27,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 1126
  },
  {
   "number": 28,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 1137
  },
  {
   "number": 29,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 3,
   "new_text_lines": 5,
   "occurrences": 1,
   "line": 1140
  },
  {
   "number": 30,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 5,
   "new_text_lines": 11,
   "occurrences": 1,
   "line": 1197
  },
  {
   "number": 31,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 5,
   "occurrences": 1,
   "line": 1212
  },
  {
   "number": 32,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 4,
   "new_text_lines": 9,
   "occurrences": 1,
   "line": 1223
  },
  {
   "number": 33,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 1285
  },
  {
   "number": 34,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 1293
  },
  {
   "number": 35,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 1295
  },
  {
   "number": 36,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 1297
  },
  {
   "number": 37,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 1299
  },
  {
   "number": 38,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 1360
  },
  {
   "number": 39,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 1369
  },
  {
   "number": 40,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 3,
   "new_text_lines": 5,
   "occurrences": 1,
   "line": 1385
  },
  {
   "number": 41,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 2094
  },
  {
   "number": 42,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 53
  },
  {
   "number": 43,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 54
  },
  {
   "number": 44,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 38
  },
  {
   "number": 45,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 1766
  },
  {
   "number": 46,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 2,
   "occurrences": 1,
   "line": 1865
  },
  {
   "number": 47,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 95
  },
  {
   "number": 48,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 2,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 108
  },
  {
   "number": 49,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 1,
   "occurrences": 1,
   "line": 89
  },
  {
   "number": 50,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 8,
   "occurrences": 1,
   "line": 2177
  },
  {
   "number": 51,
   "file": "FRAMEWORK.md",
   "current_text_lines": 4,
   "new_text_lines": 17,
   "occurrences": 1,
   "line": 216
  },
  {
   "number": 52,
   "file": "FRAMEWORK.md",
   "current_text_lines": 2,
   "new_text_lines": 4,
   "occurrences": 1,
   "line": 354
  },
  {
   "number": 53,
   "file": "FRAMEWORK.md",
   "current_text_lines": 1,
   "new_text_lines": 15,
   "occurrences": 1,
   "line": 394
  },
  {
   "number": 54,
   "file": "FRAMEWORK.md",
   "current_text_lines": 7,
   "new_text_lines": 16,
   "occurrences": 1,
   "line": 521
  },
  {
   "number": 55,
   "file": "FRAMEWORK.md",
   "current_text_lines": 1,
   "new_text_lines": 16,
   "occurrences": 1,
   "line": 545
  },
  {
   "number": 56,
   "file": "FRAMEWORK.md",
   "current_text_lines": 5,
   "new_text_lines": 18,
   "occurrences": 1,
   "line": 573
  },
  {
   "number": 57,
   "file": "cowork_derived_specification_l0_l1_2026_09_03.md",
   "current_text_lines": 1,
   "new_text_lines": 6,
   "occurrences": 1,
   "line": 1443
  },
  {
   "number": 58,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 3,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 506
  },
  {
   "number": 59,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 3,
   "new_text_lines": 3,
   "occurrences": 1,
   "line": 547
  },
  {
   "number": 60,
   "file": "cowork_derived_specification_l3_2026_11_08.md",
   "current_text_lines": 1,
   "new_text_lines": 17,
   "occurrences": 1,
   "line": 17
  }
 ],
 "checks": {
  "C1": true,
  "C2": true,
  "C3": true,
  "C4": true
 }
}
```

  `git hash-object` on the three files (exit 0): `c22cedeb255003a56794228cf54aa2ae33e4b8ea`,
  `5a7bf96e353597e182b6b495f744f2b5a0de3d4e`, `76460cca53ae30a5fa30d4499b51ead87147a0ee`, H4's expected blobs.
- **(c)** `changed_paths.py` (exit 0): 400 records. The tracked modifications are `FRAMEWORK.md`,
  `cowork_derived_specification_l0_l1_2026_09_03.md`, `cowork_derived_specification_l3_2026_11_08.md` and
  `tools/audit/claude_md_finer_archive.json`, which are exactly H4's files plus the set act 2 left. No path ending
  `.apply_edit_list.tmp` was listed.
- **The commit act 5 starts from:** `.git/refs/heads/master` read `3c98010ab990a68d1f61e41819dd9b1e162473db` (act 4's
  commit). `git rev-parse 3c98010a…:<path>` (exit 0 each) gave `9a78f4bd…`, `c13bf1df…` and `56918ce4…`, H4's start
  blobs. **The diff** was taken as one `git diff 3c98010ab990a68d1f61e41819dd9b1e162473db -- <the three H4 files>`
  (exit 0; declared: one command naming all three files, not one call per file) and read whole with the Read tool, in
  two pages. Under ruling "E" it is reported for the verifying sitting and was not compared with the header's lines.
  It shows replacements and insertions in the three files only. Its added and removed lines, per file:

```diff
diff --git a/FRAMEWORK.md b/FRAMEWORK.md
index c13bf1df63..5a7bf96e35 100644
--- a/FRAMEWORK.md
+++ b/FRAMEWORK.md
@@ -215,8 +215,21 @@ the key signature as a weak prior per C-2.
 
 Per harmonic span: the tonality; the chord as degree, quality, figure and applied target; the
 chord-tone assignment for every sounding note; and the rivals with their mass. Per phrase end: the
-cadence and its type. Over the whole: the phrase and section grouping, the chord symbols as a derived
-view, the figured bass, and the harmonic rhythm.
+cadence, with its type in each declared cadence vocabulary. Over the whole: the phrase and section
+grouping, the chord symbols as a derived view, the figured bass, the harmonic rhythm, the modal counts
+per key area, and the catalog matches.
+
+**★ AMENDED ON THE USER'S RULINGS OF 2026-11-03, 2026-11-06, 2026-11-07 AND 2026-11-29, WITH THE FORMER WORDING
+PRESERVED IN PLACE (#12.)** Ruling 2 of `records/cowork/rulings/cowork_rulings_2026_11_03_l3_cadence_type_sitting.md`,
+Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_06_l3_catalog_key_sitting.md`, Ruling 1 of
+`records/cowork/rulings/cowork_rulings_2026_11_07_l3_modal_counts_family_sitting.md` and Ruling 1 of
+`records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_surface_10_sitting.md`, with the wording ratified by
+Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_surface_11_part_2_sitting.md` (items 3
+and 7), written by the applier run on `records/cowork/edit_lists/edit_list_l3_act_second_2026_11_30.md`. **THE FORMER
+WORDING WAS:** *"Per harmonic span: the tonality; the chord as degree, quality, figure and applied target; the
+chord-tone assignment for every sounding note; and the rivals with their mass. Per phrase end: the cadence and its
+type. Over the whole: the phrase and section grouping, the chord symbols as a derived view, the figured bass, and the
+harmonic rhythm."* — the paragraph whole.
 
 ### 3.3 What it explicitly does not depend on
 
@@ -340,6 +353,8 @@ only for input this analysis does not take:**
     eligible note;
   - per slice, the **lowest sounding pitch** of its sounding set, published under that name (Ruling 2 of
     the 2026-10-08 structural-bass record);
+  - per slice, the **highest sounding pitch** of its sounding set, published under that name (Ruling 2 of
+    the 2026-11-03 cadence-features record);
   - a **restatement relation** over the notes (Ruling 1 of the 2026-11-03 thematic-parallelism record);
   - per slice, the **spelled intervals** above its lowest sounding pitch (Ruling 1 of the 2026-11-03
     figured-bass record);
@@ -378,6 +393,20 @@ the **notated boundary evidence** at it: bar line, fermata, rest, repeat sign, d
 cues**: a falling-fifth or rising-fourth bass motion, a leading-tone resolution, the sounding together of the
 fourth and seventh degrees of a candidate tonality in the approach."* — the list's five bullets, in order.
 
+**★ AMENDED ON THE USER'S RULINGS OF 2026-11-03 AND 2026-11-29, WITH THE FORMER WORDING PRESERVED IN PLACE (#12.)**
+Ruling 2 of `records/cowork/rulings/cowork_rulings_2026_11_03_l3_cadence_features_sitting.md`, with the wording
+ratified by Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_surface_11_part_2_sitting.md`
+(item 8), written by the applier run on `records/cowork/edit_lists/edit_list_l3_act_second_2026_11_30.md`. **THE FORMER
+WORDING WAS:** *"the ordered, covering, gapless and non-overlapping list of **slices** — the stretches between
+consecutive change points, where a change point is every onset **and every release** of an eligible note; per slice,
+the **lowest sounding pitch** of its sounding set, published under that name (Ruling 2 of the 2026-10-08
+structural-bass record); a **restatement relation** over the notes (Ruling 1 of the 2026-11-03 thematic-parallelism
+record); per slice, the **spelled intervals** above its lowest sounding pitch (Ruling 1 of the 2026-11-03 figured-bass
+record); per change point, its **metric strength class**; per change point, the **notated boundary evidence** at it:
+bar line, fermata, rest, repeat sign, double bar; the **local cadence cues**: a falling-fifth or rising-fourth bass
+motion, a leading-tone resolution, the sounding together of the fourth and seventh degrees of a candidate tonality in
+the approach."* — the list's seven bullets, in order.
+
 **Why a layer.** The alternative is a grid, and the ledger records what a grid does: a context window
 defined as a fixed number of beats does not respect harmonic or metrical boundaries, so evidence
 belonging to the next harmony is counted as evidence for the current one. [FACT — C37.] The change
@@ -490,12 +519,21 @@ mechanisms:**
 
 - **Question:** given a settled tonal reading, what else does a harmonic analysis of this music say?
 - **Consumes:** L2's published facts, plus L0's and L1's. **It may not consume anything L2 did not
-  publish, and it may not revise L2.**
-- **Publishes:** the **cadence** at each phrase end, with its type; the **phrase and section
+  publish, and it may not revise L2.** It also reads the **catalog of named progressions**, as fixed
+  reference knowledge L3 reads and not input about the piece, so §3.1's "And nothing else", which
+  concerns the notated record of the music under analysis, is not read against it (Ruling 1 of the
+  2026-11-06 catalog-key record).
+- **Publishes:** the **cadence** at each phrase end, with its type in each declared cadence vocabulary,
+  none principal (Ruling 2 of the 2026-11-03 cadence-type record); the **phrase and section
   grouping**; the **chord symbol** — root (spelled), with its pitch class, quality and bass note; the
   **figured bass**; the **harmonic rhythm**; the **form-function names** (Ruling 3 of the 2026-11-03
   sections record); the **key areas** (Ruling 1 of the 2026-11-03 key-areas record); the **pivot
-  label** (Ruling 1 of the 2026-11-03 pivot-label record).
+  label** (Ruling 1 of the 2026-11-03 pivot-label record); the **catalog matches** — which entries of
+  the catalog of named progressions fit which stretches of L2's decided chords (Ruling 1 of the
+  2026-11-06 catalog-key record); the **modal counts** per key area, with no mode label (Ruling 1 of
+  the 2026-11-07 modal-counts record, as Ruling 1 of surface 10 of the L3 ratification act widened it);
+  per slice, the **chord member of the lowest sounding note**, named apart from the chord symbol's bass
+  note (Ruling 1 of the 2026-11-08 bass-role record).
 
 **★ AMENDED 2026-11-28 ON THE USER'S RULINGS OF 2026-11-03, WITH THE FORMER WORDING PRESERVED IN PLACE
 (#12.)** Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_03_l3_chord_symbol_sitting.md`, Ruling 3 of
@@ -506,6 +544,21 @@ mechanisms:**
 *"**Publishes:** the **cadence** at each phrase end, with its type; the **phrase and section grouping**; the
 **chord symbol** — root pitch class, quality and bass note; the **figured bass**; the **harmonic rhythm**."*
 
+**★ AMENDED ON THE USER'S RULINGS OF 2026-11-03, 2026-11-06, 2026-11-07, 2026-11-08 AND 2026-11-29, WITH THE FORMER
+WORDING PRESERVED IN PLACE (#12.)** Ruling 2 of `records/cowork/rulings/cowork_rulings_2026_11_03_l3_cadence_type_sitting.md`,
+Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_06_l3_catalog_key_sitting.md`, Ruling 1 of
+`records/cowork/rulings/cowork_rulings_2026_11_07_l3_modal_counts_family_sitting.md` with Ruling 1 of
+`records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_surface_10_sitting.md`, and Ruling 1 of
+`records/cowork/rulings/cowork_rulings_2026_11_08_l3_bass_role_per_event_group_sitting.md`, with the wording ratified by
+Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_surface_11_part_2_sitting.md` (items 3
+to 6), written by the applier run on `records/cowork/edit_lists/edit_list_l3_act_second_2026_11_30.md`. **THE FORMER
+WORDING WAS:** *"**Consumes:** L2's published facts, plus L0's and L1's. **It may not consume anything L2 did not
+publish, and it may not revise L2.** **Publishes:** the **cadence** at each phrase end, with its type; the **phrase
+and section grouping**; the **chord symbol** — root (spelled), with its pitch class, quality and bass note; the
+**figured bass**; the **harmonic rhythm**; the **form-function names** (Ruling 3 of the 2026-11-03 sections record);
+the **key areas** (Ruling 1 of the 2026-11-03 key-areas record); the **pivot label** (Ruling 1 of the 2026-11-03
+pivot-label record)."* — the *Consumes* and *Publishes* lines, in order.
+
 **Why cadence type is here while the cadence cues are at L1.** A cadence type is a claim about what
 the decided chords do at a decided phrase end. One study takes the cadence category as already given
 from the harmony and studies what follows from it; two others take the cues and reach the authentic
@@ -518,10 +571,23 @@ for one fact and a second chance to disagree with it — which is exactly the in
 systems that predict the parts of a chord label independently (§9, DP-A).
 
 **Why the phrase reading is a decision here and its evidence is a fact at L1.** The notated phrase
-evidence — fermata, rest, repeat, double bar — is read at L1. Which of those are phrase ends, and how
-they group into sections, is decided here, because the decisive further evidence is cadential. Note
-that defining a phrase span by its cadence and then aligning cadences to that span is circular; the
-span's boundaries come from the notated cues, and the cadence is aligned to them.
+evidence — fermata, rest, repeat, double bar — is read at L1. Where phrases end, at a notated cue or not,
+and how they group into sections, is decided here, because the decisive further evidence is cadential.
+Note that defining a phrase span by its cadence and then aligning cadences to that span would be
+circular. It is not, because the cadential evidence weighed at a candidate position reads only L2's
+decided spans and never a phrase end (L3-S9 (ii)): the notated cues lead among the evidence, a boundary
+may fall where the page marks nothing, and the cadence is aligned to the boundaries so decided (Rulings
+1 and 2 of the 2026-11-02 phrase-ends record).
+
+**★ AMENDED ON THE USER'S RULINGS OF 2026-11-02 AND 2026-11-29, WITH THE FORMER WORDING PRESERVED IN PLACE (#12.)**
+Rulings 1 and 2 of `records/cowork/rulings/cowork_rulings_2026_11_02_l3_phrase_ends_sitting.md`, with the wording
+ratified by Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_surface_11_part_2_sitting.md`
+(item 2), written by the applier run on `records/cowork/edit_lists/edit_list_l3_act_second_2026_11_30.md`. **THE FORMER
+WORDING WAS:** *"**Why the phrase reading is a decision here and its evidence is a fact at L1.** The notated phrase
+evidence — fermata, rest, repeat, double bar — is read at L1. Which of those are phrase ends, and how they group into
+sections, is decided here, because the decisive further evidence is cadential. Note that defining a phrase span by its
+cadence and then aligning cadences to that span is circular; the span's boundaries come from the notated cues, and the
+cadence is aligned to them."* — the paragraph whole.
 
 ### The second axis — voice leading, and why it is an axis rather than a layer
 
diff --git a/cowork_derived_specification_l0_l1_2026_09_03.md b/cowork_derived_specification_l0_l1_2026_09_03.md
index 56918ce425..76460cca53 100644
--- a/cowork_derived_specification_l0_l1_2026_09_03.md
+++ b/cowork_derived_specification_l0_l1_2026_09_03.md
@@ -1441,6 +1441,11 @@ slice's lowest sounding pitch — so that a consumer can read the motion of the
   pitch. Not falsified by: the same set being published for two slices with different event sets.
 - *Reworded under Ruling 74 (§3cc): the anchor named as Ruling 42 (§3aw) reserves the word *bass* for
   L3; the derived wording stands at the derivation, S-49.*
+- *Amended by Ruling 1 of cowork_rulings_2026_11_03_l3_figured_bass_sitting.md (OQ-L3-7) — the spelled intervals
+  above the lowest sounding pitch per slice.* "L1 publishes, at every slice, the spelled intervals above its lowest
+  sounding pitch." Since that ruling, the interval content this statement publishes at Y and at Z is the semitone form
+  of the spelled intervals S-50 publishes for those two slices; both are L1's, one producer (D-100). S-49's statement,
+  Premise and Falsifier are unchanged.
 
 ### 3.7 Face (g) — the form of what is published, and the bar on deciding
 
diff --git a/cowork_derived_specification_l3_2026_11_08.md b/cowork_derived_specification_l3_2026_11_08.md
index 9a78f4bd15..c22cedeb25 100644
--- a/cowork_derived_specification_l3_2026_11_08.md
+++ b/cowork_derived_specification_l3_2026_11_08.md
@@ -15,6 +15,22 @@
 > questions of §4 stand with their ANSWERED marks where a ruling answered them (OQ-L3-2, OQ-L3-3, OQ-L3-4, OQ-L3-5, OQ-L3-6, OQ-L3-7, OQ-L3-8 and OQ-L3-10) and open
 > otherwise. Apart from the wordings marked *text ratified*, nothing in this file is ratified; the ratification act
 > over the file is the user's, on a decision surface over this text.
+>
+> **★ THE L3 RATIFICATION ACT, 2026-11-29, SURFACE BY SURFACE — added by the applier run on
+> `records/cowork/edit_lists/edit_list_l3_act_second_2026_11_30.md`.** This file's statements and sections have since
+> been through the L3 ratification act's eleven surfaces, set by
+> `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_granularity_sitting.md`: faces (a) to (h); the
+> statements added by the L3 family rulings, on surfaces 9 and 10; and §0, §1, §2, §4, §5 and the *Notes*, on surface 11,
+> in two parts. The records are `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_a_sitting.md` to
+> `…_face_h_sitting.md`, `…_surface_9_sitting.md` (no question was put on surface 9, and its record holds no new
+> ruling), `…_surface_10_sitting.md`, `…_surface_11_part_1_sitting.md` and `…_surface_11_part_2_sitting.md`. The
+> amendments and staleness fixes those records name are written in place by the applier runs on
+> `records/cowork/edit_lists/edit_list_l3_act_first_surface_9_2026_11_30.md` and on the list named above, each mark
+> naming the record that ordered it, every former wording kept (#12). **One sentence is held out:** L3-S30's Defense
+> sentence on `V6 V65` stays as written and unratified, and goes with audit finding 9 to the whole-architecture
+> coherence review (face (f) Ruling 1). The *Ruled* lines beside L3-S11 and L3-S13 that say those statements stand as
+> derived until ratified with them are discharged by face (b) Ruling 1. The sentences above that say nothing in this
+> file is ratified are kept as the record of the state before the act. (added; staleness fix, not shown, under the user's rule of 2026-09-22; records/cowork/edit_lists/edit_list_l3_act_second_2026_11_30.md, Edit 60)
 
 ---
 
@@ -35,7 +51,7 @@ tonality; *bar* is the metric unit; bare *score* is a musical score, and the num
 | **IC-L1** | The ratified L0/L1 specification, cut for this session (`the_l0_l1_specification_the_input_contract.md`). Its statements are cited **IC-L1 S-n**. Given. |
 | **IC-L2** | The ratified L2 specification, cut for this session (`the_l2_specification_the_input_contract.md`). Its statements are cited **L2-Sn**. Given. |
 | **Event, onset, release, change point, slice, sounding set** | As IC-L1 §0 defines them. A change point is an onset or release of an eligible event. A slice is the half-open stretch between consecutive change points. |
-| **Working span** | The stretch of music the caller asks the analysis to read (IC-L1 S-32; L2-S48). |
+| **Working span** | The stretch of music the caller asks the analysis to read (IC-L1 S-32; L2-S48). When L3 asks for more music, the layers beneath read and publish over an enlarged span; L3 reads that publication as evidence, and L3's working span stays the caller's, the only span L3 publishes over (L3-S40). (added; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_h_sitting.md, Ruling 1; staleness fix shown, ratification_surfaces/cowork_l3_ratification_surface_11_closing_part_1_2026_11_29.md §3.3, recorded at records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_surface_11_part_1_sitting.md, Ruling 1 item 3) |
 | **Harmonic span** (or *span*) | One stretch of L2's segmentation, carrying one tonality and one chord (charter; IC-L2 §0). |
 | **Chord, as L2 decides it** | Four fields (IC-L2 §0): **degree** (with alteration), **quality**, **figure** (which chord member is in the bass, together with the seventh or other added members), **applied target** (a chain, possibly empty). |
 | **Structural bass** | The chord member L2's figure names as the bass of a span. By L2-S28 it is not necessarily the lowest pitch sounding at any slice of the span. |
@@ -50,8 +66,8 @@ tonality; *bar* is the metric unit; bare *score* is a musical score, and the num
 | **Phrase end** | The last moment of a phrase as L3 decides it, given as a position in the record (a change point or span edge). |
 | **Cadential arrival** | The position at which the final harmony of a cadential progression begins. It lies at or before the phrase end it closes, and need not coincide with it (L3-S10). |
 | **Elided phrase boundary** | A position that is both the cadential arrival closing one phrase and the beginning of the next phrase. |
-| **Section** | A group of consecutive phrases that L3 publishes as a unit of the grouping. Sections may nest. |
-| **Figured bass** | In this file: the thoroughbass figures (the intervals above a bass, with accidentals, and with suspension and resolution figures) describing the harmony L2 decided, published by L3. It is distinct from the **composer's figures**, the figures the notation itself carries. IC-L1 S-8 makes those annotation. |
+| **Section** | A run of consecutive units of the phrase reading (phrases, and the stretches between them, L3-S12) that L3 publishes as a unit of the grouping. Sections nest as L3-S22 states. (was: "A group of consecutive phrases that L3 publishes as a unit of the grouping. Sections may nest."; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_d_sitting.md, Ruling 3; staleness fix shown, ratification_surfaces/cowork_l3_ratification_surface_11_closing_part_1_2026_11_29.md §3.1, recorded at records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_surface_11_part_1_sitting.md, Ruling 1 item 1) |
+| **Figured bass** | In this file: the thoroughbass figures (the intervals above a bass, with accidentals, and with suspension and resolution figures) published by L3 in two forms: the span figure, describing the harmony L2 decided (L3-S25), and the figure at the continuo grain, giving what sounds above each bass note (L3-S28). (was: "describing the harmony L2 decided, published by L3"; records/cowork/rulings/cowork_rulings_2026_11_03_l3_figured_bass_sitting.md, Ruling 1; staleness fix shown, ratification_surfaces/cowork_l3_ratification_surface_11_closing_part_1_2026_11_29.md §3.2, recorded at records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_surface_11_part_1_sitting.md, Ruling 1 item 2) It is distinct from the **composer's figures**, the figures the notation itself carries. IC-L1 S-8 makes those annotation. |
 | **Harmonic rhythm** | The pattern in time of the changes of harmony. Its published form is L3-S30. |
 | **Exemplar 1, 2, 3** | The staged files of the brief §3.2. Exemplar 1 is `K545-1.mscx` with its inline analysis. Exemplar 2 is `analysis_DT.txt`, a second analysis of the same movement. Exemplar 3 is `op01n08a.mscx` with its inline analysis and its notated figures. They are **met as cases and never counted**. |
 | **FACT / THEORY / CONJECTURE / RULED** | **This session fetched no paper.** Every FACT from the literature is therefore a *relayed* FACT: stated in pack member 08's extract, which records that it was read at the object. It is labelled **FACT (relayed, 08)**. A FACT read at a staged file is labelled **FACT at the file**. **THEORY** is established published theory, and none of its sources was fetched this session, which each THEORY label says. **CONJECTURE** is this session's own reasoning. **RULED** is a claim fixed by the charter or by one of the two input-contract files, cited by its identifier. |
@@ -86,14 +102,16 @@ and L2 publish, in what form does it publish each fact and its uncertainty, and
 
 **Finding on the decomposition.** Faces (a) to (h) work as a checklist, and every face receives
 statements in §3. Five things the faces leave out, or split in a way that hides something, are
-recorded here and repeated in §7.
+recorded here; the derivation's §7 repeats them, with three more (§5 below). (was: "recorded here and repeated in §7."; staleness fix shown, ratification_surfaces/cowork_l3_ratification_surface_11_closing_part_1_2026_11_29.md §3.6, recorded at records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_surface_11_part_1_sitting.md, Ruling 1 item 6)
 
 1. **L3 holds two kinds of fact, and the faces mix them.** The chord symbol, the figured bass and the
    harmonic rhythm (faces (a), (e), (f)) are *views*: deterministic functions of L2's decided facts and
    of L0 and L1 facts. The phrase ends and the section grouping (faces (b), (d)) are *decisions* that L3
    makes among rivals. The cadence type (face (c)) is a view of L2's chords, read at a position that an
-   L3 decision fixes. Face (g) therefore splits in two: a view inherits all its uncertainty from L2
-   (L3-S34), and a decision adds uncertainty of its own (L3-S35).
+   L3 decision fixes. Face (g) therefore splits in three: a view inherits all its uncertainty from L2
+   (L3-S34); a view read at a position an L3 decision fixes also carries that decision's uncertainty,
+   its mass composed with L3's phrase readings (L3-S34, as face (g) Ruling 1 of the L3 ratification act
+   amended it); and a decision adds uncertainty of its own (L3-S35). (was: "Face (g) therefore splits in two: a view inherits all its uncertainty from L2 (L3-S34), and a decision adds uncertainty of its own (L3-S35)."; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_g_sitting.md, Ruling 1; staleness fix shown, ratification_surfaces/cowork_l3_ratification_surface_11_closing_part_1_2026_11_29.md §3.4, recorded at records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_surface_11_part_1_sitting.md, Ruling 1 item 4)
 2. **A phrase end and a cadential arrival are two positions, not one.** Face (b) asks where a phrase
    ends and face (c) asks for the cadence. The charter's alignment rule couples the two. Exemplar 1
    places a cadence label at one chord and the phrase-end sign at a later one (bars 11 and 12, and
@@ -103,8 +121,9 @@ recorded here and repeated in §7.
    Face (c) asks *which cadence types are read* as though one answer existed. The published traditions
    differ on whether an inverted-dominant close, a plagal close and a deceptive close are cadences at
    all. This is written at L3-S17 and OQ-L3-2.
-4. **The charter's boundary table has no L0 → L3 row**, although L3's consume line names L0. L3-S37
-   reads the consume line as governing.
+4. **The charter's boundary table had no L0 → L3 row**, although L3's consume line names L0. The row is
+   in the table since 2026-11-28 (boundaries Ruling 1), and the consume line remains the governing text
+   (L3-S37). (was: "**The charter's boundary table has no L0 → L3 row**, although L3's consume line names L0. L3-S37 reads the consume line as governing."; records/cowork/rulings/cowork_rulings_2026_11_03_l3_boundaries_sitting.md, Ruling 1; staleness fix shown, ratification_surfaces/cowork_l3_ratification_surface_11_closing_part_1_2026_11_29.md §3.5, recorded at records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_surface_11_part_1_sitting.md, Ruling 1 item 5)
 5. **Harmonic rhythm risks being a second home for L2's segmentation.** The faces do not say what
    harmonic rhythm adds beyond the span list. L3-S30 answers that, so the segmentation is not published
    twice.
@@ -276,11 +295,12 @@ expresses neither. Both stay on L2's chord, which the chord symbol stands beside
   receives a root; if any elaboration's pitch changes a chord symbol with L2's chord fields held fixed;
   or if a silent span carries a root. **Not falsified by:** a display layer showing its own respelling.
 
-**L3-S6. Chord-symbol rivals are read off L2's rivals, one for each published L2 span-rival, rival
-object and whole reading. L2 rivals that give the same chord symbol over the same stretch (same start,
-same end) are merged into one chord-symbol rival, whose mass is the sum of theirs and which references
-each of them. The principal chord symbol of a stretch is always the one read off L2's principal
-reading, even where a merged rival carries more mass.**
+**L3-S6. Chord-symbol rivals are read off L2's span-rivals, one for each published span-rival. Span-rivals
+that give the same chord symbol over the same stretch (same start, same end) are merged into one
+chord-symbol rival, whose mass is the sum of their marginals (L3-S34) and which references each of them.
+Each chord-symbol rival also references the L2 rival objects and whole readings that contain it, as
+explanation; their mass is not added again. The principal chord symbol of a stretch is always the one
+read off L2's principal reading, even where a merged rival carries more mass.** (was: "Chord-symbol rivals are read off L2's rivals, one for each published L2 span-rival, rival object and whole reading. L2 rivals that give the same chord symbol over the same stretch (same start, same end) are merged into one chord-symbol rival, whose mass is the sum of theirs and which references each of them."; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_a_sitting.md, Ruling 2)
 - *Defense.* The chord symbol forgets the tonality and the applied target (L3-S5 (iv)). Readings that
   differ only there therefore share one symbol. Relative major and minor name the same collection, so
   the chord read under one is the chord read under the other [FACT — ledger C11]. Exemplar 2 bar 41
@@ -307,8 +327,10 @@ reading, even where a merged rival carries more mass.**
 - *Falsifier.* CODE. **Observable:** chord-symbol rivals over a pivot span and over a span with
   tonicisation-against-modulation rivals. **Decision rule:** falsified if two rivals with identical
   stretch and identical symbol are published separately; if a merged rival's mass differs from the sum
-  of the L2 masses it references; or if the principal chord symbol differs from the one read off L2's
-  principal reading. **Not falsified by:** a merged rival's mass exceeding the principal symbol's mass.
+  of the marginals of the span-rivals it merges, or if the mass of a rival object or whole reading is
+  added to a marginal that already contains it; or if the principal chord symbol differs from the one
+  read off L2's principal reading. **Not falsified by:** a merged rival's mass exceeding the principal
+  symbol's mass. (was: "if a merged rival's mass differs from the sum of the L2 masses it references"; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_a_sitting.md, Ruling 2)
 - *Recorded (records/cowork/rulings/cowork_rulings_2026_11_03_l3_chord_symbol_sitting.md, §2 (i)).* Stands as derived — recorded by the record as this side's derivation, not ruled; challengeable.
   > L3-S6's merging rule stands as derived; DP-N is not decided here.
 
@@ -368,8 +390,9 @@ absent phrase end.**
   cannot be restricted to L2's harmonic boundaries either.
 - *Source class.* Given — charter (it is decided here, with mass) and IC-L1 (absent is not absent).
   Derived (the candidate set).
-- *Status.* Settled, with one charter question open: how the charter's *"the span's boundaries come
-  from the notated cues"* reads at an elision with no cue (OQ-L3-3 ★).
+- *Status.* Settled. OQ-L3-3 is answered: a phrase end may fall at a cadence with no notated cue
+  (phrase-ends record, Ruling 2). That ruling also orders the charter sentence quoted in the former
+  wording to be reworded; the rewording is the charter's own act. (was: "Settled, with one charter question open: how the charter's *"the span's boundaries come from the notated cues"* reads at an elision with no cue (OQ-L3-3 ★)."; records/cowork/rulings/cowork_rulings_2026_11_02_l3_phrase_ends_sitting.md, Ruling 2; staleness fix shown, ratification_surfaces/cowork_l3_ratification_face_b_surface_2026_11_29.md §5, recorded at records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_b_sitting.md §2 item 1)
 - *Premise.* The evidence of L3-S9 separates phrase ends from other positions well enough for a fitted
   model to rank them. **False-negative path:** a phrase end with no notated cue and no cadential
   evidence (an open, non-cadential phrase ending). It gets low mass and appears only as a rival.
@@ -385,7 +408,7 @@ absent phrase end.**
   > - **D-481**, at its L3 home: no marker is a phrase end unconditionally.
   > - **D-477** survives only in the narrower reading, as a rule on the cue evidence computed from the written page, and not on the L3 decision, which uses cadential evidence (L3-S9 (ii)) [this side's reading, put to the user on the surface].
 
-**L3-S9. The evidence bearing on a phrase end at a candidate position p falls into four families.**
+**L3-S9. The evidence bearing on a phrase end at a candidate position p falls into five families.** (was: "four families"; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_b_sitting.md, Ruling 2)
 (i) **L1's notated evidence at and near p:** the boundary flags with their scope (FERMATA,
 REST-BEGINS by voice, ALL-SILENT, REPEAT, BAR-LINE with its type, TIME-SIGNATURE-CHANGE,
 KEY-SIGNATURE-CHANGE, BREATH-MARK, CAESURA, TEMPO-CHANGE); the positioned marks list, including section
@@ -395,7 +418,7 @@ strength class. (ii) **Cadential-progression evidence read off each L2 reading:*
 spans ending at or just before p form a cadential progression in their tonality, as L3-S16 describes
 it. It is computed with no phrase end as input. (iii) **A phrase-length term** on the distance in bars
 from the preceding phrase end. (iv) **Slurs and dynamics from L0**, which enter only if a held-out
-measurement repays them. Each family enters as fitted terms, and none is a rule.
+measurement repays them. (v) **Two further terms read off published facts:** the restatement relation L1 publishes over the notes (thematic-parallelism record, Ruling 1), and the acceleration of harmonic rhythm before p, read from L2's published boundaries, which enters only if a held-out measurement repays it (phrase-units record, Ruling 2 item d). (added; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_b_sitting.md, Ruling 2) Each family enters as fitted terms, and none is a rule.
 - *Defense.* (i) is L1's published list [RULED — IC-L1 S-39, S-41, S-50, beside S-39 Rulings 48, 49,
   50, 61]. The charter routes *"Notated phrase evidence"* from L1 to L3 [RULED — charter, contract
   table]. The fermata delineates the phrase and not necessarily the exact arrival [FACT (relayed, 08)
@@ -418,19 +441,19 @@ measurement repays them. Each family enters as fitted terms, and none is a rule.
   term and not a rule, by the same argument L2-S7 makes for harmonic rhythm [RULED — L2-S7, charter's
   "a hard constraint lets one wrong answer delete the other question's right one"]. (iv) IC-L1 admits
   neither a dynamic nor a slur as boundary evidence at L1, and leaves *"if measured to help"* to the
-  consumer's measurement [RULED — IC-L1 beside S-39, Ruling 50]. L0 supplies both [RULED — IC-L1 S-7].
+  consumer's measurement [RULED — IC-L1 beside S-39, Ruling 50]. L0 supplies both [RULED — IC-L1 S-7]. (v) is the two rulings named. (added; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_b_sitting.md, Ruling 2)
 - *Source class.* Given — IC-L1 (what (i) contains) and charter ((ii) as cadential). Derived (the
   four families, non-circularity, (iii)). *Measured* (every weight; whether (iv) enters), UNESTABLISHED.
 - *Status.* Settled in shape. **Open** on values (OQ-L3-11).
-- *Premise.* The four families carry most of what separates phrase ends. **False-negative path:**
+- *Premise.* The five families carry most of what separates phrase ends. (was: "four families"; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_b_sitting.md, Ruling 2) **False-negative path:**
   thematic parallelism, a grouping cue of its own [THEORY — Lerdahl & Jackendoff's parallelism rule; no
   source fetched], whose published computational form lacks a clear definition of similarity [FACT
   (relayed, 08) — Hamanaka et al. 2013, p. 210]. L1 publishes it as a restatement relation over the notes, which the phrase-end evidence may read (OQ-L3-5
   ANSWERED — thematic-parallelism record, Ruling 1). (was: "No layer beneath publishes it (OQ-L3-5)."; records/cowork/rulings/cowork_rulings_2026_11_03_l3_thematic_parallelism_sitting.md, Ruling 1; staleness fix shown, ratification_surfaces/cowork_l3_application_release_edit_order_2026_11_14.md)
 - *Falsifier.* CODE. **Observable:** the inputs of the phrase model's terms. **Decision rule:**
   falsified if any term reads a quantity not published by L0, L1 or L2; if the cadential-progression
-  term at p reads a phrase end; or if a slur or dynamic enters a fitted term before a held-out
-  measurement admits it. **Not falsified by:** a fitted weight near zero on any family.
+  term at p reads a phrase end; or if a slur, a dynamic or the harmonic-rhythm term enters a fitted term
+  before a held-out measurement admits it. **Not falsified by:** a fitted weight near zero on any family. (was: "if a slur or dynamic enters a fitted term before a held-out measurement admits it"; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_b_sitting.md, Ruling 2)
 - *Beside L3-S9 (records/cowork/rulings/cowork_rulings_2026_11_02_l3_phrase_units_sitting.md, Ruling 2).*
   > **c.** Rows 36.74 (i) and 36.146 — the phrase-length term (L3-S9 family (iii)) is in the model from the start as a fitted weight; the old text's own words *"they raise accuracy"* are the reason to suspect a gain (the 2026-10-07 ruling); its costs answered by L3-S14 and #20 and, on this side's reading, by Ruling 1's whole-span decision. Metric parallelism goes with item k. Algorithm: changes against the old documents, which deferred it.
 - *Beside L3-S9 (records/cowork/rulings/cowork_rulings_2026_11_02_l3_phrase_units_sitting.md, Ruling 2).*
@@ -440,7 +463,7 @@ measurement repays them. Each family enters as fitted terms, and none is a rule.
 - *Beside L3-S9 (records/cowork/rulings/cowork_rulings_2026_11_02_l3_phrase_units_sitting.md, Ruling 2).*
   > **h.** Rows 8.45 (ii), 57.259 — the notated evidence and its scope stay at L1 (relayed through L3-S9 (i)); L3 does not copy them onto its units (#6); on this side's reading D-485 loses its subject at L3 under Ruling 1. Documentation only.
 - *Beside L3-S9 (records/cowork/rulings/cowork_rulings_2026_11_03_l3_thematic_parallelism_sitting.md, Ruling 1).*
-  > L3-S9's phrase-end evidence (premise at lines 394–397) may read it
+  > L3-S9's phrase-end evidence (premise at lines 394–397) may read it *[lines of the derivation; in this file, L3-S9's premise]* (added; staleness fix shown, ratification_surfaces/cowork_l3_ratification_face_b_surface_2026_11_29.md §5, recorded at records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_b_sitting.md §2 item 2)
 
 **L3-S10. A phrase end and its cadential arrival are published as two positions. The phrase end is the
 last moment of the phrase as L3 decides it. The cadential arrival is the start of the L2 harmonic span
@@ -498,7 +521,7 @@ that position.**
   if the arrival span is owned by both units or by neither, or if the closing phrase loses its cadence.
   **Not falsified by:** a rival reading the position as an ordinary phrase end with no elision.
 - *Ruled (records/cowork/rulings/cowork_rulings_2026_11_02_l3_phrase_units_sitting.md, Ruling 2).* Stands as derived.
-  > L3-S11 and L3-S13 have no DIFFERS rows and stand as derived until ratified with their statements.
+  > L3-S11 and L3-S13 have no DIFFERS rows and stand as derived until ratified with their statements. *Discharged by records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_b_sitting.md, Ruling 1.*
 
 **L3-S12. The phrase reading tiles the working span. Its units are phrases and the stretches that lie
 between phrases (a post-cadential codetta, an introduction before the first phrase). Each unit carries
@@ -539,7 +562,7 @@ from L2's rivals and L3's own model as L3-S35 states.**
   readings differing only in one phrase end's position cannot both appear. **Not falsified by:** a
   rival below a declared cut-off being withheld with its mass published.
 - *Ruled (records/cowork/rulings/cowork_rulings_2026_11_02_l3_phrase_units_sitting.md, Ruling 2).* Stands as derived.
-  > L3-S11 and L3-S13 have no DIFFERS rows and stand as derived until ratified with their statements.
+  > L3-S11 and L3-S13 have no DIFFERS rows and stand as derived until ratified with their statements. *Discharged by records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_b_sitting.md, Ruling 1.*
 
 **L3-S14. Every weight of the phrase model is fitted from annotated phrase boundaries, held out by
 piece, with its capacity declared before the fit, on licence-clear music only. No value is given here.**
@@ -618,8 +641,8 @@ status.**
 (1) the arrival position (L3-S10) and its metric strength class (IC-L1 S-35); (2) the chords of the
 progression's last spans, normally the final, the penultimate and, where present, the pre-dominant
 span, each with L2's four fields, in the arrival span's tonality, with the chord symbols of L3-S1;
-(3) the relation of the arrival's tonality to the tonality before the phrase (the same, or a change, by
-degree); (4) the suspensions and appoggiaturas sounding at the arrival or on the penultimate chord, as
+(3a) the relation of the arrival's tonality to the tonality of the phrase's first span; (3b) its relation to the
+tonality of the last span before the phrase (each the same, or a change, by degree) (was: "(3) the relation of the arrival's tonality to the tonality before the phrase (the same, or a change, by degree)"; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_c_sitting.md, Ruling 2); (4) the suspensions and appoggiaturas sounding at the arrival or on the penultimate chord, as
 L2 assigns them (a 4–3 over the dominant, for example); (5) whether the phrase end is elided (L3-S11);
 (6) **the scale degree of the highest sounding pitch at the arrival, read off the highest sounding pitch per slice that L1 publishes (OQ-L3-4 ANSWERED — cadence-features
 record, Ruling 2).** (was: "which carries a named reason ("not computable: no layer beneath publishes it") until OQ-L3-4 is ruled."; records/cowork/rulings/cowork_rulings_2026_11_03_l3_cadence_features_sitting.md, Ruling 2; staleness fix shown, ratification_surfaces/cowork_l3_application_release_edit_order_2026_11_14.md)
@@ -656,12 +679,12 @@ record, Ruling 2).** (was: "which carries a named reason ("not computable: no la
   > **The D-599 test of the six 2026-11-02 rulings, for L3-S16 (entry 484 §2 item 2), recorded as derivation, ratified with Ruling 1:** feature (1) is at a phrase end L3 has decided (phrase-ends Ruling 1; cadence-placement Ruling 1); feature (5) rests on the same decided end; feature (2) reads L2's decided chords (cadence-placement Ruling 2 item a); a cadence at a rival phrase reading's end is published as cadence-placement Ruling 1 says; nothing in the six touches feature (4). Documentation only.
 - *Beside L3-S16 (records/cowork/rulings/cowork_rulings_2026_11_03_l3_cadence_features_sitting.md, Ruling 1).*
   > **Carried, UNSETTLED (not decided by this ruling):**
-  > - Feature (3)'s wording: "the tonality before the phrase" may mean the end of the preceding unit (now possibly a codetta or introduction, phrase-units Ruling 1) or the phrase's own opening, which can differ (phrase-units Ruling 2 item g). For the application act to bring back to the user.
-  > - Whether a cadence's chords also carry L2's rival chord readings; L3-S16 says *"with L2's four fields"* and no ruling read settles principal-only.
+  > - Feature (3)'s wording: "the tonality before the phrase" may mean the end of the preceding unit (now possibly a codetta or introduction, phrase-units Ruling 1) or the phrase's own opening, which can differ (phrase-units Ruling 2 item g). For the application act to bring back to the user. *Answered by records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_c_sitting.md, Ruling 2.*
+  > - Whether a cadence's chords also carry L2's rival chord readings; L3-S16 says *"with L2's four fields"* and no ruling read settles principal-only. *Answered by L3-S19: each cadence carries the chords of the L2 reading it is read off, L2's rival chords appearing in the rival cadences (records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_c_sitting.md, Ruling 1).*
   > - Whether `FRAMEWORK.md`'s charter is later than D-336's dates (2026-06-26; 2026-08-02) and D-584's (2026-06-26; 2026-08-04).
 
 **L3-S17. The cadence type is a view of the defining features under a declared vocabulary. No cadence vocabulary is principal at L3 (OQ-L3-2 ANSWERED — cadence-type record,
-Ruling 2).** (was: "Which vocabulary is principal is not decided here (OQ-L3-2 ★)."; records/cowork/rulings/cowork_rulings_2026_11_03_l3_cadence_type_sitting.md, Ruling 2; staleness fix shown, records/cowork/rulings/cowork_rulings_2026_11_14_l3_application_release_statement_texts_third_sitting.md) **Every type of the declared vocabularies is a
+Ruling 2).** (was: "Which vocabulary is principal is not decided here (OQ-L3-2 ★)."; records/cowork/rulings/cowork_rulings_2026_11_03_l3_cadence_type_sitting.md, Ruling 2; staleness fix shown, records/cowork/rulings/cowork_rulings_2026_11_14_l3_application_release_statement_texts_third_sitting.md) **View (i) is named for its criterion, the bass-derived inversion. Where a vocabulary's own definition of perfect and imperfect needs the melody, view (i) publishes what the bass-derived inversion establishes (for example, a root-position authentic progression) and gives that vocabulary's perfect/imperfect subtype as *type not computable*, with the reason that view (i) does not read the highest sounding pitch. It never publishes it as that vocabulary's perfect or imperfect type.** (added; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_c_sitting.md, Ruling 4) **Every type of the declared vocabularies is a
 deterministic function of L3-S16's features, and a type that cannot be computed carries a named reason.
 The cases where the traditions disagree are named, not settled.**
 - *Defense.* The traditions differ on what is a cadence at all. A published chorale study uses perfect
@@ -726,8 +749,11 @@ which feature is missing.**
 **L3-S19. The principal cadence is read off L2's principal reading at L3's principal phrase end.
 Rival cadences are read off L2's rivals at that phrase end, and off L3's rival phrase ends. Because a
 cadence reads several spans together, its mass is computed from L2's rival objects and ranked whole
-readings, never by multiplying per-span marginals. The mass L2 does not publish is carried as
-unaccounted.**
+readings, never by multiplying per-span marginals, and is composed with L3's phrase readings as L3-S35
+composes them. The mass is that of a cadence with these features occurring at this position: it includes
+the doubt over whether a phrase ends there, and is not the mass of its type given that a phrase ends there
+(cadence-mass record, Ruling 1). The mass L2 does not publish is carried as
+unaccounted.** (was: "Because a cadence reads several spans together, its mass is computed from L2's rival objects and ranked whole readings, never by multiplying per-span marginals."; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_c_sitting.md, Ruling 3)
 - *Defense.* The bar on revision fixes the principal [RULED — charter, contract table, L3 → L2].
   Multiplying per-span marginals gives mass to *"mixtures no analyst writes, the 'incoherent composite'"*
   [RULED — L2-S41, citing charter DP-A]. A type reads at least two spans (L3-S16 (2)), so its mass is a
@@ -748,8 +774,9 @@ unaccounted.**
 - *Falsifier.* CODE. **Observable:** cadence rivals and masses over a passage with a multi-span L2
   rival. **Decision rule:** falsified if a cadence's mass equals the product of its spans' marginals
   where a covering rival object exists; if the principal cadence differs from the one read off L2's
-  principal reading at L3's principal phrase end; or if unaccounted mass is not published. **Not
-  falsified by:** a rival cadence carrying more mass than the principal.
+  principal reading at L3's principal phrase end; or if unaccounted mass is not published; or if a
+  cadence's mass is computed as though its phrase end were certain where L3 publishes a phrase reading
+  that does not end there. **Not falsified by:** a rival cadence carrying more mass than the principal. (was: "or if unaccounted mass is not published."; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_c_sitting.md, Ruling 3)
 - *Ruled (records/cowork/rulings/cowork_rulings_2026_11_03_l3_cadence_mass_sitting.md, Ruling 1).* Stands as derived.
   > **Algorithmic (decided against the older documents):** a cadence's mass comes only from the doubt already carried — L2's rival objects and ranked whole readings, and L3's rival phrase ends — never from a product of per-span marginals; mass L2 does not publish is carried as unaccounted. **No cadence type carries a fixed, by-rule lowering of its confidence, and the top note does not nudge the mass.**
 - *Beside L3-S19 (records/cowork/rulings/cowork_rulings_2026_11_03_l3_cadence_mass_sitting.md, Ruling 1).*
@@ -805,9 +832,11 @@ established.**
 ### 3d. Face (d) — the grouping of phrases into sections
 
 **L3-S22. The section grouping is an L3 decision. It is a nested grouping over the units of the phrase
-reading: each section is a run of consecutive units, sections at one level tile the level above, and
-the top level covers the working span. A section boundary is always a boundary of the phrase reading.
-The grouping is published with rivals and their mass, composed as L3-S35 states.**
+reading: each section is a run of consecutive units; a section either contains no smaller section or is
+tiled by two or more sections lying directly inside it, so that one branch of the nesting may go deeper
+than another; the top level covers the working span; and no two sections of one reading have the same
+extent. A section boundary is always a boundary of the phrase reading. The grouping is published with
+rivals and their mass, composed as L3-S35 states.** (was: "It is a nested grouping over the units of the phrase reading: each section is a run of consecutive units, sections at one level tile the level above, and the top level covers the working span."; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_d_sitting.md, Ruling 3)
 - *Defense.* The charter: *"how they group into sections, is decided here"* [RULED — charter, L3].
   Exemplar 2's `Form:` labels nest. *Exposition* opens at bar 1 and *second theme* at bar 14 inside it,
   *development* at bar 29, *recapitulation* at bar 42, and *second theme* again at bar 59 inside it
@@ -817,7 +846,9 @@ The grouping is published with rivals and their mass, composed as L3-S35 states.
   the grouping is built from. That is a sign that the phrase reading or the section reading is wrong,
   so both are read as one consistent object [CONJECTURE]. A published thesis distinguishes
   phrase-structure segmentation from global segmentation into sections, as two tasks [FACT (relayed,
-  08) — Lazzari 2023, §6.1.1].
+  08) — Lazzari 2023, §6.1.1]. A section with its parent's extent adds no boundary. None of L3-S23's
+  evidence can tell the two descriptions apart, and L3-S24's premise bars the names from doing so, so
+  counting both would spread L3-S35's mass over descriptions of one division. (added; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_d_sitting.md, Ruling 3)
 - *Source class.* Given — charter (decided here). Derived (the nesting, the coincidence with phrase
   boundaries).
 - *Status.* Settled in form.
@@ -827,17 +858,20 @@ The grouping is published with rivals and their mass, composed as L3-S35 states.
   boundary too, with the arrival span owned by the section it opens.
 - *Falsifier.* CODE. **Observable:** the published sections and phrase units. **Decision rule:**
   falsified if a section boundary falls inside a phrase unit, if sections at one level overlap, or if
-  the top level leaves part of the working span uncovered. **Not falsified by:** a one-section reading.
+  the top level leaves part of the working span uncovered; falsified if two sections of one reading have
+  the same extent, or if the sections lying directly inside a section do not tile it. **Not falsified
+  by:** branches of different depth; a one-section reading. (was: "uncovered. **Not falsified by:** a one-section reading."; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_d_sitting.md, Ruling 3)
 - *Beside L3-S22 (records/cowork/rulings/cowork_rulings_2026_11_03_l3_sections_sitting.md, Ruling 1).*
   > **As ratified:** (1) sections are decided at L3, as the charter says; on this point the charter overtakes D-454 and D-456 [a derivation on the shape the phrase-ends record used — *"overtaken by the charter … a consequence recorded under D-599"* — not a ruling written about these two decisions before today]; (2) a section boundary is always a phrase boundary, phrases and sections read as one consistent grouping (L3-S22; the derivation's §7 point 6; rows 57.352 and 19.39(iii) agree); (3) the evidence for a section boundary is L3-S23's four families, each a weighed term, and no single item forces or forbids a section boundary — the phrase-ends Rulings 1 and 2 extended from phrases to sections, this side's reading, now ratified; (4) family (iv) reads the restatement relation L1 publishes, its weight measured, UNESTABLISHED until then. **Whether sections may contain sections is NOT part of this ruling** (Decision 1).
-- *Ruled (records/cowork/rulings/cowork_rulings_2026_11_03_l3_sections_sitting.md, Ruling 2).* Stands as derived.
+- *Ruled (records/cowork/rulings/cowork_rulings_2026_11_03_l3_sections_sitting.md, Ruling 2).* Stands as derived. *Amended by records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_d_sitting.md, Ruling 3.*
   > sections may contain sections to any depth, each level tiling the level above, the top level covering the working span; a one-level reading stays reachable; how many levels a passage has is left to the evidence and the measured weights, UNESTABLISHED until measured.
 
 **L3-S23. The evidence bearing on a section boundary falls into four families, each entering as fitted
 terms.** (i) **Notated section evidence** from L1: REPEAT flags and the junction adjacencies, final and
 double bar lines, key- and time-signature changes, tempo changes, and section labels or rehearsal
 letters in the marks list. (ii) **Cadential evidence** from L3's own cadences: the type of the cadence
-closing the preceding phrase and its tonality relation (L3-S16 (3)). (iii) **Tonal evidence** from L2:
+closing the preceding phrase under each declared vocabulary, in view (i), and in view (ii) only once a
+measurement establishes it; and that cadence's two tonality relations (L3-S16 (3a) and (3b)). (was: "(ii) **Cadential evidence** from L3's own cadences: the type of the cadence closing the preceding phrase and its tonality relation (L3-S16 (3))."; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_d_sitting.md, Ruling 2) (iii) **Tonal evidence** from L2:
 where the tonality changes and how far, across the candidate boundary. (iv) **Thematic return**, the
 restatement of earlier material. It reads the restatement relation L1 publishes (OQ-L3-5 ANSWERED — thematic-parallelism record, Ruling 1), its
 weight measured, UNESTABLISHED until then (sections record, Ruling 1 item (4)). (was: "No layer beneath publishes it, and it is written as OQ-L3-5 and not filled."; records/cowork/rulings/cowork_rulings_2026_11_03_l3_thematic_parallelism_sitting.md, Ruling 1; records/cowork/rulings/cowork_rulings_2026_11_03_l3_sections_sitting.md, Ruling 1; text ratified, records/cowork/rulings/cowork_rulings_2026_11_14_l3_application_release_statement_texts_fourth_sitting.md, Ruling 15)
@@ -867,7 +901,7 @@ weight measured, UNESTABLISHED until then (sections record, Ruling 1 item (4)).
   reads a quantity no layer beneath or L3 itself publishes, in particular a melodic-repetition relation
   computed at L3. **Not falsified by:** weights near zero.
 - *Beside L3-S23 (records/cowork/rulings/cowork_rulings_2026_11_03_l3_thematic_parallelism_sitting.md, Ruling 1).*
-  > L3-S23's family (iv), *thematic return*, changes from *"not filled"* to reading the published relation; L3-S9's phrase-end evidence (premise at lines 394–397) may read it; L3-S42's premise (lines 1186–1188) is answered — the relation is published by L1, not the axis. The weights stay measured and UNESTABLISHED (OQ-L3-11). L3's bar on computing the relation itself stands as written.
+  > L3-S23's family (iv), *thematic return*, changes from *"not filled"* to reading the published relation; L3-S9's phrase-end evidence (premise at lines 394–397) may read it; L3-S42's premise (lines 1186–1188) is answered — the relation is published by L1, not the axis. The weights stay measured and UNESTABLISHED (OQ-L3-11). L3's bar on computing the relation itself stands as written. *[lines of the derivation; in this file, L3-S9's premise and L3-S42's premise]* (added; staleness fix shown, ratification_surfaces/cowork_l3_ratification_face_d_surface_2026_11_29.md §6, recorded at records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_d_sitting.md §1b)
 - *Beside L3-S23 (records/cowork/rulings/cowork_rulings_2026_11_03_l3_sections_sitting.md, Ruling 1).*
   > **As ratified:** (1) sections are decided at L3, as the charter says; on this point the charter overtakes D-454 and D-456 [a derivation on the shape the phrase-ends record used — *"overtaken by the charter … a consequence recorded under D-599"* — not a ruling written about these two decisions before today]; (2) a section boundary is always a phrase boundary, phrases and sections read as one consistent grouping (L3-S22; the derivation's §7 point 6; rows 57.352 and 19.39(iii) agree); (3) the evidence for a section boundary is L3-S23's four families, each a weighed term, and no single item forces or forbids a section boundary — the phrase-ends Rulings 1 and 2 extended from phrases to sections, this side's reading, now ratified; (4) family (iv) reads the restatement relation L1 publishes, its weight measured, UNESTABLISHED until then. **Whether sections may contain sections is NOT part of this ruling** (Decision 1).
 
@@ -1010,7 +1044,8 @@ accidental rule and L3-S27's full-figure rule. L3 does not compute that interval
 L3-S25 is unchanged (OQ-L3-7 ANSWERED — figured-bass record, Ruling 1).** (was: "A figured bass at the continuo grain, where every bass note including passing bass notes is figured by the sonority actually sounding above it, needs the spelled interval content above the lowest sounding pitch at every slice. No layer beneath publishes it. L3 does not compute it, and the want is OQ-L3-7, naming IC-L1 S-49 and S-50."; records/cowork/rulings/cowork_rulings_2026_11_03_l3_figured_bass_sitting.md, Ruling 1; text ratified, records/cowork/rulings/cowork_rulings_2026_11_14_l3_application_release_statement_texts_sixth_sitting.md, Ruling 17)
 - *Defense.* IC-L1 publishes the interval content above the lowest sounding pitch only at the two
   slices of a cue, Y and Z, as unspelled semitone distances [RULED — IC-L1 S-49], and the lowest
-  sounding pitch at every slice [RULED — IC-L1 S-50]. S-50 is exhaustive [RULED — IC-L1 beside S-50,
+  sounding pitch at every slice [RULED — IC-L1 S-50]. *[as IC-L1 stood before the figured-bass record's Ruling 1; IC-L1 S-50 now also lists, per slice, the spelled intervals above the lowest sounding pitch]* (added; staleness fix shown, ratification_surfaces/cowork_l3_ratification_face_e_surface_2026_11_29.md §5, recorded at records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_e_sitting.md §2)
+  S-50 is exhaustive [RULED — IC-L1 beside S-50,
   Ruling 60]. The quantity wanted is S-49's quantity, spelled, at every slice. Computing it here would
   re-derive an L1-defined quantity. The input contract records exactly this shape for L2's want of the
   lowest sounding pitch per slice: L2 *"writes the want instead"*, and the ruling that answered it
@@ -1035,7 +1070,7 @@ L3-S25 is unchanged (OQ-L3-7 ANSWERED — figured-bass record, Ruling 1).** (was
   by L3-S26's and L3-S27's rules; if the two figured basses are published under one name; or if adding the
   continuo-grain output changes any span figure of L3-S25 (the same music analysed with and without it). **Not
   falsified by:** L3 computing an interval between two events that L2's facts name, such as a suspended event and the
-  structural bass (L3-S25). (was: "CODE. **Observable:** L3's figured bass inputs. **Decision rule:** falsified if L3 computes interval content over the sounding set itself. **Not falsified by:** L3 computing an interval between two events that L2's facts name, such as a suspended event and the structural bass (L3-S25)."; records/cowork/rulings/cowork_rulings_2026_11_03_l3_figured_bass_sitting.md, Ruling 1; text ratified, records/cowork/rulings/cowork_rulings_2026_11_14_l3_application_release_statement_texts_sixth_sitting.md, Ruling 17)
+  structural bass (L3-S25). (was: "CODE. **Observable:** L3's figured bass inputs. **Decision rule:** falsified if L3 computes interval content over the sounding set itself. **Not falsified by:** L3 computing an interval between two events that L2's facts name, such as a suspended event and the structural bass (L3-S25)."; records/cowork/rulings/cowork_rulings_2026_11_03_l3_figured_bass_sitting.md, Ruling 1; text ratified, records/cowork/rulings/cowork_rulings_2026_11_14_l3_application_release_statement_texts_sixth_sitting.md, Ruling 17) **Not falsified by:** an empty figure under a bass note with nothing sounding above it. (added; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_e_sitting.md, Ruling 2)
 
 **L3-S29. L3 never reads the composer's figures, and publishes no comparison between its figured bass
 and them. A comparison is the measurement layer's act or a display's.**
@@ -1063,7 +1098,9 @@ and them. A comparison is the measurement layer's act or a display's.**
 boundaries inside it, each referenced by identity and carrying its metric strength class and period
 (IC-L1 S-35) and the classes of what changed across it: root, quality, figure, applied target,
 tonality. It also gives the count of boundaries per class in each bar. Per phrase unit it adds the
-series of its span durations in beats of the notated meter. It does not republish the segmentation.**
+series of the durations, in beats of the notated meter, of the parts of L2's spans that lie inside it;
+where a span runs past the unit's edge, its part inside the unit is given and marked as cut at that edge.
+It does not republish the segmentation.** (was: "Per phrase unit it adds the series of its span durations in beats of the notated meter."; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_f_sitting.md, Ruling 2)
 - *Defense.* Harmonic rhythm is the rhythm of the changes of harmony, read against the meter, at the
   grain of the bar and the beat [THEORY — standard harmony; no source fetched]. Harmonic change is
   measured to follow the metrical hierarchy: 71.5% of the beats at the level above the tactus carry a
@@ -1084,22 +1121,31 @@ series of its span durations in beats of the notated meter. It does not republis
   published per-bar lists, which is a consumer's view and not a re-derivation of an L3 fact.
 - *Falsifier.* CODE. **Observable:** the harmonic-rhythm record of a bar. **Decision rule:** falsified
   if a listed boundary is not one of L2's, if its metric class differs from L1's, if a change class is
-  wrong for the two adjacent spans, or if the record restates a span's chord fields. **Not falsified
-  by:** a bar with no boundary, published as an empty list with its reason.
+  wrong for the two adjacent spans, or if the record restates a span's chord fields; or if a phrase
+  unit's durations do not add up to its length. (added; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_f_sitting.md, Ruling 2) **Not falsified by:** a bar
+  with no boundary, published as an empty list with its reason; a first or last duration shorter than
+  its span, marked as cut at the unit's edge. (added; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_f_sitting.md, Ruling 2)
 - *Beside L3-S30 (records/cowork/rulings/cowork_rulings_2026_11_03_l3_harmonic_rhythm_sitting.md, Ruling 1).*
   > L3 publishes no separate grouping of L2's spans by root and quality. The coarse view is formed by a consumer from L3-S30's change classes (the changes marked root or quality changed), a view and not a re-derivation.
 - *Recorded (records/cowork/rulings/cowork_rulings_2026_11_03_l3_harmonic_rhythm_sitting.md, §2 (e)).* Stands as derived — recorded by the record as this side's derivation, not ruled; challengeable.
   > L3-S30 and L3-S31 stand as derived; §9 point 5 is answered by L3-S30.
 
 **L3-S31. The harmonic rhythm's uncertainty is read off L2's boundary rivals. The expected count of
-boundaries of each class in a bar is the sum, over the change points in it, of the mass of L2 readings
-that place a boundary of that class there. That sum is computable from L2's per-span marginals alone.
-The distribution of counts needs the whole readings and rival objects (L3-S34). L2 reads none of it.**
+boundaries in a bar is the sum, over the change points in it, of the mass of L2 readings that place a
+boundary there; that sum is computable from L2's per-span marginals alone. The expected count of
+boundaries of each class is the same sum taken over the readings that place a boundary of that class
+there. A class is read off the two spans on either side of the boundary together, so that sum is
+computed from the rival form that covers both, rival objects or ranked whole readings, and the mass
+they do not cover is published as unaccounted (L3-S34). The distribution of counts needs the whole
+readings and rival objects (L3-S34). L2 reads none of it.** (was: "The expected count of boundaries of each class in a bar is the sum, over the change points in it, of the mass of L2 readings that place a boundary of that class there. That sum is computable from L2's per-span marginals alone."; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_f_sitting.md, Ruling 3)
 - *Defense.* An expectation is linear, so the expected count is the sum of per-position boundary
   probabilities, and the mass of readings with a boundary at p is the total marginal mass of the span
   rivals that start at p [THEORY — elementary probability]. The span marginal is *"the total mass of
   all whole readings that contain that span, with that start, that end and that reading of it"*
-  [RULED — L2-S40]. A count's distribution is not linear and needs the joint, as the cadence does
+  [RULED — L2-S40]. A boundary's class is not computable from the marginals: it depends on the readings
+  of both adjacent spans jointly, and two distributions with the same per-span marginals can give
+  different expected counts by class [THEORY — elementary probability; the counterexample of the external
+  audit's finding 1]. (added; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_f_sitting.md, Ruling 3) A count's distribution is not linear and needs the joint, as the cadence does
   (L3-S19). L2 consumes nothing L3 publishes, *harmonic rhythm* named among them [RULED — L2-S49].
   IC-L2 records that a harmonic-rhythm term rated per competing reading *inside L2* is a candidate for a
   later measurement [RULED — L2-S31, beside, nothing-from-L3 Ruling 4]. Such a term would be L2's own,
@@ -1108,11 +1154,13 @@ The distribution of counts needs the whole readings and rival objects (L3-S34).
 - *Status.* Settled.
 - *Premise.* L2's boundary rivals carry the boundary uncertainty. **False-negative path:** rivals
   withheld below a cut-off. Their mass is published per span (L2-S42), and the expected counts carry it
-  as unaccounted.
+  as unaccounted, with, for counts by class, the mass beyond the ranked list. (was: "Their mass is published per span (L2-S42), and the expected counts carry it as unaccounted."; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_f_sitting.md, Ruling 3)
 - *Falsifier.* CODE. **Observable:** expected counts against the per-span marginals. **Decision rule:**
-  falsified if the expected count differs from the sum of boundary marginals; if a count distribution
-  is formed as a product of marginals where a covering rival object exists; or if L2 reads the record.
-  **Not falsified by:** expected counts that are not integers.
+  falsified if the expected count of boundaries differs from the sum of boundary marginals; if an
+  expected count by class, or a count distribution, is formed from per-span marginals where a covering
+  rival object or whole reading exists; or if L2 reads the record.
+  **Not falsified by:** expected counts that are not integers; a large unaccounted mass on a count by
+  class. (was: "falsified if the expected count differs from the sum of boundary marginals; if a count distribution is formed as a product of marginals where a covering rival object exists; or if L2 reads the record. **Not falsified by:** expected counts that are not integers."; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_f_sitting.md, Ruling 3)
 - *Recorded (records/cowork/rulings/cowork_rulings_2026_11_03_l3_harmonic_rhythm_sitting.md, §2 (e)).* Stands as derived — recorded by the record as this side's derivation, not ruled; challengeable.
   > L3-S30 and L3-S31 stand as derived; §9 point 5 is answered by L3-S30.
 
@@ -1165,16 +1213,26 @@ fact read at a position an L3 decision fixes, is provisional.**
 - *Ruled (records/cowork/rulings/cowork_rulings_2026_11_03_l3_mass_and_status_sitting.md, Ruling 2).* Stands as derived.
   > L3-S32, L3-S33, L3-S34 and L3-S36 as derived
 
-**L3-S34. The mass of a view is the total mass of the L2 readings that give it. It is computed from the
-L2 rival form that covers the view's extent: per-span marginals for a fact read off one span (the chord
-symbol, the span figure), and rival objects or ranked whole readings for a fact read off several spans
-(the cadence, a count distribution). The mass not covered is published as unaccounted: L2's withheld
-mass (L2-S42) and, where whole readings are needed, the mass beyond the ranked list.**
+**L3-S34. The mass of a view read at positions L2's reading fixes is the total mass of the L2 readings
+that give it. It is computed from the L2 rival form that covers the view's extent: per-span marginals
+for a fact read off one span (the chord symbol, the span figure), and rival objects or ranked whole
+readings for a fact read off several spans (a count distribution). A view read at a position an L3
+decision fixes (the cadence, a phrase unit's harmonic-rhythm record) has its mass composed with L3's
+phrase readings as L3-S35 composes them: the total mass, over L2's published readings and L3's phrase
+readings given each, of the pairs that give it. Each such view, and each of its rivals, is published
+with both masses, under distinct names, as L3-S35's rivals are: its mass given L2's principal reading,
+and its mass over L2's published readings. The mass not covered is published as unaccounted: L2's
+withheld mass (L2-S42), where whole readings are needed the mass beyond the ranked list, and, for a
+view read at a position an L3 decision fixes, L3-S35's unaccounted remainder.** (was: "The mass of a view is the total mass of the L2 readings that give it. It is computed from the L2 rival form that covers the view's extent: per-span marginals for a fact read off one span (the chord symbol, the span figure), and rival objects or ranked whole readings for a fact read off several spans (the cadence, a count distribution). The mass not covered is published as unaccounted: L2's withheld mass (L2-S42) and, where whole readings are needed, the mass beyond the ranked list."; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_g_sitting.md, Ruling 1; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_g_sitting.md, Ruling 2)
 - *Defense.* A view is a function of the reading, so its probability is the sum of the probabilities of
   the readings mapping to it [THEORY — elementary probability]. Products of per-span marginals assign
   mass to combinations no reading contains [RULED — L2-S41, citing charter DP-A]. L2 publishes the
   forms this needs, and publishes what it withholds [RULED — L2-S40, L2-S41, L2-S42, L2-S45]. An absence
   with no reason is a hidden fact [RULED — IC-L1 beside S-52, Ruling 62 item 7, as L2-S42 applies it].
+  A view read at a position an L3 decision fixes depends on that decision as well as on L2's reading, so
+  its probability is a sum over pairs of an L2 reading and an L3 reading [THEORY — elementary
+  probability; the law of total probability, as in L3-S35]; for the cadence this is already decided
+  [RULED — L3-S19, cadence-mass Ruling 1, as amended by face (c) Ruling 3]. (added; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_g_sitting.md, Ruling 1)
 - *Source class.* Derived.
 - *Status.* Settled.
 - *Premise.* L2's ranked list and rival objects cover the multi-span alternatives that carry mass.
@@ -1182,9 +1240,14 @@ mass (L2-S42) and, where whole readings are needed, the mass beyond the ranked l
   unaccounted mass is then large and published, and a consumer sees that it is.
 - *Falsifier.* CODE. **Observable:** masses of single-span and multi-span views. **Decision rule:**
   falsified if a single-span view's mass differs from the sum of the span marginals giving it; if a
-  multi-span view's mass is a product of marginals where a covering rival object or whole reading
-  exists; or if a view's published masses and its unaccounted mass do not sum to one for the stretch.
-  **Not falsified by:** a large unaccounted mass.
+  multi-span view's mass is formed from per-span marginals, as a product or otherwise, where a covering
+  rival object or whole reading exists (was: "if a multi-span view's mass is a product of marginals where a covering rival object or whole reading exists"; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_g_sitting.md, Ruling 3); or if a view's published masses and its
+  unaccounted mass do not sum to one for the stretch; or if a view read at a position an L3 decision
+  fixes carries a mass taken from L2's readings alone where L3 publishes a rival phrase reading that
+  changes it (added; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_g_sitting.md, Ruling 1); or if a view read at a position an L3 decision fixes lacks either
+  of the two masses. (added; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_g_sitting.md, Ruling 2)
+  **Not falsified by:** a large unaccounted mass; a cadence's mass below the mass of its type given its
+  phrase end. (added; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_g_sitting.md, Ruling 1)
 - *Ruled (records/cowork/rulings/cowork_rulings_2026_11_03_l3_mass_and_status_sitting.md, Ruling 2).* Stands as derived.
   > L3-S32, L3-S33, L3-S34 and L3-S36 as derived
 
@@ -1238,19 +1301,23 @@ tie is flagged.**
 
 **L3-S37. L3 consumes what L0, L1 and L2 publish, and nothing else. From L2 that means the charter's
 list and its rivals (L2-S45), never a term value, term weight, partial candidate score or other
-intermediate quantity of L2's scoring. The charter's boundary table has no L0 → L3 row, while L3's
-consume line names L0. This file reads the consume line as governing.**
+intermediate quantity of L2's scoring. The charter's consume line governs, and its boundary table
+summarises it; the table's L0 → L3 row lists the L0 facts L3 reads (boundaries Ruling 1, written into the
+charter on 2026-11-28).** (was: "The charter's boundary table has no L0 → L3 row, while L3's consume line names L0. This file reads the consume line as governing."; records/cowork/rulings/cowork_rulings_2026_11_03_l3_boundaries_sitting.md, Ruling 1; staleness fix shown, ratification_surfaces/cowork_l3_ratification_face_h_surface_2026_11_29.md §3, recorded at records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_h_sitting.md §2 item 1)
 - *Defense.* *"Consumes: L2's published facts, plus L0's and L1's. It may not consume anything L2 did
   not publish"* [RULED — charter, L3]. *"No term value, term weight, partial candidate score or other
   intermediate quantity of L2's own scoring crosses"* [RULED — L2-S45]. The table's L2 → L3 row bars
   *"in particular no intermediate quantity of L2's own scoring"* [RULED — charter, contract table]. L3
   reads three L0 facts directly in this file: the key signature's value (L3-S26), the spelled pitches of
-  events L2's facts reference (L3-S25), and, if measured to help, slurs and dynamics (L3-S9 (iv)). None
-  of them is in the table's L1 → L3 row.
-- *Source class.* Given — charter and IC-L2. Derived (the reading of the table's missing row).
-- *Status.* Settled, with the missing row recorded as a finding (§7, item 4).
-- *Premise.* The consume line governs the table. **False-negative path:** the table is meant to be
-  exhaustive. L3-S25 and L3-S26 then need a charter amendment.
+  events L2's facts reference (L3-S25), and, if measured to help, slurs and dynamics (L3-S9 (iv)). All
+  three are in the table's L0 → L3 row (boundaries Ruling 1). (was: "None of them is in the table's L1 → L3 row."; records/cowork/rulings/cowork_rulings_2026_11_03_l3_boundaries_sitting.md, Ruling 1; staleness fix shown, ratification_surfaces/cowork_l3_ratification_face_h_surface_2026_11_29.md §3, recorded at records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_h_sitting.md §2 item 1)
+- *Source class.* Given — charter (the consume line, and the boundary table as boundaries Ruling 1 amended it)
+  and IC-L2. (was: "Given — charter and IC-L2. Derived (the reading of the table's missing row)."; records/cowork/rulings/cowork_rulings_2026_11_03_l3_boundaries_sitting.md, Ruling 1; staleness fix shown, ratification_surfaces/cowork_l3_ratification_face_h_surface_2026_11_29.md §3, recorded at records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_h_sitting.md §2 item 1)
+- *Status.* Settled. The missing row this file found (§1, item 4; the derivation's §7, item 4) is in the
+  charter's table since 2026-11-28 (boundaries Ruling 1). (was: "Settled, with the missing row recorded as a finding (§7, item 4)."; records/cowork/rulings/cowork_rulings_2026_11_03_l3_boundaries_sitting.md, Ruling 1; staleness fix shown, ratification_surfaces/cowork_l3_ratification_face_h_surface_2026_11_29.md §3, recorded at records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_h_sitting.md §2 item 1)
+- *Premise.* The consume line governs the table, as boundaries Ruling 1 states: *"The consume lines remain the
+  governing text; the table summarises them."* **False-negative path:** none remaining for the L0 facts this
+  file reads. An L0 fact L3 came to read later would need its row added to the table. (was: "The consume line governs the table. **False-negative path:** the table is meant to be exhaustive. L3-S25 and L3-S26 then need a charter amendment."; records/cowork/rulings/cowork_rulings_2026_11_03_l3_boundaries_sitting.md, Ruling 1; staleness fix shown, ratification_surfaces/cowork_l3_ratification_face_h_surface_2026_11_29.md §3, recorded at records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_h_sitting.md §2 item 1)
 - *Falsifier.* CODE. **Observable:** L3's inputs. **Decision rule:** falsified if L3 reads any value
   not published by L0, L1 or L2, or any intermediate quantity of L2. **Not falsified by:** L3 reading an
   L0 fact directly.
@@ -1309,13 +1376,18 @@ span edge is published with a mark saying it is cut by the span. L3's in-span fa
 beyond the span: a phrase that ends after the edge, or a section whose identity rests on earlier
 material. Where they do, L3 asks for a larger span from the caller, as L2 does. It stops when its
 in-span publication stops changing, under the same safety cap, and marks the publication truncated if
-the cap ends the loop. Whether L3 may act as such a requester is a question for the user (OQ-L3-10 ★).**
+the cap ends the loop. L3 acts as such a requester (OQ-L3-10, answered by edge-of-span Ruling 1).** (was: "Whether L3 may act as such a requester is a question for the user (OQ-L3-10 ★)."; records/cowork/rulings/cowork_rulings_2026_11_03_l3_edge_of_span_sitting.md, Ruling 1; staleness fix shown, ratification_surfaces/cowork_l3_ratification_face_h_surface_2026_11_29.md §4, recorded at records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_h_sitting.md §2 item 2) **When L3 asks for more music, the caller runs L0, L1 and L2 over the enlarged span as for any
+request of that size: L2 publishes its reading over the enlarged span, asking for its own context beyond
+it (L2-S22), and L3 reads that publication. L3 still publishes only over its own working span; what the
+layers beneath publish beyond it is evidence for L3, never a result of the analysis (D-260).** (added; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_h_sitting.md, Ruling 1)
 - *Defense.* *"The analysis output covers exactly the selection, and music beyond it is evidence"*
   [RULED — D-260 as relayed in L2-S22]. A layer *"extends until 'the layer's in-selection output stops
   changing'"* [RULED — D-261 as relayed in L2-S22]. *"The decision to enlarge, the increment and the
   stop test belong to the requester, never to L0 or L1"* [RULED — IC-L1 beside S-53, Ruling 46 (v)].
   L2-S22 makes L2 *"the layer that asks for more music"* [RULED — IC-L2], and its publication covers
-  exactly the working span [RULED — L2-S48], so L3 receives no L2 reading of the context. A phrase's end
+  exactly the working span [RULED — L2-S48], so L3 receives no L2 reading of the context. So an
+  enlargement L3 asks for widens the span L2 publishes over, not only the context L2 reads [RULED —
+  L2-S48, unchanged; applied to L3's request by the L3 ratification act, face (h)]. (added; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_h_sitting.md, Ruling 1) A phrase's end
   beyond the edge is therefore invisible to L3 unless the span grows. The cut mark follows IC-L1's
   pattern for events cut by the span [RULED — IC-L1 S-32]. Sections pose the hardest case. Exemplar 2's
   recapitulation at bar 42 is identified against an exposition 41 bars earlier [FACT at the file], so
@@ -1330,8 +1402,10 @@ the cap ends the loop. Whether L3 may act as such a requester is a question for
   at every selection smaller than the piece.
 - *Falsifier.* CODE. **Observable:** L3's publication after successive enlargements. **Decision rule:**
   falsified if an edge-crossing unit lacks its mark, if L3 stops while its in-span publication still
-  changes and the cap has not been reached, or if a cap stop is unmarked. **Not falsified by:** a marked
-  stop at the cap or at the record's own edge.
+  changes and the cap has not been reached, or if a cap stop is unmarked; or if, after L3 asks for more
+  music, L3 reads any L2 fact beyond its working span other than L2's publication over the enlarged
+  span. (added; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_h_sitting.md, Ruling 1) **Not falsified by:** a marked stop at the cap or at the record's own
+  edge; L2's principal reading inside L3's working span differing from a run without L3's request. (added; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_h_sitting.md, Ruling 1)
 - *Ruled (records/cowork/rulings/cowork_rulings_2026_11_03_l3_edge_of_span_sitting.md, Ruling 1).* Stands as derived.
 
 **L3-S41. L3 is deterministic. Its publication after any sequence of enlargements, or after an edit,
@@ -1709,6 +1783,7 @@ which L3-S6, L3-S18 and L3-S20 touch, are the charter's own open questions and a
 >     new one opened at every change of tonality"*);
 >   - L3 reads two kinds it does not decide: the **harmonic span**, bounded by L2's decision (one chord and one tonality
 >     each, the glossary line 29), and the **working span**, bounded by the caller's request (glossary line 28).
+- *Staleness fix (the L3 ratification act, surface 11, 2026-11-29).* Since face (h) Ruling 1 of the L3 ratification act (2026-11-29), L3 also reads L2's publication over an enlarged span when it asks for more music, as evidence (L3-S40). This passage speaks of the span L3 publishes over, its working span. (added; staleness fix shown, ratification_surfaces/cowork_l3_ratification_surface_11_closing_part_1_2026_11_29.md §3.3, recorded at records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_surface_11_part_1_sitting.md, Ruling 1 item 3)
 >
 >   So the rule names, at the level of a principle, what the rulings did kind by kind.
 > - **The derivation does not use "region" as the name of a span.** A search of it for *region* finds one line (382
@@ -1807,6 +1882,7 @@ which L3-S6, L3-S18 and L3-S20 touch, are the charter's own open questions and a
 > reading, and so its harmonic spans and the key areas read off them, is a reading *"for the working span"* (glossary line
 > 33, from L2 **[relayed]**). *[Corrected by the check, §9 item 7. Former wording: "All of the kinds above lie inside the
 > working span, and the phrase reading and the top level of sections each cover it (L3-S12, L3-S22 [checked])."]*
+- *Staleness fix (the L3 ratification act, surface 11, 2026-11-29).* Since face (h) Ruling 1 of the L3 ratification act (2026-11-29), L3 also reads L2's publication over an enlarged span when it asks for more music, as evidence (L3-S40). This passage speaks of the span L3 publishes over, its working span. (added; staleness fix shown, ratification_surfaces/cowork_l3_ratification_surface_11_closing_part_1_2026_11_29.md §3.3, recorded at records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_surface_11_part_1_sitting.md, Ruling 1 item 3)
 >
 > **Weak points:**
 > 1. Points 3 and 4 are this side's readings joining two rulings each. Neither ruling states the relation in those words.
@@ -2038,6 +2114,8 @@ which L3-S6, L3-S18 and L3-S20 touch, are the charter's own open questions and a
 
 > For each key area of L2's principal reading (a key area as the key-areas Ruling 2 defines it), L3 publishes D-276's counts: for each scale degree 1..7, the sounding duration and onset count of every chromatic inflection of that degree observed in the key area, computed from L1's published note facts relative to L2's tonic and mode, un-rounded, with their establishment status. No mode label is published (D-276).
 
+*Beside Ruling 1 (the L3 ratification act, surface 10, 2026-11-29).* The counts are published for every key area of every whole reading L2 publishes, the principal reading and each rival reading, each set of counts with the reading whose key area it is counted over. (added; records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_surface_10_sitting.md, Ruling 1)
+
 ### Added — records/cowork/rulings/cowork_rulings_2026_11_08_l3_bass_role_per_event_group_sitting.md, Ruling 1
 
 *Ruling 1, the sentence the record rules as the row's proposal (its lines 32–35):*
@@ -2114,6 +2192,13 @@ which L3-S6, L3-S18 and L3-S20 touch, are the charter's own open questions and a
 >   format a reading* — the display-family Ruling 1's placement (2026-11-07) applied to this row, the writing side's
 >   reading, now ratified for it; listed with the display list in the amended L3 specification's notes.
 
+ ### records/cowork/rulings/cowork_rulings_2026_11_11_l3_application_release_part2_sitting.md, Ruling 2 (applying Ruling 2 of cowork_rulings_2026_11_11_l3_application_release_part1_sitting.md)
+
+*The row the record adds to the display-family record's list above, and its words, as the record gives them:* (added; records/cowork/rulings/cowork_rulings_2026_11_11_l3_application_release_part2_sitting.md, Ruling 2; staleness fix shown, ratification_surfaces/cowork_l3_ratification_surface_11_closing_part_1_2026_11_29.md §3.7, recorded at records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_surface_11_part_1_sitting.md, Ruling 1 item 7)
+
+> - Row 3.5 (iii)'s remainder: **RELOCATED — outside the framework** — to a display's own specification, listed with
+>   the display list in the amended L3 specification's notes.
+
 ### records/cowork/rulings/cowork_rulings_2026_11_07_l3_decomposition_rules_family_sitting.md, Ruling 1
 
 *The list and the record's own words for it, as the record gives them (its lines 43–50):*
```

## 5. The application commit

**`14cae30b1b04d992e4e784a3f7bf336ab76a54e5`**, with H7's subject exactly, staging exactly H4's three files by name.
Pushed (exit 0); `.git/refs/heads/master` and `.git/refs/remotes/origin/master` both read
`14cae30b1b04d992e4e784a3f7bf336ab76a54e5`. `git show --stat`: `FRAMEWORK.md` (84), `cowork_derived_specification_l0_l1_2026_09_03.md`
(5 +), `cowork_derived_specification_l3_2026_11_08.md` (237); 3 files changed, 241 insertions, 85 deletions; all
modified, no other path.

## 6. Departures, declared

1. The instruction and the edit list were read before they were pinned. This is the instruction's own
   declared-departure route (§1 check 3).
2. Every commit message carries, after its exact subject line, a blank line and the trailer
   `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` (the session's attribution rule). The subject line itself
   is exact in each.
3. Act 5 (a): the copies were made with `cp`, and hashed with `git hash-object --no-filters`, because they lie outside
   the repository.
4. Act 5: the diff was taken in one command naming the three H4 files, not one call per file.
5. Act 5 (b): the comparison of (b)'s outputs with (a)'s used `diff` on the scratchpad files.
6. One shell call was refused by the repository's guard: an `ls` of the scratchpad copy folder, which the guard read
   as aimed inside the repository. It was dropped, nothing depended on it, and the hashes were taken without it.
7. Act 3's per-session-reading movement: `the_three` now names three files that share one add-commit and one add time.
   Which three of the fourteen the tool picks among equals is the tool's own order; this run did not examine it.
   Every moved value is caused by the landing commit's paths, as act 3 requires.

## 7. No recommendation

No recommendation is written anywhere by this run: not in this report and not in any commit message.

## 8. The self-check after the work

Re-read: the diffs of every file created or changed in the working tree. These are the three edit-list targets (§4's
diff, read whole), the two regenerated artifacts (§2's diffs), the applier and its README (§3's diff), and this report.

- **The three specification files (the edit list's targets).** Their content is the Cowork side's and was not judged
  (§0 of the instruction); this check concerns what the run put on disk.
  - Principles: #14 (one revertible commit, provenance-stamped by H7's subject and the edit list it names) and #15 (the
    full output verified at the objects: each file's blob equals H4's expected blob). #12: every replaced passage
    carries its former wording in a *(was: …)* mark or an *AMENDED … THE FORMER WORDING WAS* block, as read in the diff.
    #6: no file outside H4's three changed. Conforming.
  - Conventions: no label was introduced by this run. In the added text, the British spelling *"summarises"* appears
    twice: L3-S37's body and its *Premise*, the latter inside a quotation of boundaries Ruling 1. The surrounding,
    unchanged text also carries British spellings such as *"analysed"* and *"tonicisation"*. Under `CLAUDE.md`'s
    American-English convention this is **reported, not fixed**: the words come from the edit list's new texts, which
    the instruction forbids this run to change, and one of them is a quotation. Music-theory words in the added text
    (*key area*, *bass*, *cadence*, *phrase*, *section*, *figure*) are used in their musical sense. *Mass*, *span* and
    *reading* are the specification's own defined terms.
  - Figures: none was produced by this run; the files' figures are the edit list's.
  - The file-tools rule: the files were read through the Read tool (the diff) and hashed with `git hash-object`.
  - #24: no comparison of measured quantities.
  - `DEFECT_TYPES.md`: DT-11 does not apply, since no measurement number was transcribed. DT-12 was not checked: the
    added marks cite record paths, which this run did not resolve. DT-4 does not apply, since former wording is kept.
    No other type applies to a documentation edit.
- **The two regenerated artifacts.** Written only by their own generators. Principles #16 and #17(f): figures derived,
  not hand-typed. Each movement is traced to a landing path in §2. Conventions: no text authored. Figures: cited to the
  generator runs and diffs above. #24: no comparison. `DEFECT_TYPES.md`: DT-11 does not apply, since the values are
  generated.
- **`apply_edit_list.py` and `README.md`.** Only words added, every former word kept (#12), in the docstring and the
  README; no executable statement changed. The no-argument run still parses and exits 2. Conventions: American English
  in the added words; no new label; the commit `d048d8c540` the words cite is the commit whose subject reads "tool: the
  applier established, refusing a colon in a path and stating its limits; rebuild.py removed by the declared transition"
  (the recent-commit list given at this session's start). #24: no comparison. `DEFECT_TYPES.md`: DT-12 does not apply,
  since the cited commit exists.
- **This report.** Every value is printed by a command or read with a tool named beside it. The inserted blocks are
  copied from the scratchpad files by a script, not retyped.

**Violations found:** the British spelling in the edit list's added text (above). It is reported here and in the
closing message. It is the Cowork side's to correct, and no open-items row is written by this run.

## 9. Figures

Every number in this report was read at its object in this session, with the command or tool named beside it. None is
copied from the instruction or the header as a result.

## 10. The time

Start (`date -Iseconds`, §1 check 1): `2026-11-30T16:37:32+01:00`. Just before writing this report (`date -Iseconds`):
`2026-11-30T16:41:31+01:00`. Difference: 3 minutes 59 seconds.
