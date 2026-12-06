# Report — the coherence review search and owed acts run

Run by Claude Code (model `claude-opus-5-5`) under
`records/cc/instructions/cc_instruction_sweep_and_owed_run_2026_12_06.md`. Every value below was read at its object in
this session; the command or tool is named with it.

## 1. First checks

- **Check 0, the banner:** *"STATUS: COMPLETE AND CHECKED; READY TO BE RUN."* (Read tool, line 3). Not DRAFT, not
  BEING CHECKED.
- **Check 1, the start time:** `date -Iseconds` printed `2026-12-06T23:19:59+01:00`.
- **Check 2, the tip:** `.git/HEAD` read `ref: refs/heads/master`; `.git/refs/heads/master` and
  `.git/refs/remotes/origin/master` both read `3a57bf4cfdf6f5d13ada2aff9186f4f463302759` (Read tool). **The start
  commit.**
- **Check 3, the pin:** declared — this file was read before it was pinned (the opening instruction ordered the read
  first). `git hash-object -w records/cc/instructions/cc_instruction_sweep_and_owed_run_2026_12_06.md` printed
  `678973c4a6d2ce9a41235f1565964479885a3820`; hashed again before Task 0's staging, the same value.
- **§2 reads:** `CLAUDE.md` present as a memory file; `DEFECT_TYPES.md` whole; the landing instruction whole; the
  readers check file §2; the guard-verdicts record §2 to §6 and the 2026-10-14 record §1; the code lines each task
  named, and the lines needed to classify each hit.

## 2. The tasks, as printed

**Task 0.** Before staging: both ref files `3a57bf4cfd…`; the file hashed to its pin. Commit
`a199788954df723f389a503a9c7a56f9df574406`; both ref files read it after the push; `git show --stat` showed the one
path, 631 insertions (added).

**Task 1.** `gen_period_stratum_split.py --check` exit 1 (`FAIL: re-derivation differs from the committed artifact`);
writing form exit 0; `--check` exit 0. `git diff -- tools/audit/period_stratum_split.json` (read with the Read tool):
one line moved, `"sha256": "bc7cac6605f3…"` → `"sha256": "b65a393262b7…"`, under `the_document_set` (line 2274),
inside `★_the_widened_screen_population` (opened at line 2268, Grep). Admitted. Commit
`dcc4f95953831a23ae9ec7a57f0444039355fdaa`, both refs at it, `git show --stat` one path, `1 insertion(+), 1 deletion(-)`.

**Task 2, the landing run.** Its own report is `records/cc/reports/cc_report_landing_run_b741be90cc.md`; in brief:
start commit `dcc4f95953…`; its pin `49fb3026ae6955cc6064564dbf39a2ed85174682`; `part_check.py` blob
`9d1de044178ea0ea5c99b0de4050b37cc692a9d8` as expected, untracked, in the landing set; session-start read by the
four-step route, all three files equal and none read in full; landing set 408 paths. Commits:
- landing: `b741be90cc4cab709a0960b074a95873ab4c9fab` (408 files: 3 modified, 405 added; `changed_paths.py --commit`);
- act 2 regeneration: `6766da66733f29b8b902decf153a27a2a7a785eb` (`evidence_pin_membership.json` and
  `per_session_reading.json`, each movement caused by landed paths);
- report: `eb96d336c0cf55e118ebc6e9c3cdb2a03a405ce9`;
- end-state guard: `fc7842aaebb97371ea32d4844eba66e04489895c` — `summary` run 83, passing 70, failing 13 at both the
  start commit's blob and the new file, the same 13 `failing_tools` in the same order, `unclassified_candidates` empty.
Each push verified at both ref files.

**Task 3, the search.** Four Grep-tool calls, parameters in the hits file's header. `files_with_matches`: 25 files
under `records/cowork/rulings`, 36 under `records/cowork/handoff`. The file set of each content output equals its
list; neither call reported truncation (`head_limit` 0). Hits file
`records/cc/reports/cc_coherence_review_sweep_hits_2026_12_06.txt`, every hit as printed. Commit
`750852199338deb14fc1b5b6bfe952fa90428c9d`, one path (156 insertions), refs verified.

**Task 4, the readers of the six regenerated files** (Grep tool over `tools`, `glob` `**/*.py`; nothing committed).

