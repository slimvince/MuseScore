# Item 3: the musical ideas behind the Jazz values

Saved from code that run 14 deletes with the preset choice and the old analysis.

**Every idea here is UNTESTED on jazz.** No jazz with a human chord analysis lined up with its score was available. Every value is **set by hand** unless said otherwise.

## What was measured, and what was not

- The jazz settings were run only on Bach's chorales, to see that nothing broke. Right roots there, in percent: "Jazz": 64.98, "Baroque": 66.04 (`tools/stage5_fit_driver.py` line 735).
- `tools/compare_progressions_oracle.py` lines 20-23: there is no analyzed jazz or pop on these beds.
- `tools/calibration_fit.py` lines 10-12: no certainty map was made for jazz, because Bach's music would mislead it.
- What does exist: a list of written-out jazz chords (`src/composing/tests/data/chordanalyzer_catalog_jazz.musicxml`, stays), and six bars in real jazz scores where a lightly played note was missed (R10-11).

## The ideas

**J1. Ninths and higher colors are played lightly. UNTESTED.** In a jazz Am9 the B may have only 12 to 19 % of the sounding weight. In Bach a note that faint is usually a passing note. So one limit cannot serve both: a ninth, eleventh, thirteenth or altered note counted above 0.20 in classical music and above 0.12 in jazz. Test: Am7 with the B at 0.15 is Am9 in jazz, Am7 elsewhere. Saved before: R02-30, R10-11 (with the measured shares).

`src/composing/analysis/types/analysistypes.h` lines 353-365 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
    // ── Extension detection threshold ──────────────────────────────────────
    //
    // Jazz voicings routinely place the ninth at pcWeight 0.12–0.19 (below the
    // conservative 0.20 used to suppress ornamental passing tones in counterpoint
    // textures).  Setting this to kSeventhThreshold (0.12) for the Jazz preset
    // allows lightly-voiced ninths to register without disturbing classical corpora.
    // Standard and Baroque keep the conservative 0.20 default.

    /// Minimum pcWeight for chord extensions (9th, 11th, 13th, alterations).
    /// Jazz preset should use 0.12 (= kSeventhThreshold) to detect lightly-voiced
    /// ninths.  Standard/Baroque use 0.20 to suppress Baroque passing tones.
    /// Range: 0.10–0.30.  Default: 0.20.
    double extensionThreshold = 0.20;
```

`src/composing/tests/chordanalyzer_tests.cpp` lines 2210-2263 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// ── Extension threshold preset tests ──────────────────────────────────────────
//
// Jazz ninths consistently appear at pcWeight 0.12–0.19 (below the conservative
// 0.20 standard threshold).  The Jazz preset lowers extensionThreshold to 0.12
// to detect them; Standard/Baroque keep 0.20 to suppress counterpoint passing tones.

// Am7 with a lightly-voiced ninth (pcWeight ≈ 0.15, between 0.12 and 0.20).
// Jazz preset (extensionThreshold=0.12): ninth detected → Am9.
TEST(Composing_ExtensionThresholdTests, JazzPreset_LightlyVoicedNinth_Detected)
{
    // A4=69 (root, strong), C5=72 (m3), E5=76 (P5), G5=79 (m7), B5=83 (ninth — light)
    // Weights: Root=1.0, m3=0.70, P5=0.70, m7=0.50, ninth=0.15.
    // pcWeight[B] = max(0.1, 0.15) = 0.15.  Jazz threshold 0.12: 0.15 > 0.12 → detected.
    const auto ts = weightedTones({
        { 69, 1.0 },   // A  — root
        { 72, 0.70 },  // C  — minor third
        { 76, 0.70 },  // E  — perfect fifth
        { 79, 0.50 },  // G  — minor seventh
        { 83, 0.15 },  // B  — ninth (lightly voiced, between jazz 0.12 and standard 0.20)
    });

    ChordAnalyzerPreferences jazzPrefs;
    jazzPrefs.extensionThreshold = 0.12;  // Jazz preset value

    const auto results = analyzeWithGates(kAnalyzer, ts, 0, KeySigMode::Ionian, nullptr, jazzPrefs);
    ASSERT_FALSE(results.empty());
    EXPECT_EQ(results.front().identity.rootPc, 9);  // A
    EXPECT_EQ(results.front().identity.quality, ChordQuality::Minor);
    EXPECT_TRUE(hasExtension(results.front().identity.extensions, Extension::NaturalNinth))
        << "Jazz preset (extensionThreshold=0.12) should detect lightly-voiced ninth";
}

// Same voicing: Standard preset (extensionThreshold=0.20) must NOT detect the ninth.
TEST(Composing_ExtensionThresholdTests, StandardPreset_LightlyVoicedNinth_NotDetected)
{
    // Same tones as above.
    const auto ts = weightedTones({
        { 69, 1.0 },
        { 72, 0.70 },
        { 76, 0.70 },
        { 79, 0.50 },
        { 83, 0.15 },  // ninth — pcWeight 0.15 < standard threshold 0.20 → not detected
    });

    // Standard preset uses default extensionThreshold = 0.20.
    ChordAnalyzerPreferences standardPrefs;  // extensionThreshold = 0.20 by default

    const auto results = analyzeWithGates(kAnalyzer, ts, 0, KeySigMode::Ionian, nullptr, standardPrefs);
    ASSERT_FALSE(results.empty());
    EXPECT_EQ(results.front().identity.rootPc, 9);  // A
    EXPECT_EQ(results.front().identity.quality, ChordQuality::Minor);
    EXPECT_FALSE(hasExtension(results.front().identity.extensions, Extension::NaturalNinth))
        << "Standard preset (extensionThreshold=0.20) should NOT detect lightly-voiced ninth";
}
```

`src/composing/tests/chordanalyzer_musicxml_tests.cpp` lines 32-44 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// Preferences for each catalog preset.
// Jazz: lower extensionThreshold detects lightly-voiced ninths in jazz voicings.
// Standard: conservative defaults for classical/traditional repertoire.
const ChordAnalyzerPreferences kJazzPrefs = []() {
    ChordAnalyzerPreferences p;
    p.extensionThreshold = 0.12;
    return p;
}();
const ChordAnalyzerPreferences kStandardPrefs = []() {
    ChordAnalyzerPreferences p;
    p.preferMinorOverMajorAdd6 = true;
    return p;
}();
```

**J2. Sevenths too. UNTESTED.** The seventh got the low limit, 0.12, in **every** style; the reason given is jazz. For Bach that is a risk: a passing seventh is easily taken for a chord seventh. The other limit in this file, 0.20, is for the other colors.

`src/composing/analysis/chord/chordanalyzer.cpp` lines 121-131 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
/// Minimum pcWeight for a seventh interval (min7 = +10, maj7 = +11) to register
/// as a chord seventh extension.  Seventh notes in lightly-voiced jazz chords
/// consistently appear in the 0.12–0.19 range (below the 0.20 general threshold)
/// so a separate, lower guard is needed.
/// Must be strictly above the max(0.1, weight) floor (0.1) applied in analyzeChord.
static double kSeventhThreshold        = 0.12;

/// Minimum pcWeight for all other chord extensions (9th, 11th, 13th, alterations).
/// Conservative at 0.20 so that brief ornamental notes in non-jazz contexts
/// (passing tones, neighbor notes) do not trigger false extension labels.
static double kExtensionThreshold      = 0.20;
```

