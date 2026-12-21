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
//                [--preset Standard|Jazz|Modal|Baroque|Contemporary|Default]
//                [--dump-regions batch|notation|notation-premerge]
//   batch_analyze --help

#include <algorithm>
#include <chrono>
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
#include <set>
#include <sstream>
#include <string>
#include <vector>

// ── Qt ─────────────────────────────────────────────────────────────────────
#include <QGuiApplication>
#include <QFile>
#include <QFileInfo>
#include <QIODevice>

#ifdef _WIN32
extern "C" __declspec(dllimport) void* __stdcall GetCurrentProcess(void);
extern "C" __declspec(dllimport) int __stdcall TerminateProcess(void* hProcess, unsigned int uExitCode);
#endif

#ifdef _WIN32
#include <process.h>   // _getpid: the P4 audit's count dump (TEMPORARY, removed with the counter)
#else
#include <unistd.h>    // getpid: the P4 audit's count dump (TEMPORARY, removed with the counter)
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
#include "composing/analysis/function/functionromannumeral.h"     // E0 --dump-fullspine (L5 Step-1 base RN)
#include "composing/analysis/scoreharvest/metricweights.h"        // E0 --dump-fullspine (per-slice metric weight)
#include "composing/analysis/grouping/groupinglayer.h"            // L6 --dump-l6 (dormant grouping assembly)
#include "composing/analysis/progression/progressionrecognizer.h" // consumer --dump-progressions (dormant recognition)
#include "composing/analysis/voiceleading/voicelinearview.h"       // axis 2 VL-A --dump-vl (dormant voice-linear view)
#include "composing/analysis/voiceleading/voiceleadingprofiles.h"  // axis 2 VL-B --dump-vl (dormant motion/interval profiles)
#include "composing/analysis/voiceleading/textureclassifier.h"     // axis 2 VL-C --dump-vl (dormant texture classification)
#include "composing/analysis/region/sparsechordrefinement.h"      // diatonicDegreeForRootPc (the inline-RN baseline)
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
#include "composing/analysis/auditfirecounter.h"   // the audit's P4 fire counter (temporary)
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
        const auto auditSwitchValue = c;
        mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:152:branches:1", true);
        mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:153:branches:1", auditSwitchValue == '"');
        mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:154:branches:1", auditSwitchValue == '\\');
        mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:155:branches:1", auditSwitchValue == '\n');
        mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:156:branches:1", auditSwitchValue == '\r');
        mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:157:branches:1", auditSwitchValue == '\t');
        switch (auditSwitchValue) {
        case '"':  r += "\\\""; break;
        case '\\': r += "\\\\"; break;
        case '\n': r += "\\n";  break;
        case '\r': r += "\\r";  break;
        case '\t': r += "\\t";  break;
        default:
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:159:branches:1", c < 0x20)) {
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
/// Valid names: "Standard", "Jazz", "Modal", "Baroque", "Contemporary", "Default".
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
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:229:branches:1", name == "Default")) {
        applyModePriors(mu::composing::modePriorAppDefaults(), prefs);
        return true;
    }
    for (const auto& p : mu::composing::modePriorPresets()) {
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:234:branches:1", p.name != name)) continue;
        applyModePriors(p, prefs);
        return true;
    }
    return false;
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

    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:331:branches:1", ext == "xml" || ext == "musicxml")) {
        const Err rv = mu::iex::musicxml::importMusicXml(
            score, scorePath, /*forceMode=*/true);
        ok = (rv == Err::NoError);
    } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:335:branches:1", ext == "mxl")) {
        const Err rv = mu::iex::musicxml::importCompressedMusicXml(
            score, scorePath, /*forceMode=*/true);
        ok = (rv == Err::NoError);
    } else {
        // MSCZ or MSCX
        const muse::Ret rv = compat::loadMsczOrMscx(
            score, ioPath, /*ignoreVersionError=*/false);
        ok = static_cast<bool>(rv);
    }

    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:346:branches:1", !ok)) {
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
// Matches staffIsEligible() in src/notation/internal/notationcomposingbridge.cpp
// ══════════════════════════════════════════════════════════════════════════

/// Returns true if the part name contains "chord" (case-insensitive),
/// indicating this is our synthetic chord staff.
static bool isChordTrackStaff(const Staff* staff)
{
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:367:branches:1", !staff || !staff->part())) return false;
    const std::string name = staff->part()->partName().toStdString();
    std::string lower = name;
    std::transform(lower.begin(), lower.end(), lower.begin(),
                   [](unsigned char c) { return static_cast<char>(std::tolower(c)); });
    return lower.find("chord") != std::string::npos;
}

/// Returns true if the staff should be included in harmonic analysis:
/// visible, not percussion, not a chord track.
static bool staffIsEligible(const Score* score, size_t staffIdx)
{
    const auto& staves = score->staves();
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:380:branches:1", staffIdx >= staves.size())) return false;
    const Staff* st = staves[staffIdx];
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:382:branches:1", !st || !st->visible())) return false;
    const Part* part = st->part();
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:384:branches:1", !part)) return false;
    const Instrument* instr = part->instrument();
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:386:branches:1", instr && instr->useDrumset())) return false;
    return !isChordTrackStaff(st);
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
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:402:branches:1", !excludeStaves.count(staffIndex) && staffIsEligible(score, staffIndex))) {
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
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:434:branches:1", !score)) {
        return {};
    }

    int nextMeasureNumber = 0;
    const Measure* lastMeasure = nullptr;
    for (const Measure* measure = score->firstMeasure(); measure; measure = measure->nextMeasure()) {
        nextMeasureNumber += measure->measureNumberOffset();
        const int displayedMeasureNumber = nextMeasureNumber + 1;
        lastMeasure = measure;

        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:445:branches:1", tick >= measure->tick() && tick < measure->endTick())) {
            return { measure, displayedMeasureNumber };
        }

        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:449:branches:1", !measure->excludeFromNumbering())) {
            ++nextMeasureNumber;
        }

        const LayoutBreak* layoutBreak = measure->sectionBreakElement();
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:454:branches:1", layoutBreak && layoutBreak->startWithMeasureOne())) {
            nextMeasureNumber = 0;
        }
    }

    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:459:branches:1", lastMeasure && tick == score->endTick())) {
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
    std::vector<ChordAnalysisResult> alternatives;  // up to 2 additional candidates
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
    const auto auditSwitchValue = mode;
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:543:branches:1", true);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:544:branches:1", auditSwitchValue == RegionDumpMode::Batch);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:545:branches:1", auditSwitchValue == RegionDumpMode::Notation);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:546:branches:1", auditSwitchValue == RegionDumpMode::NotationPreMerge);
    switch (auditSwitchValue) {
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

static std::vector<AnalyzedRegion> analyzeScore(
    Score* score,
    const std::set<size_t>& excludeStaves,
    const analysis::KeyModeAnalyzerPreferences& keyPrefs = analysis::KeyModeAnalyzerPreferences{},
    const analysis::ChordAnalyzerPreferences& chordPrefs = analysis::kDefaultChordAnalyzerPreferences,
    bool sectionLevel = false)
{
    namespace cra = mu::composing::analysis::region;

    const Segment* firstSegment = score->tick2segment(Fraction(0, 1), true, SegmentType::ChordRest);
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:570:branches:1", !firstSegment)) {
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

    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:604:branches:1", regions.empty())) {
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
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:621:branches:1", sectionLevel)) {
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
            ar.measureNumber    = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:635:branches:1", measure) ? regionMeasure.number : 0;
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:636:branches:1", measure)) {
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
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:653:branches:1", ar.bassPc < 0)) {
                if (const auto* bassTone = analysis::bassToneFromTones(ar.tones); mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:654:branches:1", static_cast<bool>(bassTone))) {
                    ar.bassPc = bassTone->pitch % 12;
                }
            }
            // Batch serialization view: cap the ranked alternatives carry at 3
            // (FQ-6 explicit per-consumer projection; value unchanged).
            analysis::appendCappedAlternatives(ar.alternatives, sr.alternatives, 3);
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
    for (const auto& hr : regions) {
        const Fraction regionStart = Fraction::fromTicks(hr.startTick);
        const MeasureTickInfo regionMeasure = locateMeasureByTick(score, regionStart);
        const Measure* measure = regionMeasure.measure;
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:679:branches:1", !measure)) {
            continue;
        }

        const auto keyRanked = analysis::keyresolver::resolveKeyAndModeRanked(
            score, regionStart, static_cast<staff_idx_t>(refStaff),
            excludeStaves, keyPrefs,
            mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:686:branches:1", prevKey.has_value()) ? &prevKey.value() : nullptr);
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
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:704:branches:1", ar.bassPc < 0)) {
            if (const auto* bassTone = analysis::bassToneFromTones(ar.tones); mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:705:branches:1", static_cast<bool>(bassTone))) {
                ar.bassPc = bassTone->pitch % 12;
            }
        }

        // Batch serialization view: cap the ranked alternatives carry at 3
        // (FQ-6 explicit per-consumer projection; value unchanged).
        analysis::appendCappedAlternatives(ar.alternatives, hr.alternatives, 3);

        result.push_back(std::move(ar));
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

    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:734:branches:1", converted.bassPc < 0)) {
        if (const auto* bassTone = analysis::bassToneFromTones(converted.tones); mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:735:branches:1", static_cast<bool>(bassTone))) {
            converted.bassPc = bassTone->pitch % 12;
        }
    }

    const MeasureTickInfo regionMeasure = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:741:branches:1", score)
        ? locateMeasureByTick(score, Fraction::fromTicks(region.startTick))
        : MeasureTickInfo{};
    const Measure* measure = regionMeasure.measure;
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:744:branches:1", measure)) {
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
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:775:branches:1", !firstSegment)) {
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
    dump.postMergeRegions = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:802:branches:1", postMergeRegions.empty())
        ? dump.finalRegions
        : convertNotationRegions(postMergeRegions, score);
    return dump;
}

// ══════════════════════════════════════════════════════════════════════════
// Formatting helpers
// ══════════════════════════════════════════════════════════════════════════

static const char* qualityToString(ChordQuality q)
{
    const auto auditSwitchValue = q;
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:813:branches:1", true);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:814:branches:1", auditSwitchValue == ChordQuality::Major);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:815:branches:1", auditSwitchValue == ChordQuality::Minor);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:816:branches:1", auditSwitchValue == ChordQuality::Diminished);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:817:branches:1", auditSwitchValue == ChordQuality::Augmented);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:818:branches:1", auditSwitchValue == ChordQuality::HalfDiminished);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:819:branches:1", auditSwitchValue == ChordQuality::Suspended2);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:820:branches:1", auditSwitchValue == ChordQuality::Suspended4);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:821:branches:1", auditSwitchValue == ChordQuality::Power);
    switch (auditSwitchValue) {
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
// startTick is requested). This is read-only: it does not touch the production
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
    static const char* PCNAME[12] = { "C","Db","D","Eb","E","F","Gb","G","Ab","A","Bb","B" };

    out << "{\n";
    out << "  \"source\": \"" << sourceName << "\",\n";
    out << "  \"key_candidate_dump\": [\n";

    std::optional<analysis::KeyModeAnalysisResult> prevKey;
    bool firstEmitted = true;
    for (const AnalyzedRegion& r : regions) {
        analysis::keyresolver::KeyResolveDump dump;
        const Fraction regionStart = Fraction::fromTicks(r.startTick);
        const auto ranked = analysis::keyresolver::resolveKeyAndModeRanked(
            score, regionStart, static_cast<mu::engraving::staff_idx_t>(refStaff),
            excludeStaves, keyPrefs,
            mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:866:branches:1", prevKey.has_value()) ? &prevKey.value() : nullptr, &dump);

        bool match = targetTicks.count(r.startTick) > 0;
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:869:branches:1", !match)) {
            for (int t : targetTicks) {
                if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:871:branches:1", t >= r.startTick && t < r.endTick)) { match = true; break; }
            }
        }

        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:875:branches:1", match)) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:876:branches:1", !firstEmitted)) { out << ",\n"; }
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
            out << "      \"hysteresisPromoted\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:888:branches:1", dump.hysteresisPromoted) ? "true" : "false") << ",\n";
            out << "      \"strongPriorPromoted\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:889:branches:1", dump.strongPriorPromoted) ? "true" : "false") << ",\n";
            out << "      \"productionKey\": \"" << keyName(r.key.keySignatureFifths, r.key.mode) << "\",\n";
            out << "      \"resolvedWinner\": \"" << keyName(ranked.front().keySignatureFifths, ranked.front().mode) << "\",\n";
            out << "      \"candidates\": [\n";
            for (size_t ci = 0; ci < dump.candidates.size(); ++ci) {
                const analysis::KeyCandidateScore& c = dump.candidates[ci];
                const analysis::KeySigMode m = analysis::keyModeFromIndex(c.modeIndex);
                out << "        {"
                    << "\"tonicPc\": " << c.tonicPc
                    << ", \"label\": \"" << PCNAME[(c.tonicPc % 12 + 12) % 12] << analysis::keyModeSuffix(m) << "\""
                    << ", \"isMajor\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:899:branches:1", analysis::keyModeIsMajor(m)) ? "true" : "false")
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
                    << ", \"completeTriad\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:913:branches:1", c.hasCompleteTriad) ? "true" : "false")
                    << "}";
                out << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:915:branches:1", ci + 1 < dump.candidates.size()) ? ",\n" : "\n");
            }
            out << "      ]\n";
            out << "    }";
        }

        prevKey = ranked.front();
    }
    out << "\n  ]\n}\n";
}

// ══════════════════════════════════════════════════════════════════════════
// JSON output
// ══════════════════════════════════════════════════════════════════════════

// ── Stage 4c-i: key-agnostic cadence anchor (read-only diagnostic) ───────────
// Invokes the new authentic-cadence detector (composing/analysis/section/
// cadencekeyanchor) on the analyzed regions and emits its global tonic anchor +
// the detected cadences as an extra top-level "cadenceAnchor" key. Default OFF
// (dumpCadenceAnchor=false) so the standard .ours.json is byte-identical; the
// detector NEVER feeds the resolver/winner — it is measured, not wired (4c-ii).
static void writeCadenceAnchorJson(const std::vector<AnalyzedRegion>& regions,
                                   const std::set<int>& phraseBoundaryTicks,
                                   int keySignatureFifths,
                                   std::ostream& out)
{
    std::vector<analysis::CadenceRegionInput> input;
    input.reserve(regions.size());
    for (size_t ri = 0; ri < regions.size(); ++ri) {
        const auto& r = regions[ri];
        analysis::CadenceRegionInput ci;
        ci.startTick = r.startTick;
        ci.endTick = r.endTick;
        ci.rootPc = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:948:branches:1", r.hasAnalyzedChord) ? r.chord.identity.rootPc : -1;
        ci.quality = r.chord.identity.quality;
        ci.pitchClassMask = r.pcMask;
        // Stage 4c-iii: a region ENDS A PHRASE when a fermata sounds within
        // [startTick, endTick) — a structural (phrase-final) boundary — or it is
        // the final region of the piece (the piece-final cadence target).  This
        // is notation (key-agnostic), read from the engraving Score in main().
        bool endsPhrase = (ri + 1 == regions.size());
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:956:branches:1", !endsPhrase)) {
            auto it = phraseBoundaryTicks.lower_bound(r.startTick);
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:958:branches:1", it != phraseBoundaryTicks.end() && *it < r.endTick)) {
                endsPhrase = true;
            }
        }
        ci.endsPhrase = endsPhrase;
        input.push_back(ci);
    }

    const std::vector<analysis::AuthenticCadence> cadences =
        analysis::detectAuthenticCadences(input, keySignatureFifths);
    const analysis::CadenceKeyAnchor anchor =
        analysis::aggregateGlobalAnchor(cadences);

    out << "  \"cadenceAnchor\": {\n";
    out << "    \"keySignatureFifths\": " << keySignatureFifths            << ",\n";
    out << "    \"detected\": "    << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:973:branches:1", anchor.detected) ? "true" : "false") << ",\n";
    out << "    \"tonicPc\": "     << anchor.tonicPc                       << ",\n";
    out << "    \"minorMode\": "   << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:975:branches:1", anchor.minorMode) ? "true" : "false") << ",\n";
    out << "    \"confidence\": "  << fmtDouble(anchor.confidence, 5)      << ",\n";
    out << "    \"cadenceCount\": " << anchor.cadenceCount                 << ",\n";
    out << "    \"cadences\": [";
    for (size_t i = 0; i < cadences.size(); ++i) {
        const auto& c = cadences[i];
        out << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:981:branches:1", i == 0) ? "\n" : ",\n");
        out << "      {\"dominantTick\": " << c.dominantTick
            << ", \"tonicTick\": " << c.tonicTick
            << ", \"tonicPc\": " << c.tonicPc
            << ", \"minorMode\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:985:branches:1", c.minorMode) ? "true" : "false")
            << ", \"endsPhrase\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:986:branches:1", c.endsPhrase) ? "true" : "false")
            << ", \"chromaticLeadingTone\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:987:branches:1", c.chromaticLeadingTone) ? "true" : "false") << "}";
    }
    out << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:989:branches:1", cadences.empty()) ? "" : "\n    ") << "]\n";
    out << "  }";
}

