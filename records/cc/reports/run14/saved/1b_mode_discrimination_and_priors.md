# Item 1b: telling the modes apart, and how likely each mode is in each style

Saved from code that run 14 deletes. Harvest row 3 (`records/cowork/audit_close_2026_12_21.md` section 3): a test bed for adding the modes later.

## What it does, in plain words

D Dorian and D minor share a tonic and differ in one note: B or B flat. The rule looks for that one note. If it sounds, the mode it belongs to gains; if it is absent, that mode loses. Each of 21 modes has such a note, or a pair of notes: Lydian the raised fourth, Mixolydian the lowered seventh, Phrygian the lowered second.

The same rule also says beforehand how common each mode is: major and minor often, Dorian and Mixolydian less, the exotic ones hardly ever. That balance depends on the style: in jazz, Dorian and Mixolydian are ordinary; in Baroque music they are rare and harmonic minor is common.

## The rule

A note's weight is its length in quarter notes times its beat weight, at most 3.0, times 2.0 if it is the bass. "Sounds" below means a summed weight above 0.1. For each of 12 tonics and 21 modes, add:

1. **Scale.** Each note's weight times 1.00 if it is in the mode's scale and in the key signature's, 0.25 if only in the mode's, -0.20 if only in the signature's, -0.05 if in neither.
2. **Tonic chord.** Weight of tonic, third, fifth and the mode's own seventh degree, each at most 3.0, times 1.60, 0.70, 0.50 and 0.40. Add 2.50 if all three chord notes sound, -2.50 if the tonic does not. Other scale notes add 0.10 times their weight, counted up to 5.0.
3. **The mode's own note.** 1.80 if it sounds, -0.60 if not. Where a mode needs two notes: the full amount for both, half for the first alone, the penalty if the first is missing.
4. **A half step below the tonic.** 1.20 if it sounds, whatever the mode.
5. **How likely the mode is** in the chosen style (table below).
6. **Distance from the key signature.** 0.60 off for each step around the circle of fifths.
7. **A mode written in the score.** 1.0 off for a mode of the other kind (major or minor), or for any other mode when a church mode is written.

Then, among the modes of the notated signature, the best two are compared: one with a full tonic chord whose tonic the other lacks gains 4.50 and the other loses 1.50; both tonics sounding but one full chord: that one gains 4.50; only one tonic sounding: 1.00 more.

The final choice in the family uses a second sum: tonic 2.20, third 1.00, fifth 0.70, seventh degree 0.50, full chord 2.00. A lead of more than 0.25 decides; closer than that, the first sum decides. Between two of the seven church modes, the second sum may not overturn a first sum better by more than 0.25. Certainty is 1 / (1 + exp(-1.5 x (lead - 2.0))).

## How likely each mode is, by style

Added to the sum in step 5; a larger number means more likely.

| Mode | Standard | Jazz | Modal | Baroque | Contemporary | Out of the box |
|---|---|---|---|---|---|---|
| ionian | 1.20 | 0.50 | 0.50 | 1.20 | 0.80 | 1.20 |
| dorian | -0.50 | 0.80 | 0.50 | -0.70 | 0.20 | -0.50 |
| phrygian | -1.50 | -1.00 | 0.50 | -1.50 | -0.50 | -1.50 |
| lydian | -1.50 | -0.50 | 0.50 | -2.00 | -0.20 | 0.00 |
| mixolydian | -0.50 | 0.80 | 0.50 | -0.70 | 0.20 | -0.20 |
| aeolian | 1.00 | 0.50 | 0.50 | 1.00 | 0.80 | 1.00 |
| locrian | -3.00 | -1.50 | -1.00 | -3.00 | -2.00 | -3.50 |
| melodicMinor | -0.50 | 0.50 | -1.00 | -1.50 | 0.20 | -0.50 |
| dorianB2 | -1.50 | -0.50 | -1.50 | -2.00 | -0.80 | -1.50 |
| lydianAugmented | -2.00 | -0.50 | -2.00 | -2.50 | -1.00 | -1.00 |
| lydianDominant | -1.00 | 0.80 | -1.50 | -2.00 | 0.20 | -0.30 |
| mixolydianB6 | -1.50 | -0.50 | -1.50 | -2.00 | -0.50 | -1.00 |
| aeolianB5 | -2.50 | -1.00 | -2.50 | -3.00 | -1.50 | -2.00 |
| altered | -3.50 | 0.50 | -3.50 | -3.50 | -1.50 | -3.50 |
| harmonicMinor | -0.30 | -0.30 | -1.00 | 0.50 | 0.20 | -0.30 |
| locrianSharp6 | -2.50 | -1.50 | -2.50 | -2.00 | -1.50 | -2.00 |
| ionianSharp5 | -2.00 | -1.50 | -2.00 | -1.50 | -1.00 | -1.50 |
| dorianSharp4 | -2.00 | -0.50 | -2.00 | -2.50 | -1.00 | -1.50 |
| phrygianDominant | -0.80 | 0.20 | -1.50 | 0.50 | 0.00 | -0.80 |
| lydianSharp2 | -2.50 | -1.50 | -2.50 | -2.00 | -1.50 | -2.00 |
| alteredDomBB7 | -3.50 | -1.50 | -3.50 | -3.50 | -2.00 | -3.50 |

Sources: "Standard" is `modepriorpresets.h` lines 37-90; the others are `modepriorpresets.cpp` lines 41-170. "Out of the box" is what a user has before choosing anything.

## Every other constant

Named values in `src/composing/analysis/types/analysistypes.h`:

| Name in the code | Value | Line | The code's own remark |
|---|---|---|---|
| `noteWeightCap` | 3.0 | 606 | [empirical] |
| `bassMultiplier` | 2.0 | 610 | [theory-grounded ordering, empirical value] |
| `scaleScoreInBoth` | 1.00 | 619 | Note is in candidate scale AND key-sig scale [theory-grounded ordering] |
| `scaleScoreInCandidateOnly` | 0.25 | 620 | In candidate scale but not key-sig scale [empirical] |
| `scaleScoreInKeySigOnly` | -0.20 | 621 | In key-sig scale but not candidate (chromatic neighbour) [empirical] |
| `scaleScoreInNeither` | -0.05 | 622 | Outside both scales [empirical] |
| `tonicWeight` | 1.60 | 630 | Tonic note present [theory-grounded ordering, empirical value] |
| `thirdWeight` | 0.70 | 631 | Third (M3 for major, m3 for minor) [empirical] |
| `fifthWeight` | 0.50 | 632 | Perfect fifth [empirical] |
| `leadingToneWeight` | 0.40 | 633 | Leading tone (tonicPc + 11, used for both modes) [empirical] |
| `completeTriadBonus` | 2.50 | 635 | All three triad notes present simultaneously [empirical] |
| `missingTonicPenalty` | -2.50 | 636 | Tonic entirely absent [empirical] |
| `extraScaleFactor` | 0.10 | 638 | Per-unit weight of non-triad in-scale notes [empirical] |
| `extraScaleCap` | 5.0 | 639 | Cap on total extra-scale weight [empirical] |
| `characteristicPitchBoost` | 1.80 | 648 | Boost when characteristic pitch is present [empirical] |
| `characteristicPitchPenalty` | -0.60 | 649 | Penalty when characteristic pitch is absent [empirical] |
| `trueLeadingToneBoost` | 1.20 | 659 | Bonus when semitone-below-tonic is present [empirical] |
| `modePriorIonian` | 1.20 | 671 | [empirical — was tier1+0.2] |
| `modePriorDorian` | -0.50 | 672 | [empirical] |
| `modePriorPhrygian` | -1.50 | 673 | [empirical] |
| `modePriorLydian` | -1.50 | 674 | [empirical] |
| `modePriorMixolydian` | -0.50 | 675 | [empirical] |
| `modePriorAeolian` | 1.00 | 676 | [empirical — was tier1] |
| `modePriorLocrian` | -3.00 | 677 | [empirical] |
| `modePriorMelodicMinor` | -0.50 | 680 | [empirical] |
| `modePriorDorianB2` | -1.50 | 681 | [empirical] |
| `modePriorLydianAugmented` | -2.00 | 682 | [empirical] |
| `modePriorLydianDominant` | -1.00 | 683 | [empirical] |
| `modePriorMixolydianB6` | -1.50 | 684 | [empirical] |
| `modePriorAeolianB5` | -2.50 | 685 | [empirical] |
| `modePriorAltered` | -3.50 | 686 | [empirical] |
| `modePriorHarmonicMinor` | -0.30 | 689 | [empirical] |
| `modePriorLocrianSharp6` | -2.50 | 690 | [empirical] |
| `modePriorIonianSharp5` | -2.00 | 691 | [empirical] |
| `modePriorDorianSharp4` | -2.00 | 692 | [empirical] |
| `modePriorPhrygianDominant` | -0.80 | 693 | [empirical] |
| `modePriorLydianSharp2` | -2.50 | 694 | [empirical] |
| `modePriorAlteredDomBB7` | -3.50 | 695 | [empirical] |
| `tonalCenterTonicWeight` | 2.20 | 709 | [empirical] |
| `tonalCenterThirdWeight` | 1.00 | 710 | [empirical] |
| `tonalCenterFifthWeight` | 0.70 | 711 | [empirical] |
| `tonalCenterLeadingTone` | 0.50 | 712 | [empirical] |
| `tonalCenterTriadBonus` | 2.00 | 713 | [empirical] |
| `tonalCenterDeltaThreshold` | 0.25 | 714 | Min delta to choose winner outright [empirical] |
| `keySignatureDistancePenalty` | 0.60 | 723 | Per circle-of-fifths step of distance [empirical] |
| `disambiguationTriadBonus` | 4.50 | 733 | One side has complete triad + tonic [empirical] |
| `disambiguationTriadCost` | 1.50 | 734 | Applied to the other side [empirical] |
| `disambiguationTonicBonus` | 1.00 | 735 | Only-tonic-present (no complete triad) [empirical] |
| `declaredModePenalty` | 1.0 | 752 | Small declared-mode hint, outside-class candidates [empirical — Stage-5 fits] |
| `ignoreDeclaredMode` | false | 760 | Force mode-absent resolution (measurement floor) |
| `confidenceSigmoidMidpoint` | 2.0 | 777 | Gap at which confidence = 0.5 [empirical] |
| `confidenceSigmoidSteepness` | 1.5 | 778 | Rate of confidence rise [empirical] |
| `dynamicLookaheadConfidenceThreshold` | 0.60 | 789 | Stop expanding when confidence ≥ this [empirical] |
| `dynamicLookaheadStepBeats` | 2 | 790 | Beats added per expansion step [empirical] |
| `dynamicLookaheadMaxBeats` | 24 | 791 | Hard cap on lookahead [empirical] |
| `hysteresisMargin` | 2.0 | 801 | Score advantage required to switch modes when key sigs differ [empirical] |
| `relativeKeyHysteresisMargin` | 2.0 | 807 | Same-key-sig switch barrier [empirical, = hysteresisMargin by default] |
| `beatWeightDownbeat` | 1.0 | 816 | [empirical] |
| `beatWeightCompoundStressed` | 0.7 | 817 | [empirical] |
| `beatWeightSimpleStressed` | 0.7 | 818 | [empirical] |
| `beatWeightCompoundUnstressed` | 0.4 | 819 | [empirical] |
| `beatWeightSimpleUnstressed` | 0.4 | 820 | [empirical] |
| `beatWeightCompoundSubbeat` | 0.2 | 821 | [empirical] |
| `beatWeightSubbeat` | 0.2 | 822 | [empirical] |

