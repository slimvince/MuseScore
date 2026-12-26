# Item 1a: how long a key area lasts, as evidence for the key

Saved from code that run 14 deletes. Harvest row 1 (`records/cowork/audit_close_2026_12_21.md` section 3).

## What it does, in plain words

A piece in C major touches D7-G and goes straight back. Is that a new key? The rule says: only if the music **stays** there and **closes** there. A dominant-to-tonic close in G shows that G is possible; at least 5 chords in a row that fit G show that it is meant. A D7-G pair on its own is a passing color.

Example from its own tests (a small letter is a minor chord): `a d G C | a D G | e D G | d G C` gives a stay in C major and one in G major. `G C` alone gives no key: two chords are too few.

## The rule

1. **Candidate keys.** Every pair of neighboring chords where a major chord falls a fifth to a major or minor chord, and the first chord's third (the leading tone) really sounds, names a key: the second chord's root, major or minor by that chord.
2. **Which chords fit a key.** A chord fits when it has a root, the root is a note of the key's scale (minor means natural minor plus the raised seventh), and at most 2 sounding pitch classes lie outside that scale. Two are allowed so that the dominant of the dominant and the raised leading tone do not break the run.
3. **Which key a chord gets.** The key of the nearest close in time that it fits (the shorter distance from the chord's start to the close's first or second chord). Ties: the close that resolves earlier, then the lower pitch class, then major before minor. A chord that fits none gets none.
4. **When it counts.** A run of neighboring chords with the same key counts as a key area when it has at least 5 chords **and** at least one close in that key resolves inside it.
5. **Home or away.** All closes vote for one home key. Weights: 1.0 for each close, 2.0 more when it ends a phrase, 1.0 more when its leading tone is foreign to the key signature, and up to 1.0 more the later it comes (nothing for the first, all for the last). If major wins but the same tonic also has minor closes, the key is minor (a final major chord in a minor piece).

**A caution about the comments.** `localmodulationdetector.h` lines 99-109 describe an earlier version (the longest run around a close; overlapping keys settled by the longer one). The code gives each chord to its nearest close instead, and says why at lines 111-119. The code is the rule that was measured.

## Every constant

Named values in `src/composing/analysis/section/localmodulationdetector.cpp`:

| Name in the code | Value | Line | The code's own remark |
|---|---|---|---|
| `kEstablishmentMinChords` | 5 | 47 |  |
| `kPitchTolerance` | 2 | 48 |  |

Named values in `src/composing/analysis/section/cadencekeyanchor.cpp`:

| Name in the code | Value | Line | The code's own remark |
|---|---|---|---|
| `kWeightBase` | 1.0 | 115 | every detected authentic cadence |
| `kWeightStructural` | 2.0 | 116 | resolution coincides with a phrase boundary |
| `kWeightChromatic` | 1.0 | 117 | dominant carries a chromatic (raised) leading tone |
| `kWeightFinality` | 1.0 | 118 | maximal recency bonus (scaled by position) |

All six are **set by hand**. The two in `localmodulationdetector.cpp` rest on a count (below), not on a fit. The four vote weights were chosen by trying neighbors on the chorales, as their comment says.

## What was measured, and what was not

- Of the local keys that the human analysts confirm with a close, 79–83% last five chords or more (comment at lines 38-41).
- On the chorales (`records/cc/reports/cc_stage4d_i_report.md`): 33.4 % of the passages in another key were found, against 9.7 % before; 47.0 % of what it claimed was right; 36.4 % named a change where the human heard none. Asking for two closes: precision 61.3%, recall 15.7%. It was never switched on in the program.
- The harvest's own trial of 2026-12-18, on the present analysis: taking one-segment key areas into their neighbor gave +1.1 points in sample; a five-chord minimum loses about 8.
- **Untested:** the idea as evidence that *adds* (a short stay costs a little, and less with each further chord), which is the form the harvest asks for.

## Why it was kept

The present analysis has no term for how long a key area lasts. The harvest marks it useful and missing, with one obstacle: the specification's L2-S31 bars it as written, so it needs a ruling first. The two trials point the same way: length helps as a mild cost on very short stays and harms as a hard minimum.

**Missing from the repository:** the harvest survey of 2026-12-18 that holds the +1.1 and the 8 in full. It is only in `/mnt/project-files/ms_harvest_2026_12_18/`.

Already saved before: R02-21, R12-24, R07-06, R06-01, R02-22 in `records/cowork/fix_plan/loss_check_2026_12_25/what_would_be_lost_2026_12_25.md`; H6-03 in `records/cowork/fix_plan/loss_proof_2026_12_25/history_every_find.csv`. New here: the code whole.

