# Item 4: the second check's three additions

Plan section 12, "Additions". Two are descriptions of faults in the old rule, saved so that a rebuild avoids them; the third is a list of small known answers. The descriptions were already saved (below); new here are the quoted code, the note sets read from the tests by a script, and today's line numbers.

## 1. Repeated notes in passing motion (step 6.4)

Already saved: P01-74 in `records/cowork/fix_plan/loss_proof_2026_12_25/additions_from_second_reading.csv`; `additions_and_corrections_2026_12_25.md` section 1 no. 1.

**In plain words.** C-D-D-E over a C chord: both D's are passing. A rule that asks "did this note come by step and leave by step?" is confused by the repeat, because each D has the other D beside it.

**The old rule.** A neighbor 1 or 2 semitones away is a step. Any other neighbor is a leap, and so is a repeat (0 semitones). A note between two leaps is a chord note whatever its weight. So with C-D-D-D-E the middle D always became a chord note. Of two D's, neither has both steps: the first is approached by step and left "by leap", so its weight decides; the second leaves by step to a chord note and counts as foreign.

**The present analysis does the opposite.** Anything up to 2 semitones is a step, so a repeat is a step, and every repeated chord note looks as if it moved by step.

**Wanted:** look through the repeats to the first different pitch on each side, or keep "same pitch" as a class of its own. **Untested.** The specification leaves it open (OQ-L2-21).

**Constants.** Step: 1 or 2 semitones. Limit for a note that has a step on one side only: 0.55; full weight from 1.0 quarter note on. Both set by hand.

**Why kept:** both analyses get repeats wrong, in opposite ways.

Old code (deleted):

`src/composing/analysis/chord/chordslicedecoder.cpp` lines 234-376 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
/// Metric salience of a focal note: beat-weight [0.5,1] scaled by how close it is to
/// full length. A weak / short note is embellishment-like (design §1).
double noteSalience(const FocalNote& f, const ChordSliceDecoderPreferences& dp)
{
    const double ref = std::max(1e-6, dp.membershipReferenceDurationQn);
    const double durFactor = std::min(1.0, f.durationQn / ref);
    return f.metricWeight * durFactor;
}

inline bool isSemitoneStep(int p1, int p2)
{
    const int d = std::abs(p1 - p2);
    return d == 1 || d == 2;   // chromatic step (minor/major 2nd) — melodic passing/neighbour
}

// ── The three-tier membership ladder (design §5 step 3) ──────────────────────
//
// Stepwise STRUCTURE is the decisive signal; metric weight enters ONLY at the third
// tier. The per-side step signals (from/to a chord tone) are computed once and the
// ladder + the plausibility check (G3) read them.

/// Per-side stepwise structure of a focal note within its window (design §5 step 3 /
/// §1): approached AND adjacent by step from a chord tone (stepIn), left by step to a
/// chord tone (stepOut), or held from the previous chord and resolving DOWN by step to
/// a chord tone (suspension). Per-voice / melodic; the neighbour chords are context only
/// (never a chord-to-chord transition cost — that is Layer 5). prevChord / nextChord may
/// be absent (boundary / two-pass-off) — then only the cues that do not need them fire.
struct StepwiseSignals {
    bool stepIn = false;      ///< approached by step from a chord tone
    bool stepOut = false;     ///< left by step to a chord tone
    bool leapIn = false;      ///< a melodic predecessor exists and is reached by leap (not a step)
    bool leapOut = false;     ///< a melodic successor exists and is left by leap (not a step)
    bool suspension = false;  ///< held from the previous chord, resolves down by step to a CT
};

StepwiseSignals stepwiseSignals(const FocalNote& note,
                                const std::vector<FocalNote>& window,
                                const ChordSliceCandidate& chord,
                                const ChordSliceCandidate* prevChord,
                                const ChordSliceCandidate* nextChord,
                                const ChordSliceDecoderPreferences& dp)
{
    const int tol = std::max(0, dp.stepwiseGapToleranceTicks);

    // Nearest same-voice melodic predecessor (ends at/just before this onset) and
    // successor (starts at/just after this release).
    const FocalNote* pred = nullptr;
    const FocalNote* succ = nullptr;
    for (const FocalNote& w : window) {
        if (w.voice != note.voice || (&w == &note)) {
            continue;
        }
        if (w.onset == note.onset && w.pitch == note.pitch && w.release == note.release) {
            continue;   // the same note (defensive — window contains focal)
        }
        if (w.release >= note.onset - tol && w.release <= note.onset + tol) {
            if (!pred || w.release > pred->release) { pred = &w; }   // immediate melodic predecessor
        }
        if (w.onset >= note.release - tol && w.onset <= note.release + tol) {
            if (!succ || w.onset < succ->onset) { succ = &w; }       // immediate melodic successor
        }
    }

    const std::vector<const ChordSliceCandidate*> prevOrThis = { prevChord, &chord };
    const std::vector<const ChordSliceCandidate*> thisOrNext = { &chord, nextChord };

    StepwiseSignals s;
    s.stepIn  = pred && isSemitoneStep(pred->pitch, note.pitch)
                && isChordToneOfAny(prevOrThis, pred->pc());
    s.stepOut = succ && isSemitoneStep(note.pitch, succ->pitch)
                && isChordToneOfAny(thisOrNext, succ->pc());
    // A leap = a melodic neighbour exists but is NOT a step (interval ≥ a minor third).
    // "Reached/left by leap" needs a neighbour: an ISOLATED note (no neighbour) is neither
    // a step nor a leap on that side — it is open, and the ladder leaves it to metric weight.
    s.leapIn  = pred && !isSemitoneStep(pred->pitch, note.pitch);
    s.leapOut = succ && !isSemitoneStep(note.pitch, succ->pitch);

    // Suspension: belongs to the previous chord, resolves DOWN by step to a chord tone.
    const bool heldFromPrev = prevChord
                              && function::bassIsTemplateChordTone(prevChord->rootPc,
                                                                   prevChord->tiePriority, note.pc());
    const bool resolvesDown = succ && (note.pitch - succ->pitch) >= 1 && (note.pitch - succ->pitch) <= 2
                              && isChordToneOfAny({ &chord }, succ->pc());
    s.suspension = heldFromPrev && resolvesDown;
    return s;
}

