# The readers of the six regenerated files, checked at the code — 2026-12-05

> **What this file is.** The check, at the code, of Codex's draft
> `reading_pass/external_drafts/codex_review_and_sources_2026_12_03/readers_of_six_files.md` (an untrusted source, a
> pointer only), made by the Cowork sitting whose handoff entry is 1447 under the user's ruling "B" of 2026-12-05,
> 08:51. The six files are those rewritten by commit `aece897ab3`: `specification_document_set.json`,
> `l0_l1_outgoing_population.json`, `l3_outgoing_population.json`, `session_start_read_size.json`,
> `defense_share.json` and `per_session_reading.json`, all in `tools/audit/`. Every verdict below was read at the tool's
> working file, staged from `C:\s\MS` on 2026-12-05. **What it does not establish:** that the draft found every reader.
> Under ruling "B" that is the next Claude Code run's search, compared against the list in §2; a reader that search finds
> and §2 does not hold, or a listed reader it does not find, stops the run. No algorithm or documentation is changed by
> this file.

## 1. The verdict on the draft

**All 22 routes the draft gives hold at the code**: each named tool reads the named file in the way the draft says, and
the draft's statement of each tool's guard status agrees with `tools/audit/gen_guard_state.py`. Some of the draft's line
numbers were not each re-read; the evidence below is what was.

## 2. The checked list: which readers a rewrite of each file can make out of date

**A. A rewrite of the file's bytes makes the reader's committed output out of date (content-dependent, running guards):**

| Reader | File | Evidence at the code | Guard |
|---|---|---|---|
| `gen_period_stratum_split.py` | `specification_document_set.json` | `IN_DOCSET` (line 136); parses `the_document_set` (311–312) and writes `"sha256": sha256_of(IN_DOCSET)` (409). So **any** byte change moves its output, even with the member list unchanged. | registered `--check` (`gen_guard_state.py` 189) |
| `gen_per_session_reading.py` | `session_start_read_size.json` | `committed = json.loads(read("tools/audit/session_start_read_size.json"))` (626); stops if `at_the_tree.total_characters` differs from its own measurement (627–630). `read` is the working file (`at_tree`, `gen_session_start_read_size.py` 243–248). | registered `--check` (780) |

**B. The reader uses only the member list of `specification_document_set.json`; its output moves only if the members
move (running guards):**

| Reader | Evidence at the code | Guard |
|---|---|---|
| `gen_l0_l1_outgoing_population.py` | `SPEC_SET` (71); `load_specification_document_set` returns the `member` paths (299–312); the member list copied into its output (487–490) | registered `--check` (228) |
| `gen_l3_outgoing_population.py` | imports `load_specification_document_set` (101–108); uses it at 279 and by path membership (379, 627–629) | registered `--check` (927) |

**C. Imports another generator's code and never opens the JSON; a rewrite of the JSON alone changes nothing:**
`gen_l2_outgoing_population.py` and `gen_l3_outgoing_population.py` import functions of the L0/L1 generator (89–96;
101–108); `gen_defense_share.py` imports `gen_session_start_read_size` (120, used at 393–396); `gen_per_session_reading.py`
imports `gen_session_start_read_size` and `gen_defense_share` (158–159, used at 625 and 850). No read in these tools names
`l0_l1_outgoing_population.json` or `defense_share.json`, and `gen_defense_share.py` names
`session_start_read_size.json` only in its own text, never in a read. The L2 and L3 tools' term searches read the prose
classes of `artifact_inventory.json`; whether a class holds one of the six was not checked here, and is the next run's
search.

**D. Not run by the guard runner:**
- `gen_l2_outgoing_population.py` — a HISTORICAL RECORD (`gen_guard_state.py` 1320–1326, the user's ruling "C" of
  2026-10-14); its artifact stays as committed, so it is not to be regenerated.
- `gen_ratification_surface_set.py` — NOT RUN, no verify-only mode (940–945); it walks the tree (188–216) over `.md`,
  `.json`, `.py` and `.txt` files (87) and so counts all six as text.
- `check_reference_map.py` — not registered in `gen_guard_state.py` at all; a one-off check of a named report, run with a
  report blob and path as its two arguments (803–807), which walks the whole repository and reads every file as text
  (193–213, 134–155). Its committed output is a record of that report, not a measurement kept current.

## 3. The question entry 1432 §2 item 5 left open

Whether any of the 13 guards already failing also reads one of the six: **in the committed `tools/audit/guard_state.json`
(83 runs, 13 FAIL), every tool in §2 A and B, and the generators of the six files, is PASS; none of the 13 failing tools
is on the list** [checked at the staged file]. That file is the guard state as committed before `aece897ab3` [reading:
`gen_period_stratum_split.py` is PASS there]. Whether a failing tool reads one of the six by a route the draft missed is
the next run's search (the header above).

## 4. What the next Claude Code run carries from this file [reading, for the sitting that writes the dispatch]

1. Before its other acts: `gen_period_stratum_split.py --check` (expected to fail), then its writing form, admitting only
   the movement of `the_document_set.sha256` from `bc7cac66…` to `b65a3932…` (entry 1432 §3 item 2).
2. A search of `tools/` for every reader of the six files, its result compared row by row with §2; any difference stops
   the run and is reported, nothing regenerated on its account.
3. `gen_l2_outgoing_population.py` is not run in its writing form (§2 D).