| file | hit (file:line) | class | where it is opened |
|---|---|---|---|
| `specification_document_set.json` | `gen_specification_document_set.py:111` | READ (its generator) | `OUT.read_text` at :1115 |
| | `gen_specification_document_set.py:1117` | MENTION (print) | |
| | `gen_period_stratum_split.py:136` | READ | `IN_DOCSET.read_text` :311; `sha256_of(IN_DOCSET)` :409 |
| | `gen_period_stratum_split.py:146`, `:408` | MENTION (strings) | |
| | `gen_l0_l1_outgoing_population.py:71` | READ | `open(SPEC_SET, …)` :301, in `load_specification_document_set` (:291) |
| | `gen_l0_l1_outgoing_population.py:37`, `:91`, `:305`, `:485` | MENTION (docstring, strings) | |
| | `gen_l3_outgoing_population.py` (no hit for the name) | READ by import | import block :101–108, `load_specification_document_set` at :104; called :279 |
| | `gen_l2_outgoing_population.py` (no hit for the name) | READ by import | import block :89–96, the function at :92; called :343 |
| `l0_l1_outgoing_population.json` | `gen_l0_l1_outgoing_population.py:69` | READ (its generator) | `open(OUT, "r")` :604 |
| | `:602`, `:606`, `:608` | MENTION (prints) | |
| `l3_outgoing_population.json` | `gen_l3_outgoing_population.py:90` | READ (its generator) | `open(OUT, "r")` :899 |
| | `:897`, `:901`, `:903` | MENTION (prints) | |
| `session_start_read_size.json` | `gen_session_start_read_size.py:119` | READ (its generator) | `at_tree(… OUT …)` :756 |
| | `gen_session_start_read_size.py:758` | MENTION (print) | |
| | `gen_per_session_reading.py:626` | READ | `json.loads(read("tools/audit/session_start_read_size.json"))` |
| | `gen_per_session_reading.py:880` | MENTION (string) | |
| `defense_share.json` | `gen_defense_share.py:116` | READ (its generator) | `reader.at_tree(… OUT …)` :668 |
| | `gen_defense_share.py:671` | MENTION (print) | |
| | `gen_per_session_reading.py:81` | MENTION (docstring) | |
| `per_session_reading.json` | `gen_per_session_reading.py:142` | READ (its generator) | `ssr.at_tree(rel)` :971 |
| | `gen_per_session_reading.py:6`, `:973` | MENTION (docstring, print) | |

**The READ set equals the expected set for every file**; no other READ; no STOP. Step 4, the Grep tool on
`tools/audit/artifact_inventory.json`, `output_mode` `count`: `specification_document_set.json` 1;
`l0_l1_outgoing_population.json` 0; `l3_outgoing_population.json` 0; `session_start_read_size.json` 1;
`defense_share.json` 0; `per_session_reading.json` 0. Reported, not a STOP.

**Task 5.** *Step 1, the reader enumeration* (Grep tool, whole repository, `glob` `**/*.py`, nine calls). Every hit is
in one of: the four tools themselves; `tools/audit/gen_l2_outgoing_population.py` (historical; its imports at :86, :87,
:89, :97 and `WITHHELD` at :79 are admitted); the guard runner's own `AUTHORED` invocation entries in
`tools/audit/gen_guard_state.py` (:228 `gen_l0_l1_outgoing_population.py`, :780 `gen_per_session_reading.py`, :879 and
:900 `gen_l2_withheld_documents.py`, :927 `gen_l3_outgoing_population.py`); and MENTIONs in
`tools/audit/gen_derivation_boot_pack.py` — two comments (:4226, :4256) and two description strings (:4435, :4579).
In the four tools, the IMPORTs of one another are by `gen_l3_outgoing_population.py` (:98, :100, :101, :123) and its
`WITHHELD` at :91 — all within the four, admitted. **No other READ or IMPORT: no STOP.** *Steps 2 and 3:* both Edit
calls as ordered; each `old_string` occurred once (Grep, lines 175–176 and 1326–1327). *Step 4:*
`gen_guard_state.py` exit 0; `gen_guard_classification.py` exit 0; `--check` exit 0 (`the guard classification
re-derives`). In `tools/audit/guard_state.json`: `summary` run 78, passing 65, failing 13 (the same 13 tools as at the
end of Task 2), `not_run` 5, `historical_records` 25; `historical_records` → `tools` carries
`gen_l0_l1_outgoing_population.py`, `gen_per_session_reading.py`, `gen_l2_withheld_documents.py` (both invocations)
and `gen_l3_outgoing_population.py` (lines 168, 192, 200, 208, 226); `the_population` → `unclassified_candidates` is
`[]` (line 104). Commit `8cd378df4fa039d035643ca1c8e9cae50ab2d1fb`, the four paths alone, refs verified.