/// The outcome of running ONE focal note through the three-tier ladder against a chord.
struct ToneOutcome {
    bool chordTone = false;          ///< structural — a chord-tone (extension) of the chord
    bool tier1Embellishing = false;  ///< Tier 1 (passing/neighbour/suspension) — the plausibility trigger
};

/// Classify a focal note against @p chord by the three-tier structure-first ladder
/// (design §5 step 3):
///   * Tier 1 — stepwise-embellishing (a passing/neighbour tone between chord tones, or
///     a suspension) → NON-CHORD TONE, regardless of metric weight (the accented passing
///     tone metric weight alone would misclassify).
///   * Tier 2 — no stepwise connection: reached AND left by LEAP (both melodic neighbours
///     present, both leaps) → CHORD-TONE EXTENSION, regardless of metric weight (the weak
///     leap / arpeggiated tone metric weight alone would wrongly call an embellishment).
///   * Tier 3 — stepwise on ONE side only (appoggiatura / escape / incomplete neighbour)
///     → metric weight adjudicates: a note that resolves by step into a chord tone is a
///     non-chord tone (appoggiatura); an escape tone is decided by weight.
/// So both-sides-stepwise and both-sides-leap are settled by structure alone; metric
/// weight adjudicates the one-sided case AND any note the three tiers do not cover — an
/// ISOLATED note (no melodic neighbour) or a single-sided open/leap note — which is
/// neither a clean embellishment nor a clean arpeggiation and is left to its salience.
ToneOutcome classifyTone(const FocalNote& note,
                         const std::vector<FocalNote>& window,
                         const ChordSliceCandidate& chord,
                         const ChordSliceCandidate* prevChord,
                         const ChordSliceCandidate* nextChord,
                         const ChordSliceDecoderPreferences& dp)
{
    const StepwiseSignals s = stepwiseSignals(note, window, chord, prevChord, nextChord, dp);
    ToneOutcome o;

    // Tier 1 — stepwise-embellishing → non-chord tone, regardless of metric weight.
    if (s.suspension || (s.stepIn && s.stepOut)) {
        o.chordTone = false;
        o.tier1Embellishing = true;
        return o;
    }
    // Tier 3 — stepwise on ONE side only.
    if (s.stepIn || s.stepOut) {
        // An appoggiatura resolves by step INTO a chord tone (stepOut) → non-chord tone;
        // an escape tone (stepIn only, leaps away) is decided by metric weight.
        o.chordTone = s.stepOut ? false
                                : (noteSalience(note, dp) >= dp.membershipSalienceThreshold);
        return o;
    }
    // Tier 2 — reached AND left by leap (both neighbours present, both leaps) → structural
    // chord-tone extension, regardless of metric weight (the arpeggiated weak leap).
    if (s.leapIn && s.leapOut) {
        o.chordTone = true;
        return o;
    }
    // Fallthrough — an isolated note, or a single open/leap side: not a clean embellishment
    // nor a clean arpeggiation. Metric weight is the only signal left.
    o.chordTone = noteSalience(note, dp) >= dp.membershipSalienceThreshold;
    return o;
}
```

`src/composing/analysis/chord/chordslicedecoder.h` lines 221-230 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
    /// Metric-weight threshold the three-tier ladder (design §5 step 3) consults ONLY at
    /// its third tier — the one-sided (appoggiatura / escape / incomplete neighbour) case:
    /// a metrically-asserted note at/above this salience is a chord-tone extension, below
    /// it a non-chord tone. (Tiers 1 and 2 — both-sides-stepwise and no-side-stepwise —
    /// are settled by structure alone, regardless of weight.) salience = metricWeight
    /// [0.5,1] × min(1, durationQn / membershipReferenceDurationQn). Seed; swept later.
    double membershipSalienceThreshold = 0.55;

    /// Duration (quarter notes) at/above which a note is full-length for salience.
    double membershipReferenceDurationQn = 1.0;
```

Present code (stays; the saved list says line 362, it is now line 366):

