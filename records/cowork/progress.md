# Progress — the one current-state file (replaces the numbered handoff entries; overwritten each time)

The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git.

## State (2026-12-09, written by the Cowork sitting that verified the landing run of `e14fdd300e` and wrote chapter 1's Academia questions)

- **The landing run of 2026-12-09 (third) is verified at the git objects.** Commits `e14fdd300e` (the landing) and
  `b077755083` (the report) each recompute to their own hash, in one parent chain from the start commit `d1c4378fbf`,
  subjects as the instruction gives them. The landing commit changes exactly the four files expected (the granularity
  surface added; this file, the standing file and the rulings log modified); the report commit the report alone;
  neither touches `tools/`. No regeneration commit, as the report says. The five landed files equal their committed
  blobs on disk (`blobhash.py`). `refs/heads/master` and `refs/remotes/origin/master` both read `b077755083…` (the
  local refs; GitHub itself was not read). The report was read in full; it agrees with the objects.
- **No end-state commit was made, correctly:** `tools/audit/guard_state.json` on disk is blob `b9b74ce522…`, unchanged
  since the start commit. This is the third run to meet Owed item 15.
- **Chapter 1 was judged not to fit this sitting, and was not begun.** Its statements (which corpora qualify; how an
  annotation's labels are reconciled with ours, conventions 2 and 8; what each corpus's key column means) rest on the
  corpora's annotation standards, which are external sources not yet checked at the source. Literature questions go to
  Academia first (the retrospective's §3 item 1), so deriving now would put load on unchecked sources (#18). A whole
  derivation was also more than this sitting's remaining context could carry safely.
- **Chapter 1's four Academia questions are written** in `reading_pass/academia_question_queue.md`, under *Waiting to be
  sent*: (1) what the DCML standard and RomanText say they label (span, global and local key, which modes a key label
  may name, applied chord against change of key, what is not annotated); (2) which *When in Rome* analyses are native
  and which converted, and how conversion was checked; (3) how the DCML corpora and *When in Rome* were reviewed and
  corrected; (4) how published studies grade a modal reading against a major/minor key annotation. Annotator agreement
  is not asked again: Academia's question 1 answered it (Batch 27), and it serves chapter 4. The text was checked by a
  fresh reader (a Sonnet subagent given only the text); its points on unexplained context, a slip in question 2's list
  of sources, an assumption in question 4 and a clash between "question 1" of the two sets were fixed.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- **This sitting wrote two files to the disk, not yet in git:** this file, and the question queue (modified). The
  landing run lands both.
- The sitting ran on `claude-opus-5-5`. Container-side: `gitobj.py`, `treediff.py` and `blobhash.py` run with
  `python3 -I`, read-only searches, edits on container copies. No device-shell call was made.

## The step in hand and its progress

The measurement-design phase: its standing reads and its cut are ruled; no chapter is written yet. Chapter 1 (the
ground truth) waits on Academia's answers to the four questions above. When they are back, one sitting routes them (a
batch of `reading_pass/research_sorting.md`, as Batches 27 and 28 did, with the quotation check by script) and, as its
size allows, derives chapter 1 under the standing-reads ruling "A": it reads the ten ruled grading conventions
(`docs/rules/gate_and_preset_policy.md` lines 175 to 313) and the independent sources first (the answers, checked at
the source where a statement rests on them; `EMPIRICAL_FINDINGS_LEDGER.md`), writes its statements and their defense,
and only then opens the rest of today's measurement design and compares, each difference a finding for the user. Its
other reads are the standing-reads surface's §1 (the phase definition's §3.5 and §3.8 at lines 326 to 347 and 385 to
394; `docs/score_inventory.md` at the corpora concerned; `cowork_design_doc_template.md` and
`docs/rules/conventions.md`). The new specification file's name and form are that sitting's to propose with chapter 1.

## Next

1. **Claude Code, model Sonnet,** runs the standing landing run,
   `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`. Expected landing set: this file and
   `reading_pass/academia_question_queue.md` (each modified). Expected and not a STOP: the end-state guard run may
   again reproduce the committed `guard_state.json`, so that no end-state commit exists (Owed item 15).
2. **The user sends the four questions to Academia** (the text below the line under *Waiting to be sent* in the queue
   file, unchanged), marks them sent with the date, and places the answers where Academia's earlier answers went
   (`C:\s\ms-antigravity\academia_chat_2026_12_04\`, or a folder beside it).
3. **Then a new Cowork sitting, model `claude-opus-5-5`, with `C:\s\MS` and `C:\s\ms-antigravity` connected:** verifies
   item 1's landing at the git objects; routes Academia's answers; then judges out loud whether chapter 1 fits in its
   remaining capacity, and if so derives it (as *The step in hand* says), or else hands over. Its first message states
   the model it runs on; if that is not `claude-opus-5-5`, it says so before any work.
4. **Carried:** the standing file's §4 and its Owed list, items 14 and 15 among them.

## Who does what

Now, in this order:

1. Open ONE NEW Claude Code session in `C:\s\MS`. **Choose the model `claude-sonnet-5-5` in the model picker before
   you paste anything.** Then paste:

   ```
   Read and execute `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
   ```

2. Wait for its closing message.
3. Send the four questions to Academia (Next, item 2). This can be done while step 1 runs; it changes no file in
   `C:\s\MS`. Mark them sent in the queue file only after step 1's closing message.
4. When Academia's answers are back, connect BOTH `C:\s\MS` and `C:\s\ms-antigravity` to ONE NEW Cowork session.
   **Choose the model `claude-opus-5-5` in the model picker before you paste anything.** Then paste:

   ```
   Read and follow C:\s\MS\records\cowork\progress.md: do item 3 of its "Next" section. Academia's answers to the four chapter 1 questions are in <the folder where you placed them>. Make the device-info call first. Allowed in the container on staged copies: read-only searches; tools\audit\stretch_verify\gitobj.py, blobout.py, blobhash.py and treediff.py, run with python3 -I; pdftotext and a python3 -I script for the quotation check; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

This file is this session's handover. This Cowork session is read only from now on.
