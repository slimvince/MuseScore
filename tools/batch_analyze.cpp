// SPDX-License-Identifier: GPL-3.0-only
// MuseScore-Studio-CLA-applies
//
// batch_analyze.cpp — Headless harmonic analysis tool
//
// Loads a MusicXML (or MSCZ/MSCX) file, runs our harmonic analysis pipeline
// (HarmonicRhythm / ChordAnalyzer / KeyModeAnalyzer) without any UI context,
// and writes JSON results to stdout or a file.
//
// Initialization follows the same pattern as src/engraving/tests/environment.cpp
// and src/importexport/musicxml/tests/environment.cpp.
//
// Usage:
//   batch_analyze <input.[xml|musicxml|mxl|mscz|mscx]> [output.json]
//                [--preset <name>]   (the names: batch_analyze --help, read from applyPreset's tables)
//                [--dump-regions batch|notation|notation-premerge]
//   batch_analyze --help

#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <condition_variable>   // --span-study: the score cap's watchdog
#include <cstdint>
#include <cstdio>
#include <cctype>
#include <optional>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <memory>
#include <mutex>                // --span-study: the output shared with the score cap's watchdog
#include <set>
#include <sstream>
#include <string>
#include <thread>               // --span-study: the score cap's watchdog
#include <tuple>
#include <vector>

// ── Qt ─────────────────────────────────────────────────────────────────────
#include <QGuiApplication>
#include <QFile>
#include <QFileInfo>
#include <QIODevice>
#include <QProcess>       // the joint drivers' run stamp (OI-391): git rev-parse / git status at run time
#include <QStringList>
#include <QCryptographicHash>   // --dump-manifest: the --param-override file's sha256
#include <QDateTime>            // --dump-manifest: the binary's modification time

#ifdef _WIN32
extern "C" __declspec(dllimport) void* __stdcall GetCurrentProcess(void);
extern "C" __declspec(dllimport) int __stdcall TerminateProcess(void* hProcess, unsigned int uExitCode);
#endif

// ── Muse framework ─────────────────────────────────────────────────────────
#include "global/globalmodule.h"
#include "draw/internal/ifontsdatabase.h"
#include "global/iapplication.h"
#include "global/modularity/ioc.h"
#include "global/modularity/imodulesetup.h"
#include "global/io/path.h"
#include "global/types/string.h"
#include "global/types/ret.h"
#include "global/tests/mocks/applicationstub.h"

// ── Draw ───────────────────────────────────────────────────────────────────
#include "draw/drawmodule.h"

// ── Engraving ──────────────────────────────────────────────────────────────
#include "engraving/engravingmodule.h"
#include "engraving/engravingerrors.h"
#include "engraving/dom/masterscore.h"
#include "engraving/dom/measure.h"
#include "engraving/dom/measurebase.h"
#include "engraving/dom/segment.h"
#include "engraving/dom/chord.h"
#include "engraving/dom/chordrest.h"
#include "engraving/dom/note.h"
#include "engraving/dom/staff.h"
#include "engraving/dom/part.h"
#include "engraving/dom/instrument.h"
#include "engraving/dom/keysig.h"
#include "engraving/dom/keylist.h"         // --span-study: staff 0's key-signature changes
#include "engraving/dom/layoutbreak.h"
#include "engraving/dom/mscore.h"
#include "engraving/dom/pedal.h"
#include "engraving/dom/instrtemplate.h"
#include "engraving/dom/sig.h"
#include "engraving/compat/scoreaccess.h"
#include "engraving/compat/mscxcompat.h"
#include "engraving/infrastructure/localfileinfoprovider.h"
#include "engraving/types/constants.h"

// ── MusicXML import ────────────────────────────────────────────────────────
#include "importexport/musicxml/musicxmlmodule.h"
#include "importexport/musicxml/internal/import/importmusicxml.h"

// ── Analysis ───────────────────────────────────────────────────────────────
#include "composing/analysis/chord/chordanalyzer.h"
#include "composing/analysis/param/paramoverride.h"   // Stage-5 fitter: --param-override
#include "composing/analysis/key/keymodeanalyzer.h"
#include "composing/analysis/key/keyresolver.h"
#include "composing/analysis/key/modepriorpresets.h"
#include "composing/analysis/chord/analysisutils.h"
#include "composing/analysis/chord/keycollectionprobe.h"   // OI-168 counters (default-OFF)
#include "composing/analysis/region/regionanalyzer.h"
#include "composing/analysis/section/sectionanalyzer.h"   // Stage 2.2-i prototype: --section-level
#include "composing/analysis/section/cadencekeyanchor.h"   // Stage 4c-i: --dump-cadence-anchor
#include "composing/analysis/section/localmodulationdetector.h" // Stage 4d-i: --dump-modulation
#include "composing/analysis/section/jointkeydecision.h"    // J-key-i: --dump-joint-key
#include "composing/analysis/function/tonicizationlabeler.h"  // Stage 6-tonic-i: --dump-tonicization
#include "composing/analysis/function/functionrelationallabel.h"  // Phase 5c Step M: --dump-l5 (dormant L5 RN)
#include "composing/analysis/function/functionoutput.h"           // Phase 5c Step M: --dump-l5 (§7 assembly)
#include "composing/analysis/function/functionprogression.h"      // E0 --dump-fullspine (L5 Step-1 progression)
#include "composing/analysis/function/functioncadence.h"          // E0 --dump-fullspine (L5 Step-2 cadence)
#include "composing/analysis/function/functionresolver.h"         // E0 --dump-fullspine (L5 Step-3 resolver + §5.5 override)
#include "composing/analysis/function/functionmodulation.h"       // E0 --dump-fullspine (L5 Step-4 tonicization/modulation + recompute)
#include "composing/analysis/function/functionromannumeral.h"     // deriveBaseRomanNumeral (--dump-l5's inline-RN baseline)
#include "composing/analysis/scoreharvest/metricweights.h"        // E0 --dump-fullspine (per-slice metric weight)
#include "composing/analysis/grouping/groupinglayer.h"            // L6 --dump-l6 (dormant grouping assembly)
#include "composing/analysis/progression/progressionrecognizer.h" // consumer --dump-progressions (dormant recognition)
#include "composing/analysis/voiceleading/voicelinearview.h"       // axis 2 VL-A --dump-vl (dormant voice-linear view)
#include "composing/analysis/voiceleading/voiceleadingprofiles.h"  // axis 2 VL-B --dump-vl (dormant motion/interval profiles)
#include "composing/analysis/voiceleading/textureclassifier.h"     // axis 2 VL-C --dump-vl (dormant texture classification)
#include "composing/analysis/notemodel/note_model.h"        // Layer 2 validation: --validate-slices
#include "composing/analysis/slicing/slicer.h"              // Layer 2 validation: --validate-slices
#include "composing/analysis/key/keymodesequence.h"         // Layer 3 decoder: --decode-keymode
#include "composing/analysis/chord/chordslicedecoder.h"     // Layer 4 decoder: --decode-chords
#include "composing/analysis/engravingbridge/phraseboundaryview.h"  // owned Layer-1.5 phrase-boundary primitive
#include "composing/analysis/engravingbridge/regiontonecollector.h" // weightedPcView (focal-slice sounding pcs)
#include "composing/analyzed_section.h"                    // Stage 2.2-i prototype: AnalyzedSection
#include "composing/analysis/joint/jointdecoder.h"          // joint estimator (OI-180 dual path): --joint-decode-corpus
#include "composing/analysis/joint/jointfactadapter.h"      // Task C fact adapter: --joint-adapter-facts / --joint-decode-from-adapter
#include "composing/analysis/joint/jointweights.h"          // the identity + selected weight vectors
#include "composing/analysis/joint/jointrender.h"           // §3.2/§5.6 presentation derivations (single-sourced)
#include "composing/analysis/joint/jointboundedspan.h"      // --span-study: the bounded span's loop and its parts
#include "composing/analysis/joint/jointnotationproducer.h" // --joint-probe-key-menu: the joint arm's key axis (§3.3)
#include "global/serialization/json.h"                      // --joint-decode-corpus: parse the decode-parity reference
#include "global/types/bytearray.h"
#include "notation/internal/notationanalysisinternal.h"
#include "notation/internal/notationcomposingbridge.h"

// ── Namespace aliases ──────────────────────────────────────────────────────
using namespace mu::engraving;
namespace analysis = mu::composing::analysis;
using analysis::ChordAnalysisTone;
using analysis::ChordAnalysisResult;
using analysis::ChordQuality;
using analysis::KeyModeAnalysisResult;
// Note: analysis::KeySigMode and mu::engraving::KeyMode are both in scope;
//       always qualify as analysis::KeySigMode to avoid ambiguity.

// ══════════════════════════════════════════════════════════════════════════
// JSON helpers
// ══════════════════════════════════════════════════════════════════════════

static std::string jsonEscape(const std::string& s)
{
    std::string r;
    r.reserve(s.size() + 8);
    for (unsigned char c : s) {
        switch (c) {
        case '"':  r += "\\\""; break;
        case '\\': r += "\\\\"; break;
        case '\n': r += "\\n";  break;
        case '\r': r += "\\r";  break;
        case '\t': r += "\\t";  break;
        default:
            if (c < 0x20) {
                char buf[8];
                std::snprintf(buf, sizeof(buf), "\\u%04x", c);
                r += buf;
            } else {
                r += static_cast<char>(c);
            }
        }
    }
    return r;
}

static std::string fmtDouble(double v, int precision = 6)
{
    // Print with up to `precision` significant digits, strip trailing zeros
    char buf[64];
    std::snprintf(buf, sizeof(buf), "%.*g", precision, v);
    return buf;
}

// ══════════════════════════════════════════════════════════════════════════
// Mode prior preset application
//
// Preset values are owned by mu::composing::modePriorPresets() in
// composing_analysis (see composing/analysis/key/modepriorpresets.cpp).
// This used to inline the same 5x21 table — see docs/duplication_audit.md §5.8.
// ══════════════════════════════════════════════════════════════════════════

/// Copy the 21 priors of @p p onto @p prefs.
static void applyModePriors(const mu::composing::ModePriorPreset& p,
                            analysis::KeyModeAnalyzerPreferences& prefs)
{
    prefs.modePriorIonian           = p.ionian;
    prefs.modePriorDorian           = p.dorian;
    prefs.modePriorPhrygian         = p.phrygian;
    prefs.modePriorLydian           = p.lydian;
    prefs.modePriorMixolydian       = p.mixolydian;
    prefs.modePriorAeolian          = p.aeolian;
    prefs.modePriorLocrian          = p.locrian;
    prefs.modePriorMelodicMinor     = p.melodicMinor;
    prefs.modePriorDorianB2         = p.dorianB2;
    prefs.modePriorLydianAugmented  = p.lydianAugmented;
    prefs.modePriorLydianDominant   = p.lydianDominant;
    prefs.modePriorMixolydianB6     = p.mixolydianB6;
    prefs.modePriorAeolianB5        = p.aeolianB5;
    prefs.modePriorAltered          = p.altered;
    prefs.modePriorHarmonicMinor    = p.harmonicMinor;
    prefs.modePriorLocrianSharp6    = p.locrianSharp6;
    prefs.modePriorIonianSharp5     = p.ionianSharp5;
    prefs.modePriorDorianSharp4     = p.dorianSharp4;
    prefs.modePriorPhrygianDominant = p.phrygianDominant;
    prefs.modePriorLydianSharp2     = p.lydianSharp2;
    prefs.modePriorAlteredDomBB7    = p.alteredDomBB7;
}

/// Apply a named mode prior preset to @p prefs.
/// Returns true on success; false if @p name is not a known preset.
/// Valid names: those of modePriorPresets(), and "Default" (validPresetNames() lists them).
/// ("Default" = live product out-of-box config, not a tuning preset — Stage 2.4 V4.)
static bool applyPreset(const std::string& name,
                        analysis::KeyModeAnalyzerPreferences& prefs)
{
    // "Default" (Stage 2.4 V4) is NOT a named tuning preset — it reproduces the live
    // product's out-of-box mode priors so the configuration users actually run can be
    // corpus-measured (informational; no gate). Those 21 values are the app's registered
    // settings defaults, and both this branch and ComposingConfiguration::init() now read
    // them from the ONE table modePriorAppDefaults() (OI-135). Until then this branch
    // hand-copied them, kept in sync only by a comment. They are NOT the
    // KeyModeAnalyzerPreferences struct defaults and NOT the "Standard" preset: the app
    // defaults diverge from both on 11 of the 21 modes.
    if (name == "Default") {
        applyModePriors(mu::composing::modePriorAppDefaults(), prefs);
        return true;
    }
    for (const auto& p : mu::composing::modePriorPresets()) {
        if (p.name != name) continue;
        applyModePriors(p, prefs);
        return true;
    }
    return false;
}

/// The names applyPreset accepts, joined by @p sep: modePriorPresets()'s, in its order, then
/// "Default" (modePriorAppDefaults().name). Read from the same tables applyPreset reads, so the
/// help usage and the unknown-preset error cannot drift from them (H-7.6-11).
static std::string validPresetNames(const std::string& sep)
{
    std::string names;
    for (const auto& p : mu::composing::modePriorPresets()) {
        names += p.name;
        names += sep;
    }
    names += mu::composing::modePriorAppDefaults().name;
    return names;
}

// ══════════════════════════════════════════════════════════════════════════
// Module initialization
// Replicates the sequence performed by muse::testing::SuiteEnvironment:
//   registerResources → registerExports → resolveImports →
//   onPreInit → onInit → onAllInited → onStartApp
// (with loadInstrumentTemplates inserted after onInit as in environment.cpp)
// ══════════════════════════════════════════════════════════════════════════

static void initModules()
{
    using namespace muse;
    using namespace muse::modularity;

    // Follows the initialization sequence from muse/framework/testing/environment.cpp
    // (Environment::setup).  An IApplication implementation must be registered
    // with globalIoc() before any module init — modules resolve it via inject<>.
    // (setApplication() was removed upstream in muse_framework commit 9c9cd29255.)
    // loadInstrumentTemplates() runs last (post-onStartApp), matching the
    // engraving test environment's postInit callback pattern.
    const IApplication::RunMode mode = IApplication::RunMode::GuiApp;

    muse::modularity::globalIoc()->registerExport<IApplication>("batch_analyze",
        new muse::ApplicationStub());

    static GlobalModule globalModule;
    globalModule.registerResources();
    globalModule.registerExports();
    globalModule.registerUiTypes();

    static draw::DrawModule               drawModule;
    static mu::engraving::EngravingModule engravingModule;
    static mu::iex::musicxml::MusicXmlModule musicXmlModule;

    std::vector<IModuleSetup*> depModules = {
        &drawModule, &engravingModule, &musicXmlModule
    };

    for (auto* m : depModules) {
        m->registerResources();
    }
    for (auto* m : depModules) {
        m->registerExports();
    }

    globalModule.resolveImports();
    for (auto* m : depModules) {
        m->registerUiTypes();
        m->resolveImports();
    }

    globalModule.onPreInit(mode);
    for (auto* m : depModules) { m->onPreInit(mode); }

    MScore::testMode = true;
    MScore::noGui    = true;

    globalModule.onInit(mode);
    for (auto* m : depModules) { m->onInit(mode); }

    globalModule.onAllInited(mode);
    for (auto* m : depModules) { m->onAllInited(mode); }

    globalModule.onStartApp();
    for (auto* m : depModules) { m->onStartApp(); }

    // Must run after onStartApp() — instrument templates depend on fully-initialized engraving.
    loadInstrumentTemplates(":/engraving/instruments/instruments.xml");
}

// ══════════════════════════════════════════════════════════════════════════
// Score loading
// ══════════════════════════════════════════════════════════════════════════

/// Loads a score file (.xml / .musicxml / .mxl / .mscz / .mscx).
/// Returns a heap-allocated MasterScore on success; caller owns the pointer.
/// Returns nullptr on failure.
static MasterScore* loadScore(const muse::io::path_t& path)
{
    QString normalizedPath = path.toQString();
    normalizedPath.replace('\\', '/');
    const muse::String scorePath = muse::String::fromQString(normalizedPath);
    const muse::io::path_t ioPath(normalizedPath);

    MasterScore* score = compat::ScoreAccess::createMasterScoreWithBaseStyle(nullptr);
    score->setFileInfoProvider(std::make_shared<LocalFileInfoProvider>(ioPath));

    const std::string ext = muse::io::suffix(ioPath);
    bool ok = false;
    ScoreLoad sl;

    if (ext == "xml" || ext == "musicxml") {
        const Err rv = mu::iex::musicxml::importMusicXml(
            score, scorePath, /*forceMode=*/true);
        ok = (rv == Err::NoError);
    } else if (ext == "mxl") {
        const Err rv = mu::iex::musicxml::importCompressedMusicXml(
            score, scorePath, /*forceMode=*/true);
        ok = (rv == Err::NoError);
    } else {
        // MSCZ or MSCX
        const muse::Ret rv = compat::loadMsczOrMscx(
            score, ioPath, /*ignoreVersionError=*/false);
        ok = static_cast<bool>(rv);
    }

    if (!ok) {
        delete score;
        return nullptr;
    }

    // Headless harmonic analysis uses logical score structure only. Forcing a
    // full layout here can overflow caches on some legacy native MSCX imports
    // even though no downstream batch-analysis step needs rendered geometry.
    score->setPlaylistDirty();
    return score;
}

// ══════════════════════════════════════════════════════════════════════════
// Staff eligibility
// The analysis' own predicate, engravingbridge::staffIsEligible
// (composing/analysis/engravingbridge/regiontonecollector.h; it matches
// notation::internal::staffIsEligible in src/notation/internal/notationanalysisinternal.h):
// the staff is shown (Staff::show), its instrument is not a drumset, and it is not a
// chord-track staff ("Chord Track" in the part name or the instrument's track name).
// The tool builds its exclusion set once per score, so it reads the predicate at tick 0.
// ══════════════════════════════════════════════════════════════════════════

static bool staffIsEligible(const Score* score, size_t staffIdx)
{
    if (staffIdx >= score->nstaves()) return false;
    return analysis::engravingbridge::staffIsEligible(score, staffIdx, Fraction(0, 1));
}

// ── Stage 4c-iii: phrase boundaries from fermatas (key-agnostic notation) ─────
// The fermata scan is now the single owned Layer-1.5 primitive
// (analysis::engravingbridge::phraseBoundaryTicks); the former local
// collectPhraseBoundaryTicks was retired into it (byte-identical de-dup). In a
// Bach chorale these mark phrase endings; a cadence resolving INTO a
// fermata-bearing region is a STRUCTURAL cadence (weighted above interior
// tonicizations). Notation only — no key/function.

static size_t referenceStaffForAnalysis(const Score* score,
                                        const std::set<size_t>& excludeStaves)
{
    for (size_t staffIndex = 0; staffIndex < score->nstaves(); ++staffIndex) {
        if (!excludeStaves.count(staffIndex) && staffIsEligible(score, staffIndex)) {
            return staffIndex;
        }
    }
    return 0;
}

// ══════════════════════════════════════════════════════════════════════════
// Tone extraction
// ══════════════════════════════════════════════════════════════════════════

/// Computes a 12-bit pitch-class bitmask from the given tones.
static uint16_t pitchClassMask(const std::vector<ChordAnalysisTone>& tones)
{
    uint16_t mask = 0;
    for (const auto& t : tones) {
        mask |= static_cast<uint16_t>(1u << (t.pitch % 12));
    }
    return mask;
}

// ══════════════════════════════════════════════════════════════════════════
// Measure location helpers
// ══════════════════════════════════════════════════════════════════════════

struct MeasureTickInfo {
    const Measure* measure = nullptr;
    int number = 0;
};

static MeasureTickInfo locateMeasureByTick(const Score* score, const Fraction& tick)
{
    if (!score) {
        return {};
    }

    int nextMeasureNumber = 0;
    const Measure* lastMeasure = nullptr;
    for (const Measure* measure = score->firstMeasure(); measure; measure = measure->nextMeasure()) {
        nextMeasureNumber += measure->measureNumberOffset();
        const int displayedMeasureNumber = nextMeasureNumber + 1;
        lastMeasure = measure;

        if (tick >= measure->tick() && tick < measure->endTick()) {
            return { measure, displayedMeasureNumber };
        }

        if (!measure->excludeFromNumbering()) {
            ++nextMeasureNumber;
        }

        const LayoutBreak* layoutBreak = measure->sectionBreakElement();
        if (layoutBreak && layoutBreak->startWithMeasureOne()) {
            nextMeasureNumber = 0;
        }
    }

    if (lastMeasure && tick == score->endTick()) {
        return locateMeasureByTick(score, lastMeasure->tick());
    }

    return {};
}

// ══════════════════════════════════════════════════════════════════════════
// Key/mode resolution
//
// Phase 3 of the duplication remediation (docs/duplication_audit.md §5.3)
// moved the shared resolver into composing/analysis/key/keyresolver.{h,cpp}.
// This translation unit no longer carries any pitch-context collection or
// windowed-resolution code; it only adapts the call into the JSON-emitting
// region pipeline below.
// ══════════════════════════════════════════════════════════════════════════

/// Infer key/mode at @p tick — thin wrapper around the shared resolver.
/// Returns ranked candidates; element [0] is the winner, [1] feeds the
/// `keyModeRunnerUp` JSON field.
static std::vector<KeyModeAnalysisResult> inferLocalKey(
    Score* score,
    size_t keySigStaffIdx,
    const std::set<size_t>& excludeStaves,
    const Fraction& tick,
    const KeyModeAnalysisResult* prevResult = nullptr,
    const analysis::KeyModeAnalyzerPreferences& keyPrefs = analysis::KeyModeAnalyzerPreferences{})
{
    return mu::composing::analysis::keyresolver::resolveKeyAndModeRanked(
        score, tick,
        static_cast<mu::engraving::staff_idx_t>(keySigStaffIdx),
        excludeStaves, keyPrefs, prevResult);
}

// ══════════════════════════════════════════════════════════════════════════
// Harmonic region detection and analysis
// Implements the same algorithm as analyzeHarmonicRhythm() in
// src/notation/internal/notationcomposingbridge.cpp, without depending on
// the notation module.  This simplified version omits the backward-lookback
// for sustained notes (adequate for chorales, where most pitches attack
// simultaneously) but keeps the short-region absorption pass.
// ══════════════════════════════════════════════════════════════════════════

struct AnalyzedRegion {
    int startTick;
    int endTick;
    int measureNumber;
    double beat;             // 1-indexed beat within measure, in quarter-note units
    ChordAnalysisResult chord;
    bool hasAnalyzedChord = true;
    std::vector<ChordAnalysisResult> alternatives;  // up to kBatchAlternativesCap ranked alternatives
    KeyModeAnalysisResult key;                      // winning key/mode (== keyRanked[0])
    // C1 reliability (--dump-region-keymargin, read-only diagnostic): the region's
    // Layer-3 SEQUENCE-MARGIN confidence (HarmonicRegion.keyConfidence = rep.confidence,
    // the override-bar input; regionanalyzer.cpp §15-3). This is the contract §3 L3
    // boundary confidence — distinct from key.normalizedConfidence (the C1 EMISSION
    // sigmoid the standard .ours.json emits as "keyConfidence"). Populated on the batch
    // path only; the standard writeJson NEVER reads it (byte-identical corpus).
    double keySeqMargin = 0.0;
    std::vector<KeyModeAnalysisResult> keyRanked;   // top 3 key/mode candidates from analyzeKeyMode()
    std::vector<ChordAnalysisTone> tones;
    uint16_t pcMask = 0;   // 12-bit pitch-class bitmask of sounding notes
    int bassPc = -1;       // pitch class of the lowest-sounding note
    // Engage arc #8 (--dump-fanout, read-only diagnostic): the TRUE untruncated
    // above-threshold competition fan-out this region's committed slice produced,
    // copied from HarmonicRegion.fanout. Populated on the batch path only; the
    // standard writeJson NEVER reads it (byte-identical corpus).
    analysis::RawFanoutSummary fanout {};
};

enum class RegionDumpMode {
    Batch,
    Notation,
    NotationPreMerge,
};

struct RegionDumpBundle {
    std::vector<AnalyzedRegion> finalRegions;
    std::vector<AnalyzedRegion> preMergeRegions;
    std::vector<AnalyzedRegion> postMergeRegions;
};

static const char* regionDumpModeName(RegionDumpMode mode)
{
    switch (mode) {
    case RegionDumpMode::Batch:               return "batch";
    case RegionDumpMode::Notation:            return "notation";
    case RegionDumpMode::NotationPreMerge:    return "notation-premerge";
    }
    return "batch";
}

// ── Shared region orchestrator ────────────────────────────────────────────────
// Phase 4 of the duplication remediation (docs/duplication_audit.md §§2.14, 5.4)
// moved the per-region pipeline body into composing/analysis/region/
// regionanalyzer.{h,cpp}. analyzeScore() below is now a thin adapter that calls
// the shared orchestrator and post-processes its output into AnalyzedRegion.

/// Forward declaration — defined later in this file.
static const char* qualityToString(ChordQuality q);

/// How many ranked chord alternatives the batch output carries per region: the one
/// decision both batch paths (the section path and the default path in analyzeScore)
/// pass to appendCappedAlternatives. NOT ESTABLISHED: FQ-6 made the cap an explicit
/// per-consumer projection and kept the value 3 verbatim (analyzed_section.h,
/// appendCappedAlternatives); derivation not recorded. Where the carry holds more
/// than three (the inversion append in harmonicfunctionlayer.cpp, a gate's promotion
/// append in postscoringgates.cpp) the cap changes the standard output's "alternatives",
/// so changing it is a change to the standard output.
static constexpr std::size_t kBatchAlternativesCap = 3;

static std::vector<AnalyzedRegion> analyzeScore(
    Score* score,
    const std::set<size_t>& excludeStaves,
    const analysis::KeyModeAnalyzerPreferences& keyPrefs = analysis::KeyModeAnalyzerPreferences{},
    const analysis::ChordAnalyzerPreferences& chordPrefs = analysis::kDefaultChordAnalyzerPreferences,
    bool sectionLevel = false)
{
    namespace cra = mu::composing::analysis::region;

    const Segment* firstSegment = score->tick2segment(Fraction(0, 1), true, SegmentType::ChordRest);
    if (!firstSegment) {
        return {};
    }

    const Fraction startTick = firstSegment->tick();
    const Fraction endTick = score->endTick();

    // Phase 4: delegate the regional pipeline to the shared orchestrator
    // (composing/analysis/region/regionanalyzer). This wrapper retains the
    // batch-specific tone-collection behaviour (excludeLookAheadOnDenseStart)
    // and post-processes the resulting regions into the JSON-flavored
    // AnalyzedRegion (with measureNumber/beat/pcMask/keyRanked).
    cra::AnalyzeRegionsOptions opts;
    opts.granularity                     = analysis::HarmonicRegionGranularity::Smoothed;
    // Batch measures the user pipeline's segmentation, so it reads the SAME constant the
    // config registers as the ONSET_BOUNDARY_THRESHOLD default the bridge then consumes
    // (analysistypes.h). Previously batch hard-coded 0.25 here, which merely coincided with
    // the config default — a change to that default would have silently left the corpus
    // measuring a pipeline nobody runs (the docs/implementation_roadmap.md 0.6 divergence).
    // Closed at OI-135: one source, three readers.
    opts.onsetBoundaryThreshold          = analysis::kDefaultOnsetBoundaryThreshold;
    opts.excludeLookAheadOnDenseStart    = true;
    // D2 unification — batch now matches the bridge's sparse Pass-1 admission
    // (Iter 75; both paths use minDistinctPcsForCandidate=1). Net error reduction
    // on both corpora. Known residual: the sparse-admission segmentation cascade at
    // bwv320 m27 b1 — an admitted 2-PC Gm slice makes previousRootPc=G for the next
    // C window, and rootContinuityBonus tips that ~0.02-margin decision to G6/E.
    // Queued for Iter 98 (gate rootContinuityBonus off a sparse/uncertain
    // predecessor); see regionanalyzer.h AnalyzeRegionsOptions docs.
    opts.pass1MinDistinctPcsForCandidate = 1;

    const auto regions = cra::analyzeRegions(
        score, startTick, endTick, excludeStaves, chordPrefs, keyPrefs, opts);

    if (regions.empty()) {
        return {};
    }

    // ── Stage 2.2-i prototype: section-level pass ───────────────────────────
    // When --section-level is on, feed the (preset-specific) analyzeRegions
    // HarmonicRegion stream into the user-facing section pipeline
    // (composing/analysis/section/analyzeSection): Pass-1 measure layout +
    // gap-tone insertion, Pass-4 key/mode stabilization + sparse-quality
    // refinement, and confidence-gated key-area grouping. The .ours.json schema
    // is unchanged; fields are populated from the post-section regions.
    // Additive annotations (cadence markers, pivot labels, key areas) are NOT
    // emitted this run (schema decision deferred to the dossier). The Pass-0
    // stream is batch's preset path AND the preset chordPrefs are now threaded
    // into section gap inference (Stage 2.4, D-GAP) — so the diagnostic measures
    // a consistent preset pipeline end-to-end rather than preset Pass-0 + default
    // gap analysis.
    if (sectionLevel) {
        const analysis::AnalyzedSection section = analysis::analyzeSection(
            score, startTick, endTick, excludeStaves, regions, chordPrefs);

        std::vector<AnalyzedRegion> sectionResult;
        sectionResult.reserve(section.regions.size());
        for (const auto& sr : section.regions) {
            const Fraction regionStart = Fraction::fromTicks(sr.startTick);
            const MeasureTickInfo regionMeasure = locateMeasureByTick(score, regionStart);
            const Measure* measure = regionMeasure.measure;

            AnalyzedRegion ar;
            ar.startTick        = sr.startTick;
            ar.endTick          = sr.endTick;
            ar.measureNumber    = measure ? regionMeasure.number : 0;
            if (measure) {
                const int tickInMeasure = sr.startTick - measure->tick().ticks();
                ar.beat = 1.0 + static_cast<double>(tickInMeasure) / Constants::DIVISION;
            } else {
                ar.beat = 1.0;
            }
            ar.chord            = sr.chordResult;
            ar.hasAnalyzedChord = sr.hasAnalyzedChord;
            ar.tones            = sr.tones;
            ar.key              = sr.keyModeResult;
            // Runner-up key is not produced by the section pass (stabilization
            // overwrites the per-region winner); emit a single-element ranking
            // so keyModeRunnerUp serializes as null. Core BIR/rn metrics read
            // root/quality/bass/ticks/key only — not the runner-up field.
            ar.keyRanked        = { sr.keyModeResult };
            ar.pcMask           = pitchClassMask(ar.tones);
            ar.bassPc           = sr.chordResult.identity.bassPc;
            if (ar.bassPc < 0) {
                if (const auto* bassTone = analysis::bassToneFromTones(ar.tones)) {
                    ar.bassPc = bassTone->pitch % 12;
                }
            }
            // Batch serialization view: cap the ranked alternatives carry
            // (FQ-6 explicit per-consumer projection; see kBatchAlternativesCap).
            analysis::appendCappedAlternatives(ar.alternatives, sr.alternatives, kBatchAlternativesCap);
            sectionResult.push_back(std::move(ar));
        }
        return sectionResult;
    }

    const size_t refStaff = referenceStaffForAnalysis(score, excludeStaves);

    std::vector<AnalyzedRegion> result;
    result.reserve(regions.size());

    // Per-region key ranking — batch's keyModeRunnerUp JSON field needs the
    // top-2 results; the shared orchestrator only stores the winner. The
    // resolver is windowed and cheap enough to call once per merged region.
    std::optional<analysis::KeyModeAnalysisResult> prevKey;
    // A region that starts in no measure is left out of the output; each one is counted
    // and the count written to stderr, never dropped silently. (No such region is known:
    // the measures tile the score's timeline, analyzeRegions works between the first
    // ChordRest and the score's end tick, and locateMeasureByTick maps the end tick to the
    // last measure.)
    std::size_t regionsInNoMeasure = 0;
    for (const auto& hr : regions) {
        const Fraction regionStart = Fraction::fromTicks(hr.startTick);
        const MeasureTickInfo regionMeasure = locateMeasureByTick(score, regionStart);
        const Measure* measure = regionMeasure.measure;
        if (!measure) {
            ++regionsInNoMeasure;
            continue;
        }

        const auto keyRanked = analysis::keyresolver::resolveKeyAndModeRanked(
            score, regionStart, static_cast<staff_idx_t>(refStaff),
            excludeStaves, keyPrefs,
            prevKey.has_value() ? &prevKey.value() : nullptr);
        prevKey = keyRanked.front();

        AnalyzedRegion ar;
        ar.startTick        = hr.startTick;
        ar.endTick          = hr.endTick;
        ar.measureNumber    = regionMeasure.number;
        const int tickInMeasure = hr.startTick - measure->tick().ticks();
        ar.beat             = 1.0 + static_cast<double>(tickInMeasure) / Constants::DIVISION;
        ar.chord            = hr.chordResult;
        ar.hasAnalyzedChord = hr.hasAnalyzedChord;
        ar.tones            = hr.tones;
        ar.key              = hr.keyModeResult;
        ar.keySeqMargin     = hr.keyConfidence;   // C1 L3 sequence-margin confidence (diagnostic-only)
        ar.fanout           = hr.fanout;           // Engage arc #8 fan-out summary (diagnostic-only)
        ar.keyRanked        = keyRanked;
        ar.pcMask           = pitchClassMask(ar.tones);
        ar.bassPc           = hr.chordResult.identity.bassPc;
        if (ar.bassPc < 0) {
            if (const auto* bassTone = analysis::bassToneFromTones(ar.tones)) {
                ar.bassPc = bassTone->pitch % 12;
            }
        }

        // Batch serialization view: cap the ranked alternatives carry
        // (FQ-6 explicit per-consumer projection; see kBatchAlternativesCap).
        analysis::appendCappedAlternatives(ar.alternatives, hr.alternatives, kBatchAlternativesCap);

        result.push_back(std::move(ar));
    }

    if (regionsInNoMeasure > 0) {
        std::cerr << "batch_analyze: " << regionsInNoMeasure << " of " << regions.size()
                  << " regions start in no measure and are left out of the output\n";
    }

    return result;
}

static AnalyzedRegion convertNotationRegion(
    const analysis::HarmonicRegion& region,
    const Score* score)
{
    AnalyzedRegion converted;
    converted.startTick = region.startTick;
    converted.endTick = region.endTick;
    converted.chord = region.chordResult;
    converted.hasAnalyzedChord = region.hasAnalyzedChord;
    converted.key = region.keyModeResult;
    converted.tones = region.tones;
    converted.pcMask = pitchClassMask(converted.tones);
    converted.bassPc = region.chordResult.identity.bassPc;

    if (converted.bassPc < 0) {
        if (const auto* bassTone = analysis::bassToneFromTones(converted.tones)) {
            converted.bassPc = bassTone->pitch % 12;
        }
    }

    const MeasureTickInfo regionMeasure = score
        ? locateMeasureByTick(score, Fraction::fromTicks(region.startTick))
        : MeasureTickInfo{};
    const Measure* measure = regionMeasure.measure;
    if (measure) {
        converted.measureNumber = regionMeasure.number;
        const int tickInMeasure = region.startTick - measure->tick().ticks();
        converted.beat = 1.0 + static_cast<double>(tickInMeasure) / Constants::DIVISION;
    } else {
        converted.measureNumber = 0;
        converted.beat = 1.0;
    }

    return converted;
}

static std::vector<AnalyzedRegion> convertNotationRegions(
    const std::vector<analysis::HarmonicRegion>& regions,
    const Score* score)
{
    std::vector<AnalyzedRegion> converted;
    converted.reserve(regions.size());
    for (const auto& region : regions) {
        converted.push_back(convertNotationRegion(region, score));
    }
    return converted;
}

static RegionDumpBundle analyzeScoreNotation(
    Score* score,
    const std::set<size_t>& excludeStaves)
{
    RegionDumpBundle dump;

    const Segment* firstSegment = score->tick2segment(Fraction(0, 1), true, SegmentType::ChordRest);
    if (!firstSegment) {
        return dump;
    }

    const Fraction startTick = firstSegment->tick();
    const Fraction endTick = score->endTick();

    std::vector<analysis::HarmonicRegion> finalRegions;
    std::vector<analysis::HarmonicRegion> preMergeRegions;
    std::vector<analysis::HarmonicRegion> postMergeRegions;
    {
        mu::notation::internal::HarmonicRegionDebugCapture capture {
            &preMergeRegions,
            &postMergeRegions,
        };
        mu::notation::internal::ScopedHarmonicRegionDebugCapture scopedCapture(&capture);
        finalRegions = mu::notation::analyzeHarmonicRhythm(
            score,
            startTick,
            endTick,
            excludeStaves,
            mu::notation::HarmonicRegionGranularity::Smoothed);
    }

    dump.finalRegions = convertNotationRegions(finalRegions, score);
    dump.preMergeRegions = convertNotationRegions(preMergeRegions, score);
    dump.postMergeRegions = postMergeRegions.empty()
        ? dump.finalRegions
        : convertNotationRegions(postMergeRegions, score);
    return dump;
}

// ══════════════════════════════════════════════════════════════════════════
// Formatting helpers
// ══════════════════════════════════════════════════════════════════════════

static const char* qualityToString(ChordQuality q)
{
    switch (q) {
    case ChordQuality::Major:          return "Major";
    case ChordQuality::Minor:          return "Minor";
    case ChordQuality::Diminished:     return "Diminished";
    case ChordQuality::Augmented:      return "Augmented";
    case ChordQuality::HalfDiminished: return "HalfDiminished";
    case ChordQuality::Suspended2:     return "Suspended2";
    case ChordQuality::Suspended4:     return "Suspended4";
    case ChordQuality::Power:          return "Power";
    default:                           return "Unknown";
    }
}

/// The tool's one table of unspelled pitch-class names: flat names when @p keyFifths is
/// on the flat side (< 0), else sharp names. The key-candidate dump reads the flat names
/// (keyFifths -1); --diagnose-measures reads both. (The formatter keeps the same rule in
/// csfPitchClassName, chordsymbolformatter.cpp, in an anonymous namespace the tool cannot
/// call.)
static const char* diagPcName(int pc, int keyFifths)
{
    static constexpr const char* SHARP[12] = {
        "C","C#","D","D#","E","F","F#","G","G#","A","A#","B"
    };
    static constexpr const char* FLAT[12] = {
        "C","Db","D","Eb","E","F","Gb","G","Ab","A","Bb","B"
    };
    pc = ((pc % 12) + 12) % 12;
    return keyFifths < 0 ? FLAT[pc] : SHARP[pc];
}

static std::string keyName(int fifths, analysis::KeySigMode mode)
{
    return std::string(analysis::keyModeTonicName(fifths, mode))
         + analysis::keyModeSuffix(mode);
}

// ── Stage-4 emission instrument: read-only key-candidate dump ────────────────
//
// Re-runs the per-region key resolution loop (threading prevKey exactly as
// regionanalyzer's loop does, but over the produced regions), with the resolver
// diagnostic dump enabled, and emits the per-candidate emission breakdown for
// any region whose [startTick,endTick) contains a requested tick (or whose
// startTick is requested), then a stub ("tick", "error") for each requested tick
// that no region contains. This is read-only: it does not touch the production
// regions vector or the standard JSON. analyzeKeyMode's emission scores are
// prevResult-independent, so the six-term breakdown is exact regardless of the
// prev chain; the resolver context records which path/promotions fired.
static void writeKeyCandidateDump(
    Score* score,
    const std::vector<AnalyzedRegion>& regions,
    size_t refStaff,
    const std::set<size_t>& excludeStaves,
    const analysis::KeyModeAnalyzerPreferences& keyPrefs,
    const std::set<int>& targetTicks,
    const std::string& sourceName,
    std::ostream& out)
{
    out << "{\n";
    out << "  \"source\": \"" << sourceName << "\",\n";
    out << "  \"key_candidate_dump\": [\n";

    std::optional<analysis::KeyModeAnalysisResult> prevKey;
    bool firstEmitted = true;
    std::set<int> matchedTicks;   // the requested ticks some region contains
    for (const AnalyzedRegion& r : regions) {
        analysis::keyresolver::KeyResolveDump dump;
        const Fraction regionStart = Fraction::fromTicks(r.startTick);
        const auto ranked = analysis::keyresolver::resolveKeyAndModeRanked(
            score, regionStart, static_cast<mu::engraving::staff_idx_t>(refStaff),
            excludeStaves, keyPrefs,
            prevKey.has_value() ? &prevKey.value() : nullptr, &dump);

        bool match = false;
        for (int t : targetTicks) {
            if (t == r.startTick || (t >= r.startTick && t < r.endTick)) {
                match = true;
                matchedTicks.insert(t);
            }
        }

        if (match) {
            if (!firstEmitted) { out << ",\n"; }
            firstEmitted = false;
            out << "    {\n";
            out << "      \"startTick\": " << r.startTick << ",\n";
            out << "      \"endTick\": " << r.endTick << ",\n";
            out << "      \"measure\": " << r.measureNumber << ",\n";
            out << "      \"beat\": " << fmtDouble(r.beat) << ",\n";
            out << "      \"notatedFifths\": " << dump.notatedFifths << ",\n";
            out << "      \"correctedFifths\": " << dump.correctedFifths << ",\n";
            out << "      \"declaredModeOrdinal\": " << dump.declaredModeOrdinal << ",\n";
            out << "      \"path\": \"" << dump.pathTaken << "\",\n";
            out << "      \"lookaheadBeats\": " << dump.lookaheadBeatsUsed << ",\n";
            out << "      \"hysteresisPromoted\": " << (dump.hysteresisPromoted ? "true" : "false") << ",\n";
            out << "      \"strongPriorPromoted\": " << (dump.strongPriorPromoted ? "true" : "false") << ",\n";
            out << "      \"productionKey\": \"" << keyName(r.key.keySignatureFifths, r.key.mode) << "\",\n";
            out << "      \"resolvedWinner\": \"" << keyName(ranked.front().keySignatureFifths, ranked.front().mode) << "\",\n";
            out << "      \"candidates\": [\n";
            for (size_t ci = 0; ci < dump.candidates.size(); ++ci) {
                const analysis::KeyCandidateScore& c = dump.candidates[ci];
                const analysis::KeySigMode m = analysis::keyModeFromIndex(c.modeIndex);
                out << "        {"
                    << "\"tonicPc\": " << c.tonicPc
                    << ", \"label\": \"" << diagPcName(c.tonicPc, /*keyFifths=*/-1) << analysis::keyModeSuffix(m) << "\""
                    << ", \"isMajor\": " << (analysis::keyModeIsMajor(m) ? "true" : "false")
                    << ", \"finalScore\": " << fmtDouble(c.finalScore)
                    << ", \"scale\": " << fmtDouble(c.scaleMembership)
                    << ", \"triad\": " << fmtDouble(c.triadEvidence)
                    << ", \"char\": " << fmtDouble(c.characteristicPitch)
                    << ", \"lt\": " << fmtDouble(c.trueLeadingTone)
                    << ", \"keySigProx\": " << fmtDouble(c.keySignatureProximity)
                    << ", \"prior\": " << fmtDouble(c.modePrior)
                    << ", \"declaredPenalty\": " << fmtDouble(c.declaredPenalty)
                    << ", \"disambig\": " << fmtDouble(c.disambiguationDelta)
                    << ", \"tonalCenter\": " << fmtDouble(c.tonalCenterScore)
                    << ", \"tonicW\": " << fmtDouble(c.tonicWeight)
                    << ", \"thirdW\": " << fmtDouble(c.thirdWeight)
                    << ", \"fifthW\": " << fmtDouble(c.fifthWeight)
                    << ", \"completeTriad\": " << (c.hasCompleteTriad ? "true" : "false")
                    << "}";
                out << (ci + 1 < dump.candidates.size() ? ",\n" : "\n");
            }
            out << "      ]\n";
            out << "    }";
        }

        prevKey = ranked.front();
    }
    // A requested tick that no region contains gets a stub, as --diagnose-measures does
    // for a measure it cannot find, so it is never left out silently.
    for (int t : targetTicks) {
        if (matchedTicks.count(t)) { continue; }
        if (!firstEmitted) { out << ",\n"; }
        firstEmitted = false;
        out << "    {\"tick\": " << t << ", \"error\": \"no region contains this tick\"}";
    }
    out << "\n  ]\n}\n";
}

// ══════════════════════════════════════════════════════════════════════════
// JSON output
// ══════════════════════════════════════════════════════════════════════════

// The key-agnostic region input the cadence, modulation and joint-key dumps read: one
// CadenceRegionInput per analyzed region (span, committed root or -1, quality, sounding
// pitch classes) with its "ends a phrase" flag. The flag is true for the final region of
// the piece, or when a tick of the picked phrase-boundary set (phraseBoundaryTicks, read
// from the engraving Score in main()) lies in [startTick, endTick). Built here once for
// the three dumps. (Whether a boundary tick inside a region marks that region as ending
// the phrase is an unverified premise: audit hit H-7.3-20.)
static std::vector<analysis::CadenceRegionInput> cadenceRegionInputs(
    const std::vector<AnalyzedRegion>& regions,
    const std::set<int>& phraseBoundaryTicks)
{
    std::vector<analysis::CadenceRegionInput> input;
    input.reserve(regions.size());
    for (size_t ri = 0; ri < regions.size(); ++ri) {
        const auto& r = regions[ri];
        analysis::CadenceRegionInput ci;
        ci.startTick = r.startTick;
        ci.endTick = r.endTick;
        ci.rootPc = r.hasAnalyzedChord ? r.chord.identity.rootPc : -1;
        ci.quality = r.chord.identity.quality;
        ci.pitchClassMask = r.pcMask;
        bool endsPhrase = (ri + 1 == regions.size());
        if (!endsPhrase) {
            auto it = phraseBoundaryTicks.lower_bound(r.startTick);
            if (it != phraseBoundaryTicks.end() && *it < r.endTick) {
                endsPhrase = true;
            }
        }
        ci.endsPhrase = endsPhrase;
        input.push_back(ci);
    }
    return input;
}

// ── Stage 4c-i: key-agnostic cadence anchor (read-only diagnostic) ───────────
// Invokes the new authentic-cadence detector (composing/analysis/section/
// cadencekeyanchor) on the analyzed regions and emits its global tonic anchor +
// the detected cadences as an extra top-level "cadenceAnchor" key. Default OFF
// (dumpCadenceAnchor=false) so the standard .ours.json is byte-identical. This dump
// feeds nothing. The detector itself does feed the region key on one path: under
// --joint-key-wiring, analyzeRegions calls applyJointKeyWiring (regionanalyzer.cpp),
// whose decideJointKey runs detectLocalModulations, which runs this detector, and
// overrides each region's key with the decision.
static void writeCadenceAnchorJson(const std::vector<AnalyzedRegion>& regions,
                                   const std::set<int>& phraseBoundaryTicks,
                                   int keySignatureFifths,
                                   std::ostream& out)
{
    const std::vector<analysis::CadenceRegionInput> input =
        cadenceRegionInputs(regions, phraseBoundaryTicks);

    const std::vector<analysis::AuthenticCadence> cadences =
        analysis::detectAuthenticCadences(input, keySignatureFifths);
    const analysis::CadenceKeyAnchor anchor =
        analysis::aggregateGlobalAnchor(cadences);

    out << "  \"cadenceAnchor\": {\n";
    out << "    \"keySignatureFifths\": " << keySignatureFifths            << ",\n";
    out << "    \"detected\": "    << (anchor.detected ? "true" : "false") << ",\n";
    out << "    \"tonicPc\": "     << anchor.tonicPc                       << ",\n";
    out << "    \"minorMode\": "   << (anchor.minorMode ? "true" : "false") << ",\n";
    out << "    \"confidence\": "  << fmtDouble(anchor.confidence, 5)      << ",\n";
    out << "    \"cadenceCount\": " << anchor.cadenceCount                 << ",\n";
    out << "    \"cadences\": [";
    for (size_t i = 0; i < cadences.size(); ++i) {
        const auto& c = cadences[i];
        out << (i == 0 ? "\n" : ",\n");
        out << "      {\"dominantTick\": " << c.dominantTick
            << ", \"tonicTick\": " << c.tonicTick
            << ", \"tonicPc\": " << c.tonicPc
            << ", \"minorMode\": " << (c.minorMode ? "true" : "false")
            << ", \"endsPhrase\": " << (c.endsPhrase ? "true" : "false")
            << ", \"chromaticLeadingTone\": " << (c.chromaticLeadingTone ? "true" : "false") << "}";
    }
    out << (cadences.empty() ? "" : "\n    ") << "]\n";
    out << "  }";
}

// ── Stage 4d-i: key-agnostic local-modulation detector (read-only diagnostic) ─
// Invokes the new local-modulation detector (composing/analysis/section/
// localmodulationdetector) on the analyzed regions and emits its candidate
// local-key spans + the key-agnostic global anchor as an extra top-level
// "modulation" key.  Default OFF (dumpModulation=false) so the standard .ours.json
// is byte-identical.  The detector reads ONLY chord root/quality + pitch content +
// the per-cadence list (NEVER the resolved key / KeyArea — the no-circularity rule,
// design §3). This dump feeds nothing; the detector itself feeds the region key under
// --joint-key-wiring, through decideJointKey (see writeCadenceAnchorJson).
// The CadenceRegionInput stream is the one cadenceRegionInputs builds, the stream
// writeCadenceAnchorJson reads, so the detector and the cadence diagnostic see the
// same inputs.
static void writeModulationJson(const std::vector<AnalyzedRegion>& regions,
                                const std::set<int>& phraseBoundaryTicks,
                                int keySignatureFifths,
                                std::ostream& out)
{
    const std::vector<analysis::CadenceRegionInput> input =
        cadenceRegionInputs(regions, phraseBoundaryTicks);

    const analysis::ModulationDetectionResult mod =
        analysis::detectLocalModulations(input, keySignatureFifths);

    out << "  \"modulation\": {\n";
    out << "    \"keySignatureFifths\": " << keySignatureFifths << ",\n";
    out << "    \"anchorDetected\": " << (mod.anchor.detected ? "true" : "false") << ",\n";
    out << "    \"anchorTonicPc\": " << mod.anchor.tonicPc << ",\n";
    out << "    \"anchorMinorMode\": " << (mod.anchor.minorMode ? "true" : "false") << ",\n";
    out << "    \"spanCount\": " << mod.spans.size() << ",\n";
    out << "    \"spans\": [";
    for (size_t i = 0; i < mod.spans.size(); ++i) {
        const auto& s = mod.spans[i];
        out << (i == 0 ? "\n" : ",\n");
        out << "      {\"startTick\": " << s.startTick
            << ", \"endTick\": " << s.endTick
            << ", \"tonicPc\": " << s.tonicPc
            << ", \"minorMode\": " << (s.minorMode ? "true" : "false")
            << ", \"establishmentChords\": " << s.establishmentChords
            << ", \"confirmingCadenceCount\": " << s.confirmingCadenceCount
            << ", \"firstCadenceTonicTick\": " << s.firstCadenceTonicTick
            << ", \"agreesWithAnchor\": " << (s.agreesWithAnchor ? "true" : "false") << "}";
    }
    out << (mod.spans.empty() ? "" : "\n    ") << "]\n";
    out << "  }";
}

// ── J-key-i: scoped constrained-joint KEY decision (read-only diagnostic) ──────
// Invokes the new scoped-joint key-decision producer (composing/analysis/section/
// jointkeydecision) on the analyzed regions and emits, per region, BOTH the
// soft-only (config A) and the soft+scoped-joint (config B) key decision plus the
// structural flags, as an extra top-level "jointKey" object.  Default OFF
// (dumpJointKey=false) so the standard .ours.json is byte-identical.
//
// The producer integrates ONLY key-agnostic + local-candidate evidence (the
// committed cadence anchor + modulation detector, the analyzeKeyMode local
// candidates, the notated signature, the declared-mode notation fact) and the
// chord alternatives for the scoped-joint coupling.  The PRODUCTION resolved key
// is carried through as an ECHOED reference ONLY (prodTonicPc/prodIsMajor) — the
// decision never reads it (no-circularity; design §10).  This dump feeds nothing; the
// producer, decideJointKey, does feed the region key under --joint-key-wiring
// (J-key-iii: applyJointKeyWiring in regionanalyzer.cpp builds its own input stream,
// calls decideJointKey and overrides each region's key with the soft decision).
// The CadenceRegionInput-equivalent fields are copied from the stream
// cadenceRegionInputs builds, the one writeCadenceAnchorJson / writeModulationJson read
// (same key-agnostic inputs).
//
// @p declaredModeOrdinal is the NOTATED <mode> at tick 0 read from the engraving
// KeySigEvent in main(): -1 unknown, 0 major, 1 minor (the declared-mode hint, a
// notation fact — NOT a resolved key).
static void writeJointKeyJson(const std::vector<AnalyzedRegion>& regions,
                              const std::set<int>& phraseBoundaryTicks,
                              int keySignatureFifths,
                              int declaredModeOrdinal,
                              std::ostream& out)
{
    const std::vector<analysis::CadenceRegionInput> cadenceInput =
        cadenceRegionInputs(regions, phraseBoundaryTicks);
    std::vector<analysis::JointKeyRegionInput> input;
    input.reserve(regions.size());
    for (size_t ri = 0; ri < regions.size(); ++ri) {
        const auto& r = regions[ri];
        const analysis::CadenceRegionInput& ci = cadenceInput[ri];
        analysis::JointKeyRegionInput ji;
        ji.startTick = ci.startTick;
        ji.endTick = ci.endTick;
        ji.rootPc = ci.rootPc;
        ji.quality = ci.quality;
        ji.pitchClassMask = ci.pitchClassMask;
        ji.endsPhrase = ci.endsPhrase;
        ji.bassPc = r.bassPc;

        // existing analyzeKeyMode local candidates (SOFT prior)
        for (const auto& kc : r.keyRanked) {
            analysis::JointKeyLocalCandidate lc;
            lc.tonicPc = kc.tonicPc;
            lc.isMajor = kc.isMajor();
            lc.confidence = kc.normalizedConfidence;
            ji.localCandidates.push_back(lc);
        }
        // chord winner + alternatives (scoped-joint coupling)
        if (r.hasAnalyzedChord) {
            ji.chordAlts.push_back({ r.chord.identity.rootPc, r.chord.identity.quality });
        }
        for (const auto& alt : r.alternatives) {
            ji.chordAlts.push_back({ alt.identity.rootPc, alt.identity.quality });
        }
        // production resolved key — ECHOED reference only (never read by the decision)
        ji.prodTonicPc = r.key.tonicPc;
        ji.prodIsMajor = r.key.isMajor();
        // declared-mode hint (notation fact)
        ji.declaredModeKnown = (declaredModeOrdinal == 0 || declaredModeOrdinal == 1);
        ji.declaredModeMinor = (declaredModeOrdinal == 1);
        input.push_back(ji);
    }

    const analysis::JointKeyResult jk =
        analysis::decideJointKey(input, keySignatureFifths);

    out << "  \"jointKey\": {\n";
    out << "    \"keySignatureFifths\": " << keySignatureFifths << ",\n";
    out << "    \"declaredModeOrdinal\": " << declaredModeOrdinal << ",\n";
    out << "    \"anchorDetected\": " << (jk.anchor.detected ? "true" : "false") << ",\n";
    out << "    \"anchorTonicPc\": " << jk.anchor.tonicPc << ",\n";
    out << "    \"anchorMinorMode\": " << (jk.anchor.minorMode ? "true" : "false") << ",\n";
    // J-key-ii-redux Step 1: the anchor's own confidence + cadence count, so the
    // separability instrument can test whether anchor STRENGTH discriminates a true
    // global tonic from an internal tonicization the anchor over-detects (the
    // ~44%-pin-wrong precision trap). Additive; production stays byte-identical.
    out << "    \"anchorConfidence\": " << fmtDouble(jk.anchor.confidence, 5) << ",\n";
    out << "    \"anchorCadenceCount\": " << jk.anchor.cadenceCount << ",\n";
    out << "    \"modulationSpanCount\": " << jk.modulationSpanCount << ",\n";
    out << "    \"coupledCount\": " << jk.coupledCount << ",\n";
    out << "    \"hardPinnedCount\": " << jk.hardPinnedCount << ",\n";
    // J-key-ii: the full scoped key lattice (note-inferred home candidates ∪ spans)
    // — lets the safety instrument test DCML-key representability (the successor to
    // the J-key-i home-fifths exclusion rate).
    out << "    \"latticeStates\": [";
    for (size_t i = 0; i < jk.latticeStates.size(); ++i) {
        const auto& st = jk.latticeStates[i];
        out << (i == 0 ? "" : ", ")
            << "{\"tonicPc\": " << st.tonicPc
            << ", \"isMajor\": " << (st.isMajor ? "true" : "false") << "}";
    }
    out << "],\n";
    out << "    \"decisions\": [";
    for (size_t i = 0; i < jk.decisions.size(); ++i) {
        const auto& d = jk.decisions[i];
        out << (i == 0 ? "\n" : ",\n");
        out << "      {\"startTick\": " << d.startTick
            << ", \"endTick\": " << d.endTick
            << ", \"softTonicPc\": " << d.softTonicPc
            << ", \"softIsMajor\": " << (d.softIsMajor ? "true" : "false")
            << ", \"jointTonicPc\": " << d.jointTonicPc
            << ", \"jointIsMajor\": " << (d.jointIsMajor ? "true" : "false")
            << ", \"prodTonicPc\": " << d.prodTonicPc
            << ", \"prodIsMajor\": " << (d.prodIsMajor ? "true" : "false")
            << ", \"keyHardPinned\": " << (d.keyHardPinned ? "true" : "false")
            << ", \"chordPinned\": " << (d.chordPinned ? "true" : "false")
            << ", \"keyAmbiguous\": " << (d.keyAmbiguous ? "true" : "false")
            << ", \"coupled\": " << (d.coupled ? "true" : "false")
            << ", \"jointChanged\": " << (d.jointChanged ? "true" : "false")
            << ", \"anchorContributed\": " << (d.anchorContributed ? "true" : "false")
            << ", \"modulationContributed\": " << (d.modulationContributed ? "true" : "false")
            << ", \"homeMajorTonicPc\": " << d.homeMajorTonicPc
            << ", \"homeMinorTonicPc\": " << d.homeMinorTonicPc << "}";
    }
    out << (jk.decisions.empty() ? "" : "\n    ") << "]\n";
    out << "  }";
}

// ── Stage 6-tonic-i: tonicization (applied-chord) labeler (read-only diagnostic) ─
// Invokes the new functional-labeling pass (composing/analysis/function/
// tonicizationlabeler) on the analyzed regions and emits, per region, the
// candidate tonicization label (V/x, V7/x, viio/x, viiø7/x) or null, as an extra
// top-level "tonicizations" array. Default OFF (dumpTonicization=false) so the
// standard .ours.json is byte-identical; the labeler NEVER feeds the resolver/
// formatter — it PRODUCES a label and is measured, not wired (wiring is 6-tonic-ii).
// The labeler legitimately consumes the RESOLVED key per region (Stage 6 runs
// after key resolution).
static void writeTonicizationJson(const std::vector<AnalyzedRegion>& regions,
                                  std::ostream& out)
{
    std::vector<analysis::TonicizationRegionInput> input;
    input.reserve(regions.size());
    for (const auto& r : regions) {
        analysis::TonicizationRegionInput ti;
        ti.startTick = r.startTick;
        ti.endTick = r.endTick;
        ti.rootPc = r.hasAnalyzedChord ? r.chord.identity.rootPc : -1;
        ti.quality = r.chord.identity.quality;
        const uint32_t ext = r.chord.identity.extensions;
        ti.hasMinorSeventh = analysis::hasExtension(ext, analysis::Extension::MinorSeventh);
        ti.hasDiminishedSeventh = analysis::hasExtension(ext, analysis::Extension::DiminishedSeventh);
        ti.pitchClassMask = r.pcMask;
        // Prevailing RESOLVED key for this region (Stage 4 output).
        ti.keyTonicPc = r.key.tonicPc;
        ti.keyIsMajor = r.key.isMajor();
        ti.keySignatureFifths = r.key.keySignatureFifths;
        input.push_back(ti);
    }

    const std::vector<analysis::TonicizationLabel> labels =
        analysis::labelTonicizations(input);

    out << "  \"tonicizations\": [";
    for (size_t i = 0; i < labels.size(); ++i) {
        const auto& l = labels[i];
        out << (i == 0 ? "\n" : ",\n");
        out << "      {\"startTick\": " << regions[i].startTick
            << ", \"isApplied\": " << (l.isApplied ? "true" : "false")
            << ", \"label\": \"" << jsonEscape(l.label) << "\""
            << ", \"targetPc\": " << l.targetPc
            << ", \"targetDegree\": " << l.targetDegree
            << ", \"hasSeventh\": " << (l.hasSeventh ? "true" : "false")
            << ", \"leadingTonePc\": " << l.leadingTonePc << "}";
    }
    out << (labels.empty() ? "" : "\n    ") << "]";
}

// ── Phase 5c Step M: the dormant Layer-5 (FUNCTION) would-be labels (read-only) ──
// Drives the dormant L5 over the analyzed regions — the SAME legacy region substrate as
// the 53/24/53 BIR gate baseline (r.chord.identity + r.key + tones + pcMask are exactly
// classifyRelationalLabel / assembleFunctionOutput's inputs) — and emits, per region, the
// would-be L5 Roman numeral (classifyRelationalLabel.label, carried verbatim through the §7
// assembleFunctionOutput) + its relational role + the open mark, ALONGSIDE the UNGUARDED
// inline formatRomanNumeral baseline (the §5.6 applied-divergence comparator). Read-only /
// measurement-only: the dormant L5 NEVER feeds a production output (default OFF ⇒ the
// standard .ours.json is byte-identical). L5 is ADDITIVE over L4 (§7) — the committed root
// (committedIdentity.rootPc, echoed for the class-(b) check) is UNCHANGED here; the
// relational label only changes the RN STRING. Spec: cowork_layer5_function_design.md
// §5.6/§7; cc_instruction Phase-5c Step M.
static const char* relationalRoleName(analysis::RelationalRole role)
{
    switch (role) {
    case analysis::RelationalRole::None:             return "None";
    case analysis::RelationalRole::AugmentedSixth:   return "AugmentedSixth";
    case analysis::RelationalRole::Neapolitan:       return "Neapolitan";
    case analysis::RelationalRole::AppliedSecondary: return "AppliedSecondary";
    case analysis::RelationalRole::ModalMixture:     return "ModalMixture";
    }
    return "None";
}

static void writeL5Json(const std::vector<AnalyzedRegion>& regions,
                        const KeyModeAnalysisResult& globalKey,
                        std::ostream& out)
{
    // The next committed root per region (the applied resolution target — §5.6).
    auto nextRootOf = [&](size_t i) -> int {
        for (size_t j = i + 1; j < regions.size(); ++j) {
            if (regions[j].hasAnalyzedChord && regions[j].chord.identity.rootPc >= 0) {
                return regions[j].chord.identity.rootPc;
            }
        }
        return -1;
    };

    std::vector<analysis::FunctionUnitAssembly> units;
    units.reserve(regions.size());
    std::vector<std::string> inlineRoman;   // the UNGUARDED inline formatRomanNumeral baseline (§5.6)
    std::vector<int> nextRoots;
    for (size_t i = 0; i < regions.size(); ++i) {
        const auto& r = regions[i];
        const int nextRoot = nextRootOf(i);
        nextRoots.push_back(nextRoot);

        // The Step-5 relational classifier input — mapped from the legacy region (§5.6).
        analysis::RelationalLabelInput in;
        in.identity = r.chord.identity;
        in.keyFifths = r.key.keySignatureFifths;
        in.keyMode = r.key.mode;
        in.keyTonicPc = r.key.tonicPc;
        in.nextRootPc = nextRoot;
        in.pitchClassMask = r.pcMask;
        for (const auto& t : r.tones) {
            if (t.tpc >= 0) { in.noteTpcs.push_back(t.tpc); }
        }
        const analysis::RelationalLabel rel = r.hasAnalyzedChord
            ? analysis::classifyRelationalLabel(in)
            : analysis::RelationalLabel{};

        analysis::FunctionUnitAssembly u;
        u.startTick = r.startTick;
        u.endTick = r.endTick;
        u.committedIdentity = r.chord.identity;
        u.chord.rootPc = r.chord.identity.rootPc;
        u.chord.quality = r.chord.identity.quality;
        u.committed = r.hasAnalyzedChord;
        u.relational = rel;
        u.openMark = false;          // the legacy region substrate carries no L4 abstain → no open mark
        u.resolverConfidence = 0.0;  // no resolver here (the override needs the L4-decoder carried contract)
        units.push_back(u);

        // The UNGUARDED inline path baseline (§5.6): what formatRomanNumeral emits given the
        // next root WITHOUT the foreign-tone guard — the comparator the §5.6 divergence names
        // (it "would write V7/III"). Read from the published deriveBaseRomanNumeral
        // (functionromannumeral.h), which wraps diatonicDegreeForRootPc + formatRomanNumeral;
        // with nextRootPc set, the formatter may emit its inline applied label.
        std::string inl;
        if (r.hasAnalyzedChord) {
            analysis::BaseRomanNumeralInput bin;
            bin.identity = r.chord.identity;
            bin.keyFifths = r.key.keySignatureFifths;
            bin.keyMode = r.key.mode;
            bin.keyTonicPc = r.key.tonicPc;
            bin.nextRootPc = nextRoot;
            inl = analysis::deriveBaseRomanNumeral(bin).label;
        }
        inlineRoman.push_back(inl);
    }

    // §7: invoke the dormant assembleFunctionOutput over the score's units (empty cadences /
    // modulations on this measurement substrate) — exercising the §7 assembly over real
    // scores; it carries each unit's relational.label as romanNumeral verbatim.
    const analysis::FunctionLayerOutput out5 = analysis::assembleFunctionOutput(
        units, /*cadences=*/{}, /*modulations=*/{},
        globalKey.tonicPc, /*homeMinor=*/!globalKey.isMajor());

    out << "  \"l5\": [";
    for (size_t i = 0; i < out5.units.size(); ++i) {
        const auto& u = out5.units[i];
        out << (i == 0 ? "\n" : ",\n");
        out << "      {\"startTick\": " << u.startTick
            << ", \"endTick\": " << u.endTick
            << ", \"rootPitchClass\": " << u.committedIdentity.rootPc
            << ", \"l5RomanNumeral\": \"" << jsonEscape(u.romanNumeral) << "\""
            << ", \"role\": \"" << relationalRoleName(u.relationalRole) << "\""
            << ", \"openMark\": " << (u.openMark ? "true" : "false")
            << ", \"inlineRomanNumeral\": \"" << jsonEscape(inlineRoman[i]) << "\""
            << ", \"nextRootPc\": " << nextRoots[i] << "}";
    }
    out << (out5.units.empty() ? "" : "\n    ") << "]";
}

// ── C1 reliability (--dump-region-keymargin) — the L3 sequence-margin export ───
//
// DIAGNOSTIC ONLY (mirrors --dump-fullspine / --decode-keymode). Emits, per BATCH
// region, the two Layer-3 boundary confidences the C1 contract §3 L3 row needs:
//   * keySeqMargin  = AnalyzedRegion.keySeqMargin (= HarmonicRegion.keyConfidence
//                     = rep.confidence) — the SEQUENCE MARGIN, the contract's THE
//                     boundary confidence (D-L3a), dropped by the standard writeJson.
//   * keySigmoid    = key.normalizedConfidence — the C1 EMISSION sigmoid, identical
//                     to the standard .ours.json region "keyConfidence" field.
// The region key/root are emitted too so the C1 harness can self-validate the
// startTick join against the frozen gate corpus (same analyzeScore ⇒ same regions).
// Called from a flag path that returns BEFORE the standard writeJson, so the
// standard corpus is byte-identical by construction (the whole point).
//
// "uncertain" is the key sequence decoder's own flag rule (confidence < its
// uncertainThreshold) applied to keySeqMargin, with the threshold read from the
// decoder instance the region analyzer runs (kDefaultKeyModeSequencePreferences,
// regionanalyzer.cpp), not a copy of its value.
static constexpr double kRegionKeyUncertainBar =
    analysis::keymodeseq::kDefaultKeyModeSequencePreferences.uncertainThreshold;

static void writeRegionKeyMarginJson(
    const std::vector<AnalyzedRegion>& regions,
    const std::string& stem,
    const std::string& presetName,
    std::ostream& out)
{
    out << "{\n";
    out << "  \"stem\": \"" << jsonEscape(stem) << "\",\n";
    out << "  \"preset\": \"" << jsonEscape(presetName) << "\",\n";
    out << "  \"analysisPath\": \"region-keymargin\",\n";
    out << "  \"regions\": [";
    for (size_t i = 0; i < regions.size(); ++i) {
        const AnalyzedRegion& r = regions[i];
        const int rootPc = r.hasAnalyzedChord ? r.chord.identity.rootPc : -1;
        out << (i ? ",\n    " : "\n    ");
        out << "{ \"startTick\": " << r.startTick
            << ", \"endTick\": " << r.endTick
            << ", \"key\": \"" << jsonEscape(keyName(r.key.keySignatureFifths, r.key.mode)) << "\""
            << ", \"rootPitchClass\": " << rootPc
            << ", \"keySeqMargin\": " << fmtDouble(r.keySeqMargin, 6)
            << ", \"keySigmoid\": " << fmtDouble(r.key.normalizedConfidence, 6)
            << ", \"uncertain\": "
            << (r.keySeqMargin < kRegionKeyUncertainBar ? "true" : "false")
            << " }";
    }
    out << (regions.empty() ? "]" : "\n  ]") << "\n}\n";
}

// ── Engage arc #8 (--dump-fanout) — the TRUE untruncated Layer-5 fan-out export ─
//
// DIAGNOSTIC ONLY (mirrors --dump-region-keymargin). Emits, per BATCH region, the
// uncapped above-threshold competition fan-out the region's committed slice produced
// — the real ranked-set size Layer 5 will select over, BEFORE applyHarmonicFunction()'s
// cap-of-3. Fields (all from AnalyzedRegion.fanout = HarmonicRegion.fanout, captured
// from the production gateCtx):
//   * fanoutTotal          = gateCtx.rawCandidates.size() (uncapped winning-bass fan-out)
//   * fanoutAboveThreshold = candidates with score >= gateCtx.threshold (the pre-cap set)
//   * distinctRootsTotal   = distinct rootPc across all rawCandidates
//   * distinctRootsAbove   = distinct rootPc across the above-threshold set
// A region with fanoutTotal == 0 ran no fresh competition (inherited/gap/fallback slice)
// and is excluded from the fan-out distribution by the read-only analysis script.
// Called from a flag path that returns BEFORE the standard writeJson, so the standard
// corpus is byte-identical by construction (the whole point).
static void writeFanoutJson(
    const std::vector<AnalyzedRegion>& regions,
    const std::string& stem,
    const std::string& presetName,
    std::ostream& out)
{
    out << "{\n";
    out << "  \"stem\": \"" << jsonEscape(stem) << "\",\n";
    out << "  \"preset\": \"" << jsonEscape(presetName) << "\",\n";
    out << "  \"analysisPath\": \"fanout\",\n";
    out << "  \"regions\": [";
    for (size_t i = 0; i < regions.size(); ++i) {
        const AnalyzedRegion& r = regions[i];
        const int rootPc = r.hasAnalyzedChord ? r.chord.identity.rootPc : -1;
        out << (i ? ",\n    " : "\n    ");
        out << "{ \"startTick\": " << r.startTick
            << ", \"endTick\": " << r.endTick
            << ", \"rootPitchClass\": " << rootPc
            << ", \"fanoutTotal\": " << r.fanout.total
            << ", \"fanoutAboveThreshold\": " << r.fanout.aboveThreshold
            << ", \"distinctRootsTotal\": " << r.fanout.distinctRootsTotal
            << ", \"distinctRootsAbove\": " << r.fanout.distinctRootsAbove
            << " }";
    }
    out << (regions.empty() ? "]" : "\n  ]") << "\n}\n";
}

static void writeJson(
    const std::vector<AnalyzedRegion>& regions,
    const std::string& sourceName,
    const std::string& presetName,
    const KeyModeAnalysisResult& globalKey,
    const char* analysisPath,
    std::ostream& out,
    bool dumpCadenceAnchor = false,
    const std::set<int>& phraseBoundaryTicks = {},
    int notatedSignatureFifths = 0,
    bool dumpTonicization = false,
    bool dumpModulation = false,
    bool dumpJointKey = false,
    int declaredModeOrdinal = -1,
    bool dumpL5 = false)
{
    out << "{\n";
    out << "  \"source\": \""      << jsonEscape(sourceName)                                            << "\",\n";
    out << "  \"preset\": \""      << jsonEscape(presetName)                                            << "\",\n";
    out << "  \"analysisPath\": \"" << jsonEscape(analysisPath)                                          << "\",\n";
    out << "  \"detectedKey\": \"" << jsonEscape(keyName(globalKey.keySignatureFifths, globalKey.mode)) << "\",\n";
    out << "  \"keyConfidence\": " << fmtDouble(globalKey.normalizedConfidence)                         << ",\n";
    out << "  \"regions\": [\n";

    for (size_t i = 0; i < regions.size(); ++i) {
        const auto& r = regions[i];
        const bool isLast = (i + 1 == regions.size());

        const int rootPitchClass = r.hasAnalyzedChord ? r.chord.identity.rootPc : -1;
        const std::string chordSym = r.hasAnalyzedChord
            ? analysis::ChordSymbolFormatter::formatSymbol(r.chord, r.key.keySignatureFifths)
            : std::string();
        const std::string romanNum = r.hasAnalyzedChord
            ? analysis::ChordSymbolFormatter::formatRomanNumeral(r.chord)
            : std::string();
        const std::string regionKeyName = keyName(r.key.keySignatureFifths, r.key.mode);
        const double durationQn = static_cast<double>(r.endTick - r.startTick) / Constants::DIVISION;

        // Chord score and margin (winner score − best alternative score).
        const double chordScore  = r.chord.identity.score;
        const double chordMargin = r.alternatives.empty()
                                   ? 0.0
                                   : (chordScore - r.alternatives[0].identity.score);

        // Distinct pitch-class count from bitmask.
        int noteCount = 0;
        for (int bit = 0; bit < 12; ++bit) {
            if (r.pcMask & (static_cast<uint16_t>(1u) << bit)) ++noteCount;
        }

        const bool bassIsRoot = (r.hasAnalyzedChord && r.bassPc >= 0 && r.bassPc == r.chord.identity.rootPc);

        out << "    {\n";
        out << "      \"measureNumber\": "   << r.measureNumber                                      << ",\n";
        out << "      \"beat\": "            << fmtDouble(r.beat, 4)                                 << ",\n";
        out << "      \"startTick\": "       << r.startTick                                          << ",\n";
        out << "      \"endTick\": "         << r.endTick                                            << ",\n";
        out << "      \"duration\": "        << fmtDouble(durationQn, 6)                             << ",\n";
        out << "      \"rootPitchClass\": "  << rootPitchClass                                      << ",\n";
        out << "      \"quality\": \""       << qualityToString(r.chord.identity.quality)            << "\",\n";
        out << "      \"chordSymbol\": \""   << jsonEscape(chordSym)                                 << "\",\n";
        out << "      \"romanNumeral\": \""  << jsonEscape(romanNum)                                 << "\",\n";
        out << "      \"chordScore\": "      << fmtDouble(chordScore, 5)                             << ",\n";
        out << "      \"chordScoreMargin\": "<< fmtDouble(chordMargin, 5)                            << ",\n";
        out << "      \"key\": \""           << jsonEscape(regionKeyName)                            << "\",\n";
        out << "      \"keyConfidence\": "   << fmtDouble(r.key.normalizedConfidence)                << ",\n";

        // Key/mode runner-up: second-best candidate from analyzeKeyMode().
        if (r.keyRanked.size() >= 2) {
            const auto& ru = r.keyRanked[1];
            out << "      \"keyModeRunnerUp\": {"
                << "\"key\": \""      << jsonEscape(keyName(ru.keySignatureFifths, ru.mode)) << "\", "
                << "\"confidence\": " << fmtDouble(ru.normalizedConfidence)
                << "},\n";
        } else {
            out << "      \"keyModeRunnerUp\": null,\n";
        }

        out << "      \"pitchClassSet\": "   << r.pcMask                                             << ",\n";
        out << "      \"bassPitchClass\": "  << r.bassPc                                             << ",\n";
        out << "      \"bassIsRoot\": "      << (bassIsRoot ? "true" : "false")                      << ",\n";
        out << "      \"noteCount\": "       << noteCount                                            << ",\n";
        out << "      \"diatonicToKey\": "    << (r.chord.function.diatonicToKey ? "true" : "false") << ",\n";
        out << "      \"hasAnalyzedChord\": " << (r.hasAnalyzedChord ? "true" : "false")           << ",\n";
        out << "      \"tones\": [\n";

        for (size_t ti = 0; ti < r.tones.size(); ++ti) {
            const auto& tone = r.tones[ti];
            const bool isLastTone = (ti + 1 == r.tones.size());
            out << "        {"
                << "\"pitch\": " << tone.pitch << ", "
                << "\"tpc\": " << tone.tpc << ", "
                << "\"weight\": " << fmtDouble(tone.weight, 6) << ", "
                << "\"isBass\": " << (tone.isBass ? "true" : "false") << ", "
                << "\"durationInRegion\": " << tone.durationInRegion << ", "
                << "\"distinctMetricPositions\": " << tone.distinctMetricPositions << ", "
                << "\"simultaneousVoiceCount\": " << tone.simultaneousVoiceCount
                << "}" << (isLastTone ? "" : ",") << "\n";
        }

        out << "      ],\n";
        out << "      \"alternatives\": [\n";

        for (size_t ai = 0; ai < r.alternatives.size(); ++ai) {
            const auto& alt = r.alternatives[ai];
            const bool isLastAlt = (ai + 1 == r.alternatives.size());
            const std::string altSym = analysis::ChordSymbolFormatter::formatSymbol(
                alt, r.key.keySignatureFifths);
            const std::string altRn = analysis::ChordSymbolFormatter::formatRomanNumeral(alt);

            const bool altBassIsRoot = (alt.identity.bassPc == alt.identity.rootPc);
            out << "        {"
                << "\"rootPitchClass\": " << alt.identity.rootPc << ", "
                << "\"bassPitchClass\": " << alt.identity.bassPc << ", "
                << "\"quality\": \""      << qualityToString(alt.identity.quality) << "\", "
                << "\"bassIsRoot\": "     << (altBassIsRoot ? "true" : "false") << ", "
                << "\"chordSymbol\": \""  << jsonEscape(altSym) << "\", "
                << "\"romanNumeral\": \"" << jsonEscape(altRn)  << "\", "
                << "\"score\": "          << fmtDouble(alt.identity.score, 5)
                << "}";
            if (!isLastAlt) out << ",";
            out << "\n";
        }

        out << "      ]\n";
        out << "    }";
        if (!isLast) out << ",";
        out << "\n";
    }

    if (dumpCadenceAnchor || dumpTonicization || dumpModulation || dumpJointKey || dumpL5) {
        out << "  ],\n";
        bool wroteExtra = false;
        if (dumpCadenceAnchor) {
            writeCadenceAnchorJson(regions, phraseBoundaryTicks, notatedSignatureFifths, out);
            wroteExtra = true;
        }
        if (dumpModulation) {
            if (wroteExtra) {
                out << ",\n";
            }
            writeModulationJson(regions, phraseBoundaryTicks, notatedSignatureFifths, out);
            wroteExtra = true;
        }
        if (dumpJointKey) {
            if (wroteExtra) {
                out << ",\n";
            }
            writeJointKeyJson(regions, phraseBoundaryTicks, notatedSignatureFifths,
                              declaredModeOrdinal, out);
            wroteExtra = true;
        }
        if (dumpTonicization) {
            if (wroteExtra) {
                out << ",\n";
            }
            writeTonicizationJson(regions, out);
            wroteExtra = true;
        }
        if (dumpL5) {
            if (wroteExtra) {
                out << ",\n";
            }
            writeL5Json(regions, globalKey, out);
            wroteExtra = true;
        }
        out << "\n}\n";
    } else {
        out << "  ]\n";
        out << "}\n";
    }
}

// ══════════════════════════════════════════════════════════════════════════
// Diagnostic output (--diagnose-measures)
// ══════════════════════════════════════════════════════════════════════════

// The dump's word for each chord template, keyed by the template's interval set, not by
// its index: a label follows analysis::kTemplateIntervals (chordanalyzer.h), the one
// source of the template table, so a reordering there cannot mislabel a template, and a
// template added or changed there without a word here fails the build (the static_assert
// below). The interval part of each label is read from that table.
struct DiagTemplateWord {
    std::array<int, analysis::kMaxTemplateTones> intervals;
    const char* word;
};
static constexpr DiagTemplateWord kDiagTemplateWords[] = {
    { { { 0, 4, 7, -1 } },  "Major triad" },
    { { { 0, 4, 7, 11 } },  "Maj7" },
    { { { 0, 4, 7, 10 } },  "Dom7" },
    { { { 0, 4, 6, 10 } },  "Dom7b5" },
    { { { 0, 3, 7, -1 } },  "Minor triad" },
    { { { 0, 3, 7, 10 } },  "Min7" },
    { { { 0, 3, 6, -1 } },  "Diminished" },
    { { { 0, 5, 6, 10 } },  "Sus4b5" },
    { { { 0, 3, 6, 10 } },  "HalfDim" },
    { { { 0, 4, 8, -1 } },  "Augmented" },
    { { { 0, 4, 8, 10 } },  "Aug dom7" },
    { { { 0, 2, 7, -1 } },  "Sus2" },
    { { { 0, 5, 7, 10 } },  "Sus4" },
    { { { 0, 5, 7, 11 } },  "Sus4+Maj7" },
    { { { 0, 5, 8, 10 } },  "Sus4#5" },
    { { { 0, 6, 7, -1 } },  "Sus#4" },
    { { { 0, 7, -1, -1 } }, "Power" },
};
static constexpr std::size_t kDiagTemplateWordCount =
    sizeof(kDiagTemplateWords) / sizeof(kDiagTemplateWords[0]);

/// Index into kDiagTemplateWords of the word whose interval set equals template
/// @p tplIdx's in analysis::kTemplateIntervals, or -1 when none does.
static constexpr int diagTemplateWordIndex(std::size_t tplIdx)
{
    for (std::size_t w = 0; w < kDiagTemplateWordCount; ++w) {
        bool same = true;
        for (std::size_t k = 0; k < analysis::kMaxTemplateTones; ++k) {
            if (kDiagTemplateWords[w].intervals[k] != analysis::kTemplateIntervals[tplIdx][k]) {
                same = false;
            }
        }
        if (same) {
            return static_cast<int>(w);
        }
    }
    return -1;
}

static constexpr bool diagEveryTemplateHasWord()
{
    for (std::size_t t = 0; t < analysis::kTemplateCount; ++t) {
        if (diagTemplateWordIndex(t) < 0) {
            return false;
        }
    }
    return true;
}
static_assert(diagEveryTemplateHasWord(),
              "every template in analysis::kTemplateIntervals needs a word in kDiagTemplateWords");

/// "<word> {<intervals>}" for template @p tplIdx, e.g. "Major triad {0,4,7}"; "Unknown"
/// outside [0, kTemplateCount).
static std::string diagTemplateName(int tplIdx)
{
    if (tplIdx < 0 || tplIdx >= static_cast<int>(analysis::kTemplateCount)) { return "Unknown"; }
    const std::size_t t = static_cast<std::size_t>(tplIdx);
    std::string name = kDiagTemplateWords[static_cast<std::size_t>(diagTemplateWordIndex(t))].word;
    name += " {";
    bool first = true;
    for (const int interval : analysis::kTemplateIntervals[t]) {
        if (interval < 0) {
            continue;
        }
        if (!first) {
            name += ",";
        }
        first = false;
        name += std::to_string(interval);
    }
    name += "}";
    return name;
}

// Context banner for each diagnosed region (Stage 2.3 addendum). diagnoseChord() replays
// the production pipeline with whatever temporal context it is handed. The batch dump
// passes NULL (region-in-isolation — correct per the 2.3 scoping decision; threading the
// real inter-region context is roadmap 2.3b). The banner makes that explicit so an
// rcb-class investigation can never mistake an isolated dump for an in-context verdict.
// Conditional by design: a future 2.3b caller that threads a real context gets an accurate
// summary instead of a misleading NONE. Never returns empty.
static std::string diagContextBanner(const analysis::ChordTemporalContext* ctx, int keyFifths)
{
    if (!ctx) {
        return "NONE (isolated region — progression signals computed with null temporal "
               "context; inter-region effects such as rootContinuityBonus feed are NOT "
               "represented. For in-context diagnosis see roadmap 2.3b.)";
    }
    std::ostringstream os;
    os << "PRESENT (previousRootPc=" << ctx->previousRootPc;
    if (ctx->previousRootPc >= 0) {
        os << " [" << diagPcName(ctx->previousRootPc, keyFifths) << "]";
    }
    os << ", previousBassPc=" << ctx->previousBassPc
       << ", nextRootPc=" << ctx->nextRootPc
       << ", consecutiveBassStepwiseCount=" << ctx->consecutiveBassStepwiseCount
       << ", regionMetricWeight=" << fmtDouble(ctx->regionMetricWeight, 3)
       << "). Inter-region progression signals ARE represented.";
    return os.str();
}

static void writeDiagnosticJson(
    const std::vector<AnalyzedRegion>& regions,
    const std::set<int>& diagnoseMeasures,
    const std::string& sourceName,
    const analysis::ChordAnalyzerPreferences& chordPrefs,
    std::ostream& out)
{
    const analysis::RuleBasedChordAnalyzer diagAnalyzer;

    out << "{\n";
    out << "  \"source\": \"" << jsonEscape(sourceName) << "\",\n";
    out << "  \"diagnose_measures\": [\n";

    // Displayed measure numbers can repeat: a numbering offset, a section break that
    // restarts at one, or a pickup measure left out of the count, which bears the number
    // of the first full measure (locateMeasureByTick). Every measure bearing a requested
    // number is diagnosed, in score order, at its earliest-beat region; when the number
    // names more than one measure, each block says which occurrence it is.
    struct DiagTarget {
        int measure = 0;
        const AnalyzedRegion* region = nullptr;   // null: no measure bears the number
        std::size_t occurrence = 0;               // 1-based, in score order
        std::size_t occurrences = 0;
    };
    std::vector<DiagTarget> targets;
    for (int targetMeasure : diagnoseMeasures) {
        // (measure start tick, earliest-beat region) for each measure bearing the number
        std::vector<std::pair<int, const AnalyzedRegion*>> found;
        for (const auto& r : regions) {
            if (r.measureNumber != targetMeasure) {
                continue;
            }
            const int measureStart = r.startTick
                - static_cast<int>(std::lround((r.beat - 1.0) * Constants::DIVISION));
            auto it = std::find_if(found.begin(), found.end(),
                                   [measureStart](const std::pair<int, const AnalyzedRegion*>& f) {
                                       return f.first == measureStart;
                                   });
            if (it == found.end()) {
                found.emplace_back(measureStart, &r);
            } else if (r.beat < it->second->beat) {
                it->second = &r;
            }
        }
        std::sort(found.begin(), found.end(),
                  [](const std::pair<int, const AnalyzedRegion*>& a,
                     const std::pair<int, const AnalyzedRegion*>& b) { return a.first < b.first; });
        if (found.empty()) {
            targets.push_back({ targetMeasure, nullptr, 0, 0 });
        }
        for (std::size_t i = 0; i < found.size(); ++i) {
            targets.push_back({ targetMeasure, found[i].second, i + 1, found.size() });
        }
    }

    bool firstBlock = true;
    for (const DiagTarget& target : targets) {
        const AnalyzedRegion* region = target.region;
        if (!region) {
            // Measure not found — emit a stub.
            if (!firstBlock) { out << ",\n"; }
            firstBlock = false;
            out << "    {\"measure\": " << target.measure << ", \"error\": \"measure not found\"}\n";
            continue;
        }

        // Run the diagnostic — a VIEW into the production pipeline (Stage 2.3).
        // diagnoseChord() replays analyzeChord + applyIter8691Pedal +
        // applyPostScoringGates with the SAME preset prefs the batch run used, so
        // diag.finalWinner is the production winner for this region in isolation.
        // (No inter-region temporal context is threaded here: the dump shows the
        // region's own vertical/competition evidence, not its neighbours' signals.)
        // NULL temporal context — region-in-isolation (roadmap 2.3b threads the real
        // context). Named so the banner below reflects whatever is actually passed.
        const analysis::ChordTemporalContext* diagContext = nullptr;
        const auto diag = diagAnalyzer.diagnoseChord(
            region->tones,
            region->key.keySignatureFifths,
            region->key.mode,
            diagContext,
            chordPrefs);

        const int keyFifths = region->key.keySignatureFifths;

        if (!firstBlock) { out << ",\n"; }
        firstBlock = false;

        out << "    {\n";
        // Banner FIRST — every diagnosed region states its temporal context explicitly so
        // an isolated dump can never be mistaken for an in-context verdict (Stage 2.3).
        out << "      \"context\": \"" << jsonEscape(diagContextBanner(diagContext, keyFifths)) << "\",\n";
        out << "      \"measure\": " << region->measureNumber << ",\n";
        if (target.occurrences > 1) {
            out << "      \"occurrence\": " << target.occurrence << ",\n";
            out << "      \"occurrences\": " << target.occurrences << ",\n";
        }
        out << "      \"beat\": " << fmtDouble(region->beat, 4) << ",\n";
        out << "      \"key\": \"" << jsonEscape(keyName(region->key.keySignatureFifths, region->key.mode)) << "\",\n";
        out << "      \"output_symbol\": \"" << jsonEscape(
            region->hasAnalyzedChord
                ? analysis::ChordSymbolFormatter::formatSymbol(region->chord, keyFifths)
                : std::string("?")) << "\",\n";

        // ── Collected notes ─────────────────────────────────────────────
        out << "      \"collected_notes\": [\n";
        for (size_t ti = 0; ti < region->tones.size(); ++ti) {
            const auto& t = region->tones[ti];
            const int pc = t.pitch % 12;
            out << "        {"
                << "\"pitch_class\": " << pc << ", "
                << "\"pc_name\": \"" << diagPcName(pc, keyFifths) << "\", "
                << "\"midi\": " << t.pitch << ", "
                << "\"weight\": " << fmtDouble(t.weight, 6) << ", "
                << "\"duration_ticks\": " << t.durationInRegion << ", "
                << "\"is_bass\": " << (t.isBass ? "true" : "false")
                << "}";
            if (ti + 1 < region->tones.size()) { out << ","; }
            out << "\n";
        }
        out << "      ],\n";
        out << "      \"bass_pc\": " << diag.bassPc << ",\n";
        out << "      \"bass_pc_name\": \"" << diagPcName(diag.bassPc, keyFifths) << "\",\n";
        out << "      \"distinct_pcs\": " << diag.distinctPcs << ",\n";

        // ── Per-PC weight histogram ─────────────────────────────────────
        out << "      \"pc_weights\": {";
        bool firstPc = true;
        for (int pc = 0; pc < 12; ++pc) {
            if (diag.pcWeights[static_cast<size_t>(pc)] < 0.001) { continue; }
            if (!firstPc) { out << ", "; }
            firstPc = false;
            out << "\"" << diagPcName(pc, keyFifths) << "(" << pc << ")\": "
                << fmtDouble(diag.pcWeights[static_cast<size_t>(pc)], 5);
        }
        out << "},\n";

        // ── FINAL winner — the production winner BY CONSTRUCTION ────────
        // (diagnoseChord replays analyzeChord + applyIter8691Pedal +
        // applyPostScoringGates; diag.finalWinner == analyzeWithGates().front()).
        out << "      \"final_winner\": ";
        if (diag.hasWinner) {
            const auto& w = diag.finalWinner.identity;
            out << "{"
                << "\"root_pc\": " << w.rootPc << ", "
                << "\"root_name\": \"" << diagPcName(w.rootPc, keyFifths) << "\", "
                << "\"bass_pc\": " << w.bassPc << ", "
                << "\"quality\": \"" << qualityToString(w.quality) << "\", "
                << "\"score\": " << fmtDouble(w.score, 5) << ", "
                << "\"symbol\": \"" << jsonEscape(
                       analysis::ChordSymbolFormatter::formatSymbol(diag.finalWinner, keyFifths))
                << "\"}";
        } else {
            out << "null";
        }
        out << ",\n";

        // ── ORACLE — vertical-only per-cell breakdown (≥ 75 % of top cell) ──
        // No progression signal; the values the scoring oracle handed to the
        // competition pipeline. Labeled ORACLE: these are pre-competition.
        const double oracleThreshold = diag.oracleCells.empty()
                                     ? 0.0
                                     : diag.oracleCells.front().verticalScore * 0.75;
        out << "      \"oracle_top\": [\n";
        bool firstOracle = true;
        for (const auto& c : diag.oracleCells) {
            if (c.verticalScore < oracleThreshold) { break; }
            if (!firstOracle) { out << ",\n"; }
            firstOracle = false;
            out << "        {"
                << "\"bass_pc\": " << c.bassPc << ", "
                << "\"root_pc\": " << c.rootPc << ", "
                << "\"root_name\": \"" << diagPcName(c.rootPc, keyFifths) << "\", "
                << "\"template_idx\": " << c.templateIdx << ", "
                << "\"template_name\": \"" << diagTemplateName(c.templateIdx) << "\", "
                << "\"quality\": \"" << qualityToString(c.quality) << "\", "
                << "\"vertical_score\": " << fmtDouble(c.verticalScore, 5) << ", "
                << "\"basis_indep\": " << fmtDouble(c.basisIndep, 5) << ", "
                << "\"basis_dep\": " << fmtDouble(c.basisDep, 5) << ", "
                << "\"complexity_factor\": " << fmtDouble(c.complexityFactor, 5) << ", "
                << "\"aug_factor\": " << fmtDouble(c.augFactor, 5) << ", "
                << "\"w_complete\": " << fmtDouble(c.wCompleteBonus, 5) << ", "
                << "\"applied_bass_bonus\": " << fmtDouble(c.appliedBassBonus, 5)
                << "}";
        }
        out << "\n      ],\n";

        // ── COMPETITION — winning bass group, progression signals applied ──
        // Scores are authoritative (the pipeline's rawCandidates); rcb shows the
        // Gate R outcome. Labeled COMPETITION: these are post-oracle.
        out << "      \"competition\": [\n";
        bool firstComp = true;
        for (const auto& c : diag.competition) {
            if (!firstComp) { out << ",\n"; }
            firstComp = false;
            out << "        {"
                << "\"bass_pc\": " << c.bassPc << ", "
                << "\"root_pc\": " << c.rootPc << ", "
                << "\"root_name\": \"" << diagPcName(c.rootPc, keyFifths) << "\", "
                << "\"template_idx\": " << c.templateIdx << ", "
                << "\"quality\": \"" << qualityToString(c.quality) << "\", "
                << "\"competition_score\": " << fmtDouble(c.competitionScore, 5) << ", "
                << "\"rcb\": " << fmtDouble(c.rootContinuityBonus, 5) << ", "
                << "\"rcb_raw\": " << fmtDouble(c.rootContinuityBonusRaw, 5) << ", "
                << "\"rcb_withheld_by_gate_r\": "
                << (c.rootContinuityWithheldByGateR ? "true" : "false") << ", "
                << "\"resolution\": " << fmtDouble(c.resolutionBonus, 5) << ", "
                << "\"inversion_ctx\": " << fmtDouble(c.inversionContextBonus, 5) << ", "
                << "\"w_seq\": " << fmtDouble(c.wSeqBonus, 5) << ", "
                << "\"w_dim\": " << fmtDouble(c.wDimBonus, 5) << ", "
                << "\"step_in\": " << fmtDouble(c.stepInBonus, 5) << ", "
                << "\"step_out\": " << fmtDouble(c.stepOutBonus, 5)
                << "}";
        }
        out << "\n      ],\n";

        // ── POST-GATES — which stage moved the winner ───────────────────
        out << "      \"post_gates\": {";
        if (diag.postGates.hasCompetitionWinner) {
            const auto& pg = diag.postGates;
            out << "\"competition_winner\": {"
                << "\"root_pc\": " << pg.competitionWinnerRootPc << ", "
                << "\"bass_pc\": " << pg.competitionWinnerBassPc << ", "
                << "\"quality\": \"" << qualityToString(pg.competitionWinnerQuality) << "\", "
                << "\"score\": " << fmtDouble(pg.competitionWinnerScore, 5) << "}, "
                << "\"iter8691_changed_winner\": "
                << (pg.iter8691ChangedWinner ? "true" : "false") << ", "
                << "\"gates_changed_winner\": "
                << (pg.gatesChangedWinner ? "true" : "false");
        } else {
            out << "\"competition_winner\": null";
        }
        out << "},\n";

        // ── Extension flags of the winning result ───────────────────────
        out << "      \"extension_flags\": {\n";
        if (region->hasAnalyzedChord) {
            const uint32_t ext = region->chord.identity.extensions;
            out << "        \"hasMinorSeventh\": "      << (analysis::hasExtension(ext, analysis::Extension::MinorSeventh)      ? "true" : "false") << ",\n";
            out << "        \"hasMajorSeventh\": "      << (analysis::hasExtension(ext, analysis::Extension::MajorSeventh)      ? "true" : "false") << ",\n";
            out << "        \"hasDimSeventh\": "        << (analysis::hasExtension(ext, analysis::Extension::DiminishedSeventh) ? "true" : "false") << ",\n";
            out << "        \"hasAddedSixth\": "        << (analysis::hasExtension(ext, analysis::Extension::AddedSixth)        ? "true" : "false") << ",\n";
            out << "        \"hasNaturalNinth\": "      << (analysis::hasExtension(ext, analysis::Extension::NaturalNinth)      ? "true" : "false") << ",\n";
            out << "        \"hasFlatNinth\": "         << (analysis::hasExtension(ext, analysis::Extension::FlatNinth)         ? "true" : "false") << ",\n";
            out << "        \"hasSharpNinth\": "        << (analysis::hasExtension(ext, analysis::Extension::SharpNinth)        ? "true" : "false") << ",\n";
            out << "        \"hasNaturalEleventh\": "   << (analysis::hasExtension(ext, analysis::Extension::NaturalEleventh)   ? "true" : "false") << ",\n";
            out << "        \"hasSharpEleventh\": "     << (analysis::hasExtension(ext, analysis::Extension::SharpEleventh)     ? "true" : "false") << ",\n";
            out << "        \"hasNaturalThirteenth\": " << (analysis::hasExtension(ext, analysis::Extension::NaturalThirteenth) ? "true" : "false") << ",\n";
            out << "        \"hasFlatThirteenth\": "    << (analysis::hasExtension(ext, analysis::Extension::FlatThirteenth)    ? "true" : "false") << ",\n";
            out << "        \"hasSharpThirteenth\": "   << (analysis::hasExtension(ext, analysis::Extension::SharpThirteenth)   ? "true" : "false") << ",\n";
            out << "        \"hasFlatFifth\": "         << (analysis::hasExtension(ext, analysis::Extension::FlatFifth)         ? "true" : "false") << ",\n";
            out << "        \"hasSharpFifth\": "        << (analysis::hasExtension(ext, analysis::Extension::SharpFifth)        ? "true" : "false") << ",\n";
            out << "        \"omitsThird\": "           << (analysis::hasExtension(ext, analysis::Extension::OmitsThird)        ? "true" : "false") << ",\n";
            out << "        \"isSixNine\": "            << (analysis::hasExtension(ext, analysis::Extension::SixNine)           ? "true" : "false") << "\n";
        } else {
            out << "        \"error\": \"no analyzed chord\"\n";
        }
        out << "      }\n";
        out << "    }";
    }

    out << "\n  ]\n";
    out << "}\n";
}

// ══════════════════════════════════════════════════════════════════════════
// Entry point
// ══════════════════════════════════════════════════════════════════════════

static void printHelp(const std::string& prog)
{
    std::cerr
        << "Usage:\n"
        << "  " << prog << " <input.[xml|musicxml|mxl|mscz|mscx]> [output.json]"
        << " [--preset " << validPresetNames("|") << "]"
        << " [--legacy-analysis]"
        << " [--dump-regions batch|notation|notation-premerge]"
                           " [--section-level]"
                           " [--validate-slices]"
                           " [--decode-keymode]"
                           " [--decode-chords]"
                           " [--ignore-declared-mode]"
                           " [--diagnose-measures N[,N...]]"
                           " [--dump-key-candidates TICK[,TICK...]]"
                           " [--dump-cadence-anchor]"
                           " [--dump-modulation]"
                           " [--dump-tonicization]\n"
        << "\n"
        << "  Loads a score, runs the joint analysis (the one MuseScore uses) and writes JSON\n"
        << "  to output.json, or to stdout if no output file given. The old analysis\n"
        << "  (ChordAnalyzer + KeyModeAnalyzer) runs only with --legacy-analysis.\n"
        << "\n"
        << "  --preset  Apply a named mode prior preset (default: Standard).\n"
        << "            Run the same corpus under different presets and diff the\n"
        << "            results to identify mode-inference improvements.\n"
        << "            'Default' is not a tuning preset: it reproduces the live\n"
        << "            product's out-of-box config (app mode-prior settings defaults\n"
        << "            + untouched chord prefs) for measurement (Stage 2.4 V4).\n"
        << "            The joint analysis reads no preset: its output carries the name only.\n"
        << "  --legacy-analysis\n"
        << "            Run the old analysis (the default until fix plan run 12) instead of the\n"
        << "            joint one. Every option that only the old analysis reads is an error\n"
        << "            without it: --dump-regions, --section-level, --diagnose-measures,\n"
        << "            --dump-key-candidates, --dump-cadence-anchor, --dump-modulation,\n"
        << "            --dump-joint-key, --joint-key-wiring, --dump-tonicization, --dump-l5,\n"
        << "            --dump-region-keymargin, --dump-fanout, --decode-keymode, --decode-chords,\n"
        << "            --reachback-ab, --dump-fullspine and its --fullspine-* options, --dump-l6,\n"
        << "            --dump-progressions, --dump-joint-probe, --joint-probe-key-menu,\n"
        << "            --param-override, --dump-param-defaults, --ignore-declared-mode and the\n"
        << "            --chord-*, --seq-* and --key-* overrides. In the descriptions of those\n"
        << "            options, 'the standard regions JSON' and 'production' mean the old\n"
        << "            analysis. An error with --joint-inference or --span-study.\n"
        << "  --param-override <file>\n"
        << "            Stage-5 fitter (design D-6): override scoring-constant values by\n"
        << "            name from a line-based file ('name value' per line, '#' comments).\n"
        << "            Reaches the file-level scoring constants (G1/G6/G7) and the\n"
        << "            ChordAnalyzerPreferences fields (G2-G5). A line\n"
        << "            'disable_rule <Name>' disables one docs/scoring_model.md §6\n"
        << "            post-scoring rule (measurement-only, Phase 2.2). Byte-identical\n"
        << "            when absent; strict (an unknown name or malformed line aborts).\n"
        << "            Four further names move θ, the override bar baseBar + confidenceScale*c\n"
        << "            of --dump-fullspine's two dormant override frames, and act on that dump\n"
        << "            only: fineGrainOverrideBaseBar, fineGrainOverrideConfidenceScale (the\n"
        << "            §5.5 fine-grain override, frame F-B) and modulationOverrideBaseBar,\n"
        << "            modulationOverrideConfidenceScale (the §5.4 modulation recompute,\n"
        << "            frame F-A). Each defaults to the engine's own default.\n"
        << "  --dump-param-defaults [output.json]\n"
        << "            (read-only) Write every registered global and every\n"
        << "            ChordAnalyzerPreferences field the --param-override grammar names, as\n"
        << "            delivered to the analysis for --preset (after the per-carrier writes\n"
        << "            and any --param-override), with 17 significant digits; then exit,\n"
        << "            before any score is loaded. The one path, if given, is the output\n"
        << "            file (stdout otherwise). Combined with another output option: an\n"
        << "            error. Default OFF.\n"
        << "  --dump-regions <mode>\n"
        << "            Select which analysis path to serialize. 'batch' writes the\n"
        << "            tool's current batch path, 'notation' writes the notation\n"
        << "            bridge result, 'notation-premerge' writes the notation\n"
        << "            bridge regions before same-chord merge/absorption. The tool\n"
        << "            registers no composing configuration, so the bridge runs on its\n"
        << "            fallbacks (the KeyModeAnalyzerPreferences default mode priors,\n"
        << "            which differ from the app's registered defaults, and its own\n"
        << "            onset threshold), not the app's settings; --preset does not\n"
        << "            reach the notation modes.\n"
        << "  --section-level\n"
        << "            (Stage 2.2 prototype) Run the user-facing section pipeline\n"
        << "            (analyzeSection: measure layout, gap-tone insertion, key/mode\n"
        << "            stabilization, sparse-quality refinement) on top of the batch\n"
        << "            region stream. Default OFF. Read by the standard output with\n"
        << "            --dump-regions batch, and by --dump-fullspine's timed legacy pass\n"
        << "            (it changes that dump's wallTimeLegacyMs only); no other path.\n"
        << "  --validate-slices\n"
        << "            (Layer-2 diagnostic) Build the layer-1 note model, run the REAL\n"
        << "            changePointSlices, and check the slice invariants (boundary-set\n"
        << "            match, covering/no-gaps, positive width, constant sonority, tie\n"
        << "            spans, determinism) against an INDEPENDENT oracle recomputed from\n"
        << "            the note model. Emits one per-stem JSON object and RETURNS before\n"
        << "            any analysis runs (the analysis pipeline is never invoked, so its\n"
        << "            output is unchanged). Exit 0 if all invariants held, 2 if any\n"
        << "            failed, 1 if the output file cannot be written. Default OFF.\n"
        << "  --joint-decode-corpus <artifact-dir>\n"
        << "            (OI-180 dual-path diagnostic) Run the DORMANT joint estimator\n"
        << "            (src/composing/analysis/joint) over the committed note events under\n"
        << "            <artifact-dir> at both weight arms and check its decode against the\n"
        << "            Python probe reference (decode_parity_ref.json): segments exactly,\n"
        << "            total score to 1e-6. Writes <artifact-dir>/joint_decode_parity.json.\n"
        << "            Self-driving (needs no input score) and RETURNS before any analysis,\n"
        << "            so production output is unchanged. Default OFF.\n"
        << "  --joint-adapter-facts <artifact-dir>\n"
        << "            (OI-180 dual-path Task C) Load every covered corpus score under\n"
        << "            <artifact-dir>/../corpus, build the joint inputs through the FACT\n"
        << "            ADAPTER (composing/analysis/joint/jointfactadapter — the L1 published\n"
        << "            notatedNotes() surface + structural facts), and dump the extracted\n"
        << "            facts to <artifact-dir>/adapter_facts.json for the two-readers-agree\n"
        << "            INPUT PARITY vs note_events.json (gen_input_parity.py). Default OFF.\n"
        << "  --joint-decode-from-adapter <artifact-dir>\n"
        << "            (OI-180 dual-path Task C) As above, but decode each piece from the\n"
        << "            adapter's OWN Piece (not note_events.json) at both weight arms and\n"
        << "            check segment-exactly vs decode_parity_ref.json (the END-TO-END parity).\n"
        << "            Writes <artifact-dir>/joint_endtoend_parity.json. Default OFF.\n"
        << "  --joint-inference <artifact-dir>\n"
        << "            (OI-178 ADOPTION, user-ratified 2026-07-26) The joint analysis, which is\n"
        << "            also what runs without this option: accepted, and it changes nothing. The\n"
        << "            tables and weights are compiled in; <artifact-dir> is not read.\n"
        << "            Exit 0 on a non-empty analysis; 1 on an error (nothing written, or\n"
        << "            an output file that could not be written whole);\n"
        << "            3 on an EMPTY analysis (the fact adapter failed, the decode is not\n"
        << "            complete, or no region was written): the output is still written,\n"
        << "            with an empty region list, and stderr carries one line\n"
        << "            'joint-inference: EMPTY ANALYSIS for <stem>: <reason>'.\n"
        << "  --joint-posterior-slice <artifact-dir>\n"
        << "            (Task 3) Compute the posterior slice (notation output-surface\n"
        << "            contract §3.3 group (i)) per committed segment via\n"
        << "            joint::computePosteriorSlice, and verify it BIT-IDENTICALLY against\n"
        << "            the Python reference <artifact-dir>/posterior_slice_ref.json (every\n"
        << "            piece, segment, candidate, both axes). Self-driving; returns before\n"
        << "            any analysis (production output byte-identical). Default OFF.\n"
        << "  --joint-spelling-parity <artifact-dir>\n"
        << "            (OI-197) Dump the C++ root/bass tonal-spelling derivation (notation\n"
        << "            output-surface contract §3.2/§5.2) per committed segment to\n"
        << "            <artifact-dir>/joint_spelling_parity_cpp.json, for the lof-EXACT\n"
        << "            C++<->Python parity check (gen_spelling_establishment.py --cpp-parity).\n"
        << "            Self-driving; returns before any analysis (byte-identical). Default OFF.\n"
        << "  --update-reference\n"
        << "            (OI-391) The five joint drivers above (--joint-decode-corpus,\n"
        << "            --joint-adapter-facts, --joint-decode-from-adapter,\n"
        << "            --joint-posterior-slice, --joint-spelling-parity) REFUSE, before any\n"
        << "            work, to overwrite their result file in <artifact-dir> when it exists\n"
        << "            (those files are tracked); this option lets them overwrite it. What\n"
        << "            they write carries head_at_run and tree_clean_at_run (the repository\n"
        << "            state of <artifact-dir> at run time; NOT the build's commit).\n"
        << "  --decode-keymode\n"
        << "            (Layer-3 diagnostic) Build the layer-1 note model, run the REAL\n"
        << "            layer-2 slicer, run the isolated layer-3 key/mode SEQUENCE decoder\n"
        << "            (keymodesequence) over the slices, and emit its chosen key/mode per\n"
        << "            slice in the same region shape the held-out GT harness reads. The\n"
        << "            decoder is NOT wired into the live analyzer; this RETURNS before any\n"
        << "            analysis runs, so production output is unchanged. Default OFF.\n"
        << "  --seq-change-base N | --seq-relative-extra N | --seq-per-fifth N |\n"
        << "  --seq-window-beats N | --seq-uncertain N | --seq-topk N | --seq-max-alts N\n"
        << "            (Layer-3 BOUNDED SWEEP) Override the decoder-private\n"
        << "            KeyModeSequencePreferences for the --decode-keymode path only\n"
        << "            (read nowhere else; production stays byte-identical). Default =\n"
        << "            the committed decoder defaults.\n"
        << "  --key-in-neither N | --key-in-keysig-only N | --key-in-candidate-only N |\n"
        << "  --key-in-both N | --key-leading-tone N\n"
        << "            (Layer-3 BOUNDED SWEEP) Override the KeyModeAnalyzer scale-membership\n"
        << "            emission weights (scaleScoreInNeither / InKeySigOnly / InCandidateOnly\n"
        << "            / InBoth, and leadingToneWeight) for the --decode-keymode path only:\n"
        << "            they are applied to a COPY of the key prefs inside that block, so the\n"
        << "            prefs production analysis uses are untouched and the corpus stays\n"
        << "            byte-identical. Measures the §3 A-intersect-stable emission reweight.\n"
        << "            Default = the preset value.\n"
        << "  --reachback-ab\n"
        << "            (Layer-3 A/B, read-only DIAGNOSTIC — returns before analyzeScore) Run\n"
        << "            the SHARED region analyzer over a set of interior single-measure range\n"
        << "            selections TWICE — reach-back OFF (production) and ON (the gated\n"
        << "            capability) — and report, per range, whether the emitted analysis\n"
        << "            differs, plus the wall-time of each. Never reaches the corpus path, so\n"
        << "            production is byte-identical. Activating reach-back on the live\n"
        << "            range-query path is a SEPARATE ratification; this only measures it.\n"
        << "            Default OFF.\n"
        << "  --decode-chords\n"
        << "            (Layer-4 diagnostic) Build the layer-1 note model, run the REAL\n"
        << "            layer-2 slicer, run the isolated layer-4 per-slice CHORD decoder\n"
        << "            (chordslicedecoder) over the slices, and emit its chosen chord\n"
        << "            (root + quality + inversion + confidence + uncertain), the focal-\n"
        << "            slice sounding pitch classes, and the per-note chord-tone / non-\n"
        << "            chord-tone MEMBERSHIP split (Increment B). NOT wired into the live\n"
        << "            analyzer; this RETURNS before any analysis runs, so production\n"
        << "            output is unchanged. Default OFF.\n"
        << "  --chord-context-slices N | --chord-topk N | --chord-uncertain-margin N |\n"
        << "  --chord-min-pcs N | --chord-max-context-slices N | --chord-min-harmony-pcs N |\n"
        << "  --chord-memb-salience N | --chord-memb-penalty N | --chord-memb-ref-dur N |\n"
        << "  --chord-stepwise-tol N | --chord-no-membership | --chord-no-two-pass\n"
        << "            (Layer-4 sweep) Override the decoder-private\n"
        << "            ChordSliceDecoderPreferences. Read by --decode-chords, --dump-fullspine\n"
        << "            and --dump-joint-probe (their layer-4 decodes), and by no other path:\n"
        << "            the standard output and --joint-inference never read them. Default =\n"
        << "            the committed decoder defaults.\n"
        << "  --ignore-declared-mode\n"
        << "            (Stage 4b-i measurement floor) Force the key resolver to drop\n"
        << "            the score's declared key-signature mode (declaredMode = nullopt),\n"
        << "            so key inference is purely note-based: no declared-mode hint, no\n"
        << "            partial-signature correction, note-based opening. Default OFF =\n"
        << "            byte-identical to mode-present. The 'no-crutch floor' condition.\n"
        << "  --diagnose-measures N[,N,...]\n"
        << "            Per-measure diagnostic mode. For each listed measure number,\n"
        << "            emits a JSON block with collected notes, per-PC weights, and\n"
        << "            the full root × template scoring breakdown. A number that more\n"
        << "            than one measure bears (a pickup and the first full measure, a\n"
        << "            numbering offset, a section restarting at 1) gives one block per\n"
        << "            measure, in score order, each with \"occurrence\" and\n"
        << "            \"occurrences\". Output replaces the standard regions JSON.\n"
        << "            Example: --diagnose-measures 1,2,3,5,7\n"
        << "  --dump-key-candidates TICK[,TICK,...]\n"
        << "            (Stage-4 emission instrument, read-only) For each region whose\n"
        << "            [startTick,endTick) contains a listed tick, emits the per-region\n"
        << "            key-resolution trace and the full per-candidate emission score\n"
        << "            breakdown (the six KeyModeAnalyzer terms + declared penalty +\n"
        << "            disambiguation). Production analysis is byte-identical; the dump\n"
        << "            only serializes scores already computed. A listed tick that no\n"
        << "            region contains gets a stub entry (\"tick\", \"error\"). Output\n"
        << "            replaces the standard regions JSON.\n"
        << "            Example: --dump-key-candidates 0,4800,9600\n"
        << "  --dump-cadence-anchor\n"
        << "            (Stage 4c-i, read-only) Append a top-level \"cadenceAnchor\" key\n"
        << "            to the standard regions JSON: the key-agnostic authentic-cadence\n"
        << "            detector's global (tonicPc, mode, confidence) anchor plus the\n"
        << "            detected cadences. The detector reads only chord root/quality +\n"
        << "            pitch content (never the resolved key). The dump feeds nothing;\n"
        << "            the detector itself feeds the region key under --joint-key-wiring\n"
        << "            (through decideJointKey). Production analysis is byte-identical.\n"
        << "            Default OFF.\n"
        << "  --dump-tonicization\n"
        << "            (Stage 6-tonic-i, read-only) Append a top-level \"tonicizations\"\n"
        << "            array to the standard regions JSON: per region, the candidate\n"
        << "            secondary-dominant / applied-leading-tone label (V/x, V7/x,\n"
        << "            viio/x, viiø7/x) or none. The labeler consumes the resolved key\n"
        << "            but only PRODUCES a label — it NEVER feeds scoring or the emitted\n"
        << "            Roman numeral; production analysis is byte-identical. Default OFF.\n"
        << "  --dump-l5\n"
        << "            (Phase 5c Step M, read-only) Append a top-level \"l5\" array to the\n"
        << "            standard regions JSON: per region, the dormant Layer-5 (FUNCTION)\n"
        << "            would-be Roman numeral (classifyRelationalLabel, carried through the\n"
        << "            §7 assembleFunctionOutput) + role + open mark, plus the unguarded\n"
        << "            inline formatRomanNumeral baseline (the §5.6 applied-divergence\n"
        << "            comparator). The dormant L5 NEVER feeds production; the committed\n"
        << "            root is unchanged (L5 is additive over L4). Byte-identical. Default OFF.\n"
        << "  --dump-fullspine\n"
        << "            (E0, read-only DIAGNOSTIC — returns before analyzeScore) Chain the\n"
        << "            complete dormant spine L1→L2→L3(live key)→L4-decoder→L5 (all six\n"
        << "            function units incl. the §5.5 case-4 fine-grain override live on the\n"
        << "            decoder substrate) and write a per-stem JSON side file: the standard\n"
        << "            regions[] shape (graded by compare_rn/compare_analyses) enriched with\n"
        << "            the per-slice L4 decision/confidence/open-question + L5 role/open-mark/\n"
        << "            confidence + per-region cadences/modulations + wall-time. Base RNs are\n"
        << "            TRIAD-LEVEL (the L4→L5 carry drops the seventh/extensions — faithful,\n"
        << "            not synthesized). NO production consumer; byte-identical. Default OFF.\n"
        << "            (Additive C1 fields: phraseTextureTicks/phraseTextureStrength — the\n"
        << "            L1.5 graded texture profile at every candidate tick, for reliability.)\n"
        << "            Also emits pitchClassSet per region (the a8 class-(a)/(b) split input).\n"
        << "  --fullspine-no-override\n"
        << "            (EG-2 G3, read-only DIAGNOSTIC — only with --dump-fullspine) Run the\n"
        << "            full spine with the §5.5 case-4 fine-grain override DISABLED (the probe\n"
        << "            arm): raises the override bar impassably (FunctionResolverParams.override.\n"
        << "            baseBar) so attemptFineGrainOverride never fires — Phase-1 abstain\n"
        << "            resolution untouched. Default OFF (override live, as-built). No production\n"
        << "            reach (fullspine returns before analyzeScore).\n"
        << "  --fullspine-fire-trace\n"
        << "            (read-only DIAGNOSTIC — only with --dump-fullspine; an error without it)\n"
        << "            Add to the fullspine dump: per region the reading without any fine-grain\n"
        << "            fire (l5NoOverrideRootPitchClass, l5NoOverrideQuality, l5NoOverrideOpenMark;\n"
        << "            a second resolver pass with the override bar impassable), whether a fire\n"
        << "            re-resolved the slice (l5ReresolvedAfterFire: an abstained slice after a\n"
        << "            fire) and changed its reading (l5ChangedByFire), and on a committed slice\n"
        << "            the override bar (l5OverrideBar); per modulation the §5.4 override decision\n"
        << "            (overrideTested, overrideFired, overrideContradiction,\n"
        << "            overrideIncumbentConfidence, overrideBar, overrideSlicesReread); and the\n"
        << "            counts reresolvedAfterFireUnits and changedByFireUnits. Default OFF (the\n"
        << "            fullspine dump unchanged).\n"
        << "  --dump-manifest\n"
        << "            (read-only) Open the dump with a \"dumpManifest\" object: the dump flag,\n"
        << "            the preset, the dump's analysisPath, the fine-grain override live or\n"
        << "            disabled (--dump-fullspine; null elsewhere), whether --joint-inference was\n"
        << "            also passed, the --param-override file and its sha256, the binary's path,\n"
        << "            size and modification time, and the arguments. Only with one of\n"
        << "            --dump-param-defaults, --dump-vl, --dump-fullspine (incl. --dump-l6,\n"
        << "            --dump-progressions), --dump-region-keymargin, --dump-fanout,\n"
        << "            --dump-joint-probe; an error otherwise. Default OFF (dumps unchanged).\n"
        << "  --dump-region-keymargin\n"
        << "            (C1 reliability, read-only DIAGNOSTIC — returns before the standard\n"
        << "            writeJson) Run the BATCH region path and emit, per region, the two\n"
        << "            Layer-3 boundary confidences: keySeqMargin (the sequence margin, the\n"
        << "            contract §3 L3 boundary confidence) + keySigmoid (the emission sigmoid,\n"
        << "            == the standard .ours.json region keyConfidence). Standard corpus\n"
        << "            byte-identical by construction (returns early). Default OFF.\n"
        << "  --dump-fanout\n"
        << "            (Engage arc #8, read-only DIAGNOSTIC — returns before the standard\n"
        << "            writeJson) Run the BATCH region path and emit, per region, the TRUE\n"
        << "            untruncated above-threshold competition fan-out (fanoutTotal,\n"
        << "            fanoutAboveThreshold, distinctRootsTotal, distinctRootsAbove) captured\n"
        << "            from the production gateCtx BEFORE applyHarmonicFunction's cap-of-3.\n"
        << "            Standard corpus byte-identical by construction (returns early). Default OFF.\n"
        << "  --dump-joint-probe\n"
        << "            (Engage arc #12, read-only DIAGNOSTIC — returns before the standard\n"
        << "            writeJson) Run the BATCH region path AND re-decode the chord under each\n"
        << "            carried key alternative (keyModeResult ∪ keyAlternatives) via the pure\n"
        << "            ChordSliceDecoder. Emits, per region, the standard .ours.json schema\n"
        << "            (for DCML tick alignment) PLUS a 'probe' object: the argmax-key + per-\n"
        << "            alternative-key re-decoded region roots, the D-L3a keySeqMargin, the\n"
        << "            pedal flags, and the argmax carry roots. Measures whether re-deciding the\n"
        << "            chord under alternative keys improves root-correctness (the joint-step\n"
        << "            go/no-go). Standard corpus byte-identical by construction. Default OFF.\n"
        << "  --joint-probe-key-menu\n"
        << "            (read-only DIAGNOSTIC — only with --dump-joint-probe; an error without it)\n"
        << "            Append \"jointKeyMenu\": the JOINT arm's key menu, from the notation record\n"
        << "            of the one producer (the decode --joint-inference renders): per joint\n"
        << "            segment its ticks, its committed key, and the §3.3 group (i) key axis in\n"
        << "            full (every scoreable key's label and score; 'committed' indexes the\n"
        << "            committed key). The probe's regions and carried keys stay the legacy\n"
        << "            region path's. Default OFF (the joint-probe dump unchanged).\n"
        << "  --span-study <request.json>\n"
        << "            (fix plan run 8, read-only MEASURING INSTRUMENT of the bounded-context\n"
        << "            span study) Call as: <score> <out.jsonl> --span-study <request.json>.\n"
        << "            Builds the joint fact adapter's Piece once and decodes spans of it, each a\n"
        << "            sub-Piece cut as probe_decoder.sub_piece cuts one, with the producer's own\n"
        << "            calls. The request's \"mode\": \"growth\" (each selection {lo, hi, steps}\n"
        << "            of event measures, decoded alone, then widened by k*step measures each side\n"
        << "            until its in-selection reading is equal at three consecutive non-empty steps\n"
        << "            or the span is the whole score; the whole score is decoded once as the\n"
        << "            reference), \"fixed-window\" (gen_window_study.py's windows, \"spans\" in\n"
        << "            measures, at every downbeat), \"facts\" (each span's prepared per-event facts,\n"
        << "            no decode), \"measures\" (the measure table, no decode) or \"product\" (the\n"
        << "            product's own loop on each selection {lo, hi} or {startTick, endTick} under\n"
        << "            each of \"settings\" {stopTest, stepBars or stepSoundingSetChanges, emptyStep,\n"
        << "            limitBars}, with how each growth ended and its cut-off mark; it reads the\n"
        << "            passages only). Optional caps\n"
        << "            \"capSelectionS\" (900) and \"capScoreS\" (3600; hard: the output is marked\n"
        << "            and the run exits 4). Writes JSON Lines; every timing field ends in \"Ms\".\n"
        << "            Exit 5 if a span's decode differs from produceNotationRecord's. Reads no\n"
        << "            preset value. Combined with another output option: an error. Default OFF.\n"
        << "  --dump-l6\n"
        << "            (L6, read-only DIAGNOSTIC) Run --dump-fullspine AND append an additive\n"
        << "            \"l6\" object: the dormant Layer-6 grouping structure assembled from the\n"
        << "            spine's L1.5 boundaries + L5 cadences + per-slice local-key track —\n"
        << "            punctuation-spans, key-areas, cadence-to-span alignment (§5.1–§5.5). NO\n"
        << "            production consumer; fullspine output byte-identical without it. Default OFF.\n"
        << "  --dump-progressions\n"
        << "            (recognition consumer, read-only DIAGNOSTIC) Run --dump-fullspine AND\n"
        << "            append an additive \"progressions\" object: the dormant progression-\n"
        << "            recognition output over the spine's committed progression — the\n"
        << "            progression-schema-spans (§4.4), harmonic sequences (§4.6), the §4.5\n"
        << "            idiom-mixture weights, and the §4.3 evidence-contribution counts. NO\n"
        << "            production consumer; fullspine output byte-identical without it. Default OFF.\n"
        << "  --dump-vl\n"
        << "            (axis 2 / voice leading, read-only DIAGNOSTIC) Build the dormant VL-A\n"
        << "            voice-linear view, the VL-B motion & interval profiles (+ the per-sample\n"
        << "            motion-event series), and the VL-C texture classification, and write a\n"
        << "            per-stem JSON side file (returns before analyzeScore). The reducedLines\n"
        << "            block is the study-parity input (tools/compare_vl_parity.py). NO\n"
        << "            production consumer; production output byte-identical. Default OFF.\n"
        << "  --dump-modulation\n"
        << "            (Stage 4d-i, read-only) Append a top-level \"modulation\" key to\n"
        << "            the standard regions JSON: the key-agnostic local-modulation\n"
        << "            detector's committed candidate local-key spans (each established\n"
        << "            by a sustained consistent run AND confirmed by a V->I cadence) plus\n"
        << "            the key-agnostic global anchor. The detector reads only chord\n"
        << "            root/quality + pitch content + the per-cadence list (NEVER the\n"
        << "            resolved key/KeyArea). The dump feeds nothing; the detector itself\n"
        << "            feeds the region key under --joint-key-wiring (through\n"
        << "            decideJointKey). Production analysis is byte-identical. Default OFF.\n"
        << "  --dump-joint-key\n"
        << "            (J-key-i, read-only) Append a top-level \"jointKey\" object to the\n"
        << "            standard regions JSON: the scoped constrained-joint KEY decision\n"
        << "            per region, in BOTH configs (soft-only and soft+scoped-joint), plus\n"
        << "            the structural flags (hard-pinned / chord-pinned / coupled). The\n"
        << "            producer integrates only key-agnostic + local-candidate evidence\n"
        << "            (the production resolved key is an ECHOED reference, never read).\n"
        << "            The dump feeds nothing; the decision itself feeds the region key\n"
        << "            under --joint-key-wiring (below). Production analysis is\n"
        << "            byte-identical. Default OFF.\n"
        << "  --joint-key-wiring\n"
        << "            (J-key-iii, INTENTIONAL behavior change) WIRE the scoped\n"
        << "            constrained-joint KEY decision into production: analyzeRegions\n"
        << "            overrides each region's resolved key with decideJointKey's SOFT\n"
        << "            decision and re-emits the chord under it (key-changed regions).\n"
        << "            Off ⇒ byte-identical baseline. Default OFF (HELD until ratified).\n"
        << "\n"
        << "  Returns 0 on success, non-zero on failure.\n";
}

// ══════════════════════════════════════════════════════════════════════════
// Layer 2 — corpus property-validation of the REAL slicer (--validate-slices)
//
// DIAGNOSTIC ONLY. This path does NOT invoke or alter the analysis pipeline:
// main() returns immediately after this runs, so analyzeScore / analyzeRegions
// are never reached. It builds the layer-1 note model, runs the REAL C++
// changePointSlices, and checks the §2 invariants against an INDEPENDENT oracle
// recomputed from model.notes() — NOT the slicer's own internal boundary vector.
// Emits one JSON object (the per-stem result); a Python driver iterates the 353
// canonical stems and aggregates. Off by default ⇒ analysis output unchanged.
// ══════════════════════════════════════════════════════════════════════════

namespace {

using mu::composing::analysis::notemodel::NoteEvent;
using mu::composing::analysis::notemodel::NoteModel;
using mu::composing::analysis::slicing::Slice;

// A single invariant violation (the §2 stop condition payload).
struct SliceViolation {
    std::string invariant;   ///< which §2 check failed (e.g. "boundary-set-match")
    std::string detail;      ///< human-readable description
    long long   tickA = 0;   ///< the offending tick (or slice start)
    long long   tickB = 0;   ///< second tick where a pair/span is involved
};

// Run the §2 invariant suite + §3 stats for one score. Returns the per-stem
// JSON object as a string. `ok` is set false iff any invariant failed.
static std::string runSliceValidation(const Score* score, const std::string& stem, bool& ok)
{
    ok = true;
    std::vector<SliceViolation> violations;

    // ── Build the layer-1 note model (the slicer's only input). ─────────────
    const NoteModel model = NoteModel::build(score);

    // ── INDEPENDENT ORACLE: recompute the expected boundary set from
    //    model.notes(), applying the SAME eligibility predicate the slicer reads
    //    (plays && visible && staffEligible). This is built here in the harness —
    //    it does NOT touch the slicer's internal boundary vector. ──────────────
    std::set<int> bexp;                       // expected boundary ticks
    std::set<int> eligibleOnsets;
    std::set<int> eligibleReleases;
    std::vector<const NoteEvent*> eligible;   // eligible notes, for the overlap recompute
    eligible.reserve(model.notes().size());
    for (const NoteEvent& e : model.notes()) {
        if (!(e.plays && e.visible && e.staffEligible)) {
            continue;
        }
        eligible.push_back(&e);
        bexp.insert(e.onset);
        bexp.insert(e.release);
        eligibleOnsets.insert(e.onset);
        eligibleReleases.insert(e.release);
    }

    // ── Run the REAL slicer (timed for the §3 performance stat — only the
    //    slicer call, not the checks). Call twice for determinism (#6). ────────
    const auto t0 = std::chrono::steady_clock::now();
    const std::vector<Slice> slices = mu::composing::analysis::slicing::changePointSlices(model);
    const auto t1 = std::chrono::steady_clock::now();
    const std::vector<Slice> slices2 = mu::composing::analysis::slicing::changePointSlices(model);
    const double sliceMs =
        std::chrono::duration_cast<std::chrono::duration<double, std::milli>>(t1 - t0).count();

    // Every check below records EVERY violating moment it finds, not only its first:
    // M-S22 (b) publishes the number of violations and each violating moment named
    // (audit F-7.4-1). The per-check counts and the B-statement each check answers are
    // emitted with them (the "checks" list below).

    // #6 — determinism: identical output across two calls. ────────────────────
    bool deterministic = (slices.size() == slices2.size());
    if (deterministic) {
        for (std::size_t i = 0; i < slices.size(); ++i) {
            if (slices[i].start != slices2[i].start || slices[i].end != slices2[i].end) {
                deterministic = false;
                violations.push_back({ "determinism",
                    "two changePointSlices calls disagree at index " + std::to_string(i),
                    slices[i].start, slices2[i].start });
            }
        }
    } else {
        violations.push_back({ "determinism",
            "two changePointSlices calls returned different slice counts",
            static_cast<long long>(slices.size()),
            static_cast<long long>(slices2.size()) });
    }

    // ── Empty-domain case: < 2 distinct boundaries ⇒ expect an empty slice
    //    list. (No eligible notes, or a single zero-width boundary.) ───────────
    if (bexp.size() < 2) {
        if (!slices.empty()) {
            violations.push_back({ "empty-domain",
                "expected empty slice list (< 2 distinct eligible boundaries) but got "
                + std::to_string(slices.size()) + " slices",
                static_cast<long long>(bexp.size()),
                static_cast<long long>(slices.size()) });
        }
    } else {
        // #1 — boundary-set match: the set of all slice start/end ticks equals
        //      the independent oracle's boundary set (completeness + no-spurious
        //      + no-missed, in one equality). ────────────────────────────────
        std::set<int> sliceBoundaries;
        for (const Slice& s : slices) {
            sliceBoundaries.insert(s.start);
            sliceBoundaries.insert(s.end);
        }
        if (sliceBoundaries != bexp) {
            // Report every divergence in each direction.
            for (int b : bexp) {
                if (!sliceBoundaries.count(b)) {
                    violations.push_back({ "boundary-set-match",
                        "expected boundary missing from slicer output", b, 0 });
                }
            }
            for (int b : sliceBoundaries) {
                if (!bexp.count(b)) {
                    violations.push_back({ "boundary-set-match",
                        "spurious boundary in slicer output (not in oracle)", b, 0 });
                }
            }
        }

        // #2 — covering, no gaps/overlaps; endpoints anchored to the domain. ──
        // An empty slice list over a domain of two or more boundaries is itself the
        // covering failure, recorded as such: front()/back() of an empty list would be
        // undefined behavior, not a recorded violation (audit H-7.4-3).
        if (slices.empty()) {
            violations.push_back({ "covering-empty",
                "no slice over a domain of " + std::to_string(bexp.size()) + " distinct eligible boundaries",
                *bexp.begin(), *bexp.rbegin() });
        } else {
            if (slices.front().start != *bexp.begin()) {
                violations.push_back({ "covering-front",
                    "first slice start != domain start", slices.front().start, *bexp.begin() });
            }
            if (slices.back().end != *bexp.rbegin()) {
                violations.push_back({ "covering-back",
                    "last slice end != domain end", slices.back().end, *bexp.rbegin() });
            }
        }
        for (std::size_t i = 0; i + 1 < slices.size(); ++i) {
            if (slices[i].end != slices[i + 1].start) {
                violations.push_back({ "covering-contiguous",
                    "gap/overlap between consecutive slices at index " + std::to_string(i),
                    slices[i].end, slices[i + 1].start });
            }
        }
    }

    // #3 — positive width: every emitted slice has start < end. ───────────────
    for (std::size_t i = 0; i < slices.size(); ++i) {
        if (!(slices[i].start < slices[i].end)) {
            violations.push_back({ "positive-width",
                "non-positive-width slice at index " + std::to_string(i),
                slices[i].start, slices[i].end });
        }
    }

    // #4 — constant tonal sonority (INDEPENDENT recompute): within each slice
    //      (s,e) no eligible note onset or release lies strictly inside. The
    //      eligible overlap set is therefore constant across the slice. ────────
    for (const Slice& sl : slices) {
        for (const NoteEvent* e : eligible) {
            if (sl.start < e->onset && e->onset < sl.end) {
                violations.push_back({ "constant-sonority",
                    "eligible onset strictly inside slice [" + std::to_string(sl.start)
                    + "," + std::to_string(sl.end) + ")", sl.start, e->onset });
            }
            if (sl.start < e->release && e->release < sl.end) {
                violations.push_back({ "constant-sonority",
                    "eligible release strictly inside slice [" + std::to_string(sl.start)
                    + "," + std::to_string(sl.end) + ")", sl.start, e->release });
            }
        }
    }

    // #5 — ties don't split (cross-layer spot check): every eligible note's
    //      tie-resolved endpoints appear as slicer boundaries, with onset<=release.
    //      Structurally subsumed by #1 if L1 is correct; asserted independently
    //      against the SLICER's output (the genuine tie verification is L1's unit
    //      tests — see report). ────────────────────────────────────────────────
    {
        std::set<int> sliceBoundaries;
        for (const Slice& s : slices) {
            sliceBoundaries.insert(s.start);
            sliceBoundaries.insert(s.end);
        }
        for (const NoteEvent* e : eligible) {
            if (e->onset > e->release) {
                violations.push_back({ "tie-span",
                    "eligible note onset > release (inverted span)", e->onset, e->release });
                continue;
            }
            // A zero-width eligible note contributes a single deduped tick that
            // opens no slice (a fact) — its endpoint need not be a slice boundary
            // when it is the lone boundary; only check when the domain is sliced.
            if (slices.empty()) {
                continue;
            }
            if (!sliceBoundaries.count(e->onset) || !sliceBoundaries.count(e->release)) {
                violations.push_back({ "tie-span",
                    "eligible note endpoint absent from slicer boundaries",
                    e->onset, e->release });
            }
        }
    }

    // ── §3 STATS (computed independently; not gating). ───────────────────────
    int measures = 0;
    for (const Measure* m = score->firstMeasure(); m; m = m->nextMeasure()) {
        ++measures;
    }

    // Non-empty slices = those with >=1 eligible note overlapping (the proxy's
    // notion of a slice; it excluded all-rest spans). Recomputed independently.
    long long nonEmpty = 0;
    long long emptySlices = 0;
    long long releaseOpenedNonEmpty = 0;
    // Release-only boundaries: interior ticks that are an eligible release and
    // NOT an eligible onset.
    long long releaseOnlyBoundaries = 0;
    const int domainStart = bexp.empty() ? 0 : *bexp.begin();
    const int domainEnd   = bexp.empty() ? 0 : *bexp.rbegin();
    for (int t : bexp) {
        if (t > domainStart && t < domainEnd
            && eligibleReleases.count(t) && !eligibleOnsets.count(t)) {
            ++releaseOnlyBoundaries;
        }
    }
    for (const Slice& sl : slices) {
        bool hasEligible = false;
        for (const NoteEvent* e : eligible) {
            if (e->onset < sl.end && e->release > sl.start) {
                hasEligible = true;
                break;
            }
        }
        if (hasEligible) {
            ++nonEmpty;
            const bool releaseOpened = (sl.start > domainStart)
                && eligibleReleases.count(sl.start) && !eligibleOnsets.count(sl.start);
            if (releaseOpened) {
                ++releaseOpenedNonEmpty;
            }
        } else {
            ++emptySlices;
        }
    }

    if (!violations.empty()) {
        ok = false;
    }

    // ── Emit the per-stem JSON object. ───────────────────────────────────────
    std::ostringstream os;
    os << "{\n";
    os << "  \"stem\": \"" << jsonEscape(stem) << "\",\n";
    os << "  \"ok\": " << (ok ? "true" : "false") << ",\n";
    os << "  \"measures\": " << measures << ",\n";
    os << "  \"eligibleNotes\": " << eligible.size() << ",\n";
    os << "  \"boundaries\": " << bexp.size() << ",\n";
    os << "  \"domainStart\": " << domainStart << ",\n";
    os << "  \"domainEnd\": " << domainEnd << ",\n";
    os << "  \"slicesTotal\": " << slices.size() << ",\n";
    os << "  \"slicesNonEmpty\": " << nonEmpty << ",\n";
    os << "  \"slicesEmpty\": " << emptySlices << ",\n";
    os << "  \"releaseOnlyBoundaries\": " << releaseOnlyBoundaries << ",\n";
    os << "  \"releaseOpenedNonEmptySlices\": " << releaseOpenedNonEmpty << ",\n";
    os << "  \"deterministic\": " << (deterministic ? "true" : "false") << ",\n";
    os << "  \"sliceMs\": " << fmtDouble(sliceMs, 6) << ",\n";
    // M-S22 (b): the number of violations, then per check its own count and the
    // B-statement of FRAMEWORK.md §10.2 it answers, where one is ruled (the adjudication
    // of audit F-7.4-1: the covering and positive-width checks answer B8, "Slices tile
    // the working span exactly"; determinism and the tie spot check are not
    // B-statements; for the other checks no reading as a B-statement is ruled: null).
    struct CheckName { const char* invariant; const char* statement; };
    static const CheckName kChecks[] = {
        { "determinism", nullptr },
        { "empty-domain", nullptr },
        { "boundary-set-match", nullptr },
        { "covering-empty", "B8" },
        { "covering-front", "B8" },
        { "covering-back", "B8" },
        { "covering-contiguous", "B8" },
        { "positive-width", "B8" },
        { "constant-sonority", nullptr },
        { "tie-span", nullptr },
    };
    os << "  \"violationCount\": " << violations.size() << ",\n";
    os << "  \"checks\": [";
    for (std::size_t k = 0; k < sizeof(kChecks) / sizeof(kChecks[0]); ++k) {
        long long n = 0;
        for (const SliceViolation& v : violations) {
            if (v.invariant == kChecks[k].invariant) {
                ++n;
            }
        }
        os << (k ? ",\n    " : "\n    ");
        os << "{ \"invariant\": \"" << kChecks[k].invariant << "\""
           << ", \"statement\": ";
        if (kChecks[k].statement) {
            os << "\"" << kChecks[k].statement << "\"";
        } else {
            os << "null";
        }
        os << ", \"violations\": " << n << " }";
    }
    os << "\n  ],\n";
    os << "  \"violations\": [";
    for (std::size_t i = 0; i < violations.size(); ++i) {
        const SliceViolation& v = violations[i];
        os << (i ? ",\n    " : "\n    ");
        os << "{ \"invariant\": \"" << jsonEscape(v.invariant) << "\""
           << ", \"detail\": \"" << jsonEscape(v.detail) << "\""
           << ", \"tickA\": " << v.tickA
           << ", \"tickB\": " << v.tickB << " }";
    }
    os << (violations.empty() ? "]\n" : "\n  ]\n");
    os << "}\n";
    return os.str();
}

// ── Shared by the per-slice diagnostic dumps below (--decode-keymode, --decode-chords,
//    --dump-fullspine): one derivation each, read by every dump (#6). ─────────────────

// Where a slice starts, as the dumps' region records write it: the number of the measure
// that holds the tick (locateMeasureByTick) and the beat, counted in quarter notes
// (Constants::DIVISION ticks) from 1 at the measure's start. A tick no measure holds gives
// measure 0, beat 1.
struct SliceStartPosition {
    int measureNumber = 0;
    double beat = 1.0;
};

static SliceStartPosition sliceStartPosition(const Score* score, int tick)
{
    const MeasureTickInfo mi = locateMeasureByTick(score, Fraction::fromTicks(tick));
    SliceStartPosition p;
    if (mi.measure) {
        p.measureNumber = mi.number;
        p.beat = 1.0 + static_cast<double>(tick - mi.measure->tick().ticks()) / Constants::DIVISION;
    }
    return p;
}

// The display chord symbol of a chord-slice decoder candidate: the production formatter on
// a minimal identity (root, bass, quality, tie priority; no function or extension state),
// spelled against @p keyFifths.
static std::string candidateChordSymbol(const analysis::chordslice::ChordSliceCandidate& c, int keyFifths)
{
    ChordAnalysisResult res;
    res.identity.rootPc      = c.rootPc;
    res.identity.rootTpc     = c.rootTpc;
    res.identity.bassPc      = c.bassPc;
    res.identity.bassTpc     = c.bassTpc;
    res.identity.quality     = c.quality;
    res.identity.tiePriority = c.tiePriority;
    return analysis::ChordSymbolFormatter::formatSymbol(res, keyFifths);
}

// ══════════════════════════════════════════════════════════════════════════
// Layer 3 — the KEY/MODE SEQUENCE DECODER diagnostic (--decode-keymode)
//
// DIAGNOSTIC ONLY (mirrors --validate-slices). This path does NOT invoke or
// alter the analysis pipeline: main() returns immediately after this runs, so
// analyzeScore / analyzeRegions are never reached. It builds the Layer-1 note
// model, runs the REAL Layer-2 slicer, runs the isolated Layer-3 key/mode
// sequence DECODER (keymodesequence — emission through the indexed NoteModel),
// and emits the decoder's chosen key/mode per slice in the SAME region shape the
// held-out harness reads from *.ours.json (so cmp.load_analysis +
// align_dcml_regions grade it unchanged). Off by default ⇒ production output
// unchanged. The decoder is NOT wired into the live analyzer (this increment is
// isolated; wiring is the next, separately-ratified increment).
// ══════════════════════════════════════════════════════════════════════════
static std::string runKeyModeDecode(const Score* score, const std::string& stem,
                                    const analysis::KeyModeAnalyzerPreferences& keyPrefs,
                                    int keySigFifths,
                                    std::optional<analysis::KeySigMode> declaredMode,
                                    const mu::composing::analysis::keymodeseq::KeyModeSequencePreferences& seqPrefs)
{
    namespace kms = mu::composing::analysis::keymodeseq;

    const NoteModel model = NoteModel::build(score);
    const std::vector<Slice> slices = mu::composing::analysis::slicing::changePointSlices(model);
    const std::vector<kms::SliceKeyMode> decoded =
        kms::KeyModeSequenceDecoder::decode(slices, model, keySigFifths, declaredMode, keyPrefs, seqPrefs);

    long long uncertainCount = 0;
    for (const kms::SliceKeyMode& sk : decoded) {
        if (sk.uncertain) {
            ++uncertainCount;
        }
    }

    std::ostringstream os;
    os << "{\n";
    os << "  \"stem\": \"" << jsonEscape(stem) << "\",\n";
    os << "  \"keySigFifths\": " << keySigFifths << ",\n";
    os << "  \"slicesTotal\": " << slices.size() << ",\n";
    os << "  \"uncertainSlices\": " << uncertainCount << ",\n";
    os << "  \"regions\": [";
    for (size_t i = 0; i < decoded.size(); ++i) {
        const kms::SliceKeyMode& sk = decoded[i];
        const int s = slices[sk.sliceIndex].start;
        const int e = slices[sk.sliceIndex].end;
        const SliceStartPosition pos = sliceStartPosition(score, s);
        const int measureNumber = pos.measureNumber;
        const double beat = pos.beat;
        const double duration = static_cast<double>(e - s) / Constants::DIVISION;
        const std::string key = keyName(sk.chosen.keySignatureFifths, sk.chosen.mode);

        os << (i ? ",\n    " : "\n    ");
        os << "{ \"measureNumber\": " << measureNumber
           << ", \"beat\": " << fmtDouble(beat, 4)
           << ", \"startTick\": " << s
           << ", \"endTick\": " << e
           << ", \"duration\": " << fmtDouble(duration, 4)
           << ", \"key\": \"" << jsonEscape(key) << "\""
           << ", \"keyConfidence\": " << fmtDouble(sk.confidence, 6)
           // Additive (error-decomposition increment): the CHOSEN candidate's
           // per-slice EMISSION score (sk.chosen.score = emissions[t][winner],
           // the local-fit, NOT the sequence margin keyConfidence above). The
           // carried alternatives already serialize their emission as their
           // "confidence" (alt.score), but the winner's emission was absent —
           // it is exactly what the Q1 branch of the causal decomposition needs
           // (emission[picked] vs emission[correct], to tell a TRANSITION
           // override from an EMISSION failure). Diagnostic-only: the
           // --decode-keymode path returns before analyzeScore, so production
           // analysis output stays byte-identical.
           << ", \"keyEmission\": " << fmtDouble(sk.chosen.score, 6)
           << ", \"uncertain\": " << (sk.uncertain ? "true" : "false");
        if (!sk.alternatives.empty()) {
            const std::string ruKey =
                keyName(sk.alternatives[0].keySignatureFifths, sk.alternatives[0].mode);
            os << ", \"keyModeRunnerUp\": { \"key\": \"" << jsonEscape(ruKey)
               << "\", \"confidence\": " << fmtDouble(sk.alternatives[0].score, 6) << " }";
        } else {
            os << ", \"keyModeRunnerUp\": null";
        }
        // Additive (characterization scaffold): the FULL ranked alternatives the
        // decoder already carries in SliceKeyMode::alternatives (tonic+mode key
        // string + emission score), so the held-out harness can measure
        // alternative-recall ("the true key/mode was carried even when not picked").
        // confidence (keyConfidence) and the uncertain flag are emitted above. This
        // is diagnostic-only — the --decode-keymode path returns before analyzeScore,
        // so production analysis output stays byte-identical.
        os << ", \"alternatives\": [";
        for (size_t a = 0; a < sk.alternatives.size(); ++a) {
            const analysis::KeyModeAnalysisResult& alt = sk.alternatives[a];
            const std::string altKey = keyName(alt.keySignatureFifths, alt.mode);
            os << (a ? ", " : "") << "{ \"key\": \"" << jsonEscape(altKey)
               << "\", \"confidence\": " << fmtDouble(alt.score, 6) << " }";
        }
        os << "]";
        os << " }";
    }
    os << (decoded.empty() ? "]\n" : "\n  ]\n");
    os << "}\n";
    return os.str();
}

// ══════════════════════════════════════════════════════════════════════════
// Layer 3 REACH-BACK A/B — the flag-ON vs flag-OFF range-query measurement
// (--reachback-ab). HELD: for Cowork/user ratification of L3 reach-back ACTIVATION.
//
// DIAGNOSTIC ONLY: builds a set of P3-style interior RANGE selections (single-measure,
// skipping the opening measure so reach-back has earlier context to reach) and runs the
// SHARED region analyzer over each range twice — reachBack OFF (production) and reachBack
// ON (the gated capability) — reporting, per range, whether the emitted analysis DIFFERS
// and the wall-time of each. It never reaches analyzeScore's corpus path, so production /
// the corpus gate are byte-identical. Activation of reach-back on the live range-query path
// is a SEPARATE ratification (this only measures it). See cowork_layer3_reachback_design.md.
// ══════════════════════════════════════════════════════════════════════════
static std::string runReachBackAB(Score* score, const std::string& stem,
                                  const analysis::ChordAnalyzerPreferences& chordPrefs,
                                  const analysis::KeyModeAnalyzerPreferences& keyPrefs,
                                  const std::set<size_t>& excludeStaves)
{
    namespace cra = mu::composing::analysis::region;
    using mu::composing::analysis::HarmonicRegion;

    auto baseOpts = [&]() {
        cra::AnalyzeRegionsOptions o;
        o.granularity = analysis::HarmonicRegionGranularity::Smoothed;
        o.onsetBoundaryThreshold = analysis::kDefaultOnsetBoundaryThreshold;   // OI-135
        o.excludeLookAheadOnDenseStart = true;
        o.pass1MinDistinctPcsForCandidate = 1;
        return o;
    };

    // P3-style range set: interior single-measure selections (skip measure 1 — its opening IS
    // the score start, so reach-back has nowhere to go there). Bounded for a quick diagnostic.
    std::vector<std::pair<int, int>> ranges;
    int mIdx = 0;
    for (const Measure* m = score->firstMeasure(); m && ranges.size() < 24;
         m = m->nextMeasure(), ++mIdx) {
        if (mIdx == 0) { continue; }
        const int a = m->tick().ticks();
        const int b = a + m->ticks().ticks();
        if (b > a) { ranges.emplace_back(a, b); }
    }

    auto sameAnalysis = [](const std::vector<HarmonicRegion>& x,
                           const std::vector<HarmonicRegion>& y) {
        if (x.size() != y.size()) { return false; }
        for (size_t i = 0; i < x.size(); ++i) {
            if (x[i].startTick != y[i].startTick || x[i].endTick != y[i].endTick) { return false; }
            if (x[i].keyModeResult.tonicPc != y[i].keyModeResult.tonicPc) { return false; }
            if (x[i].keyModeResult.isMajor() != y[i].keyModeResult.isMajor()) { return false; }
            if (x[i].chordResult.identity.rootPc != y[i].chordResult.identity.rootPc) { return false; }
            if (x[i].chordResult.identity.quality != y[i].chordResult.identity.quality) { return false; }
        }
        return true;
    };

    std::ostringstream os;
    os << "{\n  \"stem\": \"" << jsonEscape(stem) << "\",\n  \"ranges\": [";
    int changed = 0, leadKeyChanged = 0;
    double offMsTotal = 0.0, onMsTotal = 0.0;
    for (size_t r = 0; r < ranges.size(); ++r) {
        const Fraction a = Fraction::fromTicks(ranges[r].first);
        const Fraction b = Fraction::fromTicks(ranges[r].second);
        cra::AnalyzeRegionsOptions off = baseOpts();
        cra::AnalyzeRegionsOptions on = baseOpts();
        on.reachBack.enabled = true;
        // The other reach-back settings are ReachBackOptions' own defaults
        // (regionanalyzer.h), read there and not re-typed here: maxReachSteps (the
        // hard bound), incrementTicks (0 = one measure, L3's natural unit) and
        // minOpeningConfidence (0 = the primary "uncertain" trigger only).

        const auto t0 = std::chrono::steady_clock::now();
        const auto offR = cra::analyzeRegions(score, a, b, excludeStaves, chordPrefs, keyPrefs, off);
        const auto t1 = std::chrono::steady_clock::now();
        const auto onR = cra::analyzeRegions(score, a, b, excludeStaves, chordPrefs, keyPrefs, on);
        const auto t2 = std::chrono::steady_clock::now();

        const double offMs = std::chrono::duration<double, std::milli>(t1 - t0).count();
        const double onMs = std::chrono::duration<double, std::milli>(t2 - t1).count();
        offMsTotal += offMs;
        onMsTotal += onMs;
        const bool diff = !sameAnalysis(offR, onR);
        if (diff) { ++changed; }
        if (!offR.empty() && !onR.empty()
            && offR.front().keyModeResult.tonicPc != onR.front().keyModeResult.tonicPc) {
            ++leadKeyChanged;
        }
        if (r) { os << ","; }
        os << "\n    {\"start\": " << ranges[r].first << ", \"end\": " << ranges[r].second
           << ", \"changed\": " << (diff ? "true" : "false")
           << ", \"offMs\": " << offMs << ", \"onMs\": " << onMs << "}";
    }
    os << (ranges.empty() ? "]" : "\n  ]") << ",\n";
    os << "  \"rangeCount\": " << ranges.size() << ",\n";
    os << "  \"changedCount\": " << changed << ",\n";
    os << "  \"leadKeyChangedCount\": " << leadKeyChanged << ",\n";
    os << "  \"offMsTotal\": " << offMsTotal << ",\n";
    os << "  \"onMsTotal\": " << onMsTotal << "\n}\n";
    return os.str();
}

// ══════════════════════════════════════════════════════════════════════════
// Layer 4 (Increment A) — the per-slice CHORD-SYMBOL DECODER diagnostic
// (--decode-chords)
//
// DIAGNOSTIC ONLY (mirrors --decode-keymode / --validate-slices). This path does
// NOT invoke or alter the analysis pipeline: main() returns immediately after it
// runs, so analyzeScore / analyzeRegions are never reached. It builds the Layer-1
// note model, runs the REAL Layer-2 slicer, runs the isolated Layer-4 per-slice
// chord decoder (chordslicedecoder — windowed weightedPcView → analyzeChord → the
// surfaced candidate cube), and emits the decoder's chosen chord per slice in a
// region shape compatible with the chord-root graders (compare_analyses /
// oracle_root_metric read rootPitchClass / quality / bassIsRoot etc.), PLUS the
// focal-slice sounding pitch classes and the (empty) membership split the new
// NCT-membership metric scores. Off by default ⇒ production output unchanged. The
// decoder is NOT wired into the live analyzer; wiring is a later increment.
// ══════════════════════════════════════════════════════════════════════════
static std::string runChordDecode(const Score* score, const std::string& stem,
                                  const analysis::ChordAnalyzerPreferences& chordPrefs,
                                  int keySigFifths, analysis::KeySigMode keyMode,
                                  const mu::composing::analysis::chordslice::ChordSliceDecoderPreferences& decoderPrefs,
                                  const std::set<size_t>& excludeStaves)
{
    namespace cs = mu::composing::analysis::chordslice;
    namespace eb = mu::composing::analysis::engravingbridge;

    const NoteModel model = NoteModel::build(score);
    const std::vector<Slice> slices = mu::composing::analysis::slicing::changePointSlices(model);
    const std::vector<cs::SliceChord> decoded = cs::ChordSliceDecoder::decode(
        slices, model, keySigFifths, keyMode, chordPrefs, decoderPrefs, excludeStaves);

    long long namedCount = 0, uncertainCount = 0;
    for (const cs::SliceChord& sc : decoded) {
        if (sc.hasChord) { ++namedCount; }
        if (sc.uncertain) { ++uncertainCount; }
    }

    const std::string keyStr = keyName(keySigFifths, keyMode);

    std::ostringstream os;
    os << "{\n";
    os << "  \"stem\": \"" << jsonEscape(stem) << "\",\n";
    os << "  \"keySigFifths\": " << keySigFifths << ",\n";
    os << "  \"key\": \"" << jsonEscape(keyStr) << "\",\n";
    os << "  \"slicesTotal\": " << slices.size() << ",\n";
    os << "  \"namedSlices\": " << namedCount << ",\n";
    os << "  \"uncertainSlices\": " << uncertainCount << ",\n";
    os << "  \"regions\": [";
    for (size_t i = 0; i < decoded.size(); ++i) {
        const cs::SliceChord& sc = decoded[i];
        const int s = slices[sc.sliceIndex].start;
        const int e = slices[sc.sliceIndex].end;
        const SliceStartPosition pos = sliceStartPosition(score, s);
        const int measureNumber = pos.measureNumber;
        const double beat = pos.beat;
        const double duration = static_cast<double>(e - s) / Constants::DIVISION;

        // Focal-slice sounding pitch classes (NOT the windowed context): the notes
        // the per-note membership metric scores. Same indexed view the decoder
        // window uses, over JUST [s, e).
        const std::vector<analysis::ChordAnalysisTone> focal =
            eb::weightedPcView(model, s, e, excludeStaves);
        std::set<int> soundingPcs;
        int pcMask = 0;
        for (const analysis::ChordAnalysisTone& t : focal) {
            const int pc = ((t.pitch % 12) + 12) % 12;
            soundingPcs.insert(pc);
            pcMask |= (1 << pc);
        }

        const int rootPc = sc.hasChord ? sc.chosen.rootPc : -1;
        const int bassPc = sc.hasChord ? sc.chosen.bassPc : -1;
        const bool bassIsRoot = sc.hasChord && sc.chosen.bassIsRoot();
        const char* quality = sc.hasChord ? qualityToString(sc.chosen.quality) : "Unknown";
        const std::string chordSym = sc.hasChord ? candidateChordSymbol(sc.chosen, keySigFifths) : std::string();

        os << (i ? ",\n    " : "\n    ");
        os << "{ \"measureNumber\": " << measureNumber
           << ", \"beat\": " << fmtDouble(beat, 4)
           << ", \"startTick\": " << s
           << ", \"endTick\": " << e
           << ", \"duration\": " << fmtDouble(duration, 4)
           << ", \"rootPitchClass\": " << rootPc
           << ", \"bassPitchClass\": " << bassPc
           << ", \"bassIsRoot\": " << (bassIsRoot ? "true" : "false")
           << ", \"quality\": \"" << quality << "\""
           << ", \"chordSymbol\": \"" << jsonEscape(chordSym) << "\""
           << ", \"romanNumeral\": \"\""
           << ", \"key\": \"" << jsonEscape(keyStr) << "\""
           << ", \"keyConfidence\": 0"
           << ", \"chordScore\": " << fmtDouble(sc.hasChord ? sc.chosen.score : 0.0, 5)
           << ", \"chordScoreMargin\": " << fmtDouble(sc.confidence, 5)
           << ", \"confidence\": " << fmtDouble(sc.confidence, 5)
           << ", \"uncertain\": " << (sc.uncertain ? "true" : "false")
           << ", \"hasChord\": " << (sc.hasChord ? "true" : "false")
           << ", \"pitchClassSet\": " << pcMask
           << ", \"noteCount\": " << soundingPcs.size();

        os << ", \"soundingPitchClasses\": [";
        { bool f = true; for (int pc : soundingPcs) { os << (f ? "" : ", ") << pc; f = false; } }
        os << "]";

        // Membership split (Increment B): the per-note chord-tone / non-chord-tone
        // decision over the focal slice's sounding pitch classes (the §10 metric).
        os << ", \"noteClassifications\": { \"chordTones\": [";
        { bool f = true; for (int pc : sc.chordTonePcs) { os << (f ? "" : ", ") << pc; f = false; } }
        os << "], \"nonChordTones\": [";
        { bool f = true; for (int pc : sc.nonChordTonePcs) { os << (f ? "" : ", ") << pc; f = false; } }
        os << "] }";

        os << ", \"alternatives\": [";
        for (size_t a = 0; a < sc.alternatives.size(); ++a) {
            const cs::ChordSliceCandidate& alt = sc.alternatives[a];
            os << (a ? ", " : "")
               << "{ \"rootPitchClass\": " << alt.rootPc
               << ", \"bassPitchClass\": " << alt.bassPc
               << ", \"quality\": \"" << qualityToString(alt.quality) << "\""
               << ", \"bassIsRoot\": " << (alt.bassIsRoot() ? "true" : "false")
               << ", \"chordSymbol\": \"" << jsonEscape(candidateChordSymbol(alt, keySigFifths)) << "\""
               << ", \"score\": " << fmtDouble(alt.score, 5) << " }";
        }
        os << "]";
        os << " }";
    }
    os << (decoded.empty() ? "]\n" : "\n  ]\n");
    os << "}\n";
    return os.str();
}

// ══════════════════════════════════════════════════════════════════════════
// AXIS 2 (VOICE LEADING) — the dormant VL-A/B/C dump (--dump-vl)
//
// DIAGNOSTIC ONLY (default OFF, additive): builds the L1 note model, the VL-A
// voice-linear view, the VL-B motion & interval profiles (+ the per-sample motion-
// event series), and the VL-C texture classification, and writes a per-stem JSON side
// file; main() returns immediately after, so analyzeScore is never reached (production
// byte-identical). The `reducedLines` block is the View-A/B input the C++ built (top-
// note per eligible event) — the study-parity harness (tools/compare_vl_parity.py)
// feeds it through voiceleading.py `vl_profile` / voiceleading2.py `vl_profile_B` and
// diffs against the profiles here. DORMANT: the only exerciser besides the tests.
static std::string runVlDump(const Score* score, const std::string& stem,
                             const std::set<size_t>& excludeStaves)
{
    namespace vl = mu::composing::analysis::voiceleading;

    const NoteModel model = NoteModel::build(score);
    // The tool's staff exclusion applies here as on its other analysis paths (audit
    // H-7.4-15): the notes of an excluded staff are left out of the view's input. The
    // view keeps everything it is given, flagged (voicelinearview.h), and filters by the
    // note model's staffEligible flag. That flag is the same predicate as excludeStaves
    // (engravingbridge::staffIsEligible) read at each note's onset, where the tool reads
    // it once at tick 0; so a staff whose instrument is a drumset at tick 0 and pitched
    // later is excluded by the tool and still carries eligible notes.
    std::vector<NoteEvent> viewNotes;
    viewNotes.reserve(model.notes().size());
    for (const NoteEvent& e : model.notes()) {
        if (!excludeStaves.count(static_cast<size_t>(e.staff))) {
            viewNotes.push_back(e);
        }
    }
    const vl::VoiceLinearView view = vl::buildVoiceLinearView(viewNotes);
    std::vector<vl::MotionEvent> motionEvents;
    const vl::MotionProfile motion = vl::computeMotionProfile(view, &motionEvents);
    const vl::IntervalProfile interval = vl::computeIntervalProfileAggregate(view);
    const std::vector<vl::ReducedLine> reduced = vl::reducedOnsetSeries(view);
    const vl::VoiceLeadingSpan span =
        vl::classifyTexture(motion, interval, model.loadedStart(), model.loadedEnd());

    auto motionTypeName = [](vl::MotionType t) -> const char* {
        switch (t) {
        case vl::MotionType::Parallel: return "parallel";
        case vl::MotionType::Similar:  return "similar";
        case vl::MotionType::Contrary: return "contrary";
        case vl::MotionType::Oblique:  return "oblique";
        }
        return "?";
    };
    auto classNameOf = [](vl::TextureClass c) -> const char* {
        switch (c) {
        case vl::TextureClass::Contrapuntal:        return "Contrapuntal";
        case vl::TextureClass::HomophonicClassical: return "HomophonicClassical";
        case vl::TextureClass::HomophonicPianistic: return "HomophonicPianistic";
        case vl::TextureClass::ModerateMixed:       return "ModerateMixed";
        }
        return "?";
    };
    auto reasonName = [](vl::AbstentionReason r) -> const char* {
        switch (r) {
        case vl::AbstentionReason::None:          return "none";
        case vl::AbstentionReason::NoPair:        return "no-pair";
        case vl::AbstentionReason::TooFewSamples: return "too-few-samples";
        case vl::AbstentionReason::LowMargin:     return "low-margin";
        case vl::AbstentionReason::LowFit:        return "low-fit";
        }
        return "?";
    };

    std::ostringstream os;
    os.setf(std::ios::fixed);
    os << "{\n";
    os << "  \"stem\": \"" << jsonEscape(stem) << "\",\n";
    os << "  \"axis\": \"voiceleading\",\n";
    os << "  \"loadedStart\": " << model.loadedStart() << ",\n";
    os << "  \"loadedEnd\": " << model.loadedEnd() << ",\n";

    // The reduced per-line (onset, top-pitch) series — the View-A/B parity input.
    os << "  \"reducedLines\": [";
    for (size_t i = 0; i < reduced.size(); ++i) {
        const vl::ReducedLine& rl = reduced[i];
        os << (i == 0 ? "\n" : ",\n");
        os << "    { \"staff\": " << rl.staff << ", \"voice\": " << rl.voice << ", \"onsets\": [";
        for (size_t k = 0; k < rl.onsets.size(); ++k) {
            os << (k == 0 ? "" : ", ") << "[" << rl.onsets[k].first << ", " << rl.onsets[k].second << "]";
        }
        os << "] }";
    }
    os << (reduced.empty() ? "],\n" : "\n  ],\n");

    os.precision(12);
    os << "  \"motionProfile\": { \"parallel\": " << motion.parallel
       << ", \"similar\": " << motion.similar << ", \"contrary\": " << motion.contrary
       << ", \"oblique\": " << motion.oblique << ", \"sampleCount\": " << motion.sampleCount
       << ", \"eligibleVoiceCount\": " << motion.eligibleVoiceCount
       << ", \"voicePairCount\": " << motion.voicePairCount
       << ", \"defined\": " << (motion.defined ? "true" : "false") << " },\n";

    os << "  \"intervalProfile\": { \"hist\": [";
    for (size_t k = 0; k < interval.hist.size(); ++k) {
        os << (k == 0 ? "" : ", ") << interval.hist[k];
    }
    os << "], \"repeat\": " << interval.repeat << ", \"step\": " << interval.step
       << ", \"leap\": " << interval.leap << ", \"intervalCount\": " << interval.intervalCount
       << ", \"defined\": " << (interval.defined ? "true" : "false") << " },\n";

    os << "  \"motionEvents\": [";
    for (size_t i = 0; i < motionEvents.size(); ++i) {
        const vl::MotionEvent& me = motionEvents[i];
        os << (i == 0 ? "\n" : ",\n");
        os << "    { \"staffU\": " << me.staffU << ", \"voiceU\": " << me.voiceU
           << ", \"staffV\": " << me.staffV << ", \"voiceV\": " << me.voiceV
           << ", \"sampleTick\": " << me.sampleTick << ", \"type\": \"" << motionTypeName(me.type)
           << "\", \"before\": " << me.harmonicIntervalBefore
           << ", \"after\": " << me.harmonicIntervalAfter << " }";
    }
    os << (motionEvents.empty() ? "],\n" : "\n  ],\n");

    os << "  \"textureClass\": { \"committed\": \"" << classNameOf(span.committed)
       << "\", \"confidence\": " << span.confidence
       << ", \"abstained\": " << (span.abstained ? "true" : "false")
       << ", \"reason\": \"" << reasonName(span.reason) << "\""
       << ", \"motionSampleCount\": " << span.motionSampleCount
       << ", \"clippedBySelectionEdge\": " << (span.clippedBySelectionEdge ? "true" : "false")
       << ", \"cueDenied\": " << (span.cueDenied ? "true" : "false")
       << ", \"ranked\": [";
    for (size_t i = 0; i < span.ranked.size(); ++i) {
        const vl::ClassFit& cf = span.ranked[i];
        os << (i == 0 ? "" : ", ") << "{ \"cls\": \"" << classNameOf(cf.cls)
           << "\", \"distance\": " << cf.distance << ", \"fit\": " << cf.fit
           << ", \"weight\": " << cf.weight << " }";
    }
    os << "] }\n";
    os << "}\n";
    return os.str();
}

// ══════════════════════════════════════════════════════════════════════════
// E0 — the dormant FULL-SPINE measurement harness (--dump-fullspine)
//
// DIAGNOSTIC ONLY (mirrors --decode-chords / --dump-l5). This path chains the
// complete dormant analysis spine END-TO-END and writes a per-stem JSON side
// file; main() returns immediately after it, so the standard writeJson corpus
// path is never run (default OFF ⇒ production output byte-identical). Inside,
// analyzeScore IS called once, after every analysis step and every score read of
// the dump, for the legacy wall time only (wallTimeLegacyMs; its regions are
// discarded): see "Wall-time B" in runFullSpine for what follows it. The new
// code has NO production consumer.
//
//   L1  NoteModel::build              — the lossless note model
//   L2  changePointSlices             — the constant-sonority slice grid
//   L3  inferLocalKey (LIVE, reused)  — the production key path's global/home
//                                       key (NO second decoder instantiated);
//                                       the L4 decoder takes ONE key (its own
//                                       design: per-slice key feed-forward is a
//                                       later wiring refinement). L5 owns local
//                                       key (§5.3/§5.4).
//   L4  ChordSliceDecoder::decode     — the dormant per-slice chord decoder →
//                                       the SliceChord stream (chosen + carried
//                                       alternatives + SliceConfidence +
//                                       OpenQuestionLabel + decision).
//   L5  the six dormant units, in build-plan order:
//        Step 1  functionprogression / functionromannumeral (base RN)
//        Step 2  functioncadence      (detectFunctionalCadences)
//        Step 4  functionmodulation   (detectAndDecideModulations + §5.4 §8 recompute)
//        Step 3  functionresolver     (resolveCarriedReadings — §5.5 + the §5.5
//                                       case-4 fine-grain override, LIVE on THIS
//                                       substrate — the E0 headline)
//        Step 5  functionrelationallabel (classifyRelationalLabel)
//        Step 6  functionoutput       (assembleFunctionOutput — the §7 contract)
//
// REUSE, NOT RE-IMPLEMENTATION: every producer/primitive is the existing one —
// NoteModel::overlapping + scoreharvest::regionMetricWeightForOnsetTick (the same
// the decoder builds its FocalNotes from), eb::weightedPcView / phraseBoundaryTicks,
// the L5 units verbatim, ChordSymbolFormatter for symbols. The grading is the
// existing compare_rn / compare_analyses / dcml_parser (the .ours.json emitted here
// carries the STANDARD regions[] shape so those graders read it unchanged) — no new
// comparator; the E0-specific fields are extra keys the loaders ignore.
//
// ★ CARRY-CONTRACT NOTE (E0 finding, Cowork-ratified 2026-07-02; CARRY-FIX applied
//   2026-07-02): the L4→L5 carry (SliceChord.chosen = ChordSliceCandidate) now CARRIES
//   ChordIdentity.extensions + naturalFifthPresent (chordslicedecoder.cpp — the chosen is
//   a full deriveChordExtensions extraction, extensionsKnown = true guaranteed; carried
//   alternatives match analyzeChord's result cells or honest-carry extensions = 0 with
//   extensionsKnown = false). The base-RN / relational units read the seventh / figured-
//   bass / V7-x / Ger+6 from `extensions` (chordsymbolformatter.cpp formatRomanNumeral).
//   We build the ChordIdentity from EXACTLY what SliceChord carries — real extensions on
//   the committed chord, honest 0 where unknown — so base RNs now emit the seventh (V7,
//   65/43/42) and the seventh-dependent labels (V7/x, Ger+6) can fire (report §4-A; E0′).
// ══════════════════════════════════════════════════════════════════════════
static const char* fsCadenceTypeName(analysis::FunctionalCadenceType t)
{
    switch (t) {
    case analysis::FunctionalCadenceType::None:               return "None";
    case analysis::FunctionalCadenceType::PerfectAuthentic:   return "PerfectAuthentic";
    case analysis::FunctionalCadenceType::ImperfectAuthentic: return "ImperfectAuthentic";
    case analysis::FunctionalCadenceType::Half:               return "Half";
    case analysis::FunctionalCadenceType::PhrygianHalf:       return "PhrygianHalf";
    case analysis::FunctionalCadenceType::Deceptive:          return "Deceptive";
    case analysis::FunctionalCadenceType::Plagal:             return "Plagal";
    case analysis::FunctionalCadenceType::Evaded:             return "Evaded";
    }
    return "None";
}

static const char* fsResolutionBasisName(analysis::ResolutionBasis b)
{
    switch (b) {
    case analysis::ResolutionBasis::None:             return "None";
    case analysis::ResolutionBasis::Progression:      return "Progression";
    case analysis::ResolutionBasis::CadenceVote:      return "CadenceVote";
    case analysis::ResolutionBasis::NeighbourHarmony: return "NeighbourHarmony";
    case analysis::ResolutionBasis::BassDegreePrior:  return "BassDegreePrior";
    case analysis::ResolutionBasis::FineGrainOverride:return "FineGrainOverride";
    }
    return "None";
}

static const char* fsSliceDecisionName(analysis::chordslice::SliceDecision d)
{
    switch (d) {
    case analysis::chordslice::SliceDecision::Commit:  return "Commit";
    case analysis::chordslice::SliceDecision::Inherit: return "Inherit";
    case analysis::chordslice::SliceDecision::Abstain: return "Abstain";
    }
    return "Commit";
}

static const char* fsOpenQuestionName(analysis::chordslice::OpenQuestion q)
{
    switch (q) {
    case analysis::chordslice::OpenQuestion::None:           return "None";
    case analysis::chordslice::OpenQuestion::Root:           return "Root";
    case analysis::chordslice::OpenQuestion::Quality:        return "Quality";
    case analysis::chordslice::OpenQuestion::NoteMembership: return "NoteMembership";
    }
    return "None";
}

static const char* fsAmbiguityKindName(analysis::chordslice::AmbiguityKind k)
{
    using AK = analysis::chordslice::AmbiguityKind;
    switch (k) {
    case AK::None:                     return "None";
    case AK::InsufficientEvidence:     return "InsufficientEvidence";
    case AK::TransitionVsContinuation: return "TransitionVsContinuation";
    case AK::SymmetricRotation:        return "SymmetricRotation";
    case AK::ShareTone:                return "ShareTone";
    case AK::RelativePair:             return "RelativePair";
    case AK::CloseReading:             return "CloseReading";
    }
    return "None";
}

// Ionian-convention key-signature fifths for a (tonicPc, minor) local key — the
// inverse of "tonic = (fifths·7) mod 12", with the minor key stamped at its
// RELATIVE-MAJOR signature (Aeolian convention). Used ONLY to keep the base-RN
// key triple (fifths, mode, tonic) internally consistent when the §5.4 recompute
// commits a modulation to a local tonic (diatonicDegreeForRootPc derives the tonic
// from the fifths, so a stale fifths would mis-degree a modulated slice).
static int fsFifthsForTonic(int tonicPc, bool minor)
{
    const int t = minor ? (((tonicPc + 3) % 12) + 12) % 12 : (((tonicPc % 12) + 12) % 12);
    int f = (7 * t) % 12;
    if (f > 6) { f -= 12; }
    return f;
}

// ── L6 --dump-l6 renderer: the dormant grouping structure as an additive JSON
//    "l6" object appended to the fullspine dump (byte-identical when emitL6=false). ─
static std::string fsGroupingJson(const mu::composing::analysis::grouping::GroupingLayerOutput& l6)
{
    namespace g6 = mu::composing::analysis::grouping;
    std::ostringstream os;
    os << "  \"l6\": {\n";
    os << "    \"punctuationSpans\": [";
    for (size_t i = 0; i < l6.punctuationSpans.size(); ++i) {
        const g6::PunctuationSpan& p = l6.punctuationSpans[i];
        os << (i ? ", " : "")
           << "{ \"startTick\": " << p.startTick
           << ", \"endTick\": " << p.endTick
           << ", \"structuralEndTick\": " << p.structuralEndTick
           << ", \"codettaEndTick\": " << p.codettaEndTick
           << ", \"closingCadenceIndex\": " << p.closingCadenceIndex
           << ", \"carriesOpenMark\": " << (p.carriesOpenMark ? "true" : "false")
           << ", \"clippedAtStart\": " << (p.clippedAtStart ? "true" : "false")
           << ", \"clippedAtEnd\": " << (p.clippedAtEnd ? "true" : "false")
           << ", \"extensionCue\": " << (p.extensionCue ? "true" : "false") << " }";
    }
    os << "],\n";
    os << "    \"keyAreas\": [";
    for (size_t i = 0; i < l6.keyAreas.size(); ++i) {
        const g6::KeyAreaSpan& k = l6.keyAreas[i];
        os << (i ? ", " : "")
           << "{ \"startTick\": " << k.startTick
           << ", \"endTick\": " << k.endTick
           << ", \"localTonicPc\": " << k.localTonicPc
           << ", \"localMinorMode\": " << (k.localMinorMode ? "true" : "false")
           << ", \"confidence\": " << fmtDouble(k.confidence, 4)
           << ", \"carriesOpenMark\": " << (k.carriesOpenMark ? "true" : "false") << " }";
    }
    os << "],\n";
    os << "    \"cadenceAlignments\": [";
    for (size_t i = 0; i < l6.cadenceAlignments.size(); ++i) {
        const g6::CadenceAlignment& a = l6.cadenceAlignments[i];
        os << (i ? ", " : "")
           << "{ \"cadenceIndex\": " << a.cadenceIndex
           << ", \"kind\": \"" << (a.kind == g6::CadenceAlignmentKind::ClosesSpan ? "ClosesSpan" : "Internal") << "\""
           << ", \"punctuationSpanIndex\": " << a.punctuationSpanIndex << " }";
    }
    os << "],\n";
    os << "    \"schemaSpanCount\": " << l6.schemaSpans.size() << "\n";
    os << "  }";
    return os.str();
}

// ── θ, the §8 override bar's two parameters, exposed to --param-override (audit H-7.18-16) ──
// The fine-grain override (frame F-B, the resolver's §5.5 case 4) and the cadence-confirmed
// modulation recompute (frame F-A, §5.4) each fire only when a contradiction exceeds
// overrideBar = baseBar + confidenceScale · c (forwardoverride.h). Both run, in this tool, only on
// the --dump-fullspine path (the dormant spine; they have no production consumer), so their θ is
// registered here, by this tool, and read only by runFullSpine: --param-override can then move θ for
// a re-run of the dump, and nothing else reads these four values. Each is initialized from the
// engine's own default (no literal copy), so without an override the dump is unchanged. They are
// registered in main before the override file is read.
static double gFineGrainOverrideBaseBar = analysis::kDefaultFunctionResolverParams.override.baseBar;
static double gFineGrainOverrideConfidenceScale
    = analysis::kDefaultFunctionResolverParams.override.confidenceScale;
static double gModulationOverrideBaseBar = analysis::kDefaultModulationParams.override.baseBar;
static double gModulationOverrideConfidenceScale
    = analysis::kDefaultModulationParams.override.confidenceScale;

static void registerFullSpineOverrideBar()
{
    namespace params = mu::composing::params;
    params::registerDouble("fineGrainOverrideBaseBar", &gFineGrainOverrideBaseBar);
    params::registerDouble("fineGrainOverrideConfidenceScale", &gFineGrainOverrideConfidenceScale);
    params::registerDouble("modulationOverrideBaseBar", &gModulationOverrideBaseBar);
    params::registerDouble("modulationOverrideConfidenceScale", &gModulationOverrideConfidenceScale);
}

// The base bar --fullspine-no-override sets: no contradiction strength reaches it, so the
// fine-grain override never fires (overrides() is always false).
static constexpr double kImpassableOverrideBar = 1.0e9;

static std::string runFullSpine(Score* score, const std::string& stem,
                                const std::string& presetName,
                                const analysis::KeyModeAnalyzerPreferences& keyPrefs,
                                const analysis::ChordAnalyzerPreferences& chordPrefs,
                                const analysis::chordslice::ChordSliceDecoderPreferences& decoderPrefs,
                                const std::set<size_t>& excludeStaves,
                                bool sectionLevel,
                                bool emitL6 = false,
                                bool emitProgressions = false,
                                bool noFineGrainOverride = false,
                                bool emitFireTrace = false)
{
    namespace cs = mu::composing::analysis::chordslice;
    namespace eb = mu::composing::analysis::engravingbridge;
    namespace sh = mu::composing::analysis::scoreharvest;
    using Clock = std::chrono::steady_clock;
    auto ms = [](Clock::time_point a, Clock::time_point b) {
        return std::chrono::duration<double, std::milli>(b - a).count();
    };

    // ── L1 + L2 + L3(live) + L4 — timed as the "engage-path proxy" (G3) ──
    // Done FIRST so the measured decode is byte-identical to standalone
    // --decode-chords (no prior analyzeScore can perturb the score model).
    const auto tDec0 = Clock::now();
    const NoteModel model = NoteModel::build(score);
    const std::vector<Slice> slices = analysis::slicing::changePointSlices(model);

    const size_t refStaff = referenceStaffForAnalysis(score, excludeStaves);
    // L3 LIVE: reuse the production key path (inferLocalKey → resolveKeyAndModeRanked),
    // NOT a second decoder, NOT the raw notated signature. The decoder + L5 home key.
    const KeyModeAnalysisResult homeKey =
        inferLocalKey(score, refStaff, excludeStaves, Fraction(0, 1), nullptr, keyPrefs)[0];
    const int   homeFifths = homeKey.keySignatureFifths;
    const auto  homeMode   = homeKey.mode;
    const int   homeTonicPc = homeKey.tonicPc;
    const bool  homeMinor  = !homeKey.isMajor();
    const double homeConf  = homeKey.normalizedConfidence;

    // The L1.5 phrase-boundary profile, computed ONCE (#6). Its picked set is the
    // "phraseBoundaryTicks" this dump publishes and the phrase flag below reads:
    // eb::phraseBoundaryTicks(score) is computePhraseBoundaryProfile(score).pickedTicks
    // by its definition (phraseboundaryview.cpp), so it is read off this profile rather
    // than computed a second time.
    // C1 reliability (L1.5 boundary-at-tick row): the FULL graded texture profile —
    // the strength published at EVERY candidate (texture) tick, not just the picked
    // subset the "phraseBoundaryTicks" field carries. Exported raw (marker spikes may
    // exceed 1.0); the C1 harness max-normalizes per profile → [0,1] (contract §3).
    // A pure export of PhraseBoundaryProfile.textureTicks/textureStrength.
    const eb::PhraseBoundaryProfile phraseProfile = eb::computePhraseBoundaryProfile(score);
    const std::set<int>& phraseTicks = phraseProfile.pickedTicks;

    // L4: the dormant per-slice decoder over the LIVE home key.
    const std::vector<cs::SliceChord> decoded = cs::ChordSliceDecoder::decode(
        slices, model, homeFifths, homeMode, chordPrefs, decoderPrefs, excludeStaves);
    const double decodeMs = ms(tDec0, Clock::now());

    const int lastTick = slices.empty() ? 0 : slices.back().end;

    // ── Per-slice context gathered ONCE from L1 (per-voice notes, tpcs, mask,
    //    metric weight, phrase flag) — the inputs L5 units need that the L4 carry
    //    does not hold (by design; the cadence detector's per-voice-note channel). ─
    struct SliceCtx {
        std::vector<analysis::CadenceVoiceNote> notes;  // per-voice sounding notes
        std::vector<int> noteTpcs;                       // notated spellings (Ger6↔V7)
        uint16_t pcMask = 0;                             // sounding pitch classes
        double metricWeight = 1.0;
        bool endsPhrase = false;
        bool isFinalBar = false;
    };
    std::vector<SliceCtx> ctx(slices.size());
    for (size_t i = 0; i < slices.size(); ++i) {
        const int s = slices[i].start, e = slices[i].end;
        SliceCtx& c = ctx[i];
        c.metricWeight = sh::regionMetricWeightForOnsetTick(score, s);
        // The phrase flag reads the L1.5 picked set, a PROXY for L3's principal phrase
        // ends (L3-S10), which are not built (L3-S8 to S14). The cadence detector admits
        // a cadence only where this flag is set (its phrase gate, functioncadence.cpp), so
        // the cadences this dump publishes are placed by the proxy too, not by L3's
        // principal cadence reading (L3-S19) (audit F-7.4-2, F-7.4-3).
        auto pb = phraseTicks.lower_bound(s);
        c.endsPhrase = (pb != phraseTicks.end() && *pb < e);
        c.isFinalBar = (e >= lastTick && lastTick > 0);
        for (const NoteEvent* ne : model.overlapping(s, e)) {
            if (!ne->plays || !ne->visible || !ne->staffEligible) { continue; }
            if (excludeStaves.count(static_cast<size_t>(ne->staff))) { continue; }
            analysis::CadenceVoiceNote vn; vn.voice = ne->voice; vn.pitch = ne->pitch;
            c.notes.push_back(vn);
            if (ne->tpc >= 0) { c.noteTpcs.push_back(ne->tpc); }
            c.pcMask |= static_cast<uint16_t>(1u << (((ne->pitch % 12) + 12) % 12));
        }
    }

    auto candQuality = [](const cs::ChordSliceCandidate& c) { return c.quality; };
    auto isCommitted = [&](size_t i) {
        return decoded[i].hasChord
            && decoded[i].decision != cs::SliceDecision::Abstain;
    };

    // ── L5 Step 2 — the cadence stream (key-agnostic; reads the seventh from the
    //    per-voice notes, so cadence/modulation are FULLY faithful to the pitch). ─
    // The detector pairs ADJACENT events (events[i]→events[i+1]) — it expects "the
    // committed-chord stream of a region" (§5.0). On the per-slice substrate the
    // committed chords are separated by thin/abstain slices, so we feed the COMMITTED
    // subsequence (Commit/Inherit), matching the legacy region substrate's chord
    // stream; the returned cadences carry TICKS, mapped back to slices below.
    std::vector<analysis::CadenceEvent> events;
    events.reserve(slices.size());
    for (size_t i = 0; i < slices.size(); ++i) {
        if (!isCommitted(i)) { continue; }
        analysis::CadenceEvent ev;
        ev.rootPc  = decoded[i].chosen.rootPc;
        ev.quality = decoded[i].chosen.quality;
        ev.bassPc  = decoded[i].chosen.bassPc;
        ev.notes = ctx[i].notes;
        ev.metricWeight = ctx[i].metricWeight;
        ev.startTick = slices[i].start;
        ev.endTick = slices[i].end;
        ev.endsPhrase = ctx[i].endsPhrase;
        ev.isFinalBar = ctx[i].isFinalBar;
        events.push_back(ev);
    }
    const std::vector<analysis::FunctionalCadence> cadences =
        analysis::detectFunctionalCadences(events);

    // ── L5 Step 4 — tonicization vs modulation + the §5.4 §8 recompute ──
    // Build the key-agnostic region stream (one CadenceRegionInput per slice) and
    // run the established substrate; then FIRE the §5.4 confidence-weighted forward
    // recompute (the §8 mechanism) per confirmed modulation, recording the committed
    // local key per slice via the injected reread callback.
    // Committed subsequence (same rationale as the cadence stream: the local-key
    // detector grows contiguous runs of committed chords; thin/abstain slices would
    // break the runs). Spans carry ticks; the recompute maps them back to slices.
    std::vector<analysis::CadenceRegionInput> cadRegions;
    cadRegions.reserve(slices.size());
    for (size_t i = 0; i < slices.size(); ++i) {
        if (!isCommitted(i)) { continue; }
        analysis::CadenceRegionInput cr;
        cr.startTick = slices[i].start;
        cr.endTick = slices[i].end;
        cr.rootPc = decoded[i].chosen.rootPc;
        cr.quality = candQuality(decoded[i].chosen);
        cr.pitchClassMask = ctx[i].pcMask;
        cr.endsPhrase = ctx[i].endsPhrase;
        cadRegions.push_back(cr);
    }
    const std::vector<analysis::ModulationDecision> mods =
        analysis::detectAndDecideModulations(cadRegions, cadences, homeFifths);

    // Per-slice local key (default = home); the §5.4 recompute commits the confirmed
    // modulations onto the affected slice range.
    std::vector<int>  localTonic(slices.size(), homeTonicPc);
    std::vector<bool> localMinor(slices.size(), homeMinor);
    // The F-A bar's θ: the engine's default unless --param-override moved it (H-7.18-16).
    analysis::ModulationParams modulationParams = analysis::kDefaultModulationParams;
    modulationParams.override.baseBar = gModulationOverrideBaseBar;
    modulationParams.override.confidenceScale = gModulationOverrideConfidenceScale;
    analysis::OnePassClosure closure;
    int recomputeFired = 0, recomputeSlices = 0, keyDecisionId = 1;
    // Per modulation, for --fullspine-fire-trace (audit F-7.18-7): whether the §5.4 override was
    // tested on it (a modulation that overlaps a slice) and what modulationRecompute returned.
    std::vector<char> modOverrideTested(mods.size(), 0);
    std::vector<analysis::ModulationRecomputeResult> modOverrideResult(mods.size());
    for (size_t mi = 0; mi < mods.size(); ++mi) {
        const analysis::ModulationDecision& md = mods[mi];
        if (!md.isModulation) { continue; }
        int first = -1, last = -1;
        for (size_t i = 0; i < slices.size(); ++i) {
            if (slices[i].start < md.endTick && slices[i].end > md.startTick) {
                if (first < 0) { first = static_cast<int>(i); }
                last = static_cast<int>(i);
            }
        }
        if (first < 0) { continue; }
        auto reread = [&](int sliceId, int newTonic, bool newMinor) {
            if (sliceId >= 0 && sliceId < static_cast<int>(slices.size())) {
                localTonic[static_cast<size_t>(sliceId)] = newTonic;
                localMinor[static_cast<size_t>(sliceId)] = newMinor;
            }
        };
        const analysis::ModulationRecomputeResult rr = analysis::modulationRecompute(
            md, homeConf, first, last, reread, closure, keyDecisionId++, modulationParams);
        if (rr.fired) { ++recomputeFired; recomputeSlices += (rr.slicesReread > 0 ? rr.slicesReread : 0); }
        modOverrideTested[mi] = 1;
        modOverrideResult[mi] = rr;
    }

    // ── L5 Step 3 — the RESOLVER + the §5.5 case-4 fine-grain OVERRIDE (headline) ─
    std::vector<analysis::FunctionSlice> funcSlices(slices.size());
    for (size_t i = 0; i < slices.size(); ++i) {
        analysis::FunctionSlice& fs = funcSlices[i];
        fs.chord.rootPc = decoded[i].hasChord ? decoded[i].chosen.rootPc : -1;
        fs.chord.quality = decoded[i].hasChord ? decoded[i].chosen.quality : ChordQuality::Unknown;
        fs.committed = isCommitted(i);
        fs.metricWeight = ctx[i].metricWeight;
        fs.startTick = slices[i].start;
        fs.endTick = slices[i].end;
        fs.decision = decoded[i].decision;
        fs.openQuestion = decoded[i].openQuestion;
        fs.alternatives = decoded[i].alternatives;
        fs.confidence = decoded[i].confidenceModel;
        // The committed slice's FULL identity — the resolver emits this VERBATIM on the
        // pass-through path (carry-fix 2), so the committed bass/inversion + the carried
        // extensions survive to finalReadingOf/the formatter instead of a bare re-derivation.
        fs.chosen = decoded[i].chosen;
    }
    analysis::ResolverKey rkey;
    rkey.keyFifths = homeFifths; rkey.keyMode = homeMode; rkey.tonicPc = homeTonicPc;
    // EG-2 G3 (probe arm): the §5.5 case-4 fine-grain override is measured net-harmful
    // (−756) and is a Tier-1 armed trap; the probe measures decoder carry + argmax MINUS
    // the override. We disable it via the EXISTING dormant θ — raising the override bar
    // (baseBar) impassably high so overrides() is always false and attemptFineGrainOverride
    // returns before any mutation/forwardRecompute (functionresolver.cpp:468-469). Phase-1
    // abstain resolution is untouched. Default (noFineGrainOverride=false) = the as-built
    // override live, byte-identical to the prior E0 dump. The F-B bar's θ is the engine's
    // default unless --param-override moved it (H-7.18-16); --fullspine-no-override wins.
    analysis::FunctionResolverParams resolverParams;   // = kDefaultFunctionResolverParams
    resolverParams.override.baseBar = gFineGrainOverrideBaseBar;
    resolverParams.override.confidenceScale = gFineGrainOverrideConfidenceScale;
    if (noFineGrainOverride) {
        resolverParams.override.baseBar = kImpassableOverrideBar;   // impassable ⇒ override never fires
    }
    const analysis::ResolverResult res =
        analysis::resolveCarriedReadings(funcSlices, cadences, rkey, resolverParams);

    // --fullspine-fire-trace (audit H-7.18-8): the same resolver over the same slices with the
    // fine-grain override impassable, so no fire happens: its readings are Phase 1's, the readings
    // every fire's forward recompute starts from. The fires' whole effect is read against them.
    analysis::FunctionResolverParams noFireParams = resolverParams;
    noFireParams.override.baseBar = kImpassableOverrideBar;
    const analysis::ResolverResult resNoFire = emitFireTrace
        ? analysis::resolveCarriedReadings(funcSlices, cadences, rkey, noFireParams)
        : analysis::ResolverResult{};

    // The per-unit chord identity a resolver result gives: its reading is the committed
    // chord for an unchanged commit, the corrected reading on an override, or the selected
    // reading on a resolved abstain. Read for `res` (the dump's readings) and, under the
    // fire trace, for `resNoFire`, by the same rules.
    auto readingIn = [&](const analysis::ResolverResult& r, size_t i) -> cs::ChordSliceCandidate {
        if (i < r.readings.size()) {
            const analysis::ResolvedReading& rr = r.readings[i];
            if (rr.reading.rootPc >= 0) { return rr.reading; }
        }
        return decoded[i].chosen;
    };
    auto hasChordIn = [&](const analysis::ResolverResult& r, size_t i) -> bool {
        // A committed/inherited slice, or an abstain the resolver resolved.
        if (isCommitted(i)) { return true; }
        if (i < r.readings.size() && r.readings[i].resolved && !r.readings[i].openMark) {
            return r.readings[i].reading.rootPc >= 0;
        }
        return false;
    };
    auto openMarkIn = [&](const analysis::ResolverResult& r, size_t i) -> bool {
        return i < r.readings.size() && r.readings[i].openMark;
    };
    // The FINAL per-unit chord identity (post-resolver).
    auto finalReadingOf = [&](size_t i) -> cs::ChordSliceCandidate { return readingIn(res, i); };
    auto unitHasChord = [&](size_t i) -> bool { return hasChordIn(res, i); };
    auto unitOpenMark = [&](size_t i) -> bool {
        return openMarkIn(res, i);
    };
    // The internally-consistent local-key triple for slice i (preserving the EXACT
    // home key — incl. a non-Aeolian home mode — where unmodulated).
    auto localKeyFifths = [&](size_t i) -> int {
        return (localTonic[i] == homeTonicPc && localMinor[i] == homeMinor)
             ? homeFifths : fsFifthsForTonic(localTonic[i], localMinor[i]);
    };
    auto localKeyMode = [&](size_t i) -> analysis::KeySigMode {
        return (localTonic[i] == homeTonicPc && localMinor[i] == homeMinor)
             ? homeMode
             : (localMinor[i] ? analysis::KeySigMode::Aeolian : analysis::KeySigMode::Ionian);
    };

    // The next committed/resolved root (the applied-resolution target — §5.6).
    auto nextRootOf = [&](size_t i) -> int {
        for (size_t j = i + 1; j < slices.size(); ++j) {
            if (unitHasChord(j)) { return finalReadingOf(j).rootPc; }
        }
        return -1;
    };

    // ── L5 Step 5 (relational) + Step 6 (§7 output assembly) ──
    std::vector<analysis::FunctionUnitAssembly> units(slices.size());
    std::vector<analysis::RelationalLabel> relLabels(slices.size());
    for (size_t i = 0; i < slices.size(); ++i) {
        analysis::FunctionUnitAssembly& u = units[i];
        u.startTick = slices[i].start;
        u.endTick = slices[i].end;
        u.committed = unitHasChord(i);
        u.openMark = unitOpenMark(i);
        u.resolverConfidence = (i < res.readings.size()) ? res.readings[i].functionConfidence : 0.0;

        if (unitHasChord(i)) {
            const cs::ChordSliceCandidate fr = finalReadingOf(i);
            // The FAITHFUL identity — root/quality/bass PLUS the L4→L5 carried extension
            // identity (the carry-fix): real extensions on the committed chord (fr is a
            // committed/inherited chosen → extensionsKnown), honest 0 where a resolver-
            // selected alternative was honest-carried. We carry EXACTLY what SliceChord holds.
            analysis::ChordIdentity id;
            id.rootPc = fr.rootPc; id.rootTpc = fr.rootTpc;
            id.bassPc = fr.bassPc; id.bassTpc = fr.bassTpc;
            id.quality = fr.quality; id.tiePriority = fr.tiePriority;
            id.extensions = fr.extensions; id.naturalFifthPresent = fr.naturalFifthPresent;
            u.committedIdentity = id;
            u.chord.rootPc = fr.rootPc; u.chord.quality = fr.quality;

            analysis::RelationalLabelInput in;
            in.identity = id;
            in.keyFifths = localKeyFifths(i);   // consistent with keyTonicPc/keyMode below
            in.keyMode = localKeyMode(i);
            in.keyTonicPc = localTonic[i];
            in.nextRootPc = nextRootOf(i);
            in.pitchClassMask = ctx[i].pcMask;
            in.noteTpcs = ctx[i].noteTpcs;
            relLabels[i] = analysis::classifyRelationalLabel(in);
        }
        u.relational = relLabels[i];
    }
    const analysis::FunctionLayerOutput out5 = analysis::assembleFunctionOutput(
        units, cadences, mods, homeTonicPc, homeMinor);

    // ── The emission's score reads, taken BEFORE the legacy call below: where each slice
    //    starts (measure number and beat). After that call nothing reads the score. ──
    std::vector<SliceStartPosition> slicePos(slices.size());
    for (size_t i = 0; i < slices.size(); ++i) {
        slicePos[i] = sliceStartPosition(score, slices[i].start);
    }

    // ── Wall-time B: the LEGACY production spine (the G3 envelope baseline) ──
    // Timed LAST, for its wall time only; its regions are discarded. Whether analyzeScore
    // changes the score it is given is not established, so the dump is insulated from it
    // by order, and the false-negative paths are these: every analysis value the dump
    // writes is computed above; the score reads the emission needs (slicePos) are taken
    // above; what runs after it (the JSON formatting with its name helpers, keyName,
    // candidateChordSymbol, the L6 grouping and the progression recognition) takes as
    // input only values computed above. The two wall times themselves differ from run to
    // run.
    const auto tLeg0 = Clock::now();
    const std::vector<AnalyzedRegion> legacyRegions =
        analyzeScore(score, excludeStaves, keyPrefs, chordPrefs, sectionLevel);
    const double legacyMs = ms(tLeg0, Clock::now());
    (void)legacyRegions;   // graded from the flag-OFF corpus; timed here only

    // ── Emit the .ours.json (STANDARD regions[] shape + E0 fields) ──
    // Carry-fix telemetry (report §4-A / E0′): the chosen committed chord is ALWAYS a full
    // extraction (extensionsKnown), so committedExtUnknown should be 0; alternatives split
    // known (matched an analyzeChord result cell) vs honest-carry (not obtainable → 0/false).
    long long committedCount = 0, abstainCount = 0, openMarkCount = 0, overrodeCount = 0;
    long long committedExtKnown = 0, committedExtUnknown = 0, altExtKnown = 0, altExtUnknown = 0;
    for (size_t i = 0; i < decoded.size(); ++i) {
        if (isCommitted(i)) { ++committedCount; }
        else { ++abstainCount; }
        if (unitOpenMark(i)) { ++openMarkCount; }
        if (i < res.readings.size() && res.readings[i].overrodeCommit) { ++overrodeCount; }
        if (unitHasChord(i)) {
            if (finalReadingOf(i).extensionsKnown) { ++committedExtKnown; } else { ++committedExtUnknown; }
        }
        for (const cs::ChordSliceCandidate& alt : decoded[i].alternatives) {
            if (alt.extensionsKnown) { ++altExtKnown; } else { ++altExtUnknown; }
        }
    }

    // --fullspine-fire-trace (audit H-7.18-8): the slices the fine-grain fires re-resolve, and
    // those whose reading the fires changed. A fire re-reads every abstained slice after it
    // (attemptFineGrainOverride's forward recompute, functionresolver.cpp), so an abstained slice
    // after the first fire is re-resolved; it is changed when its reading (chord or none, root,
    // quality, open mark) differs from the reading without any fire (resNoFire).
    std::vector<char> reresolvedAfterFire(decoded.size(), 0);
    std::vector<char> changedByFire(decoded.size(), 0);
    long long reresolvedAfterFireCount = 0, changedByFireCount = 0;
    if (emitFireTrace) {
        bool afterFire = false;
        for (size_t i = 0; i < decoded.size(); ++i) {
            if (afterFire && decoded[i].decision == cs::SliceDecision::Abstain) {
                reresolvedAfterFire[i] = 1;
                ++reresolvedAfterFireCount;
                const bool has = unitHasChord(i);
                const cs::ChordSliceCandidate fr = finalReadingOf(i);
                const cs::ChordSliceCandidate nf = readingIn(resNoFire, i);
                if (has != hasChordIn(resNoFire, i) || unitOpenMark(i) != openMarkIn(resNoFire, i)
                    || (has && (fr.rootPc != nf.rootPc || fr.quality != nf.quality))) {
                    changedByFire[i] = 1;
                    ++changedByFireCount;
                }
            }
            if (i < res.readings.size() && res.readings[i].overrodeCommit) {
                afterFire = true;
            }
        }
    }

    std::ostringstream os;
    os << "{\n";
    os << "  \"source\": \"" << jsonEscape(stem) << "\",\n";
    os << "  \"preset\": \"" << jsonEscape(presetName) << "\",\n";
    os << "  \"analysisPath\": \"fullspine\",\n";
    os << "  \"detectedKey\": \"" << jsonEscape(keyName(homeFifths, homeMode)) << "\",\n";
    os << "  \"keyConfidence\": " << fmtDouble(homeConf) << ",\n";
    os << "  \"homeTonicPc\": " << homeTonicPc << ",\n";
    os << "  \"homeMinor\": " << (homeMinor ? "true" : "false") << ",\n";
    os << "  \"slicesTotal\": " << slices.size() << ",\n";
    os << "  \"committedUnits\": " << committedCount << ",\n";
    os << "  \"abstainUnits\": " << abstainCount << ",\n";
    os << "  \"openMarkUnits\": " << openMarkCount << ",\n";
    os << "  \"overrodeCommits\": " << overrodeCount << ",\n";
    os << "  \"committedExtKnown\": " << committedExtKnown << ",\n";
    os << "  \"committedExtUnknown\": " << committedExtUnknown << ",\n";
    os << "  \"altExtKnown\": " << altExtKnown << ",\n";
    os << "  \"altExtUnknown\": " << altExtUnknown << ",\n";
    os << "  \"modulationsConfirmed\": " << recomputeFired << ",\n";
    os << "  \"modulationSlicesReread\": " << recomputeSlices << ",\n";
    if (emitFireTrace) {
        os << "  \"reresolvedAfterFireUnits\": " << reresolvedAfterFireCount << ",\n";
        os << "  \"changedByFireUnits\": " << changedByFireCount << ",\n";
    }
    os << "  \"wallTimeLegacyMs\": " << fmtDouble(legacyMs, 3) << ",\n";
    os << "  \"wallTimeDecodeMs\": " << fmtDouble(decodeMs, 3) << ",\n";

    // L6 punctuation-span oracle (metric 1): the L1.5 boundary-detector picked set
    // (phraseProfile.pickedTicks, read above as `phraseTicks`) exposed verbatim
    // as ticks — OUR boundary ticks for the punctuation-span-boundary P/R metric.
    // A PROXY (audit F-7.4-2): M-S47 grades L3's principal phrase reading — its phrase
    // ends and phrase beginnings apart, a position at the piece's start or end instant
    // counted on neither side (M-S47 (a), (c)) — and that reading is not built (L3-S8 to
    // S14). This set pools ends and beginnings, and can hold the piece's end tick (it
    // does on bwv227.7). compare_l6_oracle grades it as the proxy.
    // Diagnostic-only, additive to the --dump-fullspine output; the standard
    // .ours.json (writeJson) path is byte-identical, so the BIR gate is unaffected.
    os << "  \"phraseBoundaryTicks\": [";
    { bool f = true; for (int t : phraseTicks) { os << (f ? "" : ", ") << t; f = false; } }
    os << "],\n";

    // C1 L1.5 reliability: the graded texture profile (candidate tick + raw strength),
    // parallel arrays. Additive to the (default-off) fullspine dump — production
    // byte-identical by construction. Un-normalized; the harness max-normalizes per
    // profile (contract §3 "max-normalised per profile → [0,1]").
    os << "  \"phraseTextureTicks\": [";
    for (size_t i = 0; i < phraseProfile.textureTicks.size(); ++i) {
        os << (i ? ", " : "") << phraseProfile.textureTicks[i];
    }
    os << "],\n";
    os << "  \"phraseTextureStrength\": [";
    for (size_t i = 0; i < phraseProfile.textureStrength.size(); ++i) {
        os << (i ? ", " : "") << fmtDouble(phraseProfile.textureStrength[i], 6);
    }
    os << "],\n";

    // C1 L1.5 spike-vs-surface split (Stage-5 Phase 3 Task B): the eligible-voice
    // count. The harness classifies a candidate tick as a marker spike iff its raw
    // strength exceeds the max possible surface strength (= numVoices * sumWeights),
    // since a spike adds spikeCeilingFactor * numVoices * sumWeights > numVoices * sumWeights
    // (phraseboundaryview.h §4.2). Additive to the (default-off) fullspine dump —
    // production byte-identical.
    os << "  \"phraseNumVoices\": " << phraseProfile.perVoice.size() << ",\n";

    // The detected cadences: admitted only at the proxy phrase ends above (the per-slice
    // phrase flag), so their places are the proxy's, not L3's principal cadence
    // reading (L3-S19), which is not built (audit F-7.4-3).
    os << "  \"cadences\": [";
    for (size_t i = 0; i < cadences.size(); ++i) {
        const analysis::FunctionalCadence& c = cadences[i];
        os << (i ? ", " : "")
           << "{ \"type\": \"" << fsCadenceTypeName(c.type) << "\""
           << ", \"approachTick\": " << c.approachTick
           << ", \"arrivalTick\": " << c.arrivalTick
           << ", \"tonicPc\": " << c.tonicPc
           << ", \"minorMode\": " << (c.minorMode ? "true" : "false")
           << ", \"tonicVote\": " << fmtDouble(c.tonicVote, 4) << " }";
    }
    os << "],\n";

    os << "  \"modulations\": [";
    for (size_t i = 0; i < mods.size(); ++i) {
        const analysis::ModulationDecision& m = mods[i];
        os << (i ? ", " : "")
           << "{ \"startTick\": " << m.startTick << ", \"endTick\": " << m.endTick
           << ", \"tonicPc\": " << m.tonicPc << ", \"minorMode\": " << (m.minorMode ? "true" : "false")
           << ", \"isHomeKey\": " << (m.isHomeKey ? "true" : "false")
           << ", \"cadenceConfirmed\": " << (m.cadenceConfirmed ? "true" : "false")
           << ", \"cadentialWeight\": " << fmtDouble(m.cadentialWeight, 4)   // D-FS §5.4 contradiction quantity
           << ", \"isModulation\": " << (m.isModulation ? "true" : "false");
        if (emitFireTrace) {
            // The §5.4 override decision on this modulation (audit F-7.18-7): this list is the
            // modulation detector's, written before that test, so whether the override was tested
            // and fired is published beside it, with the quantities it compared (the cadential
            // weight at full precision, the home-key confidence modulationRecompute was given) and
            // the bar it compared them by (overrideBar, the engine's one rule, at this run's θ).
            os << ", \"overrideTested\": " << (modOverrideTested[i] ? "true" : "false")
               << ", \"overrideFired\": " << (modOverrideResult[i].fired ? "true" : "false")
               << ", \"overrideContradiction\": " << fmtDouble(m.cadentialWeight, 17)
               << ", \"overrideIncumbentConfidence\": " << fmtDouble(homeConf, 17)
               << ", \"overrideBar\": " << fmtDouble(analysis::overrideBar(homeConf, modulationParams.override), 17)
               << ", \"overrideSlicesReread\": " << modOverrideResult[i].slicesReread;
        }
        os << " }";
    }
    os << "],\n";

    os << "  \"regions\": [";
    bool firstReg = true;
    for (size_t i = 0; i < decoded.size(); ++i) {
        const int s = slices[i].start, e = slices[i].end;
        const bool hasChord = unitHasChord(i);
        const cs::ChordSliceCandidate fr = finalReadingOf(i);
        const int rootPc = hasChord ? fr.rootPc : -1;
        const int bassPc = hasChord ? fr.bassPc : -1;
        const bool bassIsRoot = hasChord && fr.bassIsRoot();
        const std::string rn = (i < out5.units.size()) ? out5.units[i].romanNumeral : std::string();
        const std::string chordSym = hasChord ? candidateChordSymbol(fr, homeFifths) : std::string();

        const int measureNumber = slicePos[i].measureNumber;   // read before the legacy call
        const double beat = slicePos[i].beat;
        const double duration = static_cast<double>(e - s) / Constants::DIVISION;

        const analysis::ResolvedReading rr =
            (i < res.readings.size()) ? res.readings[i] : analysis::ResolvedReading{};
        const analysis::FunctionConfidence fc =
            (i < out5.units.size()) ? out5.units[i].confidence : analysis::FunctionConfidence{};

        os << (firstReg ? "\n    " : ",\n    ");
        firstReg = false;
        os << "{ \"measureNumber\": " << measureNumber
           << ", \"beat\": " << fmtDouble(beat, 4)
           << ", \"startTick\": " << s << ", \"endTick\": " << e
           << ", \"duration\": " << fmtDouble(duration, 4)
           << ", \"rootPitchClass\": " << rootPc
           << ", \"bassPitchClass\": " << bassPc
           // The slice's sounding pitch-class set (= ctx[i].pcMask, the same semantic as the
           // standard path's `pitchClassSet` = r.pcMask). Required by the a8 robust-unit grader's
           // cell_class() symmetric-sonority test (dim7/aug/whole-tone/share-tone → class-(a));
           // without it every root-fail would misclassify as class-(b). Deterministic (sounding
           // pcs, no analysis decision). Additive to the default-off fullspine dump.
           << ", \"pitchClassSet\": " << ctx[i].pcMask
           << ", \"bassIsRoot\": " << (bassIsRoot ? "true" : "false")
           << ", \"quality\": \"" << (hasChord ? qualityToString(fr.quality) : "Unknown") << "\""
           << ", \"chordSymbol\": \"" << jsonEscape(chordSym) << "\""
           << ", \"romanNumeral\": \"" << jsonEscape(rn) << "\""
           << ", \"key\": \"" << jsonEscape(keyName(localKeyFifths(i), localKeyMode(i))) << "\""
           << ", \"keyConfidence\": " << fmtDouble(homeConf)
           << ", \"localTonicPc\": " << localTonic[i]
           << ", \"localMinor\": " << (localMinor[i] ? "true" : "false")
           // ── E0 fields (extra keys the standard loaders ignore) ──
           << ", \"l4Decision\": \"" << fsSliceDecisionName(decoded[i].decision) << "\""
           << ", \"l4RootPc\": " << (decoded[i].hasChord ? decoded[i].chosen.rootPc : -1)
           << ", \"l4Uncertain\": " << (decoded[i].uncertain ? "true" : "false")
           << ", \"l4Composite\": " << fmtDouble(decoded[i].confidenceModel.composite, 4)
           << ", \"l4Margin\": " << fmtDouble(decoded[i].confidenceModel.margin, 4)
           << ", \"l4Sufficiency\": " << fmtDouble(decoded[i].confidenceModel.sufficiency, 4)
           << ", \"l4Cleanliness\": " << fmtDouble(decoded[i].confidenceModel.membershipCleanliness, 4)
           << ", \"openQuestion\": \"" << fsOpenQuestionName(decoded[i].openQuestion.question) << "\""
           << ", \"ambiguityKind\": \"" << fsAmbiguityKindName(decoded[i].openQuestion.ambiguity) << "\""
           << ", \"l5Resolved\": " << (rr.resolved ? "true" : "false")
           << ", \"l5OverrodeCommit\": " << (rr.overrodeCommit ? "true" : "false")
           << ", \"l5OpenMark\": " << (rr.openMark ? "true" : "false")
           // Stage-5 §15-13 population diagnostic (fitter §4.4 family 4): the §5.5
           // licensing arms (Transition/ShareTone) found BOTH readings licensed into the
           // established next function — the both-licensed fall-through the §15-13
           // preference-among-licensed weight would act on. Additive; default-off dump
           // only (production .ours.json byte-identical — this path is --dump-fullspine).
           << ", \"l5BothLicensed\": " << (rr.bothLicensed ? "true" : "false")
           << ", \"l5Basis\": \"" << fsResolutionBasisName(rr.basis) << "\""
           << ", \"l5Role\": \"" << ((i < out5.units.size()) ? relationalRoleName(out5.units[i].relationalRole) : "None") << "\""
           << ", \"l5CadenceVoteWeight\": " << fmtDouble(fc.cadenceVoteWeight, 4)
           << ", \"l5LicensedFit\": " << fmtDouble(fc.licensedProgressionFit, 4)
           << ", \"l5NextBestMargin\": " << fmtDouble(fc.nextBestMargin, 4)
           << ", \"l5Combined\": " << fmtDouble(fc.combined, 4)
           << ", \"l5CombinedBoundary\": " << fmtDouble(fc.combinedBoundary, 6)   // D-L5a boundary form ∈ [0,1)
           // D-FS frame-scale evidence (Stage-5): the §5.5 contradiction (bestPlaus-committedPlaus),
           // carried on the resolver's functionConfidence when the fine-grain override fired.
           << ", \"l5OverrideContradiction\": " << fmtDouble((rr.overrodeCommit ? rr.functionConfidence : 0.0), 4)
           << ", \"l4ChosenExtensions\": " << (hasChord ? static_cast<long long>(fr.extensions) : 0)
           << ", \"l4ChosenExtKnown\": " << (hasChord && fr.extensionsKnown ? "true" : "false")
           << ", \"openMark\": " << (unitOpenMark(i) ? "true" : "false");
        if (emitFireTrace) {
            // H-7.18-8: the reading without any fine-grain fire (resNoFire, by the same rules as
            // the fields above), whether a fire re-resolved this slice, whether the fires changed
            // its reading, and, on a committed slice (the only kind the override tests), the bar
            // the override compared its contradiction with (overrideBar of the L4 composite).
            const bool nfHas = hasChordIn(resNoFire, i);
            const cs::ChordSliceCandidate nf = readingIn(resNoFire, i);
            os << ", \"l5NoOverrideRootPitchClass\": " << (nfHas ? nf.rootPc : -1)
               << ", \"l5NoOverrideQuality\": \"" << (nfHas ? qualityToString(nf.quality) : "Unknown") << "\""
               << ", \"l5NoOverrideOpenMark\": " << (openMarkIn(resNoFire, i) ? "true" : "false")
               << ", \"l5ReresolvedAfterFire\": " << (reresolvedAfterFire[i] ? "true" : "false")
               << ", \"l5ChangedByFire\": " << (changedByFire[i] ? "true" : "false")
               << ", \"l5OverrideBar\": ";
            if (decoded[i].decision == cs::SliceDecision::Commit) {
                os << fmtDouble(analysis::overrideBar(decoded[i].confidenceModel.composite,
                                                      resolverParams.override), 17);
            } else {
                os << "null";
            }
        }

        os << ", \"alternatives\": [";
        for (size_t a = 0; a < decoded[i].alternatives.size(); ++a) {
            const cs::ChordSliceCandidate& alt = decoded[i].alternatives[a];
            os << (a ? ", " : "")
               << "{ \"rootPitchClass\": " << alt.rootPc
               << ", \"bassPitchClass\": " << alt.bassPc
               << ", \"quality\": \"" << qualityToString(alt.quality) << "\""
               << ", \"bassIsRoot\": " << (alt.bassIsRoot() ? "true" : "false")
               << ", \"extensions\": " << static_cast<long long>(alt.extensions)
               << ", \"extKnown\": " << (alt.extensionsKnown ? "true" : "false")
               << ", \"score\": " << fmtDouble(alt.score, 5) << " }";
        }
        os << "] }";
    }
    os << (decoded.empty() ? "]" : "\n  ]");

    // ── L6 GROUPING (dormant, --dump-l6) — additive block: the flat grouping
    //    structure assembled from THIS spine's L1.5 boundaries + L5 cadences +
    //    per-slice local-key track. Whole-score analysis → true score edges (no
    //    selection clip). Byte-identical fullspine output when emitL6 == false. ──
    if (emitL6) {
        namespace g6 = mu::composing::analysis::grouping;
        std::vector<g6::GroupingUnit> gunits;
        gunits.reserve(slices.size());
        for (size_t i = 0; i < slices.size(); ++i) {
            g6::GroupingUnit gu;
            gu.startTick = slices[i].start;
            gu.endTick = slices[i].end;
            gu.localTonicPc = localTonic[i];
            gu.localMinorMode = localMinor[i];
            gu.keyConfidence = homeConf;          // the declared L3/L5 home-key confidence [0,1]
            gu.openMark = unitOpenMark(i);
            gunits.push_back(gu);
        }
        std::vector<g6::BoundaryInput> gbounds;
        gbounds.reserve(phraseTicks.size());
        for (int t : phraseTicks) { g6::BoundaryInput b; b.tick = t; gbounds.push_back(b); }
        g6::AnalyzedSpan gspan;
        gspan.startTick = slices.empty() ? 0 : slices.front().start;
        gspan.endTick = lastTick;
        gspan.startIsSelectionEdge = false;
        gspan.endIsSelectionEdge = false;
        const g6::GroupingLayerOutput l6 =
            g6::assembleGrouping(gunits, gbounds, cadences, gspan);
        os << ",\n" << fsGroupingJson(l6);
    }

    // ── PROGRESSION RECOGNITION (dormant, --dump-progressions) — additive block:
    //    the recognition consumer's output over THIS spine's committed progression
    //    (the chord-bearing slices, each with its L4 committed reading + local key +
    //    composite confidence + ranked alternatives). Runs recognizeProgressions with
    //    the equal seed (no preset→idiom-weights map is wired) and the default params
    //    (the firewall). Read-only; byte-identical fullspine output when
    //    emitProgressions == false. ──
    if (emitProgressions) {
        namespace pr = mu::composing::analysis::progression;
        pr::CommittedProgression cprog;
        cprog.reserve(slices.size());
        for (size_t i = 0; i < slices.size(); ++i) {
            if (!unitHasChord(i)) {
                continue;  // no committed chord at this slice — not a progression position
            }
            const cs::ChordSliceCandidate fr = finalReadingOf(i);
            pr::CommittedChord cc;
            cc.chord.rootPc = fr.rootPc;
            cc.chord.bassPc = fr.bassPc;
            cc.chord.quality = fr.quality;
            cc.chord.extensions = fr.extensions;
            cc.chord.localTonicPc = localTonic[i];
            cc.chord.localMinorMode = localMinor[i];
            cc.startTick = slices[i].start;
            cc.endTick = slices[i].end;
            cc.committed = !decoded[i].uncertain;   // §0: an L4 Commit/Inherit vs an abstain
            cc.compositeConfidence = decoded[i].confidenceModel.composite;
            for (const cs::ChordSliceCandidate& alt : decoded[i].alternatives) {
                cc.rankedCandidates.push_back(
                    pr::CandidateReading{ alt.rootPc, alt.quality, alt.extensions, alt.score });
            }
            cprog.push_back(std::move(cc));
        }
        const analysis::HarmonicVocabulary vocab;   // the in-code catalog (dormant, cheap)
        const pr::ProgressionRecognitionOutput rec = pr::recognizeProgressions(cprog, vocab);

        os << ",\n  \"progressions\": {\n";
        os << "    \"positions\": " << cprog.size() << ",\n";
        os << "    \"weights\": [";
        for (size_t k = 0; k < rec.weights.size(); ++k) {
            os << (k ? ", " : "") << fmtDouble(rec.weights[k], 4);
        }
        os << "],\n";
        os << "    \"schemaSpans\": [";
        for (size_t s = 0; s < rec.schemaSpans.size(); ++s) {
            const pr::ProgressionSchemaSpan& sp = rec.schemaSpans[s];
            os << (s ? ", " : "")
               << "{ \"name\": \"" << jsonEscape(sp.name) << "\""
               << ", \"idioms\": " << static_cast<int>(sp.idioms)
               << ", \"startTick\": " << sp.startTick << ", \"endTick\": " << sp.endTick
               << ", \"startIndex\": " << sp.startIndex << ", \"endIndex\": " << sp.endIndex
               << ", \"matchScore\": " << fmtDouble(sp.matchScore, 3)
               << ", \"priorStrength\": " << fmtDouble(sp.priorStrength, 4)
               << ", \"chordsOnly\": " << (sp.chordsOnly ? "true" : "false")
               << ", \"substitutedMembers\": " << sp.substitutedMembers.size() << " }";
        }
        os << "],\n";
        os << "    \"sequences\": [";
        for (size_t q = 0; q < rec.sequences.size(); ++q) {
            const pr::HarmonicSequence& hs = rec.sequences[q];
            os << (q ? ", " : "")
               << "{ \"name\": \"" << jsonEscape(hs.name) << "\""
               << ", \"transpositionStep\": " << hs.transpositionStep
               << ", \"repetitions\": " << hs.repetitions
               << ", \"startTick\": " << hs.startTick << ", \"endTick\": " << hs.endTick << " }";
        }
        os << "],\n";
        os << "    \"schemaSpanCount\": " << rec.schemaSpans.size() << ",\n";
        os << "    \"sequenceCount\": " << rec.sequences.size() << ",\n";
        os << "    \"abstainedFeatureCount\": " << rec.abstainedFeatures.size() << ",\n";
        os << "    \"overrideCount\": " << rec.overrides.size() << "\n";
        os << "  }";
    }

    os << "\n}\n";
    return os.str();
}

// ── Engage arc #12 (--dump-joint-probe) — the C3 joint key↔chord RE-DECODE probe ─
//
// READ-ONLY MEASUREMENT (mirrors --dump-fanout / --dump-fullspine). Exercises the
// EXISTING ChordSliceDecoder as a PURE re-decode function under L3's already-carried
// per-region key alternatives — the "faithful mechanism" cowork_joint_key_chord_design.md
// §2.2 names. It does NOT build the joint step (no beam, no wiring, no behavior change);
// it measures whether re-deciding the chord under alternative carried keys would improve
// root-correctness (the go/no-go), plus the true fire-rate and beam width (owed-1/3/4).
//
// Per production HarmonicRegion (carrying keyModeResult = the L3 argmax key,
// keyAlternatives = the carried candidate-key menu, keyConfidence = the D-L3a sequence
// margin), it re-decodes the chord under the argmax key AND under each carried alternative
// key via ChordSliceDecoder::decode (a pure fn of (slices, key)), and records the
// per-region duration-majority committed decoder root under each key. A Python harness
// (measure_joint_probe.py) matches each region to the DCML root and reports the benefit
// (corr/harm/neutral on the root FLIPS), the fire-rate, and the beam width.
//
// Emits the standard .ours.json region schema (so compare_analyses.load_analysis parses
// it for the DCML tick alignment) PLUS an additive per-region "probe" object. Called from
// a flag path that returns BEFORE the standard writeJson ⇒ the standard corpus is
// byte-identical by construction.
static std::string runJointProbe(
    Score* score, const std::string& stem, const std::string& presetName,
    const analysis::KeyModeAnalyzerPreferences& keyPrefs,
    const analysis::ChordAnalyzerPreferences& chordPrefs,
    const analysis::chordslice::ChordSliceDecoderPreferences& decoderPrefs,
    const std::set<size_t>& excludeStaves,
    bool emitJointKeyMenu = false)
{
    namespace cs = mu::composing::analysis::chordslice;
    namespace cra = mu::composing::analysis::region;
    namespace joint = mu::composing::analysis::joint;
    using mu::composing::analysis::notemodel::NoteModel;
    using mu::composing::analysis::slicing::Slice;
    using mu::composing::analysis::HarmonicRegion;

    // ── --joint-probe-key-menu (audit H-7.8-20): the JOINT arm's key menu ──
    // The regions and their carried keys below are the legacy region path's (analyzeRegions),
    // while the corpus a reader joins them to is the joint arm's. The joint arm carries no
    // per-region key alternatives (keyAlternatives is one of the record's deliberately excluded
    // fields, jointnotationrecord.h §3.6); its established key-uncertainty surface is the §3.3
    // group (i) key axis: the committed chord class re-scored under every scoreable key. It is
    // taken from the notation record of the one producer (produceNotationRecord: the fact adapter,
    // the embedded tables and selected weights, decodePiece at seg_cap 4, the decode
    // --joint-inference renders), with the same empty staff exclusion --joint-inference uses. It
    // is produced FIRST, before the legacy path runs: the producer reads the score through a
    // const pointer, while whether analyzeRegions changes the score it is given is not
    // established, so this order keeps the menu the joint arm's own.
    std::optional<joint::NotationRecordResult> jointRecord;
    if (emitJointKeyMenu) {
        jointRecord = joint::produceNotationRecord(score, stem, joint::AnalysisSpan::wholeScore());
    }

    // ── L1 + L2 for the decoder (the pure re-decode substrate; same as fullspine) ──
    const NoteModel model = NoteModel::build(score);
    const std::vector<Slice> slices = analysis::slicing::changePointSlices(model);

    // ── The production region stream (opts IDENTICAL to analyzeScore) — each region
    //    carries the L3 argmax key (keyModeResult), the carried key menu (keyAlternatives),
    //    and the D-L3a sequence-margin confidence (keyConfidence). ──
    const Segment* firstSegment = score->tick2segment(Fraction(0, 1), true, SegmentType::ChordRest);
    const Fraction startTick = firstSegment ? firstSegment->tick() : Fraction(0, 1);
    const Fraction endTick = score->endTick();
    cra::AnalyzeRegionsOptions opts;
    opts.granularity                  = analysis::HarmonicRegionGranularity::Smoothed;
    opts.onsetBoundaryThreshold       = analysis::kDefaultOnsetBoundaryThreshold;   // OI-135
    opts.excludeLookAheadOnDenseStart = true;
    opts.pass1MinDistinctPcsForCandidate = 1;
    const std::vector<HarmonicRegion> regions = cra::analyzeRegions(
        score, startTick, endTick, excludeStaves, chordPrefs, keyPrefs, opts);

    // ── The union of distinct carried keys (argmax ∪ alternatives, all regions) ──
    // key identity = (keySignatureFifths, mode). Decode ALL slices ONCE per distinct key
    // (the decoder is a pure fn; the per-slice ranking is context-free — decoder header).
    auto keyKey = [](int f, analysis::KeySigMode m) { return (static_cast<int>(m) * 64) + (f + 16); };
    std::map<int, KeyModeAnalysisResult> distinctKeys;
    auto addKey = [&](const KeyModeAnalysisResult& k) {
        distinctKeys.emplace(keyKey(k.keySignatureFifths, k.mode), k);
    };
    for (const HarmonicRegion& r : regions) {
        addKey(r.keyModeResult);
        for (const KeyModeAnalysisResult& alt : r.keyAlternatives) { addKey(alt); }
    }
    std::map<int, std::vector<cs::SliceChord>> decodedByKey;
    for (const auto& kv : distinctKeys) {
        decodedByKey[kv.first] = cs::ChordSliceDecoder::decode(
            slices, model, kv.second.keySignatureFifths, kv.second.mode,
            chordPrefs, decoderPrefs, excludeStaves);
    }

    // Duration-majority committed decoder root over [s,e) under key kk; *repSlice (if
    // non-null) = the committed slice contributing the majority root (for the carry read).
    auto majorityRoot = [&](int kk, int s, int e, int* repSlice) -> int {
        auto it = decodedByKey.find(kk);
        if (repSlice) { *repSlice = -1; }
        if (it == decodedByKey.end()) { return -1; }
        const std::vector<cs::SliceChord>& dec = it->second;
        std::map<int, long long> rootDur;
        for (size_t i = 0; i < slices.size() && i < dec.size(); ++i) {
            const long long ov = std::max(0, std::min(slices[i].end, e) - std::max(slices[i].start, s));
            if (ov <= 0) { continue; }
            if (!dec[i].hasChord || dec[i].decision == cs::SliceDecision::Abstain) { continue; }
            if (dec[i].chosen.rootPc < 0) { continue; }
            rootDur[dec[i].chosen.rootPc] += ov;
        }
        int bestRoot = -1; long long bestDur = -1;
        for (const auto& rd : rootDur) {
            if (rd.second > bestDur) { bestDur = rd.second; bestRoot = rd.first; }
        }
        if (repSlice && bestRoot >= 0) {
            long long repOv = -1;
            for (size_t i = 0; i < slices.size() && i < dec.size(); ++i) {
                const long long ov = std::max(0, std::min(slices[i].end, e) - std::max(slices[i].start, s));
                if (ov <= 0) { continue; }
                if (!dec[i].hasChord || dec[i].decision == cs::SliceDecision::Abstain) { continue; }
                if (dec[i].chosen.rootPc != bestRoot) { continue; }
                if (ov > repOv) { repOv = ov; *repSlice = static_cast<int>(i); }
            }
        }
        return bestRoot;
    };

    std::ostringstream os;
    os << "{\n";
    os << "  \"stem\": \""   << jsonEscape(stem)       << "\",\n";
    os << "  \"preset\": \"" << jsonEscape(presetName) << "\",\n";
    os << "  \"analysisPath\": \"joint-probe\",\n";
    os << "  \"regions\": [";

    for (size_t ri = 0; ri < regions.size(); ++ri) {
        const HarmonicRegion& hr = regions[ri];
        const Fraction regionStart = Fraction::fromTicks(hr.startTick);
        const MeasureTickInfo regionMeasure = locateMeasureByTick(score, regionStart);
        const int measureNumber = regionMeasure.number;
        const double beat = regionMeasure.measure
            ? 1.0 + static_cast<double>(hr.startTick - regionMeasure.measure->tick().ticks()) / Constants::DIVISION
            : 1.0;
        const double durationQn = static_cast<double>(hr.endTick - hr.startTick) / Constants::DIVISION;
        const uint16_t pcMask = pitchClassMask(hr.tones);
        const int prodRoot = hr.hasAnalyzedChord ? hr.chordResult.identity.rootPc : -1;
        int bassPc = hr.chordResult.identity.bassPc;
        if (bassPc < 0) {
            if (const auto* bt = analysis::bassToneFromTones(hr.tones)) { bassPc = bt->pitch % 12; }
        }
        const bool bir = (prodRoot >= 0 && bassPc >= 0 && bassPc == prodRoot);

        const int argmaxKK = keyKey(hr.keyModeResult.keySignatureFifths, hr.keyModeResult.mode);
        int repSlice = -1;
        const int argmaxRoot = majorityRoot(argmaxKK, hr.startTick, hr.endTick, &repSlice);

        os << (ri ? ",\n    " : "\n    ") << "{\n";
        os << "      \"measureNumber\": " << measureNumber << ",\n";
        os << "      \"beat\": "          << fmtDouble(beat, 4) << ",\n";
        os << "      \"startTick\": "     << hr.startTick << ",\n";
        os << "      \"endTick\": "       << hr.endTick << ",\n";
        os << "      \"duration\": "      << fmtDouble(durationQn, 6) << ",\n";
        os << "      \"rootPitchClass\": "<< prodRoot << ",\n";
        os << "      \"quality\": \""     << qualityToString(hr.chordResult.identity.quality) << "\",\n";
        os << "      \"key\": \""         << jsonEscape(keyName(hr.keyModeResult.keySignatureFifths, hr.keyModeResult.mode)) << "\",\n";
        os << "      \"keyConfidence\": " << fmtDouble(hr.keyModeResult.normalizedConfidence) << ",\n";
        os << "      \"pitchClassSet\": " << pcMask << ",\n";
        os << "      \"bassPitchClass\": "<< bassPc << ",\n";
        os << "      \"bassIsRoot\": "    << (bir ? "true" : "false") << ",\n";
        // ── the additive probe object ──
        os << "      \"probe\": {\n";
        os << "        \"keySeqMargin\": " << fmtDouble(hr.keyConfidence, 6) << ",\n";
        os << "        \"argmaxKey\": { \"fifths\": " << hr.keyModeResult.keySignatureFifths
           << ", \"mode\": " << static_cast<int>(hr.keyModeResult.mode)
           << ", \"tonicPc\": " << hr.keyModeResult.tonicPc << " },\n";
        os << "        \"argmaxRoot\": " << argmaxRoot << ",\n";
        os << "        \"prodRoot\": " << prodRoot << ",\n";
        os << "        \"isPedalPoint\": " << (hr.chordResult.identity.isPedalPoint ? "true" : "false") << ",\n";
        os << "        \"pedalBassPc\": " << hr.chordResult.identity.pedalBassPc << ",\n";
        os << "        \"bassPc\": " << bassPc << ",\n";
        // The decoder carry under the argmax key at the representative committed slice
        // (chosen ∪ distinct-root alternatives) — the pedal owed-P1 reader-over-carry input.
        os << "        \"argmaxCarryRoots\": [";
        if (repSlice >= 0) {
            const cs::SliceChord& sc = decodedByKey[argmaxKK][static_cast<size_t>(repSlice)];
            os << sc.chosen.rootPc;
            for (const cs::ChordSliceCandidate& alt : sc.alternatives) { os << ", " << alt.rootPc; }
        }
        os << "],\n";
        // Per carried alternative key: its re-decoded region root.
        os << "        \"alternatives\": [";
        for (size_t ai = 0; ai < hr.keyAlternatives.size(); ++ai) {
            const KeyModeAnalysisResult& alt = hr.keyAlternatives[ai];
            const int altKK = keyKey(alt.keySignatureFifths, alt.mode);
            const int altRoot = majorityRoot(altKK, hr.startTick, hr.endTick, nullptr);
            os << (ai ? ", " : "")
               << "{ \"fifths\": " << alt.keySignatureFifths
               << ", \"mode\": " << static_cast<int>(alt.mode)
               << ", \"tonicPc\": " << alt.tonicPc
               << ", \"keyConf\": " << fmtDouble(alt.normalizedConfidence, 6)
               << ", \"root\": " << altRoot << " }";
        }
        os << "]\n";
        os << "      }\n";
        os << "    }";
    }
    os << (regions.empty() ? "]" : "\n  ]");
    if (jointRecord) {
        // Per joint segment: its ticks, its committed key, and the key axis in full (every
        // scoreable key's label and weighted content score, lock-step; `committed` indexes the
        // committed key). A record the producer could not make is published as ok false with
        // its error and no segment.
        os << ",\n  \"jointKeyMenu\": { \"ok\": " << (jointRecord->ok ? "true" : "false");
        if (!jointRecord->ok) {
            os << ", \"error\": \"" << jsonEscape(jointRecord->error) << "\"";
        }
        os << ", \"segments\": [";
        if (jointRecord->ok) {
            const joint::NotationRecord& rec = jointRecord->record;
            for (size_t si = 0; si < rec.segments.size(); ++si) {
                const joint::RecordSegment& seg = rec.segments[si];
                os << (si ? ",\n    " : "\n    ")
                   << "{ \"startTick\": " << seg.startTick << ", \"endTick\": " << seg.endTick
                   << ", \"key\": \"" << jsonEscape(seg.key) << "\""
                   << ", \"tonicPc\": " << seg.tonicPc
                   << ", \"isMajor\": " << (seg.isMajor ? "true" : "false");
                if (si < rec.slices.size()) {
                    const joint::PosteriorAxis& axis = rec.slices[si].keyAxis;
                    os << ", \"keys\": [";
                    for (size_t k = 0; k < axis.labels.size(); ++k) {
                        os << (k ? ", " : "") << "\"" << jsonEscape(axis.labels[k]) << "\"";
                    }
                    os << "], \"scores\": [";
                    for (size_t k = 0; k < axis.scores.size(); ++k) {
                        os << (k ? ", " : "") << fmtDouble(axis.scores[k], 17);
                    }
                    os << "], \"committed\": " << axis.committed;
                } else {
                    os << ", \"keys\": [], \"scores\": [], \"committed\": -1";
                }
                os << " }";
            }
            os << (rec.segments.empty() ? "" : "\n  ");
        }
        os << "] }";
    }
    os << "\n}\n";
    return os.str();
}

} // namespace

// ── the five joint drivers' overwrite guard and run stamp (OI-391; default behavior: refuse) ──────
// The five joint drivers below (--joint-decode-corpus, --joint-posterior-slice, --joint-spelling-parity,
// --joint-adapter-facts, --joint-decode-from-adapter) write result files that are TRACKED in
// tools/joint_estimator/: adapter_facts.json is the input of adoption_measure.py and gen_input_parity.py,
// and joint_endtoend_parity.json is adoption_measure.py's establishment evidence. A rerun with a newer
// build, committed unnoticed, would replace that recorded basis (#16). So each driver REFUSES, before any
// work, to overwrite an existing result file unless --update-reference is given, and stamps what it writes.
// The stamp is NOT the build's commit: this binary carries no compile-time commit (a configure-time CMake
// definition would go stale on every commit built without a reconfigure). It is the repository state at
// run time, named so: head_at_run = `git rev-parse HEAD` in <artifact-dir>, tree_clean_at_run = no tracked
// file modified there (`git status --porcelain --untracked-files=no` empty); each null when git cannot
// answer (git absent, or <artifact-dir> outside a repository).
namespace {
bool jointRefuseOverwrite(const std::string& outPath, bool updateReference, const char* option)
{
    if (updateReference || !QFileInfo::exists(QString::fromStdString(outPath))) {
        return false;
    }
    std::cerr << "REFUSED: " << option << " would overwrite " << outPath
              << " (a tracked result file); pass --update-reference to overwrite it\n";
    return true;
}

// stdout of `git -C <dir> <args>`, or nullopt when git cannot run or exits non-zero.
std::optional<std::string> jointGitAt(const std::string& dir, const QStringList& args)
{
    QProcess p;
    p.start(QStringLiteral("git"), QStringList { QStringLiteral("-C"), QString::fromStdString(dir) } + args);
    if (!p.waitForFinished(60000) || p.exitStatus() != QProcess::NormalExit || p.exitCode() != 0) {
        return std::nullopt;
    }
    return QString::fromUtf8(p.readAllStandardOutput()).trimmed().toStdString();
}

// the run stamp as a JSON fragment: "head_at_run": "<hash>"|null, "tree_clean_at_run": true|false|null
std::string jointRunStamp(const std::string& artifactDir)
{
    const std::optional<std::string> head
        = jointGitAt(artifactDir, { QStringLiteral("rev-parse"), QStringLiteral("HEAD") });
    const std::optional<std::string> status
        = jointGitAt(artifactDir, { QStringLiteral("status"), QStringLiteral("--porcelain"),
                                    QStringLiteral("--untracked-files=no") });
    std::string s = "\"head_at_run\": ";
    s += (head.has_value() && !head->empty()) ? ("\"" + *head + "\"") : std::string("null");
    s += ", \"tree_clean_at_run\": ";
    s += status.has_value() ? (status->empty() ? "true" : "false") : "null";
    return s;
}
} // namespace

// ── --joint-decode-corpus (default OFF; OI-180 dual-path driver) ────────────────────────────────
// Runs the DORMANT joint estimator (src/composing/analysis/joint) over the committed note events at
// BOTH weight arms (identity + the direct-metric selected vector, both read from the reference), and
// checks its decode against the full-precision Python probe reference (decode_parity_ref.json): the
// segment state sequence + boundaries EXACTLY, the total score to 1e-6 relative. Emits a parity
// artifact. It never touches the passed score, the preset, or analyzeScore — production output is
// byte-identical (this returns before any of that). This is the Task-3 measurement hook the later
// OI-178 adoption will use; it consumes the ESTABLISHED note-event extraction (the fact-layer path,
// score -> facts, is a separate build step). Reads ONLY the committed tools/joint_estimator artifacts.
static int runJointDecodeCorpus(const std::string& artifactDir, bool updateReference)
{
    namespace joint = mu::composing::analysis::joint;
    using muse::ByteArray;
    using muse::JsonArray;
    using muse::JsonDocument;
    using muse::JsonObject;
    using muse::JsonValue;

    const std::string outPath = artifactDir + "/joint_decode_parity.json";
    if (jointRefuseOverwrite(outPath, updateReference, "--joint-decode-corpus")) {
        return 1;
    }
    const std::string runStamp = jointRunStamp(artifactDir);

    auto readJson = [](const std::string& path, JsonObject& out) -> std::string {
        std::ifstream f(path, std::ios::binary);
        if (!f) {
            return "cannot open " + path;
        }
        const std::string s((std::istreambuf_iterator<char>(f)), std::istreambuf_iterator<char>());
        std::string err;
        const ByteArray ba(s.data(), s.size());
        out = JsonDocument::fromJson(ba, &err).rootObject();
        return err.empty() ? std::string() : ("parse error in " + path + ": " + err);
    };

    joint::LoadedCorpus corpus = joint::loadPiecesFromNoteEvents(artifactDir + "/note_events/note_events.json");
    if (!corpus.ok) {
        std::cerr << "joint: " << corpus.error << "\n";
        return 1;
    }
    JsonObject ref;
    std::string err = readJson(artifactDir + "/decode_parity_ref.json", ref);
    if (!err.empty()) {
        std::cerr << "joint: " << err << "\n";
        return 1;
    }
    joint::JointTables tables = joint::JointTables::load(artifactDir, "all");
    if (!tables.loaded) {
        std::cerr << "joint: " << tables.error << "\n";
        return 1;
    }
    joint::Vocabulary vocab(tables);
    joint::ChordCache cache;   // weight-independent (keyed by tonic/mode/class) — shared across arms

    joint::WeightVector selected;
    const JsonObject selObj = ref.value("selected_weights").toObject();
    for (const std::string& n : joint::kWeightNames) {
        selected.w[n] = selObj.value(n).toDouble();
    }

    std::ostringstream art;
    art << "{\n \"provenance\": {\"tool\": \"tools/batch_analyze.cpp --joint-decode-corpus\", "
        << "\"tables_git_hash\": \"" << tables.corpusGitHash << "\", " << runStamp << ", "
        << "\"reproducibility_coupling\": \"decode bit-identity to the Python reference rests on CPython "
        << "3.12+ sum() staying Neumaier-compensated (mirrored by jointprimitives.neumaierSum); a future "
        << "Python sum() change would surface as a parity break\"},\n \"arms\": {\n";

    bool overallPass = true;
    const std::vector<std::pair<std::string, joint::WeightVector> > arms = {
        { "identity", joint::identityWeights() }, { "selected", selected }
    };
    for (size_t ai = 0; ai < arms.size(); ++ai) {
        const std::string& armName = arms[ai].first;
        joint::FittedAdapter adapter = joint::FittedAdapter::load(artifactDir, "all", arms[ai].second);
        if (!adapter.loaded()) {
            std::cerr << "joint: " << adapter.error() << "\n";
            return 1;
        }
        const JsonObject expected = ref.value(armName).toObject();
        int pieces = 0, segExact = 0, scoreWithin = 0;
        double maxRel = 0.0, maxSecs = 0.0, totSecs = 0.0;
        std::vector<std::string> divergent;
        const auto tArm0 = std::chrono::steady_clock::now();
        for (auto& kv : corpus.pieces) {
            const std::string& stem = kv.first;
            if (!expected.contains(stem)) {
                continue;
            }
            const JsonObject exp = expected.value(stem).toObject();
            const JsonValue sv = exp.value("sig_fifths");
            const std::optional<int> sig = sv.isNumber() ? std::optional<int>(sv.toInt()) : std::nullopt;
            const std::string dm = exp.value("declared_mode").toStdString();
            const auto tp0 = std::chrono::steady_clock::now();
            const joint::DecodeResult r = joint::decodePiece(kv.second, adapter, vocab, cache, 4, sig, dm);
            const double secs = std::chrono::duration<double>(std::chrono::steady_clock::now() - tp0).count();
            totSecs += secs;
            maxSecs = std::max(maxSecs, secs);
            ++pieces;

            const JsonArray es = exp.value("segments").toArray();
            bool segOk = (r.segments.size() == es.size());
            for (size_t s = 0; segOk && s < es.size(); ++s) {
                const JsonArray e = es.at(s).toArray();
                const joint::SegmentSummary& g = r.segments[s];
                const JsonValue rootV = e.at(5);
                const bool rootOk = rootV.isNull() ? !g.rootPc.has_value()
                                    : (g.rootPc.has_value() && *g.rootPc == rootV.toInt());
                if (g.i != e.at(0).toInt() || g.j != e.at(1).toInt() || g.tonicPc != e.at(2).toInt()
                    || g.isMajor != e.at(3).toBool() || g.classKey != e.at(4).toStdString() || !rootOk) {
                    segOk = false;
                }
            }
            if (segOk) {
                ++segExact;
            }
            const double expScore = exp.value("total_score").toDouble();
            const double rel = std::abs(r.totalScore - expScore) / std::max(1.0, std::abs(expScore));
            maxRel = std::max(maxRel, rel);
            if (rel <= 1e-6) {
                ++scoreWithin;
            }
            if (!segOk || rel > 1e-6) {
                divergent.push_back(stem);
            }
        }
        const double armSecs = std::chrono::duration<double>(std::chrono::steady_clock::now() - tArm0).count();
        const bool armPass = (segExact == pieces) && (scoreWithin == pieces);
        overallPass = overallPass && armPass;
        std::cout << "joint-decode-parity [" << armName << "]: " << pieces << " pieces, "
                  << segExact << " segment-exact, " << scoreWithin << " score-within-1e-6, max_rel_score="
                  << maxRel << ", decode mean " << (pieces ? totSecs / pieces : 0.0) << "s / max " << maxSecs
                  << "s, wall " << armSecs << "s -> " << (armPass ? "PASS" : "FAIL") << "\n";
        art << "  \"" << armName << "\": {\"pieces\": " << pieces << ", \"segment_exact\": " << segExact
            << ", \"score_within_1e6\": " << scoreWithin << ", \"max_rel_score\": " << maxRel
            << ", \"decode_mean_s\": " << (pieces ? totSecs / pieces : 0.0) << ", \"decode_max_s\": " << maxSecs
            << ", \"pass\": " << (armPass ? "true" : "false") << ", \"divergent\": [";
        for (size_t d = 0; d < divergent.size(); ++d) {
            art << (d ? ", " : "") << "\"" << divergent[d] << "\"";
        }
        art << "]}" << (ai + 1 < arms.size() ? "," : "") << "\n";
    }
    art << " },\n \"overall_pass\": " << (overallPass ? "true" : "false") << "\n}\n";
    std::ofstream ofs(outPath, std::ios::binary);
    ofs << art.str();
    std::cout << "joint-decode-parity: overall " << (overallPass ? "PASS" : "FAIL")
              << "; artifact -> " << outPath << "\n";
    return overallPass ? 0 : 1;
}

// ── --joint-posterior-slice (default OFF; the Task-3 posterior-slice PARITY driver) ───────────────
// Decodes the committed note events at the SELECTED weight arm and computes the posterior slice
// (notation output-surface contract §3.3 group (i)) per committed segment via
// joint::computePosteriorSlice, then verifies BIT-IDENTICAL equality — every piece, every segment,
// every candidate, both axes — against the Python reference posterior_slice_ref.json (the parity
// oracle from tools/joint_estimator/gen_posterior_slice.py). "Bit-identical" is the exact double
// value (the reference stores the round-trippable repr; muse JSON toDouble recovers the exact double,
// as the joint_embedded weight-parity test establishes) AND the exact candidate labels/order/committed
// index. A near-miss is a defect, not a tolerance (the Neumaier lesson). Writes a small pass/fail +
// first-divergence report. Self-driving: consumes only committed artifacts, needs no input score, and
// returns before any production analysis path — the standard corpus stays byte-identical.
static int runJointPosteriorSlice(const std::string& artifactDir, bool updateReference)
{
    namespace joint = mu::composing::analysis::joint;
    using muse::ByteArray;
    using muse::JsonArray;
    using muse::JsonDocument;
    using muse::JsonObject;
    using muse::JsonValue;

    const std::string outPath = artifactDir + "/joint_posterior_slice_parity.json";
    if (jointRefuseOverwrite(outPath, updateReference, "--joint-posterior-slice")) {
        return 1;
    }
    const std::string runStamp = jointRunStamp(artifactDir);

    auto readJson = [](const std::string& path, JsonObject& out) -> std::string {
        std::ifstream f(path, std::ios::binary);
        if (!f) {
            return "cannot open " + path;
        }
        const std::string s((std::istreambuf_iterator<char>(f)), std::istreambuf_iterator<char>());
        std::string e;
        const ByteArray ba(s.data(), s.size());
        out = JsonDocument::fromJson(ba, &e).rootObject();
        return e.empty() ? std::string() : ("parse error in " + path + ": " + e);
    };

    joint::LoadedCorpus corpus = joint::loadPiecesFromNoteEvents(artifactDir + "/note_events/note_events.json");
    if (!corpus.ok) {
        std::cerr << "joint-slice: " << corpus.error << "\n";
        return 1;
    }
    JsonObject ref;
    std::string err = readJson(artifactDir + "/posterior_slice_ref.json", ref);
    if (!err.empty()) {
        std::cerr << "joint-slice: " << err << "\n";
        return 1;
    }
    const JsonArray keyLabels = ref.value("key_axis_labels").toArray();
    const JsonArray chordLabels = ref.value("chord_axis_labels").toArray();
    const JsonObject refPieces = ref.value("pieces").toObject();

    JsonObject parity;
    err = readJson(artifactDir + "/decode_parity_ref.json", parity);
    if (!err.empty()) {
        std::cerr << "joint-slice: " << err << "\n";
        return 1;
    }
    joint::WeightVector selected;
    const JsonObject selObj = parity.value("selected_weights").toObject();
    for (const std::string& n : joint::kWeightNames) {
        selected.w[n] = selObj.value(n).toDouble();
    }

    joint::JointTables tables = joint::JointTables::load(artifactDir, "all");
    if (!tables.loaded) {
        std::cerr << "joint-slice: " << tables.error << "\n";
        return 1;
    }
    joint::Vocabulary vocab(tables);
    joint::ChordCache cache;
    joint::FittedAdapter adapter = joint::FittedAdapter::load(artifactDir, "all", selected);
    if (!adapter.loaded()) {
        std::cerr << "joint-slice: " << adapter.error() << "\n";
        return 1;
    }

    // Compare one axis (C++ vs the reference's shared labels + per-segment scores + committed index).
    // Returns an empty string on match, else a human-readable first-divergence description.
    auto compareAxis = [](const std::string& axis, const std::string& stem, size_t si,
                          const joint::PosteriorAxis& ax, const JsonArray& sharedLabels,
                          const JsonArray& refScores, int refCommitted, long long& candCount) -> std::string {
        if (ax.labels.size() != sharedLabels.size() || ax.scores.size() != refScores.size()
            || ax.labels.size() != ax.scores.size()) {
            return stem + " seg " + std::to_string(si) + " " + axis + ": candidate count "
                   + std::to_string(ax.labels.size()) + " != ref " + std::to_string(sharedLabels.size());
        }
        if (ax.committed != refCommitted) {
            return stem + " seg " + std::to_string(si) + " " + axis + ": committed index "
                   + std::to_string(ax.committed) + " != ref " + std::to_string(refCommitted);
        }
        for (size_t k = 0; k < ax.labels.size(); ++k) {
            if (ax.labels[k] != sharedLabels.at(k).toStdString()) {
                return stem + " seg " + std::to_string(si) + " " + axis + " cand " + std::to_string(k)
                       + ": label '" + ax.labels[k] + "' != ref '" + sharedLabels.at(k).toStdString() + "'";
            }
            const double refSc = refScores.at(k).toDouble();
            if (ax.scores[k] != refSc) {                    // BIT-EXACT (finite, no NaN) — no tolerance
                std::ostringstream d;
                d.precision(17);
                d << stem << " seg " << si << " " << axis << " cand " << k << " ('" << ax.labels[k]
                  << "'): score " << ax.scores[k] << " != ref " << refSc;
                return d.str();
            }
            ++candCount;
        }
        return std::string();
    };

    int pieces = 0, segsCompared = 0, divergences = 0;
    long long candCompared = 0;
    std::string firstDiv;
    const auto t0 = std::chrono::steady_clock::now();
    for (auto& kv : corpus.pieces) {
        const std::string& stem = kv.first;
        if (!refPieces.contains(stem)) {
            continue;
        }
        const JsonObject rp = refPieces.value(stem).toObject();
        const JsonValue sv = rp.value("sig_fifths");
        const std::optional<int> sig = sv.isNumber() ? std::optional<int>(sv.toInt()) : std::nullopt;
        const std::string dm = rp.value("declared_mode").toStdString();
        const joint::DecodeResult r = joint::decodePiece(kv.second, adapter, vocab, cache, 4, sig, dm);
        const std::vector<joint::SegmentSlice> slice =
            joint::computePosteriorSlice(kv.second, r.segments, adapter, vocab, cache);
        const JsonArray refSegs = rp.value("segments").toArray();
        ++pieces;
        if (slice.size() != refSegs.size()) {
            ++divergences;
            if (firstDiv.empty()) {
                firstDiv = stem + ": segment count " + std::to_string(slice.size()) + " != ref "
                           + std::to_string(refSegs.size());
            }
            continue;
        }
        for (size_t si = 0; si < slice.size(); ++si) {
            const JsonObject rs = refSegs.at(si).toObject();
            const std::string dk = compareAxis("key_axis", stem, si, slice[si].keyAxis, keyLabels,
                                               rs.value("key_scores").toArray(),
                                               rs.value("key_committed").toInt(), candCompared);
            const std::string dc = compareAxis("chord_axis", stem, si, slice[si].chordAxis, chordLabels,
                                               rs.value("chord_scores").toArray(),
                                               rs.value("chord_committed").toInt(), candCompared);
            if (!dk.empty() || !dc.empty()) {
                ++divergences;
                if (firstDiv.empty()) {
                    firstDiv = dk.empty() ? dc : dk;
                }
            }
            ++segsCompared;
        }
    }
    const double secs = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    const bool pass = (divergences == 0);

    std::ostringstream art;
    art << "{\n \"tool\": \"tools/batch_analyze.cpp --joint-posterior-slice\",\n"
        << " " << runStamp << ",\n"
        << " \"reference\": \"posterior_slice_ref.json\",\n"
        << " \"weight_arm\": \"selected\",\n"
        << " \"pieces\": " << pieces << ", \"segments_compared\": " << segsCompared
        << ", \"candidates_compared\": " << candCompared << ",\n"
        << " \"divergences\": " << divergences << ", \"first_divergence\": \""
        << (firstDiv.empty() ? std::string("none") : firstDiv) << "\",\n"
        << " \"wall_seconds\": " << secs << ",\n"
        << " \"overall_pass\": " << (pass ? "true" : "false") << "\n}\n";
    std::ofstream ofs(outPath, std::ios::binary);
    ofs << art.str();
    std::cout << "joint-posterior-slice: " << pieces << " pieces, " << segsCompared << " segments, "
              << candCompared << " candidates compared, " << divergences << " divergence(s) -> "
              << (pass ? "PASS" : "FAIL") << "; artifact -> " << outPath << "\n";
    if (!pass) {
        std::cout << "  first divergence: " << firstDiv << "\n";
    }
    return pass ? 0 : 1;
}

// ── --joint-spelling-parity (default OFF; the OI-197 spelling-derivation PARITY dump) ──────────────
// Establishes the C++ root/bass tonal-SPELLING derivation (notation output-surface contract §3.2 /
// §5.2) — the mapping the notation switch will PUBLISH — against the Python establishment instrument
// (tools/joint_estimator/gen_spelling_establishment.py). Both implement the ONE documented line-of-
// fifths derivation (#6); §5.2's corpus-wide derived-vs-notated figure (root 99.985 % / bass 99.982 %,
// 4 enumerated enharmonic divergences) was measured on the PYTHON side, so OI-197 owes a lof-EXACT
// C++<->Python parity over EVERY committed segment before the switch. This driver DUMPS the C++
// derivation per committed segment; gen_spelling_establishment.py --cpp-parity reads the dump and
// compares lof-exactly (any divergence = STOP: one implementation is wrong, decided by report not edit).
//
// Production config (what the switch publishes): the COMPILED-IN EMBEDDED tables + the SELECTED weight
// vector (ratified Decision D1), the §5 decode. The per-segment root/factor spellings are computed by
// the SAME primitives + inputs assembleNotationRecord uses (jointprimitives::rootSpellingLof over the
// resolved class at the segment's (tonic, mode) + the notated-signature reference sigRef; factorSpellingLof
// over each ordered chord factor) — #6, one derivation, so the dump equals the record's published
// spellings. `factors` dumps ALL chord factors: a superset covering the record's per-event bass spelling
// (factorSpellingLof(rootLof, root, bassPc)) for whatever bass pc the note-selection picks, so the Python
// comparator picks the establishment's segment-level bass factor from it. Per-piece sig/mode are the
// committed decode inputs (decode_parity_ref.json `selected` arm). Self-driving: consumes only committed
// artifacts, needs no input score, returns before any production analysis (standard corpus byte-identical).
static int runJointSpellingParity(const std::string& artifactDir, bool updateReference)
{
    namespace joint = mu::composing::analysis::joint;
    using muse::ByteArray;
    using muse::JsonDocument;
    using muse::JsonObject;
    using muse::JsonValue;

    const std::string outPath = artifactDir + "/joint_spelling_parity_cpp.json";
    if (jointRefuseOverwrite(outPath, updateReference, "--joint-spelling-parity")) {
        return 1;
    }
    const std::string runStamp = jointRunStamp(artifactDir);

    auto readJson = [](const std::string& path, JsonObject& out) -> std::string {
        std::ifstream f(path, std::ios::binary);
        if (!f) {
            return "cannot open " + path;
        }
        const std::string s((std::istreambuf_iterator<char>(f)), std::istreambuf_iterator<char>());
        std::string e;
        const ByteArray ba(s.data(), s.size());
        out = JsonDocument::fromJson(ba, &e).rootObject();
        return e.empty() ? std::string() : ("parse error in " + path + ": " + e);
    };

    joint::LoadedCorpus corpus = joint::loadPiecesFromNoteEvents(artifactDir + "/note_events/note_events.json");
    if (!corpus.ok) {
        std::cerr << "joint-spelling-parity: " << corpus.error << "\n";
        return 1;
    }
    JsonObject parity;
    std::string err = readJson(artifactDir + "/decode_parity_ref.json", parity);
    if (!err.empty()) {
        std::cerr << "joint-spelling-parity: " << err << "\n";
        return 1;
    }
    const JsonObject selected = parity.value("selected").toObject();   // per-piece sig/mode (committed decode)

    // Production config: the compiled-in EMBEDDED tables + the SELECTED weight vector (Decision D1) —
    // byte-identical to the committed tools/joint_estimator/ artifacts, so this decode reproduces the
    // committed decode_parity_ref `selected` arm (the class_key the comparator cross-checks against).
    joint::JointTables tables = joint::JointTables::loadEmbedded("all");
    if (!tables.loaded) {
        std::cerr << "joint-spelling-parity: " << tables.error << "\n";
        return 1;
    }
    joint::Vocabulary vocab(tables);
    joint::ChordCache cache;
    const joint::WeightVector selWeights = joint::selectedWeights();
    joint::FittedAdapter adapter = joint::FittedAdapter::loadEmbedded(selWeights);
    if (!adapter.loaded()) {
        std::cerr << "joint-spelling-parity: " << adapter.error() << "\n";
        return 1;
    }

    std::ostringstream art;
    art << "{\n \"tool\": \"tools/batch_analyze.cpp --joint-spelling-parity\",\n"
        << " " << runStamp << ",\n"
        << " \"weight_arm\": \"selected\",\n \"tables\": \"embedded\",\n"
        << " \"derivation\": \"jointprimitives::rootSpellingLof / factorSpellingLof (== assembleNotationRecord)\",\n"
        << " \"pieces\": {\n";
    int pieces = 0;
    long long segs = 0;
    bool firstPiece = true;
    for (auto& kv : corpus.pieces) {
        const std::string& stem = kv.first;
        if (!selected.contains(stem)) {
            continue;
        }
        const JsonObject sp = selected.value(stem).toObject();
        const JsonValue sv = sp.value("sig_fifths");
        const std::optional<int> sig = sv.isNumber() ? std::optional<int>(sv.toInt()) : std::nullopt;
        const std::string dm = sp.value("declared_mode").toStdString();
        const int sigRef = sig.has_value() ? *sig : 0;
        const joint::DecodeResult r = joint::decodePiece(kv.second, adapter, vocab, cache, 4, sig, dm);

        art << (firstPiece ? "" : ",\n") << "  \"" << jsonEscape(stem) << "\": {\"sig_fifths\": "
            << (sig.has_value() ? std::to_string(*sig) : std::string("null")) << ", \"segments\": [";
        firstPiece = false;
        bool firstSeg = true;
        for (const joint::SegmentSummary& s : r.segments) {
            // the record's exact class resolution + chord content (jointnotationrecord.cpp:220-247).
            const joint::LabelClass* clsp = vocab.find(s.classKey);
            const joint::LabelClass resolved = clsp ? *clsp : joint::classFromKey(s.classKey);
            const joint::ChordInfo& info = cache.get(resolved, s.tonicPc, s.isMajor);
            const std::optional<int> rootLof = joint::rootSpellingLof(resolved, s.tonicPc, s.isMajor, sigRef);

            art << (firstSeg ? "\n" : ",\n") << "    {\"tick\": " << s.startTick
                << ", \"class_key\": \"" << jsonEscape(s.classKey) << "\", \"tonic_pc\": " << s.tonicPc
                << ", \"is_major\": " << (s.isMajor ? "true" : "false") << ", \"root_lof\": "
                << (rootLof.has_value() ? std::to_string(*rootLof) : std::string("null")) << ", \"factors\": [";
            firstSeg = false;
            bool firstFac = true;
            if (rootLof.has_value() && info.root.has_value() && info.fac.has_value()) {
                for (const joint::ChordFactor& f : *info.fac) {
                    const std::optional<int> flof = joint::factorSpellingLof(*rootLof, *info.root, f.pc);
                    art << (firstFac ? "" : ", ") << "{\"role\": \"" << f.role << "\", \"pc\": " << f.pc
                        << ", \"lof\": " << (flof.has_value() ? std::to_string(*flof) : std::string("null")) << "}";
                    firstFac = false;
                }
            }
            art << "]}";
            ++segs;
        }
        art << (firstSeg ? "" : "\n  ") << "]}";
        ++pieces;
    }
    art << "\n }\n}\n";
    std::ofstream ofs(outPath, std::ios::binary);
    ofs << art.str();
    std::cout << "joint-spelling-parity: " << pieces << " pieces, " << segs
              << " segments dumped -> " << outPath << "\n";
    return 0;
}

// ── --joint-adapter-facts / --joint-decode-from-adapter (default OFF; OI-180 dual-path Task C) ────
// These are the "score -> facts" build step the --joint-decode-corpus comment names as separate. They
// load each covered corpus score, build the joint decoder's inputs through the FACT ADAPTER
// (composing/analysis/joint/jointfactadapter — the L1 published notatedNotes() surface + the score's
// structural facts), and (1) dump the extracted facts for the two-readers-agree INPUT PARITY against
// note_events.json (gen_input_parity.py), and (2) decode from the adapter's own Piece and check it
// against the §5 decode-parity oracle (decode_parity_ref.json) segment-exactly on both weight arms —
// the END-TO-END parity. They never touch the passed score/preset/analyzeScore; production output is
// byte-identical (they return before it). Corpus xml dir is <artifactDir>/../corpus (== tools/corpus).

namespace {
// compact JSON number for a beat (integer-valued -> "N.0"; else up to 4 trimmed decimals).
std::string jointBeatStr(double v)
{
    char buf[32];
    if (v == std::floor(v)) {
        std::snprintf(buf, sizeof(buf), "%.1f", v);
        return std::string(buf);
    }
    std::snprintf(buf, sizeof(buf), "%.4f", v);
    std::string s(buf);
    while (!s.empty() && s.back() == '0') {
        s.pop_back();
    }
    return s;
}

// read a JSON object from `path`; returns "" on success or an error string.
std::string jointReadJson(const std::string& path, muse::JsonObject& out)
{
    std::ifstream f(path, std::ios::binary);
    if (!f) {
        return "cannot open " + path;
    }
    const std::string s((std::istreambuf_iterator<char>(f)), std::istreambuf_iterator<char>());
    std::string err;
    const muse::ByteArray ba(s.data(), s.size());
    out = muse::JsonDocument::fromJson(ba, &err).rootObject();
    return err.empty() ? std::string() : ("parse error in " + path + ": " + err);
}

// serialize one Piece's notes+events (note_events.json array layout) plus the meter/sig/mode scalars.
void jointSerializePiece(std::ostream& os, const mu::composing::analysis::joint::AdapterFacts& fx)
{
    namespace joint = mu::composing::analysis::joint;
    os << "{";
    os << "\"meter\":";
    if (fx.meterBeats && fx.meterBeatType) {
        os << "[" << *fx.meterBeats << "," << *fx.meterBeatType << "]";
    } else {
        os << "null";
    }
    os << ",\"n_quarter\":" << fx.piece.nQuarter;
    os << ",\"multi_meter\":" << (fx.multiMeter ? "true" : "false");
    os << ",\"sig_fifths\":";
    if (fx.sigFifths) {
        os << *fx.sigFifths;
    } else {
        os << "null";
    }
    os << ",\"declared_mode\":\"" << fx.declaredMode << "\"";
    os << ",\"notes\":[";
    for (size_t i = 0; i < fx.piece.notes.size(); ++i) {
        const joint::NoteRec& n = fx.piece.notes[i];
        os << (i ? "," : "") << "[" << n.onset << "," << n.dur << "," << n.pc << "," << n.midi << ","
           << n.lof << "," << n.part << "," << n.measure << "," << jointBeatStr(n.beat) << ","
           << n.mc << "," << n.ap << "," << n.dp << "," << n.tied << "," << n.ferm << "]";
    }
    os << "],\"events\":[";
    for (size_t i = 0; i < fx.piece.events.size(); ++i) {
        const joint::EventRec& e = fx.piece.events[i];
        os << (i ? "," : "") << "[" << e.start << "," << e.end << "," << e.measure << ","
           << jointBeatStr(e.beat) << "," << e.mc << "," << e.ferm << "]";
    }
    os << "]}";
}
} // namespace

static int runJointAdapterFacts(const std::string& artifactDir, bool updateReference)
{
    namespace joint = mu::composing::analysis::joint;
    const std::string outPath = artifactDir + "/adapter_facts.json";
    if (jointRefuseOverwrite(outPath, updateReference, "--joint-adapter-facts")) {
        return 1;
    }
    const std::string runStamp = jointRunStamp(artifactDir);
    initModules();   // engraving + MusicXML importer must be initialized before loadScore
    const std::string corpusDir = artifactDir + "/../corpus";

    // covered stems + corpus provenance: note_events.json (the reference the facts are graded against)
    muse::JsonObject ne;
    std::string err = jointReadJson(artifactDir + "/note_events/note_events.json", ne);
    if (!err.empty()) {
        std::cerr << "joint: " << err << "\n";
        return 1;
    }
    const std::string corpusGitHash = ne.value("provenance").toObject().value("corpus_git_hash").toStdString();
    std::vector<std::string> stems = ne.value("pieces").toObject().keys();
    std::sort(stems.begin(), stems.end());

    std::ostringstream art;
    art << "{\n \"provenance\": {\"tool\": \"tools/batch_analyze.cpp --joint-adapter-facts\", "
        << "\"reader\": \"composing/analysis/joint/jointfactadapter (L1 notatedNotes + structural facts)\", "
        << "\"corpus_git_hash\": \"" << corpusGitHash << "\", " << runStamp << ", "
        << "\"corpus_xml_dir\": \"tools/corpus\", "
        << "\"note\": \"the C++ fact-adapter extraction, graded field-by-field against note_events.json "
        << "by gen_input_parity.py (two-readers-agree input parity)\"},\n \"pieces\": {\n";

    int done = 0;
    std::vector<std::string> loadFail;
    bool firstPiece = true;
    for (const std::string& stem : stems) {
        const std::string path = corpusDir + "/" + stem + ".xml";
        MasterScore* sc = loadScore(muse::io::path_t(QString::fromStdString(path)));
        if (!sc) {
            loadFail.push_back(stem);
            continue;
        }
        const joint::AdapterFacts fx = joint::buildAdapterFacts(sc, stem);
        delete sc;
        if (!fx.ok) {
            loadFail.push_back(stem + " (adapter: " + fx.error + ")");
            continue;
        }
        art << (firstPiece ? "  " : ",\n  ") << "\"" << stem << "\": ";
        jointSerializePiece(art, fx);
        firstPiece = false;
        ++done;
        if (done % 40 == 0) {
            std::cout << "joint-adapter-facts: " << done << "/" << stems.size() << " " << stem << "\n";
        }
    }
    art << "\n }\n}\n";

    std::ofstream ofs(outPath, std::ios::binary);
    ofs << art.str();
    std::cout << "joint-adapter-facts: " << done << "/" << stems.size() << " pieces extracted";
    if (!loadFail.empty()) {
        std::cout << ", " << loadFail.size() << " FAILED:";
        for (size_t i = 0; i < loadFail.size() && i < 10; ++i) {
            std::cout << " " << loadFail[i];
        }
    }
    std::cout << "; artifact -> " << outPath << "\n";
    return loadFail.empty() ? 0 : 1;
}

static int runJointDecodeFromAdapter(const std::string& artifactDir, bool updateReference)
{
    namespace joint = mu::composing::analysis::joint;
    using muse::JsonArray;
    using muse::JsonObject;
    using muse::JsonValue;
    const std::string outPath = artifactDir + "/joint_endtoend_parity.json";
    if (jointRefuseOverwrite(outPath, updateReference, "--joint-decode-from-adapter")) {
        return 1;
    }
    const std::string runStamp = jointRunStamp(artifactDir);
    initModules();   // engraving + MusicXML importer must be initialized before loadScore
    const std::string corpusDir = artifactDir + "/../corpus";

    JsonObject ref;
    std::string err = jointReadJson(artifactDir + "/decode_parity_ref.json", ref);
    if (!err.empty()) {
        std::cerr << "joint: " << err << "\n";
        return 1;
    }
    joint::JointTables tables = joint::JointTables::load(artifactDir, "all");
    if (!tables.loaded) {
        std::cerr << "joint: " << tables.error << "\n";
        return 1;
    }
    joint::Vocabulary vocab(tables);
    joint::ChordCache cache;   // weight-independent (shared across arms)

    joint::WeightVector selected;
    const JsonObject selObj = ref.value("selected_weights").toObject();
    for (const std::string& n : joint::kWeightNames) {
        selected.w[n] = selObj.value(n).toDouble();
    }
    struct Arm { std::string name; joint::WeightVector w; joint::FittedAdapter adapter; };
    std::vector<Arm> arms;
    arms.push_back({ "identity", joint::identityWeights(), joint::FittedAdapter() });
    arms.push_back({ "selected", selected, joint::FittedAdapter() });
    for (Arm& a : arms) {
        a.adapter = joint::FittedAdapter::load(artifactDir, "all", a.w);
        if (!a.adapter.loaded()) {
            std::cerr << "joint: " << a.adapter.error() << "\n";
            return 1;
        }
    }

    // the covered stems (the oracle's identity arm)
    std::vector<std::string> stems = ref.value("identity").toObject().keys();
    std::sort(stems.begin(), stems.end());

    // per-arm accumulators
    std::vector<int> segExact(arms.size(), 0), pieces(arms.size(), 0);
    std::vector<std::vector<std::string> > divergent(arms.size());
    std::vector<std::string> loadFail;
    int sigMismatch = 0, dmMismatch = 0;
    std::vector<std::string> sigMismatchStems;

    for (const std::string& stem : stems) {
        const std::string path = corpusDir + "/" + stem + ".xml";
        MasterScore* sc = loadScore(muse::io::path_t(QString::fromStdString(path)));
        if (!sc) {
            loadFail.push_back(stem);
            continue;
        }
        joint::AdapterFacts fx = joint::buildAdapterFacts(sc, stem);
        delete sc;
        if (!fx.ok) {
            loadFail.push_back(stem + " (adapter: " + fx.error + ")");
            continue;
        }

        // sig/mode parity vs the oracle (the reference read them from the xml header)
        const JsonObject refId = ref.value("identity").toObject().value(stem).toObject();
        const JsonValue refSigV = refId.value("sig_fifths");
        const std::optional<int> refSig = refSigV.isNumber() ? std::optional<int>(refSigV.toInt()) : std::nullopt;
        const std::string refDm = refId.value("declared_mode").toStdString();
        if (fx.sigFifths != refSig) {
            ++sigMismatch;
            if (sigMismatchStems.size() < 20) {
                sigMismatchStems.push_back(stem);
            }
        }
        if (fx.declaredMode != refDm) {
            ++dmMismatch;
        }

        for (size_t ai = 0; ai < arms.size(); ++ai) {
            const joint::DecodeResult r = joint::decodePiece(fx.piece, arms[ai].adapter, vocab, cache, 4,
                                                             fx.sigFifths, fx.declaredMode);
            const JsonObject exp = ref.value(arms[ai].name).toObject().value(stem).toObject();
            const JsonArray es = exp.value("segments").toArray();
            bool segOk = (r.segments.size() == es.size());
            for (size_t s = 0; segOk && s < es.size(); ++s) {
                const JsonArray e = es.at(s).toArray();
                const joint::SegmentSummary& g = r.segments[s];
                const JsonValue rootV = e.at(5);
                const bool rootOk = rootV.isNull() ? !g.rootPc.has_value()
                                    : (g.rootPc.has_value() && *g.rootPc == rootV.toInt());
                if (g.i != e.at(0).toInt() || g.j != e.at(1).toInt() || g.tonicPc != e.at(2).toInt()
                    || g.isMajor != e.at(3).toBool() || g.classKey != e.at(4).toStdString() || !rootOk) {
                    segOk = false;
                }
            }
            ++pieces[ai];
            if (segOk) {
                ++segExact[ai];
            } else {
                divergent[ai].push_back(stem);
            }
        }
    }

    std::ostringstream art;
    art << "{\n \"provenance\": {\"tool\": \"tools/batch_analyze.cpp --joint-decode-from-adapter\", "
        << "\"tables_git_hash\": \"" << tables.corpusGitHash << "\", " << runStamp << ", "
        << "\"reader\": \"composing/analysis/joint/jointfactadapter (decodes from the OWN adapter Piece, "
        << "NOT note_events.json)\", \"oracle\": \"decode_parity_ref.json (§5)\", "
        << "\"reproducibility_coupling\": \"decode bit-identity to the §5 oracle rests on CPython 3.12+ "
        << "sum() staying Neumaier-compensated (mirrored by jointprimitives.neumaierSum); a future "
        << "Python sum() change would surface as a parity break\"},\n";
    art << " \"sig_parity\": {\"mismatch\": " << sigMismatch << ", \"declared_mode_mismatch\": " << dmMismatch
        << ", \"mismatch_stems\": [";
    for (size_t i = 0; i < sigMismatchStems.size(); ++i) {
        art << (i ? ", " : "") << "\"" << sigMismatchStems[i] << "\"";
    }
    art << "]},\n \"load_fail\": [";
    for (size_t i = 0; i < loadFail.size(); ++i) {
        art << (i ? ", " : "") << "\"" << loadFail[i] << "\"";
    }
    art << "],\n \"arms\": {\n";
    bool overallPass = loadFail.empty();
    for (size_t ai = 0; ai < arms.size(); ++ai) {
        const bool armPass = (segExact[ai] == pieces[ai]);
        overallPass = overallPass && armPass;
        std::cout << "joint-decode-from-adapter [" << arms[ai].name << "]: " << pieces[ai] << " pieces, "
                  << segExact[ai] << " segment-exact -> " << (armPass ? "PASS" : "FAIL") << "\n";
        art << "  \"" << arms[ai].name << "\": {\"pieces\": " << pieces[ai] << ", \"segment_exact\": "
            << segExact[ai] << ", \"pass\": " << (armPass ? "true" : "false") << ", \"divergent\": [";
        for (size_t d = 0; d < divergent[ai].size(); ++d) {
            art << (d ? ", " : "") << "\"" << divergent[ai][d] << "\"";
        }
        art << "]}" << (ai + 1 < arms.size() ? "," : "") << "\n";
    }
    art << " },\n \"overall_pass\": " << (overallPass ? "true" : "false") << "\n}\n";

    std::ofstream ofs(outPath, std::ios::binary);
    ofs << art.str();
    std::cout << "joint-decode-from-adapter: overall " << (overallPass ? "PASS" : "FAIL")
              << " (sig mismatch " << sigMismatch << ", dm mismatch " << dmMismatch
              << ", load fail " << loadFail.size() << "); artifact -> " << outPath << "\n";
    return overallPass ? 0 : 1;
}

// ── THE DEFAULT OUTPUT: the OI-178 adoption wiring (user-ratified 2026-07-26, option 1) ─────────────
// The joint estimator is the PRODUCTION inference layer on the batch/corpus surface. Unless
// --legacy-analysis is given, the standard .ours.json for one score is produced by the joint module's
// decode (fact adapter -> §5 decoder at the all-326 tables + the direct-metric SELECTED weight vector), NOT by the legacy
// analyzeScore pipeline. Tables and weights are the COMPILED-IN EMBEDDED artifacts (ratified
// Decision D1 — provenance-locked at build time, byte-identical to tools/joint_estimator/); the
// <artifact-dir> is no longer read for fitted values. The render below is the C++ counterpart of probe_run.decode_to_regions
// + adoption_measure.region_to_dict — the exact rendering the ratified adoption record (root 77.03,
// RN 64.12, key-local 78.42) was measured through, so a8 over the regenerated corpus reproduces it.
// STAGED SCOPE, AS THE OI-178 ADOPTION LEFT IT: that adoption put the joint estimator on the
// batch/corpus surface only, behind --joint-inference. THAT STAGING IS CLOSED — the 2026-07-27 notation switch put the joint estimator on the in-app notation surface too
// (useJointNotationRecord defaults ON), so both production surfaces are the joint arm and the legacy
// notation path is dormant, awaiting deletion at the OI-180 retirement map. (Until 2026-08-11 this
// sentence read: "the in-app NOTATION layer stays on the legacy analysis (its tables-packaging +
// richer output-surface contract are the named successor increment)". The notation switch made it
// false; the flag-parsing block below was corrected while this one stood, so one file stated both,
// which is worse for a reader than a single false claim. The former wording is kept because the
// staging it describes is the adoption's own history — #12 — and corrected because a comment stating
// what is not true at HEAD is what D-231's TRUE half forbids. Licensed by the user's Ruling 59 of
// `cowork_rulings_2026_08_11_thirteenth_stop.md`; rowed at OPEN_ITEMS.md OI-368 and OI-303.)
// The tool's own default followed at fix plan run 12 (step 1 of the 12-step plan, 2026-12-25): a run without
// a mode flag writes this output, --joint-inference <dir> is still accepted and changes nothing, and the
// legacy pipeline runs only under --legacy-analysis, until it is deleted. Inference is PRESET-INDEPENDENT
// (the ratified mode decision): the three preset dirs converge at the inference fields by construction.

// The chord-symbol / Roman-numeral / grading-quality render primitives (jointPcKeyName,
// jointOursQuality, jointChordSymbol, jointRenderRn) are single-sourced in the joint module
// (composing/analysis/joint/jointrender.h) — the notation output-surface contract §3.2/§5.6
// formatter continuity requires ONE derivation shared by this batch render and the §3.2 record (#6).

// The joint module's tick convention and the engraving's are one number: the fact adapter hands the
// engraving's ticks to the decoder, and the render below divides them by the joint convention (H-S-9).
static_assert(mu::composing::analysis::joint::kJointTicksPerQuarter == mu::engraving::Constants::DIVISION,
              "the joint module's ticks per quarter must equal the engraving's DIVISION");

// A double formatted for round-trip JSON, with a guaranteed decimal so it parses as a float. The
// `duration` field MUST round-trip exactly: a8/compare_analyses recovers ticks-per-beat by dividing
// (end-start ticks)/duration to anchor the ground-truth onsets.
static std::string jointFmtDouble(double v)
{
    char buf[64];
    std::snprintf(buf, sizeof(buf), "%.17g", v);
    std::string s(buf);
    if (s.find_first_of(".eEnN") == std::string::npos) {
        s += ".0";
    }
    return s;
}

// Render one DecodeResult to the .ours.json region schema compare_analyses._load_region reads —
// byte-for-grading-identical to probe_run.decode_to_regions + adoption_measure.region_to_dict.
// Returns the number of regions written (the caller's empty-analysis check reads it).
static int writeJointInferenceJson(const mu::composing::analysis::joint::Piece& piece,
                                   const mu::composing::analysis::joint::DecodeResult& r,
                                   mu::composing::analysis::joint::Vocabulary& vocab,
                                   mu::composing::analysis::joint::ChordCache& cache,
                                   const std::string& sourceName, const std::string& presetName,
                                   std::ostream& out)
{
    namespace joint = mu::composing::analysis::joint;
    out << "{\n";
    out << "  \"source\": \"" << jsonEscape(sourceName) << "\",\n";
    out << "  \"preset\": \"" << jsonEscape(presetName) << "\",\n";
    out << "  \"analysisPath\": \"joint\",\n";
    out << "  \"regions\": [";
    bool first = true;
    int written = 0;
    for (const joint::SegmentSummary& s : r.segments) {
        const joint::LabelClass* cls = vocab.find(s.classKey);
        if (!cls) {
            continue;                            // a decoded class is always in the vocabulary
        }
        const joint::ChordInfo& info = cache.get(*cls, s.tonicPc, s.isMajor);
        const bool hasSeventh = info.fac.has_value() && info.fac->size() == 4;
        // bass role: the factor role of the FIRST event's bass pc, if it is a chord factor
        std::string bassRole;
        const std::optional<int> bass = (s.i >= 0 && s.i < static_cast<int>(piece.evBass.size()))
            ? piece.evBass[s.i] : std::nullopt;
        if (bass.has_value() && info.fac.has_value()) {
            for (const joint::ChordFactor& f : *info.fac) {
                if (f.pc == *bass) { bassRole = f.role; break; }
            }
        }
        // onset pcs = union over events [i, j)
        uint32_t onsetMask = 0;
        for (int e = s.i; e < s.j && e < static_cast<int>(piece.evOnsetPcs.size()); ++e) {
            onsetMask |= static_cast<uint32_t>(piece.evOnsetPcs[e]);
        }
        int noteCount = 0;
        for (int b = 0; b < 12; ++b) {
            if (onsetMask & (1u << b)) { ++noteCount; }
        }
        const int rootPc = info.root.has_value() ? *info.root : -1;
        const std::string quality = joint::jointOursQuality(cls->quality());
        const std::string chordSym = joint::jointChordSymbol(info.root, cls->quality());
        const std::string rn = joint::jointRenderRn(*cls, bassRole, hasSeventh);
        const double durationQ = static_cast<double>(s.endTick - s.startTick)
                                 / static_cast<double>(joint::kJointTicksPerQuarter);
        const int measureNumber = (s.i >= 0 && s.i < static_cast<int>(piece.events.size()))
            ? piece.events[s.i].measure : 0;
        const double beat = (s.i >= 0 && s.i < static_cast<int>(piece.events.size()))
            ? piece.events[s.i].beat : 1.0;

        out << (first ? "\n" : ",\n");
        first = false;
        out << "    {";
        out << "\"measureNumber\": " << measureNumber;
        out << ", \"beat\": " << jointFmtDouble(beat);
        out << ", \"startTick\": " << s.startTick;
        out << ", \"endTick\": " << s.endTick;
        out << ", \"duration\": " << jointFmtDouble(durationQ);
        out << ", \"rootPitchClass\": " << rootPc;
        out << ", \"quality\": \"" << jsonEscape(quality) << "\"";
        out << ", \"chordSymbol\": \"" << jsonEscape(chordSym) << "\"";
        out << ", \"romanNumeral\": \"" << jsonEscape(rn) << "\"";
        out << ", \"key\": \"" << jsonEscape(s.key) << "\"";
        out << ", \"keyConfidence\": 1.0";
        out << ", \"diatonicToKey\": null";
        out << ", \"alternatives\": []";
        if (bass.has_value()) {
            out << ", \"bassPitchClass\": " << *bass;
        } else {
            out << ", \"bassPitchClass\": null";
        }
        out << ", \"bassIsRoot\": " << (bassRole == "root" ? "true" : "false");
        out << ", \"noteCount\": " << noteCount;
        out << ", \"pitchClassSet\": " << onsetMask;
        out << "}";
        ++written;
    }
    out << (first ? "" : "\n  ") << "]\n";
    out << "}\n";
    return written;
}

// The exit code of an EMPTY joint analysis (H-7.5-38, OI-388): the adapter failed, the decode is
// not complete, or no region was written. The output is still written, as before; the code is
// what tells a caller the analysis is empty. Distinct from 1 (every other error of this program)
// and 2 (--validate-slices: an invariant failed).
static constexpr int kExitJointEmptyAnalysis = 3;

// Drive the joint estimator over ONE loaded score and write the .ours.json (the adoption wiring).
// Returns 0 on a non-empty analysis; 1 when the embedded artifacts do not load or the output file
// cannot be opened (nothing written) or written whole (H-7.6-23); kExitJointEmptyAnalysis (3)
// when the analysis is EMPTY — the fact adapter failed, the decode is not complete
// (DecodeResult::complete false: no state reaches the last event, OI-215), or no region was written.
// An empty analysis still writes its output (the empty region list, as before) and adds one
// std::cerr line `joint-inference: EMPTY ANALYSIS for <stem>: <reason>`, so a corpus run counts it
// as a failure instead of a success (H-7.5-38, OI-388; it returned 0 until run 2 of the fix plan).
static int runJointInference(mu::engraving::MasterScore* score, const std::string& stem,
                             const std::string& sourceName, const std::string& presetName,
                             const muse::io::path_t& outputPath)
{
    namespace joint = mu::composing::analysis::joint;

    // The fitted tables AND the SELECTED weight vector are the compiled-in EMBEDDED artifacts
    // (ratified Decision D1) — provenance-locked at build time (#16/#19); no fitted value is
    // read from the filesystem <artifact-dir>. The embedded bytes are byte-identical to the
    // committed tools/joint_estimator/ artifacts (the joint_embedded_tests drift guard), so this
    // decode reproduces the file-based path exactly.
    joint::JointTables tables = joint::JointTables::loadEmbedded("all");
    if (!tables.loaded) {
        std::cerr << "joint-inference: " << tables.error << "\n";
        return 1;
    }
    joint::Vocabulary vocab(tables);
    joint::ChordCache cache;

    const joint::WeightVector selected = joint::selectedWeights();
    joint::FittedAdapter adapter = joint::FittedAdapter::loadEmbedded(selected);
    if (!adapter.loaded()) {
        std::cerr << "joint-inference: " << adapter.error() << "\n";
        return 1;
    }

    joint::AdapterFacts fx = joint::buildAdapterFacts(score, stem);
    joint::DecodeResult r;
    if (fx.ok) {
        r = joint::decodePiece(fx.piece, adapter, vocab, cache, 4, fx.sigFifths, fx.declaredMode);
    }
    // A stem the adapter cannot extract, or one whose decode is empty, still gets its output (an
    // empty region list) so the corpus file set stays whole; the exit code and the EMPTY ANALYSIS
    // line below report it. The 326 WiR-covered pieces (the establishment set) always extract.

    std::ostringstream out;
    const int regionsWritten =
        writeJointInferenceJson(fx.piece, r, vocab, cache, sourceName, presetName, out);
    const std::string json = out.str();
    if (outputPath.empty()) {
        std::cout << json;
        std::cout.flush();
        std::fflush(stdout);
    } else {
        // Match the committed corpus line-ending convention (QIODevice::Text -> CRLF on Windows;
        // OI-137a): the standard .ours.json writer below uses the same path.
        QFile outFile(outputPath.toQString());
        if (!outFile.open(QIODevice::WriteOnly | QIODevice::Truncate | QIODevice::Text)) {
            std::cerr << "joint-inference: cannot open output file: "
                      << outputPath.toQString().toUtf8().toStdString() << "\n";
            return 1;
        }
        const qint64 nWritten = outFile.write(json.data(), static_cast<qint64>(json.size()));
        const bool flushed = outFile.flush();
        outFile.close();
        if (nWritten != static_cast<qint64>(json.size()) || !flushed) {
            // A write that fails is an error, as an open that fails is (H-7.6-23).
            std::cerr << "joint-inference: cannot write output file: "
                      << outputPath.toQString().toUtf8().toStdString() << "\n";
            return 1;
        }
    }

    // The empty-analysis check (H-7.5-38, OI-388): the first reason that holds is reported.
    std::string emptyReason;
    if (!fx.ok) {
        emptyReason = "the fact adapter failed: " + fx.error;
    } else if (!r.complete) {
        emptyReason = "the decode is not complete (" + std::to_string(r.nEvents)
                      + " events; no state reaches the end of the piece)";
    } else if (regionsWritten == 0) {
        emptyReason = "no region written (" + std::to_string(r.segments.size())
                      + " decoded segments)";
    }
    if (!emptyReason.empty()) {
        std::cerr << "joint-inference: EMPTY ANALYSIS for " << stem << ": " << emptyReason << "\n";
        return kExitJointEmptyAnalysis;
    }
    return 0;
}

// Write one diagnostic report to <outputPath> (std::ios::binary, the diagnostic writers'
// discipline: see LINE-ENDING DISCIPLINE at the standard writer in main), or to stdout when no
// output path is given. Returns false, after one std::cerr line, when the file cannot be opened
// or written, so the caller exits 1 instead of reporting success over a missing or partial file
// (H-7.6-23).
static bool writeDiagnosticReport(const muse::io::path_t& outputPath, const std::string& report)
{
    if (outputPath.empty()) {
        std::cout << report;
        return true;
    }
    const std::string path = outputPath.toQString().toStdString();
    std::ofstream ofs(path, std::ios::binary);
    if (ofs) {
        ofs << report;
        ofs.close();
    }
    if (!ofs) {
        std::cerr << "ERROR: cannot write output file: " << path << "\n";
        return false;
    }
    return true;
}

// ══════════════════════════════════════════════════════════════════════════
// --span-study <request.json> — the bounded-context SPAN STUDY's measuring instrument
// (fix plan run 8, piece S; the user's ruling of 2026-12-22, 18:21: measure first, then build).
//
// DIAGNOSTIC ONLY, default OFF. It never changes another flag's output: it runs only when given, every
// other output option beside it is refused, and it returns before every other path. It reads no preset
// value (D-003) and changes nothing in src/: every call it makes is one the joint producer makes.
//
// THE SPANS, in every mode but "product". The fact adapter's Piece is built ONCE per score. Each span is a sub-Piece
// cut from it by joint::subPieceOfEvents, as probe_decoder.sub_piece cuts one (the
// construction OI-206's window study, gen_window_study.py, used as the honest bounded context): the span's
// events by index, the notes whose onset falls in those events (notesByEvent, which already leaves out the
// measure-0 notes), every tick, measure number and per-note covariate kept (the adapter's ap/dp, computed
// on the whole part, ride along), then prepare(). What that changes at a span's edges is what prepare()
// and the factors read (jointdecoder.cpp): a note sounding into the span from before it is absent from the overlap and from the four-beat approach window; the
// first event carries no cadence factor; the fermata context loses a fermata note ending at the first
// event's start or beginning at the last event's end; the last event has no next event for the
// displaced-fermata look; the initial-state prior applies at the span's start. Every span is decoded with
// the adapter's tick-0 key signature and declared mode.
//
// THE DECODE. A span is decoded by the producer's three calls (produceNotationRecord(const Piece&, ...),
// jointnotationproducer.cpp) made one by one, so the table load, the decode and the record's assembly are
// timed apart. On each selection's first step produceNotationRecord itself is also called and its
// segments compared ("producerParity"); one that differs makes the run exit kExitSpanStudyParity.
//
// THE REQUEST (a JSON file) names the mode:
//   "growth"       the study. For each selection {"lo": m, "hi": m, "steps": [n, ...]} (a range of the
//                  adapter's event measures; never measure 0) and each step n: the selection decoded alone
//                  (k = 0), then widened by k*n measures on each side, k = 1, 2, ... A side that passes the
//                  first real measure reaches the score's start (the pickup included); a side that reaches
//                  the last measure reaches the score's end; both together are the whole score, whose
//                  decode is the reference's, made once per score. The in-selection reading: every record
//                  segment spanViewSegments finds overlapping the selection's ticks [its first event's
//                  start, its last event's end), clipped to them, compared as (start, end, tonicPc,
//                  isMajor, classKey). A step is COUNTED when its decode and the previous step's are both
//                  non-empty (empty = zero record segments). Stop test A: the reading equal at two
//                  consecutive non-empty steps; the run goes on to stop test B (equal at three consecutive
//                  non-empty steps) or to the whole score, recording A's step on the way. The reference is
//                  decoded when a selection first reaches the whole score, else after the selections.
//   "fixed-window" gen_window_study.py's windows: at every downbeat query (an event at beat 1.0 in a real
//                  measure) and for each width S in "spans", the measures [m - S/2, m + S - 1 - S/2]
//                  clipped to the real measures, the events in them (the whole Piece when they are all of
//                  them); the (key, class, root) of the segment holding the query tick, beside the whole
//                  Piece's. A query the whole Piece's decode does not cover is skipped, as there.
//   "facts"        no decode: the prepared per-event facts of the whole Piece, then of every span the growth
//                  mode would cut for each selection and step, up to the whole score.
//   "measures"     no decode: the measure table (measure, first event, last event + 1, start and end tick)
//                  the selection generator draws from.
//   "product"      the product's own loop (joint::produceBoundedNotationRecord): each selection, the event measures
//                  {"lo", "hi"} (0, the pickup, included) or the ticks {"startTick", "endTick"} (any ticks, the end
//                  exclusive), under each of "settings" [{"stopTest": "A"|"B", "stepBars": n, "emptyStep":
//                  "E1"|"E2"|"E3", "limitBars": 8|16|32}, ...] (n a whole number from 1; "stepSoundingSetChanges": n
//                  in its place counts boundaries, joint::BoundedSpanStepUnit, and its lines add "stepUnit" and each
//                  step's own ticks, "fromTick" and "toTick"), every step's reading as the growth mode writes it,
//                  then how the growth ended ("ending"), the cut-off mark (D-263), the answering step and the
//                  answer. Nothing of the whole score is read: a step's facts are read in its own measures and the
//                  one on each side ("construction": "reader", the only one). So the output has no measure table
//                  and no count of the score, a step has no event indices, and unlike the growth mode's spans a
//                  step's holds the notes sounding into it from before. No reference is decoded. "reuseAnalyses":
//                  true (default false; for comparing many settings, never for a timing) decodes each distinct
//                  span once per run. "capSelectionS" does not apply: the limit ends a growth.
//                  "guard": true (default false) adds the read record (notemodel::ReadRecorder): a "guard" line for
//                  what the mode read before the selections, and one after each selection line, with the measures
//                  (their start ticks) and the entries each place touched, and the ticks of the last step's
//                  measures with one more on each side ("allowed").
//
// The bars, the widening, the reading inside the selection and the stop tests are the product's own
// (joint/jointboundedspan.h); the growth mode adds the reference, the time caps and both stop tests in one run.
// Optional caps: "capSelectionS" (900 s: one selection at one step) and "capScoreS" (3600 s: the whole
// run). The selection cap is checked before each step against the time spent plus the next decode's
// predicted time (this run's largest decode time per event so far, times the next span's events), and
// after each step against the time spent; a run it stops ends "capSelection". The score cap is HARD: a
// watchdog writes the selection in progress (ending "capScore") and a "truncated" line, then ends the
// process with kExitSpanStudyScoreCap (D-263: a truncated result is marked, never absorbed).
//
// THE OUTPUT is JSON Lines, flushed line by line: "header", "measures" (not product), the mode's lines ("selection" and
// "reference" for growth, "selection" for product, "window" for fixed-window, "facts" for facts), then "end".
// Every timing field's name ends in "Ms"; two runs are identical once those are removed, barring a cap. A region list in the
// .ours.json form ("oursDocument") is the one joint writer's document (writeJointInferenceJson) on one
// line, with an empty "preset" label.
// ══════════════════════════════════════════════════════════════════════════

// The exit codes of --span-study beside 0 (done) and 1 (an error: the request, the adapter, the output).
static constexpr int kExitSpanStudyScoreCap = 4;   // the score cap was hit; the output says where
static constexpr int kExitSpanStudyParity = 5;     // a span's decode differed from produceNotationRecord's

namespace {
namespace ssj = mu::composing::analysis::joint;
namespace ssn = mu::composing::analysis::notemodel;   // the read record

struct SpanStudySelection {
    int lo = 0;
    int hi = 0;
    std::vector<int> steps;
    bool byTicks = false;       // product: the ticks [startTick, endTick) instead of the measures
    int startTick = 0;
    int endTick = 0;
};

struct SpanStudyRequest {
    std::string mode;
    std::vector<SpanStudySelection> selections;   // growth, facts
    std::vector<int> windowSpans;                 // fixed-window
    std::vector<ssj::BoundedSpanSettings> settings;   // product
    bool reuseAnalyses = false;                       // product
    bool guard = false;                               // product
    double capSelectionS = 900.0;
    double capScoreS = 3600.0;
};

const char* spanStudyStopTestName(ssj::BoundedSpanStopTest t)
{
    return t == ssj::BoundedSpanStopTest::A ? "A" : "B";
}

const char* spanStudyEmptyStepName(ssj::BoundedSpanEmptyStep e)
{
    switch (e) {
    case ssj::BoundedSpanEmptyStep::E1: return "E1";
    case ssj::BoundedSpanEmptyStep::E2: return "E2";
    case ssj::BoundedSpanEmptyStep::E3: return "E3";
    }
    return "";
}

// One settings entry's step: "stepBars" or "stepSoundingSetChanges", a whole number from 1; nothing for anything else.
std::optional<ssj::BoundedSpanStepSize> spanStudyReadStep(const muse::JsonObject& o)
{
    const bool byBars = o.contains("stepBars");
    if (byBars == o.contains("stepSoundingSetChanges")) {
        return std::nullopt;
    }
    const muse::JsonValue v = o.value(byBars ? "stepBars" : "stepSoundingSetChanges");
    if (!v.isNumber() || v.toDouble() != v.toInt()) {
        return std::nullopt;
    }
    return ssj::BoundedSpanStepSize { byBars ? ssj::BoundedSpanStepUnit::Bars : ssj::BoundedSpanStepUnit::SoundingSetChanges,
                                      v.toInt() };
}

// The product mode's own fields; returns "" or the error.
std::string spanStudyReadProductFields(const muse::JsonObject& o, SpanStudyRequest& req)
{
    if (o.contains("construction")) {
        const muse::JsonValue c = o.value("construction");
        if (!c.isString() || c.toStdString() != "reader") {
            return "\"construction\" must be \"reader\" (the facts read in the span's own measures)";
        }
    }
    if (o.contains("reuseAnalyses")) {
        if (!o.value("reuseAnalyses").isBool()) {
            return "\"reuseAnalyses\" must be true or false";
        }
        req.reuseAnalyses = o.value("reuseAnalyses").toBool();
    }
    if (o.contains("guard")) {
        if (!o.value("guard").isBool()) {
            return "\"guard\" must be true or false";
        }
        req.guard = o.value("guard").toBool();
    }
    const muse::JsonValue sv = o.value("settings");
    if (!sv.isArray() || sv.toArray().empty()) {
        return "mode product needs a non-empty array \"settings\"";
    }
    const muse::JsonArray sa = sv.toArray();
    for (size_t i = 0; i < sa.size(); ++i) {
        const std::string where = "settings " + std::to_string(i);
        if (!sa.at(i).isObject()) {
            return where + " is not an object";
        }
        const muse::JsonObject so = sa.at(i).toObject();
        const muse::JsonValue stop = so.value("stopTest");
        const muse::JsonValue empty = so.value("emptyStep");
        const std::optional<ssj::BoundedSpanStepSize> step = spanStudyReadStep(so);
        const muse::JsonValue limit = so.value("limitBars");
        ssj::BoundedSpanSettings s = ssj::kPlaceholderBoundedSpanSettings;   // every field is set below, or refused
        bool ok = stop.isString() && empty.isString() && step && limit.isNumber();
        if (ok) {
            const std::string stopName = stop.toStdString();
            const std::string emptyName = empty.toStdString();
            bool stopFound = false;
            for (ssj::BoundedSpanStopTest t : { ssj::BoundedSpanStopTest::A, ssj::BoundedSpanStopTest::B }) {
                if (stopName == spanStudyStopTestName(t)) {
                    s.stopTest = t;
                    stopFound = true;
                }
            }
            bool emptyFound = false;
            for (ssj::BoundedSpanEmptyStep e : { ssj::BoundedSpanEmptyStep::E1, ssj::BoundedSpanEmptyStep::E2,
                                                 ssj::BoundedSpanEmptyStep::E3 }) {
                if (emptyName == spanStudyEmptyStepName(e)) {
                    s.emptyStep = e;
                    emptyFound = true;
                }
            }
            s.requestStep = step;
            s.limitBars = limit.toInt();
            ok = stopFound && emptyFound && ssj::isBoundedSpanSettings(s);
        }
        if (!ok) {
            return where + " needs \"stopTest\" (\"A\", \"B\"), either \"stepBars\" or \"stepSoundingSetChanges\" (a "
                           "whole number from 1), \"emptyStep\" (\"E1\", \"E2\", \"E3\") and \"limitBars\" (8, 16, 32)";
        }
        req.settings.push_back(s);
    }
    return std::string();
}

// Read and check the request; returns "" or the error.
std::string spanStudyReadRequest(const std::string& path, SpanStudyRequest& req)
{
    muse::JsonObject o;
    const std::string err = jointReadJson(path, o);
    if (!err.empty()) {
        return err;
    }
    const muse::JsonValue mode = o.value("mode");
    if (!mode.isString()) {
        return "the request has no string \"mode\": " + path;
    }
    req.mode = mode.toStdString();
    if (req.mode != "growth" && req.mode != "fixed-window" && req.mode != "facts" && req.mode != "measures"
        && req.mode != "product") {
        return "unknown mode '" + req.mode + "' (growth, fixed-window, facts, measures, product)";
    }
    auto readCap = [&](const std::string& name, double& cap) -> std::string {
        if (!o.contains(name)) {
            return std::string();
        }
        const muse::JsonValue v = o.value(name);
        if (!v.isNumber() || !(v.toDouble() > 0.0)) {
            return "\"" + name + "\" must be a number above 0";
        }
        cap = v.toDouble();
        return std::string();
    };
    std::string capErr = readCap("capSelectionS", req.capSelectionS);
    if (capErr.empty()) {
        capErr = readCap("capScoreS", req.capScoreS);
    }
    if (!capErr.empty()) {
        return capErr;
    }
    const bool product = req.mode == "product";
    if (product) {
        const std::string productErr = spanStudyReadProductFields(o, req);
        if (!productErr.empty()) {
            return productErr;
        }
    }
    if (req.mode == "growth" || req.mode == "facts" || product) {
        const muse::JsonValue sv = o.value("selections");
        if (!sv.isArray()) {
            return "mode " + req.mode + " needs an array \"selections\"";
        }
        const muse::JsonArray sa = sv.toArray();
        for (size_t i = 0; i < sa.size(); ++i) {
            const std::string where = "selection " + std::to_string(i);
            if (!sa.at(i).isObject()) {
                return where + " is not an object";
            }
            const muse::JsonObject so = sa.at(i).toObject();
            if (product && (so.contains("startTick") || so.contains("endTick"))) {
                const muse::JsonValue start = so.value("startTick");
                const muse::JsonValue end = so.value("endTick");
                SpanStudySelection s;
                s.byTicks = true;
                s.startTick = start.isNumber() ? start.toInt() : -1;
                s.endTick = end.isNumber() ? end.toInt() : -1;
                if (s.startTick < 0 || s.endTick <= s.startTick || so.contains("lo") || so.contains("hi")) {
                    return where + " needs either \"lo\" and \"hi\" or 0 <= startTick < endTick";
                }
                req.selections.push_back(std::move(s));
                continue;
            }
            const muse::JsonValue lo = so.value("lo");
            const muse::JsonValue hi = so.value("hi");
            const muse::JsonValue st = so.value("steps");
            if (!lo.isNumber() || !hi.isNumber() || (!product && !st.isArray())) {
                return where + " needs the numbers \"lo\" and \"hi\""
                       + (product ? std::string() : std::string(" and an array \"steps\""));
            }
            SpanStudySelection s;
            s.lo = lo.toInt();
            s.hi = hi.toInt();
            if (s.lo < (product ? 0 : 1) || s.hi < s.lo) {
                return where + (product ? " needs 0 <= lo <= hi"
                                : " needs 1 <= lo <= hi (measure 0, the pickup, is never a selection)");
            }
            if (product) {   // the step is one of the settings
                req.selections.push_back(std::move(s));
                continue;
            }
            const muse::JsonArray sta = st.toArray();
            for (size_t j = 0; j < sta.size(); ++j) {
                if (!sta.at(j).isNumber() || sta.at(j).toInt() < 1) {
                    return where + ": every step must be an integer >= 1";
                }
                s.steps.push_back(sta.at(j).toInt());
            }
            if (s.steps.empty()) {
                return where + " names no step";
            }
            req.selections.push_back(std::move(s));
        }
    }
    if (req.mode == "fixed-window") {
        const muse::JsonValue sv = o.value("spans");
        if (!sv.isArray() || sv.toArray().empty()) {
            return "mode fixed-window needs a non-empty array \"spans\" (window widths in measures)";
        }
        const muse::JsonArray sa = sv.toArray();
        for (size_t i = 0; i < sa.size(); ++i) {
            if (!sa.at(i).isNumber() || sa.at(i).toInt() < 1) {
                return "every window width in \"spans\" must be an integer >= 1";
            }
            req.windowSpans.push_back(sa.at(i).toInt());
        }
    }
    return std::string();
}

double spanStudyMsSince(const std::chrono::steady_clock::time_point& t0)
{
    return std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - t0).count();
}

std::string spanStudyMs(double ms)
{
    return fmtDouble(ms, 9);
}

const char* spanStudyBool(bool b)
{
    return b ? "true" : "false";
}

// One span's decode: the producer's three calls, timed apart; the vocabulary and chord cache are kept for the
// region writer.
struct SpanStudyDecode {
    bool ok = false;
    std::string error;
    ssj::DecodeResult result;
    ssj::NotationRecord record;
    std::unique_ptr<ssj::Vocabulary> vocab;
    ssj::ChordCache cache;
    double loadMs = 0.0;
    double decodeMs = 0.0;
    double assemblyMs = 0.0;
};

SpanStudyDecode spanStudyDecode(const ssj::Piece& piece, std::optional<int> sigFifths, const std::string& declaredMode)
{
    SpanStudyDecode d;
    const auto t0 = std::chrono::steady_clock::now();
    ssj::JointTables tables = ssj::JointTables::loadEmbedded("all");
    if (!tables.loaded) {
        d.error = "embedded tables load failed: " + tables.error;
        return d;
    }
    d.vocab = std::make_unique<ssj::Vocabulary>(tables);
    const ssj::WeightVector selected = ssj::selectedWeights();
    ssj::FittedAdapter adapter = ssj::FittedAdapter::loadEmbedded(selected);
    if (!adapter.loaded()) {
        d.error = "embedded adapter load failed: " + adapter.error();
        return d;
    }
    d.loadMs = spanStudyMsSince(t0);
    const auto t1 = std::chrono::steady_clock::now();
    d.result = ssj::decodePiece(piece, adapter, *d.vocab, d.cache, 4, sigFifths, declaredMode);
    d.decodeMs = spanStudyMsSince(t1);
    const auto t2 = std::chrono::steady_clock::now();
    d.record = ssj::assembleNotationRecord(piece, d.result, sigFifths, declaredMode, adapter, *d.vocab, d.cache);
    d.assemblyMs = spanStudyMsSince(t2);
    d.ok = true;
    return d;
}

// produceNotationRecord's segments against a span decode's (the mirror's check).
bool spanStudySameSegments(const ssj::NotationRecord& x, const ssj::NotationRecord& y)
{
    if (x.segments.size() != y.segments.size()) {
        return false;
    }
    for (size_t i = 0; i < x.segments.size(); ++i) {
        const ssj::RecordSegment& s = x.segments[i];
        const ssj::RecordSegment& t = y.segments[i];
        if (s.startTick != t.startTick || s.endTick != t.endTick || s.tonicPc != t.tonicPc
            || s.isMajor != t.isMajor || s.key != t.key || s.classKey != t.classKey || s.rootPc != t.rootPc
            || s.chordSymbol != t.chordSymbol || s.romanNumeral != t.romanNumeral) {
            return false;
        }
    }
    return true;
}

// The decoded segments `segIdx` (all of them when null) in the .ours.json region schema: the one joint writer's
// document, on one line (its newlines are formatting only; every string in it is escaped by jsonEscape).
// `piece` is the Piece the decode read (the writer reads its events and bass per segment).
std::string spanStudyOursDocument(const ssj::Piece& piece, SpanStudyDecode& d, const std::vector<int>* segIdx,
                                  const std::string& sourceName)
{
    ssj::DecodeResult r;
    r.stem = d.result.stem;
    r.totalScore = d.result.totalScore;
    r.nEvents = d.result.nEvents;
    r.complete = d.result.complete;
    if (segIdx) {
        for (int i : *segIdx) {
            r.segments.push_back(d.result.segments[static_cast<size_t>(i)]);
        }
    } else {
        r.segments = d.result.segments;
    }
    std::ostringstream os;
    writeJointInferenceJson(piece, r, *d.vocab, d.cache, sourceName, std::string(), os);
    std::string s = os.str();
    s.erase(std::remove(s.begin(), s.end(), '\n'), s.end());
    return s;
}

// The reading inside a selection (joint::readingInside), as JSON.
std::string spanStudyReadingJson(const std::vector<ssj::RecordSegment>& reading)
{
    std::ostringstream os;
    os << "[";
    for (size_t n = 0; n < reading.size(); ++n) {
        const ssj::RecordSegment& s = reading[n];
        os << (n ? "," : "") << "{\"start\":" << s.startTick << ",\"end\":" << s.endTick << ",\"tonicPc\":" << s.tonicPc
           << ",\"isMajor\":" << spanStudyBool(s.isMajor) << ",\"key\":\"" << jsonEscape(s.key)
           << "\",\"classKey\":\"" << jsonEscape(s.classKey) << "\",\"rootPc\":";
        if (s.rootPc.has_value()) {
            os << *s.rootPc;
        } else {
            os << "null";
        }
        os << ",\"quality\":\"" << jsonEscape(s.quality) << "\",\"chordSymbol\":\"" << jsonEscape(s.chordSymbol)
           << "\",\"romanNumeral\":\"" << jsonEscape(s.romanNumeral) << "\"}";
    }
    os << "]";
    return os.str();
}

// A step's fields that the growth and product modes share: its span, then what was found there. `events`: the growth
// mode's own fields, the span's events in the whole score's facts.
std::string spanStudySpanFields(int k, const ssj::GrowthBars& g, int nEvents, int spanStart, int spanEnd,
                                const std::string& events = std::string())
{
    std::ostringstream os;
    os << "\"k\":" << k << ",\"measureLo\":" << g.barLo << ",\"measureHi\":" << g.barHi << "," << events
       << "\"nEvents\":" << nEvents << ",\"reachesStart\":"
       << spanStudyBool(g.reachesStart) << ",\"reachesEnd\":" << spanStudyBool(g.reachesEnd) << ",\"whole\":"
       << spanStudyBool(g.wholeScore()) << ",\"spanStartTick\":" << spanStart << ",\"spanEndTick\":" << spanEnd;
    return os.str();
}

std::string spanStudyReadingFields(size_t nSegments, bool empty, bool counted, bool changed,
                                   const std::vector<ssj::RecordSegment>& reading)
{
    std::ostringstream os;
    os << "\"nSegments\":" << nSegments << ",\"empty\":" << spanStudyBool(empty) << ",\"counted\":"
       << spanStudyBool(counted) << ",\"changed\":" << (counted ? spanStudyBool(changed) : "null") << ",\"reading\":"
       << spanStudyReadingJson(reading);
    return os.str();
}

// The distinct key signatures (concert fifths) in effect on staff 0, the staff the adapter reads at tick 0,
// over the ticks [a, b).
std::string spanStudyKeySigsJson(mu::engraving::MasterScore* score, int a, int b)
{
    std::set<int> fifths;
    if (score->nstaves() > 0 && score->staff(0)) {
        mu::engraving::Staff* st = score->staff(0);
        fifths.insert(static_cast<int>(st->keySigEvent(mu::engraving::Fraction::fromTicks(a)).concertKey()));
        for (const auto& kv : *st->keyList()) {
            if (kv.first > a && kv.first < b) {
                fifths.insert(static_cast<int>(kv.second.concertKey()));
            }
        }
    }
    std::ostringstream os;
    os << "[";
    bool first = true;
    for (int f : fifths) {
        os << (first ? "" : ",") << f;
        first = false;
    }
    os << "]";
    return os.str();
}

// The growth mode's selection run in progress, and the output: shared with the score cap's watchdog.
struct SpanStudyRun {
    bool active = false;
    std::string head;                 // the selection line's opening fields
    std::vector<std::string> steps;   // one JSON object per step
    int stopA = -1;
    int stopB = -1;
    int parity = -1;                  // -1 not checked yet, 0 differs, 1 equal
    std::string keySigs = "[]";       // over the largest span reached
    std::chrono::steady_clock::time_point t0;
};

struct SpanStudyOut {
    std::mutex mutex;                 // guards every member below and every write to `file`
    std::ofstream file;
    bool failed = false;
    std::string during;               // what the run is doing (for the truncated line)
    SpanStudyRun run;
};

std::string spanStudyRunLine(const SpanStudyRun& run, const std::string& end)
{
    std::ostringstream os;
    os << run.head << ",\"steps\":[";
    for (size_t i = 0; i < run.steps.size(); ++i) {
        os << (i ? "," : "") << run.steps[i];
    }
    os << "],\"stopA\":";
    if (run.stopA >= 0) {
        os << run.stopA;
    } else {
        os << "null";
    }
    os << ",\"stopB\":";
    if (run.stopB >= 0) {
        os << run.stopB;
    } else {
        os << "null";
    }
    os << ",\"end\":\"" << end << "\",\"producerParity\":"
       << (run.parity < 0 ? "null" : spanStudyBool(run.parity == 1)) << ",\"keySigInRange\":" << run.keySigs
       << ",\"elapsedMs\":" << spanStudyMs(spanStudyMsSince(run.t0)) << "}";
    return os.str();
}

// Write one line; the caller holds out.mutex.
void spanStudyWriteLocked(SpanStudyOut& out, const std::string& line)
{
    out.file << line << '\n';
    out.file.flush();
    if (!out.file) {
        out.failed = true;
    }
}

void spanStudyWrite(SpanStudyOut& out, const std::string& line)
{
    std::lock_guard<std::mutex> lk(out.mutex);
    spanStudyWriteLocked(out, line);
}

void spanStudySetDuring(SpanStudyOut& out, const std::string& what)
{
    std::lock_guard<std::mutex> lk(out.mutex);
    out.during = what;
}

// The prepared per-event facts of `p` (field order: spanStudyFactFields), its event l numbered globalOffset + l.
const char* const kSpanStudyFactFields
    = "[\"event\",\"start\",\"end\",\"measure\",\"beat\",\"mc\",\"ferm\",\"bassPc\",\"onsetPcs\",\"fermCtx\","
      "\"overlapPcs\",\"approachPcs\",\"hasNext\",\"notes\"]";
const char* const kSpanStudyNoteFields
    = "[\"onset\",\"dur\",\"pc\",\"midi\",\"lof\",\"part\",\"measure\",\"mc\",\"ap\",\"dp\",\"tied\",\"ferm\"]";

std::string spanStudyFactsJson(const ssj::Piece& p, int globalOffset)
{
    std::ostringstream os;
    os << "[";
    const int n = static_cast<int>(p.events.size());
    for (int l = 0; l < n; ++l) {
        const size_t e = static_cast<size_t>(l);
        const ssj::EventRec& ev = p.events[e];
        os << (l ? "," : "") << "[" << (globalOffset + l) << "," << ev.start << "," << ev.end << "," << ev.measure
           << "," << jointBeatStr(ev.beat) << "," << ev.mc << "," << ev.ferm << ",";
        if (p.evBass[e].has_value()) {
            os << *p.evBass[e];
        } else {
            os << "null";
        }
        os << "," << static_cast<unsigned>(p.evOnsetPcs[e]) << "," << static_cast<int>(p.evFermCtx[e]) << ","
           << static_cast<unsigned>(p.overlapPcs(l, l + 1)) << "," << static_cast<unsigned>(p.approachWindowPcs(l))
           << "," << (l + 1 < n ? 1 : 0) << ",[";
        for (size_t k = 0; k < p.notesByEvent[e].size(); ++k) {
            const ssj::NoteRec& nr = p.notes[static_cast<size_t>(p.notesByEvent[e][k])];
            os << (k ? "," : "") << "[" << nr.onset << "," << nr.dur << "," << nr.pc << "," << nr.midi << ","
               << nr.lof << "," << nr.part << "," << nr.measure << "," << nr.mc << "," << nr.ap << "," << nr.dp
               << "," << nr.tied << "," << nr.ferm << "]";
        }
        os << "]]";
    }
    os << "]";
    return os.str();
}

// A decode's segments as (start, end, key, class, root) rows, and the row holding a tick (gen_window_study's
// SegLookup.at: the committed segments do not overlap, so the first that holds the tick is the one).
struct SpanStudyRow {
    int start = 0;
    int end = 0;
    std::string key;
    std::string classKey;
    std::optional<int> root;
};

std::vector<SpanStudyRow> spanStudyRows(const ssj::DecodeResult& r)
{
    std::vector<SpanStudyRow> rows;
    for (const ssj::SegmentSummary& s : r.segments) {
        rows.push_back({ s.startTick, s.endTick, s.key, s.classKey, s.rootPc });
    }
    return rows;
}

const SpanStudyRow* spanStudyAt(const std::vector<SpanStudyRow>& rows, int tick)
{
    for (const SpanStudyRow& r : rows) {
        if (r.start <= tick && tick < r.end) {
            return &r;
        }
    }
    return nullptr;
}

std::string spanStudyRowJson(const SpanStudyRow& r)
{
    std::ostringstream os;
    os << "\"key\":\"" << jsonEscape(r.key) << "\",\"class\":\"" << jsonEscape(r.classKey) << "\",\"root\":";
    if (r.root.has_value()) {
        os << *r.root;
    } else {
        os << "null";
    }
    return os.str();
}

// ── the growth mode ──
int spanStudyGrowth(SpanStudyOut& out, mu::engraving::MasterScore* score, const ssj::AdapterFacts& fx,
                    const ssj::EventBars& bars, const SpanStudyRequest& req, const std::string& sourceName,
                    bool& parityFailed)
{
    const ssj::Piece& whole = fx.piece;
    const double capSelMs = req.capSelectionS * 1000.0;

    std::optional<SpanStudyDecode> reference;
    bool referenceBySelection = false;
    auto ensureReference = [&]() -> SpanStudyDecode& {
        if (!reference.has_value()) {
            reference.emplace(spanStudyDecode(whole, fx.sigFifths, fx.declaredMode));
        }
        return *reference;
    };

    for (size_t si = 0; si < req.selections.size(); ++si) {
        const SpanStudySelection& sel = req.selections[si];
        int s0 = 0;
        int s1 = 0;
        const bool found = ssj::eventRangeOfBars(whole, sel.lo, sel.hi, s0, s1);
        for (int n : sel.steps) {
            std::ostringstream head;
            head << "{\"type\":\"selection\",\"index\":" << si << ",\"lo\":" << sel.lo << ",\"hi\":" << sel.hi
                 << ",\"step\":" << n;
            if (!found) {
                spanStudyWrite(out, head.str() + ",\"error\":\"no event in these measures\"}");
                continue;
            }
            const int a = whole.events[static_cast<size_t>(s0)].start;
            const int b = whole.events[static_cast<size_t>(s1 - 1)].end;
            head << ",\"selEventLo\":" << s0 << ",\"selEventHi\":" << s1 << ",\"selStartTick\":" << a
                 << ",\"selEndTick\":" << b;
            const auto runT0 = std::chrono::steady_clock::now();
            {
                std::lock_guard<std::mutex> lk(out.mutex);
                out.run = SpanStudyRun();
                out.run.active = true;
                out.run.head = head.str();
                out.run.t0 = runT0;
            }
            ssj::ReadingRun run(ssj::BoundedSpanEmptyStep::E1);
            int stopA = -1;
            int stopB = -1;
            double msPerEvent = 0.0;   // this run's largest decode time per event so far
            std::string end;
            for (int k = 0;; ++k) {
                const ssj::GrowthSpan g = ssj::growthSpan(whole, bars, { sel.lo, sel.hi, s0, s1 }, n, k);
                const int e0 = g.eventLo;
                const int e1 = g.eventHi;
                const bool isWhole = g.wholeScore();
                if (k > 0) {
                    const double predicted = (isWhole && reference.has_value()) ? 0.0 : msPerEvent * (e1 - e0);
                    if (spanStudyMsSince(runT0) + predicted > capSelMs) {
                        end = "capSelection";
                        break;
                    }
                }
                spanStudySetDuring(out, "selection " + std::to_string(si) + " step " + std::to_string(n) + " k "
                                   + std::to_string(k));
                double sliceMs = 0.0;
                bool reused = false;
                SpanStudyDecode local;
                SpanStudyDecode* d = nullptr;
                ssj::Piece sub;
                const ssj::Piece* piece = &whole;
                if (isWhole) {
                    reused = reference.has_value();
                    d = &ensureReference();
                    referenceBySelection = true;
                } else {
                    const auto ts = std::chrono::steady_clock::now();
                    sub = ssj::subPieceOfEvents(whole, e0, e1);
                    sliceMs = spanStudyMsSince(ts);
                    piece = &sub;
                    local = spanStudyDecode(sub, fx.sigFifths, fx.declaredMode);
                    d = &local;
                }
                if (!d->ok) {
                    std::cerr << "span-study: " << d->error << "\n";
                    return 1;
                }
                if (!reused && e1 > e0) {
                    msPerEvent = std::max(msPerEvent, d->decodeMs / static_cast<double>(e1 - e0));
                }
                if (k == 0) {
                    // the mirror's check: produceNotationRecord itself, on the same Piece
                    const ssj::NotationRecordResult pr = ssj::produceNotationRecord(*piece, fx.sigFifths,
                                                                                    fx.declaredMode);
                    const bool same = pr.ok && spanStudySameSegments(pr.record, d->record);
                    if (!same) {
                        parityFailed = true;
                    }
                    std::lock_guard<std::mutex> lk(out.mutex);
                    out.run.parity = same ? 1 : 0;
                }
                const std::vector<ssj::RecordSegment> reading = ssj::readingInside(d->record, a, b);
                const std::vector<int> segIdx = ssj::spanViewSegments(d->record, a, b);
                const bool empty = d->record.segments.empty();
                run.add(empty, reading);
                if (run.holds(ssj::BoundedSpanStopTest::A) && stopA < 0) {
                    stopA = k;
                }
                const int spanStart = whole.events[static_cast<size_t>(e0)].start;
                const int spanEnd = whole.events[static_cast<size_t>(e1 - 1)].end;
                std::ostringstream st;
                st << "{" << spanStudySpanFields(k, g, e1 - e0, spanStart, spanEnd, "\"eventLo\":" + std::to_string(e0)
                                                 + ",\"eventHi\":" + std::to_string(e1) + ",")
                   << ",\"sliceMs\":" << spanStudyMs(sliceMs) << ",\"loadMs\":" << spanStudyMs(d->loadMs)
                   << ",\"decodeMs\":" << spanStudyMs(d->decodeMs) << ",\"assemblyMs\":" << spanStudyMs(d->assemblyMs)
                   << ",\"reusedReference\":" << spanStudyBool(reused) << ",\"complete\":"
                   << spanStudyBool(d->result.complete) << ","
                   << spanStudyReadingFields(d->record.segments.size(), empty, run.counted(), run.changed(), reading)
                   << ",\"oursDocument\":" << spanStudyOursDocument(*piece, *d, &segIdx, sourceName) << "}";
                const std::string keySigs = spanStudyKeySigsJson(score, spanStart, spanEnd);
                {
                    std::lock_guard<std::mutex> lk(out.mutex);
                    out.run.steps.push_back(st.str());
                    out.run.stopA = stopA;
                    out.run.keySigs = keySigs;
                }
                if (run.holds(ssj::BoundedSpanStopTest::B)) {
                    stopB = k;
                    end = "stopB";
                    break;
                }
                if (isWhole) {
                    end = "whole";
                    break;
                }
                if (spanStudyMsSince(runT0) > capSelMs) {
                    end = "capSelection";
                    break;
                }
            }
            std::lock_guard<std::mutex> lk(out.mutex);
            out.run.stopB = stopB;
            spanStudyWriteLocked(out, spanStudyRunLine(out.run, end));
            out.run = SpanStudyRun();
        }
    }

    // the whole-score reference: its regions, and its reading of every selection
    spanStudySetDuring(out, "reference");
    SpanStudyDecode& ref = ensureReference();
    if (!ref.ok) {
        std::cerr << "span-study: " << ref.error << "\n";
        return 1;
    }
    std::ostringstream os;
    os << "{\"type\":\"reference\",\"complete\":" << spanStudyBool(ref.result.complete) << ",\"nSegments\":"
       << ref.record.segments.size() << ",\"decodedForSelection\":" << spanStudyBool(referenceBySelection)
       << ",\"loadMs\":" << spanStudyMs(ref.loadMs) << ",\"decodeMs\":" << spanStudyMs(ref.decodeMs)
       << ",\"assemblyMs\":" << spanStudyMs(ref.assemblyMs)
       << ",\"oursDocument\":" << spanStudyOursDocument(whole, ref, nullptr, sourceName) << ",\"selections\":[";
    bool first = true;
    for (size_t si = 0; si < req.selections.size(); ++si) {
        int s0 = 0;
        int s1 = 0;
        if (!ssj::eventRangeOfBars(whole, req.selections[si].lo, req.selections[si].hi, s0, s1)) {
            continue;
        }
        const int a = whole.events[static_cast<size_t>(s0)].start;
        const int b = whole.events[static_cast<size_t>(s1 - 1)].end;
        const std::vector<int> segIdx = ssj::spanViewSegments(ref.record, a, b);
        os << (first ? "" : ",") << "{\"index\":" << si << ",\"reading\":"
           << spanStudyReadingJson(ssj::readingInside(ref.record, a, b))
           << ",\"oursDocument\":" << spanStudyOursDocument(whole, ref, &segIdx, sourceName) << "}";
        first = false;
    }
    os << "]}";
    spanStudyWrite(out, os.str());
    return 0;
}

// ── the product mode ──
const char* spanStudyEndingName(ssj::BoundedSpanEnding e)
{
    switch (e) {
    case ssj::BoundedSpanEnding::Settled: return "settled";
    case ssj::BoundedSpanEnding::WholeScore: return "whole";
    case ssj::BoundedSpanEnding::Limit: return "limit";
    case ssj::BoundedSpanEnding::EmptyStep: return "emptyStep";
    case ssj::BoundedSpanEnding::NoEvents: return "noEvents";
    }
    return "";
}

// The read record as a "guard" line. `allowed`: the measures of [spanStart, spanEnd) and one more on each side.
std::string spanStudyGuardLine(const mu::engraving::MasterScore* score, const std::string& scope,
                               const ssn::ReadRecord& record, int spanStart, int spanEnd)
{
    using mu::engraving::Fraction;
    using mu::engraving::Measure;
    std::ostringstream os;
    os << "{\"type\":\"guard\",\"scope\":\"" << scope << "\",\"allowed\":";
    const Measure* first = spanStart < spanEnd ? score->tick2measure(Fraction::fromTicks(spanStart)) : nullptr;
    const Measure* last = first ? score->tick2measure(Fraction::fromTicks(spanEnd - 1)) : nullptr;
    if (first && last) {
        first = first->prevMeasure() ? first->prevMeasure() : first;
        last = last->nextMeasure() ? last->nextMeasure() : last;
        os << "[" << first->tick().ticks() << "," << last->endTick().ticks() << "]";
    } else {
        os << "null";
    }
    os << ",\"places\":{";
    bool firstPlace = true;
    for (int i = 0; i < static_cast<int>(ssn::ReadPlace::Count); ++i) {
        const ssn::ReadPlace place = static_cast<ssn::ReadPlace>(i);
        const ssn::ReadRecord::Place& p = record.at(place);
        if (p.entries == 0) {
            continue;
        }
        std::set<int> measures;
        for (int tick : p.ticks) {
            const Measure* m = score->tick2measure(Fraction::fromTicks(std::max(0, tick)));
            measures.insert(m ? m->tick().ticks() : tick);
        }
        os << (firstPlace ? "" : ",") << "\"" << ssn::readPlaceName(place) << "\":{\"measures\":[";
        firstPlace = false;
        bool firstMeasure = true;
        for (int m : measures) {
            os << (firstMeasure ? "" : ",") << m;
            firstMeasure = false;
        }
        os << "],\"entries\":" << p.entries << ",\"largestPass\":" << p.largestPass << "}";
    }
    os << "}}";
    return os.str();
}

int spanStudyProduct(SpanStudyOut& out, const mu::engraving::MasterScore* score, const std::string& stem,
                     const SpanStudyRequest& req, ssn::ReadRecorder* guard)
{
    if (guard) {
        spanStudyWrite(out, spanStudyGuardLine(score, "tool", guard->take(), 0, 0));
    }
    // "reuseAnalyses": the analyses made so far (without their slices, which no line writes), by the ticks of their
    // events, the score's ends they reach and whether the span starts in the first measure, where the opening
    // signature's prior applies: past a silence the same events can differ in these, and decode apart
    std::map<std::tuple<int, int, bool, bool, bool>, ssj::NotationRecordResult> analyses;
    const ssj::SpanAnalysis reusing = [&](const ssj::AdapterFacts& facts) {
        const std::vector<ssj::EventRec>& events = facts.piece.events;   // never empty: the loop's spans hold events
        const auto key = std::make_tuple(events.front().start, events.back().end, facts.reachesStart, facts.reachesEnd,
                                         facts.startsInFirstMeasure);
        auto it = analyses.find(key);
        if (it == analyses.end()) {
            ssj::NotationRecordResult r = ssj::produceSpanRecord(facts);
            r.record.slices.clear();
            it = analyses.emplace(key, std::move(r)).first;
        }
        return it->second;
    };

    for (size_t si = 0; si < req.selections.size(); ++si) {
        const SpanStudySelection& sel = req.selections[si];
        const int a = sel.byTicks ? sel.startTick : ssj::barStartTick(score, sel.lo);
        const int b = sel.byTicks ? sel.endTick : ssj::barStartTick(score, sel.hi + 1);
        for (const ssj::BoundedSpanSettings& set : req.settings) {
            std::ostringstream head;
            head << "{\"type\":\"selection\",\"index\":" << si;
            if (!sel.byTicks) {
                head << ",\"lo\":" << sel.lo << ",\"hi\":" << sel.hi;
            }
            const ssj::BoundedSpanStepSize step = set.step();
            const bool byBars = step.unit == ssj::BoundedSpanStepUnit::Bars;
            head << ",\"step\":" << step.count << (byBars ? "" : ",\"stepUnit\":\"soundingSetChanges\"")
                 << ",\"stopTest\":\"" << spanStudyStopTestName(set.stopTest)
                 << "\",\"emptyStep\":\"" << spanStudyEmptyStepName(set.emptyStep) << "\",\"limitBars\":" << set.limitBars;
            if (a >= b) {
                spanStudyWrite(out, head.str() + ",\"error\":\"the score has none of these measures\"}");
                continue;
            }
            head << ",\"selStartTick\":" << a << ",\"selEndTick\":" << b;
            const std::string during = "selection " + std::to_string(si) + " settings " + std::string(
                spanStudyStopTestName(set.stopTest)) + " " + std::to_string(step.count)
                                       + (byBars ? " " : " sounding-set changes ")
                                       + spanStudyEmptyStepName(set.emptyStep) + " " + std::to_string(set.limitBars);
            const auto t0 = std::chrono::steady_clock::now();
            {
                std::lock_guard<std::mutex> lk(out.mutex);
                out.run = SpanStudyRun();
                out.run.active = true;
                out.run.head = head.str();
                out.run.t0 = t0;
                out.during = during;
            }
            auto stepT0 = t0;
            int guardStart = 0;   // the last step's span
            int guardEnd = 0;
            const ssj::BoundedSpanObserver observer = [&](const ssj::BoundedSpanStep& s) {
                // a boundary step may end in a silence, past its events
                guardStart = byBars ? s.spanStartTick : std::min(s.spanStartTick, s.fromTick);
                guardEnd = byBars ? s.spanEndTick : std::max(s.spanEndTick, s.toTick);
                const double stepMs = spanStudyMsSince(stepT0);   // the step's own fact read included
                const std::string line = "{" + spanStudySpanFields(s.step, s.span, s.events, s.spanStartTick, s.spanEndTick)
                                         + (byBars ? std::string() : ",\"fromTick\":" + std::to_string(s.fromTick)
                                            + ",\"toTick\":" + std::to_string(s.toTick))
                                         + ",\"stepMs\":" + spanStudyMs(stepMs) + ","
                                         + spanStudyReadingFields(static_cast<size_t>(s.segments), s.empty, s.counted,
                                                                  s.changed, s.reading) + "}";
                std::lock_guard<std::mutex> lk(out.mutex);
                out.run.steps.push_back(line);
                stepT0 = std::chrono::steady_clock::now();
            };
            const ssj::BoundedSpanResult r
                = req.reuseAnalyses ? ssj::growBoundedSpan(score, stem, a, b, set, {}, reusing, observer)
                                    : ssj::produceBoundedNotationRecord(score, stem, a, b, set, {}, observer);
            const double growthMs = spanStudyMsSince(t0);
            if (!r.ok) {
                std::cerr << "span-study: " << r.error << "\n";
                return 1;
            }
            std::ostringstream os;
            os << head.str() << ",\"steps\":[";
            std::lock_guard<std::mutex> lk(out.mutex);
            for (size_t i = 0; i < out.run.steps.size(); ++i) {
                os << (i ? "," : "") << out.run.steps[i];
            }
            os << "],\"ending\":\"" << spanStudyEndingName(r.ending) << "\",\"cutOff\":" << spanStudyBool(r.cutOff())
               << ",\"stopTestHeld\":" << spanStudyBool(r.stopTestHeld) << ",\"answered\":" << spanStudyBool(r.answered)
               << ",\"answerStep\":";
            if (r.answered) {
                os << r.answerStep;
            } else {
                os << "null";
            }
            os << ",\"lastStep\":" << r.lastStep << ",\"recordStartTick\":" << r.record.spanStartTick
               << ",\"recordEndTick\":" << r.record.spanEndTick << ",\"answer\":" << spanStudyReadingJson(r.record.segments)
               << ",\"growthMs\":" << spanStudyMs(growthMs) << "}";
            spanStudyWriteLocked(out, os.str());
            if (guard) {
                spanStudyWriteLocked(out, spanStudyGuardLine(score, "selection", guard->take(), guardStart, guardEnd));
            }
            out.run = SpanStudyRun();
        }
    }
    return 0;
}

// ── the fixed-window mode ──
int spanStudyFixedWindow(SpanStudyOut& out, const ssj::AdapterFacts& fx, const ssj::EventBars& bars,
                         const SpanStudyRequest& req)
{
    const ssj::Piece& whole = fx.piece;
    const int nEv = static_cast<int>(whole.events.size());
    std::map<std::pair<int, int>, std::vector<SpanStudyRow> > decoded;   // by event range
    double decodeMsTotal = 0.0;
    int decodes = 0;
    auto rowsFor = [&](int lo, int hi, std::string& err) -> const std::vector<SpanStudyRow>* {
        const auto key = std::make_pair(lo, hi);
        const auto it = decoded.find(key);
        if (it != decoded.end()) {
            return &it->second;
        }
        spanStudySetDuring(out, "window events " + std::to_string(lo) + ".." + std::to_string(hi));
        SpanStudyDecode d;
        if (lo == 0 && hi == nEv) {
            d = spanStudyDecode(whole, fx.sigFifths, fx.declaredMode);
        } else {
            const ssj::Piece sub = ssj::subPieceOfEvents(whole, lo, hi);
            d = spanStudyDecode(sub, fx.sigFifths, fx.declaredMode);
        }
        if (!d.ok) {
            err = d.error;
            return nullptr;
        }
        decodeMsTotal += d.decodeMs;
        ++decodes;
        return &decoded.emplace(key, spanStudyRows(d.result)).first->second;
    };

    std::string err;
    const std::vector<SpanStudyRow>* wholeRows = rowsFor(0, nEv, err);
    if (!wholeRows) {
        std::cerr << "span-study: " << err << "\n";
        return 1;
    }
    int queries = 0;
    int skipped = 0;
    for (const ssj::EventRec& ev : whole.events) {
        if (!(ev.beat == 1.0 && ev.measure >= bars.first)) {
            continue;
        }
        const SpanStudyRow* w = spanStudyAt(*wholeRows, ev.start);
        if (!w) {
            ++skipped;
            continue;
        }
        ++queries;
        std::ostringstream os;
        os << "{\"type\":\"window\",\"tick\":" << ev.start << ",\"measure\":" << ev.measure << ",\"whole\":{"
           << spanStudyRowJson(*w) << "},\"spans\":{";
        for (size_t si = 0; si < req.windowSpans.size(); ++si) {
            const int width = req.windowSpans[si];
            const int half = width / 2;
            const int mLo = std::max(bars.first, ev.measure - half);
            const int mHi = std::min(bars.last, ev.measure + (width - 1 - half));
            int lo = 0;
            int hi = nEv;
            ssj::eventRangeOfBars(whole, mLo, mHi, lo, hi);
            const std::vector<SpanStudyRow>* rows = rowsFor(lo, hi, err);
            if (!rows) {
                std::cerr << "span-study: " << err << "\n";
                return 1;
            }
            const SpanStudyRow* r = spanStudyAt(*rows, ev.start);
            os << (si ? "," : "") << "\"" << width << "\":{";
            if (r) {
                os << spanStudyRowJson(*r);
            } else {
                os << "\"reading\":null";
            }
            os << ",\"eventLo\":" << lo << ",\"eventHi\":" << hi << ",\"clippedToWhole\":"
               << spanStudyBool(lo == 0 && hi == nEv) << "}";
        }
        os << "}}";
        spanStudyWrite(out, os.str());
    }
    std::ostringstream os;
    os << "{\"type\":\"windows\",\"queries\":" << queries << ",\"skippedNoWholeReading\":" << skipped
       << ",\"decodes\":" << decodes << ",\"decodeMs\":" << spanStudyMs(decodeMsTotal) << "}";
    spanStudyWrite(out, os.str());
    return 0;
}

// ── the facts mode ──
int spanStudyFacts(SpanStudyOut& out, const ssj::AdapterFacts& fx, const ssj::EventBars& bars,
                   const SpanStudyRequest& req)
{
    const ssj::Piece& whole = fx.piece;
    const int nEv = static_cast<int>(whole.events.size());
    spanStudyWrite(out, "{\"type\":\"facts\",\"scope\":\"whole\",\"eventLo\":0,\"eventHi\":" + std::to_string(nEv)
                   + ",\"events\":" + spanStudyFactsJson(whole, 0) + "}");
    for (size_t si = 0; si < req.selections.size(); ++si) {
        const SpanStudySelection& sel = req.selections[si];
        int s0 = 0;
        int s1 = 0;
        const bool found = ssj::eventRangeOfBars(whole, sel.lo, sel.hi, s0, s1);
        for (int n : sel.steps) {
            if (!found) {
                spanStudyWrite(out, "{\"type\":\"facts\",\"scope\":\"span\",\"index\":" + std::to_string(si)
                               + ",\"step\":" + std::to_string(n) + ",\"error\":\"no event in these measures\"}");
                continue;
            }
            for (int k = 0;; ++k) {
                const ssj::GrowthSpan g = ssj::growthSpan(whole, bars, { sel.lo, sel.hi, s0, s1 }, n, k);
                const int e0 = g.eventLo;
                const int e1 = g.eventHi;
                const bool isWhole = g.wholeScore();
                const std::string events = isWhole ? spanStudyFactsJson(whole, 0)
                                                   : spanStudyFactsJson(ssj::subPieceOfEvents(whole, e0, e1), e0);
                spanStudyWrite(out, "{\"type\":\"facts\",\"scope\":\"span\",\"index\":" + std::to_string(si)
                               + ",\"step\":" + std::to_string(n) + ",\"k\":" + std::to_string(k) + ",\"eventLo\":"
                               + std::to_string(e0) + ",\"eventHi\":" + std::to_string(e1) + ",\"whole\":"
                               + spanStudyBool(isWhole) + ",\"events\":" + events + "}");
                if (isWhole) {
                    break;
                }
            }
        }
    }
    return 0;
}
} // namespace

// Drive --span-study over ONE loaded score (see the block comment above). Returns the process exit code.
static int runSpanStudy(mu::engraving::MasterScore* score, const std::string& stem, const std::string& sourceName,
                        const std::string& requestPath, const std::string& outPath)
{
    namespace joint = mu::composing::analysis::joint;
    const auto t0 = std::chrono::steady_clock::now();

    SpanStudyRequest req;
    const std::string reqErr = spanStudyReadRequest(requestPath, req);
    if (!reqErr.empty()) {
        std::cerr << "span-study: " << reqErr << "\n";
        return 1;
    }
    std::optional<ssn::ReadRecorder> guard;
    if (req.guard) {
        guard.emplace();
    }
    const auto ta = std::chrono::steady_clock::now();
    // the product mode reads its passages itself; every other mode cuts its spans from the whole score's facts
    const bool product = req.mode == "product";
    const joint::AdapterFacts fx = product ? joint::buildScoreFacts(score, stem) : joint::buildAdapterFacts(score, stem);
    const double adapterMs = spanStudyMsSince(ta);
    if (!fx.ok) {
        std::cerr << "span-study: the fact adapter failed: " << fx.error << "\n";
        return 1;
    }
    const joint::EventBars bars = joint::eventBars(fx.piece);

    SpanStudyOut out;
    out.file.open(outPath, std::ios::binary | std::ios::trunc);
    if (!out.file) {
        std::cerr << "span-study: cannot open output file: " << outPath << "\n";
        return 1;
    }

    // the header: the score, the decode's inputs, the measure bounds, staff 0's key signatures, the caps
    std::ostringstream h;
    h << "{\"type\":\"header\",\"tool\":\"batch_analyze --span-study\",\"mode\":\"" << jsonEscape(req.mode)
      << "\",\"stem\":\"" << jsonEscape(stem) << "\",\"source\":\"" << jsonEscape(sourceName) << "\"";
    if (!product) {
        h << ",\"nEvents\":" << fx.piece.events.size() << ",\"nNotes\":" << fx.piece.notes.size();
    }
    h << ",\"sigFifths\":";
    if (fx.sigFifths.has_value()) {
        h << *fx.sigFifths;
    } else {
        h << "null";
    }
    h << ",\"declaredMode\":\"" << jsonEscape(fx.declaredMode) << "\",\"segCap\":4";
    if (!product) {
        h << ",\"measureMin\":" << bars.first << ",\"measureMax\":" << bars.last << ",\"measuresMonotone\":"
          << spanStudyBool(bars.monotone) << ",\"keySignatureChanges\":[";
    }
    if (!product && score->nstaves() > 0 && score->staff(0)) {
        bool first = true;
        for (const auto& kv : *score->staff(0)->keyList()) {
            ssn::recordRead(ssn::ReadPlace::ToolKeyList, kv.first);
            h << (first ? "" : ",") << "[" << kv.first << "," << static_cast<int>(kv.second.concertKey()) << "]";
            first = false;
        }
    }
    h << (product ? "" : "]") << ",\"capSelectionS\":" << fmtDouble(req.capSelectionS, 9) << ",\"capScoreS\":"
      << fmtDouble(req.capScoreS, 9) << ",\"adapterMs\":" << spanStudyMs(adapterMs);
    if (req.mode == "growth") {
        h << ",\"readingIdentity\":[\"start\",\"end\",\"tonicPc\",\"isMajor\",\"classKey\"],\"stopAEqualSteps\":2,"
             "\"stopBEqualSteps\":3,\"selections\":" << req.selections.size();
    } else if (product) {
        h << ",\"readingIdentity\":[\"start\",\"end\",\"tonicPc\",\"isMajor\",\"classKey\"],\"construction\":\"reader\","
             "\"reuseAnalyses\":" << spanStudyBool(req.reuseAnalyses) << ",\"selections\":" << req.selections.size()
          << ",\"settings\":" << req.settings.size();
    } else if (req.mode == "facts") {
        h << ",\"factFields\":" << kSpanStudyFactFields << ",\"noteFields\":" << kSpanStudyNoteFields;
    } else if (req.mode == "fixed-window") {
        h << ",\"spans\":[";
        for (size_t i = 0; i < req.windowSpans.size(); ++i) {
            h << (i ? "," : "") << req.windowSpans[i];
        }
        h << "]";
    }
    h << "}";
    spanStudyWrite(out, h.str());

    std::ostringstream m;
    m << "{\"type\":\"measures\",\"measureMin\":" << bars.first << ",\"measureMax\":" << bars.last << ",\"monotone\":"
      << spanStudyBool(bars.monotone) << ",\"rows\":[";
    for (size_t i = 0; i < bars.rows.size(); ++i) {
        const joint::EventBars::Row& r = bars.rows[i];
        ssn::recordRead(ssn::ReadPlace::ToolTable, fx.piece.events[static_cast<size_t>(r.eventLo)].start);
        m << (i ? "," : "") << "[" << r.bar << "," << r.eventLo << "," << r.eventHi << ","
          << fx.piece.events[static_cast<size_t>(r.eventLo)].start << ","
          << fx.piece.events[static_cast<size_t>(r.eventHi - 1)].end << "]";
    }
    m << "]}";
    if (!product) {
        spanStudyWrite(out, m.str());
    }

    // the score cap: HARD. On timeout the watchdog writes the selection in progress and a truncated line, then
    // ends the process; it holds out.mutex from there on, so nothing is written after its lines.
    std::mutex wdMutex;
    std::condition_variable wdCv;
    bool wdDone = false;
    const double capScoreS = req.capScoreS;
    std::thread watchdog([&]() {
        std::unique_lock<std::mutex> lk(wdMutex);
        if (wdCv.wait_for(lk, std::chrono::duration<double>(capScoreS), [&] { return wdDone; })) {
            return;
        }
        std::lock_guard<std::mutex> olk(out.mutex);
        if (out.run.active) {
            out.file << spanStudyRunLine(out.run, "capScore") << '\n';
        }
        out.file << "{\"type\":\"truncated\",\"cap\":\"score\",\"capScoreS\":" << fmtDouble(capScoreS, 9)
                 << ",\"during\":\"" << jsonEscape(out.during) << "\",\"elapsedMs\":"
                 << spanStudyMs(spanStudyMsSince(t0)) << "}\n";
        out.file.flush();
        out.file.close();
        std::cerr << "span-study: the score cap (" << capScoreS << " s) was hit during " << out.during << "\n";
#ifdef _WIN32
        ::TerminateProcess(::GetCurrentProcess(), static_cast<unsigned int>(kExitSpanStudyScoreCap));
#endif
        std::_Exit(kExitSpanStudyScoreCap);
    });

    int rc = 0;
    bool parityFailed = false;
    try {
        if (req.mode == "growth") {
            rc = spanStudyGrowth(out, score, fx, bars, req, sourceName, parityFailed);
        } else if (product) {
            rc = spanStudyProduct(out, score, stem, req, guard.has_value() ? &*guard : nullptr);
        } else if (req.mode == "fixed-window") {
            rc = spanStudyFixedWindow(out, fx, bars, req);
        } else if (req.mode == "facts") {
            rc = spanStudyFacts(out, fx, bars, req);
        }
    } catch (const std::exception& e) {
        std::cerr << "span-study: " << e.what() << "\n";
        rc = 1;
    }
    {
        std::lock_guard<std::mutex> lk(wdMutex);
        wdDone = true;
    }
    wdCv.notify_all();
    watchdog.join();

    if (rc == 0 && parityFailed) {
        std::cerr << "span-study: a span's decode differed from produceNotationRecord's (producerParity false)\n";
        rc = kExitSpanStudyParity;
    }
    std::ostringstream e;
    e << "{\"type\":\"end\",\"exit\":" << rc << ",\"elapsedMs\":" << spanStudyMs(spanStudyMsSince(t0)) << "}";
    spanStudyWrite(out, e.str());
    out.file.close();
    if (out.failed || out.file.fail()) {
        std::cerr << "span-study: cannot write output file: " << outPath << "\n";
        return 1;
    }
    return rc;
}

// ── --dump-param-defaults (audit H-7.15-5) — the registered parameters as delivered ──
// Every registered global (params::registeredGlobalNames, read by getRegisteredGlobal) and every
// ChordAnalyzerPreferences field the override grammar names (params::prefsFieldNames, read by
// getPrefsField), as this process delivers them to the analysis for --preset: after the per-carrier
// writes in main and after any --param-override. Values are written with 17 significant digits, so
// they read back exactly. A tool that keeps a copy of a production value (stage5_fit_driver's
// registry, say) can compare it with this dump instead of with history. Returns false, after one
// std::cerr line, when a field the grammar names has no reader (the writer, the name list and the
// reader in paramoverride.cpp have parted).
static bool paramDefaultsJson(const std::string& presetName,
                              const std::optional<std::string>& paramOverridePath,
                              const analysis::ChordAnalyzerPreferences& chordPrefs,
                              std::string& report)
{
    namespace params = mu::composing::params;
    std::vector<std::string> globals = params::registeredGlobalNames();
    std::sort(globals.begin(), globals.end());
    const std::vector<std::string> fields = params::prefsFieldNames();

    std::ostringstream os;
    os << "{\n";
    os << "  \"preset\": \"" << jsonEscape(presetName) << "\",\n";
    os << "  \"analysisPath\": \"param-defaults\",\n";
    os << "  \"paramOverride\": "
       << (paramOverridePath ? "\"" + jsonEscape(*paramOverridePath) + "\"" : std::string("null")) << ",\n";
    os << "  \"registeredGlobals\": {";
    for (size_t i = 0; i < globals.size(); ++i) {
        os << (i ? ",\n    \"" : "\n    \"") << jsonEscape(globals[i]) << "\": "
           << fmtDouble(params::getRegisteredGlobal(globals[i]), 17);
    }
    os << (globals.empty() ? "}" : "\n  }") << ",\n";
    os << "  \"prefsFields\": {";
    for (size_t i = 0; i < fields.size(); ++i) {
        double value = 0.0;
        if (!params::getPrefsField(chordPrefs, fields[i], value)) {
            std::cerr << "ERROR: --dump-param-defaults: the prefs field '" << fields[i]
                      << "' has no reader (paramoverride.cpp getPrefsField)\n";
            return false;
        }
        os << (i ? ",\n    \"" : "\n    \"") << jsonEscape(fields[i]) << "\": " << fmtDouble(value, 17);
    }
    os << (fields.empty() ? "}" : "\n  }") << "\n";
    os << "}\n";
    report = os.str();
    return true;
}

// ── --dump-manifest (audit H-7.18-9, H-7.7-17; OI-129's producer-side residual) ──
// A dump written to a scratch folder carries no record of how it was made, so a reader cannot
// tell a dump of another preset, of another analysis path, made with --fullspine-no-override, or
// made by another binary, from the one it means to read. With --dump-manifest each dump of this
// tool opens with a "dumpManifest" object stamping exactly that: the dump flag, the preset, the
// dump's own analysisPath (read from the dump it stamps, not a second copy of the writer's
// literal), whether the fine-grain override was live (--dump-fullspine only; null elsewhere),
// whether --joint-inference was also passed (these dumps never run the joint arm), the
// --param-override file and its sha256, the binary's path, size and modification time, and the
// arguments as given. The dump's own fields are unchanged; without the flag nothing is added.
static std::string dumpManifestJson(const std::string& dumpFlag, const std::string& report,
                                    const std::string& presetName, const char* fineGrainOverride,
                                    bool jointInferenceRequested,
                                    const std::optional<std::string>& paramOverridePath,
                                    const QStringList& args)
{
    std::string analysisPath;
    const std::string key = "\"analysisPath\": \"";
    const size_t at = report.find(key);
    if (at != std::string::npos) {
        const size_t from = at + key.size();
        const size_t to = report.find('"', from);
        if (to != std::string::npos) {
            analysisPath = report.substr(from, to - from);   // already JSON-escaped by its writer
        }
    }
    std::string overrideSha;
    if (paramOverridePath) {
        QFile f(QString::fromStdString(*paramOverridePath));
        if (f.open(QIODevice::ReadOnly)) {
            overrideSha = QCryptographicHash::hash(f.readAll(), QCryptographicHash::Sha256).toHex().toStdString();
        }
    }
    const QFileInfo exe(QCoreApplication::applicationFilePath());

    std::ostringstream os;
    os << "{ \"dumpFlag\": \"" << jsonEscape(dumpFlag) << "\""
       << ", \"preset\": \"" << jsonEscape(presetName) << "\""
       << ", \"analysisPath\": " << (at != std::string::npos ? "\"" + analysisPath + "\"" : std::string("null"))
       << ", \"fineGrainOverride\": "
       << (fineGrainOverride ? "\"" + std::string(fineGrainOverride) + "\"" : std::string("null"))
       << ", \"jointInferenceRequested\": " << (jointInferenceRequested ? "true" : "false")
       << ", \"paramOverride\": "
       << (paramOverridePath ? "\"" + jsonEscape(*paramOverridePath) + "\"" : std::string("null"))
       << ", \"paramOverrideSha256\": "
       << (overrideSha.empty() ? std::string("null") : "\"" + overrideSha + "\"")
       << ", \"batchAnalyze\": { \"path\": \""
       << jsonEscape(exe.absoluteFilePath().toUtf8().toStdString()) << "\""
       << ", \"size\": " << exe.size()
       << ", \"mtime\": " << exe.lastModified().toSecsSinceEpoch() << " }"
       << ", \"arguments\": [";
    for (int i = 1; i < args.size(); ++i) {
        os << (i > 1 ? ", " : "") << "\"" << jsonEscape(args.at(i).toUtf8().toStdString()) << "\"";
    }
    os << "] }";
    return os.str();
}

// The dump with the manifest inserted as its first field. Every dump this applies to opens with
// "{\n" (its writer's first line); a report that does not is returned empty, which the caller
// reports as an error rather than writing an unstamped dump under the flag.
static std::string withDumpManifest(const std::string& report, const std::string& manifest)
{
    if (report.compare(0, 2, "{\n") != 0) {
        std::cerr << "ERROR: --dump-manifest: the dump does not open with a JSON object\n";
        return std::string();
    }
    return "{\n  \"dumpManifest\": " + manifest + ",\n" + report.substr(2);
}

// Whether only the old analysis (--legacy-analysis) reads this option: its regions, the dumps over them, the
// dumps of the old layers, and the values it is configured with. --preset is read by both (the joint output
// carries its name); --validate-slices, --dump-vl, --dump-manifest, --span-study and the five joint drivers
// do not run it.
static bool isLegacyOnlyOption(const QString& option)
{
    static const std::set<QString> kOptions {
        "--dump-regions", "--section-level", "--diagnose-measures", "--dump-key-candidates",
        "--dump-cadence-anchor", "--dump-modulation", "--dump-joint-key", "--joint-key-wiring",
        "--dump-tonicization", "--dump-l5", "--dump-region-keymargin", "--dump-fanout",
        "--decode-keymode", "--decode-chords", "--reachback-ab", "--dump-fullspine",
        "--fullspine-no-override", "--fullspine-fire-trace", "--dump-l6", "--dump-progressions",
        "--dump-joint-probe", "--joint-probe-key-menu", "--param-override", "--dump-param-defaults",
        "--ignore-declared-mode",
    };
    // the layer-4 decoder's, the layer-3 decoder's and the key emission's sweep overrides
    return kOptions.count(option) > 0 || option.startsWith("--chord-") || option.startsWith("--seq-")
           || option.startsWith("--key-");
}

int main(int argc, char* argv[])
{
    QCoreApplication::setOrganizationName("MuseScore");
    QCoreApplication::setOrganizationDomain("musescore.org");
    QCoreApplication::setApplicationName("batch_analyze");
    QGuiApplication app(argc, argv);

    const QStringList args = QCoreApplication::arguments();
    const std::string programName = QFileInfo(args.value(0)).fileName().toUtf8().toStdString();

    if (args.size() < 2) {
        printHelp(programName);
        return 1;
    }

    const QString arg1 = args.at(1);
    if (arg1 == "--help" || arg1 == "-h") {
        printHelp(programName);
        return 0;
    }

    // ── Parse arguments ────────────────────────────────────────────────────
    // Syntax: <input> [output] [--preset <name>]
    //         [--dump-regions <batch|notation|notation-premerge>]
    //         [--diagnose-measures N[,N,...]]
    // Options may appear anywhere after the input path.
    muse::io::path_t inputPath;
    muse::io::path_t outputPath;
    std::string presetName = "Standard";
    RegionDumpMode dumpMode = RegionDumpMode::Batch;
    std::set<int> diagnoseMeasures;
    std::set<int> dumpKeyTicks;  // Stage-4 emission instrument (read-only key-candidate dump)
    bool sectionLevel = false;   // Stage 2.2-i prototype (default OFF)
    bool ignoreDeclaredMode = false;  // Stage 4b-i mode-absent floor (default OFF = no-op)
    bool dumpCadenceAnchor = false;   // Stage 4c-i cadence anchor (default OFF = byte-identical)
    bool dumpTonicization = false;    // Stage 6-tonic-i tonicization labels (default OFF = byte-identical)
    bool dumpL5 = false;              // Phase 5c Step M: dormant L5 would-be labels (default OFF = byte-identical)
    bool dumpModulation = false;      // Stage 4d-i local-modulation spans (default OFF = byte-identical)
    bool dumpJointKey = false;        // J-key-i scoped-joint key decision (default OFF = byte-identical)
    bool jointKeyWiring = false;      // J-key-iii PRODUCTION wiring (default OFF = byte-identical baseline)
    bool validateSlices = false;      // Layer-2 corpus slice validation (default OFF = no analysis touched)
    bool decodeKeyMode = false;       // Layer-3 key/mode sequence decoder (default OFF = no analysis touched)
    bool decodeChords = false;        // Layer-4 per-slice chord decoder (default OFF = no analysis touched)
    bool reachBackAB = false;         // Layer-3 reach-back flag-ON/OFF range-query A/B (default OFF; HELD)
    bool dumpFullSpine = false;       // E0 full-spine measurement L1→L5 (default OFF = no analysis touched)
    bool dumpRegionKeyMargin = false; // C1 L3 sequence-margin export (default OFF = standard corpus byte-identical)
    bool dumpFanout = false;          // Engage arc #8 uncapped fan-out export (default OFF = standard corpus byte-identical)
    bool dumpJointProbe = false;      // Engage arc #12 joint key↔chord re-decode probe (default OFF = standard corpus byte-identical)
    bool dumpL6 = false;              // L6 grouping structure appended to the fullspine dump (default OFF)
    bool dumpProgressions = false;    // recognition consumer output appended to the fullspine dump (default OFF)
    bool dumpVl = false;              // axis 2 (voice leading) VL-A/B/C dump (default OFF, additive)
    bool fullSpineNoOverride = false; // EG-2 G3: disable the §5.5 fine-grain override on the
                                      // --dump-fullspine path (default OFF = override live, as-built).
                                      // Uses the existing dormant θ (FunctionResolverParams.override.baseBar
                                      // set impassably high ⇒ overrides() always false ⇒ attemptFineGrainOverride
                                      // is a complete no-op). Diagnostic-driver-only; production untouched.
    // Sweep overrides for the decoder-private ChordSliceDecoderPreferences. Read by three
    // diagnostic paths, each of which returns before the standard writer: --decode-chords
    // (runChordDecode), --dump-fullspine (runFullSpine's layer-4 decode) and --dump-joint-probe
    // (runJointProbe's re-decodes), so the overrides change those three outputs and no other;
    // the standard .ours.json output and --joint-inference never read them. Default = the
    // committed decoder defaults.
    mu::composing::analysis::chordslice::ChordSliceDecoderPreferences chordDecoderPrefs;
    // Decode-only sweep overrides for the decoder-private KeyModeSequencePreferences
    // (the BOUNDED L3 SWEEP). These are read ONLY on the --decode-keymode diagnostic
    // path (which returns before analyzeScore), so production analysis stays
    // byte-identical and the shared KeyModeAnalyzer(Preferences) is untouched. Default
    // = kDefaultKeyModeSequencePreferences (the decoder's committed defaults).
    mu::composing::analysis::keymodeseq::KeyModeSequencePreferences seqPrefs;
    // Decode-only EMISSION-WEIGHT overrides for the §3 A∩stable reweight MEASUREMENT
    // (the bounded sweep's emission-reweight spec validation). Applied to a COPY of
    // keyPrefs INSIDE the --decode-keymode block only, so the production keyPrefs used
    // by analyzeScore is untouched and production stays byte-identical. nullopt = use
    // the preset value. These let the sweep test whether sharpening the per-slice
    // scale-membership contrast recovers A∩stable WITHOUT the windowBeats modulation
    // penalty — the crux of the wiring-increment spec.
    std::optional<double> ovInNeither, ovInKeySigOnly, ovInCandidateOnly, ovInBoth, ovLeadingTone;
    // Stage-5 fitter: optional flag-gated parameter-override file (design D-6 / A-6).
    // When absent, production analysis is byte-identical. When present, it overrides
    // scoring-constant values by name BEFORE analysis runs. Applied after chordPrefs is
    // built (below), so a prefs-field override lands on the preset-configured value.
    std::optional<std::string> paramOverridePath;
    // --joint-decode-corpus <dir>: the OI-180 dual-path decode-parity driver (default OFF). Runs the
    // dormant joint module over the committed note events and checks it against the Python probe
    // reference; returns before any score/preset/analysis is touched (production byte-identical).
    std::string jointDecodeCorpusDir;
    // --joint-adapter-facts <dir> / --joint-decode-from-adapter <dir>: Task-C fact-adapter drivers
    // (default OFF; production byte-identical — they return before any score/preset/analysis is touched).
    std::string jointAdapterFactsDir;
    std::string jointDecodeFromAdapterDir;
    // --joint-inference <artifact-dir>: the joint analysis (THE OI-178 ADOPTION WIRING, user-ratified
    // 2026-07-26). Since fix plan run 12 it is also what a run without the flag does, so the flag is only
    // accepted; the argument is not read (the tables and weights are compiled in).
    std::string jointInferenceDir;
    // --legacy-analysis: the old analysis (analyzeScore and the dumps over it), the default until fix plan
    // run 12 and reachable only through this flag until it is deleted. legacyOnlyOption is the first option
    // given that only the old analysis reads (isLegacyOnlyOption), refused below without the flag.
    bool legacyAnalysis = false;
    QString legacyOnlyOption;
    // --joint-posterior-slice <artifact-dir>: the Task-3 posterior-slice PARITY driver (default OFF).
    // Computes the §3.3 group (i) slice per segment and checks it bit-identically against the Python
    // reference posterior_slice_ref.json; returns before any score/preset/analysis (byte-identical).
    std::string jointPosteriorSliceDir;
    // --joint-spelling-parity <artifact-dir>: the OI-197 spelling-derivation PARITY dump (default OFF).
    // Dumps the C++ root/bass tonal-spelling derivation per committed segment for the lof-exact
    // C++<->Python parity; returns before any score/preset/analysis (byte-identical).
    std::string jointSpellingParityDir;
    // --update-reference: the five joint drivers above refuse to overwrite their existing (tracked)
    // result file in <artifact-dir> unless this is given (OI-391). Read by those five drivers only.
    bool updateReference = false;
    // --dump-param-defaults [output.json]: write the registered parameters as delivered for --preset
    // (paramDefaultsJson) and return before any score is loaded (H-7.15-5). Default OFF.
    bool dumpParamDefaults = false;
    // --fullspine-fire-trace (only with --dump-fullspine): add the fine-grain fires' re-resolved
    // slices, the readings without any fire, and the §5.4 override decision per modulation
    // (H-7.18-8, F-7.18-7). Default OFF = the fullspine dump unchanged.
    bool fullSpineFireTrace = false;
    // --dump-manifest: open each dump with a "dumpManifest" object (dumpManifestJson; H-7.18-9,
    // H-7.7-17). Default OFF = every dump unchanged.
    bool dumpManifest = false;
    // --joint-probe-key-menu (only with --dump-joint-probe): append the joint arm's key menu
    // (runJointProbe; H-7.8-20). Default OFF = the joint-probe dump unchanged.
    bool jointProbeKeyMenu = false;
    // --span-study <request.json>: the bounded-context span study's measuring instrument (runSpanStudy; fix
    // plan run 8, piece S). Default OFF (empty) = no other output changes; given, it is the only output.
    std::string spanStudyRequestPath;

    for (int i = 1; i < args.size(); ++i) {
        const QString a = args.at(i);
        if (legacyOnlyOption.isEmpty() && isLegacyOnlyOption(a)) {
            legacyOnlyOption = a;
        }
        if (a == "--preset" || a == "-p") {
            if (i + 1 < args.size()) {
                presetName = args.at(++i).toUtf8().toStdString();
            } else {
                std::cerr << "ERROR: --preset requires a name argument\n";
                return 1;
            }
        } else if (a == "--param-override") {
            if (i + 1 < args.size()) {
                paramOverridePath = args.at(++i).toUtf8().toStdString();
            } else {
                std::cerr << "ERROR: --param-override requires a file argument\n";
                return 1;
            }
        } else if (a == "--joint-decode-corpus") {
            if (i + 1 < args.size()) {
                jointDecodeCorpusDir = args.at(++i).toUtf8().toStdString();
            } else {
                std::cerr << "ERROR: --joint-decode-corpus requires an artifact-dir argument\n";
                return 1;
            }
        } else if (a == "--joint-adapter-facts") {
            if (i + 1 < args.size()) {
                jointAdapterFactsDir = args.at(++i).toUtf8().toStdString();
            } else {
                std::cerr << "ERROR: --joint-adapter-facts requires an artifact-dir argument\n";
                return 1;
            }
        } else if (a == "--joint-decode-from-adapter") {
            if (i + 1 < args.size()) {
                jointDecodeFromAdapterDir = args.at(++i).toUtf8().toStdString();
            } else {
                std::cerr << "ERROR: --joint-decode-from-adapter requires an artifact-dir argument\n";
                return 1;
            }
        } else if (a == "--joint-inference") {
            if (i + 1 < args.size()) {
                jointInferenceDir = args.at(++i).toUtf8().toStdString();
            } else {
                std::cerr << "ERROR: --joint-inference requires an artifact-dir argument\n";
                return 1;
            }
        } else if (a == "--legacy-analysis") {
            legacyAnalysis = true;
        } else if (a == "--joint-posterior-slice") {
            if (i + 1 < args.size()) {
                jointPosteriorSliceDir = args.at(++i).toUtf8().toStdString();
            } else {
                std::cerr << "ERROR: --joint-posterior-slice requires an artifact-dir argument\n";
                return 1;
            }
        } else if (a == "--joint-spelling-parity") {
            if (i + 1 < args.size()) {
                jointSpellingParityDir = args.at(++i).toUtf8().toStdString();
            } else {
                std::cerr << "ERROR: --joint-spelling-parity requires an artifact-dir argument\n";
                return 1;
            }
        } else if (a == "--update-reference") {
            updateReference = true;
        } else if (a == "--dump-param-defaults") {
            dumpParamDefaults = true;
        } else if (a == "--fullspine-fire-trace") {
            fullSpineFireTrace = true;
        } else if (a == "--dump-manifest") {
            dumpManifest = true;
        } else if (a == "--joint-probe-key-menu") {
            jointProbeKeyMenu = true;
        } else if (a == "--span-study") {
            if (i + 1 < args.size()) {
                spanStudyRequestPath = args.at(++i).toUtf8().toStdString();
            } else {
                std::cerr << "ERROR: --span-study requires a request-file argument\n";
                return 1;
            }
        } else if (a == "--dump-regions") {
            if (i + 1 >= args.size()) {
                std::cerr << "ERROR: --dump-regions requires a mode argument\n";
                return 1;
            }

            const std::string mode = args.at(++i).toUtf8().toStdString();
            if (mode == "batch") {
                dumpMode = RegionDumpMode::Batch;
            } else if (mode == "notation") {
                dumpMode = RegionDumpMode::Notation;
            } else if (mode == "notation-premerge") {
                dumpMode = RegionDumpMode::NotationPreMerge;
            } else {
                std::cerr << "ERROR: unknown --dump-regions mode '" << mode
                          << "'. Valid values: batch, notation, notation-premerge\n";
                return 1;
            }
        } else if (a == "--section-level") {
            sectionLevel = true;
        } else if (a == "--validate-slices") {
            validateSlices = true;
        } else if (a == "--decode-keymode") {
            decodeKeyMode = true;
        } else if (a == "--decode-chords") {
            decodeChords = true;
        } else if (a == "--reachback-ab") {
            reachBackAB = true;
        } else if (a == "--dump-fullspine") {
            dumpFullSpine = true;
        } else if (a == "--fullspine-no-override") {
            // EG-2 G3: run the full spine with the §5.5 case-4 fine-grain override
            // DISABLED (the probe arm). Only meaningful together with --dump-fullspine.
            fullSpineNoOverride = true;
        } else if (a == "--dump-region-keymargin") {
            // C1 reliability: run the BATCH region path and emit per-region L3
            // sequence-margin + emission-sigmoid confidences (diagnostic; returns
            // before the standard writeJson, so the corpus is byte-identical).
            dumpRegionKeyMargin = true;
        } else if (a == "--dump-fanout") {
            // Engage arc #8: run the BATCH region path and emit per-region the TRUE
            // untruncated above-threshold competition fan-out (diagnostic; returns
            // before the standard writeJson, so the corpus is byte-identical).
            dumpFanout = true;
        } else if (a == "--dump-joint-probe") {
            // Engage arc #12: run the BATCH region path AND re-decode the chord under
            // each carried key alternative via the pure ChordSliceDecoder (diagnostic;
            // returns before the standard writeJson, so the corpus is byte-identical).
            dumpJointProbe = true;
        } else if (a == "--dump-l6") {
            // L6 grouping: run the full spine and APPEND the dormant grouping structure.
            dumpFullSpine = true;
            dumpL6 = true;
        } else if (a == "--dump-progressions") {
            // Recognition consumer: run the full spine and APPEND the dormant
            // progression-recognition output (schema-spans + sequences + counts).
            dumpFullSpine = true;
            dumpProgressions = true;
        } else if (a == "--dump-vl") {
            // Axis 2 (voice leading): the dormant VL-A/B/C dump (additive, own path).
            dumpVl = true;
        } else if (a == "--chord-no-membership") {
            // Decode-only: disable the Increment-B membership decision + feedback +
            // two-pass (reproduces the Increment-A behaviour, modulo the adaptive window).
            chordDecoderPrefs.enableMembership = false;
        } else if (a == "--chord-no-two-pass") {
            // Decode-only: membership from the slice's own notes + key prior alone.
            chordDecoderPrefs.twoPass = false;
        } else if (a == "--chord-context-slices" || a == "--chord-topk"
                   || a == "--chord-uncertain-margin" || a == "--chord-min-pcs"
                   || a == "--chord-max-context-slices" || a == "--chord-min-harmony-pcs"
                   || a == "--chord-memb-salience" || a == "--chord-memb-penalty"
                   || a == "--chord-memb-ref-dur" || a == "--chord-stepwise-tol") {
            // Decode-only ChordSliceDecoderPreferences sweep overrides (see decl above).
            if (i + 1 >= args.size()) {
                std::cerr << "ERROR: " << a.toStdString() << " requires a numeric argument\n";
                return 1;
            }
            const QString val = args.at(++i);
            bool ok = false;
            if (a == "--chord-context-slices") {
                chordDecoderPrefs.contextSlices = val.toInt(&ok);
            } else if (a == "--chord-topk") {
                chordDecoderPrefs.topK = val.toInt(&ok);
            } else if (a == "--chord-uncertain-margin") {
                chordDecoderPrefs.uncertaintyMargin = val.toDouble(&ok);
            } else if (a == "--chord-min-pcs") {
                chordDecoderPrefs.minDistinctPcs = val.toInt(&ok);
            } else if (a == "--chord-max-context-slices") {
                chordDecoderPrefs.maxContextSlices = val.toInt(&ok);
            } else if (a == "--chord-min-harmony-pcs") {
                chordDecoderPrefs.minHarmonyPcs = val.toInt(&ok);
            } else if (a == "--chord-memb-salience") {
                chordDecoderPrefs.membershipSalienceThreshold = val.toDouble(&ok);
            } else if (a == "--chord-memb-penalty") {
                chordDecoderPrefs.membershipPenaltyWeight = val.toDouble(&ok);
            } else if (a == "--chord-memb-ref-dur") {
                chordDecoderPrefs.membershipReferenceDurationQn = val.toDouble(&ok);
            } else if (a == "--chord-stepwise-tol") {
                chordDecoderPrefs.stepwiseGapToleranceTicks = val.toInt(&ok);
            }
            if (!ok) {
                std::cerr << "ERROR: invalid numeric argument for " << a.toStdString()
                          << ": '" << val.toStdString() << "'\n";
                return 1;
            }
        } else if (a == "--seq-change-base" || a == "--seq-relative-extra"
                   || a == "--seq-per-fifth" || a == "--seq-window-beats"
                   || a == "--seq-uncertain" || a == "--seq-topk"
                   || a == "--seq-max-alts") {
            // Decode-only KeyModeSequencePreferences sweep overrides (see decl above).
            if (i + 1 >= args.size()) {
                std::cerr << "ERROR: " << a.toStdString() << " requires a numeric argument\n";
                return 1;
            }
            const QString val = args.at(++i);
            bool ok = false;
            if (a == "--seq-change-base") {
                seqPrefs.changeBaseCost = val.toDouble(&ok);
            } else if (a == "--seq-relative-extra") {
                seqPrefs.relativePairExtraCost = val.toDouble(&ok);
            } else if (a == "--seq-per-fifth") {
                seqPrefs.changePerFifthStep = val.toDouble(&ok);
            } else if (a == "--seq-window-beats") {
                seqPrefs.windowBeats = val.toDouble(&ok);
            } else if (a == "--seq-uncertain") {
                seqPrefs.uncertainThreshold = val.toDouble(&ok);
            } else if (a == "--seq-topk") {
                seqPrefs.topK = val.toInt(&ok);
            } else if (a == "--seq-max-alts") {
                seqPrefs.maxAlternatives = val.toInt(&ok);
            }
            if (!ok) {
                std::cerr << "ERROR: invalid numeric argument for " << a.toStdString()
                          << ": '" << val.toStdString() << "'\n";
                return 1;
            }
        } else if (a == "--key-in-neither" || a == "--key-in-keysig-only"
                   || a == "--key-in-candidate-only" || a == "--key-in-both"
                   || a == "--key-leading-tone") {
            // Decode-only emission-weight overrides (§3 reweight measurement; see decl).
            if (i + 1 >= args.size()) {
                std::cerr << "ERROR: " << a.toStdString() << " requires a numeric argument\n";
                return 1;
            }
            const QString val = args.at(++i);
            bool ok = false;
            const double dv = val.toDouble(&ok);
            if (!ok) {
                std::cerr << "ERROR: invalid numeric argument for " << a.toStdString()
                          << ": '" << val.toStdString() << "'\n";
                return 1;
            }
            if (a == "--key-in-neither") { ovInNeither = dv; }
            else if (a == "--key-in-keysig-only") { ovInKeySigOnly = dv; }
            else if (a == "--key-in-candidate-only") { ovInCandidateOnly = dv; }
            else if (a == "--key-in-both") { ovInBoth = dv; }
            else if (a == "--key-leading-tone") { ovLeadingTone = dv; }
        } else if (a == "--ignore-declared-mode") {
            ignoreDeclaredMode = true;
        } else if (a == "--dump-cadence-anchor") {
            dumpCadenceAnchor = true;
        } else if (a == "--dump-modulation") {
            dumpModulation = true;
        } else if (a == "--dump-joint-key") {
            dumpJointKey = true;
        } else if (a == "--joint-key-wiring") {
            jointKeyWiring = true;
        } else if (a == "--dump-tonicization") {
            dumpTonicization = true;
        } else if (a == "--dump-l5") {
            dumpL5 = true;
        } else if (a == "--diagnose-measures") {
            if (i + 1 >= args.size()) {
                std::cerr << "ERROR: --diagnose-measures requires a comma-separated list of measure numbers\n";
                return 1;
            }
            const std::string measureList = args.at(++i).toUtf8().toStdString();
            std::istringstream iss(measureList);
            std::string token;
            while (std::getline(iss, token, ',')) {
                try {
                    diagnoseMeasures.insert(std::stoi(token));
                } catch (...) {
                    std::cerr << "ERROR: invalid measure number in --diagnose-measures: '"
                              << token << "'\n";
                    return 1;
                }
            }
        } else if (a == "--dump-key-candidates") {
            if (i + 1 >= args.size()) {
                std::cerr << "ERROR: --dump-key-candidates requires a comma-separated list of ticks\n";
                return 1;
            }
            const std::string tickList = args.at(++i).toUtf8().toStdString();
            std::istringstream iss(tickList);
            std::string token;
            while (std::getline(iss, token, ',')) {
                try {
                    dumpKeyTicks.insert(std::stoi(token));
                } catch (...) {
                    std::cerr << "ERROR: invalid tick in --dump-key-candidates: '"
                              << token << "'\n";
                    return 1;
                }
            }
        } else if (a.size() > 1 && a.startsWith(QLatin1Char('-'))) {
            // An option this program does not have (a mistyped one, say) is an error, not a
            // path: taken as the output path it used to make the run write the standard JSON
            // to a file of that name and exit 0 (H-7.6-10).
            std::cerr << "ERROR: unknown option '" << a.toUtf8().toStdString()
                      << "' (" << programName << " --help lists the options)\n";
            return 1;
        } else if (inputPath.empty()) {
            inputPath = a;
        } else if (outputPath.empty()) {
            outputPath = a;
        } else {
            // A third positional argument used to be dropped without a word (H-7.6-10).
            std::cerr << "ERROR: unexpected argument '" << a.toUtf8().toStdString()
                      << "': the input and output paths are already given\n";
            return 1;
        }
    }

    // --dump-param-defaults loads no score and returns before every analysis path, so a flag that
    // asks for another output, or a second path, would be dropped without a word: refused instead.
    if (dumpParamDefaults) {
        const bool otherOutput = !jointDecodeCorpusDir.empty() || !jointPosteriorSliceDir.empty()
            || !jointSpellingParityDir.empty() || !jointAdapterFactsDir.empty()
            || !jointDecodeFromAdapterDir.empty() || !jointInferenceDir.empty()
            || validateSlices || decodeKeyMode || decodeChords || reachBackAB || dumpVl
            || dumpFullSpine || dumpRegionKeyMargin || dumpFanout || dumpJointProbe
            || !dumpKeyTicks.empty() || !diagnoseMeasures.empty();
        if (otherOutput) {
            std::cerr << "ERROR: --dump-param-defaults writes only the parameter dump; it cannot be "
                         "combined with another output option\n";
            return 1;
        }
        if (!outputPath.empty()) {
            std::cerr << "ERROR: --dump-param-defaults takes at most one path, the output file "
                         "(it reads no score)\n";
            return 1;
        }
    }
    // The two flags that only add to a dump are refused without it, rather than dropped unseen.
    if (fullSpineFireTrace && !dumpFullSpine) {
        std::cerr << "ERROR: --fullspine-fire-trace adds to the --dump-fullspine dump; give --dump-fullspine\n";
        return 1;
    }
    if (jointProbeKeyMenu && !dumpJointProbe) {
        std::cerr << "ERROR: --joint-probe-key-menu adds to the --dump-joint-probe dump; give --dump-joint-probe\n";
        return 1;
    }
    if (dumpManifest) {
        const bool hasStampableDump = dumpParamDefaults || dumpVl || dumpFullSpine || dumpRegionKeyMargin
            || dumpFanout || dumpJointProbe;
        const bool preempted = !jointDecodeCorpusDir.empty() || !jointPosteriorSliceDir.empty()
            || !jointSpellingParityDir.empty() || !jointAdapterFactsDir.empty()
            || !jointDecodeFromAdapterDir.empty() || validateSlices || decodeKeyMode || decodeChords
            || reachBackAB;
        if (!hasStampableDump || preempted) {
            std::cerr << "ERROR: --dump-manifest stamps one of the dumps --dump-param-defaults, --dump-vl, "
                         "--dump-fullspine, --dump-region-keymargin, --dump-fanout, --dump-joint-probe, "
                         "and no other output\n";
            return 1;
        }
    }
    // --span-study writes only its own JSON Lines and returns before every other path, so another output
    // option beside it would be dropped without a word: refused instead (as --dump-param-defaults does).
    if (!spanStudyRequestPath.empty()) {
        const bool otherOutput = !jointDecodeCorpusDir.empty() || !jointPosteriorSliceDir.empty()
            || !jointSpellingParityDir.empty() || !jointAdapterFactsDir.empty()
            || !jointDecodeFromAdapterDir.empty() || !jointInferenceDir.empty() || legacyAnalysis
            || dumpParamDefaults || dumpManifest || validateSlices || decodeKeyMode || decodeChords
            || reachBackAB || dumpVl || dumpFullSpine || dumpRegionKeyMargin || dumpFanout || dumpJointProbe || dumpCadenceAnchor
            || dumpModulation || dumpJointKey || dumpTonicization || dumpL5 || !dumpKeyTicks.empty()
            || !diagnoseMeasures.empty();
        if (otherOutput) {
            std::cerr << "ERROR: --span-study writes only its own output; it cannot be combined with "
                         "another output option\n";
            return 1;
        }
        if (inputPath.empty() || outputPath.empty()) {
            std::cerr << "ERROR: --span-study needs the score and the output path: " << programName
                      << " <score> <out.jsonl> --span-study <request.json>\n";
            return 1;
        }
    }

    // The two analyses exclude each other, and an option only the old one reads would be dropped without a
    // word on the joint one (or would run the old analysis without its flag): refused instead.
    if (legacyAnalysis && !jointInferenceDir.empty()) {
        std::cerr << "ERROR: --legacy-analysis and --joint-inference ask for two different analyses; give one\n";
        return 1;
    }
    if (!legacyAnalysis && !legacyOnlyOption.isEmpty()) {
        std::cerr << "ERROR: " << legacyOnlyOption.toUtf8().toStdString()
                  << " belongs to the old analysis; give --legacy-analysis with it\n";
        return 1;
    }

    // ── --joint-decode-corpus (OI-180 dual-path driver; default OFF) ────────
    // Self-driving: consumes only the committed tools/joint_estimator artifacts, needs no input
    // score, and returns before any production analysis path — so the standard corpus stays
    // byte-identical whether or not this flag is present.
    if (!jointDecodeCorpusDir.empty()) {
        return runJointDecodeCorpus(jointDecodeCorpusDir, updateReference);
    }
    // ── --joint-posterior-slice (Task-3 posterior-slice parity driver; default OFF) ────
    // Self-driving: consumes only the committed tools/joint_estimator artifacts (posterior_slice_ref.json
    // + tables + selected weights) and returns before any production analysis (standard corpus byte-identical).
    if (!jointPosteriorSliceDir.empty()) {
        return runJointPosteriorSlice(jointPosteriorSliceDir, updateReference);
    }
    // ── --joint-spelling-parity (OI-197 spelling-derivation parity dump; default OFF) ────
    // Self-driving: consumes only the committed tools/joint_estimator artifacts (note_events +
    // decode_parity_ref) + the embedded tables/weights, and returns before any production analysis
    // (the standard corpus stays byte-identical whether or not the flag is present).
    if (!jointSpellingParityDir.empty()) {
        return runJointSpellingParity(jointSpellingParityDir, updateReference);
    }
    // ── --joint-adapter-facts / --joint-decode-from-adapter (Task C; default OFF) ────
    // Both load the corpus scores, build the joint inputs through the fact adapter, and return before
    // any production analysis path (standard corpus byte-identical whether or not the flag is present).
    if (!jointAdapterFactsDir.empty()) {
        return runJointAdapterFacts(jointAdapterFactsDir, updateReference);
    }
    if (!jointDecodeFromAdapterDir.empty()) {
        return runJointDecodeFromAdapter(jointDecodeFromAdapterDir, updateReference);
    }

    if (inputPath.empty() && !dumpParamDefaults) {
        printHelp(programName);
        return 1;
    }

    // ── Build key mode preferences from preset ─────────────────────────────
    analysis::KeyModeAnalyzerPreferences keyPrefs;
    if (!applyPreset(presetName, keyPrefs)) {
        std::cerr << "ERROR: unknown preset '" << presetName
                  << "'.  Valid names: " << validPresetNames(", ") << "\n";
        return 1;
    }
    // Stage 4b-i: mode-absent measurement floor. Forces declaredMode = nullopt
    // in the resolver (drops the declared-mode hint, partial-sig correction, and
    // declared opening influence). Default OFF = byte-identical to mode-present.
    keyPrefs.ignoreDeclaredMode = ignoreDeclaredMode;

    // ── Build chord analyzer preferences from preset ────────────────────────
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

    // ── Stage-5 O-9: per-carrier delivery of the two diverging shared levers ──────────
    // bassNoteRootBonus (a ChordAnalyzerPreferences field) and kWStepIn (a
    // harmonicfunctionlayer.h GLOBAL) were shared. The 2.2b joint fit found their optima
    // diverge by carrier (Jazz vs Baroque/Default — the manifest declared both idiom-varying
    // at Phase 0; design §15 O-9), so each preset now DELIVERS them explicitly, per carrier.
    // bassNoteRootBonus diverges on no carrier at HEAD: every carrier delivers the struct
    // default (analysistypes.h), by reference — chordPrefs is default-constructed above, so no
    // branch writes the field. (Each branch used to write a literal 0.70 copy of that default
    // (H-7.6-14): the Jazz carrier's marked "pinned", the Baroque carrier's "idiom-#2 fit
    // target", the Default carrier's "== struct default".) A fit that moves it for a carrier
    // writes the fitted value in that carrier's branch below.
    // ★ Stage-5 Phase 2.2e ADOPTION (user-ratified 2026-07-05): the idiom-#2 fit ships
    // kWStepIn 0.10 -> 0.125 on the Baroque + Default carriers; Jazz + Standard/Modal/
    // Contemporary stay pinned at 0.10 (bassNoteRootBonus unchanged at 0.70 everywhere).
    // The writes happen BEFORE the --param-override load below, so a fitting override (the
    // fit-value delivery path) cleanly overrides them. kWStepIn is a registered global (not a
    // prefs field), so it is delivered through the SAME registered-global writer the override
    // loader uses (params::applyGlobalOverride).
    // Production/notation path note: production has no preset-selection moment — it uses
    // kDefaultChordAnalyzerPreferences (bassNoteRootBonus struct default 0.70) + the kWStepIn
    // global initializer (NOW 0.125), i.e. it delivers only the Default carrier. See the
    // cc_stage5_phase2_2e_report.md (adoption) / cc_stage5_phase2_2c_report.md O-9 production note.
    // The kWStepIn global's initializer (harmonicfunctionlayer.h; the 2.2e-adopted value the
    // Baroque and Default carriers deliver), read here before any write in this process, so
    // those carriers deliver it by reference rather than by a literal copy (H-7.6-12).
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

    // ── Stage-5 fitter: apply the optional parameter override (design D-6) ──────
    // Reaches the file-level scoring constants (registered globals: G1/G6/G7) AND the
    // preset-configured ChordAnalyzerPreferences fields (G2–G5). Byte-identical when
    // the flag is absent. Strict: an unknown name or malformed line aborts the run.
    // The four θ globals of --dump-fullspine's two override frames are registered first, so the
    // file can name them (H-7.18-16; registerFullSpineOverrideBar).
    registerFullSpineOverrideBar();
    if (paramOverridePath) {
        try {
            const auto st = mu::composing::params::loadAndApply(*paramOverridePath, chordPrefs);
            std::cerr << "param-override: applied " << st.applied << " overrides ("
                      << st.globals << " global constants, " << st.prefsFields
                      << " prefs fields, " << st.rulesDisabled << " §6 rules disabled) from "
                      << *paramOverridePath << "\n";
        } catch (const std::exception& e) {
            std::cerr << "ERROR: --param-override: " << e.what() << "\n";
            return 1;
        }
    }

    // --dump-manifest (H-7.18-9, H-7.7-17): a dump with its manifest first, or the dump unchanged
    // without the flag. Empty when the manifest cannot be inserted (withDumpManifest says why);
    // each dump branch below then exits 1 instead of writing.
    auto stampedDump = [&](const std::string& report, const char* dumpFlag,
                           const char* fineGrainOverride) -> std::string {
        if (!dumpManifest) {
            return report;
        }
        return withDumpManifest(report, dumpManifestJson(dumpFlag, report, presetName, fineGrainOverride,
                                                         !jointInferenceDir.empty(), paramOverridePath, args));
    };

    // ── --dump-param-defaults (H-7.15-5; returns before any score is loaded) ──
    // The values as delivered above (preset, per-carrier writes, any --param-override); the one
    // path given, if any, is the output file (stdout otherwise).
    if (dumpParamDefaults) {
        std::string report;
        if (!paramDefaultsJson(presetName, paramOverridePath, chordPrefs, report)) {
            return 1;
        }
        const std::string out = stampedDump(report, "--dump-param-defaults", nullptr);
        if (out.empty()) {
            return 1;
        }
        return writeDiagnosticReport(inputPath, out) ? 0 : 1;
    }

    // ── Initialize MuseScore headless ──────────────────────────────────────
    initModules();

    // ── Load score ─────────────────────────────────────────────────────────
    MasterScore* score = loadScore(inputPath);
    if (!score) {
        std::cerr << "ERROR: failed to load score: "
                  << inputPath.toQString().toUtf8().toStdString() << "\n";
        return 1;
    }

    // ── --span-study (fix plan run 8, piece S; DIAGNOSTIC; returns BEFORE every other path) ──
    // The bounded-context span study's measuring instrument (runSpanStudy). It reads the joint fact adapter's
    // Piece and the embedded tables only; no preset value, no other output.
    if (!spanStudyRequestPath.empty()) {
        const std::string ssStem =
            QFileInfo(inputPath.toQString()).completeBaseName().toUtf8().toStdString();
        const std::string ssSource =
            QFileInfo(inputPath.toQString()).fileName().toUtf8().toStdString();
        const int rc = runSpanStudy(score, ssStem, ssSource, spanStudyRequestPath,
                                    outputPath.toQString().toStdString());
        delete score;
        // Force-exit carrying rc, as --joint-inference does (OI-388: the static teardown can crash after the
        // output is written); runSpanStudy has closed its output file.
#ifdef _WIN32
        ::TerminateProcess(::GetCurrentProcess(), static_cast<unsigned int>(rc));
#endif
        std::_Exit(rc);
    }

    // ── Layer-2 slice validation (diagnostic; returns BEFORE any analysis) ──
    // This path never reaches analyzeScore/analyzeRegions, so the analysis
    // pipeline is not invoked and its output cannot change. Emits one per-stem
    // JSON object (to outputPath if given, else stdout); exit 0 if every §2
    // invariant held, 2 if any failed (the §5 stop signal for the driver); 1 if the
    // output file cannot be written (H-7.6-23).
    if (validateSlices) {
        const std::string stem =
            QFileInfo(inputPath.toQString()).completeBaseName().toUtf8().toStdString();
        bool ok = false;
        const std::string report = runSliceValidation(score, stem, ok);
        const bool written = writeDiagnosticReport(outputPath, report);
        delete score;
        return written ? (ok ? 0 : 2) : 1;
    }

    // ── Build exclude-staves set ───────────────────────────────────────────
    std::set<size_t> excludeStaves;
    for (size_t si = 0; si < score->nstaves(); ++si) {
        if (!staffIsEligible(score, si)) {
            excludeStaves.insert(si);
        }
    }

    // ── Layer-3 key/mode decode (diagnostic; returns BEFORE any analysis) ───
    // Like --validate-slices, this never reaches analyzeScore/analyzeRegions, so
    // the analysis pipeline is not invoked and its output cannot change. The
    // notated key signature (a weak hint to the decoder) is read at tick 0.
    if (decodeKeyMode) {
        const std::string stem =
            QFileInfo(inputPath.toQString()).completeBaseName().toUtf8().toStdString();
        const size_t refStaff = referenceStaffForAnalysis(score, excludeStaves);
        int keySigFifths = 0;
        std::optional<analysis::KeySigMode> declaredMode;   // the notated <mode>, a weak hint
        if (refStaff < score->nstaves() && score->staff(refStaff)) {
            const auto kse = score->staff(refStaff)->keySigEvent(Fraction(0, 1));
            keySigFifths = static_cast<int>(kse.concertKey());
            const mu::engraving::KeyMode km = kse.mode();
            if (km == mu::engraving::KeyMode::MAJOR || km == mu::engraving::KeyMode::IONIAN) {
                declaredMode = analysis::KeySigMode::Ionian;
            } else if (km == mu::engraving::KeyMode::MINOR || km == mu::engraving::KeyMode::AEOLIAN) {
                declaredMode = analysis::KeySigMode::Aeolian;
            }
        }
        // Decode-only emission-weight overrides (§3 reweight measurement). A LOCAL COPY
        // — the production keyPrefs above is untouched, so analyzeScore stays byte-identical.
        analysis::KeyModeAnalyzerPreferences decodeKeyPrefs = keyPrefs;
        if (ovInNeither) { decodeKeyPrefs.scaleScoreInNeither = *ovInNeither; }
        if (ovInKeySigOnly) { decodeKeyPrefs.scaleScoreInKeySigOnly = *ovInKeySigOnly; }
        if (ovInCandidateOnly) { decodeKeyPrefs.scaleScoreInCandidateOnly = *ovInCandidateOnly; }
        if (ovInBoth) { decodeKeyPrefs.scaleScoreInBoth = *ovInBoth; }
        if (ovLeadingTone) { decodeKeyPrefs.leadingToneWeight = *ovLeadingTone; }
        const std::string report = runKeyModeDecode(score, stem, decodeKeyPrefs, keySigFifths, declaredMode, seqPrefs);
        const bool written = writeDiagnosticReport(outputPath, report);
        delete score;
        return written ? 0 : 1;
    }

    // ── Layer-4 chord decode (diagnostic; returns BEFORE any analysis) ──────
    // Like --decode-keymode, this never reaches analyzeScore/analyzeRegions, so
    // the analysis pipeline is not invoked and its output cannot change. The
    // notated key signature (the diatonic prior to the chord scorer) is read at
    // tick 0; per-slice Layer-3 key feed-forward is a later (wiring) refinement.
    if (decodeChords) {
        const std::string stem =
            QFileInfo(inputPath.toQString()).completeBaseName().toUtf8().toStdString();
        const size_t refStaff = referenceStaffForAnalysis(score, excludeStaves);
        int keySigFifths = 0;
        analysis::KeySigMode keyMode = analysis::KeySigMode::Ionian;   // the diatonic prior
        if (refStaff < score->nstaves() && score->staff(refStaff)) {
            const auto kse = score->staff(refStaff)->keySigEvent(Fraction(0, 1));
            keySigFifths = static_cast<int>(kse.concertKey());
            const mu::engraving::KeyMode km = kse.mode();
            if (km == mu::engraving::KeyMode::MINOR || km == mu::engraving::KeyMode::AEOLIAN) {
                keyMode = analysis::KeySigMode::Aeolian;
            }
        }
        const std::string report = runChordDecode(score, stem, chordPrefs, keySigFifths, keyMode,
                                                   chordDecoderPrefs, excludeStaves);
        const bool written = writeDiagnosticReport(outputPath, report);
        delete score;
        return written ? 0 : 1;
    }

    // ── Layer-3 reach-back A/B (diagnostic; returns BEFORE the corpus path) ──
    // Runs the SHARED region analyzer over interior P3-style ranges with reach-back OFF
    // vs ON and reports per-range deltas + wall-time. HELD for activation ratification;
    // never reaches analyzeScore, so production / the corpus gate are byte-identical.
    if (reachBackAB) {
        const std::string stem =
            QFileInfo(inputPath.toQString()).completeBaseName().toUtf8().toStdString();
        const std::string report = runReachBackAB(score, stem, chordPrefs, keyPrefs, excludeStaves);
        const bool written = writeDiagnosticReport(outputPath, report);
        delete score;
        return written ? 0 : 1;
    }

    // ── Axis 2 (voice leading) — the dormant VL-A/B/C dump (--dump-vl) ──
    // DIAGNOSTIC ONLY, additive: builds the note model + VL-A/B/C and writes a per-stem
    // JSON side file, then returns — analyzeScore is never reached (production
    // byte-identical, default OFF). See runVlDump().
    if (dumpVl) {
        const std::string stem =
            QFileInfo(inputPath.toQString()).completeBaseName().toUtf8().toStdString();
        const std::string report = stampedDump(runVlDump(score, stem, excludeStaves), "--dump-vl", nullptr);
        if (report.empty()) {
            delete score;
            return 1;
        }
        const bool written = writeDiagnosticReport(outputPath, report);
        delete score;
        return written ? 0 : 1;
    }

    // ── E0 — the dormant FULL-SPINE measurement (--dump-fullspine) ──
    // DIAGNOSTIC ONLY: chains L1→L2→L3(live)→L4-decoder→L5 and writes a per-stem
    // JSON side file, then returns — analyzeScore / analyzeRegions are never
    // reached, so production output is byte-identical (default OFF). See
    // runFullSpine(). The live L3 key is the production key path (inferLocalKey),
    // reused inside runFullSpine, NOT a second decoder.
    if (dumpFullSpine) {
        const std::string stem =
            QFileInfo(inputPath.toQString()).completeBaseName().toUtf8().toStdString();
        const std::string report = stampedDump(
            runFullSpine(score, stem, presetName, keyPrefs, chordPrefs, chordDecoderPrefs, excludeStaves,
                         sectionLevel, dumpL6, dumpProgressions, fullSpineNoOverride, fullSpineFireTrace),
            "--dump-fullspine", fullSpineNoOverride ? "disabled" : "live");
        if (report.empty()) {
            delete score;
            return 1;
        }
        const bool written = writeDiagnosticReport(outputPath, report);
        delete score;
        return written ? 0 : 1;
    }

    // ── C1 reliability — the L3 sequence-margin export (--dump-region-keymargin) ──
    // DIAGNOSTIC ONLY: runs the BATCH region path (identical to how the frozen gate
    // corpus was produced — sectionLevel=false) and emits per-region the L3 sequence
    // margin (keySeqMargin) + emission sigmoid (keySigmoid), then returns before the
    // standard writeJson ⇒ the standard .ours.json corpus is byte-identical.
    if (dumpRegionKeyMargin) {
        const std::string stem =
            QFileInfo(inputPath.toQString()).completeBaseName().toUtf8().toStdString();
        const std::vector<AnalyzedRegion> kmRegions =
            analyzeScore(score, excludeStaves, keyPrefs, chordPrefs, /*sectionLevel=*/false);
        std::ostringstream km;
        writeRegionKeyMarginJson(kmRegions, stem, presetName, km);
        const std::string report = stampedDump(km.str(), "--dump-region-keymargin", nullptr);
        if (report.empty()) {
            delete score;
            return 1;
        }
        const bool written = writeDiagnosticReport(outputPath, report);
        delete score;
        return written ? 0 : 1;
    }

    // ── Engage arc #8 — the uncapped fan-out export (--dump-fanout) ──
    // DIAGNOSTIC ONLY: runs the BATCH region path (identical to how the frozen gate
    // corpus was produced — sectionLevel=false) and emits per-region the TRUE
    // untruncated above-threshold competition fan-out, then returns before the standard
    // writeJson ⇒ the standard .ours.json corpus is byte-identical.
    if (dumpFanout) {
        const std::string stem =
            QFileInfo(inputPath.toQString()).completeBaseName().toUtf8().toStdString();
        const std::vector<AnalyzedRegion> foRegions =
            analyzeScore(score, excludeStaves, keyPrefs, chordPrefs, /*sectionLevel=*/false);
        std::ostringstream fo;
        writeFanoutJson(foRegions, stem, presetName, fo);
        const std::string report = stampedDump(fo.str(), "--dump-fanout", nullptr);
        if (report.empty()) {
            delete score;
            return 1;
        }
        const bool written = writeDiagnosticReport(outputPath, report);
        delete score;
        return written ? 0 : 1;
    }

    // ── Engage arc #12 — the joint key↔chord re-decode probe (--dump-joint-probe) ──
    // DIAGNOSTIC ONLY: runs the BATCH region path (identical opts to how the frozen gate
    // corpus was produced) AND re-decodes the chord under each carried key alternative via
    // the pure ChordSliceDecoder, then returns before the standard writeJson ⇒ the standard
    // .ours.json corpus is byte-identical.
    if (dumpJointProbe) {
        const std::string stem =
            QFileInfo(inputPath.toQString()).completeBaseName().toUtf8().toStdString();
        const std::string report = stampedDump(
            runJointProbe(score, stem, presetName, keyPrefs, chordPrefs, chordDecoderPrefs, excludeStaves,
                          jointProbeKeyMenu),
            "--dump-joint-probe", nullptr);
        if (report.empty()) {
            delete score;
            return 1;
        }
        const bool written = writeDiagnosticReport(outputPath, report);
        delete score;
        return written ? 0 : 1;
    }

    // ── The default output: the joint analysis (OI-178 adoption, user-ratified 2026-07-26, option 1) ──
    // The joint estimator IS the production inference layer on the batch/corpus surface. Produce
    // this score's .ours.json from the joint decode and return; the old analyzeScore pipeline
    // below runs only under --legacy-analysis.
    if (!legacyAnalysis) {
        const std::string jiStem =
            QFileInfo(inputPath.toQString()).completeBaseName().toUtf8().toStdString();
        const std::string jiSource =
            QFileInfo(inputPath.toQString()).fileName().toUtf8().toStdString();
        const int rc = runJointInference(score, jiStem, jiSource, presetName, outputPath);
        delete score;
        // OI-388: force-exit carrying rc, as the standard path below does (see EXIT-PATH
        // ASYMMETRY there). A normal return runs the static teardown, where the global IoC's
        // ~ModulesIoCBase -> reset() calls a stale onChanges callback and the process dies
        // with 0xC0000409 (bad_function_call -> terminate -> abort) or 0xC0000005, after the
        // output is written. runJointInference has flushed and closed its output by hand
        // (cout.flush + fflush on the stdout branch; QFile flush + close on the file branch),
        // and its error messages go to the unbuffered std::cerr, so nothing is lost.
#ifdef _WIN32
        ::TerminateProcess(::GetCurrentProcess(), static_cast<unsigned int>(rc));
#endif
        std::_Exit(rc);
    }

    // J-key-iii: enable the production joint re-key wiring for this process (global,
    // default OFF ⇒ byte-identical baseline).  Set BEFORE analyzeScore → analyzeRegions.
    analysis::setJointKeyWiringEnabled(jointKeyWiring);

    // ── Analyze harmonic regions (key inferred locally per region) ────────
    std::vector<AnalyzedRegion> regions;
    if (dumpMode == RegionDumpMode::Batch) {
        regions = analyzeScore(score, excludeStaves, keyPrefs, chordPrefs, sectionLevel);
    } else {
        RegionDumpBundle notationDump = analyzeScoreNotation(score, excludeStaves);
        if (dumpMode == RegionDumpMode::NotationPreMerge) {
            regions = std::move(notationDump.preMergeRegions);
        } else {
            // analyzeScoreNotation already falls back to the final regions when the post-merge
            // capture is empty (its conversion is one-to-one), so no second fallback is written
            // here (H-7.6-31: the one that was could run only when both lists were empty).
            regions = std::move(notationDump.postMergeRegions);
        }
    }

    // ── Opening key: inferred at tick 0 (for the top-level JSON field) ────
    const size_t refStaff = referenceStaffForAnalysis(score, excludeStaves);
    const KeyModeAnalysisResult openingKey = inferLocalKey(
        score, refStaff, excludeStaves, Fraction(0, 1), nullptr, keyPrefs)[0];

    // ── Stage 4c-iii: phrase boundaries + NOTATED signature (key-agnostic) ─
    // Only needed for the --dump-cadence-anchor diagnostic; read here where the
    // engraving Score is in scope.  The signature is the notated concertKey at
    // tick 0 (NOT a resolved key) — the key-agnostic input the raised-LT salience
    // requires.  When the flag is off these are unused (byte-identical output).
    std::set<int> phraseBoundaryTicks;
    int notatedSignatureFifths = 0;
    // Declared <mode> at tick 0 (J-key-i declared-mode hint): -1 unknown, 0 major,
    // 1 minor.  A notation fact read from the engraving KeySigEvent — NOT a resolved
    // key.  Only used by --dump-joint-key; off ⇒ unused (byte-identical output).
    int declaredModeOrdinal = -1;
    if (dumpCadenceAnchor || dumpModulation || dumpJointKey) {
        phraseBoundaryTicks = analysis::engravingbridge::phraseBoundaryTicks(score);
        if (refStaff < score->nstaves() && score->staff(refStaff)) {
            const auto kse = score->staff(refStaff)->keySigEvent(Fraction(0, 1));
            notatedSignatureFifths = static_cast<int>(kse.concertKey());
            const mu::engraving::KeyMode km = kse.mode();
            if (km == mu::engraving::KeyMode::MAJOR || km == mu::engraving::KeyMode::IONIAN) {
                declaredModeOrdinal = 0;
            } else if (km == mu::engraving::KeyMode::MINOR || km == mu::engraving::KeyMode::AEOLIAN) {
                declaredModeOrdinal = 1;
            }
        }
    }

    // ── Extract source basename ───────────────────────────────────────────
    const std::string sourceName = QFileInfo(inputPath.toQString()).fileName().toUtf8().toStdString();

    // ── Write JSON ────────────────────────────────────────────────────────
    if (outputPath.empty()) {
        if (!dumpKeyTicks.empty()) {
            writeKeyCandidateDump(score, regions, refStaff, excludeStaves, keyPrefs,
                                  dumpKeyTicks, sourceName, std::cout);
        } else if (!diagnoseMeasures.empty()) {
            writeDiagnosticJson(regions, diagnoseMeasures, sourceName, chordPrefs, std::cout);
        } else {
            writeJson(regions, sourceName, presetName, openingKey, regionDumpModeName(dumpMode), std::cout, dumpCadenceAnchor, phraseBoundaryTicks, notatedSignatureFifths, dumpTonicization, dumpModulation, dumpJointKey, declaredModeOrdinal, dumpL5);
        }
        std::cout.flush();
        std::fflush(stdout);
    } else {
        // LINE-ENDING DISCIPLINE (OI-137a — established, deliberately unchanged).
        // QIODevice::Text translates '\n' to the platform terminator on write, so on
        // Windows this path emits CRLF: all 1056 committed .ours.json (352 stems x 3
        // presets) are strictly CRLF, and every one of them would change sha256 if this
        // were opened binary. Dropping Text here is therefore a full-corpus re-baseline,
        // not a cleanup, and needs its own ratification — it is NOT done as a side effect
        // of a byte-identical dispatch.
        //
        // The consequence to know: corpus byte-identity holds only while regeneration
        // stays on Windows. The same code on Linux writes LF and every fingerprint in
        // corpus_manifest.json moves. The diagnostic writers below all use
        // std::ofstream(std::ios::binary) and so are already OS-independent; aligning
        // THEM to this path would spread the platform dependence rather than remove it,
        // which is why they are left alone. The portable fix (write the bytes explicitly
        // rather than let the platform choose) is a corpus-touching change awaiting the
        // user's call.
        QFile outFile(outputPath.toQString());
        if (!outFile.open(QIODevice::WriteOnly | QIODevice::Truncate | QIODevice::Text)) {
            std::cerr << "ERROR: cannot open output file: "
                      << outputPath.toQString().toUtf8().toStdString() << "\n";
            delete score;
            return 1;
        }
        std::ostringstream out;
        if (!dumpKeyTicks.empty()) {
            writeKeyCandidateDump(score, regions, refStaff, excludeStaves, keyPrefs,
                                  dumpKeyTicks, sourceName, out);
        } else if (!diagnoseMeasures.empty()) {
            writeDiagnosticJson(regions, diagnoseMeasures, sourceName, chordPrefs, out);
        } else {
            writeJson(regions, sourceName, presetName, openingKey, regionDumpModeName(dumpMode), out, dumpCadenceAnchor, phraseBoundaryTicks, notatedSignatureFifths, dumpTonicization, dumpModulation, dumpJointKey, declaredModeOrdinal, dumpL5);
        }
        const std::string json = out.str();
        const qint64 nWritten = outFile.write(json.data(), static_cast<qint64>(json.size()));
        const bool flushed = outFile.flush();
        outFile.close();
        if (nWritten != static_cast<qint64>(json.size()) || !flushed) {
            // A write that fails is an error, as an open that fails is (H-7.6-23).
            std::cerr << "ERROR: cannot write output file: "
                      << outputPath.toQString().toUtf8().toStdString() << "\n";
            delete score;
            return 1;
        }
    }

    // OI-168 measurement (default-OFF): flush the key-collection probe counters beside the
    // score's own output, before the hard terminate below (which bypasses atexit). A no-op
    // unless MU_KEY_COLLECTION_PROBE is set, so production writes nothing extra.
    if (!outputPath.empty()) {
        analysis::keycollectionprobe::writeCounters(
            outputPath.toQString().toStdString() + ".probe.json");
    }

    delete score;
    // Skip static-module destructor sequence (crashes due to ordering constraints).
    // On Windows, some runs hang in Qt TLS shutdown during ExitProcess after the
    // JSON is already fully written. TerminateProcess bypasses that teardown.
    //
    // EXIT-PATH ASYMMETRY (OI-137b — established, deliberately unchanged). Only this,
    // the standard path, and the --joint-inference path above (OI-388: its normal return
    // was seen to abort in the static teardown) force-exit; the ~10 diagnostic paths
    // above return normally.
    // That is load-bearing in BOTH directions, not an oversight:
    //   • This path may force-exit because it has already flushed and closed everything
    //     by hand (std::cout.flush() + fflush(stdout) on the stdout branch;
    //     outFile.flush() + close() on the file branch), so skipping the destructors
    //     cannot truncate its output. Every error return (bad args, unreadable score,
    //     unopenable output file) happens BEFORE this point and returns normally, so the
    //     force-exit masks no failure code.
    //   • The diagnostic paths may NOT adopt it. They rely on std::ofstream's destructor
    //     at scope exit (and std::cout's flush on normal return) to write their output,
    //     which _Exit/TerminateProcess would skip, truncating it. And --validate-slices
    //     returns a MEANINGFUL 0/2 (the invariant-failure stop signal) that a
    //     force-exit(0) would silently swallow.
    // So the two exit disciplines are each correct for their own flush contract, and
    // unifying them is unsafe in either direction. Whether the diagnostic returns are
    // exposed to the same "some runs" Qt-TLS hang is UNESTABLISHED (never observed); if
    // one is ever seen to hang, the fix is an explicit flush + a force-exit carrying that
    // path's own exit code, never a bare force-exit(0).
#ifdef _WIN32
    ::TerminateProcess(::GetCurrentProcess(), 0);
#endif
    std::_Exit(0);
}
