// SPDX-License-Identifier: GPL-3.0-only
// MuseScore-Studio-CLA-applies
//
// batch_analyze.cpp — Headless harmonic analysis tool
//
// Loads a MusicXML (or MSCZ/MSCX) file, runs the joint analysis (the one MuseScore uses)
// without any UI context, and writes JSON results to stdout or a file.
//
// Initialization follows the same pattern as src/engraving/tests/environment.cpp
// and src/importexport/musicxml/tests/environment.cpp.
//
// Usage:
//   batch_analyze <input.[xml|musicxml|mxl|mscz|mscx]> [output.json]
//                [--preset <name>]   (the names: kPresetNames, listed by batch_analyze --help)
//   batch_analyze --help

#include <algorithm>
#include <array>
#include <bitset>
#include <chrono>
#include <cmath>
#include <condition_variable>   // --span-study: the score cap's watchdog
#include <cstdio>
#include <optional>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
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
#include "engraving/dom/staff.h"
#include "engraving/dom/keylist.h"         // --span-study: staff 0's key-signature changes
#include "engraving/dom/mscore.h"
#include "engraving/dom/instrtemplate.h"
#include "engraving/compat/scoreaccess.h"
#include "engraving/compat/mscxcompat.h"
#include "engraving/infrastructure/localfileinfoprovider.h"
#include "engraving/types/constants.h"

// ── MusicXML import ────────────────────────────────────────────────────────
#include "importexport/musicxml/musicxmlmodule.h"
#include "importexport/musicxml/internal/import/importmusicxml.h"

// ── Analysis ───────────────────────────────────────────────────────────────
#include "composing/analysis/voiceleading/voicelinearview.h"       // axis 2 VL-A --dump-vl (dormant voice-linear view)
#include "composing/analysis/voiceleading/voiceleadingprofiles.h"  // axis 2 VL-B --dump-vl (dormant motion/interval profiles)
#include "composing/analysis/voiceleading/textureclassifier.h"     // axis 2 VL-C --dump-vl (dormant texture classification)
#include "composing/analysis/notemodel/note_model.h"        // Layer 2 validation: --validate-slices
#include "composing/analysis/slicing/slicer.h"              // Layer 2 validation: --validate-slices
#include "composing/analysis/engravingbridge/regiontonecollector.h" // staffIsEligible
#include "composing/analysis/joint/jointdecoder.h"          // joint estimator: --joint-decode-corpus
#include "composing/analysis/joint/jointfactadapter.h"      // Task C fact adapter: --joint-adapter-facts / --joint-decode-from-adapter
#include "composing/analysis/joint/jointweights.h"          // the identity + selected weight vectors
#include "composing/analysis/joint/jointrender.h"           // §3.2/§5.6 presentation derivations (single-sourced)
#include "composing/analysis/joint/jointboundedspan.h"      // --span-study: the bounded span's loop and its parts
#include "composing/analysis/joint/jointnotationproducer.h" // the notation record: the default output
#include "global/serialization/json.h"                      // --joint-decode-corpus: parse the decode-parity reference
#include "global/types/bytearray.h"

// ── Namespace aliases ──────────────────────────────────────────────────────
using namespace mu::engraving;
namespace analysis = mu::composing::analysis;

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
// Preset names
//
// --preset names the setting a corpus was made under. The analysis reads no preset, so a name carries no
// value: the output's "preset" field repeats it. The gate's presets (docs/rules/gate_and_preset_policy.md)
// and tools/run_bach_preset.py's PRESET_CHOICES use these names; tools/tests/test_metric_scripts.py
// compares the two lists.
// ══════════════════════════════════════════════════════════════════════════

static const std::array<std::string, 6> kPresetNames {
    "Standard", "Jazz", "Modal", "Baroque", "Contemporary", "Default"
};