`src/composing/analysis/joint/jointfactadapter.cpp` lines 361-367 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
    const bool contiguous = (dir < 0) ? (adjOnset + otherDur == curOnset)
                                      : (curOnset + curDur == adjOnset);
    if (!contiguous) {
        return MV_NONE;
    }
    return (std::abs(otherMidi - curMidi) <= 2) ? MV_STEP : MV_LEAP;
}
```

## 2. Closes whose leading tone does not rise (steps 5 and 9)

Already saved: P02-68 in the same CSV; `additions_and_corrections_2026_12_25.md` section 1 no. 2.

**In plain words.** At the end of a chorale phrase G major goes to C major. The B sits in the alto and falls to G, so that the last chord has its fifth; the soprano takes the C. This is a full close. The old rule heard none, even with the bass going G-C, a seventh in the chord and a fermata, because it demanded that the **same voice** go from B to C.

**The old rule.** The chord of arrival ends a phrase, is a major or minor triad and is not in second inversion; the chord before is a major chord a fifth above, or a diminished chord a half step below. Then: if no voice goes from the leading tone to the tonic, there is no close.

**Wanted:** a rising leading tone may add evidence; it must not be a condition. **Untested.** Test case: G-B-D to C-G-E-C with the B falling to G, bass G-C, fermata: a full close.

**Constants.** None in the condition itself. A close found this way voted for its key with these weights, set by hand:

Named values in `src/composing/analysis/function/functioncadence.h`:

| Name in the code | Value | Line | The code's own remark |
|---|---|---|---|
| `wBase` | 1.0 | 195 | every admitted cadence |
| `wBassFiveToOne` | 1.0 | 196 | evidence: bass 5̂→1̂ |
| `wLeadingTone` | 1.0 | 197 | evidence: leading-tone resolution |
| `wSeventh` | 1.0 | 198 | evidence: genuine dominant (seventh / resolving tritone) |
| `wMetric` | 1.0 | 199 | salience: multiplied by the event metric weight [0.5,1.0] |
| `wPhraseBoundary` | 2.0 | 200 | salience: fermata / section end (the structural primary) |
| `wFinalBar` | 1.0 | 201 | salience: the final bar |
| `discountHalf` | 0.5 | 203 | half is the weakest reading — held lower by rule |
| `discountPlagal` | 0.5 | 204 | plagal is a possible post-cadential prolongation — lower by rule |
| `discountEvaded` | 0.5 | 205 | evaded — lower by rule |

**Why kept:** a rebuild that copies the old condition would lose many closes of chorales. The present sign asks only that the leading tone sounds in the approach and the tonic in the arrival, in any voices (`jointdecoder.cpp` line 470; the saved list says 467-468).

Old code (deleted):

`src/composing/analysis/function/functioncadence.h` lines 187-206 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// ── Precision-phase constants (the firewall, build §3) — provisional seeds ─────
//
// The tonic-vote weights and per-type discounts are NOT tuned for accuracy (Phase
// B fits them). Only the DIRECTION is fixed here: every evidence / salience cue is
// non-negative (more never lowers the vote); half / plagal / evaded carry a
// lower-confidence discount. Seeds mirror the cadencekeyanchor convention
// (wBase 1.0, the structural/phrase term the largest single bonus).
struct FunctionCadenceParams {
    double wBase            = 1.0;   ///< every admitted cadence
    double wBassFiveToOne   = 1.0;   ///< evidence: bass 5̂→1̂
    double wLeadingTone     = 1.0;   ///< evidence: leading-tone resolution
    double wSeventh         = 1.0;   ///< evidence: genuine dominant (seventh / resolving tritone)
    double wMetric          = 1.0;   ///< salience: multiplied by the event metric weight [0.5,1.0]
    double wPhraseBoundary  = 2.0;   ///< salience: fermata / section end (the structural primary)
    double wFinalBar        = 1.0;   ///< salience: the final bar

    double discountHalf     = 0.5;   ///< half is the weakest reading — held lower by rule
    double discountPlagal   = 0.5;   ///< plagal is a possible post-cadential prolongation — lower by rule
    double discountEvaded   = 0.5;   ///< evaded — lower by rule
};
```

`src/composing/analysis/function/functioncadence.cpp` lines 49-68 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
/// True when some voice sounds pc @p fromPc at @p dom and the SAME voice sounds pc
/// @p toPc at @p arr — a same-voice melodic motion across the boundary (the basis of
/// the leading-tone-resolution and tritone-resolution events, §5.0).
bool voiceMovesFromTo(const CadenceEvent& dom, const CadenceEvent& arr,
                      int fromPc, int toPc) noexcept
{
    const int from = norm(fromPc);
    const int to = norm(toPc);
    for (const CadenceVoiceNote& nd : dom.notes) {
        if (nd.pc() != from) {
            continue;
        }
        for (const CadenceVoiceNote& na : arr.notes) {
            if (na.voice == nd.voice && na.pc() == to) {
                return true;
            }
        }
    }
    return false;
}
```

`src/composing/analysis/function/functioncadence.cpp` lines 117-157 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
bool leadingToneResolves(const CadenceEvent& dom, const CadenceEvent& arr, int tonicPc) noexcept
{
    // The leading tone (tonicPc - 1 = 7̂) in a voice of the dominant moves, in THAT
    // SAME voice, to the tonic (tonicPc = 1̂) at the arrival. Resolution as a detected
    // event, never the mere presence of the leading tone (the I→IV false-positive trap
    // the prior presence test fell into).
    return voiceMovesFromTo(dom, arr, tonicPc + 11, tonicPc);
}

bool dominantSeventhPresent(const CadenceEvent& dom) noexcept
{
    if (dom.rootPc < 0) {
        return false;
    }
    // A minor seventh above the dominant's own root — the dominant-seventh signature.
    // Read from the pitch content (the seventh is not on the L4 quality projection; §1).
    return eventHasPc(dom, dom.rootPc + 10);
}

bool isGenuineDominant(const CadenceEvent& dom, const CadenceEvent& arr, int tonicPc) noexcept
{
    // §5.2: "a seventh OR its tritone resolving."
    // (a) a seventh — the V7's minor seventh present.
    if (dominantSeventhPresent(dom)) {
        return true;
    }
    // (b) the tritone resolving — the dominant carries 7̂ and 4̂, and across the
    // boundary 7̂→1̂ and 4̂→3̂ resolve by same-voice step to the tonic's root and third
    // (the third's mode read off the arrival triad). Admits a viio leading-tone chord
    // (its root-to-b5 tritone resolves); a plain V or I triad carries no 4̂, so no
    // tritone, and fails — the I→IV discriminator.
    if (dominantTritonePresent(dom, tonicPc)) {
        const int thirdPc = (arr.quality == ChordQuality::Minor) ? norm(tonicPc + 3)
                                                                 : norm(tonicPc + 4);
        if (leadingToneResolves(dom, arr, tonicPc)
            && voiceMovesFromTo(dom, arr, tonicPc + 5, thirdPc)) {
            return true;
        }
    }
    return false;
}
```

