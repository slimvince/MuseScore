# CC report — the audit's second pass over the second portion, run 1 of 9, 2026-12-17

Instruction: `records/cc/instructions/cc_instruction_audit_pass2_portion2_run1_2026_12_17.md`. Model: Claude Code on Opus
(`claude-opus-5-5`). No subagent was used; every hit, reading and disposition was written by this session. The pass is
not blind: it read the catalog (`DEFECT_TYPES.md`), the blind pass's tables and the adjudication.

## 1. Start

- Start time: `2026-12-18T00:00:28+01:00` (from `date -Iseconds` at the first command). The run belongs to the
  instruction of 2026-12-17 and was started just after midnight.
- Python version: `Python 3.14.3` (from `python --version`).

## 2. The first checks (§2), each with its result

1. The banner records a fresh reader's check (RECORDED, 2026-12-17) and says nothing changed after it but that check's
   corrections. **Pass.**
2. `git rev-parse HEAD` and `git rev-parse origin/master` both gave `0fc996936a8d2ce019436ef07cb54f16f7fc87ce`.
   `git remote -v` showed the push URL of `upstream` as `disabled`. **Pass.**
3. `python tools/audit/size_cap_check.py` printed `SIZE CAPS: PASS` and exited 0;
   `python tools/audit/upstream_push_disabled_check.py` printed `DISABLED: every pushurl of the remote "upstream" is
   "disabled".` and exited 0. **Pass.**
4. `git hash-object -w` on this instruction gave `86501b39831213bf3d03030d13436c886ca60961` (git warned that LF will be
   replaced by CRLF in the working copy). **Recorded.**
5. `git hash-object`, one call per path, gave the nine expected blobs of the table; `tools/audit/changed_paths.py`
   listed the rulings log and `progress.md` as modified and the seven `audit_portion2` files and the instruction as
   untracked. **Pass.**
6. `git ls-files -m -- src/` and `git ls-files -o --exclude-standard -- src/` listed nothing;
   `git ls-files -- tools/audit/specaudit/pass2_portion2/` listed nothing. **Pass.**
7. The check script on an empty scratchpad folder printed `missing table catalog.csv in …` and exited 2. **Pass.**

No STOP fired. (`git status` was refused by a hook, register entry D-253; `tools/audit/changed_paths.py` was used.)

## 3. The commits

- **The landing commit (act 1):** `4ed6fa6a6e0ee4271d3a49bcf563f414994851f6`, the ten paths of check 5, each staged by
  its own path (`changed_paths.py --staged` listed ten, eight added). Pushed; refs agreed.
- **The freeze commit (act 6):** `39ec07dbefee160edc97f97978b6026e70ba1e5f`, exactly
  `tools/audit/specaudit/p2_pass2_sweep.py` and the five tables (`changed_paths.py --staged` listed six added paths).
  Pushed; refs agreed.

The sweep script ran at the landing commit. Its last line: `p2 pass2 sweep: patterns 30, tree hits 2451, scope hits
724, remainder 1727, reconciled`. Each pattern's tree, scope and remainder counts are in `patterns.csv`; every remainder
hit is listed with its disposition in `remainder.csv`.

## 4. The check script's last line, verbatim

```
p2 pass2 run 1: catalogue 27 of 27, rows 2643 of 2643, hits 44 (new 24), patterns 30, remainder 1727, disagreements 4, problems 0
```

It exited 0 on the first run over the finished tables.

## 5. Per catalog type

"Candidates" are the lines the MECHANICAL type's patterns found tree-wide (scope and remainder); "at a hit" counts those
that are places of the type's hits; "dropped" is the rest. The candidate counts were computed by a scratch script
(`count_dropped.py`) over the sweep's candidate list (blob `46def36eb4e974be33d03f2d4a96d9f49809c3dd`) and
`hits.csv`. A REVIEW type reads rows, not candidates, and this run reviews none.

