# Report: the audit's second pass over its third portion (L3), 2026-12-19

Instruction: `records/cc/instructions/cc_instruction_audit_pass2_portion3_2026_12_19.md`. Run by Claude Code (session on
`claude-sonnet-5-5`; the seven pieces and the seven self-checks on `model: opus`, as the instruction asks).
No STOP occurred. No second writer was needed: every piece returned a clean check on its first run.

## 1. Start, first checks, commits

- Start time: `2026-12-19T10:39:29+01:00`. Python: `3.14.3`.
- Check 1 (banner): records a fresh reader's check. Passed.
- Check 2: `git rev-parse HEAD` and `origin/master` both `74106d3ebf43337e848b24055283797024025a1d` (**the start commit**);
  `git remote -v` shows `upstream` push as `disabled`.
- Check 3: `size_cap_check.py` exit 0 (`SIZE CAPS: PASS`); `upstream_push_disabled_check.py` exit 0.
- Check 4: `git hash-object -w` on this instruction gave `96b992f4549931847d1b0fecad0406926b8b6ffa` (from the
  working copy; git warned of an LF-to-CRLF conversion on the file).
- Check 5: all seven blobs matched the table (progress.md `310688b0`, rulings log `1a6541f9`, P6 check `ac5aae68`,
  adjudication `.md` `9fd5f096`, `.csv` `9dee34b8`, harvest `4f52d53c`, check script `60fef464`).
- Check 6: nothing listed (`src/` clean; `pass2_portion3/` and `p3_pass2_sweep.py` absent).
- **Landing commit:** `52e326c5784b9face5b29f610e08779260a1f610` (HEAD and `origin/master` agreed). The check script
  run on an empty folder exited 2 with `missing table catalog.csv`, as the instruction says it should.
- **Freeze commit:** `f1990c623efb55338e7a22cdc88adbcdbbbfd916` (HEAD and `origin/master` agreed). It holds the sweep
  script and 23 tables, 24 files.

## 2. The check scripts, verbatim

```
p3 pass2 sweep: catalogue 7 of 7, rows 1179, hits 23 (new 17), patterns 31, remainder 3573, disagreements 0, problems 0
p3 pass2 batch 1: catalogue 15 of 15, rows 295, hits 39 (new 29), patterns 0, remainder 0, disagreements 8, problems 0
p3 pass2 batch 2: catalogue 15 of 15, rows 203, hits 53 (new 25), patterns 0, remainder 0, disagreements 0, problems 0
p3 pass2 batch 3: catalogue 15 of 15, rows 182, hits 37 (new 15), patterns 0, remainder 0, disagreements 0, problems 0
p3 pass2 batch 4: catalogue 15 of 15, rows 139, hits 52 (new 42), patterns 0, remainder 0, disagreements 27, problems 0
p3 pass2 batch 5: catalogue 15 of 15, rows 103, hits 95 (new 68), patterns 0, remainder 0, disagreements 49, problems 0
p3 pass2 batch 6: catalogue 15 of 15, rows 257, hits 69 (new 36), patterns 0, remainder 0, disagreements 1, problems 0
```

The `all` check (exit 0), verbatim. It printed **no NOTE line**: no batch hit repeats a sweep hit by its rule, and no
row has two pieces both giving a disagreement.

```
p3 pass2 all: hits 368 (new 232), notes 0, disagreements on 85 of 1179 rows, of which ruling-driven 80
```

**The self-checks (act 5) show that "notes 0" is not the whole truth about repeats.** The `all` check matches repeats by
its own rule; the self-checks found these instances recorded twice (see §7): H-3-12 and H-6-10; H-3-16 and H-6-60;
H-S-11/H-S-12 and H-6-24/H-6-25; H-S-19 and the second portion's H-7-42; H-3-37 and the second portion's H-4-13. The NEW
count of 232 is therefore somewhat high.

## 3. Verdict disagreements over 1,179 rows

Read from the `all` line: 85 rows, of which 80 ruling-driven (not errors) and **5 errors** (the rest feed P6's error
estimate). No row has both kinds, so the "counts once, as an error" rule did not apply. Per piece, from the tables at
the freeze commit:

- **Ruling-driven (80):** batch 1: 6 (the `SpanChord` fields, `harmonicvocabulary.h:279-284`); batch 4: 26
  (H-4-5 to H-4-30); batch 5: 48 (of which six are DUPLICATED to UNCLEAR, see §7 and the batch 5 self-check, point 2).
  Batches 2, 3, 6 and the sweep: none.
- **Errors (5):**
  - `harmonicvocabulary.cpp:425:branches:1` RULED to ASSUMPTION (DT-1, H-1-2);
  - `harmonicvocabulary.cpp:451:branches:1` RULED to ASSUMPTION (DT-1, H-1-3);
  - `progressionrecognizer.cpp:382:branches:1` FACT to ASSUMPTION (DT-1, H-4-1);
  - `groupinglayer.cpp:199:branches:1` RULED to ASSUMPTION (DT-1, H-5-1);
  - `notationimplodebridge.cpp:1121:branches:1` FACT to ASSUMPTION (DT-23, H-6-51).

**Tag disagreements (apart; no line of any `disagreements.csv`):** three hits. H-3-2: `jointnotationrecord.cpp:28`,
CONFIRMED to WRONG:L2. H-6-37 and H-6-38: tag changes in batch 6 (H-6-38 covers `sectionrecordadapter.cpp:70`, `:80`
and the four rows at `:302`, L2 to L3).

## 4. NEW hits and their proposed classes, by piece

(Read from `hits.csv` at the freeze commit; `-` and covered hits not listed.)

- **Sweep (17 NEW):** class 1: S-1, S-2, S-3, S-4, S-5, S-10, S-12. Class 6: S-6, S-7, S-8, S-9, S-13, S-14, S-15,
  S-16, S-19, S-20.
- **Batch 1 (29 NEW):** class 6: 1-2 to 1-16, 1-18, 1-19, 1-20, 1-23, 1-24, 1-25, 1-28, 1-30, 1-31, 1-34, 1-35, 1-38,
  1-39 (28). APPARATUS: 1-36.
- **Batch 2 (25 NEW):** class 6: 2-1, 2-4, 2-5, 2-6, 2-7, 2-10, 2-12, 2-14, 2-15, 2-16, 2-17, 2-19, 2-20, 2-21, 2-22,
  2-45, 2-46, 2-47, 2-48, 2-51, 2-52, 2-53 (22). APPARATUS: 2-3, 2-49, 2-50.
- **Batch 3 (15 NEW):** class 1: 3-3, 3-5, 3-10, 3-12, 3-13, 3-16, 3-23, 3-24, 3-25, 3-28, 3-37 (11). Class 5: 3-26.
  APPARATUS: 3-2, 3-30, 3-35.
- **Batch 4 (42 NEW), all class 6:** 4-1 to 4-31, 4-35, 4-37, 4-38, 4-39, 4-40, 4-41, 4-42, 4-49, 4-50, 4-51, 4-52.
- **Batch 5 (68 NEW):** class 6 (67): 5-1, 5-2, 5-4, 5-6 to 5-11, 5-33 to 5-37, 5-41 to 5-44, 5-46, 5-48 to 5-95.
  APPARATUS: 5-45.
- **Batch 6 (36 NEW):** class 1: 6-1, 6-3 to 6-11, 6-15, 6-18 to 6-22, 6-25, 6-36, 6-50, 6-51, 6-54, 6-55, 6-58,
  6-59, 6-60, 6-63, 6-64, 6-67, 6-68, 6-69 (30). Class 5: 6-2, 6-16. APPARATUS: 6-23, 6-38, 6-52, 6-53.

## 5. Per REVIEW type: rows read at the code, by batch

What each piece returned (the catalog `reason` lines hold the sentences):

- **Batch 1 (295 rows):** DT-1, DT-6, DT-8, DT-22: 133 (premise and code rows); DT-2: 122 (constants); DT-9, DT-17,
  DT-23: 105 (code and derived); DT-10: 65; DT-28: 40; DT-29: 162; DT-19: 3 include rows plus the module as a whole;
  DT-21, DT-30, DT-31: all 295.
- **Batch 2 (203 rows):** DT-21: 203; DT-8: 128; DT-9: 112; DT-29: 102; DT-1, DT-6, DT-10, DT-17, DT-22, DT-23, DT-30,
  DT-31: 101; DT-2: 74; DT-28: 43; DT-19: 13.
- **Batch 3 (182 rows), batch 4 (139 rows):** the pieces returned no per-type counts; each read its files whole and the
  catalog `reason` lines record what was found per type.