All values here are **set by hand**. The comment in `modepriorpresets.cpp` says they "reflect empirical tuning on the 371-chorale validation corpus"; no measurement per mode is recorded, and chorales cannot show what is right for jazz. **The style balances, and every mode outside major and minor, are untested on music analyzed by humans.** Tests check only written-out scales and a few intentions (jazz Dorian and Mixolydian above Standard; Baroque harmonic minor above Standard).

## Why it was kept

The present analysis knows only major and minor. The plan adds Dorian and Mixolydian first, then Phrygian and Lydian (step 10). Which note tells each mode apart is music theory and can be used as it stands; the numbers are only a starting point.

Already saved before: R02-02 to R02-16, R02-23, R12-01, R12-08, R12-09, R12-19, R16-09, R05-24, R11-26, P03-78. New here: the code whole, and all six style columns in one table.

## The code

`src/composing/analysis/key/keymodeanalyzer.cpp` lines 32-516 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
namespace mu::composing::analysis {
namespace {

// ── Mode table ──────────────────────────────────────────────────────────────

struct ModeDef {
    const char* name;
    std::array<int, 7> intervals;  ///< Semitones from tonic for each scale degree
};

/// Full 21-mode table.  Index must match KeySigMode enum ordinal.
constexpr std::array<ModeDef, 21> MODES = {{
    // Diatonic (0–6)
    { "Ionian",              { 0, 2, 4, 5, 7, 9, 11 } },
    { "Dorian",              { 0, 2, 3, 5, 7, 9, 10 } },
    { "Phrygian",            { 0, 1, 3, 5, 7, 8, 10 } },
    { "Lydian",              { 0, 2, 4, 6, 7, 9, 11 } },
    { "Mixolydian",          { 0, 2, 4, 5, 7, 9, 10 } },
    { "Aeolian",             { 0, 2, 3, 5, 7, 8, 10 } },
    { "Locrian",             { 0, 1, 3, 5, 6, 8, 10 } },
    // Melodic minor family (7–13)
    { "Melodic Minor",       { 0, 2, 3, 5, 7, 9, 11 } },
    { "Dorian b2",           { 0, 1, 3, 5, 7, 9, 10 } },
    { "Lydian Augmented",    { 0, 2, 4, 6, 8, 9, 11 } },
    { "Lydian Dominant",     { 0, 2, 4, 6, 7, 9, 10 } },
    { "Mixolydian b6",       { 0, 2, 4, 5, 7, 8, 10 } },
    { "Aeolian b5",          { 0, 2, 3, 5, 6, 8, 10 } },
    { "Altered",             { 0, 1, 3, 4, 6, 8, 10 } },
    // Harmonic minor family (14–20)
    { "Harmonic Minor",      { 0, 2, 3, 5, 7, 8, 11 } },
    { "Locrian #6",          { 0, 1, 3, 5, 6, 9, 10 } },
    { "Ionian #5",           { 0, 2, 4, 5, 8, 9, 11 } },
    { "Dorian #4",           { 0, 2, 3, 6, 7, 9, 10 } },
    { "Phrygian Dominant",   { 0, 1, 4, 5, 7, 8, 10 } },
    { "Lydian #2",           { 0, 3, 4, 6, 7, 9, 11 } },
    { "Altered Dom bb7",     { 0, 1, 3, 4, 6, 8,  9 } },
}};

/// All 21 modes are active.
constexpr std::array<size_t, 21> ACTIVE_MODE_INDICES = {
    0, 1, 2, 3, 4, 5, 6,      // diatonic
    7, 8, 9, 10, 11, 12, 13,  // melodic minor
    14, 15, 16, 17, 18, 19, 20 // harmonic minor
};

// ── Characteristic pitch conditions ─────────────────────────────────────────
//
// For each mode, one or two intervals that most distinguish it from similar
// modes.  When requireBoth is true, BOTH intervals must be present for the
// characteristic boost; otherwise only the primary (interval1) is checked.
// interval2 == -1 means single-interval condition.

struct CharacteristicCondition {
    int interval1;    ///< Primary distinguishing interval from tonic
    int interval2;    ///< Secondary interval (-1 = single condition)
    bool requireBoth; ///< When true, both must be present for boost
};

/// Indexed by mode index (same as KeySigMode enum ordinal).
constexpr std::array<CharacteristicCondition, 21> CHARACTERISTIC = {{
    // Diatonic (0–6)
    { 11, -1, false },  // Ionian:      maj7 — distinguishes from Mixolydian
    {  9, -1, false },  // Dorian:      maj6 — distinguishes from Aeolian
    {  1, -1, false },  // Phrygian:    min2 — distinguishes from Aeolian
    {  6, -1, false },  // Lydian:      aug4 — distinguishes from Ionian
    { 10, -1, false },  // Mixolydian:  min7 — distinguishes from Ionian
    {  8, -1, false },  // Aeolian:     min6 — distinguishes from Dorian
    {  6, -1, false },  // Locrian:     dim5 — distinguishes from Phrygian
    // Melodic minor family (7–13)
    { 11,  9, true  },  // MelodicMinor:     maj7 AND maj6 (vs HarmonicMinor which has min6)
    {  1, -1, false },  // DorianB2:         min2 — distinguishes from Phrygian
    {  8,  6, true  },  // LydianAugmented:  aug5 AND aug4 (vs IonianSharp5 which has P4)
    {  6, 10, true  },  // LydianDominant:   aug4 AND min7 — unambiguous combination
    {  8,  4, true  },  // MixolydianB6:     min6 AND maj3 (distinguishes from Aeolian)
    {  6,  2, true  },  // AeolianB5:        dim5 AND maj2 (Locrian has min2, not maj2)
    {  1, 10, true  },  // Altered:          min2 AND min7 (vs AlteredDomBB7 which has dim7=9)
    // Harmonic minor family (14–20)
    { 11,  8, true  },  // HarmonicMinor:    maj7 AND min6 — unique combination
    {  9, -1, false },  // LocrianSharp6:    maj6 alongside Locrian context
    {  8, -1, false },  // IonianSharp5:     aug5 (Lydian Augmented also has aug5+aug4)
    {  6,  3, true  },  // DorianSharp4:     aug4 AND min3 (vs LydianDominant which has maj3)
    {  4,  1, true  },  // PhrygianDominant: maj3 AND min2 — no diatonic mode has both
    {  3,  6, true  },  // LydianSharp2:     aug2 AND aug4
    {  1,  9, true  },  // AlteredDomBB7:    min2 AND dim7=9 (vs Altered which has min7=10)
}};

} // anonymous namespace

// ── Key-signature helpers ────────────────────────────────────────────────────

/// Maps a modal tonic pitch class to the equivalent Ionian tonic that shares
/// the same key signature.  The offsets shift each mode's tonic onto the Ionian
/// tonic of the corresponding parallel key signature.
int ionianTonicPcForMode(int tonicPc, size_t modeIndex)
{
    // Offset to add to mode's tonic to recover the Ionian tonic of the parent key.
    // For non-diatonic modes, the parent key is the diatonic key with the same
    // approximate key signature (e.g. MelodicMinor → same parent as Dorian).
    constexpr std::array<int, 21> IONIAN_OFFSETS = {
        // Diatonic (0–6)
         0,  // Ionian
        -2,  // Dorian
        -4,  // Phrygian
        -5,  // Lydian
        -7,  // Mixolydian
         3,  // Aeolian   (+3 = -9 mod 12)
         1,  // Locrian   (+1 = -11 mod 12)
        // Melodic minor family (7–13)
        -2,  // MelodicMinor  ~ Dorian
        -4,  // DorianB2      ~ Phrygian
        -5,  // LydianAug     ~ Lydian
        -7,  // LydianDom     ~ Mixolydian
         3,  // MixolydianB6  ~ Aeolian
         1,  // AeolianB5     ~ Locrian
        -1,  // Altered       (tonic is 1 semitone below parent Ionian)
        // Harmonic minor family (14–20)
         3,  // HarmonicMinor  ~ Aeolian
         1,  // LocrianSharp6  ~ Locrian
         0,  // IonianSharp5   ~ Ionian
        -2,  // DorianSharp4   ~ Dorian
        -4,  // PhrygianDom    ~ Phrygian
        -5,  // LydianSharp2   ~ Lydian
        -8,  // AlteredDomBB7  (tonic is 8 semitones below parent Ionian = aug5 above)
    };
    if (modeIndex >= IONIAN_OFFSETS.size()) {
        return tonicPc;
    }
    const int pc = tonicPc + IONIAN_OFFSETS[modeIndex];
    return (pc % 12 + 12) % 12;
}

namespace {

/// Returns the one or two possible key-signature fifths values for an Ionian tonic
/// pitch class.  Enharmonic equivalents (e.g. C#/Db) have two entries; unambiguous
/// tonics have the same value repeated for uniform handling in the caller.
std::array<int, 2> possibleIonianFifthsForPc(int ionianPc)
{
    switch (ionianPc) {
    case 0:  return {  0,  0 };  // C
    case 1:  return {  7, -5 };  // C# / Db
    case 2:  return {  2,  2 };  // D
    case 3:  return { -3, -3 };  // Eb
    case 4:  return {  4,  4 };  // E
    case 5:  return { -1, -1 };  // F
    case 6:  return {  6, -6 };  // F# / Gb
    case 7:  return {  1,  1 };  // G
    case 8:  return { -4, -4 };  // Ab
    case 9:  return {  3,  3 };  // A
    case 10: return { -2, -2 };  // Bb
    case 11: return {  5, -7 };  // B / Cb
    default: return {  0,  0 };
    }
}

/// Resolve a (tonicPc, modeIndex) pair to the keySignatureFifths value closest
/// to the reference key signature.
int resolveToFifths(int tonicPc, size_t modeIndex, int referenceKeySignatureFifths)
{
    const int ionianPc = ionianTonicPcForMode(tonicPc, modeIndex);
    const std::array<int, 2> opts = possibleIonianFifthsForPc(ionianPc);
    return (std::abs(opts[0] - referenceKeySignatureFifths)
            <= std::abs(opts[1] - referenceKeySignatureFifths))
           ? opts[0] : opts[1];
}

// ── Per-candidate evaluation data ────────────────────────────────────────────

/// Raw evidence for the triad tones and leading tone of a specific tonic/mode.
struct TriadEvidence {
    double tonicWeight       = 0.0;
    double thirdWeight       = 0.0;
    double fifthWeight       = 0.0;
    double leadingToneWeight = 0.0;
    bool hasCompleteTriad    = false;
};

/// All score components for one (tonicPc, modeSlot) candidate, preserved for
/// the post-hoc disambiguation and result-building passes.
struct CandidateEvaluation {
    double score          = -std::numeric_limits<double>::infinity();
    size_t modeIndex      = 0;
    TriadEvidence evidence;
    double scaleScore     = 0.0;
    double triadScore     = 0.0;
    double extraToneScore = 0.0;
    double keySignatureScore = 0.0;
};

// ── Per-candidate scoring helpers ────────────────────────────────────────────
//
// Each function computes one orthogonal score component.  They are called in
// sequence for every (tonicPc, modeSlot) combination.

/// Returns the combined note weight for a single pitch, applying the bass
/// multiplier and the overall weight cap.
double noteWeight(const KeyModeAnalyzer::PitchContext& p,
                  const KeyModeAnalyzerPreferences& prefs)
{
    return std::min(p.durationWeight * p.beatWeight, prefs.noteWeightCap)
           * (p.isBass ? prefs.bassMultiplier : 1.0);
}

/// Scale-membership score: positive for notes inside the candidate scale,
/// negative for chromatic notes.  Notes inside both the candidate scale and
/// the notated key-signature scale score highest (they are doubly confirmed).
double scoreScaleMembership(int tonicPc, const ModeDef& mode,
                             const std::array<bool, 12>& inKeySignatureScale,
                             const std::vector<KeyModeAnalyzer::PitchContext>& pitches,
                             const KeyModeAnalyzerPreferences& prefs)
{
    std::array<bool, 12> inScale {};
    for (int interval : mode.intervals) {
        inScale[static_cast<size_t>((tonicPc + interval) % 12)] = true;
    }

    double score = 0.0;
    for (const KeyModeAnalyzer::PitchContext& p : pitches) {
        const int pc = normalizePc(p.pitch);
        const double w = noteWeight(p, prefs);
        const bool inC  = inScale[static_cast<size_t>(pc)];
        const bool inKS = inKeySignatureScale[static_cast<size_t>(pc)];

        if      (inC && inKS)   { score += w * prefs.scaleScoreInBoth; }
        else if (inC && !inKS)  { score += w * prefs.scaleScoreInCandidateOnly; }
        else if (!inC && inKS)  { score += w * prefs.scaleScoreInKeySigOnly; }
        else                    { score += w * prefs.scaleScoreInNeither; }
    }
    return score;
}

/// Tonal-centre score: weighted evidence from tonic, third, fifth, leading tone,
/// and the complete-triad bonus.  Also builds the TriadEvidence for later use.
double scoreTriadEvidence(int tonicPc, size_t modeIndex,
                          const std::vector<KeyModeAnalyzer::PitchContext>& pitches,
                          const KeyModeAnalyzerPreferences& prefs,
                          TriadEvidence& evidenceOut)
{
    const int tonic       = tonicPc;
    const int third       = (tonicPc + MODES[modeIndex].intervals[2]) % 12;  // 3rd degree from mode table
    const int fifth       = (tonicPc + MODES[modeIndex].intervals[4]) % 12;  // 5th degree from mode table
    const int leadingTone = (tonicPc + MODES[modeIndex].intervals[6]) % 12;  // 7th degree from mode table

    double extraScaleWeight = 0.0;
    std::array<bool, 12> inScale {};
    for (int interval : MODES[modeIndex].intervals) {
        inScale[static_cast<size_t>((tonicPc + interval) % 12)] = true;
    }

    for (const KeyModeAnalyzer::PitchContext& p : pitches) {
        const int pc = normalizePc(p.pitch);
        const double w = noteWeight(p, prefs);
        if      (pc == tonic)       { evidenceOut.tonicWeight       += w; }
        else if (pc == third)       { evidenceOut.thirdWeight       += w; }
        else if (pc == fifth)       { evidenceOut.fifthWeight       += w; }
        else if (pc == leadingTone) { evidenceOut.leadingToneWeight += w; }
        else if (inScale[static_cast<size_t>(pc)]) { extraScaleWeight += w; }
    }

    const bool hasTonic = evidenceOut.tonicWeight > 0.1;
    const bool hasThird = evidenceOut.thirdWeight > 0.1;
    const bool hasFifth = evidenceOut.fifthWeight > 0.1;
    evidenceOut.hasCompleteTriad = hasTonic && hasThird && hasFifth;

    double score = 0.0;
    score += prefs.tonicWeight       * std::min(evidenceOut.tonicWeight,       prefs.noteWeightCap);
    score += prefs.thirdWeight       * std::min(evidenceOut.thirdWeight,        prefs.noteWeightCap);
    score += prefs.fifthWeight       * std::min(evidenceOut.fifthWeight,        prefs.noteWeightCap);
    score += prefs.leadingToneWeight * std::min(evidenceOut.leadingToneWeight,  prefs.noteWeightCap);

    if (evidenceOut.hasCompleteTriad) {
        score += prefs.completeTriadBonus;
    } else if (!hasTonic) {
        score += prefs.missingTonicPenalty;
    }

    // Contribution of non-triad scale-member notes (diminishing returns).
    score += prefs.extraScaleFactor
             * std::min(extraScaleWeight, prefs.extraScaleCap);

    return score;
}

/// Characteristic pitch score: boost when the mode's distinguishing pitch(es)
/// are present, penalty when absent.
///
/// For compound conditions (requireBoth == true), BOTH intervals must be
/// present for the boost; if only the primary is present, a half-boost is
/// applied (partial evidence); if neither is present, the full penalty applies.
double scoreCharacteristicPitch(int tonicPc, size_t modeIndex,
                                const std::vector<KeyModeAnalyzer::PitchContext>& pitches,
                                const KeyModeAnalyzerPreferences& prefs)
{
    const CharacteristicCondition& cond = CHARACTERISTIC[modeIndex];

    const int pc1 = (tonicPc + cond.interval1) % 12;
    const int pc2 = (cond.interval2 >= 0) ? (tonicPc + cond.interval2) % 12 : -1;

    double weight1 = 0.0;
    double weight2 = 0.0;
    for (const KeyModeAnalyzer::PitchContext& p : pitches) {
        const int pc = normalizePc(p.pitch);
        const double w = noteWeight(p, prefs);
        if (pc == pc1) { weight1 += w; }
        if (pc2 >= 0 && pc == pc2) { weight2 += w; }
    }

    const bool has1 = weight1 > 0.1;
    const bool has2 = (pc2 < 0) || (weight2 > 0.1);  // true when no secondary condition

    if (cond.interval2 < 0) {
        // Single-interval condition: original behaviour.
        return has1 ? prefs.characteristicPitchBoost : prefs.characteristicPitchPenalty;
    }

    if (cond.requireBoth) {
        if (has1 && has2) { return prefs.characteristicPitchBoost; }
        if (has1)         { return prefs.characteristicPitchBoost * 0.5; }
        return prefs.characteristicPitchPenalty;
    }

    // requireBoth == false with a secondary: just check the primary.
    return has1 ? prefs.characteristicPitchBoost : prefs.characteristicPitchPenalty;
}

/// True leading-tone score: the presence of a note a semitone below the
/// candidate's tonic is the strongest tonal gravity signal in Western music.
/// Unlike the mode-specific 7th degree (which is a whole step for Dorian,
/// Phrygian, Mixolydian, Aeolian), this always checks (tonicPc + 11) % 12.
/// A chromatic leading tone (e.g. G# in A natural minor) still indicates
/// that pitch class as tonic — it's the harmonic minor raised 7th.
double scoreTrueLeadingTone(int tonicPc,
                            const std::vector<KeyModeAnalyzer::PitchContext>& pitches,
                            const KeyModeAnalyzerPreferences& prefs)
{
    const int ltPc = (tonicPc + 11) % 12;
    double ltWeight = 0.0;
    for (const KeyModeAnalyzer::PitchContext& p : pitches) {
        if (normalizePc(p.pitch) == ltPc) {
            ltWeight += noteWeight(p, prefs);
        }
    }
    return (ltWeight > 0.1) ? prefs.trueLeadingToneBoost : 0.0;
}

/// Mode prior: additive bias reflecting real-world mode frequency.
double scoreModePrior(size_t modeIndex, const KeyModeAnalyzerPreferences& prefs)
{
    switch (modeIndex) {
    // Diatonic
    case  0: return prefs.modePriorIonian;
    case  1: return prefs.modePriorDorian;
    case  2: return prefs.modePriorPhrygian;
    case  3: return prefs.modePriorLydian;
    case  4: return prefs.modePriorMixolydian;
    case  5: return prefs.modePriorAeolian;
    case  6: return prefs.modePriorLocrian;
    // Melodic minor family
    case  7: return prefs.modePriorMelodicMinor;
    case  8: return prefs.modePriorDorianB2;
    case  9: return prefs.modePriorLydianAugmented;
    case 10: return prefs.modePriorLydianDominant;
    case 11: return prefs.modePriorMixolydianB6;
    case 12: return prefs.modePriorAeolianB5;
    case 13: return prefs.modePriorAltered;
    // Harmonic minor family
    case 14: return prefs.modePriorHarmonicMinor;
    case 15: return prefs.modePriorLocrianSharp6;
    case 16: return prefs.modePriorIonianSharp5;
    case 17: return prefs.modePriorDorianSharp4;
    case 18: return prefs.modePriorPhrygianDominant;
    case 19: return prefs.modePriorLydianSharp2;
    case 20: return prefs.modePriorAlteredDomBB7;
    default: return 0.0;
    }
}

/// Key-signature proximity penalty: penalises candidates far from the notated
/// key signature (in circle-of-fifths distance).
double scoreKeySignatureProximity(int tonicPc, size_t modeIndex,
                                  int keySignatureFifths,
                                  const KeyModeAnalyzerPreferences& prefs)
{
    const int ionianPc = ionianTonicPcForMode(tonicPc, modeIndex);
    const std::array<int, 2> opts = possibleIonianFifthsForPc(ionianPc);
    const int distance = std::min(std::abs(opts[0] - keySignatureFifths),
                                  std::abs(opts[1] - keySignatureFifths));
    return -prefs.keySignatureDistancePenalty * static_cast<double>(distance);
}

// ── Tonal-centre score for relative-pair comparison ──────────────────────────
//
// The key-signature path uses a focussed tonal-centre formula (independent of the
// main triad-score weights) to compare the relative major/minor pair.
// Having a separate formula allows the two scoring concerns — overall candidate
// scoring and the final relative-pair decision — to be tuned independently.

double tonalCenterScore(const CandidateEvaluation& eval,
                        const KeyModeAnalyzerPreferences& prefs)
{
    double s = 0.0;
    s += prefs.tonalCenterTonicWeight  * std::min(eval.evidence.tonicWeight,       prefs.noteWeightCap);
    s += prefs.tonalCenterThirdWeight  * std::min(eval.evidence.thirdWeight,        prefs.noteWeightCap);
    s += prefs.tonalCenterFifthWeight  * std::min(eval.evidence.fifthWeight,        prefs.noteWeightCap);
    s += prefs.tonalCenterLeadingTone  * std::min(eval.evidence.leadingToneWeight,  prefs.noteWeightCap);
    if (eval.evidence.hasCompleteTriad) {
        s += prefs.tonalCenterTriadBonus;
    }
    return s;
}

// ── Pairwise post-hoc disambiguation ─────────────────────────────────────────
//
// After the main scoring loop, pairs of modes sharing a key signature are
// explicitly disambiguated using tonic-presence and complete-triad evidence.
// This generalizes the former relative-major/minor disambiguation to all 7 modes.
//
// For each ordered pair (A, B) of modes sharing a key signature:
//   - If A has a complete triad + tonic and B has no tonic:
//     A gets a boost, B gets a penalty.
//   - If A has tonic presence and B does not (no complete triad):
//     A gets a smaller boost.

void applyPairwiseDisambiguation(
    CandidateEvaluation& evalA,
    CandidateEvaluation& evalB,
    const KeyModeAnalyzerPreferences& prefs)
{
    const bool aHasTonic = evalA.evidence.tonicWeight > 0.1;
    const bool bHasTonic = evalB.evidence.tonicWeight > 0.1;

    if (evalA.evidence.hasCompleteTriad && aHasTonic && !bHasTonic) {
        evalA.score += prefs.disambiguationTriadBonus;
        evalB.score -= prefs.disambiguationTriadCost;
    }
    if (evalB.evidence.hasCompleteTriad && bHasTonic && !aHasTonic) {
        evalB.score += prefs.disambiguationTriadBonus;
        evalA.score -= prefs.disambiguationTriadCost;
    }
    // When both candidates have their tonic but only one has a complete triad,
    // still prefer the side with the complete triad.  This handles the common
    // relative-major/minor opening chord (e.g. Em/G = E-G-B): both keys have
    // tonic presence (G and E are both in the chord) but only E minor has a
    // complete triad (E-G-B) while G major is missing its fifth (D).
    if (evalA.evidence.hasCompleteTriad && aHasTonic && bHasTonic && !evalB.evidence.hasCompleteTriad) {
        evalA.score += prefs.disambiguationTriadBonus;
    }
    if (evalB.evidence.hasCompleteTriad && bHasTonic && aHasTonic && !evalA.evidence.hasCompleteTriad) {
        evalB.score += prefs.disambiguationTriadBonus;
    }
    if (aHasTonic && !bHasTonic) {
        evalA.score += prefs.disambiguationTonicBonus;
    }
    if (bHasTonic && !aHasTonic) {
        evalB.score += prefs.disambiguationTonicBonus;
    }
}

/// Returns true if @p candidate is compatible with @p declared.
///
/// The engraving KeySigMode has two levels of specificity:
///   - Ionian / Aeolian used as class-level declarations ("major" / "minor"):
///     any mode in the same class is compatible.
///   - Any other specific mode: only an exact match is compatible.
///
/// Rationale: key signatures in common practice are declared as "major" or
/// "minor", which constrains the class but leaves the specific mode (Dorian,
/// Phrygian, Aeolian, …) to pitch analysis.  Explicit modal declarations
/// (e.g. Dorian) mean exactly that mode.
bool modeIsCompatibleWithDeclared(KeySigMode candidate, KeySigMode declared)
{
    if (declared == KeySigMode::Ionian) {
        // Class-level "major" declaration: accept any major-class mode
        return keyModeIsMajor(candidate);
    }
    if (declared == KeySigMode::Aeolian) {
        // Class-level "minor" declaration: accept any minor-class mode
        return !keyModeIsMajor(candidate);
    }
    // Specific mode declared: require exact match
    return candidate == declared;
}

} // anonymous namespace

```

`src/composing/analysis/key/keymodeanalyzer.cpp` lines 542-778 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
std::vector<KeyModeAnalysisResult> KeyModeAnalyzer::analyzeKeyMode(
    const std::vector<PitchContext>& pitches,
    int keySignatureFifths,
    const KeyModeAnalyzerPreferences& prefs,
    std::optional<KeySigMode> declaredMode,
    std::vector<KeyCandidateScore>* dumpOut)
{
    if (dumpOut) {
        dumpOut->clear();
    }
    if (pitches.empty()) {
        return {};
    }

    // Build the scale-membership bitmap for the notated key signature (Ionian).
    std::array<bool, 12> inKeySignatureScale {};
    {
        const int keySigTonicPc = ionianTonicPcFromFifths(keySignatureFifths);
        for (int interval : MODES[static_cast<size_t>(KeySigMode::Ionian)].intervals) {
            inKeySignatureScale[static_cast<size_t>((keySigTonicPc + interval) % 12)] = true;
        }
    }

    // Evaluate every (tonicPc, modeSlot) combination.
    //
    // The evaluations are stored in a flat vector rather than a [12][2] array so
    // that extending ACTIVE_MODE_INDICES to more modes does not require any
    // structural changes here.
    const size_t numModeSlots = ACTIVE_MODE_INDICES.size();
    std::vector<CandidateEvaluation> evaluations(12 * numModeSlots);

    for (int tonicPc = 0; tonicPc < 12; ++tonicPc) {
        // Tonic-level scores (independent of mode — compute once per tonic).
        const double ltScore     = scoreTrueLeadingTone(tonicPc, pitches, prefs);

        for (size_t modeSlot = 0; modeSlot < numModeSlots; ++modeSlot) {
            const size_t modeIndex = ACTIVE_MODE_INDICES[modeSlot];
            CandidateEvaluation& eval = evaluations[static_cast<size_t>(tonicPc) * numModeSlots + modeSlot];
            eval.modeIndex = modeIndex;

            eval.scaleScore      = scoreScaleMembership(tonicPc, MODES[modeIndex],
                                                        inKeySignatureScale, pitches, prefs);
            eval.triadScore      = scoreTriadEvidence(tonicPc, modeIndex, pitches, prefs,
                                                      eval.evidence);
            eval.keySignatureScore = scoreKeySignatureProximity(tonicPc, modeIndex,
                                                                keySignatureFifths, prefs);
            eval.extraToneScore  = 0.0;  // folded into triadScore via scoreTriadEvidence
            const double charScore  = scoreCharacteristicPitch(tonicPc, modeIndex, pitches, prefs);
            const double priorScore = scoreModePrior(modeIndex, prefs);
            eval.score           = eval.scaleScore + eval.triadScore + eval.keySignatureScore
                                 + charScore + ltScore + priorScore;

            // Declared-mode hint (Stage 4b-i): modes outside the declared class
            // receive a SMALL penalty (prefs.declaredModePenalty, 1.0 by default)
            // — a tiebreaker, not a wall. Applied only when a declared mode is
            // supplied; mode-absent (--ignore-declared-mode) it is dropped.
            if (declaredMode.has_value()) {
                const KeySigMode candidate = keyModeFromIndex(modeIndex);
                if (!modeIsCompatibleWithDeclared(candidate, *declaredMode)) {
                    eval.score -= prefs.declaredModePenalty;
                }
            }
        }
    }

    // Apply post-hoc disambiguation to the top-2 scoring modes sharing the
    // key signature.  Extending disambiguation to all 21 pairs inflates absolute
    // scores disproportionately (every additional tonic-bearing mode reduces the
    // winner's accumulated bonus, making scores unstable).  Restricting to the
    // top-2 keeps the disambiguation focused on the decision boundary that
    // actually matters.
    if (keySignatureFifths >= -7 && keySignatureFifths <= 7) {
        const int matchingIonianPc = ionianTonicPcFromFifths(keySignatureFifths);

        // Find top-2 modes by raw score (before disambiguation).
        struct ModeEntry { int tonicPc; size_t modeSlot; double score; };
        std::array<ModeEntry, 21> entries;
        for (size_t slot = 0; slot < numModeSlots; ++slot) {
            const size_t mIdx = ACTIVE_MODE_INDICES[slot];
            const int tpc = (matchingIonianPc + keyModeTonicOffset(keyModeFromIndex(mIdx))) % 12;
            const double s = evaluations[static_cast<size_t>(tpc) * numModeSlots + slot].score;
            entries[slot] = { tpc, slot, s };
        }
        std::sort(entries.begin(), entries.end(),
                  [](const ModeEntry& a, const ModeEntry& b) { return a.score > b.score; });

        CandidateEvaluation& evalA = evaluations[
            static_cast<size_t>(entries[0].tonicPc) * numModeSlots + entries[0].modeSlot];
        CandidateEvaluation& evalB = evaluations[
            static_cast<size_t>(entries[1].tonicPc) * numModeSlots + entries[1].modeSlot];
        applyPairwiseDisambiguation(evalA, evalB, prefs);
    }

    // Select the best candidate.
    //
    // When the key signature is within the valid range [-7, 7], compare all modes
    // that share that key signature using the focussed tonal-centre formula, then
    // pick the one with the best combined score.  Out-of-range key signatures fall
    // back to the global highest-scoring candidate.
    int bestTonicPc    = 0;
    size_t bestModeSlot = 0;
    double bestScore   = -std::numeric_limits<double>::infinity();

    if (keySignatureFifths >= -7 && keySignatureFifths <= 7) {
        const int keySigIonianTonicPc = ionianTonicPcFromFifths(keySignatureFifths);

        struct FamilyWinner {
            int tonicPc = 0;
            size_t modeSlot = 0;
            size_t modeIndex = 0;
            double rawScore = -std::numeric_limits<double>::infinity();
            double centerScore = -std::numeric_limits<double>::infinity();
        };

        std::optional<FamilyWinner> bestByCenter;
        std::optional<FamilyWinner> bestByRaw;

        // Compare all modes sharing this key signature via tonal-centre score,
        // but do not let tonal-centre disambiguation overturn a materially
        // stronger raw winner. This keeps close modal ties stable while avoiding
        // near-zero-confidence selections that lose badly on the underlying score.
        for (size_t modeSlot = 0; modeSlot < numModeSlots; ++modeSlot) {
            const size_t modeIndex = ACTIVE_MODE_INDICES[modeSlot];
            const int tonicPc = (keySigIonianTonicPc + keyModeTonicOffset(keyModeFromIndex(modeIndex))) % 12;
            const CandidateEvaluation& eval = evaluations[static_cast<size_t>(tonicPc) * numModeSlots + modeSlot];
            const double center = tonalCenterScore(eval, prefs);

            if (!bestByCenter.has_value()
                || center > bestByCenter->centerScore + prefs.tonalCenterDeltaThreshold
                || (std::abs(center - bestByCenter->centerScore) <= prefs.tonalCenterDeltaThreshold
                    && eval.score > bestByCenter->rawScore)) {
                bestByCenter = FamilyWinner{ tonicPc, modeSlot, modeIndex, eval.score, center };
            }

            if (!bestByRaw.has_value() || eval.score > bestByRaw->rawScore) {
                bestByRaw = FamilyWinner{ tonicPc, modeSlot, modeIndex, eval.score, center };
            }
        }

        const bool diatonicTieBreak = bestByCenter.has_value()
                                      && bestByRaw.has_value()
                                      && bestByCenter->modeIndex < 7
                                      && bestByRaw->modeIndex < 7;
        const bool allowTonalCenterOverride = bestByCenter.has_value()
                                              && bestByRaw.has_value()
                                              && (!diatonicTieBreak
                                                  || (bestByCenter->rawScore + prefs.tonalCenterDeltaThreshold
                                                      >= bestByRaw->rawScore));
        const FamilyWinner& chosen = allowTonalCenterOverride ? *bestByCenter : *bestByRaw;
        bestScore = chosen.rawScore;
        bestTonicPc = chosen.tonicPc;
        bestModeSlot = chosen.modeSlot;
    } else {
        // Out-of-range key signature: use the global highest-scoring candidate.
        for (int tonicPc = 0; tonicPc < 12; ++tonicPc) {
            for (size_t modeSlot = 0; modeSlot < numModeSlots; ++modeSlot) {
                const CandidateEvaluation& eval = evaluations[static_cast<size_t>(tonicPc) * numModeSlots + modeSlot];
                if (eval.score > bestScore) {
                    bestScore    = eval.score;
                    bestTonicPc  = tonicPc;
                    bestModeSlot = modeSlot;
                }
            }
        }
    }

    // Build the result list (up to 3), placing the key-signature winner first.
    struct RawCandidate {
        double score;
        int tonicPc;
        size_t modeSlot;
    };

    std::vector<RawCandidate> allCandidates;
    allCandidates.reserve(12 * numModeSlots);
    for (int tonicPc = 0; tonicPc < 12; ++tonicPc) {
        for (size_t modeSlot = 0; modeSlot < numModeSlots; ++modeSlot) {
            allCandidates.push_back({
                evaluations[static_cast<size_t>(tonicPc) * numModeSlots + modeSlot].score,
                tonicPc, modeSlot });
        }
    }
    std::sort(allCandidates.begin(), allCandidates.end(),
              [](const RawCandidate& a, const RawCandidate& b) { return a.score > b.score; });

    std::vector<KeyModeAnalysisResult> results;
    results.reserve(3);

    const size_t bestModeIndex = ACTIVE_MODE_INDICES[bestModeSlot];
    KeyModeAnalysisResult best;
    best.keySignatureFifths = resolveToFifths(bestTonicPc, bestModeIndex, keySignatureFifths);
    best.mode    = keyModeFromIndex(bestModeIndex);
    best.tonicPc = bestTonicPc;
    best.score   = bestScore;
    results.push_back(best);

    for (const RawCandidate& c : allCandidates) {
        if (results.size() >= 3) {
            break;
        }
        const size_t modeIndex = ACTIVE_MODE_INDICES[c.modeSlot];
        const int fifths = resolveToFifths(c.tonicPc, modeIndex, keySignatureFifths);
        const KeySigMode mode = keyModeFromIndex(modeIndex);
        if (fifths == best.keySignatureFifths && mode == best.mode) {
            continue;  // already added as the winner
        }
        KeyModeAnalysisResult r;
        r.keySignatureFifths = fifths;
        r.mode    = mode;
        r.tonicPc = c.tonicPc;
        r.score   = c.score;
        results.push_back(r);
    }

    // ── Compute normalized confidence ────────────────────────────────────
    //
    // Maps the score gap between top-1 and top-2 through a sigmoid to produce
    // a 0.0–1.0 value.  A large gap means the winner is clearly dominant; a
    // small gap means the result is ambiguous.  When only one candidate exists,
    // confidence is based on the winner's score vs. zero.
    if (!results.empty()) {
        const double winnerScore = results.front().score;
        const double runnerUpScore = (results.size() >= 2) ? results[1].score : 0.0;
        const double gap = winnerScore - runnerUpScore;
        const double confidence = normalizedConfidenceSigmoid(
            gap, prefs.confidenceSigmoidSteepness, prefs.confidenceSigmoidMidpoint);
        for (size_t i = 0; i < results.size(); ++i) {
            // Winner gets the computed confidence; runners-up get proportionally less
            if (i == 0) {
                results[i].normalizedConfidence = confidence;
            } else {
                const double iGap = results[i].score - ((i + 1 < results.size()) ? results[i + 1].score : 0.0);
                results[i].normalizedConfidence = normalizedConfidenceSigmoid(
                    iGap, prefs.confidenceSigmoidSteepness, prefs.confidenceSigmoidMidpoint);
            }
        }
    }
```

`src/composing/analysis/key/keymodeanalyzer.cpp` lines 836-844 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// ── Scale interval accessor ──────────────────────────────────────────────────

const std::array<int, 7>& keyModeScaleIntervals(KeySigMode mode)
{
    const size_t modeIdx = keyModeIndex(mode);
    return MODES[modeIdx < MODES.size() ? modeIdx : 0].intervals;
}

} // namespace mu::composing::analysis
```

`src/composing/analysis/types/analysistypes.h` lines 594-822 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// ── KeyModeAnalyzerPreferences (relocated from key/keymodeanalyzer.h) ────────

/// Tunable scoring weights for KeyModeAnalyzer.
///
/// All values are compile-time defaults.  Replace each initialiser with a lookup
/// from the settings store once user-preferences infrastructure is available.
struct KeyModeAnalyzerPreferences {

    // ── Evidence weight caps ─────────────────────────────────────────────────

    /// Maximum combined weight contributed by a single pitch.
    /// Prevents one very long note from dominating the analysis.
    double noteWeightCap = 3.0;          // [empirical]

    /// Multiplier applied when a note is the lowest-sounding pitch (bass).
    /// The bass voice carries disproportionate harmonic information.
    double bassMultiplier = 2.0;         // [theory-grounded ordering, empirical value]

    // ── Scale membership scoring ─────────────────────────────────────────────
    //
    // Each note is classified against two scales: the candidate key scale and
    // the notated key-signature scale.  The combination produces four cases;
    // in-scale/in-signature earns the most, out-of-both earns the least.
    // Ordering is theory-grounded; values are empirical.

    double scaleScoreInBoth    =  1.00;  ///< Note is in candidate scale AND key-sig scale [theory-grounded ordering]
    double scaleScoreInCandidateOnly = 0.25;  ///< In candidate scale but not key-sig scale [empirical]
    double scaleScoreInKeySigOnly    = -0.20; ///< In key-sig scale but not candidate (chromatic neighbour) [empirical]
    double scaleScoreInNeither       = -0.05; ///< Outside both scales [empirical]

    // ── Tonal centre scoring ─────────────────────────────────────────────────
    //
    // Weights for tonic, third, fifth, and leading-tone evidence.
    // The ordering (tonic > third > fifth > leading tone) is theory-grounded.
    // Within each weight, the absolute value is empirically tuned.

    double tonicWeight       = 1.60;  ///< Tonic note present [theory-grounded ordering, empirical value]
    double thirdWeight       = 0.70;  ///< Third (M3 for major, m3 for minor) [empirical]
    double fifthWeight       = 0.50;  ///< Perfect fifth [empirical]
    double leadingToneWeight = 0.40;  ///< Leading tone (tonicPc + 11, used for both modes) [empirical]

    double completeTriadBonus  =  2.50;  ///< All three triad notes present simultaneously [empirical]
    double missingTonicPenalty = -2.50;  ///< Tonic entirely absent [empirical]

    double extraScaleFactor    = 0.10;   ///< Per-unit weight of non-triad in-scale notes [empirical]
    double extraScaleCap       = 5.0;    ///< Cap on total extra-scale weight [empirical]

    // ── Characteristic pitch scoring ────────────────────────────────────────
    //
    // Each mode has a single pitch that most distinguishes it from its closest
    // neighbor (e.g. Dorian's raised 6th vs Aeolian).  The presence of this
    // pitch boosts the candidate; its absence penalizes it.  Both the boost
    // and penalty values are empirical.

    double characteristicPitchBoost   = 1.80;  ///< Boost when characteristic pitch is present [empirical]
    double characteristicPitchPenalty = -0.60;  ///< Penalty when characteristic pitch is absent [empirical]

    // ── True leading-tone scoring ──────────────────────────────────────────
    //
    // The note a semitone below the tonic ((tonicPc + 11) % 12) is the
    // strongest tonal indicator in Western music.  Its presence boosts the
    // candidate regardless of whether it is diatonic to the mode (chromatic
    // leading tones, as in harmonic minor, still indicate the tonic).
    // This complements the mode-specific 7th-degree evidence in triad scoring.

    double trueLeadingToneBoost = 1.20;  ///< Bonus when semitone-below-tonic is present [empirical]

    // ── Mode priors (frequency bias) ────────────────────────────────────────
    //
    // One independent prior per mode.  Additive bias applied to every (tonicPc,
    // modeSlot) candidate.  A small prior prevents rare modes winning when pitch
    // evidence is ambiguous.  Defaults reflect the "Standard (classical)" preset.
    // The bridge overrides these from user preferences (21 independent sliders /
    // named presets) when available.  The former +0.2 Ionian internal offset is
    // now absorbed into the explicit Ionian prior (1.2) vs Aeolian prior (1.0).

    // Diatonic modes
    double modePriorIonian          =  1.20;  ///< [empirical — was tier1+0.2]
    double modePriorDorian          = -0.50;  ///< [empirical]
    double modePriorPhrygian        = -1.50;  ///< [empirical]
    double modePriorLydian          = -1.50;  ///< [empirical]
    double modePriorMixolydian      = -0.50;  ///< [empirical]
    double modePriorAeolian         =  1.00;  ///< [empirical — was tier1]
    double modePriorLocrian         = -3.00;  ///< [empirical]

    // Melodic minor family
    double modePriorMelodicMinor    = -0.50;  ///< [empirical]
    double modePriorDorianB2        = -1.50;  ///< [empirical]
    double modePriorLydianAugmented  = -2.00;  ///< [empirical]
    double modePriorLydianDominant   = -1.00;  ///< [empirical]
    double modePriorMixolydianB6    = -1.50;  ///< [empirical]
    double modePriorAeolianB5       = -2.50;  ///< [empirical]
    double modePriorAltered         = -3.50;  ///< [empirical]

    // Harmonic minor family
    double modePriorHarmonicMinor   = -0.30;  ///< [empirical]
    double modePriorLocrianSharp6   = -2.50;  ///< [empirical]
    double modePriorIonianSharp5    = -2.00;  ///< [empirical]
    double modePriorDorianSharp4    = -2.00;  ///< [empirical]
    double modePriorPhrygianDominant = -0.80;  ///< [empirical]
    double modePriorLydianSharp2    = -2.50;  ///< [empirical]
    double modePriorAlteredDomBB7   = -3.50;  ///< [empirical]

    // ── Tonal-centre comparison (relative pair disambiguation) ───────────────
    //
    // When the key signature is known, the relative major/minor pair is scored
    // by a focussed tonal-centre formula.  If the difference exceeds
    // tonalCenterDeltaThreshold, that candidate wins outright; otherwise the
    // raw score is used as the tiebreaker.
    //
    // tonalCenter* weights are independent of the main triad-score weights above
    // because this path runs AFTER the post-hoc disambiguation mutations (which
    // themselves use the main weights).  Keeping them separate lets both be tuned
    // without cross-interference.

    double tonalCenterTonicWeight  = 2.20;  ///< [empirical]
    double tonalCenterThirdWeight  = 1.00;  ///< [empirical]
    double tonalCenterFifthWeight  = 0.70;  ///< [empirical]
    double tonalCenterLeadingTone  = 0.50;  ///< [empirical]
    double tonalCenterTriadBonus   = 2.00;  ///< [empirical]
    double tonalCenterDeltaThreshold = 0.25; ///< Min delta to choose winner outright [empirical]

    // ── Key-signature proximity ──────────────────────────────────────────────
    //
    // Theory basis: when the notated key signature is known, candidate keys that
    // require more accidentals relative to the signature are penalised.  The
    // penalty grows linearly with the circle-of-fifths distance.  This is
    // theory-grounded; the per-step value is empirical.

    double keySignatureDistancePenalty = 0.60;  ///< Per circle-of-fifths step of distance [empirical]

    // ── Relative major/minor post-hoc mutations ──────────────────────────────
    //
    // After the main loop, the relative major/minor pair for each key is explicitly
    // disambiguated.  When one candidate has a complete tonic triad and the other
    // has no tonic note, a large boost (+ disambiguation bonus) and a small penalty
    // (- disambiguation cost) are applied.  When only one side has a tonic, a
    // smaller tonic-presence boost is applied.  Both are empirical.

    double disambiguationTriadBonus  = 4.50;  ///< One side has complete triad + tonic [empirical]
    double disambiguationTriadCost   = 1.50;  ///< Applied to the other side [empirical]
    double disambiguationTonicBonus  = 1.00;  ///< Only-tonic-present (no complete triad) [empirical]

    // ── Declared-mode hint (Stage 4b-i: demoted from a wall to a tiebreaker) ──
    //
    // When the caller provides a declared mode (e.g. from the score's key
    // signature), any candidate mode outside the declared mode class receives
    // this small additive penalty.  Since Stage 4b-i the magnitude is *small*
    // (1.0 by default, was 7.0): the demoted role is a genuine TIEBREAKER, not a
    // wall.  It can only flip the winner when the raw note-based score gap is
    // already within ~1.0 (i.e. when the note evidence is genuinely unsure); it
    // can no longer override clear note evidence (triad 2.50, disambiguation
    // 4.50).  Note-based major/minor inference is now PRIMARY; the declared mode
    // is a low-weight, droppable hint.  Droppable by construction: not applied
    // when the caller passes no declared mode (declaredMode == nullopt, e.g. the
    // --ignore-declared-mode measurement floor).  The final magnitude is Stage 5's
    // fit; 1.0 is the provisional measurement value.

    double declaredModePenalty = 1.0;  ///< Small declared-mode hint, outside-class candidates [empirical — Stage-5 fits]

    /// Measurement-only toggle (Stage 4b-i): when true, the resolver forces
    /// declaredMode = nullopt, so NO declared-mode influence is applied (the hint
    /// above is not subtracted, the partial-signature correction is skipped, and
    /// the piece-start opening is purely note-based).  This is the "no-crutch
    /// floor" condition wired to batch_analyze --ignore-declared-mode. Default
    /// false = no-op (every production / mode-present path is byte-identical).
    bool ignoreDeclaredMode = false;  ///< Force mode-absent resolution (measurement floor)

    // ── Beat-type weights for temporal window collection ─────────────────
    //
    // Mapping from MuseScore's BeatType enum to a weight applied during
    // pitch context collection.  The ordering (downbeat > stressed >
    // unstressed > subbeat) is theory-grounded; the specific values are
    // empirical — not derived from any measurement.

    // ── Normalized confidence mapping ──────────────────────────────────────
    //
    // The raw score gap between the top-1 and top-2 candidates is mapped to
    // a 0.0–1.0 confidence value through a sigmoid: 1 / (1 + exp(-k * (gap - midpoint))).
    // The midpoint is the gap value that maps to 0.5 confidence.
    // The steepness controls how quickly confidence rises with increasing gap.
    // Both values are empirical.

    double confidenceSigmoidMidpoint  = 2.0;   ///< Gap at which confidence = 0.5 [empirical]
    double confidenceSigmoidSteepness = 1.5;   ///< Rate of confidence rise [empirical]

    // ── Dynamic lookahead ─────────────────────────────────────────────────
    //
    // When confidence after the initial fixed lookahead is below
    // dynamicLookaheadConfidenceThreshold, the lookahead window is expanded by
    // dynamicLookaheadStepBeats per iteration up to dynamicLookaheadMaxBeats.
    // Each expansion re-collects pitch context and re-runs the analyzer.
    // Lives in the bridge / batch_analyze caller, not in analyzeKeyMode itself.
    // Theory-grounded ordering (expanding beats); values are empirical.

    double dynamicLookaheadConfidenceThreshold = 0.60; ///< Stop expanding when confidence ≥ this [empirical]
    int    dynamicLookaheadStepBeats            = 2;    ///< Beats added per expansion step [empirical]
    int    dynamicLookaheadMaxBeats             = 24;   ///< Hard cap on lookahead [empirical]

    // ── Mode-switching hysteresis ─────────────────────────────────────────
    //
    // When the inferred mode differs from the previous inference at a nearby
    // tick, the challenger must exceed the incumbent's score by this margin to
    // cause a switch.  Prevents thin transient evidence from triggering
    // spurious modulations.
    // Lives in the bridge / batch_analyze caller; not used inside analyzeKeyMode.

    double hysteresisMargin = 2.0;  ///< Score advantage required to switch modes when key sigs differ [empirical]

    /// Higher hysteresis applied when the challenger shares the same key signature
    /// as the incumbent (relative major/minor pair, e.g. D minor ↔ F major).
    /// These pairs are structurally ambiguous — all diatonic notes are shared —
    /// so a larger margin is needed to avoid spurious switches on passing chords.
    double relativeKeyHysteresisMargin = 2.0;  ///< Same-key-sig switch barrier [empirical, = hysteresisMargin by default]

    // ── Beat-type weights for temporal window collection ─────────────────
    //
    // Mapping from MuseScore's BeatType enum to a weight applied during
    // pitch context collection.  The ordering (downbeat > stressed >
    // unstressed > subbeat) is theory-grounded; the specific values are
    // empirical — not derived from any measurement.

    double beatWeightDownbeat            = 1.0;  ///< [empirical]
    double beatWeightCompoundStressed    = 0.7;  ///< [empirical]
    double beatWeightSimpleStressed      = 0.7;  ///< [empirical]
    double beatWeightCompoundUnstressed  = 0.4;  ///< [empirical]
    double beatWeightSimpleUnstressed    = 0.4;  ///< [empirical]
    double beatWeightCompoundSubbeat     = 0.2;  ///< [empirical]
    double beatWeightSubbeat             = 0.2;  ///< [empirical]
```