## The code

`src/composing/analysis/section/localmodulationdetector.cpp` lines 30-210 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
namespace mu::composing::analysis {

namespace {

// ── Provisional thresholds [empirical — Stage-5 fits] ────────────────────────
// NOT corpus-fit to any gate.  The 4d-i build MEASURES these and the user sets
// the bar (design §2, §5).
//
//  • kEstablishmentMinChords — the sustained-run length that promotes a cadence's
//    local tonic from a passing tonicization to an established local key.  The
//    scoping found 79–83% of DCML-confirmed local keys span ≥5 chords
//    (cc_modulation_keypath_scoping_dossier §3.2), so 5 is the established floor.
//  • kPitchTolerance — how many sounding pitch classes a region may carry OUTSIDE
//    the hypothesized local collection and still count as "consistent."  2 admits
//    an in-key secondary dominant (e.g. V/V's raised fourth) and the raised
//    leading tone without breaking the run, while rejecting heavily-chromatic
//    regions.
constexpr int kEstablishmentMinChords = 5;
constexpr int kPitchTolerance = 2;

// The pitch-class / collection primitives (normalizePc, collectionMask) are shared
// from analysisutils.h. The collection mask there uses the `isMajor` convention, so
// the call sites below pass `!minorMode`. The remaining helpers keep their lmd*
// prefix: the Unity/jumbo build concatenates every composing/analysis TU into one
// translation unit, so an unprefixed anonymous-namespace name would ODR-clash with
// a same-named helper in a sibling file.

/// Is `pc` a diatonic root degree of the local key?  Equal to membership in the
/// collection mask (major scale, or natural-minor + raised LT).
inline bool lmdRootIsDiatonic(int pc, int tonicPc, bool minorMode) noexcept
{
    return (collectionMask(tonicPc, !minorMode) >> normalizePc(pc)) & 1u;
}

/// Count of pitch classes set in `mask` that lie OUTSIDE the local collection.
inline int lmdOutOfCollectionCount(uint16_t mask, int tonicPc, bool minorMode) noexcept
{
    const uint16_t outside = static_cast<uint16_t>(mask & ~collectionMask(tonicPc, !minorMode));
    int n = 0;
    for (int p = 0; p < 12; ++p) {
        if ((outside >> p) & 1u) {
            ++n;
        }
    }
    return n;
}

/// Is region r CONSISTENT with the hypothesized local key K=(tonicPc, minorMode)?
/// A region must carry a confident root that is a diatonic degree of K, and its
/// sounding pitch content must lie within K's collection up to kPitchTolerance
/// chromatic pitch classes.  Key-agnostic: reads only r's root/quality/mask.
bool lmdRegionConsistent(const CadenceRegionInput& r, int tonicPc, bool minorMode) noexcept
{
    if (r.rootPc < 0) {
        return false;   // gap / sparse region — never extends a local-key run
    }
    if (!lmdRootIsDiatonic(r.rootPc, tonicPc, minorMode)) {
        return false;
    }
    return lmdOutOfCollectionCount(r.pitchClassMask, tonicPc, minorMode) <= kPitchTolerance;
}

} // namespace

ModulationDetectionResult
detectLocalModulations(const std::vector<CadenceRegionInput>& regions,
                       int keySignatureFifths)
{
    ModulationDetectionResult result;

    // 1. CANDIDATES — the per-cadence local tonics (key-agnostic by construction).
    const std::vector<AuthenticCadence> cadences =
        detectAuthenticCadences(regions, keySignatureFifths);
    // The key-agnostic global (home) anchor — cadence-derived, NOT the resolved key.
    result.anchor = aggregateGlobalAnchor(cadences);
    if (cadences.empty() || regions.empty()) {
        return result;
    }

    const int n = static_cast<int>(regions.size());

    // 2. ESTABLISHMENT (assignment) — assign each region to the local key of the
    // NEAREST authentic cadence whose collection the region is consistent with.
    // "Nearest" = minimal tick distance to either cadence member (dominant or
    // resolution).  This partitions the timeline by the cadential structure
    // (each region belongs to exactly one local key, or none), so closely-related
    // keys do NOT engulf one another the way a maximal-consistent-run would, and a
    // spurious short cadence (e.g. an I→IV misread) cannot truncate a real key's
    // run — it merely claims a few regions that then fail the sustained-length and
    // confirmation gates.  Key-agnostic: only the cadence list + raw consistency.
    std::vector<int> assignedTonic(n, -1);
    std::vector<char> assignedMinor(n, 0);
    std::vector<char> hasAssignment(n, 0);
    for (int i = 0; i < n; ++i) {
        long long bestDist = LLONG_MAX;
        int bestTonic = -1;
        bool bestMinor = false;
        int bestTonicTick = INT_MAX;
        const int t = regions[i].startTick;
        for (const AuthenticCadence& c : cadences) {
            if (!lmdRegionConsistent(regions[i], c.tonicPc, c.minorMode)) {
                continue;
            }
            const long long dDom = std::llabs(static_cast<long long>(t) - c.dominantTick);
            const long long dTon = std::llabs(static_cast<long long>(t) - c.tonicTick);
            const long long dist = std::min(dDom, dTon);
            // Deterministic tie-break: nearer cadence, then earlier resolution,
            // then lower tonic pc, then major before minor.
            if (dist < bestDist
                || (dist == bestDist && c.tonicTick < bestTonicTick)
                || (dist == bestDist && c.tonicTick == bestTonicTick && c.tonicPc < bestTonic)
                || (dist == bestDist && c.tonicTick == bestTonicTick && c.tonicPc == bestTonic
                    && !c.minorMode && bestMinor)) {
                bestDist = dist;
                bestTonic = c.tonicPc;
                bestMinor = c.minorMode;
                bestTonicTick = c.tonicTick;
            }
        }
        if (bestTonic >= 0) {
            assignedTonic[i] = bestTonic;
            assignedMinor[i] = bestMinor ? 1 : 0;
            hasAssignment[i] = 1;
        }
    }

    // 3+4. CONFIRMATION + COMMIT — group maximal runs of consecutive regions with
    // the same assigned local key; commit a run only when it is SUSTAINED (≥
    // kEstablishmentMinChords regions) AND CONFIRMED (contains an authentic cadence
    // of that key resolving inside it).  Runs are non-overlapping by construction.
    int i = 0;
    while (i < n) {
        if (!hasAssignment[i]) {
            ++i;
            continue;
        }
        const int tonic = assignedTonic[i];
        const bool minor = assignedMinor[i] != 0;
        int j = i;
        while (j + 1 < n && hasAssignment[j + 1]
               && assignedTonic[j + 1] == tonic && (assignedMinor[j + 1] != 0) == minor) {
            ++j;
        }
        // run = regions [i, j]
        const int runChords = j - i + 1;
        const int startTick = regions[i].startTick;
        const int endTick = regions[j].endTick;

        int confirming = 0;
        int firstCadenceTick = -1;
        for (const AuthenticCadence& c : cadences) {
            if (c.tonicPc == tonic && c.minorMode == minor
                && c.tonicTick >= startTick && c.tonicTick < endTick) {
                ++confirming;
                if (firstCadenceTick < 0 || c.tonicTick < firstCadenceTick) {
                    firstCadenceTick = c.tonicTick;
                }
            }
        }

        if (runChords >= kEstablishmentMinChords && confirming >= 1) {
            LocalKeySpan span;
            span.startTick = startTick;
            span.endTick = endTick;
            span.tonicPc = tonic;
            span.minorMode = minor;
            span.establishmentChords = runChords;
            span.confirmingCadenceCount = confirming;
            span.firstCadenceTonicTick = firstCadenceTick;
            span.agreesWithAnchor = result.anchor.detected
                                    && result.anchor.tonicPc == tonic
                                    && result.anchor.minorMode == minor;
            result.spans.push_back(span);
        }
        i = j + 1;
    }

    return result;
}

} // namespace mu::composing::analysis
```

`src/composing/analysis/section/localmodulationdetector.h` lines 53-118 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
#include <cstdint>
#include <vector>

#include "composing/analysis/section/cadencekeyanchor.h"   // CadenceRegionInput, AuthenticCadence, CadenceKeyAnchor

namespace mu::composing::analysis {

/// One committed candidate local-key span (a contiguous run of regions the
/// detector reads as locally in (tonicPc, mode)).  Diagnostic-only at 4d-i.
struct LocalKeySpan {
    int startTick = 0;          ///< startTick of the first region in the span
    int endTick = 0;            ///< endTick of the last region in the span
    int tonicPc = -1;           ///< local tonic pitch class (0–11)
    bool minorMode = false;     ///< local mode (true = minor, false = major)

    /// Number of regions in the consistent run that established this local key
    /// (the establishment-test count; ≥ kEstablishmentMinChords by construction).
    int establishmentChords = 0;

    /// Number of authentic cadences to this local tonic resolving inside the span
    /// (≥ 1 by construction — every span has at least one confirming cadence).
    int confirmingCadenceCount = 0;

    /// tonicTick of the earliest confirming cadence (for diagnostics / spot-checks).
    int firstCadenceTonicTick = -1;

    /// True when this span's local key equals the piece's KEY-AGNOSTIC global
    /// cadence anchor (aggregateGlobalAnchor) — i.e. it is the HOME key, not a
    /// modulation.  A modulation candidate is a committed span with this FALSE.
    /// The anchor is itself cadence-derived (key-agnostic), so this tag introduces
    /// no resolved-key dependency.
    bool agreesWithAnchor = false;
};

/// The detector's output: the committed candidate spans plus the key-agnostic
/// global cadence anchor used as the home reference for the agreesWithAnchor tag.
struct ModulationDetectionResult {
    std::vector<LocalKeySpan> spans;   ///< committed candidate local-key spans (ascending startTick)
    CadenceKeyAnchor anchor;           ///< key-agnostic global (home) anchor
};

/// Detect candidate local-key spans from a key-agnostic region stream.
///
/// Mechanism (design §2):
///   1. CANDIDATES — every authentic cadence (detectAuthenticCadences) exposes a
///      candidate local key (its resolution tonic + mode).
///   2. ESTABLISHMENT — grow the maximal contiguous run of regions consistent
///      with that local key's diatonic collection (root is a diatonic degree AND
///      the sounding pitch content lies within the collection up to a small
///      chromatic tolerance) around the cadence's resolution region.  The run
///      must span ≥ kEstablishmentMinChords regions.
///   3. CONFIRMATION — the cadence itself (a V→I of the local tonic inside the
///      run) is the confirmation.
///   4. COMMIT — when establishment AND confirmation hold, commit the span.
///      Overlapping same-key spans merge; overlapping different-key spans resolve
///      to the one with the longer establishment (conservative — prefer missing a
///      borderline modulation over inventing one).
///
/// @p keySignatureFifths is the NOTATED signature (-7..+7), passed through to the
/// cadence detector for its chromatic-leading-tone marker ONLY; it is the
/// signature, never a resolved key (key-agnostic).  Defaults to 0.
ModulationDetectionResult
detectLocalModulations(const std::vector<CadenceRegionInput>& regions,
                       int keySignatureFifths = 0);

} // namespace mu::composing::analysis
```

