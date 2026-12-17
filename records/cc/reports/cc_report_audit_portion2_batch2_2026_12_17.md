# CC report — the audit's blind pass over its second portion, run 2 of 9: batch 2 (the joint estimator's primitives), 2026-12-17

Instruction: `records/cc/instructions/cc_instruction_audit_portion2_batch2_2026_12_17.md`. Run by Claude Code on Opus
(`claude-opus-5-5`), one session, no subagent. Every verdict and finding was written by this session.

## 1. Start, and the first checks

- **Start time** (`date -Iseconds`): `2026-12-17T18:33:45+01:00`. **Python** (`python --version`): `Python 3.14.3`.
- **Check 1, the banner:** it records the fresh reader's check ("Fresh reader's check: RECORDED, 2026-12-17"). Passed.
- **Check 2, the start commit:** `git rev-parse HEAD` and `git rev-parse origin/master` both gave
  `cbc28200f4d4d36784eca542418dff3874e5b73f`; `git log -1 --format=%s` gave `report: the audit's blind pass over the
  second portion, run 1 of 9, 2026-12-17`. Passed. **The start commit is `cbc28200f4d4d36784eca542418dff3874e5b73f`.**
- **Check 3, this instruction's blob** (`git hash-object -w`): `6ed133c0c8b13a836c94e1373d39d6af4403a83c`.
- **Check 4, the pinned blobs** (each command in its own call):
  - `tools/audit/specaudit/portion2_rows.csv`: `git rev-parse HEAD:<path>` `1a8b205142ffeb1a10b481cba766a1dc2582f888`,
    `git hash-object` `1a8b205142ffeb1a10b481cba766a1dc2582f888`. Passed.
  - `records/cowork/audit_portion2/p2_batch_check.py`: `git rev-parse HEAD:<path>` `4107e606d520f38d239362cfe75707de4a80981f`,
    `git hash-object` `4107e606d520f38d239362cfe75707de4a80981f`. Passed.
- **Check 5:** `git ls-files -m -- src/` and `git ls-files -o --exclude-standard -- src/` both listed nothing. Passed.
- **Check 6:** `tools/audit/specaudit/portion2/batch2/` did not exist (the Read tool reported "File does not exist" for
  the folder path; a Glob for `tools/audit/specaudit/portion2/batch2/**` found nothing). Passed. See §5 on how this was
  checked.
- **Check 7:** an empty folder made in the session's scratch area; the check script on it printed
  `p2_batch_check: [Errno 2] No such file or directory: '…\\verdicts.csv'` and exited 2. Passed.

## 2. The check script, and the freeze commit

Command: `python -I records/cowork/audit_portion2/p2_batch_check.py --repo . --commit HEAD --batch 2 --out tools/audit/specaudit/portion2/batch2`.

The first run reported one problem (`PROBLEM verdicts.csv:243 a disagreement must name a finding of kind DISAGREEMENT`):
the row of `noteCategory` (jointprimitives.cpp:279) carried the class `MISSING` beside its ABSENT finding F-2-6. The
row's `disagreement` cell was set to `NONE`, the finding kept, and the script was run again. Its output, verbatim:

```
COUNT verdict code - 3
COUNT verdict code SURVIVES 93
COUNT verdict constant - 30
COUNT verdict constant DEAD 7
COUNT verdict constant ESTABLISHED 116
COUNT verdict constant UNFIT 5
COUNT verdict derived PUBLISHED 36
COUNT verdict premise ASSUMPTION 5
COUNT verdict premise FACT 67
COUNT verdict premise RULED 13
COUNT verdict premise UNCLEAR 1
COUNT tag_check CONFIRMED 343
COUNT tag_check WRONG:L3 33
COUNT disagreement BOTH-RIGHT-DIFFERENTLY 4
COUNT disagreement CODE-WRONG 45
COUNT disagreement NONE 327
COUNT finding ABSENT 1
COUNT finding DISAGREEMENT 22
COUNT finding TAG 1
p2 batch 2 check: rows 376 of 376, statements 0 of 0, searches 0, remainder 0, findings 24, problems 0
```