| Type | Kind | Rows checked | Candidates (scope) | At a hit | Dropped | Hits | New | Covered |
|---|---|---|---|---|---|---|---|---|
| DT-1 | REVIEW | 0 | – | – | – | 0 | – | – |
| DT-2 | REVIEW | 0 | – | – | – | 0 | – | – |
| DT-3 | MECHANICAL | 2643 | 388 (212) | 25 | 363 | 7 | 6 | 1 |
| DT-4 | MECHANICAL | 2643 | 307 (102) | 14 | 293 | 4 | 3 | 1 |
| DT-5 | MECHANICAL | 2643 | 125 (34) | 7 | 118 | 5 | 3 | 2 |
| DT-6 | REVIEW | 0 | – | – | – | 0 | – | – |
| DT-7 | NOT-APPLICABLE | 0 | – | – | – | 0 | – | – |
| DT-8 | REVIEW | 0 | – | – | – | 0 | – | – |
| DT-9 | REVIEW | 0 | – | – | – | 0 | – | – |
| DT-10 | REVIEW | 0 | – | – | – | 0 | – | – |
| DT-11 | NOT-APPLICABLE | 0 | – | – | – | 0 | – | – |
| DT-12 | MECHANICAL | 2643 | 369 (139) | 8 | 361 | 5 | 5 | 0 |
| DT-13 | NOT-APPLICABLE | 0 | – | – | – | 0 | – | – |
| DT-14 | NOT-APPLICABLE | 0 | – | – | – | 0 | – | – |
| DT-15 | NOT-APPLICABLE | 0 | – | – | – | 0 | – | – |
| DT-16 | MECHANICAL | 2643 | 716 (36) | 25 | 691 | 7 | 2 | 5 |
| DT-17 | REVIEW | 0 | – | – | – | 0 | – | – |
| DT-18 | NOT-APPLICABLE | 0 | – | – | – | 0 | – | – |
| DT-19 | REVIEW | 0 | – | – | – | 0 | – | – |
| DT-20 | NOT-APPLICABLE | 0 | – | – | – | 0 | – | – |
| DT-21 | REVIEW | 0 | – | – | – | 0 | – | – |
| DT-22 | REVIEW | 0 | – | – | – | 0 | – | – |
| DT-23 | NOT-APPLICABLE | 0 | – | – | – | 0 | – | – |
| DT-24 | NOT-APPLICABLE | 0 | – | – | – | 0 | – | – |
| DT-25 | NOT-APPLICABLE | 0 | – | – | – | 0 | – | – |
| DT-26 | MECHANICAL | 2643 | 396 (128) | 3 | 393 | 2 | 0 | 2 |
| DT-27 | MECHANICAL | 2643 | 150 (73) | 25 | 125 | 14 | 5 | 9 |

The classing follows the first portion's (`tools/audit/specaudit/pass2_portion1/catalog.csv`) with one addition: DT-27,
written into the catalog after the first portion's second pass, is MECHANICAL here. Each REVIEW line's reason states
the shape the later runs look for.

How the dropped candidates divide, by what they are:

- **DT-3:** values equal by coincidence or by definition with a different meaning (the beat-class weights against the
  0.75 region-start fallback, the two top-K caps of 6, the 0.8 cadence-anchor weight), the five Jazz, Modal, Baroque and
  Contemporary presets' own values (separate decisions, not copies), tests pinning a value, and the engraving's own
  scale tables. The two exposure gaps are copied only by a test that pins them.
- **DT-4:** first writes while a record is built (the chord result builder, the record adapter's alternatives, the gap
  inference, the producers), writes into local copies (the formatter, the implode emitter, the bridge's Roman-numeral
  copy at `notationcomposingbridge.cpp:1197-1255`), a justified recomputation over a merged span
  (`regionanalyzer.cpp:186-187`, `:227-228`), and the joint re-key that carries the replaced key among its alternatives
  (`regionanalyzer.cpp:524-526`).
- **DT-5:** producers' writes; fields carried and readable with no production reader yet (the record's `memberPcs`,
  `chordSymbol`, `modalReading` and provenance, the legacy path node, the tone flags, the spelling centroid), which is
  P2's preserved verdict; and the batch tool's dumps.
- **DT-12:** references that resolve (three names split across two comment lines, `cadencekeyanchor.h:29`, `:41` and
  `localmodulationdetector.h:27`, resolve when read whole), and anchors that hold at their targets
  (`chordanalyzer.h:576`, `:580`, `:807`, `keymodesequence.cpp:189`, `notationcomposingbridge.cpp:350`).
- **DT-16:** the engraving module itself and the importers; the note model's own reads; the tuning bridge and the
  implode emitter locating what they write; and in the portion, window and guard lookups (`regionanalyzer.cpp:97`,
  `:576`, `sectionanalyzer.cpp:619`, the bridge's segment lookups at `notationcomposingbridge.cpp:525`, `:714`, `:776`,
  `:1167`, `:1184`, `:1350`, `:1364`) and one comment (`metricweights.cpp:120`).