- **Batch 5 (103 rows):** all 103 rows for every one of the 15 types.
- **Batch 6 (257 rows):** all 257 rows for every type, in one pass; no per-type count was kept (rows split 162 premise,
  44 constant, 30 derived, 21 code).

Hits by DT (from the catalogs) are in each piece's `catalog.csv`; the sweep's are DT-3: 9, DT-12: 1, DT-16: 2,
DT-26: 6, DT-27: 5, and none for DT-4 and DT-5 (see §6).

## 6. Owed items (act 2, item 6) and the pieces' returned notes

**Item 6(a), the blind self-check's points.** Every batch returned which points became hits; nearly all typed points
did. The remainder, not catalogue instances, go to the adjudication:

- **Batch 1:** the constructor builds 37 entries, not 38 (point 1); the DT-7 never-fires paths (points 2 and 14: the
  `SeventhRequirement::None` and `Diminished` shorthands, the Coltrane entry); the possible specification gap that the L3
  specification does not carry the idiom-tags ruling (point 8); `h:300` "NEVER a binary match" is contradicted by
  `h:66-67` (point 13, second half; the self-check of batch 1 notes it as a possible missing hit).
- **Batch 2:** row 135's wrong cell (`HalfDiminished` exists, `analysistypes.h:145`); `functioncadence.h:99-101` and
  `functionmodulation.h:90-92` carry the same "exercised only by its unit tests" sentence that `--dump-fullspine`
  contradicts (only `functionoutput.h:66-68` became a hit); DT-7 material for P4: `cpp:370` always true once
  `cpp:368-369` hold, the phrase-boundary vote term constant for every admitted cadence, tryPlagal's ii branch firing only
  on a minor arrival.
- **Batch 3:** F-3-21 and its rows cite L3-S7 for the diatonic flag, and rows `jointrender.cpp:66`, `:72`, `:74`, `:76`
  cite L3-S27 for the case and sigil conventions, which it does not cover; the minor-key lowercase vi/vii convention
  differs between the grader (`dcml_parser.py:150-154`) and the model (unchecked whether minor-key vi labels were
  counted under a root the model reads a semitone lower).
- **Batch 4:** point 2 (the "never true" edge at `cpp:387` is false for bass-line entries), point 3 second half (F-4-2
  should be split), point 4 half, point 5 (F-4-10's wording), point 13 (DT-7), points 16 to 18 (the old layer numbering in
  `h:26-44` and `CMakeLists.txt:334-348` fits no catalogue type), point 19 (covered by F-4-7).
- **Batch 5:** point 5 (edge note at `cpp:178` wrong: the loop runs upward), point 9's remark, point 10's wording
  ("in production on both arms"; `analyzeSection` is legacy-only), points 14 and 15 (cosmetic; the DT-26 claim about
  integer 0/1 literals is by design, `gen_inventory.py:974`). Batch 5's self-check adds that point 15's DT-26 instance
  (`groupinglayer.h:141`, `groupinglayer.cpp:100` have no row) has no hit and should be an APPARATUS hit.
- **Batch 6:** points 12, 15 and 21 to 29 (cell corrections and wording), point 20 (DT-7), point 25 (RULED or THEORY at
  `sectioncadencedetection.cpp:117`); comments contradicted by the code with no catalogue type: `implodebridge.cpp:1126`
  ("Bass: root only"), `:930` ("Always written at key/mode boundaries"), `:76` (unused using-declaration).
- **Batch 7's points** were given to the batch whose files they name. Not owned by any batch (returned): batch 7 point 4
  (each bridge formats its own chord symbol; batch 6 wrote H-6-9 for the bridge side, the record side
  `jointnotationrecord.cpp:231` has no hit), point 7 (`jointnotationproducer.cpp:39-40` "dormant"), point 10
  (`jointfactadapter.cpp:480`), point 17 (L2 publishes no rivals, `jointdecoder.h:127-130`), and batch 6's point 6
  (`sectionrecordadapter.cpp:334-336`, contradiction not established).

**Item 6(b), the ruling of 2026-12-19, 09:22, item 2.** Applied by batches 1, 4 and 5 (80 lines, §3). Batches 2, 3
and 6 owe none (they wrote UNCLEAR, or no derived field there is test-written only). **For the adjudication, three
matters:**

