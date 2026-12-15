# The pre-audit run's decisions-register acts and item 8's test: each act exactly, rebuilt on a clone, for the dispatch to carry

> Cowork, 2026-12-15, the session started 21:11 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, at `refs/heads/master` = `8f4c24d687…`. **What this file is:** the second portion of the pre-audit
> run's dispatch (the standing file §4 item 3), beside the first, `records/cowork/pre_audit_run/tool_fixes_2026_12_15.md`.
> It settles the dispatch's form (§1), reconciles the third gathered list's one-off act H8 with the regeneration rule
> of the standing file §2 item 4 (§2), carries Owed item 18's re-aim with its placement's wording brought up to date
> (§3), adds one act the list's Edit 15 makes necessary (§4), predicts what these acts do to the decisions-register
> guards (§5), and gives Owed item 8's test (§6). **Algorithm: none.** Records, generated register files, the
> backbone's coordinates and the order of work only. **Not checked by another sitting yet**; the dispatch's checker
> checks it with the dispatch.
> **Labels.** [checked] read or run at the object by this session; [relayed] taken from a record not re-read at its
> source; [reading] this session's inference.

## 1. The dispatch's form: self-contained

The plan has one Claude Code run before the audit (the standing file §4 item 3). The lighter route C instruction
bars tool edits and open-items rows (its §0) [checked], and this run makes both (Owed items 7, 14 and 17, and the
counting script's fix); the landing instruction lands only the Cowork side's records. Using the two would take three
runs and a repair dispatch, against the one run and against *"Claude Code is used rarely"* (the standing file §2,
the user's ruling of 2026-12-02, 23:50) [reading]. So the dispatch is self-contained, as the *figure* run's was
(`records/cc/instructions/cc_instruction_reserved_word_figure_run_2026_12_15.md`, which follows its checked
predecessor act for act and was rebuilt whole on a clone before handover) [checked: its banner]. The two corrections
made today to the route C instructions enter it as acts of its own: what the application makes stale is regenerated
and committed in the run (Owed item 6), and an end guard run that reproduces the committed `guard_state.json`
commits nothing (Owed item 15). The two instructions stay as standing files for later runs.

## 2. H8 and the regeneration rule, reconciled

The third list's H8 regenerates the decisions register after Edits 1 to 5 change
`tools/audit/decisions/backbone_decisions.json`; the regeneration rule asks the same of every derived file the
application makes stale. They are one act here, done once, after §3 and §4 have also changed the backbone, so that
the register is generated from the backbone's final state. **Order in the run:** apply the list → §4's script → §3's
re-aim (writing form) → `python -I tools/audit/decisions/gen_decisions_register.py` (writing form) → its `--check`
passes. Proposed commits: the application commit of the twelve H4 files (the backbone at `d30724b971…`); then one
commit of the backbone and the six regenerated group files. The other derived files the edits make stale (for
example `tools/audit/specification_document_set.json`, as in the *figure* run) are the end-state prediction's, which
needs the whole run rebuilt (§7).

## 3. Owed item 18: the re-aim, and its placement's wording brought up to date

The placement list says: `reaim_home_anchors.py --check` first, the writing form *"only if `--check` names exactly
D-253 and D-254, else stop"*. **That wording is stale** (a staleness fix of our own record, the user's rule of
2026-09-22): at the start commit `--check` already names five drifted anchors, D-253 and D-254 and also D-268, D-269
and D-601 in `cowork_confidence_contract.md` (drift +18), as the committed `tools/audit/guard_state.json` at
`8f4c24d687` records [checked: the committed guard state and the clone's run agree]. After the list is applied (with
Edit 10 as the user ruled it at 21:36) and §4's script has run, `--check` prints exactly these 15 lines [checked]:

~~~
  D-200: docs/rules/conventions.md:255-257 -> docs/rules/conventions.md:262-264   (drift +7)
  D-203: docs/rules/conventions.md:265-267 -> docs/rules/conventions.md:272-274   (drift +7)
  D-204: docs/rules/conventions.md:276-278 -> docs/rules/conventions.md:283-285   (drift +7)
  D-253: docs/rules/conventions.md:371-389 -> docs/rules/conventions.md:385-403   (drift +14)
  D-254: docs/rules/conventions.md:414-421 -> docs/rules/conventions.md:436-443   (drift +22)
  D-268: cowork_confidence_contract.md:36-48 -> cowork_confidence_contract.md:54-66   (drift +18)
  D-269: cowork_confidence_contract.md:83-85 -> cowork_confidence_contract.md:101-103   (drift +18)
  D-277: cowork_engage_arc_plan.md:102-107 -> cowork_engage_arc_plan.md:107-112   (drift +5)
  D-278: cowork_engage_arc_plan.md:108-117 -> cowork_engage_arc_plan.md:113-122   (drift +5)
  D-279: cowork_engage_arc_plan.md:69-72 -> cowork_engage_arc_plan.md:74-77   (drift +5)
  D-311: cowork_engage_arc_plan.md:148 -> cowork_engage_arc_plan.md:153   (drift +5)
  D-539: cowork_engage_arc_plan.md:131-137 -> cowork_engage_arc_plan.md:136-142   (drift +5)
  D-568: cowork_engage_arc_plan.md:155-173 -> cowork_engage_arc_plan.md:160-178   (drift +5)
  D-601: cowork_confidence_contract.md:89-101 -> cowork_confidence_contract.md:107-119   (drift +18)
anchors drifted: 14
~~~

**The act:** `--check` must print exactly those lines, else STOP; then the writing form, which re-aims all 14 (the
tool has no per-entry option: its usage, the file's lines 29 and 30 at the git object) [checked]; then `--check`
prints `anchors drifted: 0`. A home anchor is a coordinate, so the act is documentation only. R-5's bar on re-aiming
line numbers reaches specification text, not the decisions register's anchors (the third list's Edit 10) [checked].

## 4. An act Edit 15 makes necessary: five coordinates into `cowork_engage_arc_plan.md`

Edit 15 adds five lines after line 6 of `cowork_engage_arc_plan.md` (R-7's banner paragraph, at the home the surface
names). The backbone holds authored judgments on that file's heading *"The stages (in principle order)"* by its
line, 19, in four places (the document's `section_kind` and the `home_section` of D-278, D-279 and D-311), and D-376's
`home_section` names its delegation as `cowork_engage_arc_plan.md:44` [checked: found by script on the backbone at
`c0b0c9844c…`]. Without a change, `gen_retired_subject_moves.py --check` (passing at the start) exits 1 and
`gen_home_classification.py --check` (failing at the start) changes its failure: both stop on *"cowork_engage_arc_plan.md:
no heading at line 19 (a section-kind judgment points at it)"*; with only the heading judgments moved,
`gen_home_classification.py --check` still gains one line, D-376's delegation [checked: the clone]. Three retired
entries carry the same delegation; they are history and stay. The script below, run after the list is applied and
before §3's re-aim, moves the heading judgments to line 24 and D-376's delegation to line 49; with it both tools give
their start output [checked]. Documentation only: a staleness fix of coordinates our own edit moves.

~~~python
import json, sys
# python -I engage_reaim.py <backbone>: the authored coordinates into cowork_engage_arc_plan.md that the run's banner
# edit (five lines added after line 6) moves and that a guard re-derives: the four judgments on the heading
# "The stages (in principle order)", line 19 -> 24, and D-376's delegation, line 44 -> 49. History (retired entries) untouched.
p = sys.argv[1]
b = open(p, "rb").read()
h_old, h_new = b'"heading_line": 19,', b'"heading_line": 24,'
d_old, d_new = b'"delegation": "cowork_engage_arc_plan.md:44",', b'"delegation": "cowork_engage_arc_plan.md:49",'
if b.count(h_old) != 4 or b.count(d_old) != 4:
    sys.exit(f"STOP: {b.count(h_old)} and {b.count(d_old)} occurrences, 4 and 4 expected")
out = b.replace(h_old, h_new).replace(d_old, d_new, 1)
j = json.loads(out)
live = {d["id"]: d for d in j["decisions"]}
assert live["D-376"]["home_section"]["delegation"] == "cowork_engage_arc_plan.md:49"
assert all(e["the_entry"]["home_section"]["delegation"] == "cowork_engage_arc_plan.md:44"
           for e in j["retired_entries"]["entries"][119:122])
open(p, "wb").write(out)
print("re-aimed 5 coordinates")
~~~

Its blob, with one line feed after its last line: `6970cd5d389c847a2c4e06bd7d8a6aec8b25da90` [checked]. The first
occurrence of the delegation string is D-376's [checked: the script's assertions].

## 5. What these acts give

[checked: the clone, after the list, §4, §3 and the regeneration in that order]

| File | Blob at `8f4c24d687` | Blob after |
|---|---|---|
| `tools/audit/decisions/backbone_decisions.json` | `c0b0c9844c2b9b6bb64ca12b377d81cd37e7185f` | `a7289b8ac45766d0f0bd0284ee012bc3dc03e17b` (2,760,146 bytes, 22,560 line feeds) |
| `decisions/group_A.md` | `b061680b88ca85cb457a891d745f9de9cf4fcde2` | `f59d1408796f444b3b4799e558e999f52ff7c300` |
| `decisions/group_C.md` | `64af18d7b162059fcd68e5e3469822fea844a7f4` | `7a64d8a2f95796368cbadd12d26c17afff214010` |
| `decisions/group_I.md` | `8c8cb09873880863d1fed3a2acb0f9478440e8cb` | `204ca5f545711dc676f6364962fabc8634a73abc` |
| `decisions/group_J.md` | `20df17a1f6a90f1a82e3ea49ce564be27453630d` | `91bb09785a46fb4ccf2f5edfa8cfeb1d7fdd0663` |
| `decisions/group_S.md` | `6913666234bad27f8a1830add476093f24c032c8` | `84e8d38f634e65c76443304c4f1b477491bc47e9` |
| `decisions/group_T.md` | `657a83836a119d37fb44ded17bf45270ddb98b57` | `8322ed13ba48699b13561421254cbeccadae6af0` |
| `DECISIONS.md` | `f12b0e2d209ad80da26d715209682f1b80897a56` | unchanged, so the session-start value H3 is unaffected |

The generator prints *"wrote 20 files: DECISIONS.md (the index, 772 lines) + 19 group files under decisions/ (477
decisions)"*; its `--check` then prints *"the register matches the data (20 files: the index + 19 group files)"*,
exit 0. `gen_cluster_dispositions.py --verify` then prints *"verbatim quotes found at their cited home: 473/477"* and
*"cited line numbers correct: 467/467"*, still exit 1: the four quotes not found are D-195, D-249, D-546 and D-639,
cited to lines of `CLAUDE.md` beyond its 175 lines, as at the start (the third list's H8 expected 473 [relayed]).

**The decisions-register guards:** the 19 guard runs that `guard_state.json` holds for a tool under
`tools/audit/decisions/` or naming `DECISIONS.md` were run on the clone at the start and after these acts. Exactly two
move: `gen_cluster_dispositions.py --verify` (468/477 and 457/462 at the start, as above after; exit 1 both) and
`reaim_home_anchors.py --check` (five lines at the start; `anchors drifted: 0` after; exit 0 both). The other 17 give
the same exit, stdout and stderr at both ends [checked].

**Bounds.** The clone is a sparse checkout of the central repository at `8f4c24d687` (the top-level files,
`docs/rules/`, `tools/audit/`, `decisions/`, `open_items/`, `records/cowork/rulings/`, `records/cowork/handoff/`), on
Linux with Python 3.13, every file with line feeds only, the standing file copied in at blob `639d30e921…`. At its
start, three of the 19 runs did not reproduce the committed guard state (`gen_decisions_filter.py --check`,
`gen_decision_clusters.py --check`, `gen_phase1w_legacy_verification.py --check`); the cause is not established, and
none of the three moved between the clone's two ends. The user's computer writes `DECISIONS.md` and the group files
with carriage returns (`git ls-files --eol`: `w/crlf`) [checked]; the blobs above are git's, as `git hash-object` gives
them there. The whole run's rebuild settles these (§7).

## 6. Owed item 8's test

The placement: *"one test, whether the guard refuses `Get-Item` on a repository path today, the result reported"*.
The act, in its own call: `powershell.exe -NoProfile -Command "Get-Item STATUS.md"; echo "exit:$?"`. Expected: the
project's shell hook refuses it, since `tools/audit/shell_read_guard.py` lists `get-item` among the PowerShell reading
commands it refuses on a repository path [relayed: the lighter instruction's check of 2026-12-02]. Either result is
reported with the hook's or the command's whole output, and neither is a STOP; what follows from it is the audit's.

## 7. For the dispatch writer, still to do

Item 7's read-only music21 check and its open-items row; cluster G's start-state comparison; the landing of every
file under *Not yet committed* in the progress file, with this file and the rulings log as now changed; the dispatch
assembled from the two portions; and the whole run rebuilt on a clone, as the *figure* run's was, to predict the end
guard state. The third list's Edit 10 now stands as the user ruled at 21:36, its banner and §1 item 4 saying why.