// ── Stage 4d-i: key-agnostic local-modulation detector (read-only diagnostic) ─
// Invokes the new local-modulation detector (composing/analysis/section/
// localmodulationdetector) on the analyzed regions and emits its candidate
// local-key spans + the key-agnostic global anchor as an extra top-level
// "modulation" key.  Default OFF (dumpModulation=false) so the standard .ours.json
// is byte-identical.  The detector reads ONLY chord root/quality + pitch content +
// the per-cadence list (NEVER the resolved key / KeyArea — the no-circularity rule,
// design §3) and NEVER feeds the resolver/winner — it is measured, not wired (4d-ii).
// The CadenceRegionInput stream here is constructed IDENTICALLY to
// writeCadenceAnchorJson (same key-agnostic fields), so the detector and the
// cadence diagnostic see the same inputs.
static void writeModulationJson(const std::vector<AnalyzedRegion>& regions,
                                const std::set<int>& phraseBoundaryTicks,
                                int keySignatureFifths,
                                std::ostream& out)
{
    std::vector<analysis::CadenceRegionInput> input;
    input.reserve(regions.size());
    for (size_t ri = 0; ri < regions.size(); ++ri) {
        const auto& r = regions[ri];
        analysis::CadenceRegionInput ci;
        ci.startTick = r.startTick;
        ci.endTick = r.endTick;
        ci.rootPc = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1016:branches:1", r.hasAnalyzedChord) ? r.chord.identity.rootPc : -1;
        ci.quality = r.chord.identity.quality;
        ci.pitchClassMask = r.pcMask;
        bool endsPhrase = (ri + 1 == regions.size());
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1020:branches:1", !endsPhrase)) {
            auto it = phraseBoundaryTicks.lower_bound(r.startTick);
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1022:branches:1", it != phraseBoundaryTicks.end() && *it < r.endTick)) {
                endsPhrase = true;
            }
        }
        ci.endsPhrase = endsPhrase;
        input.push_back(ci);
    }

    const analysis::ModulationDetectionResult mod =
        analysis::detectLocalModulations(input, keySignatureFifths);

    out << "  \"modulation\": {\n";
    out << "    \"keySignatureFifths\": " << keySignatureFifths << ",\n";
    out << "    \"anchorDetected\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1035:branches:1", mod.anchor.detected) ? "true" : "false") << ",\n";
    out << "    \"anchorTonicPc\": " << mod.anchor.tonicPc << ",\n";
    out << "    \"anchorMinorMode\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1037:branches:1", mod.anchor.minorMode) ? "true" : "false") << ",\n";
    out << "    \"spanCount\": " << mod.spans.size() << ",\n";
    out << "    \"spans\": [";
    for (size_t i = 0; i < mod.spans.size(); ++i) {
        const auto& s = mod.spans[i];
        out << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1042:branches:1", i == 0) ? "\n" : ",\n");
        out << "      {\"startTick\": " << s.startTick
            << ", \"endTick\": " << s.endTick
            << ", \"tonicPc\": " << s.tonicPc
            << ", \"minorMode\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1046:branches:1", s.minorMode) ? "true" : "false")
            << ", \"establishmentChords\": " << s.establishmentChords
            << ", \"confirmingCadenceCount\": " << s.confirmingCadenceCount
            << ", \"firstCadenceTonicTick\": " << s.firstCadenceTonicTick
            << ", \"agreesWithAnchor\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1050:branches:1", s.agreesWithAnchor) ? "true" : "false") << "}";
    }
    out << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1052:branches:1", mod.spans.empty()) ? "" : "\n    ") << "]\n";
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
// decision never reads it (no-circularity; design §10).  It NEVER feeds the
// production resolver/winner/RN — it is measured, not wired (wiring is J-key-iii).
// The CadenceRegionInput-equivalent fields are built IDENTICALLY to
// writeCadenceAnchorJson / writeModulationJson (same key-agnostic inputs).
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
    std::vector<analysis::JointKeyRegionInput> input;
    input.reserve(regions.size());
    for (size_t ri = 0; ri < regions.size(); ++ri) {
        const auto& r = regions[ri];
        analysis::JointKeyRegionInput ji;
        ji.startTick = r.startTick;
        ji.endTick = r.endTick;
        ji.rootPc = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1089:branches:1", r.hasAnalyzedChord) ? r.chord.identity.rootPc : -1;
        ji.quality = r.chord.identity.quality;
        ji.pitchClassMask = r.pcMask;
        bool endsPhrase = (ri + 1 == regions.size());
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1093:branches:1", !endsPhrase)) {
            auto it = phraseBoundaryTicks.lower_bound(r.startTick);
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1095:branches:1", it != phraseBoundaryTicks.end() && *it < r.endTick)) {
                endsPhrase = true;
            }
        }
        ji.endsPhrase = endsPhrase;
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
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1111:branches:1", r.hasAnalyzedChord)) {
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
    out << "    \"anchorDetected\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1132:branches:1", jk.anchor.detected) ? "true" : "false") << ",\n";
    out << "    \"anchorTonicPc\": " << jk.anchor.tonicPc << ",\n";
    out << "    \"anchorMinorMode\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1134:branches:1", jk.anchor.minorMode) ? "true" : "false") << ",\n";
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
        out << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1150:branches:1", i == 0) ? "" : ", ")
            << "{\"tonicPc\": " << st.tonicPc
            << ", \"isMajor\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1152:branches:1", st.isMajor) ? "true" : "false") << "}";
    }
    out << "],\n";
    out << "    \"decisions\": [";
    for (size_t i = 0; i < jk.decisions.size(); ++i) {
        const auto& d = jk.decisions[i];
        out << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1158:branches:1", i == 0) ? "\n" : ",\n");
        out << "      {\"startTick\": " << d.startTick
            << ", \"endTick\": " << d.endTick
            << ", \"softTonicPc\": " << d.softTonicPc
            << ", \"softIsMajor\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1162:branches:1", d.softIsMajor) ? "true" : "false")
            << ", \"jointTonicPc\": " << d.jointTonicPc
            << ", \"jointIsMajor\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1164:branches:1", d.jointIsMajor) ? "true" : "false")
            << ", \"prodTonicPc\": " << d.prodTonicPc
            << ", \"prodIsMajor\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1166:branches:1", d.prodIsMajor) ? "true" : "false")
            << ", \"keyHardPinned\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1167:branches:1", d.keyHardPinned) ? "true" : "false")
            << ", \"chordPinned\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1168:branches:1", d.chordPinned) ? "true" : "false")
            << ", \"keyAmbiguous\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1169:branches:1", d.keyAmbiguous) ? "true" : "false")
            << ", \"coupled\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1170:branches:1", d.coupled) ? "true" : "false")
            << ", \"jointChanged\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1171:branches:1", d.jointChanged) ? "true" : "false")
            << ", \"anchorContributed\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1172:branches:1", d.anchorContributed) ? "true" : "false")
            << ", \"modulationContributed\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1173:branches:1", d.modulationContributed) ? "true" : "false")
            << ", \"homeMajorTonicPc\": " << d.homeMajorTonicPc
            << ", \"homeMinorTonicPc\": " << d.homeMinorTonicPc << "}";
    }
    out << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1177:branches:1", jk.decisions.empty()) ? "" : "\n    ") << "]\n";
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
        ti.rootPc = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1199:branches:1", r.hasAnalyzedChord) ? r.chord.identity.rootPc : -1;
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
        out << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1218:branches:1", i == 0) ? "\n" : ",\n");
        out << "      {\"startTick\": " << regions[i].startTick
            << ", \"isApplied\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1220:branches:1", l.isApplied) ? "true" : "false")
            << ", \"label\": \"" << jsonEscape(l.label) << "\""
            << ", \"targetPc\": " << l.targetPc
            << ", \"targetDegree\": " << l.targetDegree
            << ", \"hasSeventh\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1224:branches:1", l.hasSeventh) ? "true" : "false")
            << ", \"leadingTonePc\": " << l.leadingTonePc << "}";
    }
    out << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1227:branches:1", labels.empty()) ? "" : "\n    ") << "]";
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
    const auto auditSwitchValue = role;
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1244:branches:1", true);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1245:branches:1", auditSwitchValue == analysis::RelationalRole::None);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1246:branches:1", auditSwitchValue == analysis::RelationalRole::AugmentedSixth);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1247:branches:1", auditSwitchValue == analysis::RelationalRole::Neapolitan);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1248:branches:1", auditSwitchValue == analysis::RelationalRole::AppliedSecondary);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1249:branches:1", auditSwitchValue == analysis::RelationalRole::ModalMixture);
    switch (auditSwitchValue) {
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
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1261:branches:1", regions[j].hasAnalyzedChord && regions[j].chord.identity.rootPc >= 0)) {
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
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1286:branches:1", t.tpc >= 0)) { in.noteTpcs.push_back(t.tpc); }
        }
        const analysis::RelationalLabel rel = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1289:branches:1", r.hasAnalyzedChord)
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
        // (it "would write V7/III"). Built with the PUBLIC formatter on a hand-set function
        // context (the same fields the L5 module's makeResult sets), so it faithfully mirrors
        // the production inline path; not a re-implementation.
        std::string inl;
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1310:branches:1", r.hasAnalyzedChord)) {
            ChordAnalysisResult cr;
            cr.identity = r.chord.identity;
            cr.function.degree = analysis::region::diatonicDegreeForRootPc(
                r.chord.identity.rootPc, r.key.keySignatureFifths, r.key.mode);
            cr.function.diatonicToKey = (cr.function.degree >= 0);
            cr.function.keyTonicPc = r.key.tonicPc;
            cr.function.keyMode = r.key.mode;
            cr.function.nextRootPc = nextRoot;
            inl = analysis::ChordSymbolFormatter::formatRomanNumeral(cr);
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
        out << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1334:branches:1", i == 0) ? "\n" : ",\n");
        out << "      {\"startTick\": " << u.startTick
            << ", \"endTick\": " << u.endTick
            << ", \"rootPitchClass\": " << u.committedIdentity.rootPc
            << ", \"l5RomanNumeral\": \"" << jsonEscape(u.romanNumeral) << "\""
            << ", \"role\": \"" << relationalRoleName(u.relationalRole) << "\""
            << ", \"openMark\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1340:branches:1", u.openMark) ? "true" : "false")
            << ", \"inlineRomanNumeral\": \"" << jsonEscape(inlineRoman[i]) << "\""
            << ", \"nextRootPc\": " << nextRoots[i] << "}";
    }
    out << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1344:branches:1", out5.units.empty()) ? "" : "\n    ") << "]";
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
        const int rootPc = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1373:branches:1", r.hasAnalyzedChord) ? r.chord.identity.rootPc : -1;
        out << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1374:branches:1", i) ? ",\n    " : "\n    ");
        out << "{ \"startTick\": " << r.startTick
            << ", \"endTick\": " << r.endTick
            << ", \"key\": \"" << jsonEscape(keyName(r.key.keySignatureFifths, r.key.mode)) << "\""
            << ", \"rootPitchClass\": " << rootPc
            << ", \"keySeqMargin\": " << fmtDouble(r.keySeqMargin, 6)
            << ", \"keySigmoid\": " << fmtDouble(r.key.normalizedConfidence, 6)
            << ", \"uncertain\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1381:branches:1", r.keySeqMargin < 1.0) ? "true" : "false")
            << " }";
    }
    out << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1384:branches:1", regions.empty()) ? "]" : "\n  ]") << "\n}\n";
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
        const int rootPc = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1415:branches:1", r.hasAnalyzedChord) ? r.chord.identity.rootPc : -1;
        out << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1416:branches:1", i) ? ",\n    " : "\n    ");
        out << "{ \"startTick\": " << r.startTick
            << ", \"endTick\": " << r.endTick
            << ", \"rootPitchClass\": " << rootPc
            << ", \"fanoutTotal\": " << r.fanout.total
            << ", \"fanoutAboveThreshold\": " << r.fanout.aboveThreshold
            << ", \"distinctRootsTotal\": " << r.fanout.distinctRootsTotal
            << ", \"distinctRootsAbove\": " << r.fanout.distinctRootsAbove
            << " }";
    }
    out << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1426:branches:1", regions.empty()) ? "]" : "\n  ]") << "\n}\n";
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

        const int rootPitchClass = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1457:branches:1", r.hasAnalyzedChord) ? r.chord.identity.rootPc : -1;
        const std::string chordSym = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1459:branches:1", r.hasAnalyzedChord)
            ? analysis::ChordSymbolFormatter::formatSymbol(r.chord, r.key.keySignatureFifths)
            : std::string();
        const std::string romanNum = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1462:branches:1", r.hasAnalyzedChord)
            ? analysis::ChordSymbolFormatter::formatRomanNumeral(r.chord)
            : std::string();
        const std::string regionKeyName = keyName(r.key.keySignatureFifths, r.key.mode);
        const double durationQn = static_cast<double>(r.endTick - r.startTick) / Constants::DIVISION;

        // Chord score and margin (winner score − best alternative score).
        const double chordScore  = r.chord.identity.score;
        const double chordMargin = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1470:branches:1", r.alternatives.empty())
                                   ? 0.0
                                   : (chordScore - r.alternatives[0].identity.score);

        // Distinct pitch-class count from bitmask.
        int noteCount = 0;
        for (int bit = 0; bit < 12; ++bit) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1476:branches:1", r.pcMask & (static_cast<uint16_t>(1u) << bit))) ++noteCount;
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
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1497:branches:1", r.keyRanked.size() >= 2)) {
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
        out << "      \"bassIsRoot\": "      << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1509:branches:1", bassIsRoot) ? "true" : "false")                      << ",\n";
        out << "      \"noteCount\": "       << noteCount                                            << ",\n";
        out << "      \"diatonicToKey\": "    << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1511:branches:1", r.chord.function.diatonicToKey) ? "true" : "false") << ",\n";
        out << "      \"hasAnalyzedChord\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1512:branches:1", r.hasAnalyzedChord) ? "true" : "false")           << ",\n";
        out << "      \"tones\": [\n";

        for (size_t ti = 0; ti < r.tones.size(); ++ti) {
            const auto& tone = r.tones[ti];
            const bool isLastTone = (ti + 1 == r.tones.size());
            out << "        {"
                << "\"pitch\": " << tone.pitch << ", "
                << "\"tpc\": " << tone.tpc << ", "
                << "\"weight\": " << fmtDouble(tone.weight, 6) << ", "
                << "\"isBass\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1522:branches:1", tone.isBass) ? "true" : "false") << ", "
                << "\"durationInRegion\": " << tone.durationInRegion << ", "
                << "\"distinctMetricPositions\": " << tone.distinctMetricPositions << ", "
                << "\"simultaneousVoiceCount\": " << tone.simultaneousVoiceCount
                << "}" << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1526:branches:1", isLastTone) ? "" : ",") << "\n";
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
                << "\"bassIsRoot\": "     << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1544:branches:1", altBassIsRoot) ? "true" : "false") << ", "
                << "\"chordSymbol\": \""  << jsonEscape(altSym) << "\", "
                << "\"romanNumeral\": \"" << jsonEscape(altRn)  << "\", "
                << "\"score\": "          << fmtDouble(alt.identity.score, 5)
                << "}";
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1549:branches:1", !isLastAlt)) out << ",";
            out << "\n";
        }

        out << "      ]\n";
        out << "    }";
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1555:branches:1", !isLast)) out << ",";
        out << "\n";
    }

    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1559:branches:1", dumpCadenceAnchor || dumpTonicization || dumpModulation || dumpJointKey || dumpL5)) {
        out << "  ],\n";
        bool wroteExtra = false;
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1562:branches:1", dumpCadenceAnchor)) {
            writeCadenceAnchorJson(regions, phraseBoundaryTicks, notatedSignatureFifths, out);
            wroteExtra = true;
        }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1566:branches:1", dumpModulation)) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1567:branches:1", wroteExtra)) {
                out << ",\n";
            }
            writeModulationJson(regions, phraseBoundaryTicks, notatedSignatureFifths, out);
            wroteExtra = true;
        }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1573:branches:1", dumpJointKey)) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1574:branches:1", wroteExtra)) {
                out << ",\n";
            }
            writeJointKeyJson(regions, phraseBoundaryTicks, notatedSignatureFifths,
                              declaredModeOrdinal, out);
            wroteExtra = true;
        }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1581:branches:1", dumpTonicization)) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1582:branches:1", wroteExtra)) {
                out << ",\n";
            }
            writeTonicizationJson(regions, out);
            wroteExtra = true;
        }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1588:branches:1", dumpL5)) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1589:branches:1", wroteExtra)) {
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

static const char* diagPcName(int pc, int keyFifths)
{
    static constexpr const char* SHARP[12] = {
        "C","C#","D","D#","E","F","F#","G","G#","A","A#","B"
    };
    static constexpr const char* FLAT[12] = {
        "C","Db","D","Eb","E","F","Gb","G","Ab","A","Bb","B"
    };
    pc = ((pc % 12) + 12) % 12;
    return mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1615:branches:1", keyFifths < 0) ? FLAT[pc] : SHARP[pc];
}

static const char* diagQualityName(ChordQuality q)
{
    const auto auditSwitchValue = q;
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1620:branches:1", true);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1621:branches:1", auditSwitchValue == ChordQuality::Major);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1622:branches:1", auditSwitchValue == ChordQuality::Minor);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1623:branches:1", auditSwitchValue == ChordQuality::Diminished);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1624:branches:1", auditSwitchValue == ChordQuality::Augmented);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1625:branches:1", auditSwitchValue == ChordQuality::HalfDiminished);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1626:branches:1", auditSwitchValue == ChordQuality::Suspended2);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1627:branches:1", auditSwitchValue == ChordQuality::Suspended4);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1628:branches:1", auditSwitchValue == ChordQuality::Power);
    switch (auditSwitchValue) {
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

static const char* diagTemplateName(int tplIdx)
{
    // Must match the `templates` array order in RuleBasedChordAnalyzer::analyzeChord
    // (and the kMasks table in harmonicfunctionlayer.cpp) — all 17 of analysis::kTemplateCount.
    static constexpr const char* NAMES[] = {
        "Major triad {0,4,7}",
        "Maj7 {0,4,7,11}",
        "Dom7 {0,4,7,10}",
        "Dom7b5 {0,4,6,10}",
        "Minor triad {0,3,7}",
        "Min7 {0,3,7,10}",
        "Diminished {0,3,6}",
        "Sus4b5 {0,5,6,10}",
        "HalfDim {0,3,6,10}",
        "Augmented {0,4,8}",
        "Aug dom7 {0,4,8,10}",
        "Sus2 {0,2,7}",
        "Sus4 {0,5,7,10}",
        "Sus4+Maj7 {0,5,7,11}",
        "Sus4#5 {0,5,8,10}",
        "Sus#4 {0,6,7}",
        "Power {0,7}",
    };
    static_assert(sizeof(NAMES) / sizeof(NAMES[0]) == analysis::kTemplateCount,
                  "diagTemplateName must list all analysis::kTemplateCount templates");
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1658:branches:1", tplIdx < 0 || tplIdx >= static_cast<int>(analysis::kTemplateCount))) { return "Unknown"; }
    return NAMES[static_cast<size_t>(tplIdx)];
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
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1671:branches:1", !ctx)) {
        return "NONE (isolated region — progression signals computed with null temporal "
               "context; inter-region effects such as rootContinuityBonus feed are NOT "
               "represented. For in-context diagnosis see roadmap 2.3b.)";
    }
    std::ostringstream os;
    os << "PRESENT (previousRootPc=" << ctx->previousRootPc;
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1678:branches:1", ctx->previousRootPc >= 0)) {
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

    bool firstBlock = true;
    for (int targetMeasure : diagnoseMeasures) {
        // Find the first region at beat ~1 of this measure.
        const AnalyzedRegion* region = nullptr;
        for (const auto& r : regions) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1707:branches:1", r.measureNumber == targetMeasure)) {
                // Take the first region in this measure (beat 1 or earliest beat).
                if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1709:branches:1", !region || r.beat < region->beat)) {
                    region = &r;
                }
            }
        }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1714:branches:1", !region)) {
            // Measure not found — emit a stub.
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1716:branches:1", !firstBlock)) { out << ",\n"; }
            firstBlock = false;
            out << "    {\"measure\": " << targetMeasure << ", \"error\": \"measure not found\"}\n";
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

        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1740:branches:1", !firstBlock)) { out << ",\n"; }
        firstBlock = false;

        out << "    {\n";
        // Banner FIRST — every diagnosed region states its temporal context explicitly so
        // an isolated dump can never be mistaken for an in-context verdict (Stage 2.3).
        out << "      \"context\": \"" << jsonEscape(diagContextBanner(diagContext, keyFifths)) << "\",\n";
        out << "      \"measure\": " << region->measureNumber << ",\n";
        out << "      \"beat\": " << fmtDouble(region->beat, 4) << ",\n";
        out << "      \"key\": \"" << jsonEscape(keyName(region->key.keySignatureFifths, region->key.mode)) << "\",\n";
        out << "      \"output_symbol\": \"" << jsonEscape(
            mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1752:branches:1", region->hasAnalyzedChord)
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
                << "\"is_bass\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1766:branches:1", t.isBass) ? "true" : "false")
                << "}";
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1768:branches:1", ti + 1 < region->tones.size())) { out << ","; }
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
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1780:branches:1", diag.pcWeights[static_cast<size_t>(pc)] < 0.001)) { continue; }
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1781:branches:1", !firstPc)) { out << ", "; }
            firstPc = false;
            out << "\"" << diagPcName(pc, keyFifths) << "(" << pc << ")\": "
                << fmtDouble(diag.pcWeights[static_cast<size_t>(pc)], 5);
        }
        out << "},\n";

        // ── FINAL winner — the production winner BY CONSTRUCTION ────────
        // (diagnoseChord replays analyzeChord + applyIter8691Pedal +
        // applyPostScoringGates; diag.finalWinner == analyzeWithGates().front()).
        out << "      \"final_winner\": ";
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1792:branches:1", diag.hasWinner)) {
            const auto& w = diag.finalWinner.identity;
            out << "{"
                << "\"root_pc\": " << w.rootPc << ", "
                << "\"root_name\": \"" << diagPcName(w.rootPc, keyFifths) << "\", "
                << "\"bass_pc\": " << w.bassPc << ", "
                << "\"quality\": \"" << diagQualityName(w.quality) << "\", "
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
        const double oracleThreshold = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1812:branches:1", diag.oracleCells.empty())
                                     ? 0.0
                                     : diag.oracleCells.front().verticalScore * 0.75;
        out << "      \"oracle_top\": [\n";
        bool firstOracle = true;
        for (const auto& c : diag.oracleCells) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1817:branches:1", c.verticalScore < oracleThreshold)) { break; }
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1818:branches:1", !firstOracle)) { out << ",\n"; }
            firstOracle = false;
            out << "        {"
                << "\"bass_pc\": " << c.bassPc << ", "
                << "\"root_pc\": " << c.rootPc << ", "
                << "\"root_name\": \"" << diagPcName(c.rootPc, keyFifths) << "\", "
                << "\"template_idx\": " << c.templateIdx << ", "
                << "\"template_name\": \"" << diagTemplateName(c.templateIdx) << "\", "
                << "\"quality\": \"" << diagQualityName(c.quality) << "\", "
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
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1844:branches:1", !firstComp)) { out << ",\n"; }
            firstComp = false;
            out << "        {"
                << "\"bass_pc\": " << c.bassPc << ", "
                << "\"root_pc\": " << c.rootPc << ", "
                << "\"root_name\": \"" << diagPcName(c.rootPc, keyFifths) << "\", "
                << "\"template_idx\": " << c.templateIdx << ", "
                << "\"quality\": \"" << diagQualityName(c.quality) << "\", "
                << "\"competition_score\": " << fmtDouble(c.competitionScore, 5) << ", "
                << "\"rcb\": " << fmtDouble(c.rootContinuityBonus, 5) << ", "
                << "\"rcb_raw\": " << fmtDouble(c.rootContinuityBonusRaw, 5) << ", "
                << "\"rcb_withheld_by_gate_r\": "
                << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1856:branches:1", c.rootContinuityWithheldByGateR) ? "true" : "false") << ", "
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
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1869:branches:1", diag.postGates.hasCompetitionWinner)) {
            const auto& pg = diag.postGates;
            out << "\"competition_winner\": {"
                << "\"root_pc\": " << pg.competitionWinnerRootPc << ", "
                << "\"bass_pc\": " << pg.competitionWinnerBassPc << ", "
                << "\"quality\": \"" << diagQualityName(pg.competitionWinnerQuality) << "\", "
                << "\"score\": " << fmtDouble(pg.competitionWinnerScore, 5) << "}, "
                << "\"iter8691_changed_winner\": "
                << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1877:branches:1", pg.iter8691ChangedWinner) ? "true" : "false") << ", "
                << "\"gates_changed_winner\": "
                << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1879:branches:1", pg.gatesChangedWinner) ? "true" : "false");
        } else {
            out << "\"competition_winner\": null";
        }
        out << "},\n";

        // ── Extension flags of the winning result ───────────────────────
        out << "      \"extension_flags\": {\n";
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1887:branches:1", region->hasAnalyzedChord)) {
            const uint32_t ext = region->chord.identity.extensions;
            out << "        \"hasMinorSeventh\": "      << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1889:branches:1", analysis::hasExtension(ext, analysis::Extension::MinorSeventh))      ? "true" : "false") << ",\n";
            out << "        \"hasMajorSeventh\": "      << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1890:branches:1", analysis::hasExtension(ext, analysis::Extension::MajorSeventh))      ? "true" : "false") << ",\n";
            out << "        \"hasDimSeventh\": "        << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1891:branches:1", analysis::hasExtension(ext, analysis::Extension::DiminishedSeventh)) ? "true" : "false") << ",\n";
            out << "        \"hasAddedSixth\": "        << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1892:branches:1", analysis::hasExtension(ext, analysis::Extension::AddedSixth))        ? "true" : "false") << ",\n";
            out << "        \"hasNaturalNinth\": "      << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1893:branches:1", analysis::hasExtension(ext, analysis::Extension::NaturalNinth))      ? "true" : "false") << ",\n";
            out << "        \"hasFlatNinth\": "         << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1894:branches:1", analysis::hasExtension(ext, analysis::Extension::FlatNinth))         ? "true" : "false") << ",\n";
            out << "        \"hasSharpNinth\": "        << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1895:branches:1", analysis::hasExtension(ext, analysis::Extension::SharpNinth))        ? "true" : "false") << ",\n";
            out << "        \"hasNaturalEleventh\": "   << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1896:branches:1", analysis::hasExtension(ext, analysis::Extension::NaturalEleventh))   ? "true" : "false") << ",\n";
            out << "        \"hasSharpEleventh\": "     << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1897:branches:1", analysis::hasExtension(ext, analysis::Extension::SharpEleventh))     ? "true" : "false") << ",\n";
            out << "        \"hasNaturalThirteenth\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1898:branches:1", analysis::hasExtension(ext, analysis::Extension::NaturalThirteenth)) ? "true" : "false") << ",\n";
            out << "        \"hasFlatThirteenth\": "    << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1899:branches:1", analysis::hasExtension(ext, analysis::Extension::FlatThirteenth))    ? "true" : "false") << ",\n";
            out << "        \"hasSharpThirteenth\": "   << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1900:branches:1", analysis::hasExtension(ext, analysis::Extension::SharpThirteenth))   ? "true" : "false") << ",\n";
            out << "        \"hasFlatFifth\": "         << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1901:branches:1", analysis::hasExtension(ext, analysis::Extension::FlatFifth))         ? "true" : "false") << ",\n";
            out << "        \"hasSharpFifth\": "        << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1902:branches:1", analysis::hasExtension(ext, analysis::Extension::SharpFifth))        ? "true" : "false") << ",\n";
            out << "        \"omitsThird\": "           << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1903:branches:1", analysis::hasExtension(ext, analysis::Extension::OmitsThird))        ? "true" : "false") << ",\n";
            out << "        \"isSixNine\": "            << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:1904:branches:1", analysis::hasExtension(ext, analysis::Extension::SixNine))           ? "true" : "false") << "\n";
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
                           " [--preset Standard|Jazz|Modal|Baroque|Contemporary|Default]"
                           " [--dump-regions batch|notation|notation-premerge]"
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
        << "  Loads a score, runs harmonic analysis (ChordAnalyzer + KeyModeAnalyzer)\n"
        << "  and writes JSON to output.json, or to stdout if no output file given.\n"
        << "\n"
        << "  --preset  Apply a named mode prior preset (default: Standard).\n"
        << "            Run the same corpus under different presets and diff the\n"
        << "            results to identify mode-inference improvements.\n"
        << "            'Default' is not a tuning preset: it reproduces the live\n"
        << "            product's out-of-box config (app mode-prior settings defaults\n"
        << "            + untouched chord prefs) for measurement (Stage 2.4 V4).\n"
        << "  --param-override <file>\n"
        << "            Stage-5 fitter (design D-6): override scoring-constant values by\n"
        << "            name from a line-based file ('name value' per line, '#' comments).\n"
        << "            Reaches the file-level scoring constants (G1/G6/G7) and the\n"
        << "            ChordAnalyzerPreferences fields (G2-G5). A line\n"
        << "            'disable_rule <Name>' disables one docs/scoring_model.md §6\n"
        << "            post-scoring rule (measurement-only, Phase 2.2). Byte-identical\n"
        << "            when absent; strict (an unknown name or malformed line aborts).\n"
        << "  --dump-regions <mode>\n"
        << "            Select which analysis path to serialize. 'batch' writes the\n"
        << "            tool's current batch path, 'notation' writes the live notation\n"
        << "            bridge result, 'notation-premerge' writes the notation\n"
        << "            bridge regions before same-chord merge/absorption.\n"
        << "  --section-level\n"
        << "            (Stage 2.2 prototype) Run the user-facing section pipeline\n"
        << "            (analyzeSection: measure layout, gap-tone insertion, key/mode\n"
        << "            stabilization, sparse-quality refinement) on top of the batch\n"
        << "            region stream. Default OFF. Only affects --dump-regions batch.\n"
        << "  --validate-slices\n"
        << "            (Layer-2 diagnostic) Build the layer-1 note model, run the REAL\n"
        << "            changePointSlices, and check the slice invariants (boundary-set\n"
        << "            match, covering/no-gaps, positive width, constant sonority, tie\n"
        << "            spans, determinism) against an INDEPENDENT oracle recomputed from\n"
        << "            the note model. Emits one per-stem JSON object and RETURNS before\n"
        << "            any analysis runs (the analysis pipeline is never invoked, so its\n"
        << "            output is unchanged). Exit 0 if all invariants held, 2 if any\n"
        << "            failed. Default OFF.\n"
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
        << "            (OI-178 ADOPTION, user-ratified 2026-07-26) Produce the standard\n"
        << "            .ours.json for the input score from the joint estimator's decode\n"
        << "            (tables + selected weights read from <artifact-dir>, e.g.\n"
        << "            tools/joint_estimator) INSTEAD of the legacy analyzeScore pipeline.\n"
        << "            INTENTIONAL behavior change; batch/corpus surface only (notation\n"
        << "            stays legacy). Default OFF (default output byte-identical).\n"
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
        << "            ChordSliceDecoderPreferences for the --decode-chords path only\n"
        << "            (read nowhere else; production stays byte-identical). Default =\n"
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
        << "            the full root × template scoring breakdown. Output replaces the\n"
        << "            standard regions JSON. Example: --diagnose-measures 1,2,3,5,7\n"
        << "  --dump-key-candidates TICK[,TICK,...]\n"
        << "            (Stage-4 emission instrument, read-only) For each region whose\n"
        << "            [startTick,endTick) contains a listed tick, emits the per-region\n"
        << "            key-resolution trace and the full per-candidate emission score\n"
        << "            breakdown (the six KeyModeAnalyzer terms + declared penalty +\n"
        << "            disambiguation). Production analysis is byte-identical; the dump\n"
        << "            only serializes scores already computed. Output replaces the\n"
        << "            standard regions JSON. Example: --dump-key-candidates 0,4800,9600\n"
        << "  --dump-cadence-anchor\n"
        << "            (Stage 4c-i, read-only) Append a top-level \"cadenceAnchor\" key\n"
        << "            to the standard regions JSON: the key-agnostic authentic-cadence\n"
        << "            detector's global (tonicPc, mode, confidence) anchor plus the\n"
        << "            detected cadences. The detector reads only chord root/quality +\n"
        << "            pitch content (never the resolved key) and NEVER feeds scoring;\n"
        << "            production analysis is byte-identical. Default OFF.\n"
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
        << "            resolved key/KeyArea) and NEVER feeds scoring; production analysis\n"
        << "            is byte-identical. Default OFF.\n"
        << "  --dump-joint-key\n"
        << "            (J-key-i, read-only) Append a top-level \"jointKey\" object to the\n"
        << "            standard regions JSON: the scoped constrained-joint KEY decision\n"
        << "            per region, in BOTH configs (soft-only and soft+scoped-joint), plus\n"
        << "            the structural flags (hard-pinned / chord-pinned / coupled). The\n"
        << "            producer integrates only key-agnostic + local-candidate evidence\n"
        << "            (the production resolved key is an ECHOED reference, never read) and\n"
        << "            NEVER feeds the resolver/winner/RN; production analysis is\n"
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
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2241:branches:1", !(e.plays && e.visible && e.staffEligible))) {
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

    // #6 — determinism: identical output across two calls. ────────────────────
    bool deterministic = (slices.size() == slices2.size());
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2262:branches:1", deterministic)) {
        for (std::size_t i = 0; i < slices.size(); ++i) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2264:branches:1", slices[i].start != slices2[i].start || slices[i].end != slices2[i].end)) {
                deterministic = false;
                violations.push_back({ "determinism",
                    "two changePointSlices calls disagree at index " + std::to_string(i),
                    slices[i].start, slices2[i].start });
                break;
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
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2281:branches:1", bexp.size() < 2)) {
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2282:branches:1", !slices.empty())) {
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
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2298:branches:1", sliceBoundaries != bexp)) {
            // Report the first divergence in each direction.
            for (int b : bexp) {
                if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2301:branches:1", !sliceBoundaries.count(b))) {
                    violations.push_back({ "boundary-set-match",
                        "expected boundary missing from slicer output", b, 0 });
                    break;
                }
            }
            for (int b : sliceBoundaries) {
                if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2308:branches:1", !bexp.count(b))) {
                    violations.push_back({ "boundary-set-match",
                        "spurious boundary in slicer output (not in oracle)", b, 0 });
                    break;
                }
            }
        }

        // #2 — covering, no gaps/overlaps; endpoints anchored to the domain. ──
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2317:branches:1", slices.front().start != *bexp.begin())) {
            violations.push_back({ "covering-front",
                "first slice start != domain start", slices.front().start, *bexp.begin() });
        }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2321:branches:1", slices.back().end != *bexp.rbegin())) {
            violations.push_back({ "covering-back",
                "last slice end != domain end", slices.back().end, *bexp.rbegin() });
        }
        for (std::size_t i = 0; i + 1 < slices.size(); ++i) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2326:branches:1", slices[i].end != slices[i + 1].start)) {
                violations.push_back({ "covering-contiguous",
                    "gap/overlap between consecutive slices at index " + std::to_string(i),
                    slices[i].end, slices[i + 1].start });
                break;
            }
        }
    }

    // #3 — positive width: every emitted slice has start < end. ───────────────
    for (std::size_t i = 0; i < slices.size(); ++i) {
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2337:branches:1", !(slices[i].start < slices[i].end))) {
            violations.push_back({ "positive-width",
                "non-positive-width slice at index " + std::to_string(i),
                slices[i].start, slices[i].end });
            break;
        }
    }

    // #4 — constant tonal sonority (INDEPENDENT recompute): within each slice
    //      (s,e) no eligible note onset or release lies strictly inside. The
    //      eligible overlap set is therefore constant across the slice. ────────
    for (const Slice& sl : slices) {
        bool bad = false;
        for (const NoteEvent* e : eligible) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2351:branches:1", sl.start < e->onset && e->onset < sl.end)) {
                violations.push_back({ "constant-sonority",
                    "eligible onset strictly inside slice [" + std::to_string(sl.start)
                    + "," + std::to_string(sl.end) + ")", sl.start, e->onset });
                bad = true;
                break;
            }
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2358:branches:1", sl.start < e->release && e->release < sl.end)) {
                violations.push_back({ "constant-sonority",
                    "eligible release strictly inside slice [" + std::to_string(sl.start)
                    + "," + std::to_string(sl.end) + ")", sl.start, e->release });
                bad = true;
                break;
            }
        }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2366:branches:1", bad)) {
            break;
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
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2383:branches:1", e->onset > e->release)) {
                violations.push_back({ "tie-span",
                    "eligible note onset > release (inverted span)", e->onset, e->release });
                break;
            }
            // A zero-width eligible note contributes a single deduped tick that
            // opens no slice (a fact) — its endpoint need not be a slice boundary
            // when it is the lone boundary; only check when the domain is sliced.
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2391:branches:1", slices.empty())) {
                continue;
            }
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2394:branches:1", !sliceBoundaries.count(e->onset) || !sliceBoundaries.count(e->release))) {
                violations.push_back({ "tie-span",
                    "eligible note endpoint absent from slicer boundaries",
                    e->onset, e->release });
                break;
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
    const int domainStart = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2417:branches:1", bexp.empty()) ? 0 : *bexp.begin();
    const int domainEnd   = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2418:branches:1", bexp.empty()) ? 0 : *bexp.rbegin();
    for (int t : bexp) {
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2420:branches:1", t > domainStart && t < domainEnd
            && eligibleReleases.count(t) && !eligibleOnsets.count(t))) {
            ++releaseOnlyBoundaries;
        }
    }
    for (const Slice& sl : slices) {
        bool hasEligible = false;
        for (const NoteEvent* e : eligible) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2428:branches:1", e->onset < sl.end && e->release > sl.start)) {
                hasEligible = true;
                break;
            }
        }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2433:branches:1", hasEligible)) {
            ++nonEmpty;
            const bool releaseOpened = (sl.start > domainStart)
                && eligibleReleases.count(sl.start) && !eligibleOnsets.count(sl.start);
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2437:branches:1", releaseOpened)) {
                ++releaseOpenedNonEmpty;
            }
        } else {
            ++emptySlices;
        }
    }

    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2445:branches:1", !violations.empty())) {
        ok = false;
    }

    // ── Emit the per-stem JSON object. ───────────────────────────────────────
    std::ostringstream os;
    os << "{\n";
    os << "  \"stem\": \"" << jsonEscape(stem) << "\",\n";
    os << "  \"ok\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2453:branches:1", ok) ? "true" : "false") << ",\n";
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
    os << "  \"deterministic\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2464:branches:1", deterministic) ? "true" : "false") << ",\n";
    os << "  \"sliceMs\": " << fmtDouble(sliceMs, 6) << ",\n";
    os << "  \"violations\": [";
    for (std::size_t i = 0; i < violations.size(); ++i) {
        const SliceViolation& v = violations[i];
        os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2469:branches:1", i) ? ",\n    " : "\n    ");
        os << "{ \"invariant\": \"" << jsonEscape(v.invariant) << "\""
           << ", \"detail\": \"" << jsonEscape(v.detail) << "\""
           << ", \"tickA\": " << v.tickA
           << ", \"tickB\": " << v.tickB << " }";
    }
    os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2475:branches:1", violations.empty()) ? "]\n" : "\n  ]\n");
    os << "}\n";
    return os.str();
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
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2509:branches:1", sk.uncertain)) {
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
        const MeasureTickInfo mi = locateMeasureByTick(score, Fraction::fromTicks(s));
        const int measureNumber = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2526:branches:1", mi.measure) ? mi.number : 0;
        const double beat = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2528:branches:1", mi.measure)
            ? 1.0 + static_cast<double>(s - mi.measure->tick().ticks()) / Constants::DIVISION
            : 1.0;
        const double duration = static_cast<double>(e - s) / Constants::DIVISION;
        const std::string key = keyName(sk.chosen.keySignatureFifths, sk.chosen.mode);

        os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2533:branches:1", i) ? ",\n    " : "\n    ");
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
           << ", \"uncertain\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2552:branches:1", sk.uncertain) ? "true" : "false");
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2553:branches:1", !sk.alternatives.empty())) {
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
            os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2572:branches:1", a) ? ", " : "") << "{ \"key\": \"" << jsonEscape(altKey)
               << "\", \"confidence\": " << fmtDouble(alt.score, 6) << " }";
        }
        os << "]";
        os << " }";
    }
    os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2578:branches:1", decoded.empty()) ? "]\n" : "\n  ]\n");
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
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2618:branches:1", mIdx == 0)) { continue; }
        const int a = m->tick().ticks();
        const int b = a + m->ticks().ticks();
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2621:branches:1", b > a)) { ranges.emplace_back(a, b); }
    }

    auto sameAnalysis = [](const std::vector<HarmonicRegion>& x,
                           const std::vector<HarmonicRegion>& y) {
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2626:branches:1", x.size() != y.size())) { return false; }
        for (size_t i = 0; i < x.size(); ++i) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2628:branches:1", x[i].startTick != y[i].startTick || x[i].endTick != y[i].endTick)) { return false; }
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2629:branches:1", x[i].keyModeResult.tonicPc != y[i].keyModeResult.tonicPc)) { return false; }
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2630:branches:1", x[i].keyModeResult.isMajor() != y[i].keyModeResult.isMajor())) { return false; }
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2631:branches:1", x[i].chordResult.identity.rootPc != y[i].chordResult.identity.rootPc)) { return false; }
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2632:branches:1", x[i].chordResult.identity.quality != y[i].chordResult.identity.quality)) { return false; }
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
        on.reachBack.maxReachSteps = 8;             // hard bound
        on.reachBack.incrementTicks = 0;            // one measure (L3's natural unit)
        on.reachBack.minOpeningConfidence = 0.0;    // the primary "uncertain" trigger only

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
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2662:branches:1", diff)) { ++changed; }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2663:branches:1", !offR.empty() && !onR.empty()
            && offR.front().keyModeResult.tonicPc != onR.front().keyModeResult.tonicPc)) {
            ++leadKeyChanged;
        }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2667:branches:1", r)) { os << ","; }
        os << "\n    {\"start\": " << ranges[r].first << ", \"end\": " << ranges[r].second
           << ", \"changed\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2669:branches:1", diff) ? "true" : "false")
           << ", \"offMs\": " << offMs << ", \"onMs\": " << onMs << "}";
    }
    os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2672:branches:1", ranges.empty()) ? "]" : "\n  ]") << ",\n";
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
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2713:branches:1", sc.hasChord)) { ++namedCount; }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2714:branches:1", sc.uncertain)) { ++uncertainCount; }
    }

    const std::string keyStr = keyName(keySigFifths, keyMode);

    // Build a display chord symbol from a candidate (reuses the production formatter
    // on a minimal identity — no function/extension state; this increment names the
    // basic chord only).
    auto symbolFor = [&](const cs::ChordSliceCandidate& c) -> std::string {
        analysis::ChordAnalysisResult res;
        res.identity.rootPc     = c.rootPc;
        res.identity.rootTpc    = c.rootTpc;
        res.identity.bassPc     = c.bassPc;
        res.identity.bassTpc    = c.bassTpc;
        res.identity.quality    = c.quality;
        res.identity.tiePriority = c.tiePriority;
        return analysis::ChordSymbolFormatter::formatSymbol(res, keySigFifths);
    };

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
        const MeasureTickInfo mi = locateMeasureByTick(score, Fraction::fromTicks(s));
        const int measureNumber = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2747:branches:1", mi.measure) ? mi.number : 0;
        const double beat = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2749:branches:1", mi.measure)
            ? 1.0 + static_cast<double>(s - mi.measure->tick().ticks()) / Constants::DIVISION
            : 1.0;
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

        const int rootPc = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2766:branches:1", sc.hasChord) ? sc.chosen.rootPc : -1;
        const int bassPc = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2767:branches:1", sc.hasChord) ? sc.chosen.bassPc : -1;
        const bool bassIsRoot = sc.hasChord && sc.chosen.bassIsRoot();
        const char* quality = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2769:branches:1", sc.hasChord) ? qualityToString(sc.chosen.quality) : "Unknown";
        const std::string chordSym = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2770:branches:1", sc.hasChord) ? symbolFor(sc.chosen) : std::string();

        os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2772:branches:1", i) ? ",\n    " : "\n    ");
        os << "{ \"measureNumber\": " << measureNumber
           << ", \"beat\": " << fmtDouble(beat, 4)
           << ", \"startTick\": " << s
           << ", \"endTick\": " << e
           << ", \"duration\": " << fmtDouble(duration, 4)
           << ", \"rootPitchClass\": " << rootPc
           << ", \"bassPitchClass\": " << bassPc
           << ", \"bassIsRoot\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2780:branches:1", bassIsRoot) ? "true" : "false")
           << ", \"quality\": \"" << quality << "\""
           << ", \"chordSymbol\": \"" << jsonEscape(chordSym) << "\""
           << ", \"romanNumeral\": \"\""
           << ", \"key\": \"" << jsonEscape(keyStr) << "\""
           << ", \"keyConfidence\": 0"
           << ", \"chordScore\": " << fmtDouble(mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2786:branches:1", sc.hasChord) ? sc.chosen.score : 0.0, 5)
           << ", \"chordScoreMargin\": " << fmtDouble(sc.confidence, 5)
           << ", \"confidence\": " << fmtDouble(sc.confidence, 5)
           << ", \"uncertain\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2789:branches:1", sc.uncertain) ? "true" : "false")
           << ", \"hasChord\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2790:branches:1", sc.hasChord) ? "true" : "false")
           << ", \"pitchClassSet\": " << pcMask
           << ", \"noteCount\": " << soundingPcs.size();

        os << ", \"soundingPitchClasses\": [";
        { bool f = true; for (int pc : soundingPcs) { os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2795:branches:1", f) ? "" : ", ") << pc; f = false; } }
        os << "]";

        // Membership split (Increment B): the per-note chord-tone / non-chord-tone
        // decision over the focal slice's sounding pitch classes (the §10 metric).
        os << ", \"noteClassifications\": { \"chordTones\": [";
        { bool f = true; for (int pc : sc.chordTonePcs) { os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2801:branches:1", f) ? "" : ", ") << pc; f = false; } }
        os << "], \"nonChordTones\": [";
        { bool f = true; for (int pc : sc.nonChordTonePcs) { os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2803:branches:1", f) ? "" : ", ") << pc; f = false; } }
        os << "] }";

        os << ", \"alternatives\": [";
        for (size_t a = 0; a < sc.alternatives.size(); ++a) {
            const cs::ChordSliceCandidate& alt = sc.alternatives[a];
            os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2809:branches:1", a) ? ", " : "")
               << "{ \"rootPitchClass\": " << alt.rootPc
               << ", \"bassPitchClass\": " << alt.bassPc
               << ", \"quality\": \"" << qualityToString(alt.quality) << "\""
               << ", \"bassIsRoot\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2813:branches:1", alt.bassIsRoot()) ? "true" : "false")
               << ", \"chordSymbol\": \"" << jsonEscape(symbolFor(alt)) << "\""
               << ", \"score\": " << fmtDouble(alt.score, 5) << " }";
        }
        os << "]";
        os << " }";
    }
    os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2820:branches:1", decoded.empty()) ? "]\n" : "\n  ]\n");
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
                             const std::set<size_t>& /*excludeStaves*/)
{
    namespace vl = mu::composing::analysis::voiceleading;

    const NoteModel model = NoteModel::build(score);
    const vl::VoiceLinearView view = vl::buildVoiceLinearView(model);
    std::vector<vl::MotionEvent> motionEvents;
    const vl::MotionProfile motion = vl::computeMotionProfile(view, &motionEvents);
    const vl::IntervalProfile interval = vl::computeIntervalProfileAggregate(view);
    const std::vector<vl::ReducedLine> reduced = vl::reducedOnsetSeries(view);
    const vl::VoiceLeadingSpan span =
        vl::classifyTexture(motion, interval, model.loadedStart(), model.loadedEnd());

    auto motionTypeName = [](vl::MotionType t) -> const char* {
        const auto auditSwitchValue = t;
        mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2851:branches:1", true);
        mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2852:branches:1", auditSwitchValue == vl::MotionType::Parallel);
        mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2853:branches:1", auditSwitchValue == vl::MotionType::Similar);
        mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2854:branches:1", auditSwitchValue == vl::MotionType::Contrary);
        mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2855:branches:1", auditSwitchValue == vl::MotionType::Oblique);
        switch (auditSwitchValue) {
        case vl::MotionType::Parallel: return "parallel";
        case vl::MotionType::Similar:  return "similar";
        case vl::MotionType::Contrary: return "contrary";
        case vl::MotionType::Oblique:  return "oblique";
        }
        return "?";
    };
    auto classNameOf = [](vl::TextureClass c) -> const char* {
        const auto auditSwitchValue = c;
        mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2860:branches:1", true);
        mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2861:branches:1", auditSwitchValue == vl::TextureClass::Contrapuntal);
        mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2862:branches:1", auditSwitchValue == vl::TextureClass::HomophonicClassical);
        mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2863:branches:1", auditSwitchValue == vl::TextureClass::HomophonicPianistic);
        mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2864:branches:1", auditSwitchValue == vl::TextureClass::ModerateMixed);
        switch (auditSwitchValue) {
        case vl::TextureClass::Contrapuntal:        return "Contrapuntal";
        case vl::TextureClass::HomophonicClassical: return "HomophonicClassical";
        case vl::TextureClass::HomophonicPianistic: return "HomophonicPianistic";
        case vl::TextureClass::ModerateMixed:       return "ModerateMixed";
        }
        return "?";
    };
    auto reasonName = [](vl::AbstentionReason r) -> const char* {
        const auto auditSwitchValue = r;
        mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2869:branches:1", true);
        mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2870:branches:1", auditSwitchValue == vl::AbstentionReason::None);
        mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2871:branches:1", auditSwitchValue == vl::AbstentionReason::NoPair);
        mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2872:branches:1", auditSwitchValue == vl::AbstentionReason::TooFewSamples);
        mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2873:branches:1", auditSwitchValue == vl::AbstentionReason::LowMargin);
        mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2874:branches:1", auditSwitchValue == vl::AbstentionReason::LowFit);
        switch (auditSwitchValue) {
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
        os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2891:branches:1", i == 0) ? "\n" : ",\n");
        os << "    { \"staff\": " << rl.staff << ", \"voice\": " << rl.voice << ", \"onsets\": [";
        for (size_t k = 0; k < rl.onsets.size(); ++k) {
            os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2894:branches:1", k == 0) ? "" : ", ") << "[" << rl.onsets[k].first << ", " << rl.onsets[k].second << "]";
        }
        os << "] }";
    }
    os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2898:branches:1", reduced.empty()) ? "],\n" : "\n  ],\n");

    os.precision(12);
    os << "  \"motionProfile\": { \"parallel\": " << motion.parallel
       << ", \"similar\": " << motion.similar << ", \"contrary\": " << motion.contrary
       << ", \"oblique\": " << motion.oblique << ", \"sampleCount\": " << motion.sampleCount
       << ", \"eligibleVoiceCount\": " << motion.eligibleVoiceCount
       << ", \"voicePairCount\": " << motion.voicePairCount
       << ", \"defined\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2906:branches:1", motion.defined) ? "true" : "false") << " },\n";

    os << "  \"intervalProfile\": { \"hist\": [";
    for (size_t k = 0; k < interval.hist.size(); ++k) {
        os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2910:branches:1", k == 0) ? "" : ", ") << interval.hist[k];
    }
    os << "], \"repeat\": " << interval.repeat << ", \"step\": " << interval.step
       << ", \"leap\": " << interval.leap << ", \"intervalCount\": " << interval.intervalCount
       << ", \"defined\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2914:branches:1", interval.defined) ? "true" : "false") << " },\n";

    os << "  \"motionEvents\": [";
    for (size_t i = 0; i < motionEvents.size(); ++i) {
        const vl::MotionEvent& me = motionEvents[i];
        os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2919:branches:1", i == 0) ? "\n" : ",\n");
        os << "    { \"staffU\": " << me.staffU << ", \"voiceU\": " << me.voiceU
           << ", \"staffV\": " << me.staffV << ", \"voiceV\": " << me.voiceV
           << ", \"sampleTick\": " << me.sampleTick << ", \"type\": \"" << motionTypeName(me.type)
           << "\", \"before\": " << me.harmonicIntervalBefore
           << ", \"after\": " << me.harmonicIntervalAfter << " }";
    }
    os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2926:branches:1", motionEvents.empty()) ? "],\n" : "\n  ],\n");

    os << "  \"textureClass\": { \"committed\": \"" << classNameOf(span.committed)
       << "\", \"confidence\": " << span.confidence
       << ", \"abstained\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2930:branches:1", span.abstained) ? "true" : "false")
       << ", \"reason\": \"" << reasonName(span.reason) << "\""
       << ", \"motionSampleCount\": " << span.motionSampleCount
       << ", \"clippedBySelectionEdge\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2933:branches:1", span.clippedBySelectionEdge) ? "true" : "false")
       << ", \"cueDenied\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2934:branches:1", span.cueDenied) ? "true" : "false")
       << ", \"ranked\": [";
    for (size_t i = 0; i < span.ranked.size(); ++i) {
        const vl::ClassFit& cf = span.ranked[i];
        os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2938:branches:1", i == 0) ? "" : ", ") << "{ \"cls\": \"" << classNameOf(cf.cls)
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
// file; main() returns immediately after it, so analyzeScore / analyzeRegions
// are NEVER reached (default OFF ⇒ production output byte-identical). The new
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
    const auto auditSwitchValue = t;
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:2999:branches:1", true);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3000:branches:1", auditSwitchValue == analysis::FunctionalCadenceType::None);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3001:branches:1", auditSwitchValue == analysis::FunctionalCadenceType::PerfectAuthentic);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3002:branches:1", auditSwitchValue == analysis::FunctionalCadenceType::ImperfectAuthentic);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3003:branches:1", auditSwitchValue == analysis::FunctionalCadenceType::Half);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3004:branches:1", auditSwitchValue == analysis::FunctionalCadenceType::PhrygianHalf);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3005:branches:1", auditSwitchValue == analysis::FunctionalCadenceType::Deceptive);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3006:branches:1", auditSwitchValue == analysis::FunctionalCadenceType::Plagal);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3007:branches:1", auditSwitchValue == analysis::FunctionalCadenceType::Evaded);
    switch (auditSwitchValue) {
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
    const auto auditSwitchValue = b;
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3014:branches:1", true);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3015:branches:1", auditSwitchValue == analysis::ResolutionBasis::None);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3016:branches:1", auditSwitchValue == analysis::ResolutionBasis::Progression);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3017:branches:1", auditSwitchValue == analysis::ResolutionBasis::CadenceVote);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3018:branches:1", auditSwitchValue == analysis::ResolutionBasis::NeighbourHarmony);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3019:branches:1", auditSwitchValue == analysis::ResolutionBasis::BassDegreePrior);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3020:branches:1", auditSwitchValue == analysis::ResolutionBasis::FineGrainOverride);
    switch (auditSwitchValue) {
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
    const auto auditSwitchValue = d;
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3027:branches:1", true);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3028:branches:1", auditSwitchValue == analysis::chordslice::SliceDecision::Commit);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3029:branches:1", auditSwitchValue == analysis::chordslice::SliceDecision::Inherit);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3030:branches:1", auditSwitchValue == analysis::chordslice::SliceDecision::Abstain);
    switch (auditSwitchValue) {
    case analysis::chordslice::SliceDecision::Commit:  return "Commit";
    case analysis::chordslice::SliceDecision::Inherit: return "Inherit";
    case analysis::chordslice::SliceDecision::Abstain: return "Abstain";
    }
    return "Commit";
}

