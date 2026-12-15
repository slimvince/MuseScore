# The pre-audit run's item 7 (check and open-items row), cluster G's start-state comparison and the landing table, for the dispatch to carry

> Cowork, 2026-12-15, the session started 21:40 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, at `refs/heads/master` = `8f4c24d687…`. **What this file is:** the third portion of the pre-audit
> run's dispatch (the standing file §4 item 3), beside `tool_fixes_2026_12_15.md` and
> `decisions_register_acts_2026_12_15.md` in this folder. It carries Owed item 7 (§1 to §3), cluster G of the placement
> list's §2 (§4) and the table of files the run lands (§5). **Algorithm: none.** A read-only check, an open-items row,
> a guard comparison and a landing; no statement of the analysis and no measured value of it changes. **Not checked by
> another sitting yet**; the dispatch's checker checks it with the dispatch.
> **Labels.** [checked] read or run at the object by this session; [relayed] taken from a record not re-read at its
> source; [reading] this session's inference. **THEORY** marks a published source read at the source.

## 1. Item 7: what the check is, and what it found when this session ran it

**The placement** (`records/cowork/edit_lists/placement_list_owed_and_report_findings_2026_12_15.md` §1, item 7): the
open-items row and the read-only check of entry 1548's finding; no fix, no re-measurement [checked]. The finding
(entry 1548 §2 item 5): `tools/dcml_parser.py` roots a minor-key `#viio` on the tonic [checked: the entry].

**The mechanism, read at the code** [checked: `tools/dcml_parser.py` at `HEAD`]. `_compute_root_pc` raises a lower-case
`vi` or `vii` in a minor key by one semitone above the natural-minor degree, and then applies a written `#` or `b` on
top; its comment says this matches music21 (*"#viio -> +0, matching music21"*). `_resolve_dcml_key` does the same for
a local key or a tonicization target written as a lower-case sixth or seventh degree. Both the DCML-table path
(`parse_abc_harmonies_file`) and the When in Rome path (`parse_rntxt_file`) root through `_compute_root_pc`.

**music21's four settings** [checked: music21 10.5.2 in this session's container and 9.9.2 in the device shell; both
print the same]. `roman.Minor67Default` has `QUALITY`, `CAUTIONARY`, `SHARP` and `FLAT`. `RomanNumeral`'s default is
`QUALITY`; the RomanText reader's default is `CAUTIONARY`, and a file may set either degree with a `Sixth Minor:` or
`Seventh Minor:` line. In A minor, `#vii` is rooted on A (the tonic) under `QUALITY` and `SHARP`, and on G♯ under
`CAUTIONARY` and `FLAT`; a plain `vii` is G♯ under the first three and G under `FLAT`. The tool's root equals
`QUALITY`'s on all twelve figures tried (the check's Part A).

**The DCML standard's reading** (THEORY: the DCML annotation reference,
`https://dcmlab.github.io/standards/build/html/reference/reference.html`, section *The syntax*, read at its source text
`_sources/reference/reference.rst.txt`): the signs `b` and `#` *"depend on the local major or (natural) minor scale"*;
its worked example in B♭ minor takes `#vi` as G and roots `#viio65/#vi` on F♯. That is music21's `FLAT` setting, not
`QUALITY`. So on the DCML tables the tool roots every lower-case `vi`, `vii`, `#vi` and `#vii` in a minor key one
semitone above the standard's reading: a `#viio` on the tonic instead of the leading tone [reading, from the two
above].

