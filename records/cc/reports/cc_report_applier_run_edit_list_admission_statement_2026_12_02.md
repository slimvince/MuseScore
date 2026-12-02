# Report — the applier run on `edit_list_admission_statement_2026_12_02.md` (2026-12-02)

Run by Claude Code under `records/cc/instructions/cc_instruction_applier_run_lighter_2026_11_30.md` (route C). Every
value below was read at its object in this session; the command or tool is named beside it (order (iii)). Nothing is
copied from the instruction or the header as a result.

## 1. First checks, pins, session-start read, landing set

- **Check 0, the banners.** The instruction's banner (Read tool) records its latest correction by entry 1425 and,
  after it, a check by entry 1426, which wrote no part of it. `python tools/audit/changed_paths.py` → exit 0, output
  read with the Read tool: 399 changed path records. The one file under `records/cowork/edit_lists/` untracked or
  modified: `records/cowork/edit_lists/edit_list_admission_statement_2026_12_02.md` (untracked). Its banner (Read tool,
  lines 1–53) records its writer as entry 1424 and a check by entry 1425, which wrote no part of it. Both checks present.
- **Check 1, the start time.** `date -Iseconds` → `2026-12-02T22:35:55+01:00`.
- **Check 2, the tip** (Read tool). `.git/HEAD` → `ref: refs/heads/master`; `.git/refs/heads/master` and
  `.git/refs/remotes/origin/master` → `f16ecec683f008919580f34ce5a2cee09c6e37ea`. **Start commit:** that hash.