static const char* fsOpenQuestionName(analysis::chordslice::OpenQuestion q)
{
    const auto auditSwitchValue = q;
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3037:branches:1", true);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3038:branches:1", auditSwitchValue == analysis::chordslice::OpenQuestion::None);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3039:branches:1", auditSwitchValue == analysis::chordslice::OpenQuestion::Root);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3040:branches:1", auditSwitchValue == analysis::chordslice::OpenQuestion::Quality);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3041:branches:1", auditSwitchValue == analysis::chordslice::OpenQuestion::NoteMembership);
    switch (auditSwitchValue) {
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
    const auto auditSwitchValue = k;
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3049:branches:1", true);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3050:branches:1", auditSwitchValue == AK::None);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3051:branches:1", auditSwitchValue == AK::InsufficientEvidence);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3052:branches:1", auditSwitchValue == AK::TransitionVsContinuation);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3053:branches:1", auditSwitchValue == AK::SymmetricRotation);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3054:branches:1", auditSwitchValue == AK::ShareTone);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3055:branches:1", auditSwitchValue == AK::RelativePair);
    mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3056:branches:1", auditSwitchValue == AK::CloseReading);
    switch (auditSwitchValue) {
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
    const int t = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3069:branches:1", minor) ? (((tonicPc + 3) % 12) + 12) % 12 : (((tonicPc % 12) + 12) % 12);
    int f = (7 * t) % 12;
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3071:branches:1", f > 6)) { f -= 12; }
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
        os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3085:branches:1", i) ? ", " : "")
           << "{ \"startTick\": " << p.startTick
           << ", \"endTick\": " << p.endTick
           << ", \"structuralEndTick\": " << p.structuralEndTick
           << ", \"codettaEndTick\": " << p.codettaEndTick
           << ", \"closingCadenceIndex\": " << p.closingCadenceIndex
           << ", \"carriesOpenMark\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3091:branches:1", p.carriesOpenMark) ? "true" : "false")
           << ", \"clippedAtStart\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3092:branches:1", p.clippedAtStart) ? "true" : "false")
           << ", \"clippedAtEnd\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3093:branches:1", p.clippedAtEnd) ? "true" : "false")
           << ", \"extensionCue\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3094:branches:1", p.extensionCue) ? "true" : "false") << " }";
    }
    os << "],\n";
    os << "    \"keyAreas\": [";
    for (size_t i = 0; i < l6.keyAreas.size(); ++i) {
        const g6::KeyAreaSpan& k = l6.keyAreas[i];
        os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3100:branches:1", i) ? ", " : "")
           << "{ \"startTick\": " << k.startTick
           << ", \"endTick\": " << k.endTick
           << ", \"localTonicPc\": " << k.localTonicPc
           << ", \"localMinorMode\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3104:branches:1", k.localMinorMode) ? "true" : "false")
           << ", \"confidence\": " << fmtDouble(k.confidence, 4)
           << ", \"carriesOpenMark\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3106:branches:1", k.carriesOpenMark) ? "true" : "false") << " }";
    }
    os << "],\n";
    os << "    \"cadenceAlignments\": [";
    for (size_t i = 0; i < l6.cadenceAlignments.size(); ++i) {
        const g6::CadenceAlignment& a = l6.cadenceAlignments[i];
        os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3112:branches:1", i) ? ", " : "")
           << "{ \"cadenceIndex\": " << a.cadenceIndex
           << ", \"kind\": \"" << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3114:branches:1", a.kind == g6::CadenceAlignmentKind::ClosesSpan) ? "ClosesSpan" : "Internal") << "\""
           << ", \"punctuationSpanIndex\": " << a.punctuationSpanIndex << " }";
    }
    os << "],\n";
    os << "    \"schemaSpanCount\": " << l6.schemaSpans.size() << "\n";
    os << "  }";
    return os.str();
}