**The check** is `records/cowork/pre_audit_run/item7_minor_sharp_check.py` (blob
`dc0e32c6b4f20913c5514389e4041049a3608256`, line feeds only, landed by this session). It reads and writes nothing:
Part A, the table above; Part B, the regression stop's ground truth, which is the When in Rome file of each stem of
`tools/corpus/<preset>/*.ours.json` as `tools/a8_rebaseline_measure.py` finds it (the three presets' stem sets
checked equal); Part C, the DCML tables `tools/dcml/*/harmonies/*.harmonies.tsv`. Part C goes beyond the placement's
two questions: entry 1548 found the DCML papers stating no convention in words, so where the finding reaches could not
be named; it is looked at once, cheaply (#10's second carve-out, #5).

**Its output in this session** [checked: run in the device shell, Python 3.10, music21 9.9.2, on the working tree at
`8f4c24d687`] is `records/cowork/pre_audit_run/item7_minor_sharp_check_expected.txt` (blob
`7ba0ec1f7f0e2e3687f111558d6b9b1a29b71cb1`). In words, the counts standing in that file:
- **Part B:** no When in Rome file of the stop's stems carries a setting line or a signed lower-case sixth or seventh
  degree in a minor key, and on every sixth or seventh degree rooted in a minor key, and every such tonicization
  target, the tool agrees with music21's RomanText reading. **The hard regression stop is not touched by the finding.**
- **Part C:** the DCML tables write `#vii` or `#vi` in minor keys in every corpus folder that Part C lists but one
  (`schulhoff_suite_dansante_en_jazz`) [checked by script on the expected file]; on every such row the tool
  agrees with `QUALITY` and `SHARP` and with `FLAT` on none; on plain `vi` and `vii` it agrees with `FLAT` on none;
  upper-case sixth and seventh degrees agree with `FLAT` on every row. Signed lower-case sixth and seventh degrees also
  stand as local keys and tonicization targets, which the tool keys the same way (counted, not compared).

**A surprise, surfaced (#3, #13).** The tool's comment records an oracle check against music21 at its default
setting, which is neither the DCML standard's reading nor the RomanText reader's. Nothing is built on the finding
here: the placement holds (a row, no fix, no re-measurement), and which measurements read roots from the DCML tables
through this function, and what they would become, is the audit's [reading]. The row (§2) records it; the user is
told at this sitting's close.

## 2. Item 7: the open-items row, word for word

Modeled on Task 7 of `records/cc/instructions/cc_instruction_sweep_and_owed_run_2026_12_06.md` (the act that rowed
OI-384), whose steps the dispatch carries with the identity and texts changed [checked: that task read whole]. The
identity: the highest row in `OPEN_ITEMS.md` at `HEAD` is OI-384, followed by a blank line and `## E. User
adjudication / ratification pending`; no row OI-385 to OI-999 in `OPEN_ITEMS.md` or `OPEN_ITEMS_ARCHIVE.md`; `open_items/`
holds 384 detail files, the highest OI-384 [checked at the git objects]. The precondition: no `OPEN_ITEMS.md` row
matches `_compute_root_pc|#viio|Minor67|sixthMinor|seventhMinor`, and `dcml_parser` occurs in one row only, OI-271,
which names `dcml_parser.load_wir_regions` as the route of a fit's ground truth in a licence question, not this
finding [checked: at the git object of `OPEN_ITEMS.md`; a looser search for *leading tone* also meets OI-190, the
cadence factor's weight, another subject]. The fourth cell below holds none of
`gen_nongating_apparatus_rows.py`'s `FIRST_CUT_VOCAB` (matched as a case-blind substring of that cell, its line 1485)
[checked by script], so the derivation places the row **gating by the ruled default**, as an establishment obligation
(#19) must be; no authored verdict is owed.

**Block R**, the index row (one line; `<DATE>` and `<DISPATCH>` replaced by the run's date and the dispatch's path):

```
| OI-385 | ★ **The ground-truth parser roots a sixth or seventh degree written lower-case in a minor key one semitone above the natural-minor degree before applying the label's own sign, so on the DCML tables every lower-case `vi`, `vii`, `#vi` and `#vii` in a minor key is rooted one semitone above the DCML standard's reading: a `#viio` on the tonic instead of the leading tone** | `tools/dcml_parser.py`'s `_compute_root_pc` (and `_resolve_dcml_key`, for a local key or a tonicization target) raises a lower-case `vi` or `vii` in a minor key by one semitone and then applies a written `#` or `b` on top, which is music21's `RomanNumeral` default reading (its setting `QUALITY`); its comment records a check against music21 at that default. The DCML annotation reference reads the sign against the local major or natural minor scale (its worked example in B♭ minor takes `#vi` as G and roots `#viio65/#vi` on F♯), which is music21's setting `FLAT`; music21's RomanText reader, which reads the When in Rome files, defaults to `CAUTIONARY`. **The read-only check** `records/cowork/pre_audit_run/item7_minor_sharp_check.py`, run by the run that rowed this, its output committed as `records/cowork/pre_audit_run/item7_minor_sharp_check_output.txt`: (A) the parser agrees with `QUALITY` on every figure tried and with `FLAT` on no lower-case sixth or seventh degree; (B) the regression stop's ground truth, the When in Rome files of its stems, carries no setting line and no signed lower-case sixth or seventh degree in a minor key, and on every sixth or seventh degree rooted in a minor key the parser and music21's RomanText reading agree, so **the hard regression stop is not touched**; (C) the DCML tables under `tools/dcml/` write `#vii` and `#vi` in minor keys, and on every such row, and on every plain `vi` and `vii` in a minor key, the parser disagrees with `FLAT`. **Not established:** which measurements, graders or committed values read roots from the DCML tables through this function, and what any of them would become. **NO FIX AND NO RE-MEASUREMENT.** Narrative and provenance are in the detail file | D — measurement layer (the ground-truth parser `tools/dcml_parser.py`, and how it roots a sixth or seventh degree written in a minor key) | OPEN — rowed <DATE> (CC, `<DISPATCH>`), on Owed item 7 of the standing file of the Cowork side, placed in this run by R-4's placement list of 2026-12-15; **rowed and checked is all that is done to it.** **The ordered precondition was run and its answer is recorded:** no `OPEN_ITEMS.md` row mentions `_compute_root_pc`, `#viio` or music21's minor-degree settings, and the one row naming `dcml_parser`, [[OI-271]], names it as the route of a fit's ground truth in a licence question. **No apparatus declaration and no gating verdict are carried here** — a verdict is derived from a cut and never hand-added ([[OI-319]], [[OI-336]], **D-438**, the decision that states the gating cut of the open-items register). No finding number is allocated | [detail](open_items/OI-385.md) |
```

**Block D**, the detail file `open_items/OI-385.md`, whole (`<DATE>` and `<DISPATCH>` replaced as above):

```
# OI-385 — the ground-truth parser roots a sixth or seventh degree written lower-case in a minor key one semitone above the DCML standard's reading

> STATUS IS AUTHORITATIVE IN THE INDEX (OPEN_ITEMS.md) — this file carries narrative and provenance only and is NEVER the status of record

**Rowed <DATE> (CC, `<DISPATCH>`).** The identity was measured at the INDEX before it was written: the highest row
identity `OPEN_ITEMS.md` carried was `OI-384`, neither `OPEN_ITEMS.md` nor `OPEN_ITEMS_ARCHIVE.md` carried a row
`OI-385`, and `open_items/` held no `OI-385.md`.

**The precondition was run first and its answer is recorded.** A search of `OPEN_ITEMS.md` for `_compute_root_pc`,
`#viio` and music21's minor-degree settings found no row; the one row naming `dcml_parser`, [[OI-271]], names it as
the route of a fit's ground truth in a licence question. So no row already covers this finding.

## Where the finding comes from

Found by the Cowork sitting of 2026-12-07 that derived the minor-mode numeral convention (handoff entry 1548, §2 item
5), at `tools/dcml_parser.py`; carried as Owed item 7 of the Cowork side's standing file; placed in this run by R-4's
placement list of 2026-12-15 (`records/cowork/edit_lists/placement_list_owed_and_report_findings_2026_12_15.md` §1):
the row and a read-only check, no fix, no re-measurement. The check and its expected output were written and run by
the Cowork sitting of 2026-12-15 from 21:40 (`records/cowork/pre_audit_run/item7_row_cluster_g_landing_2026_12_15.md`
§1).

## The mechanism, read at the source

`_compute_root_pc` takes the degree's semitones from the natural-minor scale, raises a lower-case `vi` or `vii` in a
minor key by one semitone, and then applies a written `#` or `b` on top. Its comment says this matches music21
(`#viio -> +0`). `_resolve_dcml_key` does the same when a local key or a tonicization target is written as a
lower-case sixth or seventh degree. Both the DCML-table path and the When in Rome path root through `_compute_root_pc`.

## The three readings it can be measured against

music21's `roman.Minor67Default` names four settings. `RomanNumeral`'s default is `QUALITY`, which raises a lower-case
sixth or seventh degree and puts a written sign on top: the parser's reading. The RomanText reader, which reads the
When in Rome files, defaults to `CAUTIONARY`, under which a `#` on a lower-case sixth or seventh degree only confirms
the raised degree. The DCML annotation reference
(`https://dcmlab.github.io/standards/build/html/reference/reference.html`, *The syntax*) reads `b` and `#` against the
local major or natural minor scale; its worked example in B♭ minor takes `#vi` as G and roots `#viio65/#vi` on F♯.
That is the setting `FLAT`.

## What the check shows

`records/cowork/pre_audit_run/item7_minor_sharp_check.py`, run by this run; its output is
`records/cowork/pre_audit_run/item7_minor_sharp_check_output.txt`, which holds every count. Part A: the parser equals
`QUALITY` on every figure tried, and `FLAT` on no lower-case sixth or seventh degree. Part B: the When in Rome files of
the regression stop's stems carry no setting line and no signed lower-case sixth or seventh degree in a minor key, and
on every sixth or seventh degree rooted in a minor key, and every such tonicization target, the parser and music21's
RomanText reading agree: the hard regression stop is not touched. Part C: the DCML tables under `tools/dcml/` write
`#vii` and `#vi` in minor keys; on every such row, and on every plain `vi` and `vii` in a minor key, the parser
disagrees with `FLAT`, and on every upper-case sixth or seventh degree it agrees. Signed lower-case sixth and seventh
degrees also stand there as local keys and tonicization targets; they are counted, not compared.

**Not established:** which measurements, graders or committed values read roots from the DCML tables through this
function, and so what any of them would become; and whether every DCML table follows the reference's reading (the
check compares the parser with the reference, not the annotators with it).

**No fix and no re-measurement**, as placed. **No apparatus declaration and no gating verdict:** a verdict is derived
from a cut and never hand-added ([[OI-319]], [[OI-336]], **D-438**). An establishment obligation (#19). **No finding
number.**

*Resolution belongs in the INDEX row; dated notes may be appended here.*
```

## 3. Item 7: the acts the dispatch carries

In this order, after the run's own register checks have passed (their place among the run's acts is the assembler's,
against the clone, §6):

1. **The identity and the precondition**, as Task 7 steps 1 and 2 of the 2026-12-06 dispatch with `OI-384` → `OI-385`,
   `OI-383` → `OI-384`, the identity pattern `^\| OI-(38[5-9]|39[0-9]|[4-9][0-9][0-9]) `, and two precondition
   searches (`-i` false): `_compute_root_pc|#viio|Minor67|sixthMinor|seventhMinor`, no hit; `dcml_parser`, exactly
   one hit, on the row beginning `| OI-271 |`. Anything else: STOP, row nothing, and report the rows.
2. **The check.** `python -I records/cowork/pre_audit_run/item7_minor_sharp_check.py . > records/cowork/pre_audit_run/item7_minor_sharp_check_output.txt 2>&1; echo "exit:$?"`,
   exit 0. If its only output is `STOP: music21 is not importable`, run it once more without `-I` (music21 may stand in
   the user's own site folder, which `-I` hides) and say so in the report. Then compare it with the expected file,
   every line but the first (the music21 version) and with carriage returns removed:
   `python -I -c "import sys; a=open(sys.argv[1],'rb').read().replace(b'\r',b'').split(b'\n')[1:]; b=open(sys.argv[2],'rb').read().replace(b'\r',b'').split(b'\n')[1:]; print('equal' if a==b else 'DIFFER'); sys.exit(a!=b)" records/cowork/pre_audit_run/item7_minor_sharp_check_output.txt records/cowork/pre_audit_run/item7_minor_sharp_check_expected.txt; echo "exit:$?"`,
   expected `equal`, exit 0. `DIFFER`: STOP, row nothing, report both files' differing lines (Block R and Block D
   state what the expected file shows and could be false). Bound declared: the expected file was made on Linux with
   music21 9.9.2; the computer's run settles it there.
3. **Before the row**, Task 7 step 4's five checks, each exit 0 (or the exits the assembler predicts at that point).
4. **The row and the detail file**, as Task 7 steps 5 and 6: the Edit tool on `OPEN_ITEMS.md`, `old_string`
   `| [detail](open_items/OI-384.md) |` (once; else STOP), `new_string` the same text, a line feed and Block R; the
   Write tool for `open_items/OI-385.md`, Block D, ending in one line feed. Line feeds only.
5. **The register checks, the gating derivation and the session-start read measurement**, as Task 7 steps 7 to 9 with
   `384` → `385` in the counts and `OI-384` → `OI-385` in the admitted changes; restore by step 10 on any STOP.
6. **The commit**, as Task 7 step 11, of exactly `OPEN_ITEMS.md`, `open_items/OI-385.md`,
   `open_items/register_check.json`, `tools/audit/nongating_apparatus_rows.json`,
   `tools/audit/session_start_read_size.json` and `records/cowork/pre_audit_run/item7_minor_sharp_check_output.txt`,
   subject exactly `record: OI-385, the ground-truth parser's reading of a sixth or seventh degree in minor, Owed item 7`.
   The script and the expected file are landed earlier, with the Cowork side's records (§5).

**What follows for the next Cowork sitting** [reading]: `tools/audit/nongating_apparatus_rows.json` is one of the three
session-start comparison files, so it changes in this run by design; the sitting that verifies the run reads it in
full and records its new size and modification time in the progress file.

## 4. Cluster G: the start-state comparison

**What it is:** the placement list §2, cluster G: the run's own start guard run compared with the committed guard
state, any difference beyond the dispatch's prediction reported, not a STOP [checked: the placement list]. **The act:**
Act 0 of the *figure* run's dispatch, carried with its script byte for byte
(`records/cc/instructions/cc_instruction_reserved_word_figure_run_2026_12_15.md` §3, Act 0, steps 1 to 3;
`cmp_guard.py`, its hash `ee0d0089cc41b0085657d42c91c9d65b3c664eff`) [checked: read at the git object], with two
changes: the committed state is the start commit's, blob `56c9c5706d79a4ae3bc5cf21ffff0595d07b3048` (`git rev-parse
8f4c24d687:tools/audit/guard_state.json`; last written by commit `8429246182`, the *figure* run's end-state record)
[checked]; and the prediction is the whole-run rebuild's (§6). Expected [reading: not run]: no difference, or the boot
pack's line, as at the *figure* run's start; the untracked records present at the start may move a tool that lists
those folders, which only the rebuild can tell.

## 5. The landing table

Every path the progress file lists under *Not yet committed*, found in the working tree on 2026-12-15 from 21:40
[checked: `git ls-files -m` on the tree, `git ls-files -o --exclude-standard` on each named folder]. **Where the
retrospective stands:** at the repository's top level, `cowork_measurement_design_phase_retrospective_2026_12_15.md`,
untracked, 32,664 bytes [checked]. None of the eight files checked for carriage returns has one (the five modified
files, the retrospective and the two surfaces) [checked by script]; the others are the assembler's to check.

Modified, tracked (5): `records/cc/instructions/cc_instruction_applier_run_lighter_2026_11_30.md`,
`records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`,
`records/cowork/handoff/cowork_rules_and_plan_in_force.md`, `records/cowork/progress.md`,
`records/cowork/rulings/cowork_rulings_log.md`. Not landed: `tools/audit/claude_md_finer_archive.json`, listed as
modified and not touched (the progress file, *Carried*).

Untracked (29 now):
- top level (1): `cowork_measurement_design_phase_retrospective_2026_12_15.md`;
- `ratification_surfaces/` (2): `cowork_measurement_design_close_surface_2026_12_15.md`,
  `cowork_pre_audit_cleanup_surface_2026_12_15.md`;
- `records/cowork/measurement_design_retrospective/` (11): `extract_i_rulings_user_words.py`,
  `extract_i_rulings_user_words.txt`, `extract_ii_progress_errors.py`, `extract_ii_progress_errors.txt`,
  `extract_iii_iv.py`, `extract_iii_report_stops_findings.txt`, `extract_iv_set_aside_lines.txt`,
  `sources_commit.txt`, `sources_progress_versions.txt`, `sources_reports.txt`, `sources_surfaces.txt`;
- `records/cowork/edit_lists/` (4): `added_text_check.py`, `added_text_check_established_2026_12_15.md`,
  `edit_list_gathered_specification_fixes_third_2026_12_15.md`,
  `placement_list_owed_and_report_findings_2026_12_15.md`;
- `records/cowork/reserved_words/` (6): `five_words_sort_2026_12_15.md`, `five_words_sort_2026_12_15.tsv`,
  `remaining_words_count.py`, `remaining_words_count_2026_12_15.md`, `remaining_words_sample_2026_12_15.md`,
  `remaining_words_sample_2026_12_15.tsv`;
- `records/cowork/pre_audit_run/` (5): `decisions_register_acts_2026_12_15.md`, `tool_fixes_2026_12_15.md`,
  `item7_minor_sharp_check.py`, `item7_minor_sharp_check_expected.txt` and this file; with the dispatch's own record
  if the assembler puts one here.

**Blobs** are not given here: several of these files change before the run (this progress file, the standing file,
and whatever the assembling sitting lands). The sitting that assembles the dispatch takes every blob after its own
last landing, as the *figure* run's §2 check 7 did. The counting script lands at its present blob before the tool
fixes' commit changes it (`tool_fixes_2026_12_15.md` §1).

## 6. For the assembling sitting

Still to do: the dispatch assembled from the three portions, modeled act for act on the *figure* run's dispatch; and
the whole run rebuilt on a clone to predict the end guard state, the start-state comparison of §4 and the register
checks' exits at the row's place (§3 step 3). Two points this portion leaves to it: whether the item-7 check's output
file, committed in the row's commit, is read by any guard tool [not checked]; and the order of the row's commit among
the run's other commits (after the tool fixes and the application, so that its register checks see the final
`OPEN_ITEMS.md` and decisions register) [reading].