**J3. The added sixth is a real chord. UNTESTED.** C-E-G-A over C is C6 in jazz, and Am7 over C in Bach. The same with C-E flat-G-A: Cm6 in jazz, a half-diminished A7 over C in Bach. One switch decided it (`preferMinorOverMajorAdd6`: false for jazz and out of the box, true for all the others). With the switch on:
- C6 became Am7 whenever Am7 was a usable second reading;
- a minor chord on the bass became the major chord a major third below it (Em to C over E) when the bass moved by step and that root sounded;
- a half-diminished seventh chord in inversion with all four notes sounding, and almost winning already, gained 0.55 (`kHalfDimFirstInversionBonus`);
- Cm6 became the half-diminished chord when that chord's root was the seventh, second or third degree of the key, or when the bass had moved by step at least twice;
- an augmented chord could change its root to fit what follows.

Jazz had none of these. Saved before: R03-25, R03-26.

`src/composing/analysis/types/analysistypes.h` lines 319-327 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
    /// When true, prefer a Minor reading over a bass-root Major reading when the
    /// two span identical pitch classes (the enharmonic Major-add6 / Minor7 pair:
    /// e.g. Bb6 vs Gm7/Bb, C6 vs Am7/C).  The preference is applied unconditionally
    /// — no margin check — because score-based discrimination cannot reliably
    /// resolve this pair in bass-heavy textures.
    /// Set true for Standard and Baroque presets where added-sixth chords are rare;
    /// leave false for Jazz where C6, Bb6, etc. are idiomatic labels.
    /// Default: false.
    bool preferMinorOverMajorAdd6 = false;
```

`src/composing/analysis/chord/postscoringgates.cpp` lines 47-48 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
double kGateLMargin = 0.35;              ///< Gate L: same-root Aug→Maj
double kHalfDimFirstInversionBonus = 0.55; ///< Iter-61 Option B: HalfDim first-inversion bonus (under preferMinorOverMajorAdd6)
```