1. **The ruling's premise about batch 4 is false in the blind table.** Batch 4's self-check (point 1) found that the
   blind pass wrote PUBLISHED, not UNCLEAR, for the 12 test-written input fields (h:115-170) and the 14 output fields
   (h:180-199, h:267); only the fields read by tests were UNCLEAR there. The instruction names only batches 1 and 5.
2. **The ruling's words ("fields that only tests write") do not strictly cover** the 14 batch 4 output fields, which
   `recognizeProgressions` writes and only tests and the default-off `--dump-progressions` call. They are covered by the
   adjudication's ground ("no production code writes them"), read broadly. Batch 1 applied the ruling narrowly (six
   `SpanChord` fields), batch 4 broadly. One reading should govern (batch 1 and batch 4 self-checks).
3. **Ten of batch 4's 26 ruling-driven rows have a second ground** that makes them blind-pass errors regardless of the
   ruling (`h:167, 168, 180, 181, 182, 191, 192, 193, 197, 199`): the two input fields are L4 intermediate quantities L3
   may not read (F-4-4), and the rest name a grouping host `SchemaSpan` (`groupinglayer.h:226-232`, five fields) that
   cannot hold them. The ruling-driven prefix removes them from the error count; the error rate may therefore be
   understated by up to ten rows. Likewise batch 4's H-4-5, H-4-7, H-4-8 (`blendRate`, `modeCueFactor`,
   `chordsOnlyFactor`) are written by nothing, not even tests, and a constant is never UNCLEAR (ruling 2026-12-16 20:39).
   Batch 5's six DUPLICATED rows (`h:192, 193, 195, 196, 202, 237`; H-5-80 to H-5-84 and H-5-94) were taken as
   "another word" in §5 item 6(b); the adjudication asked only about PUBLISHED, and the blind self-check's point 10 said
   "DUPLICATED stands". The duplication is kept in the hit text (H-5-5).

**The subagents' other returned notes (problems in files another piece covers; settling-table and blind-record
problems).** Condensed:

- **Settling table (`settle_reading_c.csv`):** lines 487-501 mark vocabulary units live on name-collision witnesses
  (`hasAnySeventh`, a local variable); `CadenceVoiceNote::pc` live only through `normalizePc`; `FunctionalCadenceType`
  live only through `fsCadenceTypeName` (`batch_analyze.cpp:2997`, a `--dump-fullspine` diagnostic). All traced as
  unreached.
- **Blind pass records:** the consumer and writer cells for the grouping, progression, function and vocabulary outputs say
  "tests only" from searches over `src/` alone; the batch tool's default-off dumps (`--dump-l6`, `--dump-progressions`,
  `--dump-fullspine`, `--dump-l5`) also call them (H-5-45, H-5-46, H-2-50, sweep P-15 and P-30). Batch 7's search Q-7-21
  missed `cadenceFired` (H-6-52) and Q-7-10 searched a function name, not the fact (H-6-53). No verdict moves.
- **Cross-batch:** `harmonicvocabulary.cpp:166, 450` match each member against its own position's local tonic, so a span
  across an L2 key change matches degrees against different tonics (from batch 4, a batch 1 file; H-1-4 records the
  window case); the mod-12 arithmetic of F-4-8 recurs at `functioncadence.cpp:34`, `functionresolver.cpp:38`,
  `functioncadence.h:128`, `jointnotationrecord.cpp:79`, `jointprimitives.cpp:312`, `chordslicedecoder.h:481`,
  `harmonicvocabulary.cpp:136`; `sectionanalyzer.cpp:784-786` puts `KeyArea::confidence` on two scales (sigmoid versus
  nats; DT-8); `jointprimitives.cpp:399-400` spells the augmented sixth's root as the tonic (DT-30);
  `RecordSegment::chordSymbol` (`jointnotationrecord.h:97`) is read only by tests; `sectionrecordadapter.cpp:209` gives
  every rival the committed bass pitch class with no spelling; `joint_record_tests.cpp:53` holds a third copy of the
  pitch-class name table; `functionmodulation.cpp:56` and `functionresolver.cpp:80` sum `tonicVote`; `jointdecoder.cpp:438`
  refuses `V/III` that the vocabulary admits.
