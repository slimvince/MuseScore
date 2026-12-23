# Run 7, act 9 — reviewer V2: the C++ commits

Reviewed: B4 `663076e106`; B1 `f12bf6efc3`, `c882f2a785`, `7adf257ca0`, `bc2f85900b`, `28b050e76d`; B2-1
`19bc455a36` (B2-2 held); B3 `c40f5a4e65`, `7ec815844f`, `a13c7082b4`; B5 `54cdc0575d`, `480ea71a76`, `a83614ca86`;
P2 `fa953c483a`; P4 `92e1ae24ef`, `25300827fc`; P5 `38e4a290b0` (P3 held, never committed). Each diff was read with
`git show`. Row texts: `hits.csv` of `tools/audit/specaudit/pass2_bundle47/` for H- rows, the adjudication CSV for F- rows,
run 6's `K4_lines.csv` / `K7_lines.csv` for B5's rows. Evidence: each piece's `prediction.md`, `lines.csv`, patches;
`C/<patch>_run.txt`, `C/<patch>/pretest_before.txt`, `C/B1-5_redo_run.txt`, `C/B2-1_last_run.txt`, `C/B2-2/`,
`C/P5-1_extra.txt`, `T/timings.txt`.

My own check (read-only, under `V2/spot/`): the start copy `bin/batch_analyze.exe` against HEAD's
`ninja_build_rel/batch_analyze.exe` on bwv227.7 and bwv284 (Baroque) for the eight diagnostic flags that
`run_bach_preset.py` does not pass and that B1-2, B2-1, B3-3 and B5 touched (`--decode-keymode`, `--decode-chords`,
`--dump-region-keymargin`, `--dump-fanout`, `--dump-vl`, `--validate-slices`, `--reachback-ab`, `--dump-joint-probe`):
all 32 runs exit 0; 12 of the 16 pairs are byte-identical; the other 4 are identical once their wall-time keys are dropped
(`offMsTotal`/`onMsTotal` for `--reachback-ab`, `sliceMs` for `--validate-slices`) (`V2/spot/cmp.txt`). This fills a gap in the
session's proof (point 2.6 below).

## 1. First-kind points

All six are **wrong verdicts in the pieces' `lines.csv`** (they go into `worklist_verdicts.csv` in act 10). None of them
comes from a commit's code. The code of each commit is right and moves nothing it should not. The commit subjects claim
no row closed. So the fix is the verdict record, **not a revert**: a revert would undo correct, proved code. One test
applies to every row below: a row is `fixed` only when the defect its text names no longer holds at HEAD. For each of
these six, the defect still holds.

**1.1 `480ea71a76` (B5-2): H-7.18-8 is `fixed`; it should be `held`.** The row (DT-9, `tools/theta_fit.py:85`) says
theta_fit grades each F-B fire only on the region where it fired, so the slices the fire re-resolves are "counted
nowhere". B5-2 makes the dump able to mark those slices (`--fullspine-fire-trace`: `l5ReresolvedAfterFire`,
`l5ChangedByFire`). theta_fit.py is unchanged, though, and still grades only the fired region. Its docstring (lines 36–39 at
HEAD) still says "The dump does not mark the re-resolved slices, so this tool cannot check that proxy", which is now
stale. Verdict: `held`, producer half done in `480ea71a76`, consumer half in `tools/theta_fit.py` (a later piece). Run 6's
note (K4_lines.csv: "The fix lies in the producer") named the producer as the missing prerequisite, not as the whole fix.

**1.2 `480ea71a76` (B5-2): H-7.18-9 is `fixed`; it should be `held`.** The row (DT-2, `theta_fit.py:89`) says theta_fit
reads the dumps with no check, so a dump made with `--no-fine-grain-override` gives counts with no warning. K4-3 (run 6)
added the preset and analysisPath checks. B5-2 adds a manifest stamp (`--dump-manifest`, `fineGrainOverride`
live/disabled). theta_fit.py still does not read that stamp, so a no-override dump still passes without a warning. B5's own
note says "theta_fit.py reading dumpManifest.fineGrainOverride is a later piece's". This is the same situation as
H-7.7-17, which B5 rightly marked `held` with "producer half done".