`src/composing/analysis/chord/postscoringgates.cpp` lines 243-463 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
                    bestAltIsHalfDimInversion = isHalfDimInversion;
                    break;
                }
            }

            if (bestAltIdx < results.size()) {
                // ── Enharmonic equivalence fast path ─────────────────────────
                //
                // Major-add6 and Minor7 chords span identical pitch classes when
                // the Minor7 root is a minor third below the Major root:
                //   altRootPc == (winnerRootPc + 9) % 12
                // In bass-heavy textures the scorer systematically favours the
                // bass-root Major reading; margin comparison cannot reliably
                // distinguish the two.  When preferMinorOverMajorAdd6 is set
                // (Standard/Baroque), prefer the Minor alternative directly.
                bool didEnharmonicFlip = false;
                // The former Gate A (swap the enharmonic Minor7 partner already carried at
                // bestAltIdx) and FM2 (build+append the partner from rawCandidates when a
                // higher-scoring different-root alt blocked it from results[]) are the two halves
                // of ONE flip — the present and absent branches of the single promoteToWinner()
                // primitive. Passing presentHint = bestAltIdx reproduces Gate A's exact swap
                // (the primitive swaps that index iff it is the Minor at (root+9)%12), and the
                // append branch (stopBelowThreshold = true) reproduces FM2's above-threshold
                // rawCandidate pull — byte-identical to HEAD, winner AND alternatives.
                //
                // The added-sixth guard restricts the flip to sonorities already labelled
                // added-sixth (so it does not fire on plain triads just because a relative minor
                // is a candidate). The surviving rule name for the whole flip is FM2 (Gate A was
                // retired at the promotion unification — cowork_gateA_unification_design.md; the
                // provably-unreachable Gates B/C/D were removed earlier in Stage 3.4b).
                if (prefs.preferMinorOverMajorAdd6
                    && !ruleOff(P::PostScoringRule::FM2)
                    && winner.identity.quality == ChordQuality::Major
                    && hasExtension(winner.identity.extensions, Extension::AddedSixth)) {
                    const int expectedAltRoot = (winner.identity.rootPc + 9) % 12;
                    didEnharmonicFlip = promoteToWinner(
                        results, gateCtx, prefs,
                        PromotionTarget{ expectedAltRoot, ChordQuality::Minor },
                        /*presentHint=*/ bestAltIdx,
                        /*stopBelowThreshold=*/ true);
                }

                // ── Gate E: first-inversion detection ─────────────────────────────────────
                //
                // When the winner is Minor with bassIsRoot=true and the best Major alternative
                // has its root a minor-6th above the winner root (= winner root is the major
                // 3rd of the alt), the scorer has likely identified the bass note (= 3rd of
                // the actual chord) as the root.  E.g., F#m wins when D/F# is correct.
                //
                // Relationship: altRootPc == (winnerRootPc + 8) % 12
                // Gated by preferMinorOverMajorAdd6 (classical presets only) and a stepwise
                // bass signal (temporal context required).
                if (!ruleOff(P::PostScoringRule::GateE)
                    && !didEnharmonicFlip
                    && prefs.preferMinorOverMajorAdd6
                    && context != nullptr
                    && winner.identity.quality == ChordQuality::Minor
                    && results[bestAltIdx].identity.quality == ChordQuality::Major
                    && results[bestAltIdx].identity.rootPc == (winner.identity.rootPc + 8) % 12
                    && gateCtx.pcWeight[static_cast<size_t>(results[bestAltIdx].identity.rootPc)] > prefs.extensionThreshold
                    && (context->bassIsStepwiseFromPrevious || context->bassIsStepwiseToNext)) {
                    // Pure Idiom-A swap: the target (Major at winnerRoot+8) is results[bestAltIdx]
                    // by the guard above, so promoteToWinner swaps that exact index — its append
                    // branch is unreachable here (the reading is always present).
                    promoteToWinner(results, gateCtx, prefs,
                                    PromotionTarget{ (winner.identity.rootPc + 8) % 12, ChordQuality::Major },
                                    /*presentHint=*/ bestAltIdx,
                                    /*stopBelowThreshold=*/ true);
                    didEnharmonicFlip = true;
                }

                // Gate F (second-inversion → root-position Major, alt at (rootPc+5)%12) was
                // RETIRED in Stage 5 (2026-07-05, design D-7): 0 corpus firing sites on all
                // three carriers (cc_stage5_phase2_2b_report.md §1.2) — removal is
                // corpus-byte-identical. didEnharmonicFlip flows unchanged into the bias block.

                if (!didEnharmonicFlip) {
                    const double margin = winner.identity.score - results[bestAltIdx].identity.score;

                    // Seventh-chord exemption: if the winner carries a minor or major
                    // seventh extension that the best alternative lacks, the bass-root
                    // bonus is not the sole structural advantage — the winner is a richer,
                    // more specific reading (e.g. Am7 vs Em triad).  Do not penalise it.
                    const bool winnerHasSeventh =
                        hasExtension(winner.identity.extensions, Extension::MinorSeventh)
                        || hasExtension(winner.identity.extensions, Extension::MajorSeventh);
                    const bool altHasSeventh =
                        hasExtension(results[bestAltIdx].identity.extensions, Extension::MinorSeventh)
                        || hasExtension(results[bestAltIdx].identity.extensions, Extension::MajorSeventh);
                    const bool seventhExempt = winnerHasSeventh && !altHasSeventh;

                    if (!ruleOff(P::PostScoringRule::BiasCorrection)
                        && !seventhExempt && margin < prefs.inversionSuspicionMargin) {
                        // Deduct the bass-bonus contribution from the winner and re-sort.
                        const double deduction = prefs.bassNoteRootBonus
                                                * (1.0 - prefs.inversionBonusReduction);
                        results[0].identity.score -= deduction;
                        // Confirmed first-inversion HalfDim bonus: when the bestAlt
                        // is a HalfDim with all four chord tones present and the
                        // winner's bass is one of those tones (m3/b5/m7), the
                        // deduction alone is not enough to flip — the bass-root
                        // Minor/Major reading carries residual scoring advantages
                        // (e.g. AddedSixth extension fit) that keep it ahead.
                        // Gated by preferMinorOverMajorAdd6 (same gate as the
                        // existing Minor-add6 ↔ HalfDim7 path, Gate G-E below):
                        // Jazz prefs disable this preference because the
                        // genuine Cm6/Cm69 chord vocabulary is idiomatic and
                        // must outrank the enharmonic Aø7/C inversion reading.
                        if (bestAltIsHalfDimInversion && prefs.preferMinorOverMajorAdd6) {
                            // (kHalfDimFirstInversionBonus relocated to file scope for
                            //  the Stage-5 override mechanism — same 0.55 value.)
                            results[bestAltIdx].identity.score += kHalfDimFirstInversionBonus;
                        }
                        std::stable_sort(results.begin(), results.end(),
                                         [](const ChordAnalysisResult& a,
                                            const ChordAnalysisResult& b) {
                                             return a.identity.score > b.identity.score;
                                         });
                    }
                }
            }
        // ── Gates G-E / G-D: Minor-add6 ↔ HalfDim7 ─────────────────────────────────
        //
        // MinorAdd6 and HalfDim7 share identical pitch classes; the HalfDim7 reading is rooted
        // a minor third above the Minor-add6 winner (gExpectedAltRoot). Promote that HalfDim7
        // reading when the key context confirms it — Gate G-E: its root is the leading-tone
        // seventh (viiø7, tonic+11), supertonic seventh (iiø7, tonic+2), or mediant (iiiø7,
        // tonic+4), no temporal signal required — or Gate G-D: two or more consecutive stepwise
        // bass moves end here (only when G-E does not fire, the former !didGFlip ordering).
        //
        // Because the HalfDim7 reading is at gExpectedAltRoot, the Gate G-E key-context test
        // needs only that root, not the carried object. The former "scan results[]; else pull
        // from rawCandidates; else pop the phantom if no sub-gate fires" dance is exactly
        // promoteToWinner()'s present-first-else-append with the no-promotion (return-false)
        // path — so it is invoked only when a flip should occur, and the transient pull+pop is
        // gone. Byte-identical to HEAD (winner AND alternatives). Gates G-B/G-C were retired in
        // Stage 5 (D-7) as 0-firing.
        if (prefs.preferMinorOverMajorAdd6
            && originalWinnerQuality == ChordQuality::Minor
            && originalWinnerHasAddedSixth) {
            const int gExpectedAltRoot = (originalWinnerRootPc + 9) % 12;
            const int gLeadingTonePc   = (gateCtx.keyTonicPc + 11) % 12;  // viiø7
            const int gSupertonicPc    = (gateCtx.keyTonicPc + 2) % 12;   // iiø7
            const int gMediantPc       = (gateCtx.keyTonicPc + 4) % 12;   // iiiø7 / mediant
            const bool geKeyContext = (gExpectedAltRoot == gLeadingTonePc
                                       || gExpectedAltRoot == gSupertonicPc
                                       || gExpectedAltRoot == gMediantPc);
            const bool geFires = !ruleOff(P::PostScoringRule::GateGE) && geKeyContext;
            if (geFires) {
                // OI-170 (default-OFF): Gate G-E is a genuine TONIC use — it asks whether the
                // alternative root is the key's ii / iii / vii DEGREE, which the signature's
                // collection cannot answer. Counted, not changed: this is the magnitude of a
                // class-(b) site the signature-mask primitive cannot replace.
                kcp::bump(kcp::counters().gateGEFires);
            }
            const bool gdFires = !ruleOff(P::PostScoringRule::GateGD)
                                 && !geFires
                                 && context != nullptr
                                 && context->consecutiveBassStepwiseCount >= 2;
            if (geFires || gdFires) {
                promoteToWinner(results, gateCtx, prefs,
                                PromotionTarget{ gExpectedAltRoot, ChordQuality::HalfDiminished },
                                /*presentHint=*/ kPromotePresentScan,
                                /*stopBelowThreshold=*/ false);
            }
        }
        }

        // ── Gate H: Augmented triad root-symmetry resolution ──────────────────────────
        //
        // An augmented triad has three enharmonic roots (±4 semitones mod 12): D+, F#+,
        // and Bb+ are the same chord.  When the analyzer picks root R but the correct
        // root is (R+4)%12 or (R+8)%12, the two candidates represent the same sonority
        // with different root labels.  Temporal evidence resolves the ambiguity.
        //
        // Unlike the main correction block, this gate handles Augmented winners
        // (excluded from winnerQualityTargeted = Major/Minor).  It fires only with
        // temporal context and is gated by preferMinorOverMajorAdd6 (classical presets).
        if (!ruleOff(P::PostScoringRule::GateH)
            && winnerBassIsRoot
            && winner.identity.quality == ChordQuality::Augmented
            && prefs.preferMinorOverMajorAdd6
            && context != nullptr) {
            bool didAugmentedFlip = false;
            for (const int semitones : {4, 8}) {
                if (didAugmentedFlip) break;
                const int altRoot = (winner.identity.rootPc + semitones) % 12;
                // Find an Augmented candidate at this root.
                size_t augAltIdx = results.size();
                for (size_t i = 1; i < results.size(); ++i) {
                    if (results[i].identity.quality == ChordQuality::Augmented
                        && results[i].identity.rootPc == altRoot) {
                        augAltIdx = i;
                        break;
                    }
                }
                if (augAltIdx == results.size()) continue;
                // Gate H-B: next region's inferred root matches the alt augmented root.
                if (!didAugmentedFlip
                    && context->nextRootPc != -1
                    && context->nextRootPc == altRoot
                    && context->bassIsStepwiseToNext) {
                    std::swap(results[0], results[augAltIdx]);
                    didAugmentedFlip = true;
                }
                // Gate H-C: alt root appears in the 3-region window AND bass is stepwise.
                if (!didAugmentedFlip && context->bassIsStepwiseFromPrevious) {
                    const auto& rpc = context->recentRootPcs;
                    if (rpc[0] == altRoot || rpc[1] == altRoot || rpc[2] == altRoot) {
                        std::swap(results[0], results[augAltIdx]);
                        didAugmentedFlip = true;
                    }
                }
                // Gate H-D: two or more consecutive stepwise bass moves.
                if (!didAugmentedFlip
                    && context->consecutiveBassStepwiseCount >= 2) {
                    std::swap(results[0], results[augAltIdx]);
                    didAugmentedFlip = true;
                }
            }
        }