- **Outside every portion file:** `src/composing/analysis/CMakeLists.txt:334-348` (old layer numbering) and `:209`
  (`hasAssertiveKeyConfidence` "driven by the notation bridge"; only legacy `analyzeSection` calls it);
  `harmonicrhythm.h:116-117` calls `analyzeRegions` "the live key path"; `textureclassifier.h:165` sets
  `ticksPerBar = 1920` by hand; `progressionrecognizer_tests.cpp:118-121` claims an order it does not check; `analyzed_section.h:112`
  names `kAssertiveKeyExposureThreshold`, which no longer exists, and `:27-30` is stale.

## 7. The seven self-checks (act 5), by piece

Each changed nothing and wrote nothing in the repository (the sweep's and batch 3's wrote one scratch file each, outside
the repository, in the scratchpad; the instruction said "write no file"). The tables are as frozen.
`git diff f1990c623e` on each folder is empty. Points, condensed; none is acted on, per rule 6.

- **Sweep (20 points):**
  - H-S-19 repeats the second portion's H-7-42 (same `chordanalyzer.h` comments); as NEW class 6 it is counted twice.
  - H-S-20's `sectionanalyzer.h:128` part is F-6-18; only `sectioncadencedetection.cpp:25-28` is new.
  - H-S-1 should name the second portion's H-3-15; H-S-6 and H-S-7 omit the recorded defense (layer rule #7: the modules
    compile free of the engraving headers); H-S-9 is doubtful as DT-3 (the seeds are provisional and are to be fitted in
    Phase B; tying them would create a DT-29); H-S-18 is the DT-6 duplication of F-3-15, F-5-14, F-6-13, not a DT-26;
    H-S-11 and H-S-12 are repeated as H-6-24 and H-6-25.
  - Catalog: DT-27's widened signature (every comment that names a unit against its arm) was not applied, so its count
    is a lower bound (it missed `analyzed_section.h:27-30`, which batch 6 found as H-6-58); DT-16 does not judge
    `sectionanalyzer.cpp:619` or the record adapter's `NoteModel::build`; DT-5's signature (zero or one consumer) is
    dismissed in prose with no hit lines; DT-3's "no second copy" holds over `src/` only (`sectionrecordadapter.cpp:70`
    copies `tools/notation_seams/exposure_constants.json`).
  - Remainder rules: P-30 disposes `functionresolver.h:77-78` and `functionrelationallabel.h:87-88` as "swept by its own
    pass" though both carry the same false "tests only" claim and no second-portion hit records them; P-31's text "names
    no unit of this portion" is not true at `regionanalyzer.cpp:816`; P-15 could have been an APPARATUS hit.
  - Script: the two-engine check runs one way only (Python re-checks `git grep`'s lines and never scans the files);
    `lines_of` counts a trailing newline as a line; `code_part` mishandles `*` lines and `//` inside strings.
  - `jointrender.h:38-40` "SINGLE SOURCE" is a borderline DT-26 not recorded.
  - The count checks matched: P-22 494, P-27 68, P-31 394 at the landing commit.
- **Batch 1 (16 points):** H-1-2 and H-1-3 quote the ruling only in part (its sentence goes on: "exact matching involves
  no choice; a tolerance threshold would need its own measurement"): ASSUMPTION is defensible but contestable;
  **H-1-39 (DT-28) does not hold** (L2 never sets the minor-seventh flag on a half-diminished chord, so `cd(2,HD)` is the
  only encoding that can match); H-1-38 is a DT-9, not DT-29; H-1-5 is weak and H-1-35 is a poor fit for DT-23;
  H-1-30 has no instance of its own beyond F-1-3; H-1-36's cause (the generator's brace walk) is unchecked; H-1-25's
  only place (`CMakeLists.txt:165-167`) is in no batch; H-1-14/15 understate (no reader, tests included); H-1-7 calls a
  table "harmonic minor" which is natural minor plus the raised seventh; British spellings ("realises", "recognised")
  against rule 9; two matters for the adjudication (ruling item 2 applied two ways; H-1-4 contradicts a blind reason).
- **Batch 2 (16 points):** three possible missed hits (`functioncadence.h:45-46` DT-1: the I-to-V half of the claim is
  false, and H-2-12 repeats it; `functionmodulation.h:58, 157-158, 176` DT-10: "key-agnostic" substrate is fed the home
  key's signature at `batch_analyze.cpp:3154, 3259`; `functionmodulation.h:69-70` DT-22: no code decides a relative pair
  by tonic vote); catalog DT-2 and DT-28 sentences misstate (the 59 constants are mostly interval definitions; a chord
  held twice in `FunctionUnitAssembly`); H-2-2 overstated; H-2-27 should be NEW or cite both F-2-2 and F-2-27; H-2-44
  records only ii-to-I (V-to-I6/4, V-to-bVI, V(7)-to-major were also traced); H-2-47 a weak DT-23; H-2-51's twin
  sentences not hits. `disagreements.csv` stays empty.
- **Batch 3 (checked every line):** **H-3-5 is false as written** (It/ii *is* a candidate: the row key
  `It | AugSixth | 6 | ii` is in `table1_chord_transition`, reaching the vocabulary at `jointdecoder.cpp:231-233`;
  reachable in production, not latent, and nearer DT-1); **H-3-24 is false** (OI-196 records this duplicate as a bounded
  interim retiring at OI-180 map item 2; a fourth copy is at `tools/joint_estimator/gen_spelling_establishment.py:48`);
  H-3-12 repeats H-6-10 and H-3-16 repeats H-6-60 (the `all` check did not flag them); H-3-19 is a DT-6, not DT-28;
  smaller points on H-3-4, H-3-13, H-3-25, H-3-27, H-3-29, H-3-35 (a second unrowed `while`,
  `jointprimitives.cpp:357`), H-3-37 (a repeat of the second portion's H-4-13, OI-226); two possible missed hits (the key
  tonic line-of-fifths at `jointnotationrecord.cpp:127` retyped at `jointprimitives.cpp:348`; the mod-12 normalization
  retyped at `:79`, `:137` and `jointprimitives.cpp:312`).
- **Batch 4 (14 points):** the three ruling matters of §6 (points 1 to 4); H-4-1's text omits §4.6's U1 ruling glossing
  "successive transpositions" and overstates "any music between"; H-4-37 and H-4-41 are the design's own rules (§0, §4.3,
  §4.5), not code departures; H-4-38's no-caller half is F-4-7; H-4-35's search scope short of rule 4; H-4-2 "recognised";
  H-4-49 weak as DT-22; the DT-22 catalog reason misses §4.6's "evidence weight scales with repetitions" (the code sets
  `priorStrength` to the maximum, ignoring `repetitions`); the DT-21 reason sits beside H-4-46/47, which are DT-19.