static std::string runFullSpine(Score* score, const std::string& stem,
                                const std::string& presetName,
                                const analysis::KeyModeAnalyzerPreferences& keyPrefs,
                                const analysis::ChordAnalyzerPreferences& chordPrefs,
                                const analysis::chordslice::ChordSliceDecoderPreferences& decoderPrefs,
                                const std::set<size_t>& excludeStaves,
                                bool sectionLevel,
                                bool emitL6 = false,
                                bool emitProgressions = false,
                                bool noFineGrainOverride = false)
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

    const std::set<int> phraseTicks = eb::phraseBoundaryTicks(score);
    // C1 reliability (L1.5 boundary-at-tick row): the FULL graded texture profile —
    // the strength published at EVERY candidate (texture) tick, not just the picked
    // subset the "phraseBoundaryTicks" field carries. Exported raw (marker spikes may
    // exceed 1.0); the C1 harness max-normalizes per profile → [0,1] (contract §3).
    // A pure export of PhraseBoundaryProfile.textureTicks/textureStrength, already
    // computed by the primitive; pickedTicks == phraseBoundaryTicks(score) by the API.
    const eb::PhraseBoundaryProfile phraseProfile = eb::computePhraseBoundaryProfile(score);

    // L4: the dormant per-slice decoder over the LIVE home key.
    const std::vector<cs::SliceChord> decoded = cs::ChordSliceDecoder::decode(
        slices, model, homeFifths, homeMode, chordPrefs, decoderPrefs, excludeStaves);
    const double decodeMs = ms(tDec0, Clock::now());

    const int lastTick = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3174:branches:1", slices.empty()) ? 0 : slices.back().end;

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
        auto pb = phraseTicks.lower_bound(s);
        c.endsPhrase = (pb != phraseTicks.end() && *pb < e);
        c.isFinalBar = (e >= lastTick && lastTick > 0);
        for (const NoteEvent* ne : model.overlapping(s, e)) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3196:branches:1", !ne->plays || !ne->visible || !ne->staffEligible)) { continue; }
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3197:branches:1", excludeStaves.count(static_cast<size_t>(ne->staff)))) { continue; }
            analysis::CadenceVoiceNote vn; vn.voice = ne->voice; vn.pitch = ne->pitch;
            c.notes.push_back(vn);
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3200:branches:1", ne->tpc >= 0)) { c.noteTpcs.push_back(ne->tpc); }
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
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3221:branches:1", !isCommitted(i))) { continue; }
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
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3248:branches:1", !isCommitted(i))) { continue; }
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
    analysis::OnePassClosure closure;
    int recomputeFired = 0, recomputeSlices = 0, keyDecisionId = 1;
    for (const analysis::ModulationDecision& md : mods) {
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3268:branches:1", !md.isModulation)) { continue; }
        int first = -1, last = -1;
        for (size_t i = 0; i < slices.size(); ++i) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3271:branches:1", slices[i].start < md.endTick && slices[i].end > md.startTick)) {
                if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3272:branches:1", first < 0)) { first = static_cast<int>(i); }
                last = static_cast<int>(i);
            }
        }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3276:branches:1", first < 0)) { continue; }
        auto reread = [&](int sliceId, int newTonic, bool newMinor) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3278:branches:1", sliceId >= 0 && sliceId < static_cast<int>(slices.size()))) {
                localTonic[static_cast<size_t>(sliceId)] = newTonic;
                localMinor[static_cast<size_t>(sliceId)] = newMinor;
            }
        };
        const analysis::ModulationRecomputeResult rr = analysis::modulationRecompute(
            md, homeConf, first, last, reread, closure, keyDecisionId++);
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3285:branches:1", rr.fired)) { ++recomputeFired; recomputeSlices += (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3285:branches:2", rr.slicesReread > 0) ? rr.slicesReread : 0); }
    }

    // ── L5 Step 3 — the RESOLVER + the §5.5 case-4 fine-grain OVERRIDE (headline) ─
    std::vector<analysis::FunctionSlice> funcSlices(slices.size());
    for (size_t i = 0; i < slices.size(); ++i) {
        analysis::FunctionSlice& fs = funcSlices[i];
        fs.chord.rootPc = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3292:branches:1", decoded[i].hasChord) ? decoded[i].chosen.rootPc : -1;
        fs.chord.quality = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3293:branches:1", decoded[i].hasChord) ? decoded[i].chosen.quality : ChordQuality::Unknown;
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
    // override live, byte-identical to the prior E0 dump.
    analysis::FunctionResolverParams resolverParams;   // = kDefaultFunctionResolverParams
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3317:branches:1", noFineGrainOverride)) {
        resolverParams.override.baseBar = 1.0e9;       // impassable ⇒ override never fires
    }
    const analysis::ResolverResult res =
        analysis::resolveCarriedReadings(funcSlices, cadences, rkey, resolverParams);

    // The FINAL per-unit chord identity (post-resolver): the resolver's reading is
    // the committed chord for an unchanged commit, the corrected reading on an
    // override, or the selected reading on a resolved abstain.
    auto finalReadingOf = [&](size_t i) -> cs::ChordSliceCandidate {
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3327:branches:1", i < res.readings.size())) {
            const analysis::ResolvedReading& rr = res.readings[i];
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3329:branches:1", rr.reading.rootPc >= 0)) { return rr.reading; }
        }
        return decoded[i].chosen;
    };
    auto unitHasChord = [&](size_t i) -> bool {
        // A committed/inherited slice, or an abstain the resolver resolved.
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3335:branches:1", isCommitted(i))) { return true; }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3336:branches:1", i < res.readings.size() && res.readings[i].resolved && !res.readings[i].openMark)) {
            return res.readings[i].reading.rootPc >= 0;
        }
        return false;
    };
    auto unitOpenMark = [&](size_t i) -> bool {
        return i < res.readings.size() && res.readings[i].openMark;
    };
    // The internally-consistent local-key triple for slice i (preserving the EXACT
    // home key — incl. a non-Aeolian home mode — where unmodulated).
    auto localKeyFifths = [&](size_t i) -> int {
        return mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3348:branches:1", (localTonic[i] == homeTonicPc && localMinor[i] == homeMinor))
             ? homeFifths : fsFifthsForTonic(localTonic[i], localMinor[i]);
    };
    auto localKeyMode = [&](size_t i) -> analysis::KeySigMode {
        return mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3352:branches:1", (localTonic[i] == homeTonicPc && localMinor[i] == homeMinor))
             ? homeMode
             : (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3353:branches:1", localMinor[i]) ? analysis::KeySigMode::Aeolian : analysis::KeySigMode::Ionian);
    };

    // The next committed/resolved root (the applied-resolution target — §5.6).
    auto nextRootOf = [&](size_t i) -> int {
        for (size_t j = i + 1; j < slices.size(); ++j) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3359:branches:1", unitHasChord(j))) { return finalReadingOf(j).rootPc; }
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
        u.resolverConfidence = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3373:branches:1", (i < res.readings.size())) ? res.readings[i].functionConfidence : 0.0;

        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3375:branches:1", unitHasChord(i))) {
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

    // ── Wall-time B: the LEGACY production spine (the G3 envelope baseline) ──
    // Timed LAST so it cannot perturb the decode measured above.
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
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3419:branches:1", isCommitted(i))) { ++committedCount; }
        else { ++abstainCount; }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3421:branches:1", unitOpenMark(i))) { ++openMarkCount; }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3422:branches:1", i < res.readings.size() && res.readings[i].overrodeCommit)) { ++overrodeCount; }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3423:branches:1", unitHasChord(i))) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3424:branches:1", finalReadingOf(i).extensionsKnown)) { ++committedExtKnown; } else { ++committedExtUnknown; }
        }
        for (const cs::ChordSliceCandidate& alt : decoded[i].alternatives) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3427:branches:1", alt.extensionsKnown)) { ++altExtKnown; } else { ++altExtUnknown; }
        }
    }

    auto symbolFor = [&](const cs::ChordSliceCandidate& c) -> std::string {
        ChordAnalysisResult r;
        r.identity.rootPc = c.rootPc; r.identity.rootTpc = c.rootTpc;
        r.identity.bassPc = c.bassPc; r.identity.bassTpc = c.bassTpc;
        r.identity.quality = c.quality; r.identity.tiePriority = c.tiePriority;
        return analysis::ChordSymbolFormatter::formatSymbol(r, homeFifths);
    };

    std::ostringstream os;
    os << "{\n";
    os << "  \"source\": \"" << jsonEscape(stem) << "\",\n";
    os << "  \"preset\": \"" << jsonEscape(presetName) << "\",\n";
    os << "  \"analysisPath\": \"fullspine\",\n";
    os << "  \"detectedKey\": \"" << jsonEscape(keyName(homeFifths, homeMode)) << "\",\n";
    os << "  \"keyConfidence\": " << fmtDouble(homeConf) << ",\n";
    os << "  \"homeTonicPc\": " << homeTonicPc << ",\n";
    os << "  \"homeMinor\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3447:branches:1", homeMinor) ? "true" : "false") << ",\n";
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
    os << "  \"wallTimeLegacyMs\": " << fmtDouble(legacyMs, 3) << ",\n";
    os << "  \"wallTimeDecodeMs\": " << fmtDouble(decodeMs, 3) << ",\n";

    // L6 punctuation-span oracle (metric 1): the L1.5 boundary-detector picked set
    // (eb::phraseBoundaryTicks, computed above as `phraseTicks`) exposed verbatim
    // as ticks — OUR boundary ticks for the punctuation-span-boundary P/R metric.
    // Diagnostic-only, additive to the --dump-fullspine output; the standard
    // .ours.json (writeJson) path is byte-identical, so the BIR gate is unaffected.
    os << "  \"phraseBoundaryTicks\": [";
    { bool f = true; for (int t : phraseTicks) { os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3468:branches:1", f) ? "" : ", ") << t; f = false; } }
    os << "],\n";

    // C1 L1.5 reliability: the graded texture profile (candidate tick + raw strength),
    // parallel arrays. Additive to the (default-off) fullspine dump — production
    // byte-identical by construction. Un-normalized; the harness max-normalizes per
    // profile (contract §3 "max-normalised per profile → [0,1]").
    os << "  \"phraseTextureTicks\": [";
    for (size_t i = 0; i < phraseProfile.textureTicks.size(); ++i) {
        os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3477:branches:1", i) ? ", " : "") << phraseProfile.textureTicks[i];
    }
    os << "],\n";
    os << "  \"phraseTextureStrength\": [";
    for (size_t i = 0; i < phraseProfile.textureStrength.size(); ++i) {
        os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3482:branches:1", i) ? ", " : "") << fmtDouble(phraseProfile.textureStrength[i], 6);
    }
    os << "],\n";

    // C1 L1.5 spike-vs-surface split (Stage-5 Phase 3 Task B): the eligible-voice
    // count. The harness classifies a candidate tick as a marker spike iff its raw
    // strength exceeds the max possible surface strength (= numVoices * sumWeights),
    // since a spike adds spikeCeilingFactor * numVoices * sumWeights > numVoices * sumWeights
    // (phraseboundaryview.h §4.2). Additive to the (default-off) fullspine dump —
    // production byte-identical.
    os << "  \"phraseNumVoices\": " << phraseProfile.perVoice.size() << ",\n";

    os << "  \"cadences\": [";
    for (size_t i = 0; i < cadences.size(); ++i) {
        const analysis::FunctionalCadence& c = cadences[i];
        os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3497:branches:1", i) ? ", " : "")
           << "{ \"type\": \"" << fsCadenceTypeName(c.type) << "\""
           << ", \"approachTick\": " << c.approachTick
           << ", \"arrivalTick\": " << c.arrivalTick
           << ", \"tonicPc\": " << c.tonicPc
           << ", \"minorMode\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3502:branches:1", c.minorMode) ? "true" : "false")
           << ", \"tonicVote\": " << fmtDouble(c.tonicVote, 4) << " }";
    }
    os << "],\n";

    os << "  \"modulations\": [";
    for (size_t i = 0; i < mods.size(); ++i) {
        const analysis::ModulationDecision& m = mods[i];
        os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3510:branches:1", i) ? ", " : "")
           << "{ \"startTick\": " << m.startTick << ", \"endTick\": " << m.endTick
           << ", \"tonicPc\": " << m.tonicPc << ", \"minorMode\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3512:branches:1", m.minorMode) ? "true" : "false")
           << ", \"isHomeKey\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3513:branches:1", m.isHomeKey) ? "true" : "false")
           << ", \"cadenceConfirmed\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3514:branches:1", m.cadenceConfirmed) ? "true" : "false")
           << ", \"cadentialWeight\": " << fmtDouble(m.cadentialWeight, 4)   // D-FS §5.4 contradiction quantity
           << ", \"isModulation\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3516:branches:1", m.isModulation) ? "true" : "false") << " }";
    }
    os << "],\n";

    os << "  \"regions\": [";
    bool firstReg = true;
    for (size_t i = 0; i < decoded.size(); ++i) {
        const int s = slices[i].start, e = slices[i].end;
        const bool hasChord = unitHasChord(i);
        const cs::ChordSliceCandidate fr = finalReadingOf(i);
        const int rootPc = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3526:branches:1", hasChord) ? fr.rootPc : -1;
        const int bassPc = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3527:branches:1", hasChord) ? fr.bassPc : -1;
        const bool bassIsRoot = hasChord && fr.bassIsRoot();
        const std::string rn = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3529:branches:1", (i < out5.units.size())) ? out5.units[i].romanNumeral : std::string();
        const std::string chordSym = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3530:branches:1", hasChord) ? symbolFor(fr) : std::string();

        const MeasureTickInfo mi = locateMeasureByTick(score, Fraction::fromTicks(s));
        const int measureNumber = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3533:branches:1", mi.measure) ? mi.number : 0;
        const double beat = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3535:branches:1", mi.measure)
            ? 1.0 + static_cast<double>(s - mi.measure->tick().ticks()) / Constants::DIVISION : 1.0;
        const double duration = static_cast<double>(e - s) / Constants::DIVISION;

        const analysis::ResolvedReading rr =
            mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3539:branches:1", (i < res.readings.size())) ? res.readings[i] : analysis::ResolvedReading{};
        const analysis::FunctionConfidence fc =
            mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3541:branches:1", (i < out5.units.size())) ? out5.units[i].confidence : analysis::FunctionConfidence{};

        os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3543:branches:1", firstReg) ? "\n    " : ",\n    ");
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
           << ", \"bassIsRoot\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3557:branches:1", bassIsRoot) ? "true" : "false")
           << ", \"quality\": \"" << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3558:branches:1", hasChord) ? qualityToString(fr.quality) : "Unknown") << "\""
           << ", \"chordSymbol\": \"" << jsonEscape(chordSym) << "\""
           << ", \"romanNumeral\": \"" << jsonEscape(rn) << "\""
           << ", \"key\": \"" << jsonEscape(keyName(localKeyFifths(i), localKeyMode(i))) << "\""
           << ", \"keyConfidence\": " << fmtDouble(homeConf)
           << ", \"localTonicPc\": " << localTonic[i]
           << ", \"localMinor\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3564:branches:1", localMinor[i]) ? "true" : "false")
           // ── E0 fields (extra keys the standard loaders ignore) ──
           << ", \"l4Decision\": \"" << fsSliceDecisionName(decoded[i].decision) << "\""
           << ", \"l4RootPc\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3567:branches:1", decoded[i].hasChord) ? decoded[i].chosen.rootPc : -1)
           << ", \"l4Uncertain\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3568:branches:1", decoded[i].uncertain) ? "true" : "false")
           << ", \"l4Composite\": " << fmtDouble(decoded[i].confidenceModel.composite, 4)
           << ", \"l4Margin\": " << fmtDouble(decoded[i].confidenceModel.margin, 4)
           << ", \"l4Sufficiency\": " << fmtDouble(decoded[i].confidenceModel.sufficiency, 4)
           << ", \"l4Cleanliness\": " << fmtDouble(decoded[i].confidenceModel.membershipCleanliness, 4)
           << ", \"openQuestion\": \"" << fsOpenQuestionName(decoded[i].openQuestion.question) << "\""
           << ", \"ambiguityKind\": \"" << fsAmbiguityKindName(decoded[i].openQuestion.ambiguity) << "\""
           << ", \"l5Resolved\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3575:branches:1", rr.resolved) ? "true" : "false")
           << ", \"l5OverrodeCommit\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3576:branches:1", rr.overrodeCommit) ? "true" : "false")
           << ", \"l5OpenMark\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3577:branches:1", rr.openMark) ? "true" : "false")
           // Stage-5 §15-13 population diagnostic (fitter §4.4 family 4): the §5.5
           // licensing arms (Transition/ShareTone) found BOTH readings licensed into the
           // established next function — the both-licensed fall-through the §15-13
           // preference-among-licensed weight would act on. Additive; default-off dump
           // only (production .ours.json byte-identical — this path is --dump-fullspine).
           << ", \"l5BothLicensed\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3583:branches:1", rr.bothLicensed) ? "true" : "false")
           << ", \"l5Basis\": \"" << fsResolutionBasisName(rr.basis) << "\""
           << ", \"l5Role\": \"" << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3585:branches:1", (i < out5.units.size())) ? relationalRoleName(out5.units[i].relationalRole) : "None") << "\""
           << ", \"l5CadenceVoteWeight\": " << fmtDouble(fc.cadenceVoteWeight, 4)
           << ", \"l5LicensedFit\": " << fmtDouble(fc.licensedProgressionFit, 4)
           << ", \"l5NextBestMargin\": " << fmtDouble(fc.nextBestMargin, 4)
           << ", \"l5Combined\": " << fmtDouble(fc.combined, 4)
           << ", \"l5CombinedBoundary\": " << fmtDouble(fc.combinedBoundary, 6)   // D-L5a boundary form ∈ [0,1)
           // D-FS frame-scale evidence (Stage-5): the §5.5 contradiction (bestPlaus-committedPlaus),
           // carried on the resolver's functionConfidence when the fine-grain override fired.
           << ", \"l5OverrideContradiction\": " << fmtDouble((mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3593:branches:1", rr.overrodeCommit) ? rr.functionConfidence : 0.0), 4)
           << ", \"l4ChosenExtensions\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3594:branches:1", hasChord) ? static_cast<long long>(fr.extensions) : 0)
           << ", \"l4ChosenExtKnown\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3595:branches:1", hasChord && fr.extensionsKnown) ? "true" : "false")
           << ", \"openMark\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3596:branches:1", unitOpenMark(i)) ? "true" : "false");

        os << ", \"alternatives\": [";
        for (size_t a = 0; a < decoded[i].alternatives.size(); ++a) {
            const cs::ChordSliceCandidate& alt = decoded[i].alternatives[a];
            os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3601:branches:1", a) ? ", " : "")
               << "{ \"rootPitchClass\": " << alt.rootPc
               << ", \"bassPitchClass\": " << alt.bassPc
               << ", \"quality\": \"" << qualityToString(alt.quality) << "\""
               << ", \"bassIsRoot\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3605:branches:1", alt.bassIsRoot()) ? "true" : "false")
               << ", \"extensions\": " << static_cast<long long>(alt.extensions)
               << ", \"extKnown\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3607:branches:1", alt.extensionsKnown) ? "true" : "false")
               << ", \"score\": " << fmtDouble(alt.score, 5) << " }";
        }
        os << "] }";
    }
    os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3612:branches:1", decoded.empty()) ? "]" : "\n  ]");

    // ── L6 GROUPING (dormant, --dump-l6) — additive block: the flat grouping
    //    structure assembled from THIS spine's L1.5 boundaries + L5 cadences +
    //    per-slice local-key track. Whole-score analysis → true score edges (no
    //    selection clip). Byte-identical fullspine output when emitL6 == false. ──
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3618:branches:1", emitL6)) {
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
        gspan.startTick = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3636:branches:1", slices.empty()) ? 0 : slices.front().start;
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
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3652:branches:1", emitProgressions)) {
        namespace pr = mu::composing::analysis::progression;
        pr::CommittedProgression cprog;
        cprog.reserve(slices.size());
        for (size_t i = 0; i < slices.size(); ++i) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3657:branches:1", !unitHasChord(i))) {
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
            os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3685:branches:1", k) ? ", " : "") << fmtDouble(rec.weights[k], 4);
        }
        os << "],\n";
        os << "    \"schemaSpans\": [";
        for (size_t s = 0; s < rec.schemaSpans.size(); ++s) {
            const pr::ProgressionSchemaSpan& sp = rec.schemaSpans[s];
            os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3691:branches:1", s) ? ", " : "")
               << "{ \"name\": \"" << jsonEscape(sp.name) << "\""
               << ", \"idioms\": " << static_cast<int>(sp.idioms)
               << ", \"startTick\": " << sp.startTick << ", \"endTick\": " << sp.endTick
               << ", \"startIndex\": " << sp.startIndex << ", \"endIndex\": " << sp.endIndex
               << ", \"matchScore\": " << fmtDouble(sp.matchScore, 3)
               << ", \"priorStrength\": " << fmtDouble(sp.priorStrength, 4)
               << ", \"chordsOnly\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3698:branches:1", sp.chordsOnly) ? "true" : "false")
               << ", \"substitutedMembers\": " << sp.substitutedMembers.size() << " }";
        }
        os << "],\n";
        os << "    \"sequences\": [";
        for (size_t q = 0; q < rec.sequences.size(); ++q) {
            const pr::HarmonicSequence& hs = rec.sequences[q];
            os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3705:branches:1", q) ? ", " : "")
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
    const std::set<size_t>& excludeStaves)
{
    namespace cs = mu::composing::analysis::chordslice;
    namespace cra = mu::composing::analysis::region;
    using mu::composing::analysis::notemodel::NoteModel;
    using mu::composing::analysis::slicing::Slice;
    using mu::composing::analysis::HarmonicRegion;

    // ── L1 + L2 for the decoder (the pure re-decode substrate; same as fullspine) ──
    const NoteModel model = NoteModel::build(score);
    const std::vector<Slice> slices = analysis::slicing::changePointSlices(model);

    // ── The production region stream (opts IDENTICAL to analyzeScore) — each region
    //    carries the L3 argmax key (keyModeResult), the carried key menu (keyAlternatives),
    //    and the D-L3a sequence-margin confidence (keyConfidence). ──
    const Segment* firstSegment = score->tick2segment(Fraction(0, 1), true, SegmentType::ChordRest);
    const Fraction startTick = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3765:branches:1", firstSegment) ? firstSegment->tick() : Fraction(0, 1);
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
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3798:branches:1", repSlice)) { *repSlice = -1; }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3799:branches:1", it == decodedByKey.end())) { return -1; }
        const std::vector<cs::SliceChord>& dec = it->second;
        std::map<int, long long> rootDur;
        for (size_t i = 0; i < slices.size() && i < dec.size(); ++i) {
            const long long ov = std::max(0, std::min(slices[i].end, e) - std::max(slices[i].start, s));
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3804:branches:1", ov <= 0)) { continue; }
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3805:branches:1", !dec[i].hasChord || dec[i].decision == cs::SliceDecision::Abstain)) { continue; }
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3806:branches:1", dec[i].chosen.rootPc < 0)) { continue; }
            rootDur[dec[i].chosen.rootPc] += ov;
        }
        int bestRoot = -1; long long bestDur = -1;
        for (const auto& rd : rootDur) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3811:branches:1", rd.second > bestDur)) { bestDur = rd.second; bestRoot = rd.first; }
        }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3813:branches:1", repSlice && bestRoot >= 0)) {
            long long repOv = -1;
            for (size_t i = 0; i < slices.size() && i < dec.size(); ++i) {
                const long long ov = std::max(0, std::min(slices[i].end, e) - std::max(slices[i].start, s));
                if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3817:branches:1", ov <= 0)) { continue; }
                if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3818:branches:1", !dec[i].hasChord || dec[i].decision == cs::SliceDecision::Abstain)) { continue; }
                if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3819:branches:1", dec[i].chosen.rootPc != bestRoot)) { continue; }
                if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3820:branches:1", ov > repOv)) { repOv = ov; *repSlice = static_cast<int>(i); }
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
        const double beat = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3839:branches:1", regionMeasure.measure)
            ? 1.0 + static_cast<double>(hr.startTick - regionMeasure.measure->tick().ticks()) / Constants::DIVISION
            : 1.0;
        const double durationQn = static_cast<double>(hr.endTick - hr.startTick) / Constants::DIVISION;
        const uint16_t pcMask = pitchClassMask(hr.tones);
        const int prodRoot = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3843:branches:1", hr.hasAnalyzedChord) ? hr.chordResult.identity.rootPc : -1;
        int bassPc = hr.chordResult.identity.bassPc;
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3845:branches:1", bassPc < 0)) {
            if (const auto* bt = analysis::bassToneFromTones(hr.tones); mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3846:branches:1", static_cast<bool>(bt))) { bassPc = bt->pitch % 12; }
        }
        const bool bir = (prodRoot >= 0 && bassPc >= 0 && bassPc == prodRoot);

        const int argmaxKK = keyKey(hr.keyModeResult.keySignatureFifths, hr.keyModeResult.mode);
        int repSlice = -1;
        const int argmaxRoot = majorityRoot(argmaxKK, hr.startTick, hr.endTick, &repSlice);

        os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3854:branches:1", ri) ? ",\n    " : "\n    ") << "{\n";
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
        os << "      \"bassIsRoot\": "    << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3866:branches:1", bir) ? "true" : "false") << ",\n";
        // ── the additive probe object ──
        os << "      \"probe\": {\n";
        os << "        \"keySeqMargin\": " << fmtDouble(hr.keyConfidence, 6) << ",\n";
        os << "        \"argmaxKey\": { \"fifths\": " << hr.keyModeResult.keySignatureFifths
           << ", \"mode\": " << static_cast<int>(hr.keyModeResult.mode)
           << ", \"tonicPc\": " << hr.keyModeResult.tonicPc << " },\n";
        os << "        \"argmaxRoot\": " << argmaxRoot << ",\n";
        os << "        \"prodRoot\": " << prodRoot << ",\n";
        os << "        \"isPedalPoint\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3875:branches:1", hr.chordResult.identity.isPedalPoint) ? "true" : "false") << ",\n";
        os << "        \"pedalBassPc\": " << hr.chordResult.identity.pedalBassPc << ",\n";
        os << "        \"bassPc\": " << bassPc << ",\n";
        // The decoder carry under the argmax key at the representative committed slice
        // (chosen ∪ distinct-root alternatives) — the pedal owed-P1 reader-over-carry input.
        os << "        \"argmaxCarryRoots\": [";
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3881:branches:1", repSlice >= 0)) {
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
            os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3893:branches:1", ai) ? ", " : "")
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
    os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3904:branches:1", regions.empty()) ? "]" : "\n  ]") << "\n}\n";
    return os.str();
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
static int runJointDecodeCorpus(const std::string& artifactDir)
{
    namespace joint = mu::composing::analysis::joint;
    using muse::ByteArray;
    using muse::JsonArray;
    using muse::JsonDocument;
    using muse::JsonObject;
    using muse::JsonValue;

    auto readJson = [](const std::string& path, JsonObject& out) -> std::string {
        std::ifstream f(path, std::ios::binary);
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3930:branches:1", !f)) {
            return "cannot open " + path;
        }
        const std::string s((std::istreambuf_iterator<char>(f)), std::istreambuf_iterator<char>());
        std::string err;
        const ByteArray ba(s.data(), s.size());
        out = JsonDocument::fromJson(ba, &err).rootObject();
        return mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3937:branches:1", err.empty()) ? std::string() : ("parse error in " + path + ": " + err);
    };

    joint::LoadedCorpus corpus = joint::loadPiecesFromNoteEvents(artifactDir + "/note_events/note_events.json");
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3941:branches:1", !corpus.ok)) {
        std::cerr << "joint: " << corpus.error << "\n";
        return 1;
    }
    JsonObject ref;
    std::string err = readJson(artifactDir + "/decode_parity_ref.json", ref);
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3947:branches:1", !err.empty())) {
        std::cerr << "joint: " << err << "\n";
        return 1;
    }
    joint::JointTables tables = joint::JointTables::load(artifactDir, "all");
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3952:branches:1", !tables.loaded)) {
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
        << "\"tables_git_hash\": \"" << tables.corpusGitHash << "\", "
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
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3979:branches:1", !adapter.loaded())) {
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
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3990:branches:1", !expected.contains(stem))) {
                continue;
            }
            const JsonObject exp = expected.value(stem).toObject();
            const JsonValue sv = exp.value("sig_fifths");
            const std::optional<int> sig = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:3995:branches:1", sv.isNumber()) ? std::optional<int>(sv.toInt()) : std::nullopt;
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
                const bool rootOk = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4010:branches:1", rootV.isNull()) ? !g.rootPc.has_value()
                                    : (g.rootPc.has_value() && *g.rootPc == rootV.toInt());
                if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4012:branches:1", g.i != e.at(0).toInt() || g.j != e.at(1).toInt() || g.tonicPc != e.at(2).toInt()
                    || g.isMajor != e.at(3).toBool() || g.classKey != e.at(4).toStdString() || !rootOk)) {
                    segOk = false;
                }
            }
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4017:branches:1", segOk)) {
                ++segExact;
            }
            const double expScore = exp.value("total_score").toDouble();
            const double rel = std::abs(r.totalScore - expScore) / std::max(1.0, std::abs(expScore));
            maxRel = std::max(maxRel, rel);
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4023:branches:1", rel <= 1e-6)) {
                ++scoreWithin;
            }
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4026:branches:1", !segOk || rel > 1e-6)) {
                divergent.push_back(stem);
            }
        }
        const double armSecs = std::chrono::duration<double>(std::chrono::steady_clock::now() - tArm0).count();
        const bool armPass = (segExact == pieces) && (scoreWithin == pieces);
        overallPass = overallPass && armPass;
        std::cout << "joint-decode-parity [" << armName << "]: " << pieces << " pieces, "
                  << segExact << " segment-exact, " << scoreWithin << " score-within-1e-6, max_rel_score="
                  << maxRel << ", decode mean " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4035:branches:1", pieces) ? totSecs / pieces : 0.0) << "s / max " << maxSecs
                  << "s, wall " << armSecs << "s -> " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4036:branches:1", armPass) ? "PASS" : "FAIL") << "\n";
        art << "  \"" << armName << "\": {\"pieces\": " << pieces << ", \"segment_exact\": " << segExact
            << ", \"score_within_1e6\": " << scoreWithin << ", \"max_rel_score\": " << maxRel
            << ", \"decode_mean_s\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4039:branches:1", pieces) ? totSecs / pieces : 0.0) << ", \"decode_max_s\": " << maxSecs
            << ", \"pass\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4040:branches:1", armPass) ? "true" : "false") << ", \"divergent\": [";
        for (size_t d = 0; d < divergent.size(); ++d) {
            art << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4042:branches:1", d) ? ", " : "") << "\"" << divergent[d] << "\"";
        }
        art << "]}" << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4044:branches:1", ai + 1 < arms.size()) ? "," : "") << "\n";
    }
    art << " },\n \"overall_pass\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4046:branches:1", overallPass) ? "true" : "false") << "\n}\n";
    const std::string outPath = artifactDir + "/joint_decode_parity.json";
    std::ofstream ofs(outPath, std::ios::binary);
    ofs << art.str();
    std::cout << "joint-decode-parity: overall " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4050:branches:1", overallPass) ? "PASS" : "FAIL")
              << "; artifact -> " << outPath << "\n";
    return mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4052:branches:1", overallPass) ? 0 : 1;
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
static int runJointPosteriorSlice(const std::string& artifactDir)
{
    namespace joint = mu::composing::analysis::joint;
    using muse::ByteArray;
    using muse::JsonArray;
    using muse::JsonDocument;
    using muse::JsonObject;
    using muse::JsonValue;

    auto readJson = [](const std::string& path, JsonObject& out) -> std::string {
        std::ifstream f(path, std::ios::binary);
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4077:branches:1", !f)) {
            return "cannot open " + path;
        }
        const std::string s((std::istreambuf_iterator<char>(f)), std::istreambuf_iterator<char>());
        std::string e;
        const ByteArray ba(s.data(), s.size());
        out = JsonDocument::fromJson(ba, &e).rootObject();
        return mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4084:branches:1", e.empty()) ? std::string() : ("parse error in " + path + ": " + e);
    };

    joint::LoadedCorpus corpus = joint::loadPiecesFromNoteEvents(artifactDir + "/note_events/note_events.json");
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4088:branches:1", !corpus.ok)) {
        std::cerr << "joint-slice: " << corpus.error << "\n";
        return 1;
    }
    JsonObject ref;
    std::string err = readJson(artifactDir + "/posterior_slice_ref.json", ref);
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4094:branches:1", !err.empty())) {
        std::cerr << "joint-slice: " << err << "\n";
        return 1;
    }
    const JsonArray keyLabels = ref.value("key_axis_labels").toArray();
    const JsonArray chordLabels = ref.value("chord_axis_labels").toArray();
    const JsonObject refPieces = ref.value("pieces").toObject();

    JsonObject parity;
    err = readJson(artifactDir + "/decode_parity_ref.json", parity);
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4104:branches:1", !err.empty())) {
        std::cerr << "joint-slice: " << err << "\n";
        return 1;
    }
    joint::WeightVector selected;
    const JsonObject selObj = parity.value("selected_weights").toObject();
    for (const std::string& n : joint::kWeightNames) {
        selected.w[n] = selObj.value(n).toDouble();
    }

    joint::JointTables tables = joint::JointTables::load(artifactDir, "all");
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4115:branches:1", !tables.loaded)) {
        std::cerr << "joint-slice: " << tables.error << "\n";
        return 1;
    }
    joint::Vocabulary vocab(tables);
    joint::ChordCache cache;
    joint::FittedAdapter adapter = joint::FittedAdapter::load(artifactDir, "all", selected);
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4122:branches:1", !adapter.loaded())) {
        std::cerr << "joint-slice: " << adapter.error() << "\n";
        return 1;
    }

    // Compare one axis (C++ vs the reference's shared labels + per-segment scores + committed index).
    // Returns an empty string on match, else a human-readable first-divergence description.
    auto compareAxis = [](const std::string& axis, const std::string& stem, size_t si,
                          const joint::PosteriorAxis& ax, const JsonArray& sharedLabels,
                          const JsonArray& refScores, int refCommitted, long long& candCount) -> std::string {
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4132:branches:1", ax.labels.size() != sharedLabels.size() || ax.scores.size() != refScores.size()
            || ax.labels.size() != ax.scores.size())) {
            return stem + " seg " + std::to_string(si) + " " + axis + ": candidate count "
                   + std::to_string(ax.labels.size()) + " != ref " + std::to_string(sharedLabels.size());
        }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4137:branches:1", ax.committed != refCommitted)) {
            return stem + " seg " + std::to_string(si) + " " + axis + ": committed index "
                   + std::to_string(ax.committed) + " != ref " + std::to_string(refCommitted);
        }
        for (size_t k = 0; k < ax.labels.size(); ++k) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4142:branches:1", ax.labels[k] != sharedLabels.at(k).toStdString())) {
                return stem + " seg " + std::to_string(si) + " " + axis + " cand " + std::to_string(k)
                       + ": label '" + ax.labels[k] + "' != ref '" + sharedLabels.at(k).toStdString() + "'";
            }
            const double refSc = refScores.at(k).toDouble();
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4147:branches:1", ax.scores[k] != refSc)) {                    // BIT-EXACT (finite, no NaN) — no tolerance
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
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4165:branches:1", !refPieces.contains(stem))) {
            continue;
        }
        const JsonObject rp = refPieces.value(stem).toObject();
        const JsonValue sv = rp.value("sig_fifths");
        const std::optional<int> sig = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4170:branches:1", sv.isNumber()) ? std::optional<int>(sv.toInt()) : std::nullopt;
        const std::string dm = rp.value("declared_mode").toStdString();
        const joint::DecodeResult r = joint::decodePiece(kv.second, adapter, vocab, cache, 4, sig, dm);
        const std::vector<joint::SegmentSlice> slice =
            joint::computePosteriorSlice(kv.second, r.segments, adapter, vocab, cache);
        const JsonArray refSegs = rp.value("segments").toArray();
        ++pieces;
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4177:branches:1", slice.size() != refSegs.size())) {
            ++divergences;
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4179:branches:1", firstDiv.empty())) {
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
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4193:branches:1", !dk.empty() || !dc.empty())) {
                ++divergences;
                if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4195:branches:1", firstDiv.empty())) {
                    firstDiv = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4196:branches:1", dk.empty()) ? dc : dk;
                }
            }
            ++segsCompared;
        }
    }
    const double secs = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    const bool pass = (divergences == 0);

    std::ostringstream art;
    art << "{\n \"tool\": \"tools/batch_analyze.cpp --joint-posterior-slice\",\n"
        << " \"reference\": \"posterior_slice_ref.json\",\n"
        << " \"weight_arm\": \"selected\",\n"
        << " \"pieces\": " << pieces << ", \"segments_compared\": " << segsCompared
        << ", \"candidates_compared\": " << candCompared << ",\n"
        << " \"divergences\": " << divergences << ", \"first_divergence\": \""
        << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4212:branches:1", firstDiv.empty()) ? std::string("none") : firstDiv) << "\",\n"
        << " \"wall_seconds\": " << secs << ",\n"
        << " \"overall_pass\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4214:branches:1", pass) ? "true" : "false") << "\n}\n";
    const std::string outPath = artifactDir + "/joint_posterior_slice_parity.json";
    std::ofstream ofs(outPath, std::ios::binary);
    ofs << art.str();
    std::cout << "joint-posterior-slice: " << pieces << " pieces, " << segsCompared << " segments, "
              << candCompared << " candidates compared, " << divergences << " divergence(s) -> "
              << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4220:branches:1", pass) ? "PASS" : "FAIL") << "; artifact -> " << outPath << "\n";
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4221:branches:1", !pass)) {
        std::cout << "  first divergence: " << firstDiv << "\n";
    }
    return mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4224:branches:1", pass) ? 0 : 1;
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
static int runJointSpellingParity(const std::string& artifactDir)
{
    namespace joint = mu::composing::analysis::joint;
    using muse::ByteArray;
    using muse::JsonDocument;
    using muse::JsonObject;
    using muse::JsonValue;

    auto readJson = [](const std::string& path, JsonObject& out) -> std::string {
        std::ifstream f(path, std::ios::binary);
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4257:branches:1", !f)) {
            return "cannot open " + path;
        }
        const std::string s((std::istreambuf_iterator<char>(f)), std::istreambuf_iterator<char>());
        std::string e;
        const ByteArray ba(s.data(), s.size());
        out = JsonDocument::fromJson(ba, &e).rootObject();
        return mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4264:branches:1", e.empty()) ? std::string() : ("parse error in " + path + ": " + e);
    };

    joint::LoadedCorpus corpus = joint::loadPiecesFromNoteEvents(artifactDir + "/note_events/note_events.json");
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4268:branches:1", !corpus.ok)) {
        std::cerr << "joint-spelling-parity: " << corpus.error << "\n";
        return 1;
    }
    JsonObject parity;
    std::string err = readJson(artifactDir + "/decode_parity_ref.json", parity);
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4274:branches:1", !err.empty())) {
        std::cerr << "joint-spelling-parity: " << err << "\n";
        return 1;
    }
    const JsonObject selected = parity.value("selected").toObject();   // per-piece sig/mode (committed decode)

    // Production config: the compiled-in EMBEDDED tables + the SELECTED weight vector (Decision D1) —
    // byte-identical to the committed tools/joint_estimator/ artifacts, so this decode reproduces the
    // committed decode_parity_ref `selected` arm (the class_key the comparator cross-checks against).
    joint::JointTables tables = joint::JointTables::loadEmbedded("all");
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4284:branches:1", !tables.loaded)) {
        std::cerr << "joint-spelling-parity: " << tables.error << "\n";
        return 1;
    }
    joint::Vocabulary vocab(tables);
    joint::ChordCache cache;
    const joint::WeightVector selWeights = joint::selectedWeights();
    joint::FittedAdapter adapter = joint::FittedAdapter::loadEmbedded(selWeights);
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4292:branches:1", !adapter.loaded())) {
        std::cerr << "joint-spelling-parity: " << adapter.error() << "\n";
        return 1;
    }

    std::ostringstream art;
    art << "{\n \"tool\": \"tools/batch_analyze.cpp --joint-spelling-parity\",\n"
        << " \"weight_arm\": \"selected\",\n \"tables\": \"embedded\",\n"
        << " \"derivation\": \"jointprimitives::rootSpellingLof / factorSpellingLof (== assembleNotationRecord)\",\n"
        << " \"pieces\": {\n";
    int pieces = 0;
    long long segs = 0;
    bool firstPiece = true;
    for (auto& kv : corpus.pieces) {
        const std::string& stem = kv.first;
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4307:branches:1", !selected.contains(stem))) {
            continue;
        }
        const JsonObject sp = selected.value(stem).toObject();
        const JsonValue sv = sp.value("sig_fifths");
        const std::optional<int> sig = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4312:branches:1", sv.isNumber()) ? std::optional<int>(sv.toInt()) : std::nullopt;
        const std::string dm = sp.value("declared_mode").toStdString();
        const int sigRef = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4314:branches:1", sig.has_value()) ? *sig : 0;
        const joint::DecodeResult r = joint::decodePiece(kv.second, adapter, vocab, cache, 4, sig, dm);

        art << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4317:branches:1", firstPiece) ? "" : ",\n") << "  \"" << jsonEscape(stem) << "\": {\"sig_fifths\": "
            << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4318:branches:1", sig.has_value()) ? std::to_string(*sig) : std::string("null")) << ", \"segments\": [";
        firstPiece = false;
        bool firstSeg = true;
        for (const joint::SegmentSummary& s : r.segments) {
            // the record's exact class resolution + chord content (jointnotationrecord.cpp:220-247).
            const joint::LabelClass* clsp = vocab.find(s.classKey);
            const joint::LabelClass resolved = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4324:branches:1", clsp) ? *clsp : joint::classFromKey(s.classKey);
            const joint::ChordInfo& info = cache.get(resolved, s.tonicPc, s.isMajor);
            const std::optional<int> rootLof = joint::rootSpellingLof(resolved, s.tonicPc, s.isMajor, sigRef);

            art << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4328:branches:1", firstSeg) ? "\n" : ",\n") << "    {\"tick\": " << s.startTick
                << ", \"class_key\": \"" << jsonEscape(s.classKey) << "\", \"tonic_pc\": " << s.tonicPc
                << ", \"is_major\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4330:branches:1", s.isMajor) ? "true" : "false") << ", \"root_lof\": "
                << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4331:branches:1", rootLof.has_value()) ? std::to_string(*rootLof) : std::string("null")) << ", \"factors\": [";
            firstSeg = false;
            bool firstFac = true;
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4334:branches:1", rootLof.has_value() && info.root.has_value() && info.fac.has_value())) {
                for (const joint::ChordFactor& f : *info.fac) {
                    const std::optional<int> flof = joint::factorSpellingLof(*rootLof, *info.root, f.pc);
                    art << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4337:branches:1", firstFac) ? "" : ", ") << "{\"role\": \"" << f.role << "\", \"pc\": " << f.pc
                        << ", \"lof\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4338:branches:1", flof.has_value()) ? std::to_string(*flof) : std::string("null")) << "}";
                    firstFac = false;
                }
            }
            art << "]}";
            ++segs;
        }
        art << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4345:branches:1", firstSeg) ? "" : "\n  ") << "]}";
        ++pieces;
    }
    art << "\n }\n}\n";
    const std::string outPath = artifactDir + "/joint_spelling_parity_cpp.json";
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
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4372:branches:1", v == std::floor(v))) {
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
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4388:branches:1", !f)) {
        return "cannot open " + path;
    }
    const std::string s((std::istreambuf_iterator<char>(f)), std::istreambuf_iterator<char>());
    std::string err;
    const muse::ByteArray ba(s.data(), s.size());
    out = muse::JsonDocument::fromJson(ba, &err).rootObject();
    return mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4395:branches:1", err.empty()) ? std::string() : ("parse error in " + path + ": " + err);
}