/// The names --preset accepts, in the list's order, joined by @p sep (the help usage and the
/// unknown-preset error).
static std::string validPresetNames(const std::string& sep)
{
    std::string names;
    for (const std::string& name : kPresetNames) {
        names += (names.empty() ? "" : sep) + name;
    }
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

// ══════════════════════════════════════════════════════════════════════════
// Entry point
// ══════════════════════════════════════════════════════════════════════════

static void printHelp(const std::string& prog)
{
    std::cerr
        << "Usage:\n"
        << "  " << prog << " <input.[xml|musicxml|mxl|mscz|mscx]> [output.json]"
        << " [--preset " << validPresetNames("|") << "]"
        << " [--validate-slices] [--dump-vl [--dump-manifest]]\n"
        << "\n"
        << "  Loads a score, runs the joint analysis (the one MuseScore uses) and writes JSON\n"
        << "  to output.json, or to stdout if no output file given.\n"
        << "\n"
        << "  --preset  The name of the setting the output is made under (default: Standard).\n"
        << "            The analysis reads no preset: the output carries the name only.\n"
        << "  --validate-slices\n"
        << "            (Layer-2 diagnostic) Build the layer-1 note model, run the REAL\n"
        << "            changePointSlices, and check the slice invariants (boundary-set\n"
        << "            match, covering/no-gaps, positive width, constant sonority, tie\n"
        << "            spans, determinism) against an INDEPENDENT oracle recomputed from\n"
        << "            the note model. Emits one per-stem JSON object; no analysis\n"
        << "            runs. Exit 0 if all invariants held, 2 if any\n"
        << "            failed, 1 if the output file cannot be written. Default OFF.\n"
        << "  --joint-decode-corpus <artifact-dir>\n"
        << "            (OI-180 parity diagnostic) Run the joint estimator\n"
        << "            (src/composing/analysis/joint) over the committed note events under\n"
        << "            <artifact-dir> at both weight arms and check its decode against the\n"
        << "            Python probe reference (decode_parity_ref.json): segments exactly,\n"
        << "            total score to 1e-6. Writes <artifact-dir>/joint_decode_parity.json.\n"
        << "            Self-driving (needs no input score). Default OFF.\n"
        << "  --joint-adapter-facts <artifact-dir>\n"
        << "            (OI-180 Task C) Load every covered corpus score under\n"
        << "            <artifact-dir>/../corpus, build the joint inputs through the FACT\n"
        << "            ADAPTER (composing/analysis/joint/jointfactadapter — the L1 published\n"
        << "            notatedNotes() surface + structural facts), and dump the extracted\n"
        << "            facts to <artifact-dir>/adapter_facts.json for the two-readers-agree\n"
        << "            INPUT PARITY vs note_events.json (gen_input_parity.py). Default OFF.\n"
        << "  --joint-decode-from-adapter <artifact-dir>\n"
        << "            (OI-180 Task C) As above, but decode each piece from the\n"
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
        << "            piece, segment, candidate, both axes). Self-driving. Default OFF.\n"
        << "  --joint-spelling-parity <artifact-dir>\n"
        << "            (OI-197) Dump the C++ root/bass tonal-spelling derivation (notation\n"
        << "            output-surface contract §3.2/§5.2) per committed segment to\n"
        << "            <artifact-dir>/joint_spelling_parity_cpp.json, for the lof-EXACT\n"
        << "            C++<->Python parity check (gen_spelling_establishment.py --cpp-parity).\n"
        << "            Self-driving. Default OFF.\n"
        << "  --update-reference\n"
        << "            (OI-391) The five joint drivers above (--joint-decode-corpus,\n"
        << "            --joint-adapter-facts, --joint-decode-from-adapter,\n"
        << "            --joint-posterior-slice, --joint-spelling-parity) REFUSE, before any\n"
        << "            work, to overwrite their result file in <artifact-dir> when it exists\n"
        << "            (those files are tracked); this option lets them overwrite it. What\n"
        << "            they write carries head_at_run and tree_clean_at_run (the repository\n"
        << "            state of <artifact-dir> at run time; NOT the build's commit).\n"
        << "  --dump-manifest\n"
        << "            (read-only) Open the --dump-vl dump with a \"dumpManifest\" object: the dump\n"
        << "            flag, the preset's name, the dump's analysisPath, whether --joint-inference was\n"
        << "            also passed, the binary's path, size and modification time, and the\n"
        << "            arguments. Only with --dump-vl; an error otherwise. Default OFF (the dump\n"
        << "            unchanged).\n"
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
        << "  --dump-vl\n"
        << "            (axis 2 / voice leading, read-only DIAGNOSTIC) Build the dormant VL-A\n"
        << "            voice-linear view, the VL-B motion & interval profiles (+ the per-sample\n"
        << "            motion-event series), and the VL-C texture classification, and write a\n"
        << "            per-stem JSON side file; no analysis runs. The reducedLines block is\n"
        << "            the study-parity input (tools/compare_vl_parity.py). NO\n"
        << "            production consumer. Default OFF.\n"
        << "\n"
        << "  Returns 0 on success, non-zero on failure.\n";
}

// ══════════════════════════════════════════════════════════════════════════
// Layer 2 — corpus property-validation of the REAL slicer (--validate-slices)
//
// DIAGNOSTIC ONLY. No analysis runs: main() returns immediately after this.
// It builds the layer-1 note model, runs the REAL C++
// changePointSlices, and checks the §2 invariants against an INDEPENDENT oracle
// recomputed from model.notes() — NOT the slicer's own internal boundary vector.
// Emits one JSON object (the per-stem result); a Python driver iterates the 353
// canonical stems and aggregates. Off by default.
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

// ══════════════════════════════════════════════════════════════════════════
// AXIS 2 (VOICE LEADING) — the dormant VL-A/B/C dump (--dump-vl)
//
// DIAGNOSTIC ONLY (default OFF): builds the L1 note model, the VL-A
// voice-linear view, the VL-B motion & interval profiles (+ the per-sample motion-
// event series), and the VL-C texture classification, and writes a per-stem JSON side
// file; main() returns immediately after. The `reducedLines` block is the View-A/B input the C++ built (top-
// note per eligible event) — the study-parity harness (tools/compare_vl_parity.py)
// feeds it through voiceleading.py `vl_profile` / voiceleading2.py `vl_profile_B` and
// diffs against the profiles here. DORMANT: the only exerciser besides the tests.
static std::string runVlDump(const Score* score, const std::string& stem,
                             const std::set<size_t>& excludeStaves)
{
    namespace vl = mu::composing::analysis::voiceleading;

    const NoteModel model = NoteModel::build(score);
    // The tool's staff exclusion applies here (audit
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

// ── --joint-decode-corpus (default OFF; OI-180 parity driver) ────────────────────────────────
// Runs the joint estimator (src/composing/analysis/joint) over the committed note events at
// BOTH weight arms (identity + the direct-metric selected vector, both read from the reference), and
// checks its decode against the full-precision Python probe reference (decode_parity_ref.json): the
// segment state sequence + boundaries EXACTLY, the total score to 1e-6 relative. Emits a parity
// artifact. It touches neither the passed score nor the preset. It consumes the ESTABLISHED note-event extraction (the fact-layer path,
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
// first-divergence report. Self-driving: consumes only committed artifacts, needs no input score.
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
// artifacts, needs no input score.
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

// ── --joint-adapter-facts / --joint-decode-from-adapter (default OFF; OI-180 Task C) ────
// These are the "score -> facts" build step the --joint-decode-corpus comment names as separate. They
// load each covered corpus score, build the joint decoder's inputs through the FACT ADAPTER
// (composing/analysis/joint/jointfactadapter — the L1 published notatedNotes() surface + the score's
// structural facts), and (1) dump the extracted facts for the two-readers-agree INPUT PARITY against
// note_events.json (gen_input_parity.py), and (2) decode from the adapter's own Piece and check it
// against the §5 decode-parity oracle (decode_parity_ref.json) segment-exactly on both weight arms —
// the END-TO-END parity. They touch neither the passed score nor the preset. Corpus xml dir is <artifactDir>/../corpus (== tools/corpus).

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
// The joint estimator is the production inference layer, here and in MuseScore. The .ours.json for one
// score is produced by the joint module's decode (fact adapter -> §5 decoder at the all-326 tables + the
// direct-metric SELECTED weight vector). Tables and weights are the COMPILED-IN EMBEDDED artifacts (ratified
// Decision D1 — provenance-locked at build time, byte-identical to tools/joint_estimator/). The output is
// written from the notation record (writeJointInferenceJson); the record's assembly is the C++ counterpart
// of probe_run.decode_to_regions + adoption_measure.region_to_dict — the exact rendering the ratified
// adoption record (root 77.03, RN 64.12, key-local 78.42) was measured through, so a8 over the regenerated
// corpus reproduces it. Since fix plan run 12 (step 1 of the 12-step plan, 2026-12-25) a run without a mode
// flag writes this output; --joint-inference <dir> is still accepted and changes nothing. Inference is
// PRESET-INDEPENDENT (the ratified mode decision): the preset dirs converge at the inference fields by
// construction.

// The chord-symbol / Roman-numeral / grading-quality render primitives (jointPcKeyName,
// jointOursQuality, jointChordSymbol, jointRenderRn) are single-sourced in the joint module
// (composing/analysis/joint/jointrender.h) — the notation output-surface contract §3.2/§5.6
// formatter continuity requires ONE derivation shared by this batch render and the §3.2 record (#6).

// The joint module's tick convention and the engraving's are one number: the fact adapter hands the
// engraving's ticks to the decoder, and the writer below divides them by the joint convention (H-S-9).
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

// Write the notation record's segments, the record MuseScore reads, in the .ours.json region schema
// compare_analyses._load_region reads. Nothing is worked out again here: every field is the record's own, or a
// plain function of one (the duration in quarters, the grading quality, the count of the struck pitch classes).
static void writeJointInferenceJson(const std::vector<mu::composing::analysis::joint::RecordSegment>& segments,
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
    for (const joint::RecordSegment& s : segments) {
        // the bass and its factor role at the segment's FIRST event, as the record's Roman numeral reads it
        const joint::EventBassFact bass = s.bassPerEvent.empty() ? joint::EventBassFact() : s.bassPerEvent.front();
        const double durationQ = static_cast<double>(s.endTick - s.startTick)
                                 / static_cast<double>(joint::kJointTicksPerQuarter);

        out << (first ? "\n" : ",\n");
        first = false;
        out << "    {";
        out << "\"measureNumber\": " << s.measureNumber;
        out << ", \"beat\": " << jointFmtDouble(s.beat);
        out << ", \"startTick\": " << s.startTick;
        out << ", \"endTick\": " << s.endTick;
        out << ", \"duration\": " << jointFmtDouble(durationQ);
        out << ", \"rootPitchClass\": " << s.rootPc.value_or(-1);
        out << ", \"quality\": \"" << jsonEscape(joint::jointOursQuality(s.quality)) << "\"";
        out << ", \"chordSymbol\": \"" << jsonEscape(s.chordSymbol) << "\"";
        out << ", \"romanNumeral\": \"" << jsonEscape(s.romanNumeral) << "\"";
        out << ", \"key\": \"" << jsonEscape(s.key) << "\"";
        out << ", \"keyConfidence\": 1.0";
        out << ", \"diatonicToKey\": null";
        out << ", \"alternatives\": []";
        if (bass.bassPc.has_value()) {
            out << ", \"bassPitchClass\": " << *bass.bassPc;
        } else {
            out << ", \"bassPitchClass\": null";
        }
        out << ", \"bassIsRoot\": " << (bass.role == "root" ? "true" : "false");
        out << ", \"noteCount\": " << std::bitset<12>(s.onsetPcs).count();
        out << ", \"pitchClassSet\": " << s.onsetPcs;
        out << "}";
    }
    out << (first ? "" : "\n  ") << "]\n";
    out << "}\n";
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

    // The record as MuseScore gets it: the fact adapter's facts, then the one producer's decode and record
    // (produceNotationRecord, on the compiled-in EMBEDDED tables and weights, ratified Decision D1). The facts
    // are built here, not inside the producer, because a score the adapter cannot extract and a table that
    // does not load end this program differently (exit 3 with an output, exit 1 without).
    const joint::AdapterFacts fx = joint::buildAdapterFacts(score, stem);
    joint::NotationRecordResult res;
    if (fx.ok) {
        res = joint::produceNotationRecord(fx.piece, fx.sigFifths, fx.declaredMode, fx.startsInFirstMeasure);
        if (!res.ok) {
            std::cerr << "joint-inference: " << res.error << "\n";
            return 1;
        }
    }
    const joint::NotationRecord& rec = res.record;   // no segment when the facts are not ok
    // A stem the adapter cannot extract, or one whose decode is empty, still gets its output (an
    // empty region list) so the corpus file set stays whole; the exit code and the EMPTY ANALYSIS
    // line below report it. The 326 WiR-covered pieces (the establishment set) always extract.

    std::ostringstream out;
    writeJointInferenceJson(rec.segments, sourceName, presetName, out);
    const std::string json = out.str();
    if (outputPath.empty()) {
        std::cout << json;
        std::cout.flush();
        std::fflush(stdout);
    } else {
        // LINE-ENDING DISCIPLINE (OI-137a — established, deliberately unchanged).
        // QIODevice::Text translates '\n' to the platform terminator on write, so on
        // Windows this path emits CRLF: every committed .ours.json is strictly CRLF, and
        // would change sha256 if this were opened binary. Dropping Text here is therefore a
        // full-corpus re-baseline, not a cleanup, and needs its own ratification.
        //
        // The consequence to know: corpus byte-identity holds only while regeneration
        // stays on Windows. The same code on Linux writes LF and every fingerprint in
        // corpus_manifest.json moves. The diagnostic writer below (writeDiagnosticReport)
        // uses std::ofstream(std::ios::binary) and so is already OS-independent; aligning
        // it to this path would spread the platform dependence rather than remove it. The
        // portable fix (write the bytes explicitly rather than let the platform choose) is
        // a corpus-touching change awaiting the user's call.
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
    } else if (!rec.decodeComplete) {
        emptyReason = "the decode is not complete (" + std::to_string(fx.piece.events.size())
                      + " events; no state reaches the end of the piece)";
    } else if (rec.segments.empty()) {
        emptyReason = "no region written (0 decoded segments)";
    }
    if (!emptyReason.empty()) {
        std::cerr << "joint-inference: EMPTY ANALYSIS for " << stem << ": " << emptyReason << "\n";
        return kExitJointEmptyAnalysis;
    }
    return 0;
}

// Write one diagnostic report to <outputPath> (std::ios::binary, the diagnostic writers'
// discipline: see LINE-ENDING DISCIPLINE in runJointInference), or to stdout when no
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

// One span's decode: the producer's three calls, timed apart.
struct SpanStudyDecode {
    bool ok = false;
    std::string error;
    ssj::DecodeResult result;
    ssj::NotationRecord record;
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
    ssj::Vocabulary vocab(tables);
    ssj::ChordCache cache;
    const ssj::WeightVector selected = ssj::selectedWeights();
    ssj::FittedAdapter adapter = ssj::FittedAdapter::loadEmbedded(selected);
    if (!adapter.loaded()) {
        d.error = "embedded adapter load failed: " + adapter.error();
        return d;
    }
    d.loadMs = spanStudyMsSince(t0);
    const auto t1 = std::chrono::steady_clock::now();
    d.result = ssj::decodePiece(piece, adapter, vocab, cache, 4, sigFifths, declaredMode);
    d.decodeMs = spanStudyMsSince(t1);
    const auto t2 = std::chrono::steady_clock::now();
    d.record = ssj::assembleNotationRecord(piece, d.result, sigFifths, declaredMode, adapter, vocab, cache);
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

// The record's segments `segIdx` (all of them when null) in the .ours.json region schema: the one joint writer's
// document, on one line (its newlines are formatting only; every string in it is escaped by jsonEscape).
std::string spanStudyOursDocument(const ssj::NotationRecord& record, const std::vector<int>* segIdx,
                                  const std::string& sourceName)
{
    std::ostringstream os;
    if (segIdx) {
        std::vector<ssj::RecordSegment> chosen;
        for (int i : *segIdx) {
            chosen.push_back(record.segments[static_cast<size_t>(i)]);
        }
        writeJointInferenceJson(chosen, sourceName, std::string(), os);
    } else {
        writeJointInferenceJson(record.segments, sourceName, std::string(), os);
    }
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
                   << ",\"oursDocument\":" << spanStudyOursDocument(d->record, &segIdx, sourceName) << "}";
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
       << ",\"oursDocument\":" << spanStudyOursDocument(ref.record, nullptr, sourceName) << ",\"selections\":[";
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
           << ",\"oursDocument\":" << spanStudyOursDocument(ref.record, &segIdx, sourceName) << "}";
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

// ── --dump-manifest (audit H-7.18-9, H-7.7-17; OI-129's producer-side residual) ──
// A dump written to a scratch folder carries no record of how it was made, so a reader cannot
// tell a dump under another preset name, or made by another binary, from the one it means to
// read. With --dump-manifest the --dump-vl dump opens with a "dumpManifest" object stamping
// exactly that: the dump flag, the preset's name, the dump's own analysisPath (read from the dump
// it stamps, not a second copy of the writer's literal), whether --joint-inference was also passed
// (the dump never runs the joint arm), the binary's path, size and modification time, and the
// arguments as given. The dump's own fields are unchanged; without the flag nothing is added.
static std::string dumpManifestJson(const std::string& dumpFlag, const std::string& report,
                                    const std::string& presetName, bool jointInferenceRequested,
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
    const QFileInfo exe(QCoreApplication::applicationFilePath());

    std::ostringstream os;
    os << "{ \"dumpFlag\": \"" << jsonEscape(dumpFlag) << "\""
       << ", \"preset\": \"" << jsonEscape(presetName) << "\""
       << ", \"analysisPath\": " << (at != std::string::npos ? "\"" + analysisPath + "\"" : std::string("null"))
       << ", \"jointInferenceRequested\": " << (jointInferenceRequested ? "true" : "false")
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

// The dump with the manifest inserted as its first field. The dump opens with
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
    // Options may appear anywhere after the input path.
    muse::io::path_t inputPath;
    muse::io::path_t outputPath;
    std::string presetName = "Standard";
    bool validateSlices = false;      // Layer-2 corpus slice validation (default OFF)
    bool dumpVl = false;              // axis 2 (voice leading) VL-A/B/C dump (default OFF)
    // --joint-decode-corpus <dir>: the OI-180 decode-parity driver (default OFF). Runs the joint module over
    // the committed note events and checks it against the Python probe reference; returns before any score is
    // loaded.
    std::string jointDecodeCorpusDir;
    // --joint-adapter-facts <dir> / --joint-decode-from-adapter <dir>: Task-C fact-adapter drivers
    // (default OFF; they return before the input score is loaded).
    std::string jointAdapterFactsDir;
    std::string jointDecodeFromAdapterDir;
    // --joint-inference <artifact-dir>: the joint analysis (THE OI-178 ADOPTION WIRING, user-ratified
    // 2026-07-26). Since fix plan run 12 it is also what a run without the flag does, so the flag is only
    // accepted; the argument is not read (the tables and weights are compiled in).
    std::string jointInferenceDir;
    // --joint-posterior-slice <artifact-dir>: the Task-3 posterior-slice PARITY driver (default OFF).
    // Computes the §3.3 group (i) slice per segment and checks it bit-identically against the Python
    // reference posterior_slice_ref.json; returns before any score is loaded.
    std::string jointPosteriorSliceDir;
    // --joint-spelling-parity <artifact-dir>: the OI-197 spelling-derivation PARITY dump (default OFF).
    // Dumps the C++ root/bass tonal-spelling derivation per committed segment for the lof-exact
    // C++<->Python parity; returns before any score is loaded.
    std::string jointSpellingParityDir;
    // --update-reference: the five joint drivers above refuse to overwrite their existing (tracked)
    // result file in <artifact-dir> unless this is given (OI-391). Read by those five drivers only.
    bool updateReference = false;
    // --dump-manifest: open the --dump-vl dump with a "dumpManifest" object (dumpManifestJson; H-7.18-9,
    // H-7.7-17). Default OFF = the dump unchanged.
    bool dumpManifest = false;
    // --span-study <request.json>: the bounded-context span study's measuring instrument (runSpanStudy; fix
    // plan run 8, piece S). Default OFF (empty) = no other output changes; given, it is the only output.
    std::string spanStudyRequestPath;

    for (int i = 1; i < args.size(); ++i) {
        const QString a = args.at(i);
        if (a == "--preset" || a == "-p") {
            if (i + 1 < args.size()) {
                presetName = args.at(++i).toUtf8().toStdString();
            } else {
                std::cerr << "ERROR: --preset requires a name argument\n";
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
        } else if (a == "--dump-manifest") {
            dumpManifest = true;
        } else if (a == "--span-study") {
            if (i + 1 < args.size()) {
                spanStudyRequestPath = args.at(++i).toUtf8().toStdString();
            } else {
                std::cerr << "ERROR: --span-study requires a request-file argument\n";
                return 1;
            }
        } else if (a == "--validate-slices") {
            validateSlices = true;
        } else if (a == "--dump-vl") {
            // Axis 2 (voice leading): the VL-A/B/C dump (own path).
            dumpVl = true;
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

    // Whether one of the five joint drivers was asked for: each writes its own result file and returns below.
    const bool jointDriver = !jointDecodeCorpusDir.empty() || !jointPosteriorSliceDir.empty()
        || !jointSpellingParityDir.empty() || !jointAdapterFactsDir.empty() || !jointDecodeFromAdapterDir.empty();

    // --dump-manifest only adds to a dump: refused where no such dump is written, rather than dropped unseen.
    if (dumpManifest && (!dumpVl || jointDriver || validateSlices)) {
        std::cerr << "ERROR: --dump-manifest stamps the dump of --dump-vl, and no other output\n";
        return 1;
    }
    // --span-study writes only its own JSON Lines and returns before every other path, so another output
    // option beside it would be dropped without a word: refused instead.
    if (!spanStudyRequestPath.empty()) {
        if (jointDriver || !jointInferenceDir.empty() || dumpManifest || validateSlices || dumpVl) {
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

    // ── --joint-decode-corpus (OI-180 decode-parity driver; default OFF) ────────
    // Self-driving: consumes only the committed tools/joint_estimator artifacts, needs no input
    // score, and returns before one is loaded.
    if (!jointDecodeCorpusDir.empty()) {
        return runJointDecodeCorpus(jointDecodeCorpusDir, updateReference);
    }
    // ── --joint-posterior-slice (Task-3 posterior-slice parity driver; default OFF) ────
    // Self-driving: consumes only the committed tools/joint_estimator artifacts (posterior_slice_ref.json
    // + tables + selected weights).
    if (!jointPosteriorSliceDir.empty()) {
        return runJointPosteriorSlice(jointPosteriorSliceDir, updateReference);
    }
    // ── --joint-spelling-parity (OI-197 spelling-derivation parity dump; default OFF) ────
    // Self-driving: consumes only the committed tools/joint_estimator artifacts (note_events +
    // decode_parity_ref) + the embedded tables/weights.
    if (!jointSpellingParityDir.empty()) {
        return runJointSpellingParity(jointSpellingParityDir, updateReference);
    }
    // ── --joint-adapter-facts / --joint-decode-from-adapter (Task C; default OFF) ────
    // Both load the corpus scores and build the joint inputs through the fact adapter.
    if (!jointAdapterFactsDir.empty()) {
        return runJointAdapterFacts(jointAdapterFactsDir, updateReference);
    }
    if (!jointDecodeFromAdapterDir.empty()) {
        return runJointDecodeFromAdapter(jointDecodeFromAdapterDir, updateReference);
    }

    if (inputPath.empty()) {
        printHelp(programName);
        return 1;
    }

    // ── The preset's name ──────────────────────────────────────────────────
    // The analysis reads no preset: the output carries the name only.
    if (std::find(kPresetNames.begin(), kPresetNames.end(), presetName) == kPresetNames.end()) {
        std::cerr << "ERROR: unknown preset '" << presetName
                  << "'.  Valid names: " << validPresetNames(", ") << "\n";
        return 1;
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

    const std::string stem = QFileInfo(inputPath.toQString()).completeBaseName().toUtf8().toStdString();
    const std::string sourceName = QFileInfo(inputPath.toQString()).fileName().toUtf8().toStdString();

    // ── --span-study (fix plan run 8, piece S; DIAGNOSTIC; returns BEFORE every other path) ──
    // The bounded-context span study's measuring instrument (runSpanStudy). It reads the joint fact adapter's
    // Piece and the embedded tables only; no preset value, no other output.
    if (!spanStudyRequestPath.empty()) {
        const int rc = runSpanStudy(score, stem, sourceName, spanStudyRequestPath,
                                    outputPath.toQString().toStdString());
        delete score;
        // Force-exit carrying rc, as the default output does (OI-388: the static teardown can crash after the
        // output is written); runSpanStudy has closed its output file.
#ifdef _WIN32
        ::TerminateProcess(::GetCurrentProcess(), static_cast<unsigned int>(rc));
#endif
        std::_Exit(rc);
    }

    // ── Layer-2 slice validation (diagnostic; no analysis runs) ──
    // Emits one per-stem JSON object (to outputPath if given, else stdout); exit 0 if every §2
    // invariant held, 2 if any failed (the §5 stop signal for the driver); 1 if the
    // output file cannot be written (H-7.6-23).
    if (validateSlices) {
        bool ok = false;
        const std::string report = runSliceValidation(score, stem, ok);
        const bool written = writeDiagnosticReport(outputPath, report);
        delete score;
        return written ? (ok ? 0 : 2) : 1;
    }

    // ── Axis 2 (voice leading) — the VL-A/B/C dump (--dump-vl) ──
    // DIAGNOSTIC ONLY: builds the note model + VL-A/B/C and writes a per-stem JSON side file; no
    // analysis runs. See runVlDump().
    if (dumpVl) {
        std::set<size_t> excludeStaves;
        for (size_t si = 0; si < score->nstaves(); ++si) {
            if (!staffIsEligible(score, si)) {
                excludeStaves.insert(si);
            }
        }
        std::string report = runVlDump(score, stem, excludeStaves);
        delete score;
        if (dumpManifest) {
            report = withDumpManifest(report, dumpManifestJson("--dump-vl", report, presetName,
                                                               !jointInferenceDir.empty(), args));
            if (report.empty()) {
                return 1;   // the manifest could not be inserted (withDumpManifest says why)
            }
        }
        return writeDiagnosticReport(outputPath, report) ? 0 : 1;
    }

    // ── The default output: the joint analysis (OI-178 adoption, user-ratified 2026-07-26, option 1) ──
    const int rc = runJointInference(score, stem, sourceName, presetName, outputPath);
    delete score;
    // OI-388: force-exit carrying rc. A normal return runs the static teardown, where the global IoC's
    // ~ModulesIoCBase -> reset() calls a stale onChanges callback and the process dies with 0xC0000409
    // (bad_function_call -> terminate -> abort) or 0xC0000005, after the output is written; some runs hung
    // in Qt TLS shutdown during ExitProcess instead. TerminateProcess bypasses that teardown.
    //
    // EXIT-PATH ASYMMETRY (OI-137b — established, deliberately unchanged). Only this path and --span-study
    // force-exit; the diagnostic paths above return normally. That is load-bearing in BOTH directions:
    //   • This path may force-exit because runJointInference has flushed and closed its output by hand
    //     (std::cout.flush() + fflush(stdout) on the stdout branch; QFile flush() + close() on the file
    //     branch) and its error messages go to the unbuffered std::cerr, so skipping the destructors
    //     cannot truncate anything, and rc carries every failure code.
    //   • The diagnostic paths may NOT adopt it as it is. On stdout they rely on std::cout's flush on a
    //     normal return, which _Exit/TerminateProcess would skip, truncating their output; and
    //     --validate-slices returns a MEANINGFUL 0/2 (the invariant-failure stop signal).
    // Whether the diagnostic returns are exposed to the same teardown hang is UNESTABLISHED (never
    // observed); if one is ever seen to hang, the fix is an explicit flush + a force-exit carrying that
    // path's own exit code, never a bare force-exit(0).
#ifdef _WIN32
    ::TerminateProcess(::GetCurrentProcess(), static_cast<unsigned int>(rc));
#endif
    std::_Exit(rc);
}