- **Batch 5 (11 points):** the missing DT-26 hit for owed point 15; the six DUPLICATED lines flagged for the
  adjudication; H-5-8 misnames the writer (`homeKey.normalizedConfidence`, the sigmoid, at `batch_analyze.cpp:3628`; drop
  the "nats" clause); H-5-3 should be withdrawn or marked a repeat of H-5-38; H-5-2 does not fit DT-4 (a private working
  map; nothing can be lost on any existing writer); H-5-33 mis-anchors L3-S40; H-5-41 overstates "by its own comment";
  H-5-44's `where` list incomplete and layer numbers are not DT-12 anchors; H-5-60 and H-5-62 are reached on the
  adjudication's ground, not the ruling's words; H-5-1 should name F-5-10; H-5-45's place should add the blind table rows.
- **Batch 6 (11 points):** H-6-63's reason for "no change today" is wrong (the record carries no `nextRootPc`; the
  legacy arm can change the label via `backfillNextRootPc`); H-6-2 and H-6-16 argue the constant is unfitted, yet no
  disagreement line (ESTABLISHED to UNFIT) is written for `sectionrecordadapter.cpp:70`, `:80`; H-6-10 is a second
  converter, not a second derivation; H-6-11's stated search does not settle the arm; H-6-20 omits the implode path
  (`notationimplodebridge.cpp:1403-1406`); H-6-52's scope; H-6-9 does not engage the ratified D2 ruling; H-6-68 weak
  against the carve-out; minor wording on H-6-57, H-6-6, H-6-60; owed points without a table line: point 10
  (`sectionrecordadapter.cpp:66`, `:78`), point 15, point 20 (DT-7), batch 7 points 3 and 6.

## 8. Time, by piece (the subagents' own reported durations)