`src/composing/analysis/section/cadencekeyanchor.cpp` lines 31-205 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
namespace mu::composing::analysis {

// Pitch-class / signature-collection primitives (normalizePc, pcInMask,
// diatonicMaskFromFifths) are shared from analysisutils.h.

std::vector<AuthenticCadence>
detectAuthenticCadences(const std::vector<CadenceRegionInput>& regions,
                        int keySignatureFifths)
{
    const uint16_t diatonicMask = diatonicMaskFromFifths(keySignatureFifths);
    std::vector<AuthenticCadence> cadences;
    if (regions.size() < 2) {
        return cadences;
    }

    for (size_t i = 0; i + 1 < regions.size(); ++i) {
        const CadenceRegionInput& a = regions[i];      // candidate dominant
        const CadenceRegionInput& b = regions[i + 1];  // candidate tonic

        // Both members must carry a confident root.
        if (a.rootPc < 0 || b.rootPc < 0) {
            continue;
        }

        // The dominant must be major quality (carries a major third = leading
        // tone).  A dominant seventh is Major quality + a MinorSeventh
        // extension, so this admits V and V7 while excluding minor v.
        if (a.quality != ChordQuality::Major) {
            continue;
        }

        // The tonic must be a stable triad — major or minor.  Diminished,
        // augmented, suspended, and power sonorities are not cadential
        // resolution targets.
        if (b.quality != ChordQuality::Major && b.quality != ChordQuality::Minor) {
            continue;
        }

        // Descending perfect fifth: root(b) ≡ (root(a) − 7) mod 12.
        if (normalizePc(a.rootPc - 7) != b.rootPc) {
            continue;
        }

        // The leading tone is the dominant's major third = (root(a) + 4) mod 12,
        // which is by construction one semitone below root(b).  Require it to be
        // physically present in the dominant's pitch content (not merely implied
        // by the Major quality label).
        const int leadingTone = normalizePc(a.rootPc + 4);
        if (!pcInMask(a.pitchClassMask, leadingTone)) {
            continue;
        }

        AuthenticCadence c;
        c.dominantTick = a.startTick;
        c.tonicTick = b.startTick;
        c.tonicPc = b.rootPc;
        c.minorMode = (b.quality == ChordQuality::Minor);
        // Stage 4c-iii salience markers (key-agnostic):
        //  • structural: the resolution region b ends a phrase (fermata/piece-end).
        //  • chromatic LT: the leading tone is outside the signature's diatonic
        //    collection — the raised-LT marker of a genuine minor V→i.
        c.endsPhrase = b.endsPhrase;
        c.chromaticLeadingTone = !((diatonicMask >> leadingTone) & 1u);
        cadences.push_back(c);
    }

    return cadences;
}

namespace {

// Stage 4c-iii salience weights (provisional [empirical — Stage-5 fits];
// NOT corpus-fit to the 326-chorale gate).  Rationale in the header:
//  • a STRUCTURAL (phrase-final) cadence defines the key — it must outweigh
//    several interior tonicizations (the diatonic V→III that swamped 4c-i);
//  • a CHROMATIC raised leading tone marks a genuine minor V→i, the discriminator
//    against a purely-diatonic relative-major tonicization;
//  • FINALITY is a mild recency tilt, not a dominant term.
// Structural is the PRIMARY lever (largest single bonus): a phrase-final cadence
// must outweigh interior tonicizations.  Chromatic (raised-LT) is the secondary
// discriminator, equal to base.  Finality is a mild recency tilt.  Swept on the
// mode-absent relative-pair floor (realized) vs the mode-present clean-stem
// contradiction; this point sits at the high-realized / low-contradiction knee
// (75.2% / 25.3%) and is robust across the neighborhood (not a sharp optimum).
constexpr double kWeightBase       = 1.0;   // every detected authentic cadence
constexpr double kWeightStructural = 2.0;   // resolution coincides with a phrase boundary
constexpr double kWeightChromatic  = 1.0;   // dominant carries a chromatic (raised) leading tone
constexpr double kWeightFinality   = 1.0;   // maximal recency bonus (scaled by position)

} // namespace

CadenceKeyAnchor
aggregateGlobalAnchor(const std::vector<AuthenticCadence>& cadences)
{
    CadenceKeyAnchor anchor;
    anchor.cadenceCount = static_cast<int>(cadences.size());
    if (cadences.empty()) {
        return anchor;
    }

    // Sort by tonicTick so the recency tilt and Picardy "final cadence" reading
    // are well defined (a piece resolves to its tonic last).
    std::vector<AuthenticCadence> sorted = cadences;
    std::sort(sorted.begin(), sorted.end(),
              [](const AuthenticCadence& x, const AuthenticCadence& y) {
                  return x.tonicTick < y.tonicTick;
              });
    const size_t n = sorted.size();

    // (tonicPc, minorMode) → accumulated salience weight.  std::map gives a
    // deterministic iteration order so ties resolve to the lowest (tonicPc, then
    // major < minor).  Also track per-tonic-pc weight by mode for the Picardy
    // correction.
    std::map<std::pair<int, bool>, double> votes;
    std::map<int, double> minorWeightByPc;   // tonicPc → total weight cast as minor
    double total = 0.0;
    for (size_t k = 0; k < n; ++k) {
        const AuthenticCadence& c = sorted[k];
        const double recency = (n > 1) ? static_cast<double>(k) / static_cast<double>(n - 1)
                                       : 1.0;
        double w = kWeightBase
                   + (c.endsPhrase ? kWeightStructural : 0.0)
                   + (c.chromaticLeadingTone ? kWeightChromatic : 0.0)
                   + kWeightFinality * recency;
        votes[{ c.tonicPc, c.minorMode }] += w;
        if (c.minorMode) {
            minorWeightByPc[c.tonicPc] += w;
        }
        total += w;
    }

    auto best = votes.begin();
    for (auto it = votes.begin(); it != votes.end(); ++it) {
        if (it->second > best->second) {
            best = it;
        }
    }

    int winnerPc = best->first.first;
    bool winnerMinor = best->first.second;

    // ── Picardy correction ────────────────────────────────────────────────────
    // A minor piece often ends on a MAJOR tonic triad (Picardy third).  If the
    // winning bucket is MAJOR but the SAME tonic pc also carries minor cadential
    // weight (the body cadenced to i), the major reading is a Picardy third — the
    // global mode is minor.  A genuinely major key has no i cadences to its tonic,
    // so this never flips a true major.
    if (!winnerMinor) {
        auto mw = minorWeightByPc.find(winnerPc);
        if (mw != minorWeightByPc.end() && mw->second > 0.0) {
            winnerMinor = true;
        }
    }

    // Confidence = the winning (tonic, resolved-mode) weight share of the total.
    double winnerWeight = 0.0;
    auto wv = votes.find({ winnerPc, winnerMinor });
    if (wv != votes.end()) {
        winnerWeight = wv->second;
    }
    if (winnerMinor) {
        // After a Picardy flip, fold the same-pc major weight into the winner so
        // confidence reflects the unified tonic.
        auto maj = votes.find({ winnerPc, false });
        if (maj != votes.end() && !best->first.second) {
            winnerWeight += maj->second;
        }
    }

    anchor.detected = true;
    anchor.tonicPc = winnerPc;
    anchor.minorMode = winnerMinor;
    anchor.confidence = (total > 0.0) ? (winnerWeight / total) : 0.0;
    return anchor;
}
```

`src/composing/analysis/section/cadencekeyanchor.h` lines 55-116 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
///
/// Carries ONLY the chord's pitch-content identity (root pc + quality) and the
/// region's sounding pitch classes.  It intentionally omits keyModeResult and
/// function.degree so the detector cannot read the resolved key — the
/// circularity that makes detectCadences() unusable for key inference.
struct CadenceRegionInput {
    int startTick = 0;
    int endTick = 0;

    /// Root pitch class (0–11), or -1 when the region produced no confident
    /// chord (a gap / sparse region — never a cadence member).
    int rootPc = -1;

    /// Chord quality of the region's winning identity.
    ChordQuality quality = ChordQuality::Unknown;

    /// 12-bit mask of pitch classes sounding anywhere in the region
    /// (bit p set ⇒ pitch class p present).  Used to confirm the dominant's
    /// leading tone is physically present, not merely implied by quality.
    uint16_t pitchClassMask = 0;

    /// True when this region coincides with a PHRASE BOUNDARY: a fermata sounds
    /// within it, or it is the final region of the piece.  Read from the
    /// engraving Score in tools/batch_analyze (notation, NOT a resolved key —
    /// key-agnostic).  Stage 4c-iii: a cadence resolving INTO such a region is a
    /// STRUCTURAL cadence and is weighted far above an interior tonicization.
    bool endsPhrase = false;
};

/// One detected authentic cadence: a descending-perfect-fifth dominant→tonic
/// motion whose dominant carries the leading tone (its major third) in its
/// pitch content, resolving to a stable (major/minor) triad.
struct AuthenticCadence {
    int dominantTick = -1;   ///< startTick of the dominant region (a)
    int tonicTick = -1;      ///< startTick of the resolution region (b)
    int tonicPc = -1;        ///< root pc of b — the cadential tonic
    bool minorMode = false;  ///< b's quality: true = minor triad, false = major triad

    /// Stage 4c-iii salience markers (computed in detectAuthenticCadences):
    ///
    /// endsPhrase: the resolution region b coincides with a phrase boundary
    /// (a STRUCTURAL cadence — phrase-final/piece-final).  Interior tonicizations
    /// (the abundant diatonic V→III that swamped the 4c-i vote) carry this false.
    bool endsPhrase = false;
    /// chromaticLeadingTone: the dominant's leading tone ((root(a)+4) mod 12) is
    /// CHROMATIC relative to the key SIGNATURE — i.e. it requires an accidental
    /// outside the notated diatonic collection.  This is the key-agnostic marker
    /// of a genuine raised-leading-tone V→i (e.g. E→Am needs G♯ in a 0-sharp
    /// signature), distinguishing it from a purely-diatonic V→III tonicization
    /// (G→C uses the in-collection B).  Derived from signature fifths + pitch
    /// content ONLY — never the resolved key/mode.
    bool chromaticLeadingTone = false;
};

/// The aggregated global tonic anchor for a piece (or section span).
struct CadenceKeyAnchor {
    bool detected = false;   ///< false when no authentic cadence was found in the span
    int tonicPc = -1;        ///< winning cadential tonic pitch class (0–11)
    bool minorMode = false;  ///< winning mode (true = minor, false = major)
    double confidence = 0.0; ///< finality-weighted vote share of the winning (tonic, mode) ∈ [0,1]
    int cadenceCount = 0;    ///< number of authentic cadences detected in the span
};
```

`src/composing/analysis/chord/analysisutils.h` lines 66-118 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
}