```

`src/composing/tests/postscoringgates_tests.cpp` lines 308-319 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// Preset branch: preferMinorOverMajorAdd6 = false (Jazz) keeps the idiomatic
// added-sixth reading.
TEST(Composing_PostScoringGateTests, GateA_PresetOff_NoFlip)
{
    std::vector<ChordAnalysisResult> results = {
        makeResult(10, 10, ChordQuality::Major, 2.5, { Extension::AddedSixth }),
        makeResult(7, 10, ChordQuality::Minor, 1.5, { Extension::MinorSeventh }),
    };
    auto ctx = makeGateCtx({ { 10, 0.6 }, { 2, 0.5 }, { 5, 0.5 }, { 7, 0.4 } }, 4, 10, 5);
    applyPostScoringGates(results, kDefaultChordAnalyzerPreferences, nullptr, ctx);
    EXPECT_EQ(results.front().identity.rootPc, 10);
}
```

**J4. The bass says less about inversions. UNTESTED.** In Bach a bass that moves by step makes an inverted chord likely. In jazz the same evidence counted for less than half:

| Evidence for an inversion | Jazz | Elsewhere |
|---|---|---|
| the bass came by step | 0.20 | 0.5 |
| the bass goes on by step | 0.20 | 0.5 |
| the root was the same before | 0.15 | 0.4 |
| a complete inverted triad sounds | 0.20 | 0.45 |

The code's reason: chords such as C6 and B flat 6, with the root in the bass, are normal in jazz and should not be read as inversions. A walking bass, which moves by step as a matter of course, would be a second reason; that one is this text's, not the code's. The rule itself is saved as R03-22.

`src/composing/analysis/types/analysistypes.h` lines 235-287 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
    // ── Contextual inversion bonuses (§4.1b — applied by the competition pipeline) ──

    /// Bonus applied to a non-bass-root candidate when the current
    /// bass note moves by diatonic step FROM the previous region's
    /// bass note.  Stepwise bass motion strongly implies inversion —
    /// root-position chords produce leaping bass lines while inverted
    /// chords enable smooth stepwise bass.
    /// Only fires when candidate.rootPc != bassPc (inverted reading).
    /// Only fires for Major or Minor quality candidates.
    /// Range: 0.0–2.0.  Default: 0.5.
    double stepwiseBassInversionBonus = 0.5;

    /// Bonus applied to a non-bass-root candidate when the current
    /// bass note also moves by diatonic step TO the next region's
    /// bass note.  Both-direction stepwise motion is the strongest
    /// linear bass signal available without full sequence analysis.
    /// Only fires when nextBassPc is known (chord staff analysis only).
    /// Only fires for Major or Minor quality candidates.
    /// Range: 0.0–2.0.  Default: 0.5.
    double stepwiseBassLookaheadBonus = 0.5;

    /// Bonus applied to an inverted triad candidate when all three chord tones
    /// are present in a 3-pitch-class texture. This helps complete first- or
    /// second-inversion triads outrank bass-root shell readings in walking-bass
    /// passages without affecting denser sonorities.
    /// Only fires for Major, Minor, or Diminished quality candidates.
    /// Range: 0.0–2.0. Default: 0.45.
    double completeTriadInversionBonus = 0.45;

    /// Bonus applied to a non-bass-root candidate when the candidate
    /// root matches the previous region's root (same harmony, different
    /// inversion).  Bass arpeggiation — I → I6 → I — is one of the
    /// most common inversion usages in tonal music.
    /// Only fires when candidate.rootPc != bassPc (inverted reading).
    /// Only fires for Major or Minor quality candidates.
    /// Range: 0.0–2.0.  Default: 0.4.
    double sameRootInversionBonus = 0.4;

    /// Maximum total context bonus that can be applied to any single inversion
    /// candidate across the inversion temporal signals combined — the four that
    /// actually feed the sum in fn::inversionContextBonus() (the competition pipeline,
    /// since Stage 3.3): stepwise (bassIsStepwiseFromPrevious), lookahead
    /// (bassIsStepwiseToNext), sameRoot (previousRootPc == rootPc), and completeTriad.
    /// The formerly-listed
    /// nextRoot / consecutive / recentRoot / weakBeat signals were never wired
    /// into this sum.
    /// Prevents runaway stacking when multiple signals fire simultaneously.
    /// Currently INERT on every code path: the cap is never overridden (both
    /// presets inherit this 2.0 default) and the four bonuses sum to at most
    /// 1.85 (Baroque/default) or 0.75 (Jazz), so std::min() never clamps.  See
    /// docs/scoring_model.md §4 ("currently inert" paragraph) for the full story.
    /// Range: 0.0–10.0.  Default: 2.0.
    double maxTotalInversionContextBonus = 2.0;
```

**J5. A stepwise bass supports a chord rooted on it slightly less. UNTESTED.** 0.10 in jazz (and in Standard, Modal and Contemporary) against 0.125 in Baroque and out of the box. This is no jazz idea: the higher value was **fitted** on Bach, and jazz was left at the old one. The limit derived from it was 0.21 against 0.235. Saved before: R03-21.

`src/composing/analysis/function/harmonicfunctionlayer.h` lines 119-129 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// kWStepIn adopted 0.10 -> 0.125 (Stage-5 Phase 2.2e, idiom-#2 fit; user-ratified 2026-07-05).
// This is the PRODUCTION/Default-carrier value (production has no preset-selection moment, so
// the global initializer IS the Default carrier — design O-11 iii). The Baroque carrier also
// ships 0.125 (batch_analyze.cpp). Jazz + Standard/Modal/Contemporary are pinned to 0.10 there;
// because kStepBudget is DERIVED from kWStepIn, those carriers re-derive it explicitly (a
// single-key applyGlobalOverride does NOT recompute — only the file loader does).
inline double kWSeq = 0.20;  ///< Sequential root-progression bonus (Iter 95)
inline double kWDim = 0.15;  ///< Dim/HalfDim leading-tone bonus (Iter 96)
inline double kWStepIn   = 0.125;  ///< Stepwise-bass step-in bonus (Pass B; 2.2e-adopted, was 0.10)
inline double kWStepOut  = 0.10;  ///< Stepwise-bass step-out bonus (Pass B)
inline double kStepBudget = kWStepIn + kWStepOut + 0.01;  ///< m7-family guard tolerance (DERIVED = 0.235; loader recomputes)
```

The jazz values of J1, J3, J4 and J5 as they were set:

`tools/batch_analyze.cpp` lines 7400-7415 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
    // Preset-specific chord analysis tuning.
    //
    // Jazz: lower extension threshold (0.12) so lightly-voiced ninths register;
    //       inversion bonuses are reduced because bass-root 6th chords (C6, Bb6)
    //       are idiomatic labels and should not be de-emphasised.
    //
    // Baroque preset: only preferMinorOverMajorAdd6 differs from Standard.
    // Inversion bonuses use struct defaults (stepwiseBassInversionBonus=0.50,
    // stepwiseBassLookaheadBonus=0.50, sameRootInversionBonus=0.40,
    // completeTriadInversionBonus=0.45). Tuning of these values is tracked
    // in docs/prompts/iteration_plan_inversion_redesign.md Iteration 4.
    //
    // Standard, Modal, Contemporary: defaults + preferMinorOverMajorAdd6 (added-sixth
    //          chords are rare in tonal and modal writing; Minor7 inversions are the
    //          correct reading for the Bb6/Gm7 enharmonic pair).
    analysis::ChordAnalyzerPreferences chordPrefs;
