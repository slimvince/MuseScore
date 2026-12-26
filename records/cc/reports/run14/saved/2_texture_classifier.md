# Item 2: the texture classifier

Saved from code that run 14 deletes **after** this file exists (loss check C8; plan step 1; the user, 2026-12-25 13:57).

**Its place in git:** tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`: `src/composing/analysis/voiceleading/textureclassifier.h`, `textureclassifier.cpp`, `textureclassifierreference.h`, and `src/composing/tests/voiceleading_tests.cpp` from line 360.

## What it does, in plain words

Listen to how the voices of a passage move. In a Bach chorale each voice goes mostly by step, and the voices move against each other. In a Mozart sonata one hand sings while the other plays a broken chord: usually only one voice moves at a time. In Chopin the leaps are large. The classifier counts such things, 20 numbers in all, and says which of four textures the passage resembles most. If it resembles none, or two almost equally, it says so.

| Kind (name in the code) | Meaning | Pieces it was made from |
|---|---|---|
| Contrapuntal | independent voices moving by step, as in chorales and trio sonatas | 325 |
| HomophonicClassical | melody with accompaniment, classical keyboard writing | 395 |
| HomophonicPianistic | melody with accompaniment, wide leaps, Romantic piano | 329 |
| ModerateMixed | restrained or mixed, much early music | 360 |

The names were given afterwards to four groups that a program found by itself.

## The 20 quantities

First, what counts as a voice: the notes of one staff and voice that sound, are visible and belong to a staff that takes part. Where a voice plays a chord, only its top note counts.

**Quantities 0 to 15: how far each voice moves.** Take the distance in semitones from each note to the next in the same voice, up or down alike, and put the distances of all voices together. Each quantity is a share of that total.

**Quantities 16 to 19: how two voices move together.** For every pair of voices with more than one note each, stop at each moment where either one starts a note; a held note keeps its pitch. Compare each moment with the one before:
- parallel: both move the same way and the distance between them stays exactly the same in semitones;
- similar: both move the same way and the distance changes;
- contrary: they move in opposite ways;
- oblique: exactly one moves.

Moments where neither moves are left out. Each quantity is a share of all moments, over all pairs.

The table gives each quantity with its average and spread over the n=1409 pieces, and the four kinds' centre values. A centre value is in units of spread: 0 is average, 1 is one spread above it.

| No. | Quantity | Average | Spread | Contrapuntal | HomophonicClassical | HomophonicPianistic | ModerateMixed |
|---|---|---|---|---|---|---|---|
| 0 | share of melodic intervals of 0 semitones (a repeated note) | 0.111097945 | 0.0834753772 | 0.0446282799 | -0.334772892 | -0.572316578 | 0.850064599 |
| 1 | share of intervals of 1 semitone, up or down | 0.175497795 | 0.0771656267 | 0.94227396 | -0.182098935 | -1.22136924 | 0.465334786 |
| 2 | share of intervals of 2 semitones, up or down | 0.243679987 | 0.116203517 | 1.18892953 | -0.347908494 | -1.20802644 | 0.412395718 |
| 3 | share of intervals of 3 semitones, up or down | 0.0995233237 | 0.053066257 | -1.00429858 | 0.554049832 | 0.762976975 | -0.398533523 |
| 4 | share of intervals of 4 semitones, up or down | 0.0708212637 | 0.0401415969 | -0.796241481 | 0.369391399 | 0.967463844 | -0.570629795 |
| 5 | share of intervals of 5 semitones, up or down | 0.0833471145 | 0.0326702142 | -0.256690888 | 0.0790550238 | 0.724456143 | -0.517078519 |
| 6 | share of intervals of 6 semitones, up or down | 0.0183093491 | 0.0200659441 | -0.712035041 | 0.201014444 | 0.989624764 | -0.482155179 |
| 7 | share of intervals of 7 semitones, up or down | 0.0591050614 | 0.0376663883 | -0.418484565 | 0.0691109203 | 0.821029761 | -0.448361447 |
| 8 | share of intervals of 8 semitones, up or down | 0.0227146692 | 0.0195011845 | -0.732881949 | 0.328075661 | 0.893927249 | -0.515292549 |
| 9 | share of intervals of 9 semitones, up or down | 0.0228276691 | 0.0218940193 | -0.782113035 | 0.297464163 | 0.929128974 | -0.469430669 |
| 10 | share of intervals of 10 semitones, up or down | 0.0146353501 | 0.016476618 | -0.726358216 | 0.278094151 | 0.854664111 | -0.430459061 |
| 11 | share of intervals of 11 semitones, up or down | 0.00665431252 | 0.00873026147 | -0.629458393 | 0.231377105 | 0.867827213 | -0.4787087 |
| 12 | share of intervals of 12 semitones or more | 0.0717861585 | 0.0639049487 | -0.657570505 | 0.148093661 | 1.08271187 | -0.558329963 |
| 13 | share of repeats (0 semitones; the same number as quantity 0) | 0.111097945 | 0.0834753772 | 0.0446282799 | -0.334772892 | -0.572316578 | 0.850064599 |
| 14 | share of steps (1 or 2 semitones) | 0.419177783 | 0.18101032 | 1.16495543 | -0.300977146 | -1.29619486 | 0.463121019 |
| 15 | share of leaps (3 semitones or more) | 0.469724272 | 0.207640713 | -1.03348864 | 0.39696099 | 1.36003669 | -0.745466267 |
| 16 | share of parallel motion | 0.0436298614 | 0.0509998461 | 0.773846679 | -0.413270654 | -0.291462735 | 0.0212027144 |
| 17 | share of similar motion | 0.0884649606 | 0.0605203532 | 1.29209573 | -0.54779997 | -0.426698976 | -0.175461561 |
| 18 | share of contrary motion | 0.109889031 | 0.0803472909 | 1.38273262 | -0.600863342 | -0.500149811 | -0.13193832 |
| 19 | share of oblique motion | 0.758016147 | 0.161537453 | -1.41616059 | 0.634574388 | 0.500653001 | 0.124667976 |

"Spread" is the standard deviation. The table is taken from `textureclassifierreference.h` by a script; the values are quoted again below as they stand.

## The rule

1. Fewer than two voices with more than one note: no answer. Fewer than 8 moments with motion, or fewer than 8 melodic distances: no answer.
2. Turn each quantity into units of spread: (value - average) / (spread + 1e-9).
3. Measure the straight-line distance to each of the four sets of centre values.
4. Closeness = exp(-distance / 2.6734128). The kind with the largest closeness is the answer; all four are kept, with their shares.
5. Certainty = the largest closeness minus the second largest.
6. If the largest closeness is below 0.129574792, it resembles none: no answer. If the certainty is below 0.00718666965, two are too alike: no answer.

The whole selection gets one answer. An option, switched off, took in more bars when a selection was too short: 2 bars at a time (1920 ticks a bar), at most 4 times, until the answer stayed the same and the certainty moved by less than 1e-3.

## The three default limits

Named values in `src/composing/analysis/voiceleading/textureclassifierreference.h`:

| Name in the code | Value | Line | The code's own remark |
|---|---|---|---|
| `kVlFitScaleDefault` | 2.6734128 | 36 | median best-distance |
| `kVlFitFloorDefault` | 0.129574792 | 37 | ~p05 of best-fit exp(-dBest/scale) |
| `kVlMarginFloorDefault` | 0.00718666965 | 38 | ~p05 of best-vs-second fit margin |

They were read off the pieces the kinds were made from: the first is the middle value of the distance to the nearest kind; the other two are about the lowest 5 % of closeness and of certainty. They were never fitted to a purpose.

Other constants, all **set by hand**:

Named values in `src/composing/analysis/voiceleading/voiceleadingprofiles.h`:

| Name in the code | Value | Line | The code's own remark |
|---|---|---|---|
| `kMinIntervals` | 8 | 79 | vl_profile: < 8 intervals -> undefined |
| `kMinMotionEvents` | 8 | 80 | vl_profile_B: min_events=8 total motions |

Named values in `src/composing/analysis/voiceleading/textureclassifier.h`:

| Name in the code | Value | Line | The code's own remark |
|---|---|---|---|
| `enableExtension` | false | 162 | DORMANT default OFF (no request fires; byte-identical) |
| `maxSteps` | 4 | 163 | hard bound — the §3.7 safety cap (settings) |
| `incrementBars` | 2 | 164 | extension increment in bars (the requester's natural unit) |
| `ticksPerBar` | 1920 | 165 | bars->ticks default (4/4 at 480/quarter); precision-phase |

Named values in `src/composing/analysis/voiceleading/textureclassifier.cpp`:

| Name in the code | Value | Line | The code's own remark |
|---|---|---|---|
| `kConvergenceEps` | 1e-3 | 37 |  |

## Its study

In the repository at the tag:

| What | Where |
|---|---|
| Method and first trial | `cowork_idiom_discovery_design.md`, `cowork_idiom_discovery_findings.md` |
| Instruction and report of the study | `records/cc/instructions/cc_instruction_vl_idiom_discovery.md`, `records/cc/reports/cc_vl_idiom_discovery_report.md` |
| Design of the classifier | `cowork_voiceleading_axis_design.md`, sections 5.3 and 9 |
| Scripts | `idiom_discovery/parsers/voiceleading.py`, `voiceleading2.py`, `idiom_discovery/run_vl_discovery.py`, `run_vl_orthogonality.py`, `run_vl_feature_space.py` |
| Their printed results | `idiom_discovery/vl_discovery_out.txt`, `vl_orthogonality_out.txt` |
| Decisions | D-388, D-390, D-393, D-395, D-396 (`decisions/group_H.md`), D-085 |
| Does it help the analysis? | `records/cowork/fix_plan/texture_2026_12_25/does_texture_help_2026_12_25.md` |

What it found:
- 2102 pieces / 45 note-level sources, at most 80 from each source, gave the n=1409 pieces. They were sorted into four groups by KMeans(K=4, random_state=0, n_init=10), sklearn 1.9.0.
- The rule above puts a piece in its own group in 0.918 of cases (agreement ARI 0.791, where 1 is full and 0 is chance). Two other ways gave two-stage 0.716, motion-only 0.258. This is measured on the same pieces it was made from.
- How voices move together separates textures better than how far each one moves. Texture is almost unrelated to harmonic style: agreement 0.030 on 1,283 pieces.
- For chords, the label adds 0.1 to 0.2 points in a simple test. **In the full program it is untested.** The plan's trial is in step 5 ("Texture trial").

**What is missing:**
1. **`vl_records.pkl`**, the study's stored counts for the 2102 pieces. It was written to the computer's temporary folder. It is not in the repository and no longer on this computer (looked for on 2026-12-26 in the temporary folder and the repository folder).
2. **The group each piece was put in.** Only counts per group are recorded.
3. **The music**, which git does not hold: 41 collections under `tools/dcml/*/notes/`, and three folders under `corpora/expl/curated_mxl/` (Steely Dan, Piazzolla, Hiromi). They are on this computer today. The chorales come with the Python package music21.
4. **The scripts of the study of 2026-12-25** on whether texture helps. Its report is there, its scripts are not in the repository.

The averages, spreads and centre values can therefore not be made again exactly without counting the music anew (`VL_RELOAD=1`; the report says 67 seconds). A new count is not guaranteed to give the same numbers.

**Two warnings for a rebuild.**
- `run_vl_feature_space.py` writes its result to `src/composing/analysis/voiceleading/textureclassifierreference.h`. Run after the deletion, it would put that file back.
- The study did not take the top note everywhere for quantities 0 to 15: in the 41 collections it counted every note of a chord, one after another (report section 6, "View A explosion asymmetry"). The program takes only the top note. So for piano music full of chords the stored averages do not describe quite the same thing that the program measures.

## Why it was kept

The user ruled that it may go only when its description, values, study and git place are saved and the trial stands in the plan. The plan's condition was committed in `d6db22e901`. The code that follows each voice (`voicelinearview`, `voiceleadingprofiles`) **stays**.

Already saved before: R05-21 (all averages, spreads, centre values and limits), R15-10. New here: the code whole, the definitions, the table, the study's places and what is missing.

## The code

`src/composing/analysis/voiceleading/textureclassifier.h` lines 77-180 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
/// The four data-derived voice-leading idioms (findings v2.0; spec §0). Enum order
/// MATCHES the centroid order in textureclassifierreference.h — TextureClass(k) is the
/// class of kVlRefCentroidZ[k]. Names are post-hoc readings of cluster signatures,
/// provisional like the harmonic-idiom names.
enum class TextureClass {
    Contrapuntal = 0,        ///< contrapuntal part-writing (stepwise, contrary/similar; low oblique/leap)
    HomophonicClassical = 1, ///< homophonic melody+accompaniment, classical keyboard figuration
    HomophonicPianistic = 2, ///< homophonic, romantic/virtuosic pianistic (leap-elevated)
    ModerateMixed = 3        ///< the moderate/mixed early-music cluster
};

/// Why a classification abstained (contract U5 semantics). None = committed.
enum class AbstentionReason {
    None,
    NoPair,        ///< < 2 profile-eligible voices — no voice pairs, motion undefined (v1)
    TooFewSamples, ///< motion below the evidential floor, or interval profile undefined
    LowMargin,     ///< best-vs-second margin below the margin floor
    LowFit         ///< best absolute fit below the fit floor (resembles no reference class)
};

/// One class's fit — carried for ALL classes in the ranked list (zero information loss).
struct ClassFit {
    TextureClass cls = TextureClass::ModerateMixed;
    double distance = 0.0;   ///< z-space euclidean distance to this class's centroid
    double fit = 0.0;        ///< exp(-distance/fitScale) — absolute fit in (0,1]
    double weight = 0.0;     ///< normalized fit (sum to 1 over classes) — the ranked-list weight
};

/// One voice-leading-span: the range, the committed idiom + the full ranked list of ALL
/// class fits with weights, the Class-M confidence, and the honest marks (§7).
struct VoiceLeadingSpan {
    int startTick = 0;
    int endTick = 0;

    TextureClass committed = TextureClass::ModerateMixed;   ///< top of `ranked` (meaningful iff !abstained)
    std::vector<ClassFit> ranked;                           ///< ALL classes, fit-descending (empty iff no feature)
    double confidence = 0.0;                                ///< Class-M texture-of-span, squashed [0,1]

    bool abstained = false;
    AbstentionReason reason = AbstentionReason::None;

    ReductionRule reduction = ReductionRule::TopNote;       ///< provenance: the reduction the profiles used
    int motionSampleCount = 0;                              ///< the evidence the decision rested on

    // §7 bounded-context provenance (the evidence span the classification actually saw,
    // and whether it was truncated at a selection edge). For a non-extending classify
    // these mirror [startTick, endTick).
    int evidenceStartTick = 0;
    int evidenceEndTick = 0;
    bool clippedBySelectionEdge = false;   ///< rested on a window truncated at a NON-score loaded edge
    bool cueDenied = false;                ///< a decision-relevant extension request was refused (hard bound)
};

/// Precision-phase classifier constants (documented defaults from the fit distribution;
/// NOT tuned — the firewall). Defaults come from textureclassifierreference.h.
struct TextureClassifierParams {
    double fitScale = kVlFitScaleDefault;       ///< distance -> fit scale (median best-distance)
    double fitFloor = kVlFitFloorDefault;       ///< min absolute best fit (~p05)
    double marginFloor = kVlMarginFloorDefault; ///< min best-vs-second fit margin (~p05)
    int evidentialFloor = kMinMotionEvents;     ///< min motion-sample count (study min_events)
};

/// Build the 20-d raw feature (interval A[0..15] then motion B[16..19]) in the
/// reference's declared order. Exposed for inspection / tests.
std::array<double, kVlFeatureDim> buildFeature(const MotionProfile& motion, const IntervalProfile& interval);

/// Classify ONE span (whole-selection granularity, v1) from its profiles. Emits the
/// full ranked list; abstains per the three floors / no-pair rule. Pure — no note-model
/// dependency — so the oracle tests inject hand-built profiles.
VoiceLeadingSpan classifyTexture(const MotionProfile& motion, const IntervalProfile& interval,
                                 int startTick, int endTick,
                                 const TextureClassifierParams& params = {});

// ── VL-C's bounded-context extension requester (Task D; spec §8) ───────────────
//
// The discovery rule, coded + tested (a component ships with its extension behavior).
// The cue fires iff the profile rests on fewer samples than the evidential floor AND
// the classification margin is below the margin floor. The requester owns the loop —
// it calls NoteModel::extend (later first, then earlier), re-builds the view + profiles
// + classification over the enlarged loaded span each step, and stops when the
// classification and its margin stop changing under further context (convergence), or
// at the hard bound (settings cap) or the score boundary. Whole-score selection => the
// loaded edges ARE the score bounds => no cue fires (inertness).

struct VlExtensionParams {
    bool enableExtension = false;   ///< DORMANT default OFF (no request fires; byte-identical)
    int maxSteps = 4;               ///< hard bound — the §3.7 safety cap (settings)
    int incrementBars = 2;         ///< extension increment in bars (the requester's natural unit)
    int ticksPerBar = 1920;        ///< bars->ticks default (4/4 at 480/quarter); precision-phase
};

/// Classify a SELECTION with bounded-context extension (spec §8; the L4/L5 requester
/// pattern). @p model is taken BY VALUE so the loop extends a private copy (the
/// caller's model is untouched). Output covers the SELECTION (its range is
/// [selectionStart, selectionEnd)); extended context is EVIDENCE, informing the profile,
/// never separately labelled (§2 invariant). The final evidence span + truncation
/// provenance ride the result. With enableExtension OFF, or selection == whole score, NO
/// extension fires. DORMANT: no production consumer.
VoiceLeadingSpan classifySelectionExtending(notemodel::NoteModel model,
                                            int selectionStart, int selectionEnd,
                                            const TextureClassifierParams& params = {},
                                            const VlExtensionParams& ext = {});

} // namespace mu::composing::analysis::voiceleading
```

`src/composing/analysis/voiceleading/textureclassifierreference.h` lines 1-40 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// GENERATED by idiom_discovery/run_vl_feature_space.py — DO NOT EDIT BY HAND.
// VL-C texture-classifier reference set (spec cowork_voiceleading_axis_design.md §5.3).
//
// PROVENANCE (the shipped-parameter contract, §5.3):
//   run          : run_vl_feature_space.py feature-space measurement, CC 2026-07-03
//   corpus state : study cache vl_records.pkl — 2102 pieces / 45 note-level sources
//                  (findings v2.0; cc_vl_idiom_discovery_report.md)
//   feature space: WINNER = z-scored concatenation (ABz); nearest-centroid reproduces
//                  the ratified AB K=4 partition at ARI=0.791 accuracy=0.918
//                  (two-stage 0.716, motion-only 0.258 — §5.3 candidates).
//   clustering   : KMeans(K=4, random_state=0, n_init=10), sklearn 1.9.0; cap=80/source
//   fit space    : mean/std over the cap=80 fit set (n=1409); z-space euclidean nearest-centroid.
//   feature order (20-d): A[0..11]=P(|iv|=k) k0..11, A[12]=P(|iv|>=12), A[13]=repeat,
//                  A[14]=step, A[15]=leap, B[16]=parallel, B[17]=similar, B[18]=contrary, B[19]=oblique.
#pragma once
#include <array>

namespace mu::composing::analysis::voiceleading {

inline constexpr int kVlFeatureDim = 20;
inline constexpr int kVlTextureClassCount = 4;

// Raw-feature normalization (subtract mean, divide by std+1e-9) then nearest-centroid in z-space.
inline constexpr std::array<double, 20> kVlRefMean = { 0.111097945, 0.175497795, 0.243679987, 0.0995233237, 0.0708212637, 0.0833471145, 0.0183093491, 0.0591050614, 0.0227146692, 0.0228276691, 0.0146353501, 0.00665431252, 0.0717861585, 0.111097945, 0.419177783, 0.469724272, 0.0436298614, 0.0884649606, 0.109889031, 0.758016147 };
inline constexpr std::array<double, 20> kVlRefStd  = { 0.0834753772, 0.0771656267, 0.116203517, 0.053066257, 0.0401415969, 0.0326702142, 0.0200659441, 0.0376663883, 0.0195011845, 0.0218940193, 0.016476618, 0.00873026147, 0.0639049487, 0.0834753772, 0.18101032, 0.207640713, 0.0509998461, 0.0605203532, 0.0803472909, 0.161537453 };

// Class centroids in z-space, in enum order (Contrapuntal, HomophonicClassical, HomophonicPianistic, ModerateMixed).
inline constexpr std::array<std::array<double, 20>, 4> kVlRefCentroidZ = {{
    {{ 0.0446282799, 0.94227396, 1.18892953, -1.00429858, -0.796241481, -0.256690888, -0.712035041, -0.418484565, -0.732881949, -0.782113035, -0.726358216, -0.629458393, -0.657570505, 0.0446282799, 1.16495543, -1.03348864, 0.773846679, 1.29209573, 1.38273262, -1.41616059 }},  // Contrapuntal (n=325)
    {{ -0.334772892, -0.182098935, -0.347908494, 0.554049832, 0.369391399, 0.0790550238, 0.201014444, 0.0691109203, 0.328075661, 0.297464163, 0.278094151, 0.231377105, 0.148093661, -0.334772892, -0.300977146, 0.39696099, -0.413270654, -0.54779997, -0.600863342, 0.634574388 }},  // HomophonicClassical (n=395)
    {{ -0.572316578, -1.22136924, -1.20802644, 0.762976975, 0.967463844, 0.724456143, 0.989624764, 0.821029761, 0.893927249, 0.929128974, 0.854664111, 0.867827213, 1.08271187, -0.572316578, -1.29619486, 1.36003669, -0.291462735, -0.426698976, -0.500149811, 0.500653001 }},  // HomophonicPianistic (n=329)
    {{ 0.850064599, 0.465334786, 0.412395718, -0.398533523, -0.570629795, -0.517078519, -0.482155179, -0.448361447, -0.515292549, -0.469430669, -0.430459061, -0.4787087, -0.558329963, 0.850064599, 0.463121019, -0.745466267, 0.0212027144, -0.175461561, -0.13193832, 0.124667976 }},  // ModerateMixed (n=360)
}};

// Precision-phase floor DEFAULTS derived from the fit distribution over the fit set (documented, NOT tuned).
inline constexpr double kVlFitScaleDefault  = 2.6734128;  // median best-distance
inline constexpr double kVlFitFloorDefault  = 0.129574792;  // ~p05 of best-fit exp(-dBest/scale)
inline constexpr double kVlMarginFloorDefault = 0.00718666965;  // ~p05 of best-vs-second fit margin

} // namespace mu::composing::analysis::voiceleading
```

`src/composing/analysis/voiceleading/textureclassifier.cpp` lines 22-229 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp

#include "composing/analysis/voiceleading/textureclassifier.h"

#include <algorithm>
#include <cmath>

#include "composing/analysis/voiceleading/voicelinearview.h"

namespace mu::composing::analysis::voiceleading {

namespace {

// Convergence epsilon for the extension stop condition (bounded-context §3.6): the
// classification "stops changing" when the committed class is stable AND the confidence
// margin moves less than this. Precision-phase (the firewall), NOT tuned.
constexpr double kConvergenceEps = 1e-3;

double clamp01(double x)
{
    return x < 0.0 ? 0.0 : (x > 1.0 ? 1.0 : x);
}

} // namespace

std::array<double, kVlFeatureDim> buildFeature(const MotionProfile& motion, const IntervalProfile& interval)
{
    // The reference's declared order: interval A[0..15] then motion B[16..19].
    //   A[0..11]=P(|iv|=k), A[12]=P(|iv|>=12), A[13]=repeat, A[14]=step, A[15]=leap,
    //   B[16]=parallel, B[17]=similar, B[18]=contrary, B[19]=oblique.
    std::array<double, kVlFeatureDim> f{};
    for (int k = 0; k < 13; ++k) {
        f[static_cast<std::size_t>(k)] = interval.hist[static_cast<std::size_t>(k)];
    }
    f[13] = interval.repeat;
    f[14] = interval.step;
    f[15] = interval.leap;
    f[16] = motion.parallel;
    f[17] = motion.similar;
    f[18] = motion.contrary;
    f[19] = motion.oblique;
    return f;
}

VoiceLeadingSpan classifyTexture(const MotionProfile& motion, const IntervalProfile& interval,
                                 int startTick, int endTick, const TextureClassifierParams& params)
{
    VoiceLeadingSpan span;
    span.startTick = startTick;
    span.endTick = endTick;
    span.evidenceStartTick = startTick;
    span.evidenceEndTick = endTick;
    span.reduction = motion.reduction;
    span.motionSampleCount = motion.sampleCount;

    // No voice pairs -> the motion profile is undefined by construction: a single-voice
    // selection abstains NO-PAIR (never interval-only classification, v1; spec §5.3).
    if (motion.eligibleVoiceCount < 2) {
        span.abstained = true;
        span.reason = AbstentionReason::NoPair;
        return span;
    }
    // The evidential floor: too few motion samples to support a decision, or the interval
    // half of the feature is undefined (< 8 intervals).
    if (motion.sampleCount < params.evidentialFloor || !interval.defined) {
        span.abstained = true;
        span.reason = AbstentionReason::TooFewSamples;
        return span;
    }

    // Feature -> z-space -> nearest-centroid over the shipped reference (winning space
    // ABz, textureclassifierreference.h). fit = exp(-distance/fitScale); weight = softmax.
    const std::array<double, kVlFeatureDim> feat = buildFeature(motion, interval);
    std::array<double, kVlFeatureDim> z{};
    for (std::size_t d = 0; d < kVlFeatureDim; ++d) {
        z[d] = (feat[d] - kVlRefMean[d]) / (kVlRefStd[d] + 1e-9);
    }

    const double scale = (params.fitScale > 0.0) ? params.fitScale : 1.0;
    span.ranked.reserve(static_cast<std::size_t>(kVlTextureClassCount));
    double fitSum = 0.0;
    for (int k = 0; k < kVlTextureClassCount; ++k) {
        double sq = 0.0;
        for (std::size_t d = 0; d < kVlFeatureDim; ++d) {
            const double diff = z[d] - kVlRefCentroidZ[static_cast<std::size_t>(k)][d];
            sq += diff * diff;
        }
        ClassFit cf;
        cf.cls = static_cast<TextureClass>(k);
        cf.distance = std::sqrt(sq);
        cf.fit = std::exp(-cf.distance / scale);
        fitSum += cf.fit;
        span.ranked.push_back(cf);
    }
    for (ClassFit& cf : span.ranked) {
        cf.weight = (fitSum > 0.0) ? cf.fit / fitSum : 0.0;
    }
    // Rank by fit descending (== distance ascending). Ties broken by enum order (stable).
    std::stable_sort(span.ranked.begin(), span.ranked.end(),
                     [](const ClassFit& a, const ClassFit& b) { return a.fit > b.fit; });

    span.committed = span.ranked.front().cls;
    const double bestFit = span.ranked.front().fit;
    const double secondFit = (span.ranked.size() > 1) ? span.ranked[1].fit : 0.0;
    const double margin = bestFit - secondFit;               // in [0,1)
    span.confidence = clamp01(margin);                       // Class-M, squashed (R5)

    // Abstention (contract U5): fit floor first (resembles no reference class), then
    // margin floor (a near-tie). The ranked list is CARRIED either way (zero loss).
    if (bestFit < params.fitFloor) {
        span.abstained = true;
        span.reason = AbstentionReason::LowFit;
    } else if (margin < params.marginFloor) {
        span.abstained = true;
        span.reason = AbstentionReason::LowMargin;
    }
    return span;
}

VoiceLeadingSpan classifySelectionExtending(notemodel::NoteModel model,
                                            int selectionStart, int selectionEnd,
                                            const TextureClassifierParams& params,
                                            const VlExtensionParams& ext)
{
    using Direction = notemodel::NoteModel::Direction;

    // One classification over the model's CURRENT loaded span (the profiles see the
    // loaded span = selection + any extended evidence; the labelled range stays the
    // selection). Evidence-span provenance rides the result.
    auto classifyCurrent = [&]() -> VoiceLeadingSpan {
        const VoiceLinearView view = buildVoiceLinearView(model);
        const MotionProfile motion = computeMotionProfile(view, nullptr);
        const IntervalProfile interval = computeIntervalProfileAggregate(view);
        VoiceLeadingSpan r = classifyTexture(motion, interval, selectionStart, selectionEnd, params);
        r.evidenceStartTick = model.loadedStart();
        r.evidenceEndTick = model.loadedEnd();
        return r;
    };

    VoiceLeadingSpan cur = classifyCurrent();

    // Stop reasons for honest provenance at loop exit.
    enum class Stop { CueCleared, Converged, ScoreBoundary, HardBound };
    Stop stop = Stop::CueCleared;

    if (ext.enableExtension) {
        const int incTicks = std::max(1, ext.incrementBars * ext.ticksPerBar);
        int steps = 0;
        for (;;) {
            const bool cueFires = (cur.motionSampleCount < params.evidentialFloor)
                                  && (cur.confidence < params.marginFloor);
            if (!cueFires) { stop = Stop::CueCleared; break; }
            if (steps >= ext.maxSteps) { stop = Stop::HardBound; break; }
            const bool canLater = model.loadedEnd() < model.scoreEnd();
            const bool canEarlier = model.loadedStart() > model.scoreStart();
            if (!canLater && !canEarlier) { stop = Stop::ScoreBoundary; break; }

            // Direction: later first, then earlier (spec §8) — grow later until the score
            // end, then switch to earlier. L1 extend() clamps at the score boundary.
            bool grew = false;
            if (canLater) {
                const int before = model.loadedEnd();
                model.extend(Direction::Later, incTicks);
                grew = model.loadedEnd() > before;
            } else {
                const int before = model.loadedStart();
                model.extend(Direction::Earlier, incTicks);
                grew = model.loadedStart() < before;
            }
            if (!grew) { stop = Stop::ScoreBoundary; break; }   // defensive: nothing loaded
            ++steps;

            const VoiceLeadingSpan prev = cur;
            cur = classifyCurrent();
            // Convergence (§3.6): a COMMITTED classification and its margin stopped
            // changing under further context. Guarded on !abstained on BOTH sides — two
            // starved/abstained results are trivially "unchanged", which is not
            // convergence (the profile is still below the evidential floor and must keep
            // extending toward the hard bound / score boundary), so they never count.
            if (!cur.abstained && !prev.abstained
                && cur.committed == prev.committed
                && std::abs(cur.confidence - prev.confidence) < kConvergenceEps) {
                stop = Stop::Converged;
                break;
            }
        }
    }

    // Honest marks (§7). The range stays the SELECTION; the evidence span is what the
    // final classification actually saw.
    cur.startTick = selectionStart;
    cur.endTick = selectionEnd;
    const bool hasUnloadedContext = (model.loadedStart() > model.scoreStart())
                                    || (model.loadedEnd() < model.scoreEnd());
    const bool starved = (cur.motionSampleCount < params.evidentialFloor) || cur.abstained;
    if (starved && hasUnloadedContext) {
        // The classification rests on a window truncated at a NON-score loaded edge — a
        // truncated result is never presented as complete (§3 item 10).
        cur.clippedBySelectionEdge = true;
    }
    if (ext.enableExtension && stop == Stop::HardBound && hasUnloadedContext) {
        // A decision-relevant extension request was refused because the hard bound was
        // spent (a score-boundary stop is not a denial — nothing was requestable there).
        cur.cueDenied = true;
    }
    return cur;
}

} // namespace mu::composing::analysis::voiceleading
```

The definitions of the quantities, from code that stays, quoted so that this file stands alone:

`src/composing/analysis/voiceleading/voiceleadingprofiles.h` lines 74-120 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// The four standard counterpoint motion types (spec §0). Both-static samples are not
// a type — they are DROPPED (classifyMotion returns false).
enum class MotionType { Parallel, Similar, Contrary, Oblique };

// Study-pinned feature-definition minimums (voiceleading.py / voiceleading2.py).
inline constexpr int kMinIntervals = 8;      ///< vl_profile: < 8 intervals -> undefined
inline constexpr int kMinMotionEvents = 8;   ///< vl_profile_B: min_events=8 total motions

/// One classified per-sample motion event (spec §5.2 — a fact, exposed alongside the
/// rates). The pair is (lower-line u, higher-line v) in (staff, voice) order; the
/// harmonic interval is the SIGNED semitone difference pitchU - pitchV (the quantity
/// the semitone-exact parallel test compares).
struct MotionEvent {
    int staffU = 0, voiceU = 0;          ///< line u (the lower-indexed line of the pair)
    int staffV = 0, voiceV = 0;          ///< line v (the higher-indexed line)
    int sampleTick = 0;                  ///< the arrival sample tick t (of `after`)
    MotionType type = MotionType::Oblique;
    int harmonicIntervalBefore = 0;      ///< pitchU - pitchV at the previous sample
    int harmonicIntervalAfter = 0;       ///< pitchU - pitchV at this sample
};

/// The voice-pair motion-type rates of a span (View B). Length-normalized over all
/// pairs; `sampleCount` is the total classified motions; `defined` iff
/// sampleCount >= kMinMotionEvents.
struct MotionProfile {
    double parallel = 0.0;
    double similar = 0.0;
    double contrary = 0.0;
    double oblique = 0.0;
    int sampleCount = 0;                 ///< total classified motions across all pairs
    int eligibleVoiceCount = 0;          ///< # lines with >= 2 profile-eligible events (a pair needs 2)
    int voicePairCount = 0;              ///< # concurrent voice pairs aggregated
    ReductionRule reduction = ReductionRule::TopNote;
    bool defined = false;                ///< sampleCount >= kMinMotionEvents
};

/// The melodic-interval statistics of a span (View A). `hist[0..11]` = P(|iv|=k),
/// `hist[12]` = P(|iv|>=12). repeat=P(|iv|=0), step=P(1<=|iv|<=2), leap=P(|iv|>2).
/// `defined` iff intervalCount >= kMinIntervals.
struct IntervalProfile {
    std::array<double, 13> hist{};       ///< P(|iv|=0..11), then P(|iv|>=12)
    double repeat = 0.0;
    double step = 0.0;
    double leap = 0.0;
    int intervalCount = 0;
    bool defined = false;                ///< intervalCount >= kMinIntervals
};
```

`src/composing/analysis/voiceleading/voiceleadingprofiles.cpp` lines 39-223 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
bool classifyMotion(int pu0, int pu1, int pv0, int pv1, MotionType& out)
{
    // voiceleading2._motion, verbatim arithmetic:
    //   du,dv = sign of each voice's motion.
    //   both static      -> None (return false, both-static drop).
    //   exactly one moves -> oblique.
    //   opposite dirs     -> contrary.
    //   same dir          -> parallel iff (pu1-pv1)==(pu0-pv0) [semitone-exact], else similar.
    const int du = sign(pu1 - pu0);
    const int dv = sign(pv1 - pv0);
    if (du == 0 && dv == 0) {
        return false;
    }
    if (du == 0 || dv == 0) {
        out = MotionType::Oblique;
    } else if (du == -dv) {
        out = MotionType::Contrary;
    } else {
        out = ((pu1 - pv1) == (pu0 - pv0)) ? MotionType::Parallel : MotionType::Similar;
    }
    return true;
}

std::vector<ReducedLine> reducedOnsetSeries(const VoiceLinearView& view, ReductionRule rule)
{
    std::vector<ReducedLine> out;
    for (const VoiceLine& line : view.lines) {
        ReducedLine rl;
        rl.staff = line.staff;
        rl.voice = line.voice;
        for (const VoiceEvent& ev : line.events) {
            const std::optional<int> p = reducedPitch(ev, rule);
            if (p) {
                rl.onsets.emplace_back(ev.onset, *p);
            }
        }
        // The study includes a voice in View B only if it has more than one onset
        // (`if len(seqB) > 1`). Drop single-onset lines.
        if (rl.onsets.size() > 1) {
            out.push_back(std::move(rl));
        }
    }
    return out;
}

MotionProfile computeMotionProfile(const VoiceLinearView& view,
                                   std::vector<MotionEvent>* eventsOut,
                                   ReductionRule rule)
{
    const std::vector<ReducedLine> lines = reducedOnsetSeries(view, rule);

    MotionProfile prof;
    prof.reduction = rule;
    prof.eligibleVoiceCount = static_cast<int>(lines.size());

    long long parallel = 0, similar = 0, contrary = 0, oblique = 0;
    const std::size_t n = lines.size();
    for (std::size_t i = 0; i < n; ++i) {
        const ReducedLine& u = lines[i];
        for (std::size_t j = i + 1; j < n; ++j) {
            const ReducedLine& v = lines[j];
            ++prof.voicePairCount;

            // Merged sorted set of the two lines' onsets (the sample grid).
            std::vector<int> times;
            times.reserve(u.onsets.size() + v.onsets.size());
            for (const auto& o : u.onsets) { times.push_back(o.first); }
            for (const auto& o : v.onsets) { times.push_back(o.first); }
            std::sort(times.begin(), times.end());
            times.erase(std::unique(times.begin(), times.end()), times.end());

            // Piecewise-constant hold: a voice's pitch at t = its most recent onset
            // at-or-before t (bisect_right - 1). Skip samples before both voices have
            // started; classify between consecutive samples, dropping both-static.
            bool havePrev = false;
            int prevU = 0, prevV = 0;
            std::size_t iu = 0, iv = 0;   // advancing pointers (times is ascending)
            for (int t : times) {
                while (iu + 1 < u.onsets.size() && u.onsets[iu + 1].first <= t) { ++iu; }
                while (iv + 1 < v.onsets.size() && v.onsets[iv + 1].first <= t) { ++iv; }
                if (u.onsets[iu].first > t || v.onsets[iv].first > t) {
                    continue;   // before one voice's first onset (iu/iv==0 and onset>t)
                }
                const int curU = u.onsets[iu].second;
                const int curV = v.onsets[iv].second;
                if (havePrev) {
                    MotionType m;
                    if (classifyMotion(prevU, curU, prevV, curV, m)) {
                        switch (m) {
                        case MotionType::Parallel: ++parallel; break;
                        case MotionType::Similar:  ++similar;  break;
                        case MotionType::Contrary: ++contrary; break;
                        case MotionType::Oblique:  ++oblique;  break;
                        }
                        if (eventsOut) {
                            MotionEvent me;
                            me.staffU = u.staff; me.voiceU = u.voice;
                            me.staffV = v.staff; me.voiceV = v.voice;
                            me.sampleTick = t;
                            me.type = m;
                            me.harmonicIntervalBefore = prevU - prevV;
                            me.harmonicIntervalAfter = curU - curV;
                            eventsOut->push_back(me);
                        }
                    }
                }
                prevU = curU;
                prevV = curV;
                havePrev = true;
            }
        }
    }

    const long long tot = parallel + similar + contrary + oblique;
    prof.sampleCount = static_cast<int>(tot);
    if (tot > 0) {
        const double d = static_cast<double>(tot);
        prof.parallel = static_cast<double>(parallel) / d;
        prof.similar  = static_cast<double>(similar)  / d;
        prof.contrary = static_cast<double>(contrary) / d;
        prof.oblique  = static_cast<double>(oblique)  / d;
    }
    prof.defined = (tot >= kMinMotionEvents);
    return prof;
}

namespace {

// Fold a pooled list of absolute intervals into an IntervalProfile (== vl_profile).
IntervalProfile foldIntervals(const std::vector<int>& absIntervals)
{
    IntervalProfile p;
    p.intervalCount = static_cast<int>(absIntervals.size());
    if (absIntervals.empty()) {
        p.defined = false;
        return p;
    }
    long long counts[13] = {0};
    long long repeat = 0, step = 0, leap = 0;
    for (int a : absIntervals) {
        const int bin = (a >= 12) ? 12 : a;
        counts[bin] += 1;
        if (a == 0) { ++repeat; }
        else if (a <= 2) { ++step; }   // 1..2
        if (a > 2) { ++leap; }         // >2  (>=3)
    }
    const double d = static_cast<double>(absIntervals.size());
    for (int k = 0; k < 13; ++k) {
        p.hist[static_cast<std::size_t>(k)] = static_cast<double>(counts[k]) / d;
    }
    p.repeat = static_cast<double>(repeat) / d;
    p.step   = static_cast<double>(step)   / d;
    p.leap   = static_cast<double>(leap)   / d;
    p.defined = (p.intervalCount >= kMinIntervals);
    return p;
}

// One line's reduced pitch sequence (top-note per eligible event, ascending onset).
// Unlike reducedOnsetSeries this keeps single-event lines (they contribute 0 intervals,
// matching vl_profile's pooling) — but they are harmless either way.
std::vector<int> reducedPitchSeq(const VoiceLine& line, ReductionRule rule)
{
    std::vector<int> seq;
    for (const VoiceEvent& ev : line.events) {
        const std::optional<int> p = reducedPitch(ev, rule);
        if (p) { seq.push_back(*p); }
    }
    return seq;
}

} // namespace

IntervalProfile computeIntervalProfileAggregate(const VoiceLinearView& view, ReductionRule rule)
{
    // Pool every eligible line's consecutive |intervals| into ONE list, exactly as
    // vl_profile does (`ivs = [abs(s[i]-s[i-1]) for s in voices for i in 1..]`).
    std::vector<int> pooled;
    for (const VoiceLine& line : view.lines) {
        const std::vector<int> seq = reducedPitchSeq(line, rule);
        for (std::size_t i = 1; i < seq.size(); ++i) {
            pooled.push_back(std::abs(seq[i] - seq[i - 1]));
        }
    }
    return foldIntervals(pooled);
}
```

`src/composing/analysis/voiceleading/voicelinearview.cpp` lines 33-54 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
bool isProfileEligible(const VoiceNote& n)
{
    // The standard analysis-view line filter (spec §5.1) — the verified filter of the
    // per-(staff,voice) line collapse in phraseboundaryview.cpp.
    return n.plays && n.visible && n.staffEligible;
}

std::optional<int> reducedPitch(const VoiceEvent& e, ReductionRule rule)
{
    // v1 provides exactly TopNote: the highest PROFILE-ELIGIBLE pitch of the event.
    (void)rule;   // only TopNote exists in v1; the parameter fixes the query provenance.
    std::optional<int> top;
    for (const VoiceNote& n : e.notes) {
        if (!isProfileEligible(n)) {
            continue;
        }
        if (!top || n.pitch > *top) {
            top = n.pitch;
        }
    }
    return top;
}
```

Its tests:

`src/composing/tests/voiceleading_tests.cpp` lines 358-513 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
}

// ════════════════════════════════ VL-C ════════════════════════════════════════

namespace {

// The 20-d feature whose z-score equals class k's reference centroid (an at-centroid
// sample): feat = mean + std * centroidZ[k].
std::array<double, kVlFeatureDim> featForClass(int k)
{
    std::array<double, kVlFeatureDim> f{};
    for (std::size_t d = 0; d < kVlFeatureDim; ++d) {
        f[d] = kVlRefMean[d] + kVlRefStd[d] * kVlRefCentroidZ[static_cast<std::size_t>(k)][d];
    }
    return f;
}

// Split a raw 20-d feature into a (defined) motion + interval profile pair.
void featToProfiles(const std::array<double, kVlFeatureDim>& f, MotionProfile& m, IntervalProfile& iv,
                    int samples = 100)
{
    for (int k = 0; k < 13; ++k) { iv.hist[static_cast<std::size_t>(k)] = f[static_cast<std::size_t>(k)]; }
    iv.repeat = f[13]; iv.step = f[14]; iv.leap = f[15];
    iv.intervalCount = samples; iv.defined = true;
    m.parallel = f[16]; m.similar = f[17]; m.contrary = f[18]; m.oblique = f[19];
    m.sampleCount = samples; m.eligibleVoiceCount = 2; m.voicePairCount = 1; m.defined = true;
}

} // namespace

// §5.3 — the 20-d feature is interval(16) then motion(4), in the reference order.
TEST(VoiceLeadingClassifierC, BuildFeatureOrder)
{
    MotionProfile m; IntervalProfile iv;
    for (int k = 0; k < 13; ++k) { iv.hist[static_cast<std::size_t>(k)] = 0.1 * k; }
    iv.repeat = 1.0; iv.step = 2.0; iv.leap = 3.0;
    m.parallel = 4.0; m.similar = 5.0; m.contrary = 6.0; m.oblique = 7.0;
    const std::array<double, kVlFeatureDim> f = buildFeature(m, iv);
    EXPECT_DOUBLE_EQ(f[0], 0.0); EXPECT_DOUBLE_EQ(f[12], 1.2);
    EXPECT_DOUBLE_EQ(f[13], 1.0); EXPECT_DOUBLE_EQ(f[14], 2.0); EXPECT_DOUBLE_EQ(f[15], 3.0);
    EXPECT_DOUBLE_EQ(f[16], 4.0); EXPECT_DOUBLE_EQ(f[17], 5.0);
    EXPECT_DOUBLE_EQ(f[18], 6.0); EXPECT_DOUBLE_EQ(f[19], 7.0);
}

// §5.3 — an at-centroid feature commits to that class with a healthy margin; the full
// ranked list of ALL four classes is carried, fit-descending, weights summing to 1.
TEST(VoiceLeadingClassifierC, AtCentroidCommitsAndRanksAll)
{
    for (int k = 0; k < kVlTextureClassCount; ++k) {
        MotionProfile m; IntervalProfile iv;
        featToProfiles(featForClass(k), m, iv);
        const VoiceLeadingSpan s = classifyTexture(m, iv, 0, 1920);
        EXPECT_FALSE(s.abstained) << "class " << k;
        EXPECT_EQ(static_cast<int>(s.committed), k);
        EXPECT_EQ(s.reason, AbstentionReason::None);
        ASSERT_EQ(s.ranked.size(), 4u);
        EXPECT_EQ(static_cast<int>(s.ranked.front().cls), k);
        EXPECT_NEAR(s.ranked.front().fit, 1.0, 1e-6);           // distance ~0 -> fit ~1
        // fit-descending
        for (std::size_t i = 1; i < s.ranked.size(); ++i) {
            EXPECT_GE(s.ranked[i - 1].fit, s.ranked[i].fit);
        }
        // weights sum to 1
        double wsum = 0.0;
        for (const ClassFit& cf : s.ranked) { wsum += cf.weight; }
        EXPECT_NEAR(wsum, 1.0, 1e-9);
        // confidence in [0,1]
        EXPECT_GE(s.confidence, 0.0);
        EXPECT_LE(s.confidence, 1.0);
        EXPECT_GT(s.confidence, kVlMarginFloorDefault);
    }
}

// §5.3 — the MARGIN FLOOR: a near-tie (the midpoint of the two nearest centroids)
// abstains LowMargin while STILL carrying the full ranked list.
TEST(VoiceLeadingClassifierC, MarginFloorAbstainsNearTie)
{
    // midpoint of HomophonicClassical(1) and HomophonicPianistic(2) — the closest pair.
    std::array<double, kVlFeatureDim> f{};
    for (std::size_t d = 0; d < kVlFeatureDim; ++d) {
        const double zmid = 0.5 * (kVlRefCentroidZ[1][d] + kVlRefCentroidZ[2][d]);
        f[d] = kVlRefMean[d] + kVlRefStd[d] * zmid;
    }
    MotionProfile m; IntervalProfile iv;
    featToProfiles(f, m, iv);
    const VoiceLeadingSpan s = classifyTexture(m, iv, 0, 1920);
    EXPECT_TRUE(s.abstained);
    EXPECT_EQ(s.reason, AbstentionReason::LowMargin);
    ASSERT_EQ(s.ranked.size(), 4u);                            // zero information loss
    EXPECT_LT(s.confidence, kVlMarginFloorDefault);
    EXPECT_GE(s.ranked.front().fit, kVlFitFloorDefault);       // not a fit-floor case
}

// §5.3 — the FIT FLOOR: a feature far from ALL reference centroids abstains LowFit
// (resembles no class) rather than being forced to its nearest.
TEST(VoiceLeadingClassifierC, FitFloorAbstainsFarFromAll)
{
    std::array<double, kVlFeatureDim> f{};
    for (std::size_t d = 0; d < kVlFeatureDim; ++d) {
        f[d] = kVlRefMean[d] + kVlRefStd[d] * 100.0;           // z ~ 100 in every dim
    }
    MotionProfile m; IntervalProfile iv;
    featToProfiles(f, m, iv);
    const VoiceLeadingSpan s = classifyTexture(m, iv, 0, 1920);
    EXPECT_TRUE(s.abstained);
    EXPECT_EQ(s.reason, AbstentionReason::LowFit);
    ASSERT_EQ(s.ranked.size(), 4u);
    EXPECT_LT(s.ranked.front().fit, kVlFitFloorDefault);
}

// §5.3 — a single-voice selection has no voice pairs -> NO-PAIR abstention (never
// interval-only classification, v1). No ranked list is produced.
TEST(VoiceLeadingClassifierC, NoPairAbstains)
{
    MotionProfile m; m.eligibleVoiceCount = 1;                 // < 2 voices
    IntervalProfile iv; iv.defined = true; iv.intervalCount = 20;
    const VoiceLeadingSpan s = classifyTexture(m, iv, 0, 1920);
    EXPECT_TRUE(s.abstained);
    EXPECT_EQ(s.reason, AbstentionReason::NoPair);
    EXPECT_TRUE(s.ranked.empty());
}

// §5.3 — the EVIDENTIAL FLOOR / undefined interval profile -> TooFewSamples.
TEST(VoiceLeadingClassifierC, TooFewSamplesAbstains)
{
    {   // motion below the evidential floor
        MotionProfile m; m.eligibleVoiceCount = 2; m.sampleCount = 3; m.defined = false;
        IntervalProfile iv; iv.defined = true; iv.intervalCount = 20;
        const VoiceLeadingSpan s = classifyTexture(m, iv, 0, 1920);
        EXPECT_TRUE(s.abstained);
        EXPECT_EQ(s.reason, AbstentionReason::TooFewSamples);
    }
    {   // interval half undefined
        MotionProfile m; m.eligibleVoiceCount = 2; m.sampleCount = 100; m.defined = true;
        IntervalProfile iv; iv.defined = false; iv.intervalCount = 3;
        const VoiceLeadingSpan s = classifyTexture(m, iv, 0, 1920);
        EXPECT_TRUE(s.abstained);
        EXPECT_EQ(s.reason, AbstentionReason::TooFewSamples);
    }
}

// Determinism: identical input -> byte-identical output, twice.
TEST(VoiceLeadingClassifierC, Deterministic)
{
    MotionProfile m; IntervalProfile iv;
    featToProfiles(featForClass(0), m, iv);
    const VoiceLeadingSpan a = classifyTexture(m, iv, 0, 1920);
    const VoiceLeadingSpan b = classifyTexture(m, iv, 0, 1920);
    EXPECT_EQ(a.committed, b.committed);
    EXPECT_DOUBLE_EQ(a.confidence, b.confidence);
    ASSERT_EQ(a.ranked.size(), b.ranked.size());
    for (std::size_t i = 0; i < a.ranked.size(); ++i) {
        EXPECT_DOUBLE_EQ(a.ranked[i].fit, b.ranked[i].fit);
        EXPECT_EQ(a.ranked[i].cls, b.ranked[i].cls);
    }
}
```