**1.3 `54cdc0575d` (B5-1): H-7.18-16 is `fixed`; it should be `held`.** The row (DT-6, `theta_fit.py:190`) is the #6
copy: theta_fit's `bar()` re-implements `overrideBar` in Python. B5-1 lets `--param-override` move θ, and B5-2 publishes
`overrideBar`. The Python copy is still there. B5's note says "theta_fit.py's Python bar() copy stays until a piece
owning theta_fit.py replaces it". The duplicate the row names still exists.

**1.4 `54cdc0575d` (B5-1): H-7.15-5 is `fixed`; it should be `held`.** The row (DT-3, `tools/stage5_fit_driver.py:69`)
says PARAMS stores each production value a second time as a literal, agreeing by history. B5-1 publishes the delivered
values (`--dump-param-defaults`), so the copy *can now be compared*. The literals are unchanged, and nothing compares
them yet. The fix lies in `tools/stage5_fit_driver.py` (not B5's file).

**1.5 `480ea71a76` (B5-2): F-7.18-7 is `fixed`; it should be `held`.** The finding is "F-A population taken before the
override test: wrong population". That population is collected in `theta_fit.collect_fa_mods`, which still takes
`isModulation && cadenceConfirmed`, as B5's own note says. B5-2 publishes the override decision (`overrideFired`)
that the reader needs, and that is all. B5's measurement shows that at the current θ the two populations coincide on this
corpus (75 of 75). theta_fit scores *other* θ values against this population, though, so the defect is live.

**1.6 `19bc455a36` (B2-1): F-7.4-2 is `fixed`; it should be `waits`.** The adjudication reads "the graded phrase positions
are the L1.5 boundary detector's picked set … The tool should say it grades a proxy until then; the real fix follows the
L3 build". B2-1 makes the disclosure, in the dump comment, in compare_l6_oracle's docstring and in its printed first
line. The code still grades the proxy. B2's own twin row F-7.4-3, given the same kind of disclosure in the same commit,
is marked `waits`. F-7.4-2 should match: `waits` on the L3 build (L3-S8 to S14), interim disclosure in `19bc455a36`.

**Behavior tests:** each commit that changes behavior has a test that fails on the code before (pretests read: B1-4
Harpsichord 0 regions; B1-5 two of five checks; B3-2 exit 0 and output written; B3-3 exit 0; B5-1/-2/-3 unknown
option or name; P2 produce count 1 ≠ 0; P4-2 3,530 and 153,535 emission queries ≠ 42; P5 not compilable before, and its
named assertion "worker batches > 0 at 7 threads" would fail, since the code before has no parallel path). **No
output, golden or committed record moved:** every run file shows the suite at the expected counts (composing
1187 → 1189 at P4-2 → 1192 at P5; notation 74 → 77 at P2, 3 disabled; snapshot 13 passed + 1 skipped, as at the start,
`G0/suite_start/snapshot_2.txt`), and Baroque/Jazz/Default byte-identical. For B1, B2 and B5 the last patch also shows
the legacy and dump passes byte-identical. a8 sanity is equal and the fingerprints are equal. **No first-kind point on any
output, golden or record.**

## 2. Other points

**2.1 B2-2's hold cause is right.** `C/B2-2/suite/test_batch_analyze_B2.txt`: check 1 (`--validate-slices` counts)
passed on both inputs. Check 2 failed with "the staff the tool excludes (1, part 'Chords') still has a reduced line;
staves [0, 1]". After B1-4 (`bc2f85900b`) the tool excludes a staff by `engravingbridge::staffIsEligible`, whose
chord-track test is the marker "Chord Track" (`regiontonecollector.h:75`), not the old case-insensitive substring "chord".
A part named "Chords" is no longer excluded, so the test's premise is gone. Further:
(a) after B1-4 the tool's `excludeStaves` and the note model's `staffEligible` flag (`note_model.cpp:224`) use the **same**
predicate. The tool reads it at tick 0, the note model at each note's onset. They can now differ only where an instrument
changes mid-score (a drumset change). H-7.4-15's divergence has mostly dissolved, so its remake should re-check whether it
is still a defect (probably `not-a-defect-now`, or narrowed to instrument changes).
(b) F-7.4-1 and H-7.4-3 (the `runSliceValidation` part) do not depend on staff exclusion and could be split out and
re-proved alone.
(c) **For act 10:** B2's `lines.csv` marks F-7.4-1, H-7.4-3 and H-7.4-15 `fixed` by B2-2. Since B2-2 is held, all
three must be `held` (B2-2, with this cause) in `worklist_verdicts.csv`.

**2.2 The act 8 reading ("P4/P5 speed-ups far below prediction") is right, with three qualifiers.** `T/timings.txt`:
Brandenburg 4 III `--joint-inference` 106.1 s before, 101.4 s after (−4.4 %), against P4's prediction of −30 % to −70 %.
P5 at one thread 101.1 s, at the default 101.4 s: no gain, against a prediction of 1.4× to 3×. The decode-parity test:
19.6 s → 18.3 s (one thread) / 18.4 s (default).
(a) Each figure is **one run**, with no uncertainty (#24). The 4–5 % is not shown to be outside run-to-run noise. The
supported statement is "no speed-up established", not "a 4 % speed-up".
(b) Act 8's "after" is HEAD's build, so `P4_after_b4` already includes P5 at the default thread count. P4 alone is never
timed. `P5_after_b4_t1` (P5 forced to one thread) is the closest stand-in.
(c) Both predictions were labeled ASSUMPTION, and both are falsified. That is a #3/#13 surprise, not just a shortfall. P4-2's
own pretest shows that the emission queries fell from 153,535 to 42 per bwv324 decode with no visible change in wall time.
So the per-note emission and spelling lookups were not where the decode's time went. Paste 2's basis was a single
minidump stack (`cc_report_audit_bundle47_pass2_p4_2026_12_20.md` §10.1 item 1). Not established, offered only as places
a profile should look: the transition pass (string-built `stateEnc` and `keyEnc` keys, `chordTransLogp` / `entryLogp`
through `katzQuery` and the `m_apportionCache` string keys, `keyTransLogp` string cells), and P5's per-boundary pool
synchronization (one mutex/condition round-trip, waking up to 23 workers, at every one of thousands of boundaries).
A profile should come before any further performance remedy (#5, #17).
**For the user:** P4 and P5 are proved bit-identical, but they bring no measured gain. P5 adds a per-decode pool of up to
`hardware_concurrency()−1` threads (in the app as well). Keeping it is a choice worth putting to the user.

**2.3 P2's act 8 timing has no "before".** `T/timings.txt` has `P2_after` only. The brief asked for a "before" on the
start copies with tests that exist at the start. P2's timing test exists only after the patch. That test does time both
branches in one build (nothing shown: 0.0166 ms, 0 produces; shown: 26,679 ms, 1 produce, K279-1). Together with P2's
pretest (before the patch, a nothing-shown call produced once), this stands in for the before. The report should state
that departure.

**2.4 H-7.3-11 (`28b050e76d`) `fixed` with no test, against H-7.3-37 `held` for having no failing test.** Both rows
are DT-23 and both have no known input. B1 fixed one (a stderr count on a branch it calls unreachable) and held the
other. The H-7.3-11 change is behavior on an unreachable path only, and its note says no test can fail. That is
defensible, but rule 6 asks a behavior change for a failing test. One treatment for both rows, or a stated reason for the
difference, would make the verdicts consistent.

**2.5 H-7.1-14 (`c40f5a4e65`): the same false claim remains in `jointrender.h:49-50`** ("the coarse .ours.json quality
string a8/compare_rn grades"). B3's files did not include the header, and B3's note says so. The row's line is fixed. The
header twin needs a home: an open-items row, or the next piece that owns `jointrender.h`.

**2.6 A proof gap, now closed by my spot-check.** Act 7's passes cover the default output, the legacy pass and
`run_bach_preset`'s seven dump flags. Eight diagnostic flags touched by B1-2 (keymargin bar), B2-1 (decode helpers,
reach-back defaults), B3-3 (the writer helper) and B5 (joint-probe signature, manifest wrapper) were never compared before
and after. My check (top of this file) finds them identical on two chorales, so code reading and spot-check agree.
B1's own `legacy_diag_compare.py` covered standard/section/notation/extras/keymargin/keycand/diagnose.

**2.7 B3-1's preset-carrier edits (H-7.6-12, H-7.6-14) act only on the legacy arm.** The joint corpus passes never apply
the preset (H-7.6-29). The legacy Baroque pass after B5-3 covers them for Baroque only. Jazz and Default legacy were never
compared. They are neutral by code reading: `analysistypes.h:196` gives `bassNoteRootBonus = 0.70`;
`harmonicfunctionlayer.h:127` gives `kWStepIn = 0.125`; the `getRegisteredGlobal("kWStepIn")` read comes before any write
(the only writes are `applyGlobalOverride` after it and `loadAndApply` later still); `chordPrefs` is default-constructed
(`batch_analyze.cpp:6050`).

**2.8 The session's own check of B1-5's explained differences crashed.** `C/B1-5/ldc_explained.txt` is a traceback in
`B1/check_explained.py`. The "explained 20 / explained 9" in `C/B1-5/ldc.txt` therefore rests on B1's
`legacy_diag_compare.explained()`. I read its logic: it checks at the objects (keycand: the old entries as a prefix plus
`{tick, error}` stubs only; diagnose: per number, the old block among the occurrences, numbered 1..n, n on each). So the
claim holds. B1's predicted side figures hold: keycand differs on all 20 scores, diagnose on 9 (the repeated-number
ones). No tracked tool reads either dump (`git grep` over `tools/` outside `tools/audit/`).

**2.9 H-7.6-23 (`a13c7082b4`): the row's consumer clause.** The row ends "and a consumer such as c1_reliability.py then
skips the missing key-margin dump without a count". The producer now exits 1. c1_reliability's silent skip is unchanged,
and B3 notes it as not its file. The row as a whole is reasonably `fixed` at the producer. The consumer clause should be
carried with the c1_reliability work.

**2.10 `test_batch_analyze_B3.py` passes without its behavior checks** when run with no `--batch-analyze`: it prints
`SKIP` and exits 0. The session ran it with the executable (every run file shows "all 3 checks run passed"). A later
suite invocation that drops the argument would pass with nothing tested. Making the argument required, as B1's and B5's
scripts do, would close that.

**2.11 B1-4 changes the default output on non-corpus scores, by design.** A part named "Harpsichord" or "Clavichord",
or a staff whose part is hidden, is now handled by the analysis' own predicate. The corpus is unaffected (352 of 352
scanned, none affected), so act 7's rule holds. Anyone reading old `.ours.json` files of such scores should know
about it. Worth one line in the report.

**2.12 Verdicts I checked and agree with:** B4: H-7.1-1 and H-7.1-4 fixed (I checked the per-candidate claim against
`postscoringgates.cpp:496-519, 560-578`: the counter is never below the number of changed swap decisions); H-7.1-3, -5, -7
and -8 held. B1: F-7.2-12 and F-7.3-1 (the engravingbridge predicate equals `notationanalysisinternal.h:50-85`), H-7.3-10,
-17, -18 (I checked the call chain at `localmodulationdetector.cpp:102` and `jointkeydecision.cpp:174`), -25 (I checked
`deriveBaseRomanNumeral`, the same computation), -33 and -36 fixed; the src-half holds (-14, -16, -19, H-7.2-39) and the
output-moving holds (-6, -9, -12, -20, -31) are right. B2-1: H-7.4-7, -11 (the `regionanalyzer.h:102/108/119` defaults
equal the literals), -13, -26 (`phraseboundaryview.cpp:461-464`) and -27 fixed; the dump-moving holds are right.
B3: H-7.2-54, H-7.6-5, -7, -10, -11, -12, -14, -31 (`convertNotationRegions` is one-to-one, lines 782-792), H-S-7 and
H-S-9 fixed; H-7.5-38 already-fixed; the G3 and elsewhere holds are right. B5: H-7.7-17 and H-7.8-20 held (D2 halves).

**2.13 Code notes (no action needed):** P5's comment "at most min(threads, n) threads take part" overstates a little.
Workers created by an earlier, larger batch all wake for a smaller one and find no work. The results are unaffected.
P5's thread safety I checked at the code: workers call only `segmentFeatures` and `weightedContent` through stored
`ChordInfo` pointers (`ChordCache` is an `unordered_map`, whose element references survive a rehash). The only mutable
adapter state, `m_apportionCache`, is reached only from `entryLogp` and `chordTransLogp`, which run in the sequential
transition pass. The local statics are const. `contentScores[contentAt++]` is the first statement for every candidate, as
`content(...)` was, so the indices line up.

**2.14 Order:** B4 (`663076e106`) landed before L's four Python commits (act 6), so act 7 began before act 6 ended. Its
a8 sanity equals `RB/a8_after`, and the two touch no common file, so nothing follows from it. I note it only for the
report's §8.