`src/composing/analysis/types/analysistypes.h` lines 921-935 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// ── PitchContext (relocated + un-nested from class KeyModeAnalyzer) ──────────

/// Pitch context passed from the score/notation layer into the abstract analysis.
/// Carries duration and metric weight so longer, metrically-strong notes have more influence.
///
/// Un-nested from class KeyModeAnalyzer (it depends on no KeyModeAnalyzer internals).
/// KeyModeAnalyzer keeps a member alias `using PitchContext = analysis::PitchContext;`
/// so the existing `KeyModeAnalyzer::PitchContext` call sites resolve unchanged.
/// Namespace-qualified — no clash with the unrelated muse::mpe::PitchContext.
struct PitchContext {
    int pitch = 0;               ///< MIDI pitch number
    double durationWeight = 1.0; ///< Duration in quarter-note units; larger = more influence
    double beatWeight = 1.0;     ///< Metric position: 1.0=downbeat, ~0.2=offbeat
    bool isBass = false;         ///< True if lowest sounding pitch at this time instant
};
```

`src/composing/analysis/key/modepriorpresets.h` lines 37-90 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
/// All 21 mode priors bundled under a display name.
/// The five built-in presets are returned by modePriorPresets().
/// The "Standard" preset matches the compile-time defaults in
/// KeyModeAnalyzerPreferences.
struct ModePriorPreset {
    std::string name;               ///< Display name (e.g. "Standard", "Jazz")

    // Diatonic modes
    double ionian          =  1.20;
    double dorian          = -0.50;
    double phrygian        = -1.50;
    double lydian          = -1.50;
    double mixolydian      = -0.50;
    double aeolian         =  1.00;
    double locrian         = -3.00;

    // Melodic minor family
    double melodicMinor    = -0.50;
    double dorianB2        = -1.50;
    double lydianAugmented = -2.00;
    double lydianDominant  = -1.00;
    double mixolydianB6    = -1.50;
    double aeolianB5       = -2.50;
    double altered         = -3.50;

    // Harmonic minor family
    double harmonicMinor      = -0.30;
    double locrianSharp6      = -2.50;
    double ionianSharp5       = -2.00;
    double dorianSharp4       = -2.00;
    double phrygianDominant   = -0.80;
    double lydianSharp2       = -2.50;
    double alteredDomBB7      = -3.50;
};

/// Returns the five built-in mode prior presets in display order:
/// Standard, Jazz, Modal, Baroque, Contemporary.
std::vector<ModePriorPreset> modePriorPresets();

/// The app's out-of-box mode priors — the 21 values ComposingConfiguration::init()
/// registers as the MODE_PRIOR_* settings defaults.
///
/// This is NOT one of the five named tuning presets (it is absent from
/// modePriorPresets()) and it is NOT the ModePriorPreset struct defaults, i.e. not
/// "Standard": the app defaults diverge from Standard on 11 of the 21 modes (lydian,
/// mixolydian, locrian, lydianAugmented, lydianDominant, mixolydianB6, aeolianB5,
/// locrianSharp6, ionianSharp5, dorianSharp4, lydianSharp2).
///
/// It lives here for the same reason modePriorPresets() does (see the note above):
/// composing_analysis is the only library both the app and tools/batch_analyze link,
/// so it is the one place where the settings registration and the harness's "Default"
/// preset — which exists to corpus-measure the configuration users actually run — can
/// read ONE table instead of value-copying it between them (OI-135).
ModePriorPreset modePriorAppDefaults();
```

