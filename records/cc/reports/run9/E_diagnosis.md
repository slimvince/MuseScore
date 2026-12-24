# E — the 52 empty DCML movements diagnosed (run 9, piece E; read-only, no patch)

Worktree `C:/w9/E` at the landing `c38c69fcb2`; the study's executable
`C:/Users/vince/AppData/Local/Temp/claude/s/821864855154/scratchpad/binS/batch_analyze.exe` (after S-1, `bdf3cbe4eb`;
sha256 `ed84c816f3aff9ce03e0239f3690664f73f9c5d5dfe7c38388f434f561b30630`). Prediction written first:
`C:/Users/vince/AppData/Local/Temp/claude/s/821864855154/scratchpad/E/prediction.md` (and, before check E-0,
`prediction_addendum_E0.md` in the same folder). Every figure below comes from a generated file in that folder, named
beside it.

## 1. Result

**All 52 are explained by OI-215's member gate.** On every one, the decode's first dead end is a stretch where every
segment of up to four events that the decode can start holds fewer than two onset pitch classes, so no candidate passes
`candidateStates`' member gate (`jointdecoder.cpp:690-693`). **OI-227's fit gate explains none:** 0 fit-blocked events
in the 52 (`summary52.json`). No movement is left unexplained. The passages are of three kinds (`summary52.json`,
`E_diagnosis.csv` column `plain_words`):

