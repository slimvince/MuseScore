# CC report — the audit's second pass over the second portion, run 3 of 9: batch 2 (the joint estimator's primitives) reviewed against the ten REVIEW types, 2026-12-18

Instruction: `records/cc/instructions/cc_instruction_audit_pass2_portion2_run3_2026_12_18.md`. Model: Claude Code on Opus
(`claude-opus-5-5`). No subagent was used; every hit, reading and disposition was written by this session. The pass is
not blind: it read the catalog, the blind pass's tables, the adjudication and runs 1 and 2.

## 1. Start

- Start time: `2026-12-18T10:31:58+01:00` (from `date -Iseconds` at the first command).
- Python version: `Python 3.14.3` (from `python --version`).

## 2. The first checks (§2), each with its result

1. The banner records a fresh reader's check (RECORDED, 2026-12-18), and the three rules added after run 2. **Pass.**
2. `git rev-parse HEAD` and `git rev-parse origin/master` both gave `a06b4d7fd0ce14540f060a695768b778ea7f8615`;
   `git remote -v` showed the push URL of `upstream` as `disabled`. **Pass.**
3. `python tools/audit/size_cap_check.py` printed `records/cowork/progress.md: 6924 bytes, cap 10000: within the cap` and
   `SIZE CAPS: PASS`, exit 0; `python tools/audit/upstream_push_disabled_check.py` printed `DISABLED: every pushurl of the
   remote "upstream" is "disabled".`, exit 0. **Pass.**
4. `git hash-object -w` on this instruction gave `f224bc12b47ade5d28058a63f0a3af4aadc94290` (git warned that LF will be
   replaced by CRLF in the working copy). **Recorded.**
5. `git hash-object`, one call per path: `records/cowork/progress.md` gave `db16cf894022d7e89b420670f399d581746fcd4f`, as
   the table says; the instruction's blob is check 4's. `tools/audit/changed_paths.py` listed `progress.md` as modified
   and the instruction as untracked. **Pass.**
6. `git ls-files -m -- src/` and `git ls-files -o --exclude-standard -- src/` listed nothing; both `git ls-files` calls on
   `tools/audit/specaudit/pass2_portion2/run3/` listed nothing (the folder did not exist). **Pass.**
7. The check script on an empty scratchpad folder printed `missing table catalog.csv in …` and exited 2. **Pass.**

No STOP fired. One shell command was refused by a hook (register entry D-253): a `git status`;
`tools/audit/changed_paths.py` was used instead and the refused command returned nothing. A second refused command (a
`head` on a repository file) was replaced by the Read tool.

## 3. The commits

- **The landing commit (act 1):** `be8c7b9421673478033df7f91319f28f4cd33ff9`, exactly the two paths of check 5, each
  staged by its own path (`git diff --cached --stat` showed those two and no other file). Pushed; refs agreed.
- **The freeze commit (act 5):** `b5548a68abf80e7cc13ba3ce45b306282007e3de`, exactly the three tables in
  `tools/audit/specaudit/pass2_portion2/run3/` (`git diff --cached --name-status` showed three `A` lines). Pushed; refs
  agreed.

## 4. The check script's last line, verbatim

```
p2 pass2 run 3: catalogue 10 of 27, rows 376 of 376, hits 40 (new 18), patterns 0, remainder 0, disagreements 2, problems 0
```

It exited 0 on the first run over the finished tables, and again when run after the freeze commit.

## 5. Per REVIEW type

The batch's families, from the blind pass's check output in its report (`cc_report_audit_portion2_batch2_2026_12_17.md`
§2, the `COUNT verdict` lines): 158 constants, 36 derived facts, 96 code rows, 86 premise rows (branches). A type is
answered by family only where its shape cannot occur in a row's family: DT-1 concerns premise rows; DT-2 concerns
constants; DT-6 cannot occur in a constant, which derives nothing (a branch can, so premise rows were read for it).