Exit code 0. **The freeze commit is `1164da958a75541e9aa8798a6958962095a1de06`** (exactly the two tables), pushed to
`origin`; `git rev-parse HEAD` and `git rev-parse origin/master` both gave it.

## 3. The findings, in one line each (the tables carry them whole)

Each is a proposal for the Cowork side's adjudication. Several were reached through a batch row's consumers and lie
mainly in files of later batches (the decoder, the adapter, the record, the fact adapter); they are written where the
batch's rows met them, and a later run may meet them again.

- F-2-1 (CODE-WRONG): the record file's declared mode is read as a weighted prior (`declared_mode`, 1.0 in the SELECTED
  vector), against L2-S17's last sentence.
- F-2-2 (CODE-WRONG): the signature prior acts on the first segment only, not at each notated signature change (L2-S17).
- F-2-3 (CODE-WRONG): the cadence features are computed inside L2 from the notes, with a fixed four-beat window, not read
  from L1's cues (L2-S47, L2-S37).
- F-2-4 (CODE-WRONG): the tonality is a pitch class and its spelling a fixed map (pcToFifths, pcKeyName); in C# minor
  every note's spelling bin is chromatic; the signature key is never found for 7 sharps, 6 flats or 7 flats (L2-S1 (ii),
  L2-S6, L2-S32).
- F-2-5 (CODE-WRONG): chord membership is unspelled (L2-S10, L2-S32).
- F-2-6 (ABSENT, MISSING): no per-event assignment (chord tone or elaboration with its relation) in the reading (L2-S1
  (iv), L2-S8, L2-S10, L2-S23).
- F-2-7 (CODE-WRONG): the emission's within/outside split of non-members, held back by the span-content-term Ruling 2
  beside L2-S32.
- F-2-8 (CODE-WRONG): an applied chain of depth two is unmappable (L2-S5).
- F-2-9 (CODE-WRONG): all three augmented sixths get the Italian content (L2-S4 (iv), chord-vocabulary Ruling 1).
- F-2-10 (CODE-WRONG): the Neapolitan and the augmented sixths carry no root or factors, so no figure (L2-S4 (iii), (v)).
- F-2-11 (CODE-WRONG): a ninth figure makes the ninth a member (chord-vocabulary Ruling 2 beside L2-S4); unreachable in
  production today.
- F-2-12 (BOTH-RIGHT-DIFFERENTLY): an unaltered VII/VI of a diminished quality in minor is read raised, where §0 writes
  #VII/#VI.
- F-2-13 (CODE-WRONG): the decided chord carries no figure (inversion-free vocabulary) (L2-S1 (iii), L2-S28).
- F-2-14 (CODE-WRONG): tonalities are pruned to six per segment by pitch-class overlap before scoring (L2-S2, L2-S20).
- F-2-15 (CODE-WRONG): chords whose root does not sound are dropped before scoring (L2-S10, L2-S2).
- F-2-16 (BOTH-RIGHT-DIFFERENTLY): the tonality-change cost is the counted circle-of-fifths table that OQ-L2-3 still
  holds as one candidate (L2-S34 (i)).
- F-2-17 (CODE-WRONG): the record publishes weighted content scores as rivals (L2-S45, L2-S40).
- F-2-18 to F-2-21 (CODE-WRONG): comments calling live code dormant (labelclass.h:38; jointtables.h:29, 43;
  jointembeddedartifacts.h:66, 74; jointadapter.h:41 and jointnotationproducer.cpp:40).
- F-2-22 (CODE-WRONG): the comment at jointprimitives.h:181 says t1OutcomeParent and t3EntryParent return nothing for
  BASE; they return 'BASE'.