| kind | movements | what it is |
|---|---|---|
| **the anacrusis** | 17 (the dead end is in measure 0) | `Piece::prepare` leaves out every note of measure 0 (`jointdecoder.cpp:111-112`, OI-184(a)), so the anacrusis events start no pitch class. With 4 or more such events, or fewer followed by a single pitch class on the downbeat, no window from the start passes. In **14** of the 17 the rest of the piece reaches the end once the anacrusis events are dropped (`after_pickup.json`): BWV807 Gigue, BWV811 Gavottes I and II, BWV814 Allemande, BWV815 Gavotte and Air, op. 18/2 iii, op. 18/5 iv, Wq 55/3 i and iii, Wq 57/2 iii, Grieg op. 43/4, K280 iii, K333 i. In 3 (op. 127 ii, Chopin op. 24/4, K310 ii) a later passage blocks as well. |
| **a single pitch class at the opening** | 8 (dead end at event 0, measure 1) | The cello's repeated B♭ that opens op. 59/1 ii; the viola's G octaves that open op. 130 finale; Chopin op. 30/3 (A♭ repeated), op. 7/5 (G octaves), B. 73 (F octaves); Corelli op. 1/9 i (G in bass and organ) and op. 4/1 iii (repeated A); Tchaikovsky's "Hunt" (D octaves). |
| **a single pitch class later in the piece** | 27 | Unison or octave passages and repeated notes in one voice while the others rest or hold: e.g. op. 18/1 iii m. 86-89 (all four on C), op. 18/4 ii m. 142-144 (violin I alone on F), op. 95 i m. 72 (violin I's A♭ octaves), K457 ii m. 56 (B♭ repeated in the bass under a held chord). Held notes count for nothing here: the gate reads only the pitch classes that start in the window. |

**Five dead ends are tiling dead ends**, not a single uncoverable event: op. 18/1 ii (m. 106), op. 74 iii (m. 425),
op. 127 iv (m. 268), Wq 55/4 iii (m. 64) and K284 iii (m. 98, its first event uncoverable by itself is later, m. 170).
In the first four no event at all is uncoverable by itself; K284 iii has three, all after its dead end. In each, a chord sits next to a stretch
of one pitch class. A segment that reaches the chord has to end inside that stretch, and from there every segment holds
one pitch class. Each one is still the member gate (every window leaving the dead end: deepest gate 2, one onset pitch
class, `results_empty52.json` `deadEnd.windows`).

**Counts** (`summary52.json`): 52 dead ends, all member gate on fewer than 2 onset pitch classes. 48 movements hold at
least one event uncoverable by itself: 298 such events, all `memberOverlapPure`, with 0 `fitBlocked`, 0
`memberOverlapRich` and 0 `rootOnly`. By corpus: Beethoven 21, Mozart 8, Bach suites 6, Chopin 6, C. P. E. Bach 6,
Corelli 2, Grieg 2, Tchaikovsky 1.

**The extra check (not ruled):** **none of the 352 chorales** of `tools/corpus/baroque/` analyzes empty. All 352 have
`analysisPath` `joint`, and the fewest regions any has is 18 (`chorale_empty_check.json`; committed outputs read, no
run).

## 2. The instrument and its establishment (#19)

**The facts:** `binS --span-study <req>` with `{"mode": "facts", "selections": []}`. Its whole-Piece line gives
`onsetPcs = Piece::evOnsetPcs` per event. The Piece comes from `buildAdapterFacts(score, stem)` on the score
`loadScore` returns, the same call `--joint-inference` makes (`batch_analyze.cpp:5379`; S-1's `runSpanStudy`). No
other existing flag gives a `.mscx` score's onset facts: `--joint-adapter-facts` loads only `<dir>/../corpus/<stem>.xml`
through the MusicXML importer.

**The scan** (`tools/scan_lib.py`) mirrors, at the landing, `candidateKeys` (`jointdecoder.cpp:644-667`: the top 6 keys
by onset overlap, ties by tonic and then major first, plus the signature's major key, `:836-843`) and `candidateStates`
(`:669-701`). Gate 1, root present: `:684`. An absent member set: `:687`. Gate 2, member overlap
`present < min(2, |mem|)`: `:690-692`. Gate 3, fit `(nOnset − present) > max(1, j − i)`: `:694`. The segment cap is 4
(`batch_analyze.cpp:5382`, `jointdecoder.cpp:1038`). The per-event classes are those of the reverted instrument
`scanCoverage` (`a5d10a328d`). The scan also follows the DP's reachability: boundary j is reachable when some reachable
i in [j−4, j) has a non-empty candidate list (`:1045`, `:1102-1158`, `:1172`). The vocabulary and the chord facts are
`tools/joint_estimator/probe_decoder.py`'s `Vocabulary` over `tables_all.json` (106 classes) and its `ChordCache`.

| check | recorded value | result | file |
|---|---|---|---|
| E-0 (no analysis process): the gate counters on the 326 fit pieces, `note_events.json`, no signature key | `joint_firecount_fit.json` `admissionScan` (104,836 windows, 66,675,696 pairs offered, rejections 37,826,347 / 6,697,032 / 6,891,536, 15,260,781 admitted, onset histogram) and `coverageAggregate` | **every field equal**; 326/326 reach the end | `E0_fit_firecount.json` |
| self-test (run before its prediction; reported as such): the C++ adapter's committed facts, `adapter_facts.json` | population A: 26,698 events, 0 uncoverable, 326 complete | equal | `fit_selftest.json` |
| (a) the 23 large scores, per score and per gate | `joint_firecount_large.json`: `adapterEvents`, `coverage` (312 = 291 member + 21 fit, the fit events in holst_planets 14, tchaikovsky_1812 5, beethoven_sym9 1 and its OpenScore upload 1) and every `admissionScan` counter | **23/23** scores equal in events, coverage and every gate counter; totals 312 / 291 / 21 / 0 / 0 | `E_establishment.md` (a) |
| (b) the proxy | `large_score_profile_counts.json` `uncoverableEvents` | **23/23** equal; 13/13 on the scores above 0 | `E_establishment.md` (b) |
| (c) beyond the brief, named in the prediction: the reachability verdict | run 8's E2 exit codes (534 × 0, 52 × 3); the event count each empty line printed | **586/586** agree; **52/52** event counts equal | `E_establishment.md` (c) |

No drift since 2026-07-28: every large score's events and counters are unchanged. Every gate is reproduced, so no cause
is reported as not tested. **Premise P3** (a non-empty candidate list from a reachable start always extends the DP) is
verified at the objects by (c): the gate-only reachability predicts the decode's completeness on all 586. **P4**
(Python vocabulary = C++) is verified by E-0 and (a), gate by gate, with and without a signature key.

## 3. Against the prediction

| predicted | found |
|---|---|
| (a) ≥ 20 of 23 exact; (b) 13/13; (c) 586/586 and 52/52 | 23/23; 13/13; 586/586 and 52/52 |
| all 52 unreachable; ≥ 48 with an uncoverable event; 0 to 4 with none | 52; 48; 4 (a fifth, K284 iii, has its dead end before its first uncoverable event) |
| member gate first in ≥ 45; fit gate 0 to 3; rich / root-only 0 to 2 | member gate 52; fit gate 0; rich 0; root-only 0 |
| anacrusis 10 to 30; a single pitch class 15 to 35 | 17; 35 (8 at the opening, 27 later) |
| 0 of 352 chorales empty | 0 |

No surprise (#13). One detail the prediction did not name: in 14 movements the dead end is the anacrusis alone. That
is the interaction of the member gate with `prepare()`'s measure-0 exclusion (OI-184(a)), not a third gate. It is
recorded as found, and nothing was built on it.

## 4. Notes outside the brief (not investigated further)

- **On the large scores too, the decode's first dead end is the member gate.** That holds even where fit-blocked
  events exist, and it often comes before the first event uncoverable by itself: beethoven_sym9 at event 66 against
  2097, holst_planets at 260 against 561, gluck at 18149 against 22519 (`results_large.json` `deadEnd`). OI-227's
  events never stop a decode first in these 23. They still empty the decode on their own if the member gate is relaxed
  and they remain (OI-227's point stands).
- The scan's verdict is exact for the gates only. A content score summing to −∞ from a table log 0 would also skip a
  candidate (`:1107`). (c) shows that no such case changes any of the 586 outcomes.
- **Load and wall times (rule 11; one E process at a time; other processes of the session ran beside them and were not
  counted by me):**
  - the 52: 293.0 s (`facts/summary_empty52.json`)
  - the 23 large scores: 233.9 s (`facts/summary_large.json`)
  - the 534 complete movements: 1,762.4 s (`facts/summary_complete534.json`)

  Every run was the facts mode, with no decode. All 609 exited 0.