| Type | Read at the code | Answered by family | Hits | New | Covered |
|---|---|---|---|---|---|
| DT-1 | 86 (premise) | 290 | 2 | 2 | 0 |
| DT-2 | 158 (constants) | 218 | 1 | 1 | 0 |
| DT-6 | 218 (derived, code, premise) | 158 | 5 | 5 | 0 |
| DT-8 | 376 | 0 | 0 | 0 | 0 |
| DT-9 | 376 | 0 | 2 | 0 | 2 |
| DT-10 | 376 | 0 | 0 | 0 | 0 |
| DT-17 | 376 | 0 | 5 | 2 | 3 |
| DT-19 | 376 | 0 | 2 | 0 | 2 |
| DT-21 | 376 | 0 | 4 | 3 | 1 |
| DT-22 | 376 | 0 | 11 | 0 | 11 |

**Instances of run 1's MECHANICAL types met in review** (no `catalog.csv` line; the check allows them):

| Type | Hits | New | Covered |
|---|---|---|---|
| DT-3 | 1 (H-3-4) | 1 | 0 |
| DT-12 | 2 (H-3-9, H-3-10) | 2 | 0 |
| DT-26 | 1 (H-3-40) | 1 | 0 |
| DT-27 | 4 (H-3-7, H-3-16, H-3-38, H-3-39) | 1 | 3 (F-2-22, F-2-19, F-2-20) |

How the covered hits were matched, as in run 2: every finding of the blind pass that states an instance of a catalog
type on a batch-2 row was written as a hit covered by it, on the first row in `verdicts.csv` order that names it, its
other places in `where`. F-2-4 is written twice, as two mechanisms (the spelling term's proxy, H-3-22; the key name,
H-3-23), and F-2-23 twice, as two types (the tag, H-3-30; the co-location, H-3-31). Findings not written as hits:
F-2-12 and F-2-16 (class 4 by the adjudication; neither states a catalog type's instance; H-3-19 concerns F-2-12's
row's premise only), F-2-18 (run 1's H-1-36) and F-2-21 (§9).

## 6. Every NEW hit, with its proposed class

| Hit | Type | Row or place | What | Arm | Class |
|---|---|---|---|---|---|
| H-3-4 | DT-3 | `jointweights.cpp:30` (names at 33) | The four cadence feature names typed three times (weight list, adapter loop, decoder array). | live | 1 |
| H-3-5 | DT-21 | `jointweights.cpp:36` and 6 more rows | Tag disagreement: the identity weight vector, an ablation arm reached only by tests and two batch diagnostics, to measurement. | live | APPARATUS |
| H-3-6 | DT-17 | `jointweights.cpp:64` | `selectedWeights` ignores the parser's error; a bad snippet would give thirteen zero weights silently. | live | 5 |
| H-3-7 | DT-27 | `jointweights.h:37` | "Applied at the decoder's call sites (a later commit)": the decoder applies them now. | live | 1 |
| H-3-9 | DT-12 | `jointprimitives.h:42` | `_beat_class` listed as ported here; its port is `beatClass` in `jointfactadapter.cpp`. | live | 1 |
| H-3-10 | DT-12 | `jointprimitives.h:47` | Layer labels L2/L3/L4/L5 that FRAMEWORK §5 no longer has. | live | 1 |
| H-3-15 | DT-6 | `jointprimitives.h:135` | `keySignatureFifths` duplicates the legacy `keySignatureFifthsForKey`, as its comment declares. | live | 6 |
| H-3-18 | DT-6 | `jointprimitives.cpp:90` | `pythonMod` and an inline bit test re-implement `normalizePc` and `pcInMask` beside the included header. | live | 1 |
| H-3-19 | DT-1 | `jointprimitives.cpp:118` | The raised-degree premise is borne out by the fit tool's music21 establishment: FACT, not ASSUMPTION. | live | 7 |
| H-3-20 | DT-6 | `jointprimitives.cpp:118` | The chord root derived twice, as pitch class and as line-of-fifths spelling, its rules written in both. | live | 1 |
| H-3-21 | DT-6 | `jointprimitives.cpp:147` | `familyKeyOf` with `splitByPipe` re-derive what `classFromKey(...).family().key()` gives. | live | 1 |
| H-3-24 | DT-21 | `jointprimitives.cpp:170` and 2 more rows | Tag disagreement: `pcKeyName` also names the chord symbol's root (L3): ADD:L3. | live | APPARATUS |
| H-3-32 | DT-2 | `jointprimitives.cpp:304` | `kSigOpts`' pair order decides the published signature at an equal-distance tie, with no recorded reason. | live | 5 |
| H-3-34 | DT-6 | `jointprimitives.cpp:506` | `cofDistance` written again in the legacy `keymodesequence.cpp:62`. | live | 6 |
| H-3-35 | DT-21 | `jointtables.cpp:58` and 5 more rows | Tag disagreement: the filesystem table loader, reached only by tests and batch diagnostics, to measurement. | live | APPARATUS |
| H-3-36 | DT-1 | `jointtables.cpp:98` | The one-distribution-per-level premise is borne out by the generator: FACT, not UNCLEAR. | live | 7 |
| H-3-37 | DT-17 | `jointtables.cpp:133` | `buildTables` sets `loaded` true whatever keys are missing, against its header's contract. | live | 1 |
| H-3-40 | DT-26 | `tools/audit/gen_inventory.py:1027`, `:1054` | A class whose brace is on the next line gets no field rows: `JointTables`' 16 members, `LabelClass`'s 5. | none | APPARATUS |