`src/composing/analysis/function/functioncadence.cpp` lines 213-251 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
/// AUTHENTIC (PAC / IAC). Pair (dom = events[i], tonic = events[i+1]).
FunctionalCadence tryAuthentic(const std::vector<CadenceEvent>& events, size_t i,
                               const FunctionCadenceParams& params) noexcept
{
    const CadenceEvent& dom = events[i];
    const CadenceEvent& arr = events[i + 1];

    if (!arr.endsPhrase) {                         // phrase gate — §5.2 candidate admission:
        return makeNone();                          // the common passing I→IV is mid-phrase, rejected here
    }
    if (isSecondInversionTonicTriad(arr)) {        // a 6/4 never registers as a tonic arrival
        return makeNone();
    }
    if (arr.quality != ChordQuality::Major && arr.quality != ChordQuality::Minor) {
        return makeNone();                          // the tonic is a stable triad
    }
    const int tonicPc = arr.rootPc;
    if (tonicPc < 0) {
        return makeNone();
    }

    // Dominant form: a V (Major on 5̂) or a viio leading-tone chord (Diminished on 7̂).
    const bool formV = (dom.quality == ChordQuality::Major)
                       && (dom.rootPc == norm(tonicPc + 7));
    const bool formViio = (dom.quality == ChordQuality::Diminished)
                          && (dom.rootPc == norm(tonicPc + 11));
    if (!formV && !formViio) {
        return makeNone();
    }
    // The leading tone RESOLVES (event) — the authentic-family gate (§5.2 amendment,
    // 2026-06-26). A *plain* triad V→I with the leading-tone resolution IS authentic
    // (Caplin's V(7)→I — the seventh is parenthetical), and it is the common Bach-
    // chorale phrase-end; the genuine dominant (seventh / resolving tritone) is now a
    // vote STRENGTHENER (the +wSeventh term, below), NOT an admission requirement.
    const bool ltResolves = leadingToneResolves(dom, arr, tonicPc);
    if (!ltResolves) {
        return makeNone();
    }
    const bool genuineDom = isGenuineDominant(dom, arr, tonicPc);
```

Its test, which fixes the condition:

`src/composing/tests/functioncadence_tests.cpp` lines 278-297 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// ── The corrected leading-tone RESOLUTION event (not presence) ────────────────

TEST(FunctionCadence, LeadingToneResolvesIsAnEventNotPresence)
{
    // Dominant with the leading tone B in voice 3.
    CadenceEvent dom = ev(G, ChordQuality::Major, G, { n(0, G), n(1, D), n(2, F), n(3, B) }, false, 0);

    // Resolves: B → C in the SAME voice (voice 3).
    CadenceEvent arrResolve = ev(C, ChordQuality::Major, C, { n(0, C), n(1, E), n(2, G), n(3, C) }, true, 480);
    EXPECT_TRUE(leadingToneResolves(dom, arrResolve, C));

    // Present but NOT resolving: B is sustained / leaps to D in voice 3 (no 7̂→1̂).
    CadenceEvent arrNoResolve = ev(C, ChordQuality::Major, C, { n(0, C), n(1, E), n(2, G), n(3, D) }, true, 480);
    EXPECT_FALSE(leadingToneResolves(dom, arrNoResolve, C));

    // Resolves to C but in a DIFFERENT voice (voice 0, not voice 3): not a same-voice
    // resolution, so the event does not fire.
    CadenceEvent arrWrongVoice = ev(C, ChordQuality::Major, C, { n(0, C), n(1, E), n(2, G), n(3, E) }, true, 480);
    EXPECT_FALSE(leadingToneResolves(dom, arrWrongVoice, C));
}
```

Present code (stays):

`src/composing/analysis/joint/jointdecoder.cpp` lines 469-474 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
    std::array<bool, 4> fired{};   // leading_tone, tritone_pair, dominant_tonic_bass, fermata_location
    fired[0] = ((apPcs >> lt) & 1u) && ((arPcs >> one) & 1u);
    fired[1] = ((win >> fourth) & 1u) && ((win >> lt) & 1u);
    fired[2] = apBass.has_value() && arBass.has_value() && (*apBass == fifth) && (*arBass == one);
    fired[3] = ferm;
    return fired;
```

## 3. Exact note sets: major against its relative minor (step 5)

Already saved: P09-46, P09-24, P07-08 in the same CSV; `additions_and_corrections_2026_12_25.md` section 1 no. 3. R12-01 only points to lines of a file that is deleted.

**In plain words.** C major and A minor share all their notes. Which one is it? C-E-G-B is C major; A-C-E-G is A minor; the bare fifth A-E already speaks for A minor, though no C sounds.

Read from `src/composing/tests/keymodeanalyzer_tests.cpp` by a script. Every note has length 1 quarter and beat weight 1 unless given; the first note is the bass (`flatPitches`, below).

| Test, line | Signature | Notes, first or marked note = bass (MIDI pitch) | Expected key |
|---|---|---|---|
| PrefersCMajorForCMajorPitchSet, 78 | +0 | C(60) E(64) G(67) B(71) | C major |
| PrefersAMinorForAMinorPitchSet, 89 | +0 | A(57) C(60) E(64) G(67) | A minor |
| PrefersGMajorForGMajorPitchSet, 101 | +1 | G(67) B(71) D(62) | G major |
| PrefersEMinorForEMinorPitchSet, 113 | +1 | E(64) G(67) B(71) | E minor |
| PrefersDMajorForDMajorPitchSet, 125 | +2 | D(62) F#(66) A(69) | D major |
| PrefersBMinorForBMinorPitchSet, 137 | +2 | B(71) D(74) F#(66) | B minor |
| PrefersFMajorForFMajorPitchSet, 149 | -1 | F(65) A(69) C(60) | F major |
| PrefersDMinorForDMinorPitchSet, 161 | -1 | D(62) F(65) A(69) | D minor |
| PrefersBbMajorForBbMajorPitchSet, 173 | -2 | Bb(58) D(62) F(65) | Bb major |
| PrefersGMinorForGMinorPitchSet, 186 | -2 | G(67) Bb(70) D(74) | G minor |
| DisambiguatesMajorFromRelativeMinorByCompleteTiad, 205 | +0 | C(60) E(64) G(67) | C major |
| DisambiguatesMinorFromRelativeMajorByTonicEvidence, 220 | +0 | A(57) C(60) E(64) | A minor |
| DisambiguatesMajorWhenOnlyTonicAbsentInMinor, 233 | +0 | C(60) E(64) G(67) D(62) | C major |
| DisambiguatesMinorWhenOnlyMinorTonicPresent, 246 | +0 | A(57) E(64) | A minor |
| KeySignatureProximityBiasesResultTowardNotatedKey, 265 | -3 | Eb(63) G(67) Bb(70) | Eb major |
| KeySignatureProximityBiasesMinorResult, 281 | -3 | C(60) Eb(63) G(67) | C minor |
| PrefersEMinorOverGMajorWhenBothTonicsPresentButOnlyMinorTriadComplete, 433 | +1 | G(67) length 2.0, beat weight 2.0, bass; E(64) length 1.0, beat weight 1.0; B(71) length 1.0, beat weight 1.0 | E minor |
| PrefersBMinorOverDMajorWhenBothTonicsPresentButOnlyMinorTriadComplete, 456 | +2 | D(62) length 2.0, beat weight 2.0, bass; B(59) length 1.0, beat weight 1.0; F#(66) length 1.0, beat weight 1.0 | B minor |

This settles a small difference between the saved texts: P09-46 says that in the unweighted cases the bass is not marked; the additions file says the first note is the bass. The code marks the first note as bass.

Rows of chords with their answers, one quarter each, no sharps or flats: `Am Dm E Am Dm E Am` ends in A minor; `C F G C F C` ends in C major and never leaves C major / A minor. Three inner closes G-C, then one close E-Am that ends the phrase: A minor.

**Constants.** None of its own; the weights behind the old answers are in `1b_mode_discrimination_and_priors.md` and `1a_key_area_length.md`. The answers are **constructed**, not taken from human analyses.

**Why kept:** small known answers for any new key finder.

`src/composing/tests/test_helpers.h` lines 57-80 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// ── Key mode pitch builders ───────────────────────────────────────────────────

inline KeyModeAnalyzer::PitchContext makePitch(int pitch, double durationWeight,
                                               double beatWeight, bool isBass)
{
    KeyModeAnalyzer::PitchContext p;
    p.pitch          = pitch;
    p.durationWeight = durationWeight;
    p.beatWeight     = beatWeight;
    p.isBass         = isBass;
    return p;
}

inline std::vector<KeyModeAnalyzer::PitchContext> flatPitches(std::initializer_list<int> midiPitches)
{
    std::vector<KeyModeAnalyzer::PitchContext> out;
    out.reserve(midiPitches.size());
    bool first = true;
    for (int p : midiPitches) {
        out.push_back(makePitch(p, 1.0, 1.0, first));
        first = false;
    }
    return out;
}
```

`src/composing/tests/keymodeanalyzer_tests.cpp` lines 71-292 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// ── Basic key identification — circle of fifths ───────────────────────────────
//
// All tests here pass the matching key signature so the key-signature path
// (lines 240-281) is exercised, and the relative-pair decision is made by the
// tonal-centre score.  The pitch set provides unambiguous evidence for one
// member of the relative pair.

TEST(Composing_KeyModeAnalyzerTests, PrefersCMajorForCMajorPitchSet)
{
    // C E G B — complete major triad + leading tone; A absent → C major wins
    const auto results = KeyModeAnalyzer::analyzeKeyMode(
        flatPitches({ 60, 64, 67, 71 }), 0);   // keySig=0: C major / A minor pair

    ASSERT_FALSE(results.empty());
    EXPECT_EQ(results.front().keySignatureFifths, 0);
    EXPECT_EQ(results.front().mode, KeySigMode::Ionian);
}

TEST(Composing_KeyModeAnalyzerTests, PrefersAMinorForAMinorPitchSet)
{
    // A C E G — complete minor triad + minor 7th; A minor tonal-centre score
    // clearly exceeds C major because A is the tonic and the complete triad is present.
    const auto results = KeyModeAnalyzer::analyzeKeyMode(
        flatPitches({ 57, 60, 64, 67 }), 0);   // keySig=0: C major / A minor pair

    ASSERT_FALSE(results.empty());
    EXPECT_EQ(results.front().keySignatureFifths, 0);
    EXPECT_EQ(results.front().mode, KeySigMode::Aeolian);
}

TEST(Composing_KeyModeAnalyzerTests, PrefersGMajorForGMajorPitchSet)
{
    // G B D — complete G major triad; E (E-minor tonic) absent
    // keySig=1: relative pair G major (pc=7) / E minor (pc=4)
    const auto results = KeyModeAnalyzer::analyzeKeyMode(
        flatPitches({ 67, 71, 62 }), 1);

    ASSERT_FALSE(results.empty());
    EXPECT_EQ(results.front().keySignatureFifths, 1);
    EXPECT_EQ(results.front().mode, KeySigMode::Ionian);
}

TEST(Composing_KeyModeAnalyzerTests, PrefersEMinorForEMinorPitchSet)
{
    // E G B — complete E minor triad; G (G-major tonic) is present but only as
    // E minor's third, not G major's complete triad (D absent), so E minor wins.
    const auto results = KeyModeAnalyzer::analyzeKeyMode(
        flatPitches({ 64, 67, 71 }), 1);   // keySig=1: G major / E minor pair

    ASSERT_FALSE(results.empty());
    EXPECT_EQ(results.front().keySignatureFifths, 1);
    EXPECT_EQ(results.front().mode, KeySigMode::Aeolian);
}

TEST(Composing_KeyModeAnalyzerTests, PrefersDMajorForDMajorPitchSet)
{
    // D F# A — complete D major triad; B (B-minor tonic) absent
    // keySig=2: D major (pc=2) / B minor (pc=11)
    const auto results = KeyModeAnalyzer::analyzeKeyMode(
        flatPitches({ 62, 66, 69 }), 2);

    ASSERT_FALSE(results.empty());
    EXPECT_EQ(results.front().keySignatureFifths, 2);
    EXPECT_EQ(results.front().mode, KeySigMode::Ionian);
}

TEST(Composing_KeyModeAnalyzerTests, PrefersBMinorForBMinorPitchSet)
{
    // B D F# — complete B minor triad; D (D-major tonic) present only as
    // B minor's minor third — D major has no fifth (A absent), E minor triad not complete.
    const auto results = KeyModeAnalyzer::analyzeKeyMode(
        flatPitches({ 71, 74, 66 }), 2);   // keySig=2: D major / B minor pair

    ASSERT_FALSE(results.empty());
    EXPECT_EQ(results.front().keySignatureFifths, 2);
    EXPECT_EQ(results.front().mode, KeySigMode::Aeolian);
}

TEST(Composing_KeyModeAnalyzerTests, PrefersFMajorForFMajorPitchSet)
{
    // F A C — complete F major triad; D (D-minor tonic) absent
    // keySig=-1: F major (pc=5) / D minor (pc=2)
    const auto results = KeyModeAnalyzer::analyzeKeyMode(
        flatPitches({ 65, 69, 60 }), -1);

    ASSERT_FALSE(results.empty());
    EXPECT_EQ(results.front().keySignatureFifths, -1);
    EXPECT_EQ(results.front().mode, KeySigMode::Ionian);
}

TEST(Composing_KeyModeAnalyzerTests, PrefersDMinorForDMinorPitchSet)
{
    // D F A — complete D minor triad; F (F-major tonic) present only as minor third
    // F major has no fifth (C absent) → D minor tonal-centre score > F major.
    const auto results = KeyModeAnalyzer::analyzeKeyMode(
        flatPitches({ 62, 65, 69 }), -1);   // keySig=-1: F major / D minor pair

    ASSERT_FALSE(results.empty());
    EXPECT_EQ(results.front().keySignatureFifths, -1);
    EXPECT_EQ(results.front().mode, KeySigMode::Aeolian);
}

TEST(Composing_KeyModeAnalyzerTests, PrefersBbMajorForBbMajorPitchSet)
{
    // Bb D F — complete Bb major triad; G (G-minor tonic) absent
    // keySig=-2: Bb major (pc=10) / G minor (pc=7)
    // Bb=58 (Bb3), D=62 (D4), F=65 (F4)
    const auto results = KeyModeAnalyzer::analyzeKeyMode(
        flatPitches({ 58, 62, 65 }), -2);

    ASSERT_FALSE(results.empty());
    EXPECT_EQ(results.front().keySignatureFifths, -2);
    EXPECT_EQ(results.front().mode, KeySigMode::Ionian);
}

TEST(Composing_KeyModeAnalyzerTests, PrefersGMinorForGMinorPitchSet)
{
    // G Bb D — complete G minor triad; Bb (Bb-major tonic) present only as G minor's
    // minor third — Bb major has no fifth (F absent) → G minor tonal-centre score wins.
    // G=67 (G4), Bb=70 (Bb4), D=74 (D5)
    const auto results = KeyModeAnalyzer::analyzeKeyMode(
        flatPitches({ 67, 70, 74 }), -2);   // keySig=-2: Bb major / G minor pair

    ASSERT_FALSE(results.empty());
    EXPECT_EQ(results.front().keySignatureFifths, -2);
    EXPECT_EQ(results.front().mode, KeySigMode::Aeolian);
}

// ── Relative major/minor disambiguation — post-hoc mutations ─────────────────
//
// Tests exercise the explicit score mutations applied at lines 206-231 of the
// current implementation.  These adjust scores BEFORE the key-signature path
// selects the final winner.

TEST(Composing_KeyModeAnalyzerTests, DisambiguatesMajorFromRelativeMinorByCompleteTiad)
{
    // C E G present, A absent.
    // → C major: hasCompleteTriad=true, tonicWeight>0, A-minor tonicWeight=0
    // → Post-hoc mutation fires: C major += 4.5, A minor -= 1.5 (lines 212-215)
    // → Plus: C major tonic present, A minor tonic absent → C major += 1.0 (line 225)
    // → tonalCenterScore: C major complete triad + tonic+third+fifth >> A minor (no tonic, no fifth)
    const auto results = KeyModeAnalyzer::analyzeKeyMode(
        flatPitches({ 60, 64, 67 }), 0);   // C E G

    ASSERT_FALSE(results.empty());
    EXPECT_EQ(results.front().keySignatureFifths, 0);
    EXPECT_EQ(results.front().mode, KeySigMode::Ionian);
}

TEST(Composing_KeyModeAnalyzerTests, DisambiguatesMinorFromRelativeMajorByTonicEvidence)
{
    // A C E present, G absent — A minor complete triad, C major lacks fifth (G absent).
    // → tonalCenterScore: A minor complete triad (tonic+third+fifth+bonus) > C major (tonic+third, no fifth, no triad bonus)
    // → A minor wins via tonalCenterScore comparison (lines 263-265)
    const auto results = KeyModeAnalyzer::analyzeKeyMode(
        flatPitches({ 57, 60, 64 }), 0);   // A C E  (A3=57, C4=60, E4=64)

    ASSERT_FALSE(results.empty());
    EXPECT_EQ(results.front().keySignatureFifths, 0);
    EXPECT_EQ(results.front().mode, KeySigMode::Aeolian);
}

TEST(Composing_KeyModeAnalyzerTests, DisambiguatesMajorWhenOnlyTonicAbsentInMinor)
{
    // C E G D — C major tonic present, A minor tonic (A) absent.
    // No complete triad check needed; simple tonic-presence rule (line 224) fires:
    // C major += 1.0.  Combined with the tonal-centre advantage, C major wins.
    const auto results = KeyModeAnalyzer::analyzeKeyMode(
        flatPitches({ 60, 64, 67, 62 }), 0);   // C E G D

    ASSERT_FALSE(results.empty());
    EXPECT_EQ(results.front().keySignatureFifths, 0);
    EXPECT_EQ(results.front().mode, KeySigMode::Ionian);
}

TEST(Composing_KeyModeAnalyzerTests, DisambiguatesMinorWhenOnlyMinorTonicPresent)
{
    // A E — A minor tonic present, C major tonic (C) absent, no complete triads.
    // Simple tonic rule (line 228) fires: A minor += 1.0.
    // With keySig=0, tonalCenterScore for A minor (tonic+fifth) > C major (nothing).
    const auto results = KeyModeAnalyzer::analyzeKeyMode(
        flatPitches({ 57, 64 }), 0);   // A3=57, E4=64

    ASSERT_FALSE(results.empty());
    EXPECT_EQ(results.front().keySignatureFifths, 0);
    EXPECT_EQ(results.front().mode, KeySigMode::Aeolian);
}

// ── Key signature proximity bias ──────────────────────────────────────────────
//
// The keySignatureScore component penalises candidates far from the notated key
// signature.  This ensures that when pitch evidence is balanced, the key
// closest to the key signature is preferred.

TEST(Composing_KeyModeAnalyzerTests, KeySignatureProximityBiasesResultTowardNotatedKey)
{
    // Pitches from the C/D/E/F/G/A/B set are equally consistent with C major (keySig=0)
    // and with nearby keys.  When keySig=-3 (Eb major) is provided, the proximity
    // penalty makes far-away keys less attractive.
    // Use Eb major pitches (Eb G Bb) with keySig=-3.
    // keySig=-3: Eb major (pc=3) / C minor (pc=0)
    // Eb=63, G=67, Bb=70
    const auto results = KeyModeAnalyzer::analyzeKeyMode(
        flatPitches({ 63, 67, 70 }), -3);

    ASSERT_FALSE(results.empty());
    EXPECT_EQ(results.front().keySignatureFifths, -3);
    EXPECT_EQ(results.front().mode, KeySigMode::Ionian);
}

TEST(Composing_KeyModeAnalyzerTests, KeySignatureProximityBiasesMinorResult)
{
    // C minor triad (C Eb G) with keySig=-3 → C minor (pc=0) should win.
    // keySig=-3: Eb major / C minor pair.
    // C3=48, Eb=51, G=55 or C4=60, Eb=63, G=67
    const auto results = KeyModeAnalyzer::analyzeKeyMode(
        flatPitches({ 60, 63, 67 }), -3);

    ASSERT_FALSE(results.empty());
    EXPECT_EQ(results.front().keySignatureFifths, -3);
    EXPECT_EQ(results.front().mode, KeySigMode::Aeolian);
}
```

`src/composing/tests/keymodeanalyzer_tests.cpp` lines 426-477 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// ── Relative major/minor disambiguation — both tonics present ─────────────────
//
// Regression tests for the BWV 227/7 class of ambiguity: the opening chord
// contains both the major tonic (G) and the minor tonic (E), so the old code
// never fired the complete-triad bonus (it required one side to have NO tonic).
// The new path fires whenever both have tonic but only one has a complete triad.

TEST(Composing_KeyModeAnalyzerTests, PrefersEMinorOverGMajorWhenBothTonicsPresentButOnlyMinorTriadComplete)
{
    // G (bass, heavy), E (medium), B (medium) — keySig=1: G major / E minor pair.
    // G major: tonic G present as bass with high weight; fifth D absent → no complete triad.
    // E minor: tonic E present; complete triad E-G-B all present.
    // Both tonics are present, so old "one side no tonic" rule never fires.
    // New rule: E minor has complete triad AND G major does not → E minor gets the
    // disambiguationTriadBonus → E minor wins despite G being the bass.
    std::vector<KeyModeAnalyzer::PitchContext> pitches = {
        makePitch(67, 2.0, 2.0, true),   // G4 — bass, strongly weighted (simulates G as tonic candidate)
        makePitch(64, 1.0, 1.0, false),  // E4
        makePitch(71, 1.0, 1.0, false),  // B4
    };
    const auto results = KeyModeAnalyzer::analyzeKeyMode(pitches, 1);

    ASSERT_FALSE(results.empty());
    EXPECT_EQ(results.front().keySignatureFifths, 1);
    EXPECT_EQ(results.front().mode, KeySigMode::Aeolian)
        << "E minor should win over G major when E-G-B provides E minor a complete triad "
           "but G major lacks its fifth (D). Both G and E tonics present (old rule silent). "
           "Regression for BWV 227/7 opening.";
}

TEST(Composing_KeyModeAnalyzerTests, PrefersBMinorOverDMajorWhenBothTonicsPresentButOnlyMinorTriadComplete)
{
    // D (bass, heavy), B (medium), F# (medium) — keySig=2: D major / B minor pair.
    // D major: tonic D present as bass with high weight; fifth A absent → no complete triad.
    // B minor: tonic B present; complete triad B-D-F# all present.
    // Both tonics present → old "one side no tonic" rule silent.
    // New rule: B minor has complete triad AND D major does not → B minor wins.
    // B3=59, D4=62, F#4=66
    std::vector<KeyModeAnalyzer::PitchContext> pitches = {
        makePitch(62, 2.0, 2.0, true),   // D4 — bass, strongly weighted
        makePitch(59, 1.0, 1.0, false),  // B3
        makePitch(66, 1.0, 1.0, false),  // F#4
    };
    const auto results = KeyModeAnalyzer::analyzeKeyMode(pitches, 2);

    ASSERT_FALSE(results.empty());
    EXPECT_EQ(results.front().keySignatureFifths, 2);
    EXPECT_EQ(results.front().mode, KeySigMode::Aeolian)
        << "B minor should win over D major when B-D-F# gives B minor a complete triad "
           "but D major lacks its fifth (A). Both D and B tonics present (old rule silent). "
           "Regression for BWV-class relative-key ambiguity.";
}
```

`src/composing/tests/jointkeydecision_tests.cpp` lines 65-72 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// Diatonic triads on a 480 grid.
JointKeyRegionInput Cmaj(int t) { return reg(t, 0, ChordQuality::Major, { 0, 4, 7 }); }
JointKeyRegionInput Fmaj(int t) { return reg(t, 5, ChordQuality::Major, { 5, 9, 0 }); }
JointKeyRegionInput Gmaj(int t) { return reg(t, 7, ChordQuality::Major, { 7, 11, 2 }); }
JointKeyRegionInput Dmin(int t) { return reg(t, 2, ChordQuality::Minor, { 2, 5, 9 }); }
JointKeyRegionInput Amin(int t) { return reg(t, 9, ChordQuality::Minor, { 9, 0, 4 }); }
// E major with G# (raised LT of A minor): an A-minor dominant.
JointKeyRegionInput Emaj(int t) { return reg(t, 4, ChordQuality::Major, { 4, 8, 11 }); }
```

`src/composing/tests/jointkeydecision_tests.cpp` lines 92-121 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// A diatonic C-major run with a G→C authentic cadence resolves to C major; the
// soft decision never leaves the home fifths' relative pair.
TEST(JointKeyDecision, MajorRunResolvesToHomeMajor)
{
    std::vector<JointKeyRegionInput> regions = {
        Cmaj(0), Fmaj(480), Gmaj(960), Cmaj(1440), Fmaj(1920), Cmaj(2400),
    };
    const auto res = decideJointKey(regions, /*fifths=*/0);
    for (const auto& d : res.decisions) {
        // home pair is {C major (0), A minor (9)} — never another fifths
        const bool inHomePair = (d.softTonicPc == 0 && d.softIsMajor)
                                || (d.softTonicPc == 9 && !d.softIsMajor);
        EXPECT_TRUE(inHomePair) << "soft tonic=" << d.softTonicPc << " maj=" << d.softIsMajor;
    }
    EXPECT_EQ(res.decisions.back().softTonicPc, 0);
    EXPECT_TRUE(res.decisions.back().softIsMajor);
}

// Relative-pair recovery (the measured floor): an A-minor run with an E(G#)→Am
// cadence is read as A minor — same fifths (0) as C major, mode resolved to minor.
TEST(JointKeyDecision, RelativeMinorRecovered)
{
    std::vector<JointKeyRegionInput> regions = {
        Amin(0), Dmin(480), Emaj(960), Amin(1440), Dmin(1920), Emaj(2400), Amin(2880),
    };
    const auto res = decideJointKey(regions, /*fifths=*/0);
    // The cadence anchor should be A minor; the final tonic resolves there.
    EXPECT_EQ(res.decisions.back().softTonicPc, 9);
    EXPECT_FALSE(res.decisions.back().softIsMajor);
}
```

`src/composing/tests/cadencekeyanchor_tests.cpp` lines 247-264 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// Structural-vs-interior discrimination: one phrase-final V→i (structural,
// raised LT) must outweigh several interior diatonic V→III tonicizations — the
// 4c-i relative-major swamping failure mode, fixed.
TEST(CadenceKeyAnchor, StructuralRaisedLTOutweighsInteriorTonicizations)
{
    // Three interior G→C cadences (diatonic) + one phrase-final E→Am (raised LT).
    std::vector<AuthenticCadence> cadences = {
        // dominantTick, tonicTick, tonicPc, minorMode, endsPhrase, chromaticLT
        { 0,    480,  0, false, false, false },   // → C major (interior)
        { 960,  1440, 0, false, false, false },   // → C major (interior)
        { 1920, 2400, 0, false, false, false },   // → C major (interior)
        { 2880, 3360, 9, true,  true,  true  },   // → A minor (structural, raised LT)
    };
    const auto anchor = aggregateGlobalAnchor(cadences);
    EXPECT_TRUE(anchor.detected);
    EXPECT_EQ(anchor.tonicPc, 9);
    EXPECT_TRUE(anchor.minorMode);
}
```