`src/composing/analysis/key/modepriorpresets.cpp` lines 25-172 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
namespace mu::composing {

std::vector<ModePriorPreset> modePriorPresets()
{
    // All values are additive log-odds biases.  Positive = more likely,
    // negative = less likely.  Defaults reflect empirical tuning on the
    // 371-chorale validation corpus.

    // "Standard" == the ModePriorPreset struct default member initializers
    // (modepriorpresets.h), which in turn match the KeyModeAnalyzerPreferences
    // compile-time defaults. FQ-5/S7 removed the explicit `standard.*=` restatement
    // (a third literal copy the sync test had to guard); a default-constructed
    // ModePriorPreset already carries exactly these magnitudes.
    ModePriorPreset standard;
    standard.name             = "Standard";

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

    ModePriorPreset modal;
    modal.name             = "Modal";
    modal.ionian           =  0.50;
    modal.dorian           =  0.50;
    modal.phrygian         =  0.50;
    modal.lydian           =  0.50;
    modal.mixolydian       =  0.50;
    modal.aeolian          =  0.50;
    modal.locrian          = -1.00;
    modal.melodicMinor     = -1.00;
    modal.dorianB2         = -1.50;
    modal.lydianAugmented  = -2.00;
    modal.lydianDominant   = -1.50;
    modal.mixolydianB6     = -1.50;
    modal.aeolianB5        = -2.50;
    modal.altered          = -3.50;
    modal.harmonicMinor    = -1.00;
    modal.locrianSharp6    = -2.50;
    modal.ionianSharp5     = -2.00;
    modal.dorianSharp4     = -2.00;
    modal.phrygianDominant = -1.50;
    modal.lydianSharp2     = -2.50;
    modal.alteredDomBB7    = -3.50;

    ModePriorPreset baroque;
    baroque.name             = "Baroque";
    baroque.ionian           =  1.20;
    baroque.dorian           = -0.70;
    baroque.phrygian         = -1.50;
    baroque.lydian           = -2.00;
    baroque.mixolydian       = -0.70;
    baroque.aeolian          =  1.00;
    baroque.locrian          = -3.00;
    baroque.melodicMinor     = -1.50;
    baroque.dorianB2         = -2.00;
    baroque.lydianAugmented  = -2.50;
    baroque.lydianDominant   = -2.00;
    baroque.mixolydianB6     = -2.00;
    baroque.aeolianB5        = -3.00;
    baroque.altered          = -3.50;
    baroque.harmonicMinor    =  0.50;
    baroque.locrianSharp6    = -2.00;
    baroque.ionianSharp5     = -1.50;
    baroque.dorianSharp4     = -2.50;
    baroque.phrygianDominant =  0.50;
    baroque.lydianSharp2     = -2.00;
    baroque.alteredDomBB7    = -3.50;

    ModePriorPreset contemporary;
    contemporary.name             = "Contemporary";
    contemporary.ionian           =  0.80;
    contemporary.dorian           =  0.20;
    contemporary.phrygian         = -0.50;
    contemporary.lydian           = -0.20;
    contemporary.mixolydian       =  0.20;
    contemporary.aeolian          =  0.80;
    contemporary.locrian          = -2.00;
    contemporary.melodicMinor     =  0.20;
    contemporary.dorianB2         = -0.80;
    contemporary.lydianAugmented  = -1.00;
    contemporary.lydianDominant   =  0.20;
    contemporary.mixolydianB6     = -0.50;
    contemporary.aeolianB5        = -1.50;
    contemporary.altered          = -1.50;
    contemporary.harmonicMinor    =  0.20;
    contemporary.locrianSharp6    = -1.50;
    contemporary.ionianSharp5     = -1.00;
    contemporary.dorianSharp4     = -1.00;
    contemporary.phrygianDominant =  0.00;
    contemporary.lydianSharp2     = -1.50;
    contemporary.alteredDomBB7    = -2.00;

    return { standard, jazz, modal, baroque, contemporary };
}

ModePriorPreset modePriorAppDefaults()
{
    // The out-of-box product configuration: ComposingConfiguration::init() registers
    // these as the MODE_PRIOR_* settings defaults, and tools/batch_analyze's "Default"
    // preset applies them so the config users actually run can be corpus-measured.
    // Both read this table; neither carries a copy of it (OI-135).
    ModePriorPreset appDefaults;
    appDefaults.name             = "Default";
    appDefaults.ionian           =  1.20;
    appDefaults.dorian           = -0.50;
    appDefaults.phrygian         = -1.50;
    appDefaults.lydian           =  0.00;
    appDefaults.mixolydian       = -0.20;
    appDefaults.aeolian          =  1.00;
    appDefaults.locrian          = -3.50;
    appDefaults.melodicMinor     = -0.50;
    appDefaults.dorianB2         = -1.50;
    appDefaults.lydianAugmented  = -1.00;
    appDefaults.lydianDominant   = -0.30;
    appDefaults.mixolydianB6     = -1.00;
    appDefaults.aeolianB5        = -2.00;
    appDefaults.altered          = -3.50;
    appDefaults.harmonicMinor    = -0.30;
    appDefaults.locrianSharp6    = -2.00;
    appDefaults.ionianSharp5     = -1.50;
    appDefaults.dorianSharp4     = -1.50;
    appDefaults.phrygianDominant = -0.80;
    appDefaults.lydianSharp2     = -2.00;
    appDefaults.alteredDomBB7    = -3.50;
    return appDefaults;
}

} // namespace mu::composing
```

`src/composing/tests/modepriorpresets_tests.cpp` lines 185-200 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// ── Design intent (semi-oracle): Jazz embraces the modal colours ─────────────

TEST(Composing_ModePriorPresetsTests, JazzFavoursDorianAndMixolydianRelativeToStandard)
{
    // Documented design intent (modepriorpresets.cpp): the Jazz preset embraces the
    // modal sounds that classical Standard treats as rare. This is a behavioural
    // contract, not just a tuned magnitude: Jazz Dorian/Mixolydian are positive and
    // strictly above their (negative) Standard counterparts.
    const std::vector<ModePriorPreset> p = modePriorPresets();
    const ModePriorPreset& standard = p[0];
    const ModePriorPreset& jazz = p[1];
    EXPECT_GT(jazz.dorian, 0.0);
    EXPECT_GT(jazz.mixolydian, 0.0);
    EXPECT_GT(jazz.dorian, standard.dorian);
    EXPECT_GT(jazz.mixolydian, standard.mixolydian);
}
```

The scales C Melodic Minor to C Altered Dominant bb7, one test each, are in `src/composing/tests/keymodeanalyzer_tests.cpp` lines 600-985 at the tag; the scale table above holds the same notes.