Classes follow the adjudication and runs 1 and 2: class 1 for production code against a ruled standard (principle 6
for the duplicates, the code's own header for H-3-7, H-3-9, H-3-10 and H-3-37); class 6 where the second copy is on the
legacy arm and goes with it; class 5 where no specification statement or decision fixes what the code does (an
enharmonic tie's spelling; error handling of the weight load); class 7 for the two premises, where the gap the blind
pass recorded is a reading gap, the code being sound.

## 7. Verdict disagreements

| Row | Blind pass | This pass | Type | Hit |
|---|---|---|---|---|
| `jointprimitives.cpp:118:branches:1` (the minor raised-degree rule in `chordRoot`) | ASSUMPTION | FACT | DT-1 | H-3-19 |
| `jointtables.cpp:98:branches:1` (first-wins in `parseKatz`) | UNCLEAR | FACT | DT-1 | H-3-36 |

**2 disagreements over 376 rows** (the check script's count line).

- **H-3-19.** The rule is the label convention of the When-in-Rome classes the tables were counted on;
  `gen_note_tables.py` writes it in `_chord_root` (lines 115-130) and establishes the whole template mapping against the
  music21 oracle (`note_table_fit_inventory.json`, `template_mapping_establishment`: `agree` 18407, `agree_pct` 99.94,
  `tokens_checked` 18418, read by Grep at the artifact). None of the seven residual labels the artifact lists (`III+6/5`,
  `V9[b9]`, `VI2`, `III7`, `vi`, `VI7` twice) is a diminished VI or VII. By the ruling of 2026-12-16, 15:13 a condition a
  measurement bears out is FACT. F-2-12 (class 4, §0 writes the degree #VII) is not touched.
- **H-3-36.** The premise family has no UNCLEAR (FACT, THEORY, RULED, ASSUMPTION, the ruling of 15:13); the condition was
  left open by the blind pass for want of a full comparison. The generator settles it: `estimate_conditional`
  (`gen_label_tables.py:400-434`) computes each chosen level's distribution once and gives every row of that level the
  same one, the applied-relation override (`:596-601`) gives every overridden row one distribution per mode, and table
  4 and the emission table go through the same function (`:648`, `gen_note_tables.py:494`). Checked at the generator, not
  at the embedded bytes; the bound is in the hit's text.

## 8. Tag disagreements, counted apart

**Three hits, covering 16 rows:**

- **H-3-5** (7 rows: `jointweights.cpp:36`, `:47`, `:51`, `:57`, `:58`, `jointweights.h:45`, `:58`): `CONFIRMED ->
  WRONG:measurement`. The identity weight vector is, by its header, the generative-baseline ablation arm; its callers are
  tests (through `FittedAdapter`'s default arguments) and the batch tool's two identity-versus-selected diagnostics
  (`batch_analyze.cpp:3974`, `:4530`). Grep over `src/` and `tools/batch_analyze.cpp`.
- **H-3-35** (6 rows: `jointtables.cpp:58`, `:61`, `:67`, `:189`, `:195`, `jointtables.h:81`): `CONFIRMED ->
  WRONG:measurement`. The filesystem loader; callers are tests and three batch diagnostics (`batch_analyze.cpp:3951`,
  `:4114`, `:4515`), directly and through `FittedAdapter::load`; production uses `loadEmbedded`.
- **H-3-24** (3 rows: `jointprimitives.cpp:170`, `:172`, `jointprimitives.h:109`): `CONFIRMED -> ADD:L3`. `pcKeyName`
  names L2's tonality and also the record's chord-symbol root (`jointnotationrecord.cpp:231`), by the adjudication's §4,
  item 3.

The precedent for the two measurement routes is F-3-27 (the note-events loader, whose callers are tests, routed to
measurement and adjudicated in group D). **A tension to rule on:** the adjudication's §1 calls the two joint
diagnostics that read the identity weights "a production path" and corrected their verdicts to ESTABLISHED on that
ground, while the ruling of 2026-12-16, 11:17 (reading C) treats the batch tool's diagnostic options as tests. The verdicts
are left as the adjudication corrected them; the tag route proposed here follows reading C.

The agreeing DT-21 hit, H-3-30, confirms F-2-23's 33 rows to L3. **Near-disagreements not written:** `startsWith`
(a string helper; F-6-2 routed `endsWith` outside because its callers are the formatter, but every caller of `startsWith`
is L2 machinery); `Framework::fwMajor` (`jointprimitives.h:94`), read only by L3's `rootSpellingLof` but computed by L2's
`frameworkAndRoot`; `isDimQuality`, `splitDegree` and `degreeNum`, read also by L3 functions but computing no L3 fact.

## 9. Run-1 hits left out as repeats, and findings placed elsewhere

- **H-1-2** (the scales at `jointprimitives.cpp:57-58` across files), **H-1-3** (the collections at `:87-88`, `:435-436`
  against `:57`), **H-1-4** (the templates at `:64-67`), **H-1-5** (the numeral map at `:50`): DT-3 instances on rows of
  this batch, left out. No verdict change follows (the ruling of 2026-12-16, 20:39 keeps such constants ESTABLISHED).
- **H-1-34** (`jointembeddedartifacts.h:75`), **H-1-35** (`jointtables.h:44`), **H-1-36** (`labelclass.h:39`): DT-27
  instances in this batch's files, left out; H-3-39 and H-3-38 hold the other halves of F-2-20 and F-2-19.
- **F-2-21**, attached to row `jointweights.cpp:64`: its places are `jointadapter.h:41` (run 1's H-1-32; a batch-3
  file) and `jointnotationproducer.cpp:40`, a file with no portion-2 row (F-9-39's placement of `produceNotationRecord` is
  owed). Left for the run that holds them.

## 10. The owed items, and what was found

- **The adjudication's §1** (the identity weights `jointweights.cpp:36`, `:51`, `:58`, `jointweights.h:45` corrected to
  ESTABLISHED; `:44` stays DEAD): recorded and not repeated in `disagreements.csv`. Read at the code: `:44` stays DEAD,
  every lookup names one of the thirteen weights (`jointdecoder.cpp:347-348`, `:546-547`; the cadence names through
  `jointadapter.h:70` and `jointdecoder.cpp:678-679`). H-3-5 proposes a tag route for the four rows, not a verdict.
- **The §4, item 5 filing for batch 2.** Missed comment findings: H-3-7 (`jointweights.h:37`) and the header rule broken
  in H-3-23 (`jointprimitives.h:106`); stale references: H-3-9 (`_beat_class`) and H-3-10 (layer labels). Every other
  reference in the ten files resolves: `cowork_joint_estimator_factorization.md` §1, §2 and §3; the notation output-surface
  contract (`cowork_notation_output_contract.md`) §3.2; `normalize.py`, `probe_decoder.py` (`class_from_key`,
  `FittedAdapter`, `WEIGHT_NAMES`, `identity_weights`), `gen_note_tables.py`, `gen_label_tables.py`,
  `gen_embedded_tables.py`, `decode_parity_ref.json`, `joint_embedded_tests.cpp`, and every Python name the primitives
  header lists except `_beat_class`.
- **The blind pass's own self-check points for batch 2** (its report §6): point 3 (duplicates) is H-3-18, H-3-20, H-3-21,
  H-3-34 and run 1's H-1-3; point 4 (never-fires) is P4's (DT-7, §12); point 5 (silent failures) is H-3-6 and H-3-37;
  point 6: no test builds a `WeightVector` by hand (Grep over `src/composing/tests/`: only `selectedWeights()` and
  `identityWeights()` are assigned), so the row's "(tests)" names a reader that does not exist, the DEAD verdict
  unchanged; point 7 is the adjudication's §1; point 9 is H-3-36; point 10 (Fb and Cb unrepresented) is inside F-2-4's
  hits.

## 11. New problem types proposed

1. **Silent failure in production analysis code.** DT-23's shape (an error path that drops or zeroes data with no
   surfacing) outside the measurement instruments: H-3-6 (a parser error ignored, every weight 0.0) and H-3-37 (missing
   keys load as empty tables with `loaded` true). DT-23 is defined for instruments, and run 1 classed it NOT-APPLICABLE
   here, so the two instances are filed under DT-17 (a stated or implied handler never coded). Proposed: widen DT-23's
   scope to analysis code, its signature unchanged (every parse or load must check its error and surface it).
2. **A caller chain resolved by name, not by symbol.** The settle table's witnesses for this batch's units run through
   same-named functions elsewhere: `ChordCache::get` through `AppMenuModel::setupConnections`
   (`appmenumodel.cpp:103`), the table types through `AppMenuModel::load` (`:62`), `LabelClass::key` through
   `setTuningSystemKey` (`composingconfiguration.cpp:402`), `quality` through `tuningOffset` (`just_intonation.h:53`),
   `target` through `selectTopOrBottomOfChord` (`notationinteraction.cpp:917`), and `keySignatureFifths` through
   `emitHarmonicAnnotations` (`notationcomposingbridge.cpp:1062`), which does not call it (it does call `noteView`, at
   `:1208`, so that unit's witness is real). A Grep of the first four callers' files for `LabelClass` and `joint::`
   finds nothing. The units are live by
   their real callers, so no arm here changes, but a unit whose only witness is a collision would be settled live
   wrongly. Distinct from DT-26 (a scope never checked): here the scope is right and the edges are wrong. Signature:
   re-resolve every witness edge with the compiler's index (the table's own ids are clang USRs) and flag an edge whose
   callee is not the unit.
3. **Not a new type:** H-3-40 is a second instance for run 2's proposed DT-26 signature (reconcile a generated population
   against a compiler's list of record members); a class written with its brace on the next line is MuseScore's style, so
   the gap reaches every header the inventory reads.

These are proposals; `DEFECT_TYPES.md` is not edited.

## 12. What would go to open-items rows

This run writes no row. These are the matters a row would carry:

1. **Production, NEW:** H-3-4, H-3-18, H-3-20, H-3-21 (principle 6 duplicates in the joint estimator; they move with the
   extraction and refit, the adjudication's caution (1)); H-3-6 and H-3-37 (silent load failures); H-3-32 (the
   enharmonic tie order); H-3-7, H-3-9, H-3-10 (comments).
2. **Legacy copies, class 6:** H-3-15 and H-3-34, which end when the legacy key path retires.
3. **The verdict corrections** H-3-19 and H-3-36, for the audit's error estimate.
4. **The audit's apparatus:** the tag routes H-3-5, H-3-24, H-3-35; H-3-40 (the inventory's class-brace gap, every
   header, every portion); §11 point 2 (the settle table's name-collision witnesses); rule 8 itself: for joint code with no
   table unit whose callers are only tests and diagnostics (H-3-5, H-3-35), the joint files' clause gives `live` and the
   gap clause, traced under reading C, gives `unreached` (this run took the joint clause, which the adjudication's §1
   wording also supports); and the tension of §8 between the adjudication's §1 and reading C.
5. **For P4's counts (DT-7, never-fires on the production path, read at the code):** the ninth branch of `memberPcs`
   (`jointprimitives.cpp:256-257`), `relationCell`'s 'inv' arm (`:619`), `frameworkAndRoot`'s raw-label branch (`:180`),
   the figure arms of `t1OutcomeParent` and `t3EntryParent` (`:547`, `:569`), and `WeightVector::get`'s absent-name arm
   (`jointweights.cpp:44`).
6. **Met in the batch's files, with no catalog type:** the redundant arms `jointprimitives.cpp:559` and `:574` (both
   branches return BASE), and the `scale` variable of `keyCollectionMask` (`:424`) unused on the minor arm.
7. **Met in another batch's file, for its run:** the missing-factor term is weighted by the `emission` weight
   (`jointdecoder.cpp:348`), which the thirteen names do not list on its own; to be read against the factorization §2.
8. **Answers an open clause of F-2-1:** the production `declared_mode` weight is exactly 1.0 because the weight search
   holds its iterates at a largest component of 1.0 (`search_direct.py:606-611`), so the value is the fitted vector's
   scale anchor, not a hand-set one; F-2-1's disagreement with L2-S17 stands.

## 13. The self-check (act 6)

Done after the freeze commit, by re-reading `docs/rules/self_check.md`, the three committed tables (`git show --stat`
listed exactly them; the check script, run again at the freeze, printed the same count line) and the code behind the
claims they rest on. **No table was changed.**

1. **Rule 3 not kept twice.** Two shell commands piped a committed git object into `python -c`: the TAG findings of
   batches 3 and 6 (`git show HEAD:…/findings.csv`), and the top-level keys of `note_table_fit_inventory.json`. Both read
   committed objects and changed nothing; the rule allows `python -c` only on this run's own tables. The values H-3-19
   cites were then read by Grep at the artifact.
2. **"One plain sentence" not kept in twelve texts.** H-3-5, H-3-24 and H-3-35 open with the tag sentence act 3, item 4
   requires; H-3-14, H-3-15, H-3-19, H-3-20, H-3-25 to H-3-28, H-3-32 and H-3-35 end with an "Arm:" sentence, which rule 8
   requires where the settle table's witness is not a real call.
3. **Type choices made by judgment.** H-3-2 (F-2-2) is DT-17 (no term at a notated signature change) and could be read as
   DT-22; H-3-3 (F-2-3) is DT-19 (an L1 cue computed in L2, L2-S47) and could be read as DT-22 (L2-S37); H-3-23 is DT-22 for
   the key name against its own header, where run 2 filed the missing spelled tonic as DT-17 (H-2-9); H-3-6 and H-3-37 are
   DT-17 because DT-23 is not available (§11 point 1); H-3-7 is DT-27 under the instruction's gloss (a comment the code
   contradicts) rather than an arm word.
4. **Instances met and not filed** (should have been hits; recorded here instead): three hand-written uppercase loops in
   `jointprimitives.cpp` (`frameworkAndRoot` `:197-200`, `frameworkTonicLof` `:360-363`, `relationCell`'s lambda
   `:608-613`), part of H-3-20's shape; `kGeneratedBy` (`jointembeddedartifacts.h:80`) is read by nothing, not even a test
   (Grep over the C++ files of `src/` and `tools/`), which is P2's preserved reading since the contract's §2 does not require it, but the
   dormancy sentence over it is then the one true part of H-1-34's comment.
5. **H-3-36's bound.** The drift guard compares the embedded bytes with the committed artifacts, not the committed
   artifacts with a fresh run of the generator; the FACT holds for artifacts the generator wrote unedited.
6. **Arms.** Every hit's arm was read by rule 8; for the field rows (H-3-12, H-3-13) a reader in a unit the table lacks
   (`assembleNotationRecord`, `rootSpellingLof`) gives `live` by the joint files' clause. H-3-40 is `none`.
7. **A drafting error caught in this report, not in the tables.** The first draft of §11 point 2 said
   `emitHarmonicAnnotations` calls neither `keySignatureFifths` nor `noteView`; a Grep found it calls `noteView`
   (`notationcomposingbridge.cpp:1208`), and the point was corrected before this report's commit. No hit rests on
   `noteView`'s witness; H-3-15 and H-3-32 rest only on `keySignatureFifths`', which the Grep confirms is a collision
   (its only callers are `jointnotationrecord.cpp:126`, `:225` and `jointprimitives.cpp:348`).
8. **Checked and found in order:** no source file, test, golden, specification, catalog or record was edited; `src/`
   has no change; the repository changes are the two landing records, the three frozen tables and this report. The
   tables carry two measured values, H-3-19's, read at their artifact. A search of the three tables for common British
   forms found none.

## 14. Files read, departures from §2, and the conditions of the session

- **Read as §2 lists:** `CLAUDE.md` (loaded by the harness) and `STATUS.md`; the instruction; `docs/rules/bash_rules.md`
  and `docs/rules/self_check.md` (both before act 3); `cowork_audit_protocol.md` lines 1-176; `DEFECT_TYPES.md` whole;
  `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2.2; `cowork_spec_code_audit_adjudication_method.md`; run 1's `catalog.csv`,
  `hits.csv`, `disagreements.csv` and report; run 2's tables and second report; the blind pass's batch-2 `verdicts.csv`,
  `findings.csv` and report, and the TAG findings of batches 3 and 6; the adjudication `.md` and its batch-2 lines of the
  `.csv`; the rulings log's entries of 2026-12-16, 11:17 to 20:39 and of 2026-12-17, 22:49 and 22:52;
  `portion2_rows.csv` at the batch's files; `settle_reading_c.csv` at the joint units; `tools/batch_analyze.cpp` by Grep
  at the joint callers; the ten batch files whole; and under `src/` the code each hit cites.
- **Read beyond §2:** `tools/audit/gen_inventory.py` lines 1000-1089 (H-3-40); `tools/joint_estimator/normalize.py`
  lines 95-204, `gen_note_tables.py` lines 113-131 and Grep, `gen_label_tables.py` lines 405-434 and 585-624,
  `search_direct.py` lines 590-619, and `note_table_fit_inventory.json` by Grep (H-3-19, H-3-36, §12 point 8);
  `cowork_notation_output_contract.md` headings and §2; FRAMEWORK §5's headings; `chord/analysisutils.h`;
  `appmenumodel.cpp` lines 58-107 (the witness).
- **Not read:** the tag tables beside the row list (the tags were read from `portion2_rows.csv` and checked at the code);
  the L2, L0/L1 and L3 specifications (no NEW hit rests on a statement; the covered hits cite the statements their
  findings cite); `OPEN_ITEMS.md` and `DECISIONS.md` (no row, no decision).
- **The session's context, declared and not established (principles 18 and 24):** the harness loaded `CLAUDE.md` and the
  user's auto-memory index (`MEMORY.md`, one-line pointers) before the first tool call. No memory file was opened.

## 15. What did not happen

- No row outside batch 2 was reviewed; the matters of other batches' files are recorded in §9 and §12, not filed.
- No branch's fires were counted (P4 is a separate run). No build, test or measurement of the analysis was run.
- No code, specification, catalog, tool, golden or record was changed but the landing records, the three tables and
  this report. `STATUS.md` was not updated. No open-items row and no decisions-register entry was written.
- No table was changed after the freeze commit; the self-check's points stand here only.
- Nothing was decided or certified. Every class and both verdicts in the tables, and the three tag routes, are proposals
  for the Cowork side; the portion's certification waits on runs 4 to 9, P4's run and the user.
- The modified `tools/audit/claude_md_finer_archive.json` and the paths untracked at the start were left alone.