```

`tools/batch_analyze.cpp` lines 7442-7497 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
    const double wStepInInitializer = mu::composing::params::getRegisteredGlobal("kWStepIn");
    double presetKWStepIn = wStepInInitializer;   // Default carrier (== the production/global initializer)

    if (presetName == "Jazz") {
        chordPrefs.extensionThreshold                    = 0.12;
        chordPrefs.preferMinorOverMajorAdd6              = false;
        // Contextual inversion bonuses reduced — bass-root 6th chords are idiomatic
        chordPrefs.stepwiseBassInversionBonus            = 0.20;
        chordPrefs.stepwiseBassLookaheadBonus            = 0.20;
        chordPrefs.sameRootInversionBonus                = 0.15;
        chordPrefs.completeTriadInversionBonus           = 0.20;
        presetKWStepIn                                   = 0.10;   // O-9 Jazz carrier (PINNED 0.10; NOT adopted — 2.2e mandate 4c)

    } else if (presetName == "Baroque") {
        chordPrefs.preferMinorOverMajorAdd6              = true;
        presetKWStepIn                                   = wStepInInitializer;  // O-9 Baroque carrier (2.2e-ADOPTED idiom-#2 fit == the initializer)

    } else if (presetName == "Default") {
        // Live product out-of-box (Stage 2.4 V4): the app never mutates a single
        // ChordAnalyzerPreferences field (every live chord-scoring site uses
        // kDefaultChordAnalyzerPreferences — see ARCHITECTURE.md D-PASS0 Half A), so
        // leave chordPrefs at struct defaults. In particular preferMinorOverMajorAdd6
        // stays FALSE here — unlike Standard/Modal/Contemporary, which set it true —
        // so this measures the configuration users actually run, not even batch
        // "Standard". The O-9 per-carrier write below sets kWStepIn to the global's
        // initializer (read above) — byte-identical, and the surface a future
        // Default-carrier fit would deliver through; bassNoteRootBonus keeps its struct
        // default (the O-9 note above).
        presetKWStepIn                                   = wStepInInitializer;  // O-9 Default carrier (2.2e-ADOPTED == global initializer)

    } else {
        // Standard, Modal, Contemporary: defaults + prefer Minor over Major add6
        chordPrefs.preferMinorOverMajorAdd6              = true;
        // maxTotalInversionContextBonus stays at default (2.0)
        presetKWStepIn                                   = 0.10;   // O-9 Standard/Modal/Contemporary carrier (PINNED 0.10; NOT adopted — 2.2e mandate 4c)
    }

    // Stage-5 O-9: deliver the per-carrier kWStepIn to the function-layer global via the
    // registered-global writer (the override loader's write path).
    // (If kWStepIn were somehow unregistered — it is registered at static-init in
    // harmonicfunctionlayer.cpp — this is a no-op and the global keeps its initializer.)
    mu::composing::params::applyGlobalOverride("kWStepIn", presetKWStepIn);

    // ★ 2.2e: kStepBudget is DERIVED (= kWStepIn + kWStepOut + 0.01). The single-key
    // applyGlobalOverride above does NOT recompute it — only the FILE loader does
    // (paramoverride.cpp:365). Since the 2.2e adoption moved the global INITIALIZER to
    // kWStepIn=0.125 (kStepBudget=0.235), a carrier that pins kWStepIn back DOWN to 0.10
    // (Jazz + Standard/Modal/Contemporary) would otherwise INHERIT the 0.235 initializer and
    // silently run the m7-family surgical guard at the wrong tolerance (breaking Jazz
    // byte-identity). Re-derive kStepBudget here per carrier, mirroring loadAndApply's recompute
    // (Baroque/Default -> 0.235; Jazz/other -> 0.21). Any later --param-override that moves a
    // step bonus recomputes again below.
    mu::composing::params::applyGlobalOverride(
        "kStepBudget",
        mu::composing::params::getRegisteredGlobal("kWStepIn")
            + mu::composing::params::getRegisteredGlobal("kWStepOut") + 0.01);
```

**J6. C7 with a raised fifth is a chord of its own. UNTESTED.** A plain augmented triad was corrected to major if a major chord on the same root was almost as good (within 0.35) and the root was in the key. With a seventh it was left alone: C-E-G sharp-B flat is a jazz dominant, not a misread C. On Bach the correction acted only under the jazz settings, 18 times (`tools/stage5_2_2e_liveness.py` line 53).

`src/composing/analysis/chord/postscoringgates.cpp` lines 530-585 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
        // ── Gate L: prefer same-root Major over root-position Augmented (TYPE-A quality fix) ──
        //
        // When the winner is a plain Augmented triad (no 7th extension) at root position
        // and a runner-up shares the exact same root AND same bass (also root-position),
        // has Major quality, and that root is diatonic to the current key, prefer Major.
        // E.g., B+ → B (Bmin), E+ → E (Cmaj), F+ → F (FDor).
        //
        // Seventh exclusion: augmented +7 chords (e.g. C+7 jazz dominant) are intentionally
        // augmented and must not be demoted to plain Major.
        // Margin guard (≤ 0.35) keeps the gate narrow; all corpus targets have margin ≤ 0.30.
        // Diatonic check prevents spurious fires on chromatic passing augmented chords.
        if (!ruleOff(P::PostScoringRule::GateL)
            && originalWinnerQuality == ChordQuality::Augmented
            && winnerBassIsRoot
            && results.size() >= 2
            && gateCtx.keyTonicPc >= 0
            && !hasExtension(winner.identity.extensions, Extension::MinorSeventh)
            && !hasExtension(winner.identity.extensions, Extension::MajorSeventh)) {
            for (size_t iIdx = 1; iIdx < results.size(); ++iIdx) {
                const ChordAnalysisResult& inv = results[iIdx];
                if (inv.identity.quality != ChordQuality::Major)                        continue;  // not Major
                if (inv.identity.rootPc != winner.identity.rootPc)                      continue;  // different root
                if (inv.identity.bassPc != winner.identity.bassPc)                      continue;  // not root-position
                // OI-170 — the same collection-membership-through-the-tonic question as Gate I,
                // and the same default-OFF signature-collection variant + counters.
                const int invInterval = (inv.identity.rootPc - gateCtx.keyTonicPc + 12) % 12;
                bool invRootIsDiatonic = false;
                for (int d = 0; d < 7; ++d) {
                    if (gateCtx.scale[d] == invInterval) { invRootIsDiatonic = true; break; }
                }
                if (kcp::countingEnabled || kcp::signatureMaskVariant) {
                    const bool bySignature =
                        pcInMask(diatonicMaskFromFifths(gateCtx.keySigFifths), inv.identity.rootPc);
                    kcp::bump(kcp::counters().gateLDiatonicTests);
                    if (bySignature != invRootIsDiatonic) {
                        kcp::bump(kcp::counters().gateLDiatonicDiffers);
                        if ((winner.identity.score - inv.identity.score) <= kGateLMargin) {
                            kcp::bump(kcp::counters().gateLSwapDiffers);
                        }
                    }
                    if (kcp::signatureMaskVariant) {
                        invRootIsDiatonic = bySignature;
                    }
                }
                if (!invRootIsDiatonic)                                                 continue;  // not diatonic
                if (winner.identity.score - inv.identity.score > kGateLMargin)                continue;  // margin too wide
                std::swap(results[0], results[iIdx]);
                break;
            }
        }

        // ── Gate J: prefer inverted dominant-7th over root-position diminished triad ──────
        //
        // A root-position diminished TRIAD whose would-be dominant root (a major third
        // below the dim root) is also sounding is, by construction, the 3rd/5th/7th of
        // that dominant seventh — i.e. an inverted V7, not a root-position vii°.  The