| Piece | Pass (act 2) | Self-check (act 5) |
|---|---|---|
| sweep | 36.2 min (2,169,824 ms) | 10.7 min (641,260 ms) |
| batch 1 | 14.2 min (851,394 ms) | 7.9 min (474,581 ms) |
| batch 2 | 14.6 min (875,036 ms) | 8.2 min (490,331 ms) |
| batch 3 | 17.7 min (1,064,042 ms) | 9.5 min (568,122 ms) |
| batch 4 | 13.5 min (807,134 ms) | 6.4 min (382,639 ms) |
| batch 5 | 14.2 min (851,992 ms) | 5.6 min (333,165 ms) |
| batch 6 | 17.6 min (1,055,370 ms) | 8.0 min (480,439 ms) |

The seven passes ran together, so act 2 took as long as its slowest piece, the sweep (36.2 min); the six batches were
done in under 18 minutes. (The pieces did not themselves record their durations; the figures are the harness's.)

## 9. New problem types proposed (`DEFECT_TYPES.md` not edited)

1. **Comments that name layers by a superseded numbering** ("Layer 5/6", "L6 annotation", "Layers 3/5"). Raised by batch 4
   (self-check point 16: `progressionrecognizer.h:26-44`, `CMakeLists.txt:334-348`) and batch 5 (H-5-44, recorded as
   DT-12; `groupinglayer.h:33, 43, 72, 82, 97, 103, 107, 111, 179, 209, 234, 244`, `.cpp:44`). Under today's numbering
   "L3" is the layer the comment sits in, so `h:103`'s "Layers 3/5" misleads. No existing type fits: DT-12 concerns anchors
   to files and documents, DT-21 the tag table, DT-27 reach.
2. **A "tests only" consumer or writer claim made from a search over `src/` alone** while `tools/batch_analyze.cpp`'s
   default-off dumps also read or write it. This is DT-26's shape applied to the audit's own tables (H-5-45, H-2-50,
   sweep P-15/P-30); the second portion recorded one as APPARATUS H-9-43.
3. The generator's brace and `else if` blind spots (H-3-35, H-1-36: no row for `while` loops, plain `if` on a line with
   `else if`, and `substitution()`/`chordSkeleton({…})` entries) are an instrument defect (DT-19-adjacent) rather than a
   new type.

## 10. What would go to open-items rows (none written)

- The settle table's false live witnesses (`settle_reading_c.csv` 487-501 and the two others in §6).
- No new row for H-3-24 and H-3-37: batch 3's self-check shows the duplicate behind H-3-24 is already OI-196 (retires
  at OI-180 map item 2) and H-3-37 repeats the second portion's H-4-13, recorded as OI-226.
- The batch tool's default-off dumps reading outputs that records call "tests only" (one row for the blind-pass record
  cells and the headers' comments, H-5-45).
- The row list's missing rows (8 substitution entries at `harmonicvocabulary.cpp:322-359`, three branches with no row in
  `jointrender.cpp`/`jointnotationrecord.cpp`, `groupinglayer.h:141`, `.cpp:100`, `jointprimitives.cpp:357`) and the
  generator rule behind them.
- The stale manifest entry for `kAnnotateKeyConfidenceThreshold` (H-6-23).

## 11. What did not happen

- No build, test, measurement or code change; no specification, catalogue, record or open-items edit; `STATUS.md` not
  updated; `DEFECT_TYPES.md` not edited.
- No second writer was started: no piece stopped early or returned a non-zero check on a clean tree.
- The sweep's P-20 (comment symbols) searches only the C++ sources; run over all of `src/`, its lookup stalled about
  eight minutes and the sweep subagent stopped its own run of its own script. (Its catalog reason says so.)
- The sweep ran only at the landing commit (`52e326c578`). The tables were frozen at `f1990c623e`; `src/` and the batch
  tool did not change between them (the sweep's self-check confirmed it).
- The act 3 `all` check printed no NOTE lines, though the self-checks list five repeats (§2); none was corrected, as no
  table is changed after the freeze (rule 6).
- No per-type row counts were returned by batches 3 and 4, or kept by batch 6 (§5).
- Batch 4 used the shell's `grep` once on `settle_reading_c.csv` (rule 3 slip); the hooks refused a few shell reads
  (`git status`, `ls`, `python -c` over repository paths) before they ran; the sweep, the self-checks of the sweep and of
  batch 3 each wrote one scratch file outside the repository.
- The portion is not certified: that waits on P4 and the user.