- **DT-26:** every candidate is a definition, a declaration, a comment or a caller; none is itself an instance. The
  caller lists hold: the chord-slice decoder and the function folder have no caller on a production path (the
  adjudication's arm); `setUseJointNotationRecord` is called only by tests and the switch defaults to true
  (`composingconfiguration.cpp:178`); F-6-7's, F-4-12's, F-8-11's and F-8-14's caller lists are complete over `src/` and
  the batch tool; `weightedPcView` is live through `sectionrecordadapter.cpp:355`.
- **DT-27:** reach claims that agree with the settling table (the function folder, the slice decoder and the
  voice-leading files called dormant; the record called live; the legacy arm named as such).

## 6. Every NEW hit, with its proposed class

New against the blind pass's 212 findings. Classes follow the second portion's adjudication: class 1 for a defect in
production code (principle 6 for the value copies, as the ruling of 2026-12-16 20:39 did for the first portion's
copies), class 6 for an instance on the legacy arm or on code no production path reaches (its groups C1 and C2), and
class 5 for a field whose use no specification statement or decision names.

| Hit | Type | Place | What | Arm | Class |
|---|---|---|---|---|---|
| H-1-2 | DT-3 | `jointprimitives.cpp:57-58` and three other files | The major and natural-minor scales typed as separate tables in four portion files (and twice in the formatter). | live | 1 |
| H-1-3 | DT-3 | `jointprimitives.cpp:87-88`, `:57`, `:435-436` | Inside one joint file the major and composite-minor collections are each defined twice. | live | 1 |
| H-1-4 | DT-3 | `jointprimitives.cpp:64`, `chordanalyzer.h:79`, `jointkeydecision.cpp:73` | The chord templates typed again in two places although the chord analyzer's header calls its table the single source. | live | 1 |
| H-1-5 | DT-3 | `jointprimitives.cpp:50`, `sectionrecordadapter.cpp:96` | The numeral-to-degree map typed twice, from one and from zero. | live | 1 |
| H-1-6 | DT-3 | `keymodeanalyzer.cpp:43` and seven more arrays | Eight arrays sized by a bare 21 beside `KEY_MODE_COUNT`. | live (rule 8) | 6 |
| H-1-7 | DT-3 | `sectionanalyzer.h:110`, `sectionanalyzer.cpp:85` | The legacy 0.8 bar stored as two named constants, only one overridable. | live (rule 8) | 6 |
| H-1-9 | DT-4 | `sparsechordrefinement.cpp:179`, `:239`, `:144-147` | A committed Unknown quality filled from the key, the degree and key rewritten. | legacy-only | 6 |
| H-1-10 | DT-4 | `sectionanalyzer.cpp:146-147`, `:156-180` | Key stabilization replaces a region's key and recomputes its function, keeping neither; the tonic field is left inconsistent. | legacy-only | 6 |
| H-1-11 | DT-4 | `chordpostpasses.cpp:274-276` | The pedal pass replaces the committed readings wholesale. | legacy-only | 6 |
| H-1-14 | DT-5 | `jointdecoder.h:123` | `DecodeResult::nEvents` is read by nothing. | live | 5 |
| H-1-15 | DT-5 | `jointdecoder.h:120` | `DecodeResult::stem` is read by nothing. | live | 5 |
| H-1-16 | DT-5 | `jointdecoder.h:122` | `DecodeResult::totalScore` is read only by a test and one batch parity check. | live | 5 |
| H-1-17 | DT-12 | `spellingview.h:41` | Stale anchor `chordslicedecoder.cpp:553`; the read is at 621. | unreached | 6 |
| H-1-18 | DT-12 | `harmonicsegmenter.cpp:156`, `:158` | Stale anchors `regionanalyzer.cpp:579/651` and `:749`; the calls are at 634, 706 and 872. | live (rule 8) | 6 |
| H-1-19 | DT-12 | `sectionanalyzer.h:84` | Stale anchor into `docs/unified_analysis_pipeline.md:149-163`; the rule is at 185-200. | live | 1 |
| H-1-20 | DT-12 | `regionanalyzer.cpp:536`, `:817` | A cited report name that is not in the tree (the report is `cc_phase5c_step4_report.md`). | legacy-only | 6 |
| H-1-21 | DT-12 | `jointkeydecision.cpp:69` | A cited script that is not in the tree (untracked in the working tree). | legacy-only | 6 |
| H-1-23 | DT-16 | `regiontoneprimitives.cpp:135`, `:183` | The legacy pitch-context walk reads raw pitches (the first portion's F-29 states it). | legacy-only | 6 |
| H-1-28 | DT-16 | `regionanalyzer.cpp:422` | The legacy re-key reads the signature and its mode tag from the score. | legacy-only | 6 |
| H-1-40 | DT-27 | `regionanalyzer.h:84`, `:96`, `:118`, `regionanalyzer.cpp:586-587`, `:641-642`, `:1494` | The region analyzer's reach-back-off configuration called the production or live path. | legacy-only | 6 |
| H-1-41 | DT-27 | `harmonicsegmenter.cpp:155`, `:158` | The slicer "now WIRED" and "two live segmenters", both legacy. | live (rule 8) | 6 |
| H-1-42 | DT-27 | `sectionanalyzer.h:69`, `:71` | The legacy section analyzer's callers called the live bridge and every live path. | live (rule 8) | 6 |
| H-1-43 | DT-27 | `chordanalyzer.h:728` | The legacy competition's call sites called production sites. | live (rule 8) | 6 |
| H-1-44 | DT-27 | `functionrelationallabel.h:62`, `:164` | Production said to label tonicizations through the dormant labeler. | unreached | 6 |

"live (rule 8)" marks a hit whose arm rule 8 gives as live through its file-scope clause, while the code the hit
concerns is reached only on the legacy arm; see §10 point 3.

## 7. Disagreements with the blind pass

| Row | Blind pass | This pass | Type | Hit |
|---|---|---|---|---|
| `jointdecoder.h:120:fields:1` (`DecodeResult::stem`) | UNCLEAR | TRAPPED | DT-5 | H-1-15 |
| `jointdecoder.h:122:fields:1` (`DecodeResult::totalScore`) | UNCLEAR | TRAPPED | DT-5 | H-1-16 |
| `jointdecoder.h:123:fields:1` (`DecodeResult::nEvents`) | UNCLEAR | TRAPPED | DT-5 | H-1-14 |
| `jointdecoder.h:124:fields:1` (`DecodeResult::complete`) | UNCLEAR | TRAPPED | DT-5 | H-1-13 |

**4 disagreements over 2,643 rows** (the check script's count line). All four are one reading. Run 3 left each field
UNCLEAR because it could not read the batch tool and wrote the test that would settle it: a read in the batch tool's
`--joint-inference` branch makes it PUBLISHED, its absence TRAPPED. The batch tool is now read: `runJointInference`
(`batch_analyze.cpp:4776`) reads only `r.segments` (`:4710`), and patterns P-14 and P-15 find no other read of
`stem`, `nEvents` or `complete` there; `totalScore` is read only by the `runJointDecodeCorpus` parity diagnostic
(`:4021`). By run 3's own test all four are TRAPPED. Whether a diagnostic's read should count as publication
(`totalScore`) is for the Cowork side; the ruling of 2026-12-16 11:17 says only that the batch tool's diagnostic options
neither keep code in the audit nor take it out.

**No DT-3 copy is written as a disagreement.** The instruction's §5 example treats an ESTABLISHED constant that DT-3
shows to be a copy as a disagreement; the ruling of 2026-12-16 20:39 kept such verdicts ESTABLISHED and counted 0 verdict
errors, recording the copies as DT-3 findings. This pass followed the ruling: H-1-2 to H-1-5 stand on ESTABLISHED rows
with no disagreement.

## 8. New problem types proposed

1. **Divergent redundant fields.** One fact carried in two fields of one record (a pitch class and its spelling; a
   tonic and the signature and mode it follows from) written from different sources, so the two can disagree and a
   reader of either gets a different answer. Instances, all legacy: the key stabilization replaces a region's signature
   and mode but leaves `keyModeResult.tonicPc` (`sectionanalyzer.cpp:146-147`, part of H-1-10); the gap inference sets
   the bass pitch class to the chosen root but the bass spelling from the bass tone (`sectionanalyzer.cpp:422-423`),
   and for a one-pitch-class gap the bass pitch class from the first pitch class met while the spelling comes from the
   bass tone (`:351-353`). Signature: per record type with redundant encodings, enumerate every write of either field
   and check that each write site sets both from one source. Distinct from DT-4 (a revision that loses the original)
   and DT-3 (a value stored twice across files). These instances are not in `hits.csv`, which takes only catalog types.
2. **Not a new type: a sharper signature for DT-27.** Its reach words grow by instance. The first form of P-30 missed
   "now WIRED", "live segmenters" and "production site", and the frozen form still misses "the live region path"
   (`keycollectionprobe.h:52`). Proposed: compare every comment that names a function or module of the analysis with
   the arm of that unit, rather than searching for reach words.

## 9. What would go to open-items rows

This run writes no row. These are the matters a row would carry:

1. The live value copies H-1-2 to H-1-5 (the joint estimator's scale, collection, template and numeral tables), class 1.
   They sit beside the fitted tables' generator, so a change moves with the extraction and refit the adjudication's
   caution (1) names.
2. The legacy matters H-1-6, H-1-7, H-1-9 to H-1-11, H-1-20, H-1-21, H-1-23, H-1-28, H-1-40 to H-1-43, and the unreached
   H-1-17 and H-1-44: retire with the legacy arm or stay unwired (class 6).
3. H-1-19, the stale anchor in the live key-area grouping's header.
4. H-1-14 to H-1-16 and the four disagreements: three fields of the joint decode's result that nothing reads.
5. **About the audit's own apparatus.** (a) `settle_reading_c.csv` settles `applyTonicPriorToSparseChord` live through
   the notation wrapper `notationcomposingbridgehelpers.cpp:114`, which nothing in `src/` calls (Grep: the only other
   caller is `regionanalyzer.cpp:1017`, legacy). Rule 8 therefore gives H-1-8 the arm `live`, while the adjudication
   sorts its finding F-8-13 as legacy (C1). (b) The table has no unit in `sectionrecordadapter.cpp` (noted already by the
   first portion's report, §9 point 7), so rule 8 reads `recordFunctionDegree` (on the record arm) as `unreached`; H-1-5
   takes its arm from its first place and is not affected. (c) The table settles types of `harmonicvocabulary.h` live
   through file-scope chains and a same-named `Mode` (`appmenumodel.cpp:103`), against that file's DORMANT comment.
6. Matters of other portions' code that the sweep met (dispositioned in `remainder.csv`): the write-back formatter's
   two copies of the mode scales (`chordsymbolformatter.cpp:458-463`, `:789-794`) and its own chord intervals
   (`:627-651`); three stale anchors into this portion in `src/composing/analysis/CMakeLists.txt` (`:194`, which also
   calls the legacy region analyzer the live pipeline, `:245`, `:315`); `keycollectionprobe.h:64` calling the legacy
   Gate G-E site LIVE; two references to auto-memory file names not in the tree (`tuning_system.h:102`,
   `notationtuningbridge.cpp:520`); a test that pins the two exposure gaps by copying them
   (`section_record_adapter_tests.cpp:62-63`).
7. The proposed type of §8.1 and its instances, and the DT-27 signature of §8.2.

## 10. The self-check (act 7)

Done after the freeze commit, by reading `docs/rules/self_check.md`, `DEFECT_TYPES.md`, the committed `hits.csv` and the
script, and by checking claims at the code. **No table was changed.**

1. **H-1-1's text says more than was checked.** It says the two copies of the mode priors "agree only because a test
   keeps them in step". Read after the freeze: `modepriorpresets_tests.cpp:107-114` compares the Standard preset with the
   `ModePriorPreset` struct's own initializers, and no test in `src/` compares them with `KeyModeAnalyzerPreferences`;
   the comment at `modepriorpresets.cpp:33-37` speaks of a sync test that guarded a third copy since removed. The two
   copies agree by history alone, which is F-4-6's own wording ("one value held twice"). **Now:** read H-1-1's text as
   ending "and nothing ties them".
2. **H-1-30's places.** Its `where` names the callers of `tryOverride` (`functionresolver.cpp:468`,
   `functionmodulation.cpp:136`), which contradict `forwardoverride.h:65`. For `functionprogression.h:41` the callers are
   F-5-4's evidence, not a pattern of this sweep (P-22 has no entry of `functionprogression`).
3. **Rule 8 read literally.** A comment or a file-scope constant outside `joint/` takes `live` when any unit of its file
   is live. So H-1-6, H-1-7, H-1-18, H-1-38, H-1-41, H-1-42 and H-1-43 carry `live` although the code each concerns is
   reached only on the legacy arm (the text of each says so); H-1-1 carries `unreached` because the settling table lists
   no unit for `ModePriorPreset`, although F-4-6 finds the priors reached on the legacy arm; H-1-8 carries `live` by the
   table, see §9 point 5(a). A hit with several places takes the arm of its first place. The classes in `hits.csv`
   follow the reach the text states.
4. **What "read every candidate" covered.** All 724 scope candidates were read, in the candidate list (each line's text)
   and at the code for every one that became a hit or whose disposition depended on context. Of the 1,727 remainder hits,
   those in tests and in modules outside the harmonic analysis (the engraving model, the importers and exporters, the
   user interface, the braille library) were dispositioned by their path, not each read; the lines in `src/composing/`,
   `src/notation/` and the batch tool were read in the candidate list, and the DT-12 references outside the portion were
   resolved by the script, the two that do not resolve read by name.
5. **The sweep's own enumeration (DT-26 applied to this pass).** Three patterns were added after the first run showed
   what the first set missed: writes to `keyModeResult`'s fields (P-13, found while reading H-1-10), the data member
   `stem` (P-15) and the setter of the record switch (in P-24), and P-30 was widened (§8.2). The DT-4 patterns sweep
   member writes only: a whole-struct assignment such as `region.keyModeResult = km` (`regionanalyzer.cpp:526`) is not a
   candidate unless a member write beside it is. The DT-3 values were chosen by reading the portion's constant rows; a
   copy of a value outside that choice is not seen. The DT-12 patterns sweep `src/` only: anchors into the portion held
   in documents, records or `tools/param_manifest.json` (whose `site` fields name lines of this portion's files) are not
   checked.
6. **The instruction's example and the ruling (§7).** The DT-3 copies on ESTABLISHED rows are not disagreements, by the
   ruling of 2026-12-16 20:39.
7. **American English.** A search of the six frozen files for common British forms (behaviour, colour, centre,
   neighbour, analyse, licence, recognise, organise, favour, normalise, catalogue, honour, labelled, modelled) found
   nothing. The check script's own count line spells "catalogue"; it is not this pass's file.
8. **Principle 6.** The sweep script reuses the first portion's reference resolution and pattern structure, adapted
   (the exclusion here is by file, not by row); `tools/audit/specaudit/pass2_sweep.py` is not changed. The rule-8 arm
   helper and the count script are scratch scripts, not committed.
9. **Checked and found in order:** no source file, test, golden, specification, catalog or record was edited; `src/` has
   no change; the only repository changes are the ten landing records, the six frozen files and this report.

## 11. Files read, departures from §2, and the conditions of the session

- **Read late, after the freeze:** `docs/rules/self_check.md`, `docs/rules/bash_rules.md`,
  `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2.2 and `STATUS.md` were read in act 7, not before act 3 as §2 lists them;
  nothing in them changes an act this run took (the bash rules were kept throughout).
- **Not read:** the blind pass's nine reports (`cc_report_audit_portion2_batch1` to `batch9`); its tables and the
  adjudication were read. The L2, L0/L1 and L3 specifications were not opened: no hit needed a statement, the new
  hits' classes resting on principle 6, the settled arm and the findings they cite. `OPEN_ITEMS.md` and `DECISIONS.md`
  were not read, since this run writes no row and no decision.
- **Read beyond §2:** the first portion's pass-2 report, catalog, patterns and sweep script; the code at every hit and
  at the contexts named above; `docs/unified_analysis_pipeline.md` around lines 145-200; `src/engraving/editing/undo.h`
  and `src/engraving/dom/pitchspelling.cpp` at the anchored lines; `composingconfiguration.cpp` around lines 170-180 and
  590-600; `modepriorpresets_tests.cpp` by Grep.
- **The session's context, declared and not established (principles 18 and 24):** the harness loaded `CLAUDE.md` and the
  user's auto-memory index (`MEMORY.md`, one-line pointers) before the first tool call. No memory file was opened.

## 12. What did not happen

- No row was reviewed against a REVIEW type; the later runs do that, batch by batch.
- No branch's fires were counted (P4 is a separate run). No build, test or measurement of the analysis was run.
- No code, specification, catalog, tool other than the new sweep script, record other than the landing records and
  this report, golden or `STATUS.md` was changed. No open-items row and no decisions-register entry was written.
- No table was changed after the freeze commit; the self-check's points stand here only.
- Nothing was decided or certified. Every class in `hits.csv` and every verdict in `disagreements.csv` is a proposal for
  the Cowork side; the portion's certification waits on the later runs, P4's run and the user.
- The modified `tools/audit/claude_md_finer_archive.json` and the untracked paths present at the start were left alone.
