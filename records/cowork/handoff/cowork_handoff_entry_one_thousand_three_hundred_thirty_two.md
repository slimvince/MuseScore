# Cowork handoff entry 1332 — 2026-11-30 — THE FIRST APPLIER RUN STOPPED AT ACT 3; ITS TWO COMMITS ARE VERIFIED AT THE OBJECTS; THE STOP IS LEFTOVER STALENESS FROM THE `CLAUDE.md` SPLIT, NOT CAUSED BY THE LANDING

**The current entry point.** Entry 1331 is superseded as entry point and stands otherwise. The rules and the plan in
force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`; this sitting added one paragraph to its §6
item 2 and removed nothing. The user's words, the files staged and the shell use are in the log beside this entry.
**[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]** means this sitting's
inference.

## 1. State

- **Git** [checked, at `.git/HEAD` and the two reference files]: `ref: refs/heads/master`; `refs/heads/master` and
  `refs/remotes/origin/master` both read `105b1839e826ca927f3b19b0da82845b0ccd34ef` (the run's report commit).
- **`CLAUDE.md`** 162,011 bytes, 1795952985242; **`CLAUDE_ARCHIVE.md`** 34,353 bytes, 1795952985242 [checked at the
  listing].
- **Session-start read values** [checked at the listing; equal to entry 1331 §1, so nothing was read in full]:
  `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md` 120,603 / 1794081137207;
  `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416.
- **Unamended:** the L3 file, 220,485 bytes, 1795385040971 [checked at the listing]. The edit list was NOT applied.
- **No Claude Code run is in progress.** Claude Code's closing message said the run stopped as its report says.
- **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **Claude Code's report was read in full** (`records/cc/reports/cc_report_applier_run_edit_list_l3_act_first_surface_9_2026_11_30.md`)
   [checked]. It reports acts 1 and 2 done, and a STOP at act 3: `gen_defense_share.py --check` and
   `gen_per_session_reading.py --check` exited 2; `gen_evidence_pin_membership.py`, `gen_session_start_read_size.py` and
   `gen_l3_outgoing_population.py` exited 1; `gen_status_batch_bound.py` exited 0. No writing run, no regeneration, no
   act 4 to 8. Its five departures are declared; none bears on the commits.
2. **The landing commit `7184dbed8a6a2f0a039f87411db83f28366d455e` holds** [checked with `gitobj.py`, every object's
   hash recomputed]: parent `500e20b16ac6836f1f396835c6ad62cf71ff707d`; subject exactly H6's with `<N>` = 1331, then a
   `Co-Authored-By` line (declared departure 3). Its tree compared with the start commit's tree gives exactly 85
   changes, equal one for one to H6 as the edit list's §0 states it: 48 handoff files (1308 to 1331 with logs), 17
   ruling records, 17 surface files, the standing instruction and the edit list, all added; and
   `records/cowork/handoff/cowork_rules_and_plan_in_force.md` modified, `2b71572b…` to `12d03371…`. Nothing else. The
   committed instruction is `2ea96098…` and the committed edit list `80908521…`, equal to Claude Code's pins and to the
   working-tree files.
3. **The report commit `105b1839e826ca927f3b19b0da82845b0ccd34ef` holds** [checked the same way]: parent the landing
   commit; subject exactly §4 item 11's stopped-run form; one path added, the report, blob `bbcb06a9…`, equal to the
   working-tree file. There is no regeneration, act-4, application or end-state commit.
4. **The cause of the two exit-2 stops lies in the start commit, not in the landing** [checked at the objects and at
   the two tools' code]:
   - The start commit `500e20b1…` is the `CLAUDE.md` split. Against its parent `32579802…` it changes `CLAUDE.md` and
     `CLAUDE_ARCHIVE.md` and adds `tools/audit/claude_md_split_2026_11_29.json`, and nothing else. It regenerated no
     audit artifact.
   - `gen_defense_share.py` stops (its line 343) when its authored end-anchor table, kept in the tool itself, does not
     have one anchor per marked clause of `CLAUDE.md` read at the committed tree. Table 34, clauses 23.
   - `gen_per_session_reading.py` stops (its lines 622 to 630) when the session-start read measured from `CLAUDE.md`
     differs from `tools/audit/session_start_read_size.json`. Measured 229,735, saved 238,325.
   - Every one of the landing's 85 paths is under `records/` or `ratification_surfaces/`; none is `CLAUDE.md` or under
     `tools/audit/`. So both stops already held at `500e20b1…`.
   - [reading] The three exit-1 results most likely have the same cause; not checked.
   - Why the checking sitting (entry 1331) did not see it [checked]: it compared against `tools/audit/guard_state.json`,
     modification time 1795910534873, earlier than the split commit (1795953049); none of act 3's six tools is among
     that file's thirteen failing tools.
5. **Capacity and degradation, judged out loud:** the verification fitted; no degradation tell noticed.

## 3. The next step

**The standing file §6 item 2, continued: repair the split's leftover staleness, then rerun.** Under the user's rule of
2026-09-22 this is staleness, fixed without asking him. A new Cowork sitting (the writing side) establishes from the
record, before writing anything:
- (a) the re-authored end-anchor table for `gen_defense_share.py` against `CLAUDE.md` at `500e20b1…`; the tool says the
  table is re-authored by the writing side, never patched by Claude Code;
- (b) which artifacts need a writing run on account of the split, starting with the three exit-1 tools and
  `session_start_read_size.json`;
- (c) how that goes to Claude Code. As written, the standing instruction's act 3 admits a moved artifact only where
  every moved field is caused by a landed path, so a rerun as it stands would stop again [checked at act 3's text].
  Either a short separate run first, or a change to the instruction; [reading] the record may settle which.
- (d) the edit list's header for the rerun: H2 must name the new start commit, and H6's landing is already done. Any
  correction to the two landed files keeps the former wording beside it.

A sitting that did not write the repair checks it before the user hands anything to Claude Code (as for entry 1331).

**Carried, for the user, not acted on:** as entry 1327 §3.

## 4. Who does what, in this order

1. **Nothing goes to Claude Code now.** No dispatch exists for the repair yet.
2. **THE USER opens ONE NEW Cowork session** in the Project `C:\s\MS`, with the folder `C:\s\MS` connected, and gives it
   exactly this text. Nothing needs attaching.
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_thirty_two.md. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, and a read-only python3 -I reading staged copies; writing only in the container; nothing else in any shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
3. **That session** does §3. Only the session that writes and checks a dispatch tells the user what to give Claude Code.
4. **This session is read only** once this entry is landed (the user's rule of 2026-10-14).

**If the user overrules any of this or changes the order, the session follows him.**