// serialize one Piece's notes+events (note_events.json array layout) plus the meter/sig/mode scalars.
void jointSerializePiece(std::ostream& os, const mu::composing::analysis::joint::AdapterFacts& fx)
{
    namespace joint = mu::composing::analysis::joint;
    os << "{";
    os << "\"meter\":";
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4404:branches:1", fx.meterBeats && fx.meterBeatType)) {
        os << "[" << *fx.meterBeats << "," << *fx.meterBeatType << "]";
    } else {
        os << "null";
    }
    os << ",\"n_quarter\":" << fx.piece.nQuarter;
    os << ",\"multi_meter\":" << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4410:branches:1", fx.multiMeter) ? "true" : "false");
    os << ",\"sig_fifths\":";
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4412:branches:1", static_cast<bool>(fx.sigFifths))) {
        os << *fx.sigFifths;
    } else {
        os << "null";
    }
    os << ",\"declared_mode\":\"" << fx.declaredMode << "\"";
    os << ",\"notes\":[";
    for (size_t i = 0; i < fx.piece.notes.size(); ++i) {
        const joint::NoteRec& n = fx.piece.notes[i];
        os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4421:branches:1", i) ? "," : "") << "[" << n.onset << "," << n.dur << "," << n.pc << "," << n.midi << ","
           << n.lof << "," << n.part << "," << n.measure << "," << jointBeatStr(n.beat) << ","
           << n.mc << "," << n.ap << "," << n.dp << "," << n.tied << "," << n.ferm << "]";
    }
    os << "],\"events\":[";
    for (size_t i = 0; i < fx.piece.events.size(); ++i) {
        const joint::EventRec& e = fx.piece.events[i];
        os << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4428:branches:1", i) ? "," : "") << "[" << e.start << "," << e.end << "," << e.measure << ","
           << jointBeatStr(e.beat) << "," << e.mc << "," << e.ferm << "]";
    }
    os << "]}";
}
} // namespace