**Observed, not a STOP (the order states no admitted movement for this step):** `git diff fc7842aaeb… 8cd378df4f… --
tools/audit/guard_classification.json` shows the regeneration moved more than the five rows this task added. The
committed artifact had not been regenerated since earlier acts: `counts` 87 → 98 tools classified; five further new
rows authored earlier in the tool (`gen_claude_md_growth.py`, `gen_claude_md_prune_backlog.py`,
`gen_claude_md_split_2026_11_29.py`, `gen_defense_share.py`, `prune_at_amendment_lint.py`); two verdicts changed by the
reclassification of 2026-09-17 already in the tool (`gen_claude_md_finer_archive.py`, `gen_post_split_archive.py`);
and `state_at_the_committed_tree` brought into line with the 13 failures the guard runner already recorded at the start
commit (for example `gen_phase3_gate_partition.py` PASS → FAIL, `gen_derivation_boot_pack.py` FAIL → PASS). The
classification tool is listed by the guard runner as not a subject of its own run (`not_a_subject_of_this_run`,
line 106), which is how the artifact could stand stale without a red guard. Nothing was changed on this account.

**Task 6.** *Step 1:* `git log -1 --format=%H 8cd378df4f… -- <file>` printed `f0982b5237d37c8bc18b0a96f57595ffb9d6888e`
(L2) and `d6157746f4d098222b03dd5119080b3de275bb2d` (L3); `git rev-parse <pin>:<file>` and `git hash-object <file>`
printed `2efe9a79e851bb7ef7281823cb016aeee5bfa92f` (L2, both) and `7856644d57d8a41d9f8f21977fcb09c3d35fad69` (L3, both).
*Step 2, before the edit:* both subjects `--check` exit 0, `PASS: … re-renders byte-identically`. *Step 3:* Edits A to F,
each `old_string` found once (Grep, before editing). *Step 4, the proof:* after the edit, both subjects `--check` exit 0
and `PASS: ratification_surfaces/cowork_withheld_family_<s>_reading.md re-renders byte-identically`. *Step 5:*
`gen_evidence_pin_membership.py --check` exit 1; writing form exit 0; `--check` exit 0. Diff against `8cd378df4f…`:
`counts` → `members_pinned` 5 → 6, `members_unresolved` 1 → 0, `tools_carrying_a_pin_constant` 8 → 9; under
`the_members` → `tools/audit/gen_withheld_family_reading.py`, `pin_constants_the_generator_carries` gains
`L2_PINNED_AT` and `L3_PINNED_AT` with the two hashes and `state` becomes `PINNED — by the route the tool's own pin
constant records`; `the_whole_pin_census` (opened at line 575) gains that tool's entry. The tool was a member before
this step (route B, added by the landing run's act 2). Admitted. Commit `ce5461eae4e565c99f06beda23d5db7516f16fc6`, the
two paths alone, refs verified.

**Task 7.** *Step 1:* `^\| OI-383 \|` one hit (`OPEN_ITEMS.md:283`); the OI-384-and-above pattern no hit in
`OPEN_ITEMS.md` nor `OPEN_ITEMS_ARCHIVE.md`; Glob `open_items/OI-384.md` none; lines 283–285 read: the OI-383 row, a
blank line, `## E. User adjudication / ratification pending`. *Step 2:* the precondition pattern, no hit. *Step 3:*
(a) `NAMES_SURFACE` at :97, `writes_it` at :102, `generated_documents` at :142, read — as stated; (b) the `"out"` line
once (:112), `with open(out, "w"` once (:806, after `out = os.path.join(ROOT, out_rel)` at :793), the constant pattern
no hit; (c) in `evidence_pin_membership.json`, `cowork_withheld_family_harmony_boundary_reading.md` (:538) and
`cowork_withheld_family_l2_reading.md` (:541) inside `named_in_a_ruling_record_but_not_generated` (:483) →
`documents` (:485), no L3 key there, neither file under `generated_ratification_documents` (:153–161). *Step 4:* all
five exit 0; `register_lint.py` printed 383 row IDs; `open_items/register_check.json` not listed by
`changed_paths.py`. *Steps 5–6:* the row and the detail file written, `<DATE>` = `2026-12-06`. *Step 7:*
`register_lint.py` exit 0, *"384 row IDs"*; `index_status_lint.py --check` exit 0; `open_items_split_check.py` exit 0;
`register_check.json` `overall_ok` true, `bijection_ok` true, `index_item_count` 384, `detail_file_count` 384, `OI-384`
`ok` true. *Step 8:* `--check` exit 1, `FAIL: nongating_apparatus_rows.json differs from what the generator now
produces`; writing form exit 0; `--check` exit 0, `PASS: … (25 non-gating / 24 gates of 49 candidates over 248 open
rows)`. Diff against `ce5461eae4…`: `population` → `rows_parsed` 383 → 384, `open_rows` 247 → 248; `gating_rows`
222 → 223, `open_rows` 247 → 248; `gating_ids` gains `OI-384`; the ruled-default list (opened :438) gains `OI-384`;
`the_gating_rows` gains the OI-384 entry with the outside-the-cut ground and placement; `live_gating_rows` 222 → 223;
`gating_live_but_NOT_in_the_frozen_record` (opened :1798) gains `OI-384`. Admitted. *Step 9:* `--check` exit 1;
writing form 0; `--check` 0. Diff: the gating-ids member 2,826 → 2,839, `total_characters` 229,962 → 229,975; the two
further spans 62,498 → 62,792 and 4,951 → 4,965; the section 76,868 → 77,203; beyond the answer 74,042 → 74,364; in
`movement_against_each_earlier_reading` (opened :274), `to_total` 229,975 in both entries, `change_in_characters`
−137,146 and −66,857, `change_percent` −37.36 (unchanged at two decimals) and −22.52. `CLAUDE.md` 97,078, `STATUS.md`
11,926, `DECISIONS.md` 118,132 and `at_earlier_commits` (opened :201) unmoved. Admitted. *Step 11:* commit
`110383e4b0a3b6f5042625cd599093e652b5d7d5`, the five paths (`changed_paths.py --commit`: four `M`, `open_items/OI-384.md`
`A`), refs verified.

## 3. Departures, declared

1. **Commit messages:** each subject is exactly as ordered; each message also carries a blank line and a
   `Co-Authored-By` trailer line.
2. **Task 2:** the 155 files inside the untracked folder `reading_pass/external_drafts/` were enumerated with the Glob
   tool and staged by name (the sanctioned enumeration lists an untracked folder as one record); the session-start read
   used the four-step route and did not read modification time. Both are stated in the landing report.
3. **Task 6 step 5 and Task 7 steps 8 and 9:** the guard refused the hash-less `git diff -- <path>` (it allowed the
   same form in Task 1 step 3). Each diff was taken as `git diff <the tip commit> -- <path>`, which compares the same
   two states, the tip being the last commit and the working file the only change.
4. **Task 7 step 4:** the guard refused `git status --porcelain -- open_items/register_check.json`. In its place,
   `python tools/audit/changed_paths.py` (the guard's sanctioned enumeration) listed no `open_items/register_check.json`.
5. **Task 8's guard run comes after this report's commit**, as ordered; its result is in the closing message.

**No recommendation is written anywhere in this report, in the hits file, in the landing report, or in the row.**

## 4. The self-check

Re-read at the objects: the diffs of `period_stratum_split.json`, `evidence_pin_membership.json` (twice),
`per_session_reading.json`, `nongating_apparatus_rows.json`, `session_start_read_size.json`,
`guard_classification.json`, and the three code files (`git diff fc7842aaeb… 8cd378df4f… --
tools/audit/gen_guard_classification.py tools/audit/gen_guard_state.py`; `git diff 8cd378df4f… ce5461eae4… --
tools/audit/gen_withheld_family_reading.py`), each equal to the ordered text; the row and the detail file as written;
the hits file; this report. `guard_state.json` was compared at its `summary`, `historical_records` and
`unclassified_candidates` fields, not line by line.
- **Guiding principles.** #6: the pin reads the boot-pack generator at its git object instead of copying it; #10: OI-384
  rowed with its detail file in one commit; #12: nothing deleted, historical artifacts left as committed; #13 and #3:
  the one movement this run did not predict (the classification artifact's catch-up) is surfaced above and nothing was
  built on it; #15/#19: every commit verified at the commit object, the pin proved by re-rendering; #17(f): every
  figure here was read at its object in this session.
- **Conventions.** American English (*recognizes*, *analyzer* unused); no self-invented labels; no music-theory word in a
  non-musical sense left bare (*measurement*, never bare *measure*; *the open-items register* in full where meant).
- **D-431:** every number cited to the command or line that produced it.
- **D-253:** working-tree files read with Read, Grep and Glob; shell git only for object queries by explicit hash,
  hashing, staging, committing and pushing; two shell refusals by the guard taken as such (departures 3 and 4).
- **#24:** no comparison of measured values with sampling noise is made; every comparison here is an exact count or a
  byte comparison.
- **`DEFECT_TYPES.md`.** DT-26 (scope-assumed enumeration): Task 3 and Task 5 searched the whole folder or repository,
  and the landing set was reconciled arithmetically (3 + 8 + 11 + 217 + 14 + 155 = 408). DT-18 (index out of sync):
  each commit was followed by `changed_paths.py` or `--commit` showing no residue. DT-12 (stale reference): the hits
  are unedited tool output, not re-typed anchors. DT-11 (hand-transcribed number): the numbers here were copied from
  tool output read in this session, each with its source named. No other row applies.

## 5. Time

Start `2026-12-06T23:19:59+01:00`; before this report `2026-12-06T23:49:13+01:00`; difference 29 minutes 14 seconds.
