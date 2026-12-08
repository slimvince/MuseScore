# Cowork handoff entry 1587 — 2026-12-07 — THE SECOND RESUME RUN HOLDS AT THE OBJECTS; THE APPLIER'S EXTENSION IS VERIFIED; THE INSTRUCTION FOR THE RUN THAT APPLIES BOTH LISTS GOES TO A NEW SITTING FOR CAPACITY

**The current entry point.** It takes over from entry 1586, whose §3 step 2 it did as far as the verification. The
rules and the plan are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`, under the leaner method (its §2
item 32). **[checked]** read or run at the object; **[reading]** this sitting's inference.

## 1. State

- **The current commit** [checked at the refs and the commit object]: `ca85dd90c0b65bbe3b0b27374c47d3a5805c58b7`,
  `origin/master` the same. It is the second resume run's end-state guard commit.
- **Session-start values** [not re-measured this sitting; reading]: no commit of the run touched `STATUS.md`,
  `DECISIONS.md` or `tools/audit/nongating_apparatus_rows.json` (every changed path is listed in §2 item 1), so entry
  1586's values stand: 12,041; 120,603; 178,409.
- **Landed by this sitting, not in git**, each staged back and compared by SHA-256 (values in the log): the standing
  file (one *Added* line under Next, two dated notes on two Owed items, the trailer); this entry and its log.
- **No Claude Code run is in progress.** Model `claude-opus-5-5`; no sign that it was not sufficient.

## 2. What this sitting established

1. **The run's commits hold what its report says, and no other path** [checked: every object's SHA-1 recomputed with
   `gitobj.py`, the trees walked down to each changed path]. The chain is `f163efee… → 9e26a33a… → 64af6235… →
   d3a355ea… → e10ac4ac… → 3eeae8a4… → ca85dd90…`:
   - `9e26a33a…`: the three regenerations, at the blobs the dispatches pinned (`28e0d49d…`, `83db930c…`, `343bb793…`);
   - `64af6235…`: `apply_edit_list.py` `03821fa3…` and `README.md` `32315099…` modified, `test_apply_edit_list.py`
     `4a175860…` added — the earlier dispatch's act 4 (a) blobs;
   - `d3a355ea…`: the seven Cowork files, six added and the standing file modified, each committed blob equal to the
     file on disk, and each file's SHA-256 equal to the value entries 1585 and 1586 recorded in their logs;
   - `e10ac4ac…`: `tools/audit/per_session_reading.json` alone, `343bb793…` → `01bab0dd…`;
   - `3eeae8a4…`: the report alone, its blob equal to the file on disk, read whole;
   - `ca85dd90…`: `tools/audit/guard_state.json` alone, `af6fdde9…` → `66ee9b58…`.
   Claude Code's closing message agrees with the report and was treated as unverified.
2. **The extra regeneration commit was ordered, not a departure** [checked]. The first resume dispatch's act C, second
   bullet, orders the earlier dispatch's act 3 after the landing and a regeneration commit with exactly that subject if
   an artifact was rewritten. The two blobs were compared: `the_population_count` 1793 → 1797, the three newest handoff
   files now entries 1585's log and 1586 with its log, at `d3a355ea…`, their characters 1402, 7118 and 1487 (each
   counted on the landed file), and every total up by 2,029 = 10,007 − 7,978. Every moved field comes from the four
   handoff files the landing added; nothing else moved.
3. **The guard file's 14 changed lines** [checked: the two blobs compared]. They come from commits before the start
   commit, not from this run's acts: the OI-384 row (383 → 384 rows; 247 → 248 open rows), the session-start read
   229,962 → 229,975, the ruling records the landing `a3085e91be…` added (319 → 335), and `gen_withheld_family_reading.py`
   now pinned (the committed `evidence_pin_membership.json` at the start already counted 9 tools carrying a pin
   constant). Act E's comparison holds at the objects: `unclassified_candidates` empty at both; run 78, passing 65,
   failing 13 at both; the same failing tools in the same order; `gen_defense_share.py` failing at neither.
4. **The applier's extension is verified (#19)** [checked by rerunning in the container on copies]. The tests: 34 of
   34 on the committed applier; 27 of 34 on the applier at `d6f87918…`, failing exactly the seven chained cases, every
   `refuse_` case passing. Both edit lists, the joint ratification list then the second, applied in turn to copies of
   the five specification files (at their blobs on disk, equal to the start commit's): exit 0 each, `applied`, C1 to C4
   true, 63 and 61 edits each found once, `combined` as the dispatch expects, and the five files ending at the second
   list's five expected blobs. The extension's own words say nothing may rest on it until this verification; it now may.
5. **Found on our side, not fixed:** the test file our earlier dispatch ordered verbatim uses `note 1`, `note 2` and
   `note 3` as fixture text, a bare *note* in a non-musical sense (`CLAUDE.md`, the reserved-word convention). It is
   committed; correcting it is a small commit of its own, for any later run that touches the test file [reading].
6. **The task of entry 1586 §3 step 2's second half was not started**, for capacity (the standing file §2 item 5): the
   instruction for the run that applies both lists. Its first job is to find every generator under `tools/audit/` whose
   output the five specification files feed (the folder holds about 70; this sitting did not search them), so that the
   run regenerates what its application makes stale (§2 item 23), and to trace each act through those generators'
   code, as entry 1586 §2 item 4 teaches. The user's opening message to this sitting had asked for such a trace of the
   second resume dispatch; it had already been run, so that trace was overtaken and nothing was edited.
7. **Degradation tells:** none observed this sitting.

## 3. The next step

1. **Now:** a new Cowork sitting writes, and checks by tool, the instruction for the one run that applies both edit
   lists to the five specification files (first
   `records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md`, then
   `records/cowork/edit_lists/edit_list_coherence_review_second_2026_12_07.md`), expected to reach the second list's five
   blobs (§2 item 4 above). It is an instruction written for that run, not the lighter instruction, because the lighter
   one applies and lands one list and both lists are already in git (the standing file, entry 1583's *Added* line).
   - **Before writing:** search `tools/audit/` (and the other tool folders the guard runs) for every generator that
     reads any of the five specification files, directly or through another artifact, and list them with the reading
     line at its object. Candidates to check first [reading, not established]: `gen_specification_document_set.py`,
     `gen_period_stratum_split.py` (it records that artifact's SHA-256), `gen_l0_l1_outgoing_population.py`,
     `gen_l2_outgoing_population.py`, `gen_l3_outgoing_population.py`, `gen_derivation_boot_pack.py`,
     `gen_ratified_document_check.py`, `check_reference_map.py`, `gen_defense_share.py`, `gen_session_start_read_size.py`.
   - **Trace every act** through the code of each generator the instruction orders, at the working tree and commits as
     they will be at that moment, and of `gen_guard_state.py` for the end-state run; check entry 1586 §2 item 4's lesson
     (no `--check` ordered while a file the run leaves uncommitted feeds it). This sitting's own files are landed by the
     run before any `--check`, since `gen_per_session_reading.py` stops on an untracked handoff file.
   - **Settle from the record** whether the run carries the Owed item that the next Claude Code dispatch "whatever it
     is" carries the open-items row on `tools/dcml_parser.py`'s reading of a sharp before a lower-case vi or vii in
     minor (the standing file §6, Owed); entry 1583 §2 item 3 left it out as not mechanical.
   - Reads: this entry; the standing file §2 items 5, 23 and 32, §3 item 8 and §5's four orders, and its §6 Owed items
     the run could carry; the lighter instruction `records/cc/instructions/cc_instruction_applier_run_lighter_2026_11_30.md`
     as the model of an applier run; the earlier dispatch's act 3 and act 6 (for the regeneration and guard steps); the
     generators' code at the lines that read their inputs. Model `claude-opus-5-5`.
2. **Then:** the user hands that instruction to Claude Code; a new Cowork sitting verifies the run at the objects.

## 4. Who does what

1. **Now:** connect `C:\s\MS` to ONE NEW Cowork session and paste:

   ```
   Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_five_hundred_eighty_seven.md: do the first step of its §3 that is not yet done and continue as it says. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, reading_pass\tools\part_check.py, reading_pass\tools\replay_edit_list.py, reading_pass\tools\interface_check.py, reading_pass\tools\per_file_list.py, reading_pass\tools\rival_chains.py, tools\audit\stretch_verify\apply_edit_list.py and tools\audit\stretch_verify\test_apply_edit_list.py on container copies, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

   The line is entry 1586's with the entry's name changed. Nothing goes to Claude Code from this sitting.

The log is `cowork_handoff_entry_one_thousand_five_hundred_eighty_seven_log.md`. **This session is read only** once this
entry is landed.