/// Normalises any integer pitch or interval to a pitch class in [0, 11].
inline int normalizePc(int pitch)
{
    int pc = pitch % 12;
    return pc < 0 ? pc + 12 : pc;
}

/// True if pitch class \p pc is set in the 12-bit pitch-class \p mask.
/// \p pc is normalised first, so negative or out-of-range inputs are accepted.
inline bool pcInMask(uint16_t mask, int pc) noexcept
{
    return (mask >> normalizePc(pc)) & 1u;
}

/// 12-bit mask of the diatonic pitch classes of a key SIGNATURE (Ionian).
/// Signature `fifths` selects the seven consecutive circle-of-fifths positions
/// [fifths-1, fifths+5]; position i has pitch class (7·i) mod 12.  For fifths=0
/// this is {0,2,4,5,7,9,11} (C-major / A-minor natural collection).
/// Key-agnostic: depends ONLY on the notated signature, never a resolved mode.
inline uint16_t diatonicMaskFromFifths(int fifths) noexcept
{
    uint16_t m = 0;
    for (int i = fifths - 1; i <= fifths + 5; ++i) {
        m |= static_cast<uint16_t>(1u << normalizePc(7 * i));
    }
    return m;
}

/// 12-bit diatonic-collection mask of a LOCAL key given its tonic pitch class and
/// mode.  Major (\p isMajor true): the major scale {0,2,4,5,7,9,11}.  Minor
/// (\p isMajor false): natural minor PLUS the raised leading tone (harmonic minor,
/// {0,2,3,5,7,8,10,11}), so a genuine minor V→i's raised LT is in-collection.
/// Key-agnostic: built from (tonic, mode) alone, never a resolved key.
/// CONVENTION: the boolean is `isMajor`; a call site holding `minorMode` passes
/// `!minorMode`.
inline uint16_t collectionMask(int tonicPc, bool isMajor) noexcept
{
    static constexpr int kMajor[]     = { 0, 2, 4, 5, 7, 9, 11 };
    static constexpr int kMinorHarm[] = { 0, 2, 3, 5, 7, 8, 10, 11 }; // natural minor + raised 7
    uint16_t m = 0;
    if (isMajor) {
        for (int d : kMajor) {
            m |= static_cast<uint16_t>(1u << normalizePc(tonicPc + d));
        }
    } else {
        for (int d : kMinorHarm) {
            m |= static_cast<uint16_t>(1u << normalizePc(tonicPc + d));
        }
    }
    return m;
}
```

Its tests, with the chord rows and the right answers:

`src/composing/tests/localmodulationdetector_tests.cpp` lines 40-183 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp

using namespace mu::composing::analysis;

namespace {

uint16_t mask(std::initializer_list<int> pcs)
{
    uint16_t m = 0;
    for (int pc : pcs) {
        m |= static_cast<uint16_t>(1u << (((pc % 12) + 12) % 12));
    }
    return m;
}

CadenceRegionInput region(int startTick, int rootPc, ChordQuality q,
                          std::initializer_list<int> pcs)
{
    CadenceRegionInput r;
    r.startTick = startTick;
    r.endTick = startTick + 480;
    r.rootPc = rootPc;
    r.quality = q;
    r.pitchClassMask = mask(pcs);
    return r;
}

// Diatonic triads (480-tick regions). The constructor positions them on a 480 grid.
CadenceRegionInput Cmaj(int t) { return region(t, 0, ChordQuality::Major, { 0, 4, 7 }); }
CadenceRegionInput Gmaj(int t) { return region(t, 7, ChordQuality::Major, { 7, 11, 2 }); }
CadenceRegionInput Dmaj(int t) { return region(t, 2, ChordQuality::Major, { 2, 6, 9 }); }
CadenceRegionInput Emaj(int t) { return region(t, 4, ChordQuality::Major, { 4, 8, 11 }); }
CadenceRegionInput Fmaj(int t) { return region(t, 5, ChordQuality::Major, { 5, 9, 0 }); }
CadenceRegionInput Amin(int t) { return region(t, 9, ChordQuality::Minor, { 9, 0, 4 }); }
CadenceRegionInput Dmin(int t) { return region(t, 2, ChordQuality::Minor, { 2, 5, 9 }); }
CadenceRegionInput Emin(int t) { return region(t, 4, ChordQuality::Minor, { 4, 7, 11 }); }

} // namespace

// A single confirmed cadence (G→C) with a long surrounding consistent run is
// committed as one C-major span. Amin/Dmin are minor (never dominants) and
// F→G is not a fifth, so only the intended cadence fires.
TEST(LocalModulationDetector, SustainedConfirmedSpanCommitted)
{
    std::vector<CadenceRegionInput> regions = {
        Amin(0), Dmin(480), Fmaj(960), Gmaj(1440), Cmaj(1920),  // V(G)→I(C) at 1440→1920
    };
    const auto res = detectLocalModulations(regions, /*keySignatureFifths=*/0);
    ASSERT_EQ(res.spans.size(), 1u);
    EXPECT_EQ(res.spans[0].tonicPc, 0);
    EXPECT_FALSE(res.spans[0].minorMode);
    EXPECT_EQ(res.spans[0].establishmentChords, 5);
    EXPECT_GE(res.spans[0].confirmingCadenceCount, 1);
    EXPECT_EQ(res.spans[0].startTick, 0);
    EXPECT_EQ(res.spans[0].endTick, 1920 + 480);
}

// A confirmed cadence with too SHORT a run (< 5 chords) is NOT committed: a
// passing tonicization, not an established modulation (the conservative bar).
TEST(LocalModulationDetector, BriefRunNotCommitted)
{
    std::vector<CadenceRegionInput> regions = {
        Gmaj(0), Cmaj(480),   // a single V→I, only 2 consistent chords
    };
    const auto res = detectLocalModulations(regions, /*keySignatureFifths=*/0);
    EXPECT_TRUE(res.spans.empty());
}

// No authentic cadence ⇒ no candidate ⇒ no span (no major chord descends a fifth
// to a stable triad with its leading tone here).
TEST(LocalModulationDetector, NoCadenceNoSpan)
{
    std::vector<CadenceRegionInput> regions = {
        Dmin(0), Emin(480), Fmaj(960), Emin(1440), Dmin(1920), Amin(2400),
    };
    const auto res = detectLocalModulations(regions, /*keySignatureFifths=*/0);
    EXPECT_TRUE(res.spans.empty());
}

// A genuine modulation: a sustained C-major home with a G→C cadence, a sustained,
// cadence-confirmed G-major span (the dominant key), then a short return.  Both
// the home and the modulation commit; the key-agnostic anchor flags which is home.
TEST(LocalModulationDetector, HomeAndModulationSpansTagged)
{
    std::vector<CadenceRegionInput> regions = {
        Amin(0), Dmin(480), Gmaj(960), Cmaj(1440),                 // home C, G→I cadence
        Amin(1920), Dmaj(2400), Gmaj(2880),                        // modulate: D→G cadence
        Emin(3360), Dmaj(3840), Gmaj(4320),                        // sustain G: D→G cadence
        Dmin(4800), Gmaj(5280), Cmaj(5760),                        // return: G→C final cadence
    };
    const auto res = detectLocalModulations(regions, /*keySignatureFifths=*/0);
    ASSERT_EQ(res.spans.size(), 2u);
    EXPECT_TRUE(res.anchor.detected);

    // Two spans, one for C major (pc 0) and one for G major (pc 7); the
    // key-agnostic anchor tags exactly one of them as the home key (which one is
    // the home is a near-tie between C and G here — the robust invariant is that
    // exactly one is home and one is a modulation).
    std::set<int> tonics;
    int agree = 0, minorCount = 0;
    for (const auto& s : res.spans) {
        tonics.insert(s.tonicPc);
        if (s.agreesWithAnchor) ++agree;
        if (s.minorMode) ++minorCount;
    }
    EXPECT_EQ(tonics, (std::set<int>{ 0, 7 }));
    EXPECT_EQ(minorCount, 0);
    EXPECT_EQ(agree, 1);
}

// Minor-key modulation: a raised-leading-tone E→Am cadence with a sustained
// A-minor run is committed as a minor span (the raised LT G# is in the harmonic
// collection, so it does not count as a chromatic intrusion).
TEST(LocalModulationDetector, MinorKeyRaisedLeadingToneSpan)
{
    std::vector<CadenceRegionInput> regions = {
        Amin(0), Dmin(480), Fmaj(960), Emaj(1440), Amin(1920),   // V(E)→i(Am) at 1440→1920
    };
    const auto res = detectLocalModulations(regions, /*keySignatureFifths=*/0);
    ASSERT_EQ(res.spans.size(), 1u);
    EXPECT_EQ(res.spans[0].tonicPc, 9);
    EXPECT_TRUE(res.spans[0].minorMode);
    EXPECT_EQ(res.spans[0].establishmentChords, 5);
}

// Heavily-chromatic regions (root foreign to the key) are NOT consistent, so they
// get no assignment and break the run: the cadence's run is only the 2 cadence
// chords → not committed.
TEST(LocalModulationDetector, ChromaticRegionBreaksRun)
{
    auto Dbmaj = [](int t){ return region(t, 1, ChordQuality::Major, { 1, 5, 8 }); }; // root foreign to C
    std::vector<CadenceRegionInput> regions = {
        Dbmaj(0), Dbmaj(480), Dbmaj(960), Gmaj(1440), Cmaj(1920),
    };
    const auto res = detectLocalModulations(regions, /*keySignatureFifths=*/0);
    EXPECT_TRUE(res.spans.empty());
}

// Empty input ⇒ empty result, anchor undetected.
TEST(LocalModulationDetector, EmptyInput)
{
    const auto res = detectLocalModulations({}, 0);
    EXPECT_TRUE(res.spans.empty());
    EXPECT_FALSE(res.anchor.detected);
}
```