```

`src/composing/tests/postscoringgates_tests.cpp` lines 650-661 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// Seventh exclusion: an augmented+7 winner (jazz dominant) is intentionally
// augmented and must not be demoted to plain Major.
TEST(Composing_PostScoringGateTests, GateL_AugmentedSeventhWinner_NoDemotion)
{
    std::vector<ChordAnalysisResult> results = {
        makeResult(11, 11, ChordQuality::Augmented, 2.0, { Extension::MinorSeventh }),
        makeResult(11, 11, ChordQuality::Major, 1.8),
    };
    auto ctx = makeGateCtx({ { 11, 0.6 }, { 3, 0.5 }, { 7, 0.5 }, { 9, 0.3 } }, 4, 11);
    applyPostScoringGates(results, kDefaultChordAnalyzerPreferences, nullptr, ctx);
    EXPECT_EQ(results.front().identity.quality, ChordQuality::Augmented);
}
```

**J7. A chord struck all at once has one bass. UNTESTED.** A second possible bass was tried only if a low note entered later, as when the bass moves within the chord. In a block chord all notes begin together, and the lowest one is the bass.

`src/composing/analysis/chord/chordanalyzer.cpp` lines 1182-1192 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
    std::vector<BassCandidate> bassCandidates;
    if (jointScoringEnabled) {
        // Scan tones in the bass register (lowest pitch + one octave) for
        // multi-bass enumeration candidates.  The actual enumeration only
        // fires when there is musical evidence that the bass voice moves
        // within the region — at least one candidate with onsetAtRegionStart
        // = true AND at least one with onsetAtRegionStart = false.  This
        // distinguishes the bwv103.6 m3 b2 scenario (bass voice has G at
        // start, F# mid-region) from a static SATB / Jazz voicing where the
        // bass and upper voices all attack at the region start (one bass
        // candidate, no enumeration).
```

**J8. A bass that is the chord's seventh is no pedal point. UNTESTED.** F13 over E flat, repeated: the E flat belongs to F7. A held bass counted as a pedal point only if it was foreign to the chord above.

`src/composing/analysis/chord/chordpostpasses.cpp` lines 190-215 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
    // ── Two-pass pedal point detection ────────────────────────────────────────
    //
    // Definition: a structural pedal point is a sustained bass note that is NOT
    // a chord tone of the upper-voice harmony.  This two-pass check identifies
    // it when:
    //   (1) Pass 1 (all voices) produces a confident winner R1 with bassPc X.
    //   (2) X is not a chord tone of R1 (triad + detected 7th extensions).
    //   (3) Pass 2 (upper voices only, X removed) produces a chord R2 with
    //       confidence ≥ pedalConfidenceThreshold and ≥ 2 distinct pitch classes.
    //
    // When confirmed, the Pass 2 chord replaces the Pass 1 result: the label
    // describes the upper-voice harmony and isPedalPoint / pedalBassPc are set.
    //
    // Safety checks:
    //   - Bass IS a chord tone of R1 → no check (common-tone progressions, slash
    //     chords, jazz ostinati like F13/Eb where Eb is the minor 7th).
    //   - Upper voices have < 2 distinct pitch classes → insufficient evidence.
    //   - Pass 2 confidence < pedalConfidenceThreshold → ambiguous; keep R1.
    //   - bassPc < 0 → no valid bass (sparse region); skip.
    if (!results.empty() && bassPc >= 0 && prefs.pedalConfidenceThreshold > 0.0) {
        const ChordAnalysisResult& r1 = results.front();
        const bool bassIsChordTone = cptIsBassChordTone(bassPc,
                                                     r1.identity.rootPc,
                                                     r1.identity.quality,
                                                     r1.identity.extensions);
        if (!bassIsChordTone) {
```

**J9. A faint fourth can make a suspended chord. UNTESTED.** With the low jazz limit a fourth of weight 0.13 was enough for a suspended chord on E; the classical limit asks for more. Its test:

`src/composing/tests/chordanalyzer_tests.cpp` lines 2573-2589 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// Same scenario, Jazz preset (extThreshold=0.12): P4 barely above Jazz threshold (0.13).
// Sus4 should be allowed (no penalty).
TEST(Composing_Sus4RequiresFourthTests, FourthAboveJazzThreshold_JazzPreset_CanBeSus4)
{
    const auto ts = weightedTones({
        { 52, 1.00 },  // E3 — root, bass
        { 57, 0.13 },  // A3 — P4 (0.13 > 0.12 Jazz; above threshold)
        { 60, 0.80 },  // C4 — aug5
        { 62, 0.50 },  // D4 — m7
    });
    ChordAnalyzerPreferences jazzPrefs;
    jazzPrefs.extensionThreshold = 0.12;
    const auto results = analyzeWithGates(kAnalyzer, ts, 0, KeySigMode::Ionian, nullptr, jazzPrefs);
    ASSERT_FALSE(results.empty());
    EXPECT_EQ(results.front().identity.quality, ChordQuality::Suspended4)
        << "P4 weight 0.13 ≥ Jazz threshold 0.12; Sus4 must not be penalised";
}
```

**J10. The root of a diminished seventh chord is told by its foreign note. UNTESTED on real jazz.** C-E flat-G flat-A has four possible roots. The rule preferred the root whose diminished seventh is foreign to the key. Without it, six chords of the written-out jazz list came out wrong.

`src/composing/analysis/chord/chordanalyzer.cpp` lines 1456-1473 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
            // dim7CharacteristicBonus is a ROTATION-SELECTION MECHANISM — not just a
            // score offset.  All four enharmonic rotations of a dim7 chord share the
            // same PC set (C°7 = Eb°7 = Gb°7 = A°7).  The non-diatonic check on the
            // bb7 PC inside the helper asymmetrically rewards the correct enharmonic
            // root: the bb7 of the "true" rotation is non-diatonic in the current key,
            // while the bb7 of the three spurious rotations is diatonic (coincides
            // with a scale tone) and gets no bonus.
            // DO NOT suppress or bypass this bonus without replacing this rotation-
            // selection function.  Suppressing it breaks 6 Jazz catalog dim7 entries
            // (B3 attempt 2026-06-05).  See docs/scoring_model.md §4.
            basisIndepMatrix[rootPc][tplIdx] =
                scoreTemplateTones(tpl, rootPc, pcWeight)
                + scoreExtraNotes(tpl, rootPc, pcWeight, tpcForPc)
                + dim7CharacteristicBonus(tpl, rootPc, pcWeight, signatureMask,
                                          prefs.extensionThreshold)
                + structuralPenalties(tpl, rootPc, pcWeight, tpcForPc, distinctPcs, prefs.extensionThreshold)
                + tpcConsistencyBonus(tpl, rootPc, tpcForPc, prefs)
                + diatonicRootContribution(rootPc, signatureMask, prefs);
```

**J11. Which modes are common in jazz. UNTESTED.** Dorian, Mixolydian and Lydian Dominant are the likeliest, Altered is no rarity, and major and minor lose their lead.

`src/composing/analysis/key/modepriorpresets.cpp` lines 41-63 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
    ModePriorPreset jazz;
    jazz.name             = "Jazz";
    jazz.ionian           =  0.50;
    jazz.dorian           =  0.80;
    jazz.phrygian         = -1.00;
    jazz.lydian           = -0.50;
    jazz.mixolydian       =  0.80;
    jazz.aeolian          =  0.50;
    jazz.locrian          = -1.50;
    jazz.melodicMinor     =  0.50;
    jazz.dorianB2         = -0.50;
    jazz.lydianAugmented  = -0.50;
    jazz.lydianDominant   =  0.80;
    jazz.mixolydianB6     = -0.50;
    jazz.aeolianB5        = -1.00;
    jazz.altered          =  0.50;
    jazz.harmonicMinor    = -0.30;
    jazz.locrianSharp6    = -1.50;
    jazz.ionianSharp5     = -1.50;
    jazz.dorianSharp4     = -0.50;
    jazz.phrygianDominant =  0.20;
    jazz.lydianSharp2     = -1.50;
    jazz.alteredDomBB7    = -1.50;
```

All styles side by side, and the test, are in `1b_mode_discrimination_and_priors.md`. Saved before: R02-15, R12-19.

**J12. In a suspended chord's symbol, 9, 11 and 13 include the seventh. UNTESTED.** C9sus has a B flat; Csus with a flat 9 alone does not. This is a rule for reading symbols, not for hearing chords.

`src/composing/tests/chordanalyzer_musicxml_tests.cpp` lines 312-330 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
    // "Csusb9" does NOT — a flat-9 alone does not imply a 7th.
    if (!out.hasMinorSeventh && !out.hasMajorSeventh
        && (out.quality == ChordQuality::Suspended2 || out.quality == ChordQuality::Suspended4)) {
        const std::string& s = out.symbolText;
        if (s.find("Maj") == std::string::npos) {
            // Plain "7" → minor 7th directly.
            const bool has7 = s.find("7") != std::string::npos;
            // "9" implies 7th only when unmodified (not "b9" or "#9" standing alone).
            const bool has9 = [&]() {
                const auto pos = s.find("9");
                return pos != std::string::npos && pos > 0
                       && s[pos - 1] != 'b' && s[pos - 1] != '#';
            }();
            // 11th and 13th always imply 7th in jazz chord nomenclature.
            const bool has11or13 = s.find("11") != std::string::npos
                                   || s.find("13") != std::string::npos;
            out.hasMinorSeventh = has7 || has9 || has11or13;
        }
    }
```

**J13. What the notes cannot tell. UNTESTED.** "C7alt" and "C Phrygian" are ways of writing: the analysis gives the exact alterations, or Cm11. Such symbols were left out of the comparison.

`src/composing/tests/chordanalyzer_musicxml_tests.cpp` lines 603-616 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
    // Named / modal chord exceptions for the Jazz catalog: these entries use informal labels
    // that go beyond pitch-content analysis.  Abstract detection (root/quality/7th)
    // is correct; only the symbol or Roman numeral string differs because the
    // catalog annotation encodes information the analyzer cannot derive from pitches.
    //   m60  Cm9b5: analyzer returns Cm7b5 — 9th extension not tracked separately.
    //   m164 C7alt: informal alt label; analyzer returns the specific alteration spelling.
    //   m285 D7#5/C: removed from exceptions — B2 template gives a correct match.
    //   m286 Tristan: rest measure used for chords.xml suffix coverage only; no analysis.
    //   m316 CMaj7#9: abstract detection correct; symbol formatter does not yet emit #9 suffix.
    //   m329 Cm7b9: abstract detection correct; symbol formatter does not yet emit b9 suffix.
    //   m333 CPhryg: modal label for Cm11 — Phrygian flat-2 is not a chord quality.
    //   m340 Csus#4: catalog Roman numeral is "I" (tonic, no quality suffix);
    //        analyzer correctly returns "Isus4" — annotation style difference.
    static const std::set<int> kJazzSymbolExceptions = { 60, 164, 316, 329, 333, 340 };
```

**J14. The Altered scale appeared as a key only under the jazz settings.** A side effect of J11, counted on Bach, so it says nothing about jazz. **UNTESTED.**

`src/composing/analysis/chord/keycollectionprobe.h` lines 50-55 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
//   OI-168 (the adopted fix — `cc_oi168_fix_report.md`; the two key-consuming SCORING terms now
//   take the signature collection and no tonic):
//   * the population the chord scorer runs under (calls per key mode: the total over every
//     caller, and the counts kept at two callers — see Task B in the struct) —
//     the counters that established that `Altered` is Jazz-only, `AlteredDomBB7` is 0-firing,
//     and the `ChordSliceDecoder` is NOT on the production path;
```

**J15. A style setting for how common each chord is, and which colors are normal. UNTESTED.** Planned, never built.

`src/composing/analysis/types/analysistypes.h` lines 429-433 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
    // ── Style prior (future — not yet implemented) ───────────────────────────
    // TODO: expose as a user preference.  Affects chord-frequency priors and
    // which extensions are considered idiomatic.
    // enum class StylePrior { General, Classical, Jazz, Pop, Blues, Folk };
    // StylePrior stylePrior = StylePrior::General;
```

**J16. Small known answers.** Dm7-G7-Cmaj7 in three bars (`src/composing/tests/data/jazz_smoke_test.mscx`) must be read so. The test for it is **already gone**: run 12 removed it in commit `a8d1e7047b`. Run 14's instruction (X item 1) still says "check 4 waits for step 3"; at the landing there is no check 4. As it stood:

`tools/test_batch_analyze_regressions.py` lines 46-67 at commit `831842380ea5d75aebe031afeb4675d33527a800` (the last one that has it):

```python
def assert_jazz_smoke_result(data: dict) -> None:
    """Jazz preset ii-V-I: Dm7 / G7 / CMaj7."""
    if data.get("source") != "jazz_smoke_test.mscx":
        raise AssertionError(f"Unexpected source: {data.get('source')}")

    regions = data.get("regions", [])
    if len(regions) != 3:
        raise AssertionError(f"Expected 3 regions, got {len(regions)}")

    expected = [
        {"measureNumber": 1, "chordSymbol": "Dm7",  "rootPitchClass": 2, "noteCount": 4},
        {"measureNumber": 2, "chordSymbol": "G7",   "rootPitchClass": 7, "noteCount": 4},
        {"measureNumber": 3, "chordSymbol": "CMaj7","rootPitchClass": 0, "noteCount": 4},
    ]
    for i, (region, exp) in enumerate(zip(regions, expected)):
        for key, val in exp.items():
            if region.get(key) != val:
                raise AssertionError(
                    f"Jazz smoke region {i} {key} mismatch: "
                    f"{region.get(key)!r} != {val!r}"
                )

```

Two more, on spelling: C-E flat-G sharp against C-E flat-A flat (P07-27, saved before; jazz list bars 30 and 44), and D7 with a lowered fifth, whose A flat is normal in jazz (a remark in `tools/survey_pc8_flat_authored_bass.py` line 176).

## Why it was kept

The user chose to drop the presets and keep the ideas. Styles come back in step 10 as values learned from music, and these are what to look for in jazz.

## Every place searched

Searched at the landing: `git grep -n -i jazz` over `src/composing`, `src/notation`, `src/preferences`, `tools/batch_analyze.cpp`, and all scripts in `tools/`. `src/notation` has none. A second search in the analysis code and its tests for blues, bebop, swing, pop, lead sheet, idiomatic and tritone substitution found nothing more in the code that goes, except the tritone substitution already saved as R05-20.

| Place | Holds |
|---|---|
| `src/composing/analysis/chord/chordanalyzer.cpp` 122, 129 | J1, J2 |
| `src/composing/analysis/chord/chordanalyzer.cpp` 1190 | J7 |
| `src/composing/analysis/chord/chordanalyzer.cpp` 1464 | J10 |
| `src/composing/analysis/chord/chordpostpasses.cpp` 205 | J8 |
| `src/composing/analysis/chord/chordslicedecoder.h` 517 | J1 (points to it) |
| `src/composing/analysis/chord/keycollectionprobe.h` 54 | J14 |
| `src/composing/analysis/chord/postscoringgates.cpp` 348 | J3 |
| `src/composing/analysis/chord/postscoringgates.cpp` 537 | J6 |
| `src/composing/analysis/function/harmonicfunctionlayer.h` 122 | J5 |
| `src/composing/analysis/key/keymodesequence.h` 84 | no idea: counts of changed readings |
| `src/composing/analysis/key/modepriorpresets.cpp` 41 to 137 (24 lines) | J11 |
| `src/composing/analysis/key/modepriorpresets.h` 42, 73 | J11 |
| `src/composing/analysis/region/regionanalyzer.h` 144 | no idea: counts of changed readings |
| `src/composing/analysis/types/analysistypes.h` 284 | J4 |
| `src/composing/analysis/types/analysistypes.h` 325 | J3 |
| `src/composing/analysis/types/analysistypes.h` 355, 357, 362 | J1 |
| `src/composing/analysis/types/analysistypes.h` 432 | J15 |
| `src/composing/analysis/types/analysistypes.h` 576 | no idea: name of a scale |
| `src/composing/tests/chordanalyzer_musicxml_tests.cpp` 33, 35 | J1 |
| `src/composing/tests/chordanalyzer_musicxml_tests.cpp` 325 | J12 |
| `src/composing/tests/chordanalyzer_musicxml_tests.cpp` 603, 616 | J13 |
| `src/composing/tests/chordanalyzer_musicxml_tests.cpp` 725 to 1240 (15 lines) | no new idea: runs the jazz list of chords; 4 known differences at 879 |
| `src/composing/tests/chordanalyzer_tests.cpp` 1459 | no idea: which symbols are checked |
| `src/composing/tests/chordanalyzer_tests.cpp` 2212 to 2239 (10 lines) | J1 |
| `src/composing/tests/chordanalyzer_tests.cpp` 2573, 2575, 2579, 2583, 2584, 2585, 2588 | J9 |
| `src/composing/tests/modepriorpresets_tests.cpp` 28 to 199 (13 lines) | J11 |
| `src/composing/tests/postscoringgates_tests.cpp` 46, 308 | J3 |
| `src/composing/tests/postscoringgates_tests.cpp` 650 | J6 |
| `src/preferences/qml/MuseScore/Preferences/internal/ComposingAnalysisSection.qml` 352 | no idea: names on the buttons |
| `tools/batch_analyze.cpp` 7402 to 7492 (9 lines) | J1, J3, J4, J5 |

Files that stay, so nothing to save (lines found): `src/composing/analysis/chord/chordsymbolformatter.cpp` (3), `src/composing/analysis/joint/jointembeddedartifacts.cpp` (1), `src/composing/analysis/vocabulary/harmonicvocabulary.cpp` (13), `src/composing/analysis/vocabulary/harmonicvocabulary.h` (2), `src/composing/tests/chordsymbolformatter_branch_tests.cpp` (2), `src/composing/tests/harmonicvocabulary_tests.cpp` (1). A test report holds two headings and no idea: `src/composing/tests/chord_mismatch_report.txt`.

Scripts in `tools/` with a jazz value or a musical remark:

| Script | Holds |
|---|---|
| `tools/calibration_fit.py` | reason why jazz got no certainty map; see "What was measured" |
| `tools/compare_progressions_oracle.py` | says that no analyzed jazz exists; see "What was measured" |
| `tools/stage5_2_2b_jointfit.py` | the same count for J6 |
| `tools/stage5_2_2e_liveness.py` | how often three rules acted; see J6 |
| `tools/stage5_fit_driver.py` | the same jazz values again (J1, J3, J4, J5); its result on Bach, see "What was measured" |
| `tools/survey_pc8_flat_authored_bass.py` | spelling remarks, see J16 |

The other 46 scripts name jazz only as a preset, a folder, a corpus, a label in a table, or a genre of scores to download, and hold no jazz value: `a8_rebaseline_measure.py`, `analyze_inversion_errors.py`, `analyze_pdmx.py`, `build_score_census_registry.py`, `c1_gen_substrate.py`, `c1_reliability.py`, `cc_e0_fullspine_measure.py`, `cc_layer3_keymode_baseline.py`, `cc_layer3_sweep_grade.py`, `cc_layer4_chord_baseline.py`, `cc_oi170_measure_artifact.sh`, `cc_stepM_l5_measure.py`, `characterise_bir_false.py`, `compare_l6_oracle.py`, `decode_chord_corpus.py`, `decode_keymode_corpus.py`, `iter45_cluster_a_diagnostic.py`, `iter58_diagnostic.py`, `iter92_jazz_bir_true_analysis.py`, `iter94_birtrue_dump.py`, `iter94_jazz_regression_analysis.py`, `joint_estimator/adoption_measure.py`, `joint_estimator/adoption_measure_b.py`, `joint_estimator/fit_run.py`, `joint_estimator/gen_factor_presence.py`, `joint_estimator/probe_run.py`, `measure_fanout.py`, `mode_grading_adjudication_probe.py`, `notation_seams/gen_ground_truth_inventory.py`, `pdmx_jazz_candidates.py`, `pdmx_spot_check.py`, `refresh_divergence_20260424/corpus_sweep.py`, `run_bach_preset.py`, `run_chopin_validation.py`, `stage5_15_13_population.py`, `stage5_2_2b_analyze.py`, `stage5_2_2b_evidence.py`, `stage5_2_2b_surface.py`, `stage5_2_2c_3way.py`, `stage5_2_2c_byteproof.py`, `stage5_2_2c_sweep.py`, `stage5_2_2d_surface.py`, `stage5_2_2d_sweep.py`, `term_inventory/gen_term_inventory.py`, `wir_placement_check.py`, `wir_placement_dump.py`.