static int runJointAdapterFacts(const std::string& artifactDir)
{
    namespace joint = mu::composing::analysis::joint;
    initModules();   // engraving + MusicXML importer must be initialized before loadScore
    const std::string corpusDir = artifactDir + "/../corpus";

    // covered stems + corpus provenance: note_events.json (the reference the facts are graded against)
    muse::JsonObject ne;
    std::string err = jointReadJson(artifactDir + "/note_events/note_events.json", ne);
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4444:branches:1", !err.empty())) {
        std::cerr << "joint: " << err << "\n";
        return 1;
    }
    const std::string corpusGitHash = ne.value("provenance").toObject().value("corpus_git_hash").toStdString();
    std::vector<std::string> stems = ne.value("pieces").toObject().keys();
    std::sort(stems.begin(), stems.end());

    std::ostringstream art;
    art << "{\n \"provenance\": {\"tool\": \"tools/batch_analyze.cpp --joint-adapter-facts\", "
        << "\"reader\": \"composing/analysis/joint/jointfactadapter (L1 notatedNotes + structural facts)\", "
        << "\"corpus_git_hash\": \"" << corpusGitHash << "\", "
        << "\"corpus_xml_dir\": \"tools/corpus\", "
        << "\"note\": \"the C++ fact-adapter extraction, graded field-by-field against note_events.json "
        << "by gen_input_parity.py (two-readers-agree input parity)\"},\n \"pieces\": {\n";

    int done = 0;
    std::vector<std::string> loadFail;
    bool firstPiece = true;
    for (const std::string& stem : stems) {
        const std::string path = corpusDir + "/" + stem + ".xml";
        MasterScore* sc = loadScore(muse::io::path_t(QString::fromStdString(path)));
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4466:branches:1", !sc)) {
            loadFail.push_back(stem);
            continue;
        }
        const joint::AdapterFacts fx = joint::buildAdapterFacts(sc, stem);
        delete sc;
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4472:branches:1", !fx.ok)) {
            loadFail.push_back(stem + " (adapter: " + fx.error + ")");
            continue;
        }
        art << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4476:branches:1", firstPiece) ? "  " : ",\n  ") << "\"" << stem << "\": ";
        jointSerializePiece(art, fx);
        firstPiece = false;
        ++done;
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4480:branches:1", done % 40 == 0)) {
            std::cout << "joint-adapter-facts: " << done << "/" << stems.size() << " " << stem << "\n";
        }
    }
    art << "\n }\n}\n";

    const std::string outPath = artifactDir + "/adapter_facts.json";
    std::ofstream ofs(outPath, std::ios::binary);
    ofs << art.str();
    std::cout << "joint-adapter-facts: " << done << "/" << stems.size() << " pieces extracted";
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4490:branches:1", !loadFail.empty())) {
        std::cout << ", " << loadFail.size() << " FAILED:";
        for (size_t i = 0; i < loadFail.size() && i < 10; ++i) {
            std::cout << " " << loadFail[i];
        }
    }
    std::cout << "; artifact -> " << outPath << "\n";
    return mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4497:branches:1", loadFail.empty()) ? 0 : 1;
}

static int runJointDecodeFromAdapter(const std::string& artifactDir)
{
    namespace joint = mu::composing::analysis::joint;
    using muse::JsonArray;
    using muse::JsonObject;
    using muse::JsonValue;
    initModules();   // engraving + MusicXML importer must be initialized before loadScore
    const std::string corpusDir = artifactDir + "/../corpus";

    JsonObject ref;
    std::string err = jointReadJson(artifactDir + "/decode_parity_ref.json", ref);
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4511:branches:1", !err.empty())) {
        std::cerr << "joint: " << err << "\n";
        return 1;
    }
    joint::JointTables tables = joint::JointTables::load(artifactDir, "all");
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4516:branches:1", !tables.loaded)) {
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
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4534:branches:1", !a.adapter.loaded())) {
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
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4554:branches:1", !sc)) {
            loadFail.push_back(stem);
            continue;
        }
        joint::AdapterFacts fx = joint::buildAdapterFacts(sc, stem);
        delete sc;
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4560:branches:1", !fx.ok)) {
            loadFail.push_back(stem + " (adapter: " + fx.error + ")");
            continue;
        }

        // sig/mode parity vs the oracle (the reference read them from the xml header)
        const JsonObject refId = ref.value("identity").toObject().value(stem).toObject();
        const JsonValue refSigV = refId.value("sig_fifths");
        const std::optional<int> refSig = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4568:branches:1", refSigV.isNumber()) ? std::optional<int>(refSigV.toInt()) : std::nullopt;
        const std::string refDm = refId.value("declared_mode").toStdString();
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4570:branches:1", fx.sigFifths != refSig)) {
            ++sigMismatch;
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4572:branches:1", sigMismatchStems.size() < 20)) {
                sigMismatchStems.push_back(stem);
            }
        }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4576:branches:1", fx.declaredMode != refDm)) {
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
                const bool rootOk = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4590:branches:1", rootV.isNull()) ? !g.rootPc.has_value()
                                    : (g.rootPc.has_value() && *g.rootPc == rootV.toInt());
                if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4592:branches:1", g.i != e.at(0).toInt() || g.j != e.at(1).toInt() || g.tonicPc != e.at(2).toInt()
                    || g.isMajor != e.at(3).toBool() || g.classKey != e.at(4).toStdString() || !rootOk)) {
                    segOk = false;
                }
            }
            ++pieces[ai];
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4598:branches:1", segOk)) {
                ++segExact[ai];
            } else {
                divergent[ai].push_back(stem);
            }
        }
    }

    std::ostringstream art;
    art << "{\n \"provenance\": {\"tool\": \"tools/batch_analyze.cpp --joint-decode-from-adapter\", "
        << "\"tables_git_hash\": \"" << tables.corpusGitHash << "\", "
        << "\"reader\": \"composing/analysis/joint/jointfactadapter (decodes from the OWN adapter Piece, "
        << "NOT note_events.json)\", \"oracle\": \"decode_parity_ref.json (§5)\", "
        << "\"reproducibility_coupling\": \"decode bit-identity to the §5 oracle rests on CPython 3.12+ "
        << "sum() staying Neumaier-compensated (mirrored by jointprimitives.neumaierSum); a future "
        << "Python sum() change would surface as a parity break\"},\n";
    art << " \"sig_parity\": {\"mismatch\": " << sigMismatch << ", \"declared_mode_mismatch\": " << dmMismatch
        << ", \"mismatch_stems\": [";
    for (size_t i = 0; i < sigMismatchStems.size(); ++i) {
        art << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4617:branches:1", i) ? ", " : "") << "\"" << sigMismatchStems[i] << "\"";
    }
    art << "]},\n \"load_fail\": [";
    for (size_t i = 0; i < loadFail.size(); ++i) {
        art << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4621:branches:1", i) ? ", " : "") << "\"" << loadFail[i] << "\"";
    }
    art << "],\n \"arms\": {\n";
    bool overallPass = loadFail.empty();
    for (size_t ai = 0; ai < arms.size(); ++ai) {
        const bool armPass = (segExact[ai] == pieces[ai]);
        overallPass = overallPass && armPass;
        std::cout << "joint-decode-from-adapter [" << arms[ai].name << "]: " << pieces[ai] << " pieces, "
                  << segExact[ai] << " segment-exact -> " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4629:branches:1", armPass) ? "PASS" : "FAIL") << "\n";
        art << "  \"" << arms[ai].name << "\": {\"pieces\": " << pieces[ai] << ", \"segment_exact\": "
            << segExact[ai] << ", \"pass\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4631:branches:1", armPass) ? "true" : "false") << ", \"divergent\": [";
        for (size_t d = 0; d < divergent[ai].size(); ++d) {
            art << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4633:branches:1", d) ? ", " : "") << "\"" << divergent[ai][d] << "\"";
        }
        art << "]}" << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4635:branches:1", ai + 1 < arms.size()) ? "," : "") << "\n";
    }
    art << " },\n \"overall_pass\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4637:branches:1", overallPass) ? "true" : "false") << "\n}\n";

    const std::string outPath = artifactDir + "/joint_endtoend_parity.json";
    std::ofstream ofs(outPath, std::ios::binary);
    ofs << art.str();
    std::cout << "joint-decode-from-adapter: overall " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4642:branches:1", overallPass) ? "PASS" : "FAIL")
              << " (sig mismatch " << sigMismatch << ", dm mismatch " << dmMismatch
              << ", load fail " << loadFail.size() << "); artifact -> " << outPath << "\n";
    return mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4645:branches:1", overallPass) ? 0 : 1;
}

// ── --joint-inference: THE OI-178 ADOPTION WIRING (user-ratified 2026-07-26, option 1) ─────────────
// The joint estimator is the PRODUCTION inference layer on the batch/corpus surface. When set, the
// standard .ours.json for one score is produced by the joint module's decode (fact adapter -> §5
// decoder at the all-326 tables + the direct-metric SELECTED weight vector), NOT by the legacy
// analyzeScore pipeline. Tables and weights are the COMPILED-IN EMBEDDED artifacts (ratified
// Decision D1 — provenance-locked at build time, byte-identical to tools/joint_estimator/); the
// <artifact-dir> is no longer read for fitted values. The render below is the C++ counterpart of probe_run.decode_to_regions
// + adoption_measure.region_to_dict — the exact rendering the ratified adoption record (root 77.03,
// RN 64.12, key-local 78.42) was measured through, so a8 over the regenerated corpus reproduces it.
// STAGED SCOPE, AS THE OI-178 ADOPTION LEFT IT: that adoption put the joint estimator on the
// batch/corpus surface only, and this flag touches only the batch/corpus output. THAT STAGING IS
// CLOSED — the 2026-07-27 notation switch put the joint estimator on the in-app notation surface too
// (useJointNotationRecord defaults ON), so both production surfaces are the joint arm and the legacy
// notation path is dormant, awaiting deletion at the OI-180 retirement map. (Until 2026-08-11 this
// sentence read: "the in-app NOTATION layer stays on the legacy analysis (its tables-packaging +
// richer output-surface contract are the named successor increment)". The notation switch made it
// false; the flag-parsing block below was corrected while this one stood, so one file stated both,
// which is worse for a reader than a single false claim. The former wording is kept because the
// staging it describes is the adoption's own history — #12 — and corrected because a comment stating
// what is not true at HEAD is what D-231's TRUE half forbids. Licensed by the user's Ruling 59 of
// `cowork_rulings_2026_08_11_thirteenth_stop.md`; rowed at OPEN_ITEMS.md OI-368 and OI-303.)
// What is NOT closed by any of the above is THIS FLAG'S OWN DEFAULT, which is the same distinction
// the flag-parsing block draws: the flag is default-OFF, so batch_analyze's default output — and
// every legacy unit test on it — is byte-identical, and a flag-less run still measures the legacy
// pipeline. Inference is PRESET-INDEPENDENT (the ratified mode decision): the three preset dirs
// converge at the inference fields by construction.

// The chord-symbol / Roman-numeral / grading-quality render primitives (jointPcKeyName,
// jointOursQuality, jointChordSymbol, jointRenderRn) are single-sourced in the joint module
// (composing/analysis/joint/jointrender.h) — the notation output-surface contract §3.2/§5.6
// formatter continuity requires ONE derivation shared by this batch render and the §3.2 record (#6).

