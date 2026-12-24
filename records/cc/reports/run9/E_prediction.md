# E — prediction (run 9, piece E: the 52 empty DCML movements diagnosed; read-only, no patch)

Written 2026-12-23, before any measurement of mine. Worktree `C:/w9/E` at the landing `c38c69fcb2`.
Files I read before writing it: the instruction §1 and §4 E; `records/cc/reports/run8/D_joint_table.md`;
run 8's `D_findings.md` and report §2; `open_items/OI-215.md`, `OI-226.md`, `OI-227.md`;
`jointdecoder.cpp` (at the landing); the instrument commit `a5d10a328d` (`scanCoverage`, reverted at
`383429961f`); `cc_oi199_joint_p3_p4_report.md` §1, §3.1; `tools/audit/oi199/task1_predictions.md`;
`pipeline_snapshot_tests.cpp` `countUncoverableEvents` and `kLargeCorpus`; the S-1 patch's facts mode;
run 8's E2 manifest (`C:/Users/vince/AppData/Local/Temp/claude/s/955702481956/scratchpad/D/E2/E2_manifest.json`,
run 8's scratchpad, read only).

## 1. What I will measure

1. **The 52.** Their list, corpus and score file (`tools/dcml/<corpus folder>/MS3/<stem>.mscx`, the job path
   of run 8's `d_establish.py` :81-84).
2. **Per-event facts** of each score's whole Piece, from `binS/batch_analyze.exe <score> <out.jsonl>
   --span-study <req>` with the request `{"mode": "facts", "selections": []}` (S-1's facts mode; the field
   `onsetPcs` is `Piece::evOnsetPcs`, S-1 patch :576). One process at a time. If S-1 is not committed (no
   `binS`), no flag that exists gives a DCML `.mscx` score's per-event onset pcs (`--joint-adapter-facts`
   loads only `<artifact-dir>/../corpus/<stem>.xml`, `batch_analyze.cpp:5015`, the MusicXML importer), and the
   diagnosis is **not established**.
3. **The scan** (a scratchpad Python script): for each window `[i, j)`, `j − i ≤ 4`, the three gates over the
   window's onset-pc union, with the key prune mirrored, using `tools/joint_estimator/probe_decoder.py`'s
   `Vocabulary` (over `tables_all.json`) and `ChordCache` (the Python reference the C++ was ported from
   byte for byte); outputs per event: coverable or not and, when not, the class `scanCoverage` used
   (`memberOverlapPure`, `memberOverlapRich`, `fitBlocked`, `rootOnly`); and, beyond `scanCoverage`, **the
   DP's reachability** of every boundary (boundary `j` reachable iff some reachable `i ∈ [j−4, j)` has a
   non-empty candidate list for `[i, j)`), so the scan predicts the decode's completeness itself.
4. **The establishment (#19):** (a) per large score and per gate, `scores[].coverage` of
   `tools/audit/oi199/joint_firecount_large.json` (`uncoverable`, `uncovMemberOverlapPure`, `uncovFitBlocked`,
   `uncovMemberOverlapRich`, `uncovRootOnly`) and `adapterEvents`; (b) the `< 2 onset pcs` proxy against
   `uncoverableEvents` of `tools/notation_seams/large_score_profile_counts.json` on the 13 scores where it is
   above 0; (c) **an oracle beyond the brief's**, named here before running: the scan's reachability verdict
   against E2's exit codes on all 586 movements (3 on the 52, 0 on the 534), and the facts' `nEvents`
   against the event count each E2 empty line printed.
5. **For each of the 52:** the first uncoverable event (tick, measure, beat), its gate, the passage's notes in
   plain words; where no event is uncoverable but the end is unreachable, the first unreachable boundary.
6. **The extra check:** whether any `tools/corpus/baroque/*.ours.json` (352) has an empty region list (read
   the committed outputs; no run).

## 2. The gates, exactly (`src/composing/analysis/joint/jointdecoder.cpp` at `c38c69fcb2`)

- **segCap = 4:** `decodePiece(fx.piece, adapter, vocab, cache, 4, …)` (`tools/batch_analyze.cpp:5382`); the
  DP tries `i ∈ [max(0, j − segCap), j)` (`jointdecoder.cpp:1038`) and skips an unreachable start
  (`:1045-1046`, `:1068-1069`).
- **The window's facts** (`candidateStates`, `:669-701`): `onsetPcs = ⋃_{e∈[i,j)} evOnsetPcs[e]` (`:673-676`);
  `nOnset = popcount(onsetPcs)` (`:678`); `maxNcts = max(1, j − i)` (`:679`). `evOnsetPcs[e]` is the pcs of
  the notes whose onset lies in event `e`, **notes of measure 0 (the anacrusis) left out** (`Piece::prepare`,
  `:109-131`).
- **The key prune** (`candidateKeys`, `:644-667`): the 24 keys sorted by `(−|onsetPcs ∩ collection(t, m)|,
  t, minor?1:0)`, the first `kKeyPruneTopK = 6` (`:47`, `:659`) kept, plus the signature major key
  (`sigKey`, `:836-843`: the major key whose collection has the signature's fifths) if not among them.
- **(1) ROOT-PRESENT** (`:684-686`): skip unless `info.root` exists and `(onsetPcs >> root) & 1`.
- (mem invalid, `:687-689`: skip if `info.mem` absent.)
- **(2) MEMBER-OVERLAP** (`:690-693`): skip if `present < min(2, popcount(mem))`, `present =
  popcount(mem & onsetPcs)`.
- **(3) FIT** (`:694-696`): skip if `(nOnset − present) > maxNcts`.
- **The empty decode** (`:1172-1175`): `V[N].states.empty()` → `complete = false`.

## 3. Premises

| # | Premise | Status |
|---|---|---|
| P1 | The 52 are the movements of `D_joint_table.md`'s list, each exit 3 with "the decode is not complete (N events; no state reaches the end of the piece)" | **verified**: the table's list has 52 keys (6+21+6+2+6+2+8+1); E2's manifest: `rc_counts {0: 534, 3: 52}`, the rc-3 keys equal the table's list, all 52 stderr reasons that one (script run 2026-12-23, output in this session) |
| P2 | `--joint-inference` and `--span-study` facts build the same Piece | **verified at the code**: both call `buildAdapterFacts(score, stem)` with no excluded staff on the score `loadScore` returns (`batch_analyze.cpp:5379`; S-1 patch :970); **unverified at the objects** until the facts' `nEvents` is compared with E2's printed counts (§1 item 4 (c)) |
| P3 | Given a reachable start `i` and a non-empty candidate list for `[i, j)`, boundary `j` becomes reachable in the DP | **verified at the code** (`:1102-1158`): `haveBack` is true whenever `V[i]` has a start or states (same-key (b) or key-change (c), which needs only one `keyBest` of another key); the one other skip is `cscore == NEG_INF` (`:1107`), returned only for an absent `mem` (`:365-366`, `:438`), which gate (mem) already removes. **Unverified:** a finite-weight term summing to −∞ (a table log 0) would also be skipped; `trContentNegInf` counted 0 on the four large-score decodes of 2026-07-28 (`joint_firecount_large.json` `decodeAggregate`) |
| P4 | `probe_decoder`'s `Vocabulary` + `ChordCache` give the C++ `Vocabulary` + `ChordCache` classes, roots and members | **unverified directly**; the C++ is a byte-for-byte port with segment-exact decode parity (`--joint-decode-corpus`); established here only through §1 item 4 |
| P5 | The large scores' adapter facts are unchanged since 2026-07-28 | **unverified**; checked by `adapterEvents` per score |
| P6 | `scanCoverage`'s classes: uncoverable = no `≤4` window containing the event admits a candidate; `pure` = no containing window has `nOnset ≥ 2`; else by the deepest gate a rich window reached: 3 → `fitBlocked`, 2 → `memberOverlapRich`, else `rootOnly` | **verified** at `a5d10a328d` `jointdecoder.cpp` (`scanCoverage`, diff lines 199-245); "deepest gate" is read from its `AdmitStats` (to be read in the same diff before the scan is written) |

## 4. What I expect (written before measuring)

- **Establishment (a):** the 312 / 291 / 21 / 0 / 0 per score reproduced exactly on at least 20 of the 23
  scores; any score that differs differs because its `adapterEvents` differs (the adapter changed since
  2026-07-28). **(b):** the proxy equals `uncoverableEvents` on all 13. **(c):** the reachability verdict
  agrees with E2's exit code on **586 / 586**, and `nEvents` equals E2's printed count on 52 / 52.
- **The 52, explained by the two gates:** all 52 have an unreachable end. I expect **≥ 48** to contain at
  least one structurally uncoverable event; **0 to 4** to have every event coverable but no tiling that
  reaches the end.
- **Which gate:** the member gate on `< 2` onset pcs (`memberOverlapPure`, OI-215) is the first blocking
  event in **≥ 45** of the 52; the fit gate (OI-227) in **0 to 3** (keyboard and quartet textures are rarely
  dense enough for `nOnset − present > 4`); `memberOverlapRich` and `rootOnly` in 0 to 2 each.
- **The passages, in plain words:** two kinds dominate — (i) **an anacrusis of four or more events**, whose
  notes `prepare()` leaves out (measure 0), so the first event has no window with two onset pcs: I expect
  **10 to 30** of the 52; (ii) **a single pitch class repeated or held in every voice that moves for four or
  more events** (a unison or octave passage, a repeated-note figure over held notes, a pedal note alone): I
  expect **15 to 35**; rests and fermata pauses the rest.
- **Chorales:** **0 of 352** analyze empty.
- **Load:** facts mode makes no decode; I expect a few seconds per DCML score and under a minute per large
  score; one process at a time, about 640 runs (586 + 23 + reruns if any) in total.

## 5. What would be a surprise (a STOP for the measurement, #13)

A large-score count the scan does not reproduce with the adapter's events unchanged; any of the 534
complete movements the scan calls unreachable, or any of the 52 it calls reachable (then a cause outside the
gates empties the decode, and the gates are reported as not the whole cause); `nEvents` differing from E2's.