- F-2-23 (TAG): the literals of the file-scope unit S:jointprimitives.cpp at lines 298-305 and the declarations of
  S:jointprimitives.h at 135, 142 and 147 (the check script's `COUNT verdict constant - 30` and `COUNT verdict code - 3`)
  answer to L3 (the spelled root and the post-decision key spelling); they go to the
  L3 portion.
- F-2-24 (CODE-WRONG): L2's segment summary carries the root pitch class as a field (L2-S27).

## 4. Act 7's blobs, checked before this report (`git hash-object`, each in its own call)

| Path | Expected | On disk | Match |
|---|---|---|---|
| `records/cowork/rulings/cowork_rulings_log.md` | `fc4e7ed977382effe8290d16b8172b5f3c819058` | `fc4e7ed977382effe8290d16b8172b5f3c819058` | yes |
| `records/cowork/progress.md` | `0b6ad288a5805701037022a8749fe0cffe0a6074` | `0b6ad288a5805701037022a8749fe0cffe0a6074` | yes |
| `records/cowork/audit_withholding/withholding_requirements.tsv` | `249490598151eba05e3c3f0c8be671b8c2af682b` | `249490598151eba05e3c3f0c8be671b8c2af682b` | yes |
| `records/cowork/audit_portion2/withholding_settlement_batch1_2026_12_17.md` | `3a9f19baba438b904d8726453902cf52dfd6c1b9` | `3a9f19baba438b904d8726453902cf52dfd6c1b9` | yes |
| `records/cc/instructions/cc_instruction_audit_portion2_batch2_2026_12_17.md` | first check 3: `6ed133c0c8b13a836c94e1373d39d6af4403a83c` | `6ed133c0c8b13a836c94e1373d39d6af4403a83c` | yes |

None of the five was opened.

## 5. Files opened or listed outside §2's reads, and the conditions of the session

- **No file under `tools/` or `records/` was opened before the freeze commit** except those §2 names: the row list, the
  check script (run, not read), and, for rule 2's tag check only, `tools/audit/specaudit/tag_table.csv` and
  `unit_tag_table.csv` (one Grep for `joint/jointprimitives`; `outside_unit_tag_table.csv` gave no hit).
- **Two touches of folders outside `src/`, for first check 6:** a `ls` of `tools/audit/specaudit/portion2/batch2` was
  refused by the session's hook and did not run; the check was then made with the Read tool on the folder path ("File
  does not exist") and a Glob for `tools/audit/specaudit/portion2/batch2/**` (no files). All three happened on
  2026-12-17 during the first checks, after the start time (18:33:45, `date -Iseconds`) and before the freeze commit
  (18:56:23, `git log -1 --format=%cI`); the exact minute was not recorded. The Grep for rule 2's tags ran over `tools/audit/specaudit/` with the filter `*tag_table.csv`, which selects
  among that folder's files by name; it returned hits only from the two tables named above.
- **Grep output saved by the tool:** the Grep of the row list for batch 2 was long, and the tool wrote its output to a
  file under the session's tool-results folder, which was then read; it is the Grep's own output, not a repository file.
- **Declared, not established (principle 24, second paragraph):** the session started with the harness's automatic
  context, which included `CLAUDE.md` (a boot read) and the user's auto-memory index (`MEMORY.md` under the user's
  `.claude` folder), loaded by the harness, not opened by this session. Its lines name earlier work on the legacy chord
  analyzer and the joint estimator's key wiring; none names a finding of this batch's files. Whether that context
  shaped any verdict cannot be checked from inside the session; the bound is declared here.
- After the freeze commit, `docs/rules/self_check.md` and `DEFECT_TYPES.md` were read (act 5), as the instruction orders.

## 6. The self-check (act 5): what it finds, the tables unchanged

Done on the two tables as committed, against the principles, the conventions, `docs/rules/self_check.md` and
`DEFECT_TYPES.md` read whole. **No table was changed.** What the self-check would send to an open-items row is listed
here instead.

1. **Spelling (conventions: American English).** `findings.csv`, F-2-6's text, writes "neighbour" in its list of
   relations. I would now write "neighbor". A Grep of both tables for the usual British forms found no other instance.
2. **The ABSENT finding's row (jointprimitives.cpp:279, `noteCategory`).** Its `disagreement` cell is `NONE` beside
   F-2-6, as the check script requires; the class `MISSING` lives in `findings.csv`. The instruction's "a finding of kind
   ABSENT with its class" is met there; the row's `NONE` should not be read as agreement with L2-S1 (iv), L2-S8, L2-S10
   and L2-S23.