// A double formatted for round-trip JSON, with a guaranteed decimal so it parses as a float. The
// `duration` field MUST round-trip exactly: a8/compare_analyses recovers ticks-per-beat by dividing
// (end-start ticks)/duration to anchor the ground-truth onsets.
static std::string jointFmtDouble(double v)
{
    char buf[64];
    std::snprintf(buf, sizeof(buf), "%.17g", v);
    std::string s(buf);
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4688:branches:1", s.find_first_of(".eEnN") == std::string::npos)) {
        s += ".0";
    }
    return s;
}

// Render one DecodeResult to the .ours.json region schema compare_analyses._load_region reads —
// byte-for-grading-identical to probe_run.decode_to_regions + adoption_measure.region_to_dict.
static void writeJointInferenceJson(const mu::composing::analysis::joint::Piece& piece,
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
    for (const joint::SegmentSummary& s : r.segments) {
        const joint::LabelClass* cls = vocab.find(s.classKey);
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4712:branches:1", !cls)) {
            continue;                            // a decoded class is always in the vocabulary
        }
        const joint::ChordInfo& info = cache.get(*cls, s.tonicPc, s.isMajor);
        const bool hasSeventh = info.fac.has_value() && info.fac->size() == 4;
        // bass role: the factor role of the FIRST event's bass pc, if it is a chord factor
        std::string bassRole;
        const std::optional<int> bass = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4720:branches:1", (s.i >= 0 && s.i < static_cast<int>(piece.evBass.size())))
            ? piece.evBass[s.i] : std::nullopt;
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4721:branches:1", bass.has_value() && info.fac.has_value())) {
            for (const joint::ChordFactor& f : *info.fac) {
                if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4723:branches:1", f.pc == *bass)) { bassRole = f.role; break; }
            }
        }
        // onset pcs = union over events [i, j)
        uint32_t onsetMask = 0;
        for (int e = s.i; e < s.j && e < static_cast<int>(piece.evOnsetPcs.size()); ++e) {
            onsetMask |= static_cast<uint32_t>(piece.evOnsetPcs[e]);
        }
        int noteCount = 0;
        for (int b = 0; b < 12; ++b) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4733:branches:1", onsetMask & (1u << b))) { ++noteCount; }
        }
        const int rootPc = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4735:branches:1", info.root.has_value()) ? *info.root : -1;
        const std::string quality = joint::jointOursQuality(cls->quality());
        const std::string chordSym = joint::jointChordSymbol(info.root, cls->quality());
        const std::string rn = joint::jointRenderRn(*cls, bassRole, hasSeventh);
        const double durationQ = static_cast<double>(s.endTick - s.startTick) / 480.0;
        const int measureNumber = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4741:branches:1", (s.i >= 0 && s.i < static_cast<int>(piece.events.size())))
            ? piece.events[s.i].measure : 0;
        const double beat = mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4743:branches:1", (s.i >= 0 && s.i < static_cast<int>(piece.events.size())))
            ? piece.events[s.i].beat : 1.0;

        out << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4745:branches:1", first) ? "\n" : ",\n");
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
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4761:branches:1", bass.has_value())) {
            out << ", \"bassPitchClass\": " << *bass;
        } else {
            out << ", \"bassPitchClass\": null";
        }
        out << ", \"bassIsRoot\": " << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4766:branches:1", bassRole == "root") ? "true" : "false");
        out << ", \"noteCount\": " << noteCount;
        out << ", \"pitchClassSet\": " << onsetMask;
        out << "}";
    }
    out << (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4771:branches:1", first) ? "" : "\n  ") << "]\n";
    out << "}\n";
}

// Drive the joint estimator over ONE loaded score and write the .ours.json (the adoption wiring).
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
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4788:branches:1", !tables.loaded)) {
        std::cerr << "joint-inference: " << tables.error << "\n";
        return 1;
    }
    joint::Vocabulary vocab(tables);
    joint::ChordCache cache;

    const joint::WeightVector selected = joint::selectedWeights();
    joint::FittedAdapter adapter = joint::FittedAdapter::loadEmbedded(selected);
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4797:branches:1", !adapter.loaded())) {
        std::cerr << "joint-inference: " << adapter.error() << "\n";
        return 1;
    }

    joint::AdapterFacts fx = joint::buildAdapterFacts(score, stem);
    joint::DecodeResult r;
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4804:branches:1", fx.ok)) {
        r = joint::decodePiece(fx.piece, adapter, vocab, cache, 4, fx.sigFifths, fx.declaredMode);
    } else {
        // A non-covered stem the adapter cannot extract: emit an empty region list rather than fail
        // the corpus regen. The 326 WiR-covered pieces (the establishment set) always extract.
        std::cerr << "joint-inference: adapter failed for " << stem << ": " << fx.error << "\n";
    }

    std::ostringstream out;
    writeJointInferenceJson(fx.piece, r, vocab, cache, sourceName, presetName, out);
    const std::string json = out.str();
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4815:branches:1", outputPath.empty())) {
        std::cout << json;
        std::cout.flush();
        std::fflush(stdout);
    } else {
        // Match the committed corpus line-ending convention (QIODevice::Text -> CRLF on Windows;
        // OI-137a): the standard .ours.json writer below uses the same path.
        QFile outFile(outputPath.toQString());
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4823:branches:1", !outFile.open(QIODevice::WriteOnly | QIODevice::Truncate | QIODevice::Text))) {
            std::cerr << "joint-inference: cannot open output file: "
                      << outputPath.toQString().toUtf8().toStdString() << "\n";
            return 1;
        }
        outFile.write(json.data(), static_cast<qint64>(json.size()));
        outFile.flush();
        outFile.close();
    }
    return 0;
}

// ── P4 audit (portions 4 to 7): batch_analyze's count dump ─────────────────────────────────────────
// TEMPORARY audit instrument (records/cc/instructions/cc_instruction_audit_bundle47_pass2_p4_2026_12_20.md,
// piece T), removed with the counter by reverting its one commit. Only when AUDIT_P4_FIRE_OUT is set and not
// empty: the counter is enabled at main's start and its counts are written to
// <AUDIT_P4_FIRE_OUT>/ba_<process id>.csv (`address,true_count,false_count`) once, by an atexit handler on the
// paths that return normally and by a hand call before the standard path's hard exit, which skips atexit.
namespace {
std::string& auditP4FireOutDir()
{
    static std::string dir;
    return dir;
}

void auditP4WriteFireCounts()
{
    static bool written = false;
    if (written || auditP4FireOutDir().empty()) {
        return;
    }
    written = true;
#ifdef _WIN32
    const int pid = _getpid();
#else
    const int pid = static_cast<int>(getpid());
#endif
    std::ofstream f(auditP4FireOutDir() + "/ba_" + std::to_string(pid) + ".csv", std::ios::binary | std::ios::trunc);
    f << "address,true_count,false_count\n";
    for (const auto& kv : mu::composing::analysis::audit::readCounts()) {
        f << '"' << kv.first << "\"," << kv.second.trueCount << ',' << kv.second.falseCount << '\n';
    }
    f.flush();
}
} // namespace