- **Check 3, the pins.** The instruction was read (the session's first tool call) before it was pinned, as its §1
  check 3 provides; declared. `git hash-object -w` on the instruction → `384d2eafa2575d4524455530028de450481fccf2`; on
  the edit list → `048b657d719d638061fc67864c6d68b0aae76a4e`. (The edit list's banner cites its landed blob as
  `56051baefd…` from entry 1424's log; it was taken before entry 1425 added its check line, so a different blob now is
  what that addition gives. There is no expected pin value; recorded, not a STOP.)
- **Check 4, the working tree** (from check 0's output).
  - No file under `records/cowork/handoff/`.
  - No untracked file under `records/cowork/rulings/` or `ratification_surfaces/`.
  - Under `records/cc/instructions/`: the instruction (tracked, modified → landing set); the task-3 stretch-9 file
    (untracked, not landed, not touched). The landing-run instruction is not listed. No other file.
  - No other file under `records/cowork/edit_lists/`.
  - Other untracked paths: only those the instruction lists as expected (`Claude outputs/`, `Codex research inventory/`,
    `docs/research_papers/desktop.ini`, `docs/research_papers/polyph9-release/`, `docs/research_papers/rowe`, the two PDFs
    under `external resarch summary/`, `scratch_artifacts/…`, `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`).
    None other.
  - Tracked modifications listed: the instruction, and `tools/audit/claude_md_finer_archive.json`. For the latter,
    `git hash-object` → `1df4f20771b6782cbb965c293db4d445bc7ec892`; `git ls-tree f16ecec683… -- …` → `100644 blob
    1df4f20771b6782cbb965c293db4d445bc7ec892`; equal, so not a modification. **Recorded set of tracked modifications:**
    the instruction alone.
  - **Landing set, path by path:** `records/cowork/edit_lists/edit_list_admission_statement_2026_12_02.md`;
    `records/cc/instructions/cc_instruction_applier_run_lighter_2026_11_30.md`.
- **Check 5, the target files** (`git rev-parse f16ecec683…:<path>` and `git hash-object <path>`, each in its own call):
  `FRAMEWORK.md` → `a5d0dc266cc844114d07695ab4fbe08eae53b477` both; `cowork_derived_specification_l2_2026_10_10.md` →
  `bba490c50a9b1e963b59ed971b960fc648c5fd68` both; `CLAUDE.md` → `14d07eb47acd1b9c194d8459f30a7bf7fa10d7bf` both. All
  equal H4's start blobs.
- **§2 item 3, the session-start read**, by the four-step route, each command in its own call:

  | File | (1) rev-parse = hash-object | (2) `git cat-file -s` | (3) Grep `\r$` count | (2)+(3) | H3 size | Verdict |
  |---|---|---|---|---|---|---|
  | `STATUS.md` | `ff151de4e3ada8c213dc080e794438a093c357c1` both | 12041 | 0 | 12041 | 12,041 | equal, not read |
  | `DECISIONS.md` | `262c97c150468dd674368ff5b53ebc98ac5762d0` both | 119831 | 772 | 120603 | 120,603 | equal, not read |
  | `tools/audit/nongating_apparatus_rows.json` | `1cfc1ff9eecc1b74ba3d7084dc2a53e77b6721df` both | 175423 | 2643 | 178066 | 178,066 | equal, not read |

  The modification time was not read; declared, a check narrower than H3's on the time field.
- `DEFECT_TYPES.md` read whole (Read tool). `CLAUDE.md` in context as the project memory file; not read again.
- **Repeated before act 1:** `.git/refs/heads/master` and `.git/refs/remotes/origin/master` (Read tool) →
  `f16ecec683f008919580f34ce5a2cee09c6e37ea`; `git hash-object` on the instruction → `384d2eafa2…` and on the edit list →
  `048b657d71…`, each equal to its pin.

## 2. The landing commit and act 2

- **Landing commit:** `163c5d3982f1d603eb7be575a91c8daa1d07fbc9`, subject `record:
  edit_list_admission_statement_2026_12_02.md landed for its applier run, with the ruling records and surfaces not yet
  in git`. Pushed; `.git/refs/remotes/origin/master` (Read tool) → `163c5d3982…`. `git show --stat 163c5d3982…` → the
  instruction (40 lines, `++-`) and the edit list (269 insertions); 2 files, nothing else.
- **Act 2.** `changed_paths.py` → exit 0, 397 records; no untracked file under `records/cowork/rulings/`,
  `records/cowork/edit_lists/` or `ratification_surfaces/`; tracked entries listed: `tools/audit/claude_md_finer_archive.json`
  alone, which check 4 established as equal to its start-commit blob — so the tracked-modification set is the recorded
  set less what act 1 landed (empty).
- `--check` exit codes, each in its own call: `gen_status_batch_bound.py` 0; `gen_evidence_pin_membership.py` 0;
  `gen_session_start_read_size.py` 0; `gen_defense_share.py` 0; `gen_l3_outgoing_population.py` 0;
  `gen_per_session_reading.py` 0. No artifact rewritten; no regeneration commit.

## 3. Act 3

H8: NO.

## 4. Act 4

- **(a) To a copy.** The three H4 files copied to `<scratchpad>/run/R`; `git hash-object` on the copies →
  `a5d0dc266c…`, `bba490c50a…`, `14d07eb47a…` (H4's start blobs). Applier exit 0. Printed output:

  ```
  edit 1  FRAMEWORK.md  lines 2 -> 10  occurrences 1  at line 177
  edit 2  FRAMEWORK.md  lines 2 -> 2  occurrences 1  at line 764
  edit 3  FRAMEWORK.md  lines 1 -> 8  occurrences 1  at line 792
  edit 4  FRAMEWORK.md  lines 1 -> 25  occurrences 1  at line 844
  edit 5  cowork_derived_specification_l2_2026_10_10.md  lines 1 -> 3  occurrences 1  at line 1491
  edit 6  cowork_derived_specification_l2_2026_10_10.md  lines 1 -> 3  occurrences 1  at line 1562
  edit 7  cowork_derived_specification_l2_2026_10_10.md  lines 1 -> 3  occurrences 1  at line 1645
  edit 8  cowork_derived_specification_l2_2026_10_10.md  lines 1 -> 3  occurrences 1  at line 1740
  edit 9  CLAUDE.md  lines 1 -> 3  occurrences 1  at line 20
  file FRAMEWORK.md  before a5d0dc266cc844114d07695ab4fbe08eae53b477 175199 bytes 2307 LF  after ac073d5293ea034edcccfb98068dd419f74ccb64 178733 bytes 2346 LF
  file cowork_derived_specification_l2_2026_10_10.md  before bba490c50a9b1e963b59ed971b960fc648c5fd68 218121 bytes 2430 LF  after 4649056173649f55758c6f2d320e2771fb65c7bd 218913 bytes 2438 LF
  file CLAUDE.md  before 14d07eb47acd1b9c194d8459f30a7bf7fa10d7bf 162011 bytes 1868 LF  after 60d00376c00d133e2b673982aacf8f95e48f4093 162239 bytes 1870 LF
  checks C1=True C2=True C3=True C4=True
  outcome applied
  ```

  JSON report, whole:

  ```json
  {
   "edit_list": {"path": "records/cowork/edit_lists/edit_list_admission_statement_2026_12_02.md",
                 "blob": "048b657d719d638061fc67864c6d68b0aae76a4e", "size": 14367},
   "base_folder": "C:/Users/vince/AppData/Local/Temp/claude/33b99727c7387ed1/ffe923cd-8f19-404f-81c4-9ddc84d82d70/scratchpad/run/R",
   "outcome": "applied",
   "refusal": null,
   "files": [
    {"path": "FRAMEWORK.md",
     "before": {"blob": "a5d0dc266cc844114d07695ab4fbe08eae53b477", "size": 175199, "line_feeds": 2307},
     "after":  {"blob": "ac073d5293ea034edcccfb98068dd419f74ccb64", "size": 178733, "line_feeds": 2346}},
    {"path": "cowork_derived_specification_l2_2026_10_10.md",
     "before": {"blob": "bba490c50a9b1e963b59ed971b960fc648c5fd68", "size": 218121, "line_feeds": 2430},
     "after":  {"blob": "4649056173649f55758c6f2d320e2771fb65c7bd", "size": 218913, "line_feeds": 2438}},
    {"path": "CLAUDE.md",
     "before": {"blob": "14d07eb47acd1b9c194d8459f30a7bf7fa10d7bf", "size": 162011, "line_feeds": 1868},
     "after":  {"blob": "60d00376c00d133e2b673982aacf8f95e48f4093", "size": 162239, "line_feeds": 1870}}
   ],
   "edits": [
    {"number": 1, "file": "FRAMEWORK.md", "current_text_lines": 2, "new_text_lines": 10, "occurrences": 1, "line": 177},
    {"number": 2, "file": "FRAMEWORK.md", "current_text_lines": 2, "new_text_lines": 2, "occurrences": 1, "line": 764},
    {"number": 3, "file": "FRAMEWORK.md", "current_text_lines": 1, "new_text_lines": 8, "occurrences": 1, "line": 792},
    {"number": 4, "file": "FRAMEWORK.md", "current_text_lines": 1, "new_text_lines": 25, "occurrences": 1, "line": 844},
    {"number": 5, "file": "cowork_derived_specification_l2_2026_10_10.md", "current_text_lines": 1, "new_text_lines": 3, "occurrences": 1, "line": 1491},
    {"number": 6, "file": "cowork_derived_specification_l2_2026_10_10.md", "current_text_lines": 1, "new_text_lines": 3, "occurrences": 1, "line": 1562},
    {"number": 7, "file": "cowork_derived_specification_l2_2026_10_10.md", "current_text_lines": 1, "new_text_lines": 3, "occurrences": 1, "line": 1645},
    {"number": 8, "file": "cowork_derived_specification_l2_2026_10_10.md", "current_text_lines": 1, "new_text_lines": 3, "occurrences": 1, "line": 1740},
    {"number": 9, "file": "CLAUDE.md", "current_text_lines": 1, "new_text_lines": 3, "occurrences": 1, "line": 20}
   ],
   "checks": {"C1": true, "C2": true, "C3": true, "C4": true}
  }
  ```

  (Whitespace of the JSON compacted here; content as read.) `git hash-object` on the changed copies →
  `ac073d5293…`, `4649056173…`, `60d00376c0…` = H4's expected blobs. Changed files exactly H4's three. Matches H5.
- **(b) To the working tree.** Applier exit 0. Printed output identical, line for line, to (a)'s. JSON report identical
  to (a)'s except `"base_folder": "."`. `git hash-object` on the three working-tree files → `ac073d5293…`,
  `4649056173…`, `60d00376c0…` = H4's expected blobs.
- **(c)** `changed_paths.py` → exit 0, 400 records; tracked entries: `CLAUDE.md`, `FRAMEWORK.md`,
  `cowork_derived_specification_l2_2026_10_10.md`, and `tools/audit/claude_md_finer_archive.json` (the set act 2 left, its
  blob equal to the start commit's). No path ending `.apply_edit_list.tmp`.
- **(d)** `.git/refs/heads/master` (Read tool) → `163c5d3982…`. `git rev-parse 163c5d3982…:<path>` → the three H4 start
  blobs. `git diff 163c5d3982… -- <the three files>` read whole (Read tool). Added and removed lines:
  - **`CLAUDE.md`** (after principle #6), added:
    - `   *How #6 reads beside parallel methods behind the one entry to inference is homed at \`FRAMEWORK.md\` §8.7 (Ruling 4`
    - `   of \`records/cowork/rulings/cowork_rulings_2026_12_02_principle_six_sitting.md\`; a pointer, never a copy).*`
  - **`FRAMEWORK.md`, C-4:** removed `two places.`; added `two places. Two methods' readings of one question, each
    carrying its method's name, are two facts with one producer each` / `(§8.7).` / blank / the six-line amendment note
    `**★ AMENDED ON THE USER'S RULING OF 2026-12-02, WITH THE FORMER WORDING PRESERVED IN PLACE (#12.)** Ruling 2 of …
    **THE FORMER WORDING WAS:** the constraint as it stands above without its last sentence, the one beginning *"Two
    methods' readings of one question"*; nothing else in it was removed or reworded.`
  - **`FRAMEWORK.md`, §7 bullet:** removed `- **A reading of a span** carries the tonality, the chord, the per-note
    chord-tone assignment, and a` / `  mass.`; added `- **A reading of a span** carries the tonality, the chord, the
    per-note chord-tone assignment, a mass,` / `  and the name of the method that produced it (§8.7).`
  - **`FRAMEWORK.md`, after §7's existing note:** added the six-line amendment note `**★ AMENDED ON THE USER'S RULING OF
    2026-12-02, …** … **THE FORMER WORDING WAS:** the bullet on a reading of a span, *"carries the tonality, the chord,
    the per-note chord-tone assignment, and a mass."*; no other bullet was changed.` and a blank line.
  - **`FRAMEWORK.md`, §8:** added §8.7 — the paragraph `**8.7 One entry to inference; more than one method may stand
    behind it.** The product has one entry to inference. Behind it, more than one method, or more than one building
    block, may be admitted, even where their readings exclude each other. Every published reading carries the name of
    the method that produced it. Until a measurement decides how readings from different methods are weighed, masses
    are compared only between readings of the same method. Each method is bound by the product-wide rules (among them,
    no language model in the product) and by the guiding principles, and not by another method's own design statements.
    At present the only method specified is the one the derived L0 to L3 specifications state.`; the paragraph `Any
    future combination of readings from different methods converts them through a fitted, declared map (rule U3 of
    \`cowork_confidence_contract.md\`: two confidences are compared only within one class and one declared frame). It
    also accounts for the evidence the methods share, so that one piece of evidence is not counted once per method.`;
    the paragraph `Parallel methods are compatible with #6. Each method's named reading is its own fact. A parallel
    method reads the facts the lower layers publish and does not re-derive them. A building block two methods share is
    implemented once.`; and the eight-line note `**★ ADDED ON THE USER'S RULINGS OF 2026-12-02 (#12.)** … The third
    paragraph is Ruling 4's sentence word for word. **THE FORMER WORDING WAS:** none; this section ended at 8.6, and
    nothing in 8.1 to 8.6 was removed or reworded. **Left open, for the whole-architecture coherence review:** whether a
    parallel method may span several layers, and how such a method sits with principle #7 (Ruling 2 of the
    research-protection record).` No removed lines.
  - **`cowork_derived_specification_l2_2026_10_10.md`**, four additions of two lines each, one at the end of the notes
    beside L2-S35, L2-S36, L2-S38 and L2-S40: `- *Beside L2-S3x (cowork_rulings_2026_12_02_research_protection_sitting.md,
    Ruling 2).* This statement governs` / `  our current method. A method admitted under \`FRAMEWORK.md\` §8.7 is not bound
    by it.` No removed lines.
  - Totals (`git show --stat` of the application commit): 52 insertions, 3 deletions over the three files.

## 5. The application commit

`30754a4635de07e95ffab0f84644e4f9a99216e9`, subject H7's exactly. Pushed; `.git/refs/heads/master` and
`.git/refs/remotes/origin/master` (Read tool) → `30754a4635…`. `git show --stat` → `CLAUDE.md` 2 `++`, `FRAMEWORK.md` 45,
`cowork_derived_specification_l2_2026_10_10.md` 8 `++++++++`; 3 files, modified, nothing else.

## 6. Departures, declared

1. The pre-pin read of the instruction (its §1 check 3 provides for it).
2. §2 item 3's route does not read the modification time; narrower than H3 on that field.
3. The `git show --stat` verifying the application commit was run as `git show --stat HEAD~0` rather than with the
   explicit hash; the hash it printed, `30754a4635…`, equals both ref files read with the Read tool immediately before.
   Every other git object query in the run named its commit by explicit hash.
4. The JSON report's whitespace is compacted in §4 above; its content is unchanged.

No recommendation is written anywhere in this run.

## 7. The self-check

Re-read: the diff of the three target files (`<scratchpad>/run/apply_diff.txt`, whole). No artifact was regenerated
and no one-off act ran, so no other file was changed by this run apart from this report.

- **`CLAUDE.md`.** (1) Principles: #6 — a pointer to §8.7, explicitly "never a copy"; #10 — doc changed by a ratified
  list in its own commit; #14 — one revertible commit. (2) Conventions: American English, no invented labels;
  music-theory words — none used in a non-musical sense. (3) Citations: names the ruling record, which exists (Glob).
  (4) File-tools rule: all reads by the file tools or git object queries. (5) Uncertainty: no comparison made. DEFECT_TYPES:
  DT-12 — `FRAMEWORK.md` §8.7 resolves (Grep, line 846). No violation found.
- **`FRAMEWORK.md`.** (1) #12 — each change carries a note giving the former wording; §8.7's third paragraph restates
  the relation to #6 without copying #6's text. (2) American English in all added lines ("normalised" appears in
  `cowork_derived_specification_l2_2026_10_10.md` context lines, not in added text, and was not changed). Music-theory
  words: "reading", "mass", "method", "building block", "measurement" — none collides; "score" not used bare in added
  text. (3) References resolve: `cowork_confidence_contract.md` carries `U3` (Grep, 1 hit); the three 2026-12-02 ruling
  records named exist (Glob); the edit list exists at the named path. (4)/(5) as above. DEFECT_TYPES: DT-12 checked; DT-11
  — no measurement number added; DT-3/DT-6 — no duplicated statement introduced (C-4's sentence points at §8.7, which
  states the rule). No violation found.
- **`cowork_derived_specification_l2_2026_10_10.md`.** Each two-line note sits as the last note beside its statement,
  before the next statement's heading (L2-S36 at 1495, L2-S37 at 1566, L2-S39 and L2-S41 follow, per the diff); the
  named `FRAMEWORK.md` §8.7 and ruling record resolve. Same five items: no finding. No violation found.
- The content of the edits was not judged (instruction §0); only its conformance as above.

## 8. Values read and where

All values above carry their command or tool at the point they appear: hashes by `git hash-object`, `git rev-parse`,
`git ls-tree`, `git cat-file -s` and the ref files read with the Read tool; counts by the Grep tool and by
`changed_paths.py` output read with the Read tool; applier output and reports by the Read tool; times by `date -Iseconds`.

## 9. Times

Start `2026-12-02T22:35:55+01:00`; just before this report `2026-12-02T22:37:58+01:00`; difference 2 min 3 s.