3. **Duplicated derivations (DT-6, DT-3), written in reasons but not as findings.** familyKeyOf re-derives
   LabelClass::family().key() from a string; splitByPipe repeats classFromKey's split; pythonMod repeats normalizePc for
   modulus 12; keyCollectionMask builds the same collections as majRelColl/minRelColl in absolute form; the raised sixth
   and seventh (9, 11) are stored at chordRoot (120, 122), keyCollectionMask (435, 436) and minRelColl (88:7, 88:8); the
   major scale is stored both as kMajScale (57) and in majRelColl (87); cofDistance is defined both here and in the legacy
   keymodesequence.cpp:62. None disagrees with an L2 statement, so none is a DISAGREEMENT; under principle 6 each is a
   candidate for an open-items row, which this run cannot write.
4. **Never-fires on the production path (DT-7), written in edges only.** memberPcs's ninth branch (256-257);
   relationCell's 'inv' arm (619); frameworkAndRoot's raw-label branch (180); t3EntryParent's figure arm (569);
   WeightVector::get's absent-name arm (44); the redundant arms t1OutcomeParent:559 and t3EntryParent:574. These are
   claims read at the code (the decoder's classes are inversion-free; classFromKey never sets the raw flag); P4's
   counters would establish them.
5. **Silent failure (the DT-23 shape, in production code).** selectedWeights ignores the JSON parser's error string, so
   a malformed embedded snippet would yield an all-zero weight vector with no error; buildTables reports `loaded` true
   with empty tables when a key is missing. Written in the rows' edges only; I would now raise each as a finding.
6. **A reason that asserts more than was read.** jointweights.cpp:44's literal (DEAD) says only a hand-built vector
   "(tests)" reaches the default; I did not check that any test builds one. I would now say only that no production
   lookup can read it.
7. **The DEAD verdicts rest on a bound.** jointweights.cpp:36, 44, 51 and 58 and jointweights.h:45 are DEAD because
   src/ reaches identityWeights only from tests. The instruction counts the batch tool's joint options as production, and
   its source under `tools/` was not read; if a joint diagnostic option of that tool uses the identity vector (the
   comment calls it "the mandated generative-baseline ablation arm"), those five verdicts would change. The bound is in
   each row's reason.
8. **Loose attachments.** F-2-20 (a comment at jointembeddedartifacts.h:74) is attached to the literal at h:67, and
   F-2-18 to the declaration at labelclass.h:45, because no row of those files is the comment itself; the rows' own code
   is not what the findings fault.
9. **The UNCLEAR row (jointtables.cpp:98).** Whether every back-off level maps to one distribution in the committed
   tables was checked only on the part of the embedded bytes read; a full comparison over the four embedded artifacts
   would settle it.
10. **pcToFifths' literals.** The five accidental pitch classes are UNFIT and the five natural ones ESTABLISHED; the
    natural ones too exclude Fb and Cb, so a Cb-major piece would meet F-2-4's defect at B. I would keep the split and
    name that edge in the natural rows.
11. **Anchors (DT-12).** The line numbers cited in the tables were spot-checked against the code during and after
    writing; no wrong anchor was found among those checked, and not every one was rechecked.
12. **Known types met again.** F-2-18 to F-2-21 are instances of DT-27 (jointadapter.h:41 is already its founding
    instance); F-2-23 is DT-21; F-2-1, F-2-2, F-2-5, F-2-8 to F-2-11 and F-2-13 to F-2-15 have the shape of DT-22.

## 7. What did not happen

No source file, test, golden, tool, specification or record was edited; no build, test or measurement ran; no statement
was located (run 9's work); no branch's fires were counted (P4); `STATUS.md` was not updated; no open-items row and no
decisions-register entry was written, and the open-items index was not read; no verdict was changed after the freeze
commit. Paths modified or untracked at the start and not this run's were left alone and not opened.