int main(int argc, char* argv[])
{
    // P4 audit (TEMPORARY): enable the counter and arrange the count dump, only when AUDIT_P4_FIRE_OUT is set.
    if (const char* auditOut = std::getenv("AUDIT_P4_FIRE_OUT"); auditOut != nullptr && auditOut[0] != '\0') {
        auditP4FireOutDir() = auditOut;
        mu::composing::analysis::audit::setEnabled(true);
        (void)mu::composing::analysis::audit::readCounts();   // builds the counter's statics before the registration
        std::atexit(auditP4WriteFireCounts);
    }

    QCoreApplication::setOrganizationName("MuseScore");
    QCoreApplication::setOrganizationDomain("musescore.org");
    QCoreApplication::setApplicationName("batch_analyze");
    QGuiApplication app(argc, argv);

    const QStringList args = QCoreApplication::arguments();
    const std::string programName = QFileInfo(args.value(0)).fileName().toUtf8().toStdString();

    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4845:branches:1", args.size() < 2)) {
        printHelp(programName);
        return 1;
    }

    const QString arg1 = args.at(1);
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4851:branches:1", arg1 == "--help" || arg1 == "-h")) {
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
    // Decode-only sweep overrides for the decoder-private ChordSliceDecoderPreferences.
    // Read ONLY on the --decode-chords diagnostic path (which returns before
    // analyzeScore), so production analysis stays byte-identical. Default = the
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
    // --joint-inference <artifact-dir>: THE OI-178 ADOPTION WIRING (user-ratified 2026-07-26).
    // Produces the standard .ours.json for the input score from the joint estimator's decode
    // (tables + selected weights read from <artifact-dir>, e.g. tools/joint_estimator), instead of
    // the legacy analyzeScore pipeline. Default OFF ⇒ the default batch output is byte-identical
    // and every legacy unit test on it keeps passing. The OI-178 adoption's staged scope was the
    // batch/corpus surface only; that staging is CLOSED — the 2026-07-27 notation switch put the
    // joint estimator on the in-app notation surface too (useJointNotationRecord defaults ON), so
    // both production surfaces are the joint arm and the legacy notation path is dormant, awaiting
    // deletion at the OI-180 retirement map. What is NOT closed is this flag's own default: it is
    // still OFF here, so a flag-less batch_analyze still runs the legacy pipeline (BUILD_AND_TEST.md
    // says which invocations may omit it, and CLAUDE.md gate block (A) carries the staging history).
    std::string jointInferenceDir;
    // --joint-posterior-slice <artifact-dir>: the Task-3 posterior-slice PARITY driver (default OFF).
    // Computes the §3.3 group (i) slice per segment and checks it bit-identically against the Python
    // reference posterior_slice_ref.json; returns before any score/preset/analysis (byte-identical).
    std::string jointPosteriorSliceDir;
    // --joint-spelling-parity <artifact-dir>: the OI-197 spelling-derivation PARITY dump (default OFF).
    // Dumps the C++ root/bass tonal-spelling derivation per committed segment for the lof-exact
    // C++<->Python parity; returns before any score/preset/analysis (byte-identical).
    std::string jointSpellingParityDir;

    for (int i = 1; i < args.size(); ++i) {
        const QString a = args.at(i);
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4946:branches:1", a == "--preset" || a == "-p")) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4947:branches:1", i + 1 < args.size())) {
                presetName = args.at(++i).toUtf8().toStdString();
            } else {
                std::cerr << "ERROR: --preset requires a name argument\n";
                return 1;
            }
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4953:branches:1", a == "--param-override")) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4954:branches:1", i + 1 < args.size())) {
                paramOverridePath = args.at(++i).toUtf8().toStdString();
            } else {
                std::cerr << "ERROR: --param-override requires a file argument\n";
                return 1;
            }
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4960:branches:1", a == "--joint-decode-corpus")) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4961:branches:1", i + 1 < args.size())) {
                jointDecodeCorpusDir = args.at(++i).toUtf8().toStdString();
            } else {
                std::cerr << "ERROR: --joint-decode-corpus requires an artifact-dir argument\n";
                return 1;
            }
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4967:branches:1", a == "--joint-adapter-facts")) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4968:branches:1", i + 1 < args.size())) {
                jointAdapterFactsDir = args.at(++i).toUtf8().toStdString();
            } else {
                std::cerr << "ERROR: --joint-adapter-facts requires an artifact-dir argument\n";
                return 1;
            }
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4974:branches:1", a == "--joint-decode-from-adapter")) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4975:branches:1", i + 1 < args.size())) {
                jointDecodeFromAdapterDir = args.at(++i).toUtf8().toStdString();
            } else {
                std::cerr << "ERROR: --joint-decode-from-adapter requires an artifact-dir argument\n";
                return 1;
            }
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4981:branches:1", a == "--joint-inference")) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4982:branches:1", i + 1 < args.size())) {
                jointInferenceDir = args.at(++i).toUtf8().toStdString();
            } else {
                std::cerr << "ERROR: --joint-inference requires an artifact-dir argument\n";
                return 1;
            }
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4988:branches:1", a == "--joint-posterior-slice")) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4989:branches:1", i + 1 < args.size())) {
                jointPosteriorSliceDir = args.at(++i).toUtf8().toStdString();
            } else {
                std::cerr << "ERROR: --joint-posterior-slice requires an artifact-dir argument\n";
                return 1;
            }
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4995:branches:1", a == "--joint-spelling-parity")) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:4996:branches:1", i + 1 < args.size())) {
                jointSpellingParityDir = args.at(++i).toUtf8().toStdString();
            } else {
                std::cerr << "ERROR: --joint-spelling-parity requires an artifact-dir argument\n";
                return 1;
            }
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5002:branches:1", a == "--dump-regions")) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5003:branches:1", i + 1 >= args.size())) {
                std::cerr << "ERROR: --dump-regions requires a mode argument\n";
                return 1;
            }

            const std::string mode = args.at(++i).toUtf8().toStdString();
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5009:branches:1", mode == "batch")) {
                dumpMode = RegionDumpMode::Batch;
            } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5011:branches:1", mode == "notation")) {
                dumpMode = RegionDumpMode::Notation;
            } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5013:branches:1", mode == "notation-premerge")) {
                dumpMode = RegionDumpMode::NotationPreMerge;
            } else {
                std::cerr << "ERROR: unknown --dump-regions mode '" << mode
                          << "'. Valid values: batch, notation, notation-premerge\n";
                return 1;
            }
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5020:branches:1", a == "--section-level")) {
            sectionLevel = true;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5022:branches:1", a == "--validate-slices")) {
            validateSlices = true;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5024:branches:1", a == "--decode-keymode")) {
            decodeKeyMode = true;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5026:branches:1", a == "--decode-chords")) {
            decodeChords = true;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5028:branches:1", a == "--reachback-ab")) {
            reachBackAB = true;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5030:branches:1", a == "--dump-fullspine")) {
            dumpFullSpine = true;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5032:branches:1", a == "--fullspine-no-override")) {
            // EG-2 G3: run the full spine with the §5.5 case-4 fine-grain override
            // DISABLED (the probe arm). Only meaningful together with --dump-fullspine.
            fullSpineNoOverride = true;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5036:branches:1", a == "--dump-region-keymargin")) {
            // C1 reliability: run the BATCH region path and emit per-region L3
            // sequence-margin + emission-sigmoid confidences (diagnostic; returns
            // before the standard writeJson, so the corpus is byte-identical).
            dumpRegionKeyMargin = true;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5041:branches:1", a == "--dump-fanout")) {
            // Engage arc #8: run the BATCH region path and emit per-region the TRUE
            // untruncated above-threshold competition fan-out (diagnostic; returns
            // before the standard writeJson, so the corpus is byte-identical).
            dumpFanout = true;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5046:branches:1", a == "--dump-joint-probe")) {
            // Engage arc #12: run the BATCH region path AND re-decode the chord under
            // each carried key alternative via the pure ChordSliceDecoder (diagnostic;
            // returns before the standard writeJson, so the corpus is byte-identical).
            dumpJointProbe = true;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5051:branches:1", a == "--dump-l6")) {
            // L6 grouping: run the full spine and APPEND the dormant grouping structure.
            dumpFullSpine = true;
            dumpL6 = true;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5055:branches:1", a == "--dump-progressions")) {
            // Recognition consumer: run the full spine and APPEND the dormant
            // progression-recognition output (schema-spans + sequences + counts).
            dumpFullSpine = true;
            dumpProgressions = true;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5060:branches:1", a == "--dump-vl")) {
            // Axis 2 (voice leading): the dormant VL-A/B/C dump (additive, own path).
            dumpVl = true;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5063:branches:1", a == "--chord-no-membership")) {
            // Decode-only: disable the Increment-B membership decision + feedback +
            // two-pass (reproduces the Increment-A behaviour, modulo the adaptive window).
            chordDecoderPrefs.enableMembership = false;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5067:branches:1", a == "--chord-no-two-pass")) {
            // Decode-only: membership from the slice's own notes + key prior alone.
            chordDecoderPrefs.twoPass = false;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5070:branches:1", a == "--chord-context-slices" || a == "--chord-topk"
                   || a == "--chord-uncertain-margin" || a == "--chord-min-pcs"
                   || a == "--chord-max-context-slices" || a == "--chord-min-harmony-pcs"
                   || a == "--chord-memb-salience" || a == "--chord-memb-penalty"
                   || a == "--chord-memb-ref-dur" || a == "--chord-stepwise-tol")) {
            // Decode-only ChordSliceDecoderPreferences sweep overrides (see decl above).
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5076:branches:1", i + 1 >= args.size())) {
                std::cerr << "ERROR: " << a.toStdString() << " requires a numeric argument\n";
                return 1;
            }
            const QString val = args.at(++i);
            bool ok = false;
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5082:branches:1", a == "--chord-context-slices")) {
                chordDecoderPrefs.contextSlices = val.toInt(&ok);
            } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5084:branches:1", a == "--chord-topk")) {
                chordDecoderPrefs.topK = val.toInt(&ok);
            } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5086:branches:1", a == "--chord-uncertain-margin")) {
                chordDecoderPrefs.uncertaintyMargin = val.toDouble(&ok);
            } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5088:branches:1", a == "--chord-min-pcs")) {
                chordDecoderPrefs.minDistinctPcs = val.toInt(&ok);
            } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5090:branches:1", a == "--chord-max-context-slices")) {
                chordDecoderPrefs.maxContextSlices = val.toInt(&ok);
            } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5092:branches:1", a == "--chord-min-harmony-pcs")) {
                chordDecoderPrefs.minHarmonyPcs = val.toInt(&ok);
            } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5094:branches:1", a == "--chord-memb-salience")) {
                chordDecoderPrefs.membershipSalienceThreshold = val.toDouble(&ok);
            } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5096:branches:1", a == "--chord-memb-penalty")) {
                chordDecoderPrefs.membershipPenaltyWeight = val.toDouble(&ok);
            } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5098:branches:1", a == "--chord-memb-ref-dur")) {
                chordDecoderPrefs.membershipReferenceDurationQn = val.toDouble(&ok);
            } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5100:branches:1", a == "--chord-stepwise-tol")) {
                chordDecoderPrefs.stepwiseGapToleranceTicks = val.toInt(&ok);
            }
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5103:branches:1", !ok)) {
                std::cerr << "ERROR: invalid numeric argument for " << a.toStdString()
                          << ": '" << val.toStdString() << "'\n";
                return 1;
            }
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5108:branches:1", a == "--seq-change-base" || a == "--seq-relative-extra"
                   || a == "--seq-per-fifth" || a == "--seq-window-beats"
                   || a == "--seq-uncertain" || a == "--seq-topk"
                   || a == "--seq-max-alts")) {
            // Decode-only KeyModeSequencePreferences sweep overrides (see decl above).
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5113:branches:1", i + 1 >= args.size())) {
                std::cerr << "ERROR: " << a.toStdString() << " requires a numeric argument\n";
                return 1;
            }
            const QString val = args.at(++i);
            bool ok = false;
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5119:branches:1", a == "--seq-change-base")) {
                seqPrefs.changeBaseCost = val.toDouble(&ok);
            } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5121:branches:1", a == "--seq-relative-extra")) {
                seqPrefs.relativePairExtraCost = val.toDouble(&ok);
            } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5123:branches:1", a == "--seq-per-fifth")) {
                seqPrefs.changePerFifthStep = val.toDouble(&ok);
            } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5125:branches:1", a == "--seq-window-beats")) {
                seqPrefs.windowBeats = val.toDouble(&ok);
            } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5127:branches:1", a == "--seq-uncertain")) {
                seqPrefs.uncertainThreshold = val.toDouble(&ok);
            } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5129:branches:1", a == "--seq-topk")) {
                seqPrefs.topK = val.toInt(&ok);
            } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5131:branches:1", a == "--seq-max-alts")) {
                seqPrefs.maxAlternatives = val.toInt(&ok);
            }
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5134:branches:1", !ok)) {
                std::cerr << "ERROR: invalid numeric argument for " << a.toStdString()
                          << ": '" << val.toStdString() << "'\n";
                return 1;
            }
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5139:branches:1", a == "--key-in-neither" || a == "--key-in-keysig-only"
                   || a == "--key-in-candidate-only" || a == "--key-in-both"
                   || a == "--key-leading-tone")) {
            // Decode-only emission-weight overrides (§3 reweight measurement; see decl).
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5143:branches:1", i + 1 >= args.size())) {
                std::cerr << "ERROR: " << a.toStdString() << " requires a numeric argument\n";
                return 1;
            }
            const QString val = args.at(++i);
            bool ok = false;
            const double dv = val.toDouble(&ok);
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5150:branches:1", !ok)) {
                std::cerr << "ERROR: invalid numeric argument for " << a.toStdString()
                          << ": '" << val.toStdString() << "'\n";
                return 1;
            }
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5155:branches:1", a == "--key-in-neither")) { ovInNeither = dv; }
            else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5156:branches:1", a == "--key-in-keysig-only")) { ovInKeySigOnly = dv; }
            else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5157:branches:1", a == "--key-in-candidate-only")) { ovInCandidateOnly = dv; }
            else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5158:branches:1", a == "--key-in-both")) { ovInBoth = dv; }
            else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5159:branches:1", a == "--key-leading-tone")) { ovLeadingTone = dv; }
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5160:branches:1", a == "--ignore-declared-mode")) {
            ignoreDeclaredMode = true;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5162:branches:1", a == "--dump-cadence-anchor")) {
            dumpCadenceAnchor = true;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5164:branches:1", a == "--dump-modulation")) {
            dumpModulation = true;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5166:branches:1", a == "--dump-joint-key")) {
            dumpJointKey = true;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5168:branches:1", a == "--joint-key-wiring")) {
            jointKeyWiring = true;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5170:branches:1", a == "--dump-tonicization")) {
            dumpTonicization = true;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5172:branches:1", a == "--dump-l5")) {
            dumpL5 = true;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5174:branches:1", a == "--diagnose-measures")) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5175:branches:1", i + 1 >= args.size())) {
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
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5191:branches:1", a == "--dump-key-candidates")) {
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5192:branches:1", i + 1 >= args.size())) {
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
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5208:branches:1", inputPath.empty())) {
            inputPath = a;
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5210:branches:1", outputPath.empty())) {
            outputPath = a;
        }
    }

    // ── --joint-decode-corpus (OI-180 dual-path driver; default OFF) ────────
    // Self-driving: consumes only the committed tools/joint_estimator artifacts, needs no input
    // score, and returns before any production analysis path — so the standard corpus stays
    // byte-identical whether or not this flag is present.
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5219:branches:1", !jointDecodeCorpusDir.empty())) {
        return runJointDecodeCorpus(jointDecodeCorpusDir);
    }
    // ── --joint-posterior-slice (Task-3 posterior-slice parity driver; default OFF) ────
    // Self-driving: consumes only the committed tools/joint_estimator artifacts (posterior_slice_ref.json
    // + tables + selected weights) and returns before any production analysis (standard corpus byte-identical).
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5225:branches:1", !jointPosteriorSliceDir.empty())) {
        return runJointPosteriorSlice(jointPosteriorSliceDir);
    }
    // ── --joint-spelling-parity (OI-197 spelling-derivation parity dump; default OFF) ────
    // Self-driving: consumes only the committed tools/joint_estimator artifacts (note_events +
    // decode_parity_ref) + the embedded tables/weights, and returns before any production analysis
    // (the standard corpus stays byte-identical whether or not the flag is present).
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5232:branches:1", !jointSpellingParityDir.empty())) {
        return runJointSpellingParity(jointSpellingParityDir);
    }
    // ── --joint-adapter-facts / --joint-decode-from-adapter (Task C; default OFF) ────
    // Both load the corpus scores, build the joint inputs through the fact adapter, and return before
    // any production analysis path (standard corpus byte-identical whether or not the flag is present).
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5238:branches:1", !jointAdapterFactsDir.empty())) {
        return runJointAdapterFacts(jointAdapterFactsDir);
    }
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5241:branches:1", !jointDecodeFromAdapterDir.empty())) {
        return runJointDecodeFromAdapter(jointDecodeFromAdapterDir);
    }

    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5245:branches:1", inputPath.empty())) {
        printHelp(programName);
        return 1;
    }

    // ── Build key mode preferences from preset ─────────────────────────────
    analysis::KeyModeAnalyzerPreferences keyPrefs;
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5252:branches:1", !applyPreset(presetName, keyPrefs))) {
        std::cerr << "ERROR: unknown preset '" << presetName
                  << "'.  Valid names: Standard, Jazz, Modal, Baroque, Contemporary, Default\n";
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
    double presetKWStepIn = 0.125;   // Default carrier (== the production/global initializer)

    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5298:branches:1", presetName == "Jazz")) {
        chordPrefs.extensionThreshold                    = 0.12;
        chordPrefs.preferMinorOverMajorAdd6              = false;
        // Contextual inversion bonuses reduced — bass-root 6th chords are idiomatic
        chordPrefs.stepwiseBassInversionBonus            = 0.20;
        chordPrefs.stepwiseBassLookaheadBonus            = 0.20;
        chordPrefs.sameRootInversionBonus                = 0.15;
        chordPrefs.completeTriadInversionBonus           = 0.20;
        chordPrefs.bassNoteRootBonus                     = 0.70;   // O-9 Jazz carrier (pinned)
        presetKWStepIn                                   = 0.10;   // O-9 Jazz carrier (PINNED 0.10; NOT adopted — 2.2e mandate 4c)

    } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5309:branches:1", presetName == "Baroque")) {
        chordPrefs.preferMinorOverMajorAdd6              = true;
        chordPrefs.bassNoteRootBonus                     = 0.70;   // O-9 Baroque carrier (idiom-#2 fit target)
        presetKWStepIn                                   = 0.125;  // O-9 Baroque carrier (2.2e-ADOPTED idiom-#2 fit)

    } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5314:branches:1", presetName == "Default")) {
        // Live product out-of-box (Stage 2.4 V4): the app never mutates a single
        // ChordAnalyzerPreferences field (every live chord-scoring site uses
        // kDefaultChordAnalyzerPreferences — see ARCHITECTURE.md D-PASS0 Half A), so
        // leave chordPrefs at struct defaults. In particular preferMinorOverMajorAdd6
        // stays FALSE here — unlike Standard/Modal/Contemporary, which set it true —
        // so this measures the configuration users actually run, not even batch
        // "Standard". The O-9 per-carrier writes below set bassNoteRootBonus / kWStepIn
        // to their struct-default / initializer values (0.70 / 0.10) — byte-identical,
        // and the surface a future Default-carrier fit would deliver through.
        chordPrefs.bassNoteRootBonus                     = 0.70;   // O-9 Default carrier (== struct default)
        presetKWStepIn                                   = 0.125;  // O-9 Default carrier (2.2e-ADOPTED == global initializer)

    } else {
        // Standard, Modal, Contemporary: defaults + prefer Minor over Major add6
        chordPrefs.preferMinorOverMajorAdd6              = true;
        // maxTotalInversionContextBonus stays at default (2.0)
        chordPrefs.bassNoteRootBonus                     = 0.70;   // O-9 Standard/Modal/Contemporary carrier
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
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5359:branches:1", static_cast<bool>(paramOverridePath))) {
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

    // ── Initialize MuseScore headless ──────────────────────────────────────
    initModules();

    // ── Load score ─────────────────────────────────────────────────────────
    MasterScore* score = loadScore(inputPath);
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5377:branches:1", !score)) {
        std::cerr << "ERROR: failed to load score: "
                  << inputPath.toQString().toUtf8().toStdString() << "\n";
        return 1;
    }

    // ── Layer-2 slice validation (diagnostic; returns BEFORE any analysis) ──
    // This path never reaches analyzeScore/analyzeRegions, so the analysis
    // pipeline is not invoked and its output cannot change. Emits one per-stem
    // JSON object (to outputPath if given, else stdout); exit 0 if every §2
    // invariant held, 2 if any failed (the §5 stop signal for the driver).
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5388:branches:1", validateSlices)) {
        const std::string stem =
            QFileInfo(inputPath.toQString()).completeBaseName().toUtf8().toStdString();
        bool ok = false;
        const std::string report = runSliceValidation(score, stem, ok);
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5393:branches:1", !outputPath.empty())) {
            std::ofstream ofs(outputPath.toQString().toStdString(), std::ios::binary);
            ofs << report;
        } else {
            std::cout << report;
        }
        delete score;
        return mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5400:branches:1", ok) ? 0 : 2;
    }

    // ── Build exclude-staves set ───────────────────────────────────────────
    std::set<size_t> excludeStaves;
    for (size_t si = 0; si < score->nstaves(); ++si) {
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5406:branches:1", !staffIsEligible(score, si))) {
            excludeStaves.insert(si);
        }
    }

    // ── Layer-3 key/mode decode (diagnostic; returns BEFORE any analysis) ───
    // Like --validate-slices, this never reaches analyzeScore/analyzeRegions, so
    // the analysis pipeline is not invoked and its output cannot change. The
    // notated key signature (a weak hint to the decoder) is read at tick 0.
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5415:branches:1", decodeKeyMode)) {
        const std::string stem =
            QFileInfo(inputPath.toQString()).completeBaseName().toUtf8().toStdString();
        const size_t refStaff = referenceStaffForAnalysis(score, excludeStaves);
        int keySigFifths = 0;
        std::optional<analysis::KeySigMode> declaredMode;   // the notated <mode>, a weak hint
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5421:branches:1", refStaff < score->nstaves() && score->staff(refStaff))) {
            const auto kse = score->staff(refStaff)->keySigEvent(Fraction(0, 1));
            keySigFifths = static_cast<int>(kse.concertKey());
            const mu::engraving::KeyMode km = kse.mode();
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5425:branches:1", km == mu::engraving::KeyMode::MAJOR || km == mu::engraving::KeyMode::IONIAN)) {
                declaredMode = analysis::KeySigMode::Ionian;
            } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5427:branches:1", km == mu::engraving::KeyMode::MINOR || km == mu::engraving::KeyMode::AEOLIAN)) {
                declaredMode = analysis::KeySigMode::Aeolian;
            }
        }
        // Decode-only emission-weight overrides (§3 reweight measurement). A LOCAL COPY
        // — the production keyPrefs above is untouched, so analyzeScore stays byte-identical.
        analysis::KeyModeAnalyzerPreferences decodeKeyPrefs = keyPrefs;
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5434:branches:1", static_cast<bool>(ovInNeither))) { decodeKeyPrefs.scaleScoreInNeither = *ovInNeither; }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5435:branches:1", static_cast<bool>(ovInKeySigOnly))) { decodeKeyPrefs.scaleScoreInKeySigOnly = *ovInKeySigOnly; }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5436:branches:1", static_cast<bool>(ovInCandidateOnly))) { decodeKeyPrefs.scaleScoreInCandidateOnly = *ovInCandidateOnly; }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5437:branches:1", static_cast<bool>(ovInBoth))) { decodeKeyPrefs.scaleScoreInBoth = *ovInBoth; }
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5438:branches:1", static_cast<bool>(ovLeadingTone))) { decodeKeyPrefs.leadingToneWeight = *ovLeadingTone; }
        const std::string report = runKeyModeDecode(score, stem, decodeKeyPrefs, keySigFifths, declaredMode, seqPrefs);
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5440:branches:1", !outputPath.empty())) {
            std::ofstream ofs(outputPath.toQString().toStdString(), std::ios::binary);
            ofs << report;
        } else {
            std::cout << report;
        }
        delete score;
        return 0;
    }

    // ── Layer-4 chord decode (diagnostic; returns BEFORE any analysis) ──────
    // Like --decode-keymode, this never reaches analyzeScore/analyzeRegions, so
    // the analysis pipeline is not invoked and its output cannot change. The
    // notated key signature (the diatonic prior to the chord scorer) is read at
    // tick 0; per-slice Layer-3 key feed-forward is a later (wiring) refinement.
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5455:branches:1", decodeChords)) {
        const std::string stem =
            QFileInfo(inputPath.toQString()).completeBaseName().toUtf8().toStdString();
        const size_t refStaff = referenceStaffForAnalysis(score, excludeStaves);
        int keySigFifths = 0;
        analysis::KeySigMode keyMode = analysis::KeySigMode::Ionian;   // the diatonic prior
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5461:branches:1", refStaff < score->nstaves() && score->staff(refStaff))) {
            const auto kse = score->staff(refStaff)->keySigEvent(Fraction(0, 1));
            keySigFifths = static_cast<int>(kse.concertKey());
            const mu::engraving::KeyMode km = kse.mode();
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5465:branches:1", km == mu::engraving::KeyMode::MINOR || km == mu::engraving::KeyMode::AEOLIAN)) {
                keyMode = analysis::KeySigMode::Aeolian;
            }
        }
        const std::string report = runChordDecode(score, stem, chordPrefs, keySigFifths, keyMode,
                                                   chordDecoderPrefs, excludeStaves);
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5471:branches:1", !outputPath.empty())) {
            std::ofstream ofs(outputPath.toQString().toStdString(), std::ios::binary);
            ofs << report;
        } else {
            std::cout << report;
        }
        delete score;
        return 0;
    }

    // ── Layer-3 reach-back A/B (diagnostic; returns BEFORE the corpus path) ──
    // Runs the SHARED region analyzer over interior P3-style ranges with reach-back OFF
    // vs ON and reports per-range deltas + wall-time. HELD for activation ratification;
    // never reaches analyzeScore, so production / the corpus gate are byte-identical.
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5485:branches:1", reachBackAB)) {
        const std::string stem =
            QFileInfo(inputPath.toQString()).completeBaseName().toUtf8().toStdString();
        const std::string report = runReachBackAB(score, stem, chordPrefs, keyPrefs, excludeStaves);
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5489:branches:1", !outputPath.empty())) {
            std::ofstream ofs(outputPath.toQString().toStdString(), std::ios::binary);
            ofs << report;
        } else {
            std::cout << report;
        }
        delete score;
        return 0;
    }

    // ── Axis 2 (voice leading) — the dormant VL-A/B/C dump (--dump-vl) ──
    // DIAGNOSTIC ONLY, additive: builds the note model + VL-A/B/C and writes a per-stem
    // JSON side file, then returns — analyzeScore is never reached (production
    // byte-identical, default OFF). See runVlDump().
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5503:branches:1", dumpVl)) {
        const std::string stem =
            QFileInfo(inputPath.toQString()).completeBaseName().toUtf8().toStdString();
        const std::string report = runVlDump(score, stem, excludeStaves);
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5507:branches:1", !outputPath.empty())) {
            std::ofstream ofs(outputPath.toQString().toStdString(), std::ios::binary);
            ofs << report;
        } else {
            std::cout << report;
        }
        delete score;
        return 0;
    }

    // ── E0 — the dormant FULL-SPINE measurement (--dump-fullspine) ──
    // DIAGNOSTIC ONLY: chains L1→L2→L3(live)→L4-decoder→L5 and writes a per-stem
    // JSON side file, then returns — analyzeScore / analyzeRegions are never
    // reached, so production output is byte-identical (default OFF). See
    // runFullSpine(). The live L3 key is the production key path (inferLocalKey),
    // reused inside runFullSpine, NOT a second decoder.
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5523:branches:1", dumpFullSpine)) {
        const std::string stem =
            QFileInfo(inputPath.toQString()).completeBaseName().toUtf8().toStdString();
        const std::string report = runFullSpine(score, stem, presetName, keyPrefs, chordPrefs,
                                                 chordDecoderPrefs, excludeStaves, sectionLevel, dumpL6,
                                                 dumpProgressions, fullSpineNoOverride);
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5529:branches:1", !outputPath.empty())) {
            std::ofstream ofs(outputPath.toQString().toStdString(), std::ios::binary);
            ofs << report;
        } else {
            std::cout << report;
        }
        delete score;
        return 0;
    }

    // ── C1 reliability — the L3 sequence-margin export (--dump-region-keymargin) ──
    // DIAGNOSTIC ONLY: runs the BATCH region path (identical to how the frozen gate
    // corpus was produced — sectionLevel=false) and emits per-region the L3 sequence
    // margin (keySeqMargin) + emission sigmoid (keySigmoid), then returns before the
    // standard writeJson ⇒ the standard .ours.json corpus is byte-identical.
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5544:branches:1", dumpRegionKeyMargin)) {
        const std::string stem =
            QFileInfo(inputPath.toQString()).completeBaseName().toUtf8().toStdString();
        const std::vector<AnalyzedRegion> kmRegions =
            analyzeScore(score, excludeStaves, keyPrefs, chordPrefs, /*sectionLevel=*/false);
        std::ostringstream km;
        writeRegionKeyMarginJson(kmRegions, stem, presetName, km);
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5551:branches:1", !outputPath.empty())) {
            std::ofstream ofs(outputPath.toQString().toStdString(), std::ios::binary);
            ofs << km.str();
        } else {
            std::cout << km.str();
        }
        delete score;
        return 0;
    }

    // ── Engage arc #8 — the uncapped fan-out export (--dump-fanout) ──
    // DIAGNOSTIC ONLY: runs the BATCH region path (identical to how the frozen gate
    // corpus was produced — sectionLevel=false) and emits per-region the TRUE
    // untruncated above-threshold competition fan-out, then returns before the standard
    // writeJson ⇒ the standard .ours.json corpus is byte-identical.
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5566:branches:1", dumpFanout)) {
        const std::string stem =
            QFileInfo(inputPath.toQString()).completeBaseName().toUtf8().toStdString();
        const std::vector<AnalyzedRegion> foRegions =
            analyzeScore(score, excludeStaves, keyPrefs, chordPrefs, /*sectionLevel=*/false);
        std::ostringstream fo;
        writeFanoutJson(foRegions, stem, presetName, fo);
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5573:branches:1", !outputPath.empty())) {
            std::ofstream ofs(outputPath.toQString().toStdString(), std::ios::binary);
            ofs << fo.str();
        } else {
            std::cout << fo.str();
        }
        delete score;
        return 0;
    }

    // ── Engage arc #12 — the joint key↔chord re-decode probe (--dump-joint-probe) ──
    // DIAGNOSTIC ONLY: runs the BATCH region path (identical opts to how the frozen gate
    // corpus was produced) AND re-decodes the chord under each carried key alternative via
    // the pure ChordSliceDecoder, then returns before the standard writeJson ⇒ the standard
    // .ours.json corpus is byte-identical.
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5588:branches:1", dumpJointProbe)) {
        const std::string stem =
            QFileInfo(inputPath.toQString()).completeBaseName().toUtf8().toStdString();
        const std::string report = runJointProbe(score, stem, presetName, keyPrefs,
                                                 chordPrefs, chordDecoderPrefs, excludeStaves);
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5593:branches:1", !outputPath.empty())) {
            std::ofstream ofs(outputPath.toQString().toStdString(), std::ios::binary);
            ofs << report;
        } else {
            std::cout << report;
        }
        delete score;
        return 0;
    }

    // ── --joint-inference: THE OI-178 ADOPTION WIRING (user-ratified 2026-07-26, option 1) ──
    // The joint estimator IS the production inference layer on the batch/corpus surface. Produce
    // this score's .ours.json from the joint decode and return — the legacy analyzeScore pipeline
    // below is skipped for this output. Default OFF ⇒ the standard path is byte-identical.
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5607:branches:1", !jointInferenceDir.empty())) {
        // The <artifact-dir> argument stays on the CLI (the trigger; reserved for reference
        // inputs the joint diagnostics read), but the PRODUCTION tables/weights are now the
        // compiled-in embedded artifacts (Decision D1), so it is not forwarded here.
        const std::string jiStem =
            QFileInfo(inputPath.toQString()).completeBaseName().toUtf8().toStdString();
        const std::string jiSource =
            QFileInfo(inputPath.toQString()).fileName().toUtf8().toStdString();
        const int rc = runJointInference(score, jiStem, jiSource, presetName, outputPath);
        delete score;
        return rc;
    }

    // J-key-iii: enable the production joint re-key wiring for this process (global,
    // default OFF ⇒ byte-identical baseline).  Set BEFORE analyzeScore → analyzeRegions.
    analysis::setJointKeyWiringEnabled(jointKeyWiring);

    // ── Analyze harmonic regions (key inferred locally per region) ────────
    std::vector<AnalyzedRegion> regions;
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5626:branches:1", dumpMode == RegionDumpMode::Batch)) {
        regions = analyzeScore(score, excludeStaves, keyPrefs, chordPrefs, sectionLevel);
    } else {
        RegionDumpBundle notationDump = analyzeScoreNotation(score, excludeStaves);
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5630:branches:1", dumpMode == RegionDumpMode::NotationPreMerge)) {
            regions = std::move(notationDump.preMergeRegions);
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5632:branches:1", !notationDump.postMergeRegions.empty())) {
            regions = std::move(notationDump.postMergeRegions);
        } else {
            regions = std::move(notationDump.finalRegions);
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
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5655:branches:1", dumpCadenceAnchor || dumpModulation || dumpJointKey)) {
        phraseBoundaryTicks = analysis::engravingbridge::phraseBoundaryTicks(score);
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5657:branches:1", refStaff < score->nstaves() && score->staff(refStaff))) {
            const auto kse = score->staff(refStaff)->keySigEvent(Fraction(0, 1));
            notatedSignatureFifths = static_cast<int>(kse.concertKey());
            const mu::engraving::KeyMode km = kse.mode();
            if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5661:branches:1", km == mu::engraving::KeyMode::MAJOR || km == mu::engraving::KeyMode::IONIAN)) {
                declaredModeOrdinal = 0;
            } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5663:branches:1", km == mu::engraving::KeyMode::MINOR || km == mu::engraving::KeyMode::AEOLIAN)) {
                declaredModeOrdinal = 1;
            }
        }
    }

    // ── Extract source basename ───────────────────────────────────────────
    const std::string sourceName = QFileInfo(inputPath.toQString()).fileName().toUtf8().toStdString();

    // ── Write JSON ────────────────────────────────────────────────────────
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5673:branches:1", outputPath.empty())) {
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5674:branches:1", !dumpKeyTicks.empty())) {
            writeKeyCandidateDump(score, regions, refStaff, excludeStaves, keyPrefs,
                                  dumpKeyTicks, sourceName, std::cout);
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5677:branches:1", !diagnoseMeasures.empty())) {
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
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5702:branches:1", !outFile.open(QIODevice::WriteOnly | QIODevice::Truncate | QIODevice::Text))) {
            std::cerr << "ERROR: cannot open output file: "
                      << outputPath.toQString().toUtf8().toStdString() << "\n";
            delete score;
            return 1;
        }
        std::ostringstream out;
        if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5709:branches:1", !dumpKeyTicks.empty())) {
            writeKeyCandidateDump(score, regions, refStaff, excludeStaves, keyPrefs,
                                  dumpKeyTicks, sourceName, out);
        } else if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5712:branches:1", !diagnoseMeasures.empty())) {
            writeDiagnosticJson(regions, diagnoseMeasures, sourceName, chordPrefs, out);
        } else {
            writeJson(regions, sourceName, presetName, openingKey, regionDumpModeName(dumpMode), out, dumpCadenceAnchor, phraseBoundaryTicks, notatedSignatureFifths, dumpTonicization, dumpModulation, dumpJointKey, declaredModeOrdinal, dumpL5);
        }
        const std::string json = out.str();
        outFile.write(json.data(), static_cast<qint64>(json.size()));
        outFile.flush();
        outFile.close();
    }

    // OI-168 measurement (default-OFF): flush the key-collection probe counters beside the
    // score's own output, before the hard terminate below (which bypasses atexit). A no-op
    // unless MU_KEY_COLLECTION_PROBE is set, so production writes nothing extra.
    if (mu::composing::analysis::audit::fire("tools/batch_analyze.cpp:5726:branches:1", !outputPath.empty())) {
        analysis::keycollectionprobe::writeCounters(
            outputPath.toQString().toStdString() + ".probe.json");
    }

    delete score;
    // Skip static-module destructor sequence (crashes due to ordering constraints).
    // On Windows, some runs hang in Qt TLS shutdown during ExitProcess after the
    // JSON is already fully written. TerminateProcess bypasses that teardown.
    //
    // EXIT-PATH ASYMMETRY (OI-137b — established, deliberately unchanged). Only this,
    // the standard path, force-exits; the ~10 diagnostic paths above return normally.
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
    auditP4WriteFireCounts();   // P4 audit (TEMPORARY): the hard exit below skips atexit; a no-op without AUDIT_P4_FIRE_OUT
#ifdef _WIN32
    ::TerminateProcess(::GetCurrentProcess(), 0);
#endif
    std::_Exit(0);
}
